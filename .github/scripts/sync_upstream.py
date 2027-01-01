"""Incrementally sync upstream mirrors into upstream/ and rewrite links.

Run by .github/workflows/Sync_Clone.yml from the repository root.

Design (the mirror set keeps growing, so an hourly full re-clone of every
upstream no longer fits in an hour):

- Probe first: `git ls-remote` every upstream in parallel (no clone) and
  compare its HEAD SHA with sync_state.json, which is committed together
  with the mirrored content. Unchanged upstreams are skipped entirely --
  not cloned, not copied, not rewritten, not re-hashed by `git add`.
- Changed upstreams are shallow-cloned (--depth 1 --single-branch) in
  parallel and rsynced with --checksum --delete, so only files whose
  content actually differs are touched (upstream deletions still vanish).
- Link rewriting runs only on the files rsync transferred, plus lists/.
  A full-tree rewrite happens only when the rewrite rules themselves
  changed (rules_hash in the state file), e.g. a new mapping was added
  and older mirrors may link to it.
- Heavy upstreams (tens of thousands of files) sync at most every
  HEAVY_INTERVAL seconds on scheduled runs; manual workflow_dispatch
  runs and missing mirror dirs always sync immediately.

Env knobs: SYNC_FORCE_ALL=1 (ignore state/tiering), SYNC_ONLY=a,b
(only these targets or repos), SYNC_HEAVY_INTERVAL=<seconds>.
"""

import json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.getcwd(), ".github", "scripts"))

from rewrite_refs import MAPPINGS, rewrite_paths, rewrite_tree, rules_hash

# wiki mirrors: (upstream repo, target under upstream/)
WIKIS = [
    ("VirgilClyne/iRingo.wiki", "VirgilClyne/WiKi"),
]

# upstreams big enough that re-cloning them hourly is wasteful even when
# they changed; they still sync on manual runs and when missing.
HEAVY = set(filter(None, os.environ.get(
    "SYNC_HEAVY_REPOS",
    "mingforge/ios-rules,blackmatrix7/ios_rule_script,ACL4SSR/ACL4SSR",
).split(",")))  # mingforge alone is ~26k files
HEAVY_INTERVAL = int(os.environ.get("SYNC_HEAVY_INTERVAL", 6 * 3600))

STATE_PATH = os.path.join(".github", "scripts", "sync_state.json")
FORCE = os.environ.get("SYNC_FORCE_ALL") == "1"
MANUAL = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
ONLY = {s.strip() for s in os.environ.get("SYNC_ONLY", "").split(",") if s.strip()}


def repo_url(repo):
    # allow local paths / file:// URLs (used by the local simulation)
    if repo.startswith(("/", ".", "file://")):
        return repo
    return f"https://github.com/{repo}.git"


def load_state():
    try:
        with open(STATE_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"version": 1, "rules_hash": None, "repos": {}}


def save_state(state):
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, STATE_PATH)


def probe(job):
    """Return upstream HEAD sha via ls-remote, or None if unreachable."""
    repo, branch, _ = job
    ref = f"refs/heads/{branch}" if branch else "HEAD"
    try:
        r = subprocess.run(["git", "ls-remote", repo_url(repo), ref],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0 or not r.stdout.strip():
        return None
    return r.stdout.split()[0]


def dest_nonempty(dest):
    try:
        return any(os.scandir(dest))
    except OSError:
        return False


def rsync_into(clone, dest, nested):
    """Sync clone/ -> dest/ touching only changed files.

    Returns list of transferred file paths (relative to dest).
    `nested` are mirror subdirs living inside dest (e.g. VirgilClyne/WiKi)
    that must survive the parent's sync.
    """
    os.makedirs(dest, exist_ok=True)
    if shutil.which("rsync"):
        cmd = ["rsync", "-a", "--checksum", "--delete",
               "--exclude=/.git/", "--out-format=%i|%n"]
        cmd += [f"--exclude=/{n}/" for n in nested]
        cmd += [clone.rstrip("/") + "/", dest.rstrip("/") + "/"]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            raise RuntimeError(f"rsync failed: {r.stderr.strip()[:300]}")
        moved = []
        for line in r.stdout.splitlines():
            code, _, name = line.partition("|")
            # >f / cf = file transferred or created; skip dirs/deletions
            if len(code) > 1 and code[1] == "f" and not name.endswith("/"):
                moved.append(os.path.join(dest, name))
        return moved
    # fallback: stash nested mirrors, replace tree wholesale
    stash = {}
    with tempfile.TemporaryDirectory() as tmp:
        for n in nested:
            src = os.path.join(dest, n)
            if os.path.isdir(src):
                stash[n] = os.path.join(tmp, n.replace("/", "_"))
                shutil.move(src, stash[n])
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        shutil.copytree(clone, dest, ignore=shutil.ignore_patterns(".git"))
        for n, saved in stash.items():
            target = os.path.join(dest, n)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.move(saved, target)
    return [os.path.join(dp, fn) for dp, _, fns in os.walk(dest) for fn in fns]


def sync_one(job, nested_map):
    repo, branch, target = job
    dest = os.path.join("upstream", target)
    t0 = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        clone = os.path.join(tmp, "clone")
        cmd = ["git", "clone", "--depth", "1", "--single-branch",
               "--no-tags", "-q"]
        if branch:
            cmd += ["-b", branch]
        cmd += [repo_url(repo), clone]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=1800 if repo in HEAVY else 600)
        except subprocess.TimeoutExpired:
            return job, False, None, [], "clone timeout"
        if r.returncode != 0:
            return job, False, None, [], r.stderr.strip()[:200]
        sha = subprocess.run(["git", "-C", clone, "rev-parse", "HEAD"],
                             capture_output=True, text=True).stdout.strip()
        try:
            moved = rsync_into(clone, dest, nested_map.get(target, []))
        except Exception as e:  # keep old mirror + old state on failure
            return job, False, None, [], str(e)[:200]
    print(f"synced {repo} -> {dest} ({len(moved)} files touched, "
          f"{time.time() - t0:.0f}s)")
    return job, True, sha, moved, ""


def main():
    t0 = time.time()
    jobs = list(MAPPINGS) + [(r, None, t) for r, t in WIKIS]
    if ONLY:
        jobs = [j for j in jobs if j[0] in ONLY or j[2] in ONLY]
    targets = [t for _, _, t in jobs]
    nested_map = {t: [o[len(t) + 1:] for o in targets
                      if o.startswith(t + "/")] for t in targets}

    state = load_state()
    repos_state = state.setdefault("repos", {})
    now = int(time.time())

    with ThreadPoolExecutor(max_workers=16) as ex:
        remote_shas = list(ex.map(probe, jobs))
    print(f"probed {len(jobs)} upstreams in {time.time() - t0:.0f}s")

    todo, skipped, deferred = [], 0, 0
    for job, sha in zip(jobs, remote_shas):
        repo, branch, target = job
        key = f"{repo}@{branch or 'HEAD'}"
        prev = repos_state.get(key, {})
        dest = os.path.join("upstream", target)
        if not FORCE and sha and prev.get("sha") == sha \
                and dest_nonempty(dest):
            skipped += 1
            continue
        if not FORCE and not MANUAL and repo in HEAVY \
                and dest_nonempty(dest) and prev.get("sha") \
                and now - prev.get("synced_at", 0) < HEAVY_INTERVAL:
            deferred += 1
            print(f"deferred heavy {repo} (synced "
                  f"{(now - prev.get('synced_at', 0)) // 60}min ago)")
            continue
        todo.append(job)

    ok = fail = 0
    touched = []
    if todo:
        with ThreadPoolExecutor(max_workers=6) as ex:
            results = list(ex.map(lambda j: sync_one(j, nested_map), todo))
        for (repo, branch, target), good, sha, moved, err in results:
            if good:
                ok += 1
                touched += moved
                repos_state[f"{repo}@{branch or 'HEAD'}"] = {
                    "sha": sha, "target": target, "synced_at": now}
            else:
                fail += 1
                print(f"WARN sync failed {repo}: {err}")

    # rewriting: full tree only when the rules changed; otherwise just
    # the files this run transferred, plus the small lists/ dir.
    cur_hash = rules_hash()
    rules_changed = state.get("rules_hash") != cur_hash
    if rules_changed:
        changed = rewrite_tree("upstream") + rewrite_tree("lists")
        state["rules_hash"] = cur_hash
        print(f"rewrite rules changed: full-tree rewrite, {changed} files")
    else:
        changed = rewrite_paths(touched) + rewrite_tree("lists")
        print(f"rewrote {changed} of {len(touched)} touched files")

    # state only advances together with the content commit; write it
    # only when something actually changed so quiet hours stay clean.
    if ok or rules_changed:
        save_state(state)

    print(f"done in {time.time() - t0:.0f}s: {ok} synced, {skipped} "
          f"unchanged, {deferred} deferred, {fail} failed, "
          f"{changed} files rewritten")
    # partial failures must not block committing the rest
    return 0 if ok + skipped + deferred > 0 else 1


if __name__ == "__main__":
    sys.exit(main())

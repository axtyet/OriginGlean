"""Rewrite script reference links to point at the axtyet/OriginGlean mirror."""
import os

# (upstream owner/repo, branch, mirror path under upstream/)
MAPPINGS = [
    ("chxm1023/Rewrite", "main", "chxm1023/Rewrite"),
    ("chxm1023/Advertising", "main", "chxm1023/Advertising"),
    ("chxm1023/Script_X", "main", "chxm1023/Script_X"),
    ("yqc007/QuantumultX", "master", "yqc007"),
    ("Peng-YM/QuanX", "master", "Peng-YM"),
    ("NobyDa/Script", "master", "NobyDa"),
    ("fmz200/wool_scripts", "main", "wool_scripts"),
    ("zqzess/rule_for_quantumultX", "master", "zqzess"),
    ("ACL4SSR/ACL4SSR", "master", "ACL4SSR"),
    ("VirgilClyne/iRingo", "main", "VirgilClyne"),
    ("BiliUniverse/Global", "main", "BiliUniverse/Global"),
    ("BiliUniverse/Universe", "main", "BiliUniverse/Universe"),
    ("BiliUniverse/Enhanced", "main", "BiliUniverse/Enhanced"),
    ("BiliUniverse/Roaming", "main", "BiliUniverse/Roaming"),
    ("BiliUniverse/BoxJs", "main", "BiliUniverse/BoxJs"),
    ("BiliUniverse/ADBlock", "main", "BiliUniverse/ADBlock"),
    ("KOP-XIAO/QuantumultX", "master", "KOP-XIAO"),
    ("chavyleung/scripts", "master", "chavyleung"),
    ("FoKit/Scripts", "main", "Fokit"),
    ("ddgksf2013/Rewrite", "master", "ddgksf2013/Rewrite"),
    ("ddgksf2013/Scripts", "master", "ddgksf2013/Scripts"),
    ("ddgksf2013/Filter", "master", "ddgksf2013/Filter"),
    ("ddgksf2013/Profile", "master", "ddgksf2013/Profile"),
    ("evilbutcher/QuantumultX", "main", "evilbutcher"),
    ("blackmatrix7/ios_rule_script", "master", "ios_rule_script"),
    ("limbopro/Adblock4limbo", "main", "limbopro"),
    ("app2smile/rules", "master", "app2smile"),
    ("Repcz/Tool", "X", "Repcz"),
    ("Cats-Team/AdRules", "main", "Cats-Team"),
    ("Moli-X/Resources", "main", "Moli-X"),
    ("Maasea/sgmodule", "master", "Maasea"),
    ("DualSubs/YouTube", "main", "DualSubs/YouTube"),
    ("DualSubs/Universal", "main", "DualSubs/Universal"),
    ("DualSubs/BoxJs", "main", "DualSubs/BoxJS"),
    ("fkingikelee/fkikelee", "main", "Kelee"),
    ("SynlenceLab/SynlenceRule", "main", "SynlenceLab"),
    ("TG-Twilight/AWAvenue-Ads-Rule", "main", "TG-Twilight"),
    ("Hey-sayiwanna/Surge-Modules", "main", "Hey-sayiwanna"),
    ("xingjiu29/XinG9", "main", "xingjiu29/XinG9"),  # 杏九插件索引站
    ("xingjiu29/1688", "main", "xingjiu29/1688"),  # 阿里巴巴去广告
    ("xingjiu29/3HK", "main", "xingjiu29/3HK"),  # 3HK去广告
    ("xingjiu29/Atour", "main", "xingjiu29/Atour"),  # 亚朵去广告
    ("xingjiu29/BaiduMap", "main", "xingjiu29/BaiduMap"),  # 百度地图去广告
    ("xingjiu29/BTG-Homeinns", "main", "xingjiu29/BTG-Homeinns"),  # 首旅如家去广告
    ("xingjiu29/BurgerKing", "main", "xingjiu29/BurgerKing"),  # 汉堡王中国去广告
    ("xingjiu29/Cainiao", "main", "xingjiu29/Cainiao"),  # 菜鸟去广告
    ("xingjiu29/CAR-Inc.", "main", "xingjiu29/CAR-Inc."),  # 神州租车去广告
    ("xingjiu29/CHAGEE", "main", "xingjiu29/CHAGEE"),  # 霸王茶姬去广告
    ("xingjiu29/Damai", "main", "xingjiu29/Damai"),  # 大麦去广告
    ("xingjiu29/Dianping", "main", "xingjiu29/Dianping"),  # 大众点评去广告
    ("xingjiu29/Fliggy", "main", "xingjiu29/Fliggy"),  # 飞猪去广告
    ("xingjiu29/foodpanda", "main", "xingjiu29/foodpanda"),  # foodpanda去广告
    ("xingjiu29/Freshippo", "main", "xingjiu29/Freshippo"),  # 盒马去广告
    ("xingjiu29/H-Would-Group", "main", "xingjiu29/H-Would-Group"),  # 华住会去广告
    ("xingjiu29/Haidilao", "main", "xingjiu29/Haidilao"),  # 海底捞去广告
    ("xingjiu29/Hilton", "main", "xingjiu29/Hilton"),  # 希尔顿荣誉客会去广告
    ("xingjiu29/Jin-Jiang-Hotels", "main", "xingjiu29/Jin-Jiang-Hotels"),  # 锦江荟去广告
    ("xingjiu29/KFC", "main", "xingjiu29/KFC"),  # 肯德基去广告
    ("xingjiu29/LuckinCoffee", "main", "xingjiu29/LuckinCoffee"),  # 瑞幸咖啡去广告
    ("xingjiu29/Maoyan", "main", "xingjiu29/Maoyan"),  # 猫眼去广告
    ("xingjiu29/McDonalds", "main", "xingjiu29/McDonalds"),  # 麦当劳去广告
    ("xingjiu29/Meituan-Waimai", "main", "xingjiu29/Meituan-Waimai"),  # 美团外卖去广告
    ("xingjiu29/Meruki", "main", "xingjiu29/Meruki"),  # 挖煤姬去广告
    ("xingjiu29/Paijitang", "main", "xingjiu29/Paijitang"),  # 拍机堂去广告
    ("xingjiu29/PizzaHut", "main", "xingjiu29/PizzaHut"),  # 必胜客去广告
    ("xingjiu29/Poizon", "main", "xingjiu29/Poizon"),  # 得物去广告
    ("xingjiu29/RT-MART", "main", "xingjiu29/RT-MART"),  # 大润发优鲜去广告
    ("xingjiu29/SamsClub", "main", "xingjiu29/SamsClub"),  # 山姆去广告
    ("xingjiu29/Starbucks", "main", "xingjiu29/Starbucks"),  # 星巴克中国去广告
    ("xingjiu29/Taobao", "main", "xingjiu29/Taobao"),  # 淘宝去广告
    ("xingjiu29/Tmall", "main", "xingjiu29/Tmall"),  # 天猫去广告
    ("xingjiu29/Umetrip", "main", "xingjiu29/Umetrip"),  # 航旅纵横去广告
    ("xingjiu29/Walmart", "main", "xingjiu29/Walmart"),  # 沃尔玛去广告
    ("xingjiu29/Xiaoxiang-Supermarket", "main", "xingjiu29/Xiaoxiang-Supermarket"),  # 小象超市去广告
    ("xingjiu29/Youku", "main", "xingjiu29/Youku"),  # 优酷去广告
    ("xingjiu29/Zhihu", "main", "xingjiu29/Zhihu"),  # 知乎去广告
]

AUTHORS = [
    "ACL4SSR", "BiliUniverse", "Cats-Team", "DivineEngine", "DualSubs",
    "Fokit", "Guding88", "KOP-XIAO", "KeLee", "Kelee", "Keywos", "Maasea", "Moli-X",
    "NobyDa", "Peng-YM", "Repcz", "RuCu6", "VirgilClyne", "Yu9191",
    "app2smile", "chavyleung", "chxm1023", "cyz_13724", "ddgksf2013",
    "deezertidal", "evilbutcher", "ios_rule_script", "limbopro",
    "sooyaabo", "wool_scripts", "yqc007", "zqzess", "SynlenceLab", "TG-Twilight", "Hey-sayiwanna", "xingjiu29",
]

MIRROR = "raw.githubusercontent.com/axtyet/OriginGlean/main/upstream"

def build_subs():
    subs = []
    # old Luminous / Quan-X root paths -> upstream/
    for a in AUTHORS:
        for repo in ("Luminous", "Mirror", "Source-Rules", "source-siphon", "vantage", "Quan-X"):
            for kind in ("main/", "blob/main/", "tree/main/"):
                subs.append((f"axtyet/{repo}/{kind}{a}/",
                             f"axtyet/OriginGlean/{kind}upstream/{a}/"))
                subs.append((f"axtyet/{repo}/{kind}{a}",
                             f"axtyet/OriginGlean/{kind}upstream/{a}"))
    for old in ("Luminous", "Mirror", "Source-Rules", "source-siphon", "vantage"):
        subs.append((f"axtyet/{old}/main/Adblock.list",
                     "axtyet/OriginGlean/main/lists/Adblock.list"))
    # renamed repo: old-name links -> OriginGlean
    for old in ("Luminous", "Mirror", "Source-Rules", "source-siphon", "vantage"):
        subs.append((f"axtyet/{old}/", "axtyet/OriginGlean/"))
        subs.append((f"axtyet/{old}@", "axtyet/OriginGlean@"))
        subs.append((f"axtyet/{old}.git", "axtyet/OriginGlean.git"))
    # upstream links -> OriginGlean mirror
    for repo, branch, target in MAPPINGS:
        for b in {branch, "main", "master"}:
            subs.append((f"raw.githubusercontent.com/{repo}/{b}/",
                         f"{MIRROR}/{target}/"))
            subs.append((f"github.com/{repo}/raw/{b}/",
                         f"{MIRROR}/{target}/"))
            subs.append((f"github.com/{repo}/blob/{b}/",
                         f"{MIRROR}/{target}/"))
            for cdn in ("cdn.jsdelivr.net", "fastly.jsdelivr.net",
                        "gcore.jsdelivr.net", "testingcf.jsdelivr.net"):
                subs.append((f"{cdn}/gh/{repo}@{b}/",
                             f"{MIRROR}/{target}/"))
                subs.append((f"{cdn}/gh/{repo}/",
                             f"{MIRROR}/{target}/"))
    subs.append(("xingjiu29.github.io/XinG9/", f"{MIRROR}/xingjiu29/XinG9/"))
    # old mirror layout: XinG9 index was at upstream/xingjiu29/ root
    for f in ("index.html", "app.js", "liquid-glass.js", "data/", "assets/"):
        subs.append((f"axtyet/OriginGlean/main/upstream/xingjiu29/{f}",
                     f"axtyet/OriginGlean/main/upstream/xingjiu29/XinG9/{f}"))
    # longest first so specific paths win
    subs.sort(key=lambda x: -len(x[0]))
    return subs

SUBS = build_subs()

def rewrite_text(text):
    for a, b in SUBS:
        if a in text:
            text = text.replace(a, b)
    return text

def rewrite_tree(root="."):
    changed = 0
    for dirpath, dirs, files in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        if ".git" in dirs:
            dirs.remove(".git")
        if rel == ".github" and "workflows" in dirs:
            dirs.remove("workflows")
        for fn in files:
            path = os.path.join(dirpath, fn)
            if os.path.islink(path):
                continue
            try:
                if os.path.getsize(path) > 20_000_000:
                    continue
                data = open(path, "rb").read()
                if b"\x00" in data[:8192]:
                    continue
                text = data.decode("utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            new = rewrite_text(text)
            if new != text:
                open(path, "w", encoding="utf-8", newline="").write(new)
                changed += 1
    return changed

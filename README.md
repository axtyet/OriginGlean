# OriginGlean

Script 收集：上游仓库镜像，每小时自动同步。脚本内引用链接已统一改写指向本仓库镜像。

## 目录结构

| 路径 | 内容 |
|---|---|
| `upstream/<作者>/` | 上游仓库镜像（见下表） |  |
| `lists/` | 规则列表（`Adblock.list`） |
| `.github/scripts/` | 同步与链接改写脚本 |
| `STRUCTURE.md` | 各上游目录结构说明（用途/子目录/订阅形式） |

引用格式：`https://raw.githubusercontent.com/axtyet/OriginGlean/main/upstream/<作者>/<路径>`

## 同步中的上游（每小时）

| 镜像目录 | 上游仓库 | 用途 |
|---|---|---|
| `upstream/ACL4SSR` | [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | SSR/Clash 去广告与 GFWList 分流规则 |
| `upstream/BOBOLAOSHIV587` | [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules) | Surge/QX/Loon 分流规则、JS 会员解锁脚本与定时任务 |
| `upstream/Cats-Team` | [Cats-Team/AdRules](https://github.com/Cats-Team/AdRules) | 中文区广告/追踪/恶意软件/HTTPDNS/PCDN 拦截列表 |
| `upstream/Fokit` | [FoKit/Scripts](https://github.com/FoKit/Scripts) | 代理工具脚本集合 |
| `upstream/Hey-sayiwanna` | [Hey-sayiwanna/Surge-Modules](https://github.com/Hey-sayiwanna/Surge-Modules) | 四端去广告模块（腾讯视频、微博、京东、淘宝闪购等） |
| `upstream/KOP-XIAO` | [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) | Quantumult X 脚本与配置 |
| `upstream/Kelee` | [fkingikelee/fkikelee](https://github.com/fkingikelee/fkikelee) | Loon 去广告插件与脚本（可莉） |
| `upstream/Maasea` | [Maasea/sgmodule](https://github.com/Maasea/sgmodule) | Surge 模块集合 |
| `upstream/Moli-X` | [Moli-X/Resources](https://github.com/Moli-X/Resources) | Quantumult X / Loon / Surge 配置、重写、脚本、插件 |
| `upstream/NobyDa` | [NobyDa/Script](https://github.com/NobyDa/Script) | iOS 代理工具脚本（Surge/Quantumult X 等） |
| `upstream/Peng-YM` | [Peng-YM/QuanX](https://github.com/Peng-YM/QuanX) | Quantumult X / Loon / Surge / Shadowrocket 脚本 |
| `upstream/Repcz` | [Repcz/Tool](https://github.com/Repcz/Tool) | 代理工具与脚本集合 |
| `upstream/SynlenceLab` | [SynlenceLab/SynlenceRule](https://github.com/SynlenceLab/SynlenceRule) | 自动构建的纯净代理规则集 |
| `upstream/TG-Twilight` | [TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | 秋风广告规则：拦截无良广告的规则集 |
| `upstream/VirgilClyne` | [VirgilClyne/iRingo](https://github.com/VirgilClyne/iRingo) | 解锁 Apple 功能与集成服务（iRingo） |
| `upstream/app2smile` | [app2smile/rules](https://github.com/app2smile/rules) | iOS App 去广告规则 |
| `upstream/chavyleung` | [chavyleung/scripts](https://github.com/chavyleung/scripts) | BoxJs 及脚本 |
| `upstream/evilbutcher` | [evilbutcher/QuantumultX](https://github.com/evilbutcher/QuantumultX) | Quantumult X 代码与脚本 |
| `upstream/ios_rule_script` | [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 分流规则、重写规则及脚本 |
| `upstream/limbopro` | [limbopro/Adblock4limbo](https://github.com/limbopro/Adblock4limbo) | 网页去广告脚本（搜索引擎/视频站等） |
| `upstream/mingforge` | [mingforge/ios-rules](https://github.com/mingforge/ios-rules) | 分流、重写与去广告规则集，多源合并每日更新 |
| `upstream/wool_scripts` | [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | Loon/Surge/Quantumult X 等配置与去广告规则收集 |
| `upstream/xingjiu29` | [xingjiu29/XinG9](https://github.com/xingjiu29/XinG9) | 杏九 Loon/Surge 去广告插件集合（37 个 App） |
| `upstream/yqc007` | [yqc007/QuantumultX](https://github.com/yqc007/QuantumultX) | JavaScript 重写脚本集合 |
| `upstream/zqzess` | [zqzess/rule_for_quantumultX](https://github.com/zqzess/rule_for_quantumultX) | Surge 等代理 App 规则、配置与 JS 脚本 |

## 已停更的镜像（保留，不再同步）

`upstream/DivineEngine`、`upstream/Keywos`、`upstream/RuCu6`、`upstream/sooyaabo`

## 说明

- 本仓库为上游内容的镜像收集，版权归各上游作者所有，使用请遵循上游仓库的许可与说明。
- 同步由 `.github/workflows/Sync_Clone.yml` 每小时执行，逻辑在 `.github/scripts/sync_upstream.py`，链接改写规则在 `.github/scripts/rewrite_refs.py`。

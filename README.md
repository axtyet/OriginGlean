# OriginGlean

Script 收集：上游仓库镜像，每小时自动同步。脚本内引用链接已统一改写指向本仓库镜像。

## 目录结构

| 路径 | 内容 |
|---|---|
| `upstream/<作者>/` | 上游仓库镜像（见下表） |  |
| `lists/` | 规则列表（`Adblock.list`） |
| `.github/scripts/` | 同步与链接改写脚本 |

引用格式：`https://raw.githubusercontent.com/axtyet/OriginGlean/main/upstream/<作者>/<路径>`

## 同步中的上游（每小时）

| 镜像目录 | 上游仓库 | 用途 |
|---|---|---|
| `upstream/ACL4SSR` | [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | SSR/Clash 去广告与 GFWList 分流规则 |
| `upstream/BiliUniverse` | BiliUniverse 的 Global / Universe / Enhanced / Roaming / BoxJs / ADBlock | 哔哩哔哩增强：番剧地区限制解锁、去广告等 |
| `upstream/Cats-Team` | [Cats-Team/AdRules](https://github.com/Cats-Team/AdRules) | 中文区广告/追踪/恶意软件/HTTPDNS/PCDN 拦截列表 |
| `upstream/DualSubs` | DualSubs 的 YouTube / Universal / BoxJs | 双语字幕增强（YouTube 等） |
| `upstream/Fokit` | [FoKit/Scripts](https://github.com/FoKit/Scripts) | 代理工具脚本集合 |
| `upstream/Hey-sayiwanna` | [Hey-sayiwanna/Surge-Modules](https://github.com/Hey-sayiwanna/Surge-Modules) | 四端去广告模块（腾讯视频、微博、京东、淘宝闪购等） |
| `upstream/KOP-XIAO` | [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) | Quantumult X 脚本与配置 |
| `upstream/Kelee` | [fkingikelee/fkikelee](https://github.com/fkingikelee/fkikelee) | Loon 去广告插件与脚本（可莉） |
| `upstream/Maasea` | [Maasea/sgmodule](https://github.com/Maasea/sgmodule) | Surge 模块集合 |
| `upstream/Moli-X` | [Moli-X/Resources](https://github.com/Moli-X/Resources) | Quantumult X / Loon / Surge 配置、重写、脚本、插件 |
| `upstream/NobyDa` | [NobyDa/Script](https://github.com/NobyDa/Script) | iOS 代理工具脚本（Surge/Quantumult X 等） |
| `upstream/Peng-YM` | [Peng-YM/QuanX](https://github.com/Peng-YM/QuanX) | Quantumult X / Loon / Surge / Shadowrocket 脚本 |
| `upstream/Repcz` | [Repcz/Tool](https://github.com/Repcz/Tool) | 代理工具与脚本集合 |
| `upstream/SynlenceLab` | [SynlenceLab/SynlenceRule](https://github.com/SynlenceLab/SynlenceRule)（纯净规则集） | 自动构建的纯净代理规则集 |
| `upstream/TG-Twilight` | [TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | 秋风广告规则：拦截无良广告的规则集 |
| `upstream/VirgilClyne` | [VirgilClyne/iRingo](https://github.com/VirgilClyne/iRingo) | 解锁 Apple 功能与集成服务（iRingo） |
| `upstream/app2smile` | [app2smile/rules](https://github.com/app2smile/rules) | iOS App 去广告规则 |
| `upstream/chavyleung` | [chavyleung/scripts](https://github.com/chavyleung/scripts) | BoxJs 及脚本 |
| `upstream/chxm1023` | chxm1023 的 Rewrite / Advertising / Script_X | 重写规则与脚本（去广告/解锁等） |
| `upstream/ddgksf2013` | ddgksf2013 的 Rewrite / Scripts / Filter / Profile | 重写规则、脚本与过滤器 |
| `upstream/evilbutcher` | [evilbutcher/QuantumultX](https://github.com/evilbutcher/QuantumultX) | Quantumult X 代码与脚本 |
| `upstream/ios_rule_script` | [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 分流规则、重写规则及脚本 |
| `upstream/limbopro` | [limbopro/Adblock4limbo](https://github.com/limbopro/Adblock4limbo) | 网页去广告脚本（搜索引擎/视频站等） |
| `upstream/wool_scripts` | [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | Loon/Surge/Quantumult X 等配置与去广告规则收集 |
| `upstream/yqc007` | [yqc007/QuantumultX](https://github.com/yqc007/QuantumultX) | JavaScript 重写脚本集合 |
| `upstream/zqzess` | [zqzess/rule_for_quantumultX](https://github.com/zqzess/rule_for_quantumultX) | Surge 等代理 App 规则、配置与 JS 脚本 |

| `upstream/xingjiu29/` | [xingjiu29/XinG9](https://github.com/xingjiu29/XinG9) 索引站（`XinG9/`）+ 37 个插件本体仓库（各插件名子目录） | 杏九 Loon/Surge 去广告插件：阿里巴巴、3HK、亚朵、百度地图、首旅如家、汉堡王中国、菜鸟、神州租车、霸王茶姬、大麦、大众点评、飞猪、foodpanda、盒马、华住会、海底捞、希尔顿荣誉客会、锦江荟、肯德基、瑞幸咖啡、猫眼、麦当劳、美团外卖、挖煤姬、拍机堂、必胜客、得物、大润发优鲜、山姆、星巴克中国、淘宝、天猫、航旅纵横、沃尔玛、小象超市、优酷、知乎 |

## 已停更的镜像（保留，不再同步）

`upstream/DivineEngine`、`upstream/Guding88`、`upstream/KeLee`、`upstream/Keywos`、`upstream/RuCu6`、`upstream/Yu9191`、`upstream/cyz_13724`、`upstream/deezertidal`、`upstream/sooyaabo`

## 说明

- 本仓库为上游内容的镜像收集，版权归各上游作者所有，使用请遵循上游仓库的许可与说明。
- 同步由 `.github/workflows/Sync_Clone.yml` 每小时执行，逻辑在 `.github/scripts/sync_upstream.py`，链接改写规则在 `.github/scripts/rewrite_refs.py`。

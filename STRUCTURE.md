# OriginGlean 目录结构说明

> 每个上游镜像目录一份结构说明，方便日后查找。基于 2027-01-01 实际目录树整理；上游改版后结构可能变化，以目录内实际文件为准。
>
> 说明文件放在仓库根目录，不放 `upstream/` 内：每小时同步会覆盖 `upstream/<作者>/` 的内容，放里面的自写文件会被同步删掉/覆盖。

## 通用约定

| 项 | 说明 |
|---|---|
| 镜像位置 | `upstream/<作者>/`，内容与上游仓库对应（脚本内引用链接已改写指向本仓库） |
| 订阅链接形式 | `https://raw.githubusercontent.com/axtyet/OriginGlean/main/upstream/<作者>/<相对路径>` |
| 文件类型速认 | `.plugin` Loon 插件（旧格式）／`.lpx` Loon 插件／`.lsr` Loon 远程规则／`.lcf` Loon 配置／`.sgmodule` Surge 模块／`.snippet` Quantumult X 重写片段／`.conf` QX 重写或配置／`.list` 规则列表／`.js` 脚本／`.css` 网页去广告样式 |
| 同步状态 | 标注「每小时同步」的目录会自动更新；标注「已停更保留」的不再同步，仅留档 |

## 同步中的上游（每小时）

### upstream/ACL4SSR

- **用途**：SSR/Clash 去广告与 GFWList 分流规则（上游 ACL4SSR/ACL4SSR）
- **结构**：

```text
ACL4SSR/
├── Clash/      # Clash 规则：25 个 .list（BanAD、BanEasyList、Apple、ChinaAPP 等）+ 配置模板
├── Acl/        # ACL 规则：banAD.acl、gfwlist-banAD.acl 等 .acl + china_ip_list.txt
├── Tool/       # SwitchyOmega 等工具配置
└── scripts/    # gfwlist_parser.py（生成脚本，非订阅用）
```

- **订阅形式**：规则文件直链，如 `.../upstream/ACL4SSR/Clash/BanAD.list`

### upstream/BOBOLAOSHIV587

- **用途**：Surge/QX/Loon 分流规则、JS 会员解锁脚本与定时任务（上游 BOBOLAOSHIV587/Rules）
- **结构**：

```text
BOBOLAOSHIV587/
├── Surge/        # Surge 分流规则、模块与脚本
├── QuantumultX/  # Quantumult X 分流规则、重写与脚本
├── Loon/         # Loon 插件与脚本
├── JS/           # App 会员解锁脚本合集
├── Task/         # 定时任务脚本
└── Icons/        # 图标资源
```

- **订阅形式**：按客户端目录取文件直链，如 `.../upstream/BOBOLAOSHIV587/Loon/...`

### upstream/Cats-Team

- **用途**：中文区广告/追踪/恶意软件/HTTPDNS/PCDN 拦截列表（上游 Cats-Team/AdRules）
- **结构**：文件基本都在根目录，按客户端分格式

```text
Cats-Team/
├── adblock.txt / adblock_lite.txt / adblock_plus.txt   # AdBlock 格式（完整/精简/Plus）
├── adrules.list / adrules_domainset.txt                 # 通用规则 / 域名集
├── adrules-surge.conf / adrules_surge_domainset.txt     # Surge 格式
├── qx.conf                                              # Quantumult X 格式
├── adrules-mihomo.mrs                                   # Mihomo 二进制规则集
├── adrules-singbox.json / adrules-singbox.srs           # sing-box 格式
├── dns.txt / domain.txt / smart-dns.conf / mosdns_adrules.txt  # DNS 相关
├── rules/jiekouAD.txt                                   # 接口广告规则
└── mod/                                                 # 规则生成模板
```

- **订阅形式**：根目录文件直链，如 `.../upstream/Cats-Team/adrules.list`

### upstream/Fokit

- **用途**：代理工具脚本集合（上游 FoKit/Scripts）
- **结构**：

```text
Fokit/
├── scripts/    # 27 个 .js 脚本（签到、取 Cookie、wskey 等）
├── rewrite/    # 重写入口：.sgmodule（Surge）+ .conf（QX），与 scripts 一一对应
├── boxjs/      # fokit.boxjs.json（BoxJs 订阅）
└── images/     # 图片资源
```

- **订阅形式**：模块/重写直链，如 `.../upstream/Fokit/rewrite/get_jd_wskey.sgmodule`

### upstream/Hey-sayiwanna

- **用途**：四端去广告模块（上游 Hey-sayiwanna/Surge-Modules）
- **结构**：根目录放成品入口，按 App 分子目录放脚本本体

```text
Hey-sayiwanna/
├── *.plugin / *.sgmodule / *.qx.conf   # 根目录成品：京东 JDPure、拼多多 PDDPure、
│                                       # 腾讯视频 TencentVideoAdBlock、微博 WeiboPure、
│                                       # AppleDirect（Apple 直连）等，Loon/Surge/QX 三格式
├── Amap/ AppleNews/ Gongkaoleida/ TaobaoFlash/ TaobaoGlobal/  # 各 App 子目录：
│                                       # .plugin + .sgmodule + .qx.conf + 多版本 .js 脚本
├── JD/ PDD/ TencentVideo/ Weibo/ Xianyu/ Xiaocan/  # 脚本本体（多版本 .js，插件引用最新版）
└── icons/                              # 图标
```

- **订阅形式**：根目录或子目录的 `.plugin`（Loon）/`.sgmodule`（Surge）直链

### upstream/KOP-XIAO

- **用途**：Quantumult X 脚本与配置（上游 KOP-XIAO/QuantumultX）
- **结构**：

```text
KOP-XIAO/
├── QuantumultX_Profiles.conf   # QX 完整配置
├── Q-Search.list               # 搜索规则
├── TikTok_Rewrite.list         # TikTok 重写
├── remote-resource.json        # 远程资源清单
├── Scripts/                    # 23 个 .js（IP 查询、Cron 开关等工具脚本）+ json
├── HotKids-JS/                 # scripts.conf
└── img/ skills/                # 图片 / 技能说明
```

- **订阅形式**：根目录 `.conf`/`.list` 直链

### upstream/Kelee

- **用途**：Loon 去广告插件与脚本（可莉，上游 fkingikelee/fkikelee）
- **结构**：只有两个目录

```text
Kelee/
├── lpx/        # 275 个 .lpx Loon 插件，按 App 命名，如 BaiduMap_remove_ads.lpx
│               # （实际文件名以目录为准，多为 <App>_remove_ads.lpx）
└── Resource/   # 插件引用的脚本资源（按原域名分 github.com / hub.kelee.one /
                # raw.githubusercontent.com 三个子目录，链接已改写指向本仓库）
```

- **订阅形式**：`.../upstream/Kelee/lpx/<插件名>.lpx`

### upstream/Maasea

- **用途**：Surge 模块集合（上游 Maasea/sgmodule）
- **结构**：模块在根目录，脚本按 App 分目录

```text
Maasea/
├── *.sgmodule  # 7 个 Surge 模块：YouTube.Enhance、Bilibili.Helper、WeRead、
│               # KeepAds、SRSS、URLRewrite、Alidns
└── Script/     # 脚本本体，按 App 分：Bilibili、Youtube、WeRead、WeChat、Keep、SRSS、Hptoon、Tools
```

- **订阅形式**：根目录 `.sgmodule` 直链

### upstream/Moli-X

- **用途**：Quantumult X / Loon / Surge 配置、重写、脚本、插件（上游 Moli-X/Resources）
- **结构**：按客户端 + 类型分目录

```text
Moli-X/
├── Loon/           # 35 个 .plugin + 7 个 .list + 子目录（AliYun、Bilibili 等）
├── Surge/          # SurgePRO.conf + Filter/ Module/ Script/
├── QuantumultX/    # QuantumultX.conf + Rewrite/ Rules/
├── Clash/          # Clash.yml 等配置 + Rules/ Script/
├── Rewrite/        # 29 个 .conf 重写（ADBlock、BaiduMap、Cainiao 等）+ Box.json
├── Ruleset/        # 60 个 .list 分流规则（AI、Ads_*、Apple 等）
├── Filter/         # 13 个 .list 过滤规则（ADBlack、Mainland 等）
├── Script/         # 45 个 .js 脚本 + 子目录
├── Sub-Store/      # Sub-Store 相关
└── Icon/           # 图标
```

- **订阅形式**：如 `.../upstream/Moli-X/Loon/<插件>.plugin`、`.../upstream/Moli-X/Ruleset/<规则>.list`

### upstream/NobyDa

- **用途**：iOS 代理工具脚本（上游 NobyDa/Script）
- **结构**：按客户端分入口目录，按功能分脚本目录

```text
NobyDa/
├── Loon/           # 7 个 .plugin（巴哈姆特去广告、签到、取 Cookie、IPA 安装、TF 等）
├── Surge/          # AdRule.list 等规则 + JS/ Module/
├── QuantumultX/    # AdRule.list、Bilibili.list、.snippet、Js.conf 等
├── Stash/          # IPA-Installer.stoverride
├── *-DailyBonus/   # 各 App 签到脚本目录（京东、贴吧、哔哩、携程、爱奇艺、快看、吾爱）
├── Bahamut/ Disney/ TestFlight/ IPA-Installer/ Shortcuts/   # 功能脚本目录
├── Rule-Storage/   # 规则存储脚本
├── Sub-store-parser/ Debug/ Time-based-One-Time-Password/    # 工具
└── NobyDa_BoxJs.json   # BoxJs 订阅
```

- **订阅形式**：如 `.../upstream/NobyDa/Loon/Loon_Bahamut_ADS.plugin`

### upstream/Peng-YM

- **用途**：Quantumult X / Loon / Surge / Shadowrocket 脚本（上游 Peng-YM/QuanX）
- **结构**：

```text
Peng-YM/
├── Tasks/      # 10 个定时任务 .js（签到类）+ box.js.json
├── Tools/      # 11 个工具子目录（AutoPolicy、GistBox、MITM、NextDNS、Panels 等）
├── Rewrites/   # 重写（GithubPrivate、TaoPiaoPiao 等）
└── assets/ demos/   # 资源 / 示例
```

- **订阅形式**：脚本直链，如 `.../upstream/Peng-YM/Tasks/<脚本>.js`

### upstream/Repcz

- **用途**：代理工具与脚本集合（上游 Repcz/Tool）
- **结构**：按客户端分目录，每目录内含配置 + Rules/Script 等子目录

```text
Repcz/
├── Loon/           # Loon.conf + Rules/ Script/
├── Surge/ QuantumultX/ Shadowrocket/ Stash/ Egern/ Surfboard/  # 各客户端配置与规则
├── mihomo/         # Client/ Rules/ Server/
├── sing-box/       # Rules/ + 版本目录
├── GeoIP/          # geoip.mmdb
└── example/        # 示例
```

- **订阅形式**：如 `.../upstream/Repcz/Loon/Loon.conf`

### upstream/SynlenceLab

- **用途**：自动构建的纯净代理规则集（上游 SynlenceLab/SynlenceRule）
- **结构**：

```text
SynlenceLab/
├── Rules/      # 成品规则，按客户端分：Clash、Egern、Loon、QuantumultX、
│               # Shadowrocket、SingBox、Stash（各目录内为对应格式规则文件）
├── source/     # 源规则：AI.list、BlackList.list、China.list、GFW.list、Proxy.list
├── tools/      # 构建脚本（generator.py 等，非订阅用）
└── data/       # 数据/图片
```

- **订阅形式**：`.../upstream/SynlenceLab/Rules/<客户端>/<规则文件>`

### upstream/TG-Twilight

- **用途**：秋风广告规则（上游 TG-Twilight/AWAvenue-Ads-Rule）
- **结构**：

```text
TG-Twilight/
├── AWAvenue-Ads-Rule.txt   # 主规则（AdBlock 格式）
├── Filters/                # 84 个分格式成品：.txt（AdBlock）/.list/.yaml/.conf/
│                           # .module/.rule，按「完整/仅广告/去隐私」等变体命名
└── assets/                 # 资源
```

- **订阅形式**：如 `.../upstream/TG-Twilight/Filters/<规则文件>`

### upstream/VirgilClyne

- **用途**：解锁 Apple 功能与集成服务 iRingo（上游 VirgilClyne/iRingo）
- **结构**：镜像内只有 `WiKi/` 文档目录和 README，iRingo 本体是上游的子模块（.gitmodules），不在镜像内

```text
VirgilClyne/
├── WiKi/       # iRingo 使用文档
└── README.md   # 入口说明（插件/模块链接见上游 README）
```

- **订阅形式**：无直接订阅文件，看 WiKi/上游说明

### upstream/app2smile

- **用途**：iOS App 去广告规则（上游 app2smile/rules）
- **结构**：按类型分四个目录，同一 App 多格式对应

```text
app2smile/
├── plugin/     # 10 个 Loon .plugin（bilibili、tieba、zhihu、spotify、qidian 等）
├── module/     # Surge .sgmodule / QX .conf / Stash .stoverride / .module
├── rule/       # 7 个 .list 规则（ad、bilibili-ad、tieba-ad、zhihu-ad 等）
└── js/         # 23 个 .js 脚本本体
```

- **订阅形式**：如 `.../upstream/app2smile/plugin/bilibili.plugin`

### upstream/chavyleung

- **用途**：BoxJs 及脚本（上游 chavyleung/scripts）
- **结构**：根目录放 BoxJs 本体与各客户端入口，按 App 分 57 个脚本目录

```text
chavyleung/
├── chavy.box.js / Env.js            # BoxJs 本体 / 脚本运行环境
├── *.conf                           # QX/Loon 的 Cookie 与 Task 入口配置
├── surge.cookies.sgmodule / surge.tasks.sgmodule   # Surge 入口
├── box/                             # BoxJs 页面与订阅（chavy.boxjs.json）
└── <App>/                           # 57 个 App 目录（bilibili、jd、meituan、tieba、
                                     # ithome、neteasemusic、ximalaya 等），每目录内
                                     # 通常为 <App>.js + <App>.cookie.js + README.md；
                                     # achived/ 为已归档脚本
```

- **订阅形式**：入口配置直链，或单个脚本 `.../upstream/chavyleung/<App>/<App>.js`

### upstream/evilbutcher

- **用途**：Quantumult X 代码与脚本（上游 evilbutcher/QuantumultX）
- **结构**：入口配置在根目录

```text
evilbutcher/
├── QuantumultX.rewrite.conf / QuantumultX.task.conf   # QX 重写 / 任务入口
├── Loon.scripts.conf                                  # Loon 入口
├── Surge.cookies.sgmodule / Surge.tasks.sgmodule      # Surge 入口
├── evilbutcher.boxjs.json                             # BoxJs 订阅
├── check_in/    # 17 个签到脚本子目录（appstore、glados 等）
├── remove_ad/   # 去广告脚本（7 个 .js）
└── profiles/    # Loon/QuantumultX/Surge 配置模板
```

- **订阅形式**：根目录入口文件直链

### upstream/ios_rule_script

- **用途**：分流规则、重写规则及脚本（黑矩阵，上游 blackmatrix7/ios_rule_script）
- **结构**：按类型分目录，目录内再按客户端分

```text
ios_rule_script/
├── rule/       # 分流规则：AdGuard、Clash、Loon、QuantumultX、Shadowrocket、Surge
├── rewrite/    # 重写规则：Loon、QuantumultX、Shadowrocket、Stash、Surge
├── script/     # 脚本（applestore、luka、magicjs、quora 等）+ boxjs.json、gallery.json
├── external/   # 外部引用规则（按客户端分）
├── source/     # 源文件（javascript、rewrite、rule）
├── blank/      # 空白占位文件（blank.gif、blank.json 等，规则引用用）
└── icon/       # 图标
```

- **订阅形式**：如 `.../upstream/ios_rule_script/rule/Loon/<规则文件>`

### upstream/limbopro

- **用途**：网页去广告脚本（上游 limbopro/Adblock4limbo）
- **结构**：成品入口在根目录

```text
limbopro/
├── Adblock4limbo.*     # 主规则多格式：.conf/.list/.module/.sgmodule/.weblist
├── Google.sgmodule / YouTubeAds.* / Zhihu.conf / contentFarm.conf   # 专项规则
├── CSS/                # 99 个站点去广告 .css
├── Adguard/            # AdGuard 脚本与用户脚本（.js）
├── Clash/ QuantumultX/ Shadowrocket/ Surge/   # 各客户端 rewrite/ rule/
├── rule/               # 按客户端分的规则
└── snippets/           # 规则片段
```

- **订阅形式**：根目录成品直链，如 `.../upstream/limbopro/Adblock4limbo.sgmodule`

### upstream/mingforge

- **用途**：分流、重写与去广告规则集（Ordiluna，多源合并、每日自动更新，支持 QX/Loon/Surge/Mihomo 等 11 个客户端；上游 mingforge/ios-rules）
- **结构**：文件量大（约 2.6 万文件），按类型与客户端分目录

```text
mingforge/
├── rule/       # 分流规则：按客户端分子目录（Loon/QuantumultX/Surge/Mihomo/Clash/
│               #   Shadowrocket/Stash/SingBox/Egern/AdGuard/Anywhere/Surfboard/Extra），
│               #   每客户端下按服务分文件（Loon 约 700 项）；rule/Clash 为 Mihomo 兼容目录
├── rewrite/    # 重写/去广告入口：约 800 个 .snippet/.conf（按 App 分），另有 Egern/
├── filter/     # 拦截规则列表：约 269 个 .list（按站点/App 分）
├── scripts/    # 脚本本体：大量 .js（去广告/签到/Cookie 等），rewrite 内引用此处
├── icons/      # 图标合集订阅：19 个 .json
├── custom/     # 自定义规则示例（Example.list）
├── docs/       # 搜索订阅站点文件（index.html/index.json）
└── tools/ tests/  # 规则生成/转换工具与测试（非订阅用）
```

- **订阅形式**：文件直链，如 `.../upstream/mingforge/rule/Loon/<服务>/...`、`.../upstream/mingforge/rewrite/<App>.snippet`；脚本引用链接已改指本仓库。注意上游文件多、含大小写近似名，Mac 本地克隆可能 checkout 失败，订阅直链不受影响

### upstream/wool_scripts

- **用途**：Loon/Surge/Quantumult X 等配置与去广告规则收集（上游 fmz200/wool_scripts）
- **结构**：按客户端分目录

```text
wool_scripts/
├── Loon/           # config/ plugin/ rule/ script/
├── Surge/          # Surge 配置与模块
├── QuantumultX/    # config/ filter/ rewrite/ scripts/ tasks/
├── Shadowrocket/   # config/ module/
├── Stash/ Egern/ ProxyPin/ Scripting/   # 其他客户端
├── Scripts/        # 脚本库：44 个 .js + 59 个子目录
├── boxjs/          # fmz200_boxjs.json
└── db/ icons/ pic/ tools/   # 数据/图标/工具
```

- **订阅形式**：如 `.../upstream/wool_scripts/Loon/plugin/<插件文件>`

### upstream/xingjiu29

- **用途**：杏九 Loon/Surge 去广告插件集合，37 个 App（上游为 37 个独立仓库，索引站 xingjiu29/XinG9）
- **结构**：每个 App 一个目录，目录内是该 App 的全部格式文件

```text
xingjiu29/
└── <App>/      # 37 个 App 目录：BaiduMap、Taobao、Tmall、Zhihu、Youku、Meituan-Waimai、
                # Cainiao、Dianping、LuckinCoffee、KFC、McDonalds、Starbucks 等
                # 每目录通常含：<App>.plugin（Loon）、<App>.sgmodule（Surge）、
                # <App>.snippet（QX）、<App>.js（脚本本体）、README.md、图标
```

- **订阅形式**：如 `.../upstream/xingjiu29/BaiduMap/BaiduMap.plugin`

### upstream/yqc007

- **用途**：JavaScript 重写脚本集合（上游 yqc007/QuantumultX）
- **结构**：脚本平铺在根目录

```text
yqc007/
├── *.js        # 156 个重写脚本，按 App 命名（多为 <App>Crack.js / <App>VipCrack.js）
├── Script/     # 哔哩哔哩相关模块/配置（.sgmodule/.conf/.snippet）
└── Purity/     # 纯净类脚本
```

- **订阅形式**：脚本直链 `.../upstream/yqc007/<脚本>.js`（需配合重写规则引用）

### upstream/zqzess

- **用途**：Surge 等代理 App 规则、配置与 JS 脚本（上游 zqzess/rule_for_quantumultX）
- **结构**：按客户端分目录

```text
zqzess/
├── Loon/           # zqzess_Loon.conf + Plugin/ Rewrite/ js/
├── Surge/          # zqzess_surge.conf + List/ Module/
├── QuantumultX/    # zqzess.conf、zqzess_lite.conf + rewrite/ rules/ snippet/ task/
├── Shadowrocket/   # 配置 + module/
├── Stash/          # zqzess_clash_ios.yaml + override/ ruleList/
├── Clash/          # Clash 配置 yaml + filter/
├── AdguardHome/    # AdGuard Home 规则 txt
├── Scriptable/     # Scriptable 脚本
└── factory/ js/    # 生成工具 / 脚本
```

- **订阅形式**：如 `.../upstream/zqzess/Loon/zqzess_Loon.conf`

## 已停更的镜像（保留，不再同步）

### upstream/DivineEngine

- **用途**：神机规则（Clash/Quantumult/Surge 分流与重写）
- **结构**：

```text
DivineEngine/
├── Clash/RuleSet/          # Clash 规则集
├── Quantumult/             # Inbound.conf、Outbound.conf + Filter/ Rewrite/
└── Surge/                  # Inbound.conf、Outbound.conf + Module/ Rewrite/ Ruleset/
```

### upstream/Keywos

- **用途**：Loon/Surge 插件、模块与脚本收集
- **结构**：

```text
Keywos/
├── loon/       # 11 个 Loon .plugin + 脚本
├── module/     # 21 个 Surge .sgmodule
├── JS/         # 41 个 .js 脚本
├── script/     # 按功能分的脚本子目录
├── Scripting/ S/   # Scripting App 脚本
├── conf/       # 配置与 mmdb
└── *.list      # 根目录规则列表（cn、geo、gpt、us 等）+ key.mmdb
```

### upstream/RuCu6

- **用途**：Quantumult X 规则、重写与脚本
- **结构**：

```text
RuCu6/
├── QuantumultX.conf    # QX 配置入口
├── Rules/              # 15 个 .list 规则
├── Rewrites/           # 10 个 .conf 重写
├── Scripts/            # 33 个 .js + 子目录
├── Css/                # 33 个站点去广告 .css
├── Files/              # mobileconfig 描述文件等
└── Icons/              # 图标
```

### upstream/sooyaabo

- **用途**：Loon 插件、规则与配置
- **结构**：

```text
sooyaabo/
├── Plugin/     # 95 个 .lpx Loon 插件
├── Rule/       # 21 个 .lsr Loon 远程规则（AI、Apple、AdBlockLoon 等）
├── Config/     # 4 个 .lcf Loon 配置
├── Script/     # 50 个脚本子目录（按 App 分）
├── GeoData/    # mmdb 地理数据库
└── JQLang/ vercel/ Icon/   # 其他
```

## 仓库自身目录

| 路径 | 内容 |
|---|---|
| `upstream/<作者>/` | 上游镜像（见上） |
| `lists/` | 自维护规则列表（`Adblock.list`） |
| `.github/scripts/` | 同步与链接改写脚本（`sync_upstream.py`、`rewrite_refs.py`） |
| `.github/workflows/` | 每小时同步工作流 `Sync_Clone.yml` |
| `README.md` | 仓库索引（镜像目录/上游/用途总表） |
| `STRUCTURE.md` | 本文件（各目录结构说明） |

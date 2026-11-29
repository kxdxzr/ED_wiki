---
tags: [entity, tools, community, reference]
type: entity
---

# 第三方工具与资源 (Tools & Resources)

## 概述

精英：危险的大量深度机制依赖社区开发的第三方工具来高效运作。本页面汇总了在 wiki 各页面中被频繁引用但从未集中介绍的核心工具和资源。熟练使用这些工具是高效进行BGS和殖民操作的基础。

## 必备工具

### Inara.cz
- **网址**: [inara.cz/elite](https://inara.cz/elite/)
- **常用直达**: [工程师](https://inara.cz/elite/engineers/) · [材料](https://inara.cz/elite/materials/) · [贸易路线](https://inara.cz/elite/trade-routes/) · [星系搜索](https://inara.cz/elite/starsystems/) · [中队](https://inara.cz/elite/squadrons/)
- **用途**: 综合数据库——搜索星系、派系、商品、贸易路线、工程师需求、材料、中队管理
- **核心功能**:
  - 派系概览与"快速变动者"列表（BGS日常扫描核心依据）
  - 贸易路线规划（数据→贸易路线，设置利润/距离/需求筛选）
  - 工程师需求查询
  - 承包商订单发布

**账号配置（BGS 社区常见要求）**：

1. **注册并验证**：在 Inara 创建账号，进入“指挥官 > 指挥官设置”链接你的 Frontier 账号，成功后页面会显示“Your game account is linked and verified”；再到“指挥官 > 概览”点“导入游戏数据”。
2. **隐私设置**：进入“指挥官 > 指挥官设置 > 隐私设置”，把**航行日志、任务日志、战斗日志、当前位置**四项可见性改为**仅中队成员可见**（Squadron members）。多数中队对此有硬性要求，以防敌对小号渗透；未加入中队时可先加入后再改。
3. **EDMC 上报**：在“指挥官 > 指挥官设置 > API 设置”生成 Inara API 密钥，立即复制；打开 EDMC → 文件 > 设置 > Inara 标签页，粘贴密钥、登录 Inara 凭据并点“更新”验证位置上报（见下方 EDMC）。
4. **秘密行动**：部分玩家团体会要求在执行低调任务期间**暂停**数据上传工具；若某团体完全排斥第三方工具，考虑换团体。

> 来源：[[source-ed-bgs-guide]] 第二步“确保你的 Inara 个人资料安全”与第三步“准备好工具”。

### ED Market Connector (EDMC)
- **网址**: [github.com/EDCD/EDMarketConnector](https://github.com/EDCD/EDMarketConnector)
- **用途**: 自动将游戏内数据（市场、船坞、星系）实时上报到 Inara、EliteBGS、EDSM 等数据库
- **配置**: 安装后在设置中填入 Inara API 密钥
- **注意**: 部分秘密BGS行动可能要求暂停使用

### Spansh
- **网址**: [spansh.co.uk](https://spansh.co.uk/)
- **常用直达**: [贸易路线](https://spansh.co.uk/trade) · [殖民规划](https://spansh.co.uk/colonisation) · [Road to Riches](https://spansh.co.uk/riches) · [舰队航母路线](https://spansh.co.uk/fleet-carrier)（可选 **Player Carrier / Squadron Carrier**，后者按 mass 15,000 t / capacity 60,000 t 计算氚消耗） · [星系搜索](https://spansh.co.uk/search)
- **核心工具**:
  - **贸易路线规划**: 寻找当前最优贸易路线
  - **殖民搭桥规划 (Colonization Plotter)**: 设计向远方星系的搭桥链
  - **财富之路 (Road to Riches)**: 生成高价值探索路线——快速获取探索数据的首选工具

### Coriolis / EDSY
- **网址**: [coriolis.io](https://coriolis.io) / [edsy.org](https://edsy.org)（旧 `coriolis.edcd.io` 域名已失效）
- **用途**: 飞船配置模拟器——在购买和改造前模拟飞船各项性能
- EDSY提供更详细的能量/热量数值计算

## 探索工具

| 工具 | 用途 |
|:---|:---|
| **[Elite Observatory](https://observatory.xjph.net/)**（含 [BioInsights](https://edjp.colacube.net/observatory) 插件） | 外星生物学识别、高价值生物自动筛选 |
| **[Exploration Buddy (EDEB)](https://www.panostrede.de/EDEB/)** | 探索辅助、首次发现追踪 |
| **[EDDiscovery](https://github.com/EDDiscovery/EDDiscovery)** | 船长日志+3D星图。50+面板追踪旅行/战斗/贸易/等级。语音输出+识别 |
| **[SRV Survey](https://github.com/njthomson/SrvSurvey)** | 地表探索叠加层——有机体采样、经纬导航、Guardian 遗址、探索估值等，详见下方功能详解 |
| **[EDSM (Elite Dangerous Star Map)](https://www.edsm.net/)**（[星系搜索](https://www.edsm.net/en/search/systems) / [路线规划](https://www.edsm.net/en/route) / [远征](https://www.edsm.net/en/expeditions)） | 星系数据库、远征日志、社区活动 |
| **[EDISON](https://forums.frontier.co.uk/threads/e-d-i-s-o-n-orbital-and-surface-navigation-waypoints.372326/)**（[EDCodex](https://edcodex.info/?m=tools&entry=431)，论坛发布帖） | 行星坐标导航——读取 Journal 的坐标/朝向/高度，计算到 waypoint 的轨道或地表航线；语音播报+游戏内 overlay，可导入坐标表。Horizons 时代工具（v5.1，2019），新版本兼容性需自行验证 |

### SRV Survey 功能详解

> 来源：[SRV Survey GitHub](https://github.com/njthomson/SrvSurvey) / [项目 Wiki](https://github.com/njthomson/SrvSurvey/wiki)（GPL-3.0，独立第三方工具）。原理：读取 PC 版游戏写入的 Journal 日志，按事件在游戏画面上叠加窗口并实时更新；多数功能全自动，启动后无需操作，窗口在相关事件触发时出现、不再需要时自动关闭，各窗口可在设置里单独关闭。安装：推荐 Microsoft Store 签名版（更新较慢但更稳）；GitHub Releases 未签名版更新频繁（解压运行 setup.exe，升级需先手动卸载旧版，但保留设置与调查数据）；也可直接解压运行 exe（Downloads 目录可能被防火墙/杀软拦截）。

| 功能 | 说明 |
|------|------|
| 外生物学扫描 | 记录每次有机体扫描位置与 CCR（下次采样所需距离），追踪预计收益；可用游戏内本地消息命令 `+tus` / `+bac` 等按属名前缀添加命名追踪点（每名最多 4 个、按距离排序），`-<名>` / `=<名>` / `--<名>` / `---` 分别删除最近 / 最远 / 该组全部 / 所有组 |
| 物种预测 | 到访行星前预估可能出现的有机信号类型 |
| 地面坐标导航 | 设置目标经纬度后，靠近可着陆天体时出现距离与朝向箭头（相对当前船头方向；接近时变黄，提示进入轨道滑翔） |
| Guardian 遗址 | 追踪已访问区域和物品位置，提供**交互式地图**；支持设定站点类型（Alpha/Beta/Gamma）、遗物塔朝向、备注、航拍辅助与截图整理 |
| Ram Tah 任务助手 | 显示任务所需日志与材料，用交互式地图指引正确的碑柱 |
| 探索收益 | 扫描时实时显示探索/生物收益估值，追踪飞行距离，在星图之外查看行星详情 |
| 范围搜索 | 球形搜索（设定中心星系与半径，星图叠加窗口显示目标是否在范围内）；盒状（boxel）搜索标注为开发中 |
| 人类定居点地图 | 交互地图标出建筑与 POI（警报控制台、数据端口、医疗包、电池等） |
| 截图整理 | Guardian 站点截图自动加站点编号 / 经纬度 / 朝向水印并写入文件名；航拍辅助帮助从固定高度拍整站，按 Alpha / Beta / Gamma 分文件夹；Alpha 站点可旋转以适配横屏截图的竖构图 |
| 消息命令 | 游戏内本地聊天发命令控制：`.target here/on/off`、`.note`、`.site`、`.heading`、`.tower`、`.empty`、`.aerial`、`.map`、`.aim`、`.kill`；Canonn Landscape 远征另有 `.submit` / `.nextSystem` |
| 其他 | 项目 Wiki 另列 Colonisation System Update Tool、Codex Bingo、自定义叠加层位置、搜索空间等页面 |

## 语音与 AI 助手

| 工具 | 用途 |
|:---|:---|
| **[EDCoPilot](https://www.razzafrag.com/)** | 全功能虚拟助手——30+面板、书签管理、路线规划、VR支持(可在头显内固定UI) |
| **[COVAS:NEXT](https://ratherrude.github.io/Elite-Dangerous-AI-Integration/)** | AI飞船电脑——视觉能力、持久记忆、LLM支持。TOS合规 |
| **[Voice Attack](https://voiceattack.com/) + [HCS Voice Packs](https://www.hcsvoicepacks.com/)** | 语音控制飞船——专业语音包(William Shatner/Brent Spiner等) |
| **[EDDI](https://github.com/EDCD/EDDI)** | 事件语音播报（跳跃/停靠/探索/任务等）、TTS 语音与人格脚本、VoiceAttack 集成；监控材料/货舱/任务/航母/导航，并向 EDDN/EDSM/Inara 上报。5.x 需 VoiceAttack 2 |

## 工程与材料工具

| 工具 | 用途 |
|:---|:---|
| **[Odyssey Materials Helper (EDOMH)](https://github.com/jixxed/ed-odyssey-materials-helper)**（[官网](https://edomh.nl)） | 读取 Journal 实时追踪 Odyssey+Horizons 材料——套装/武器改装需求、工程师解锁、蓝图/任务/定居点掉落；支持配装模拟、航母订单与库存、EDSY wishlist 导入、数据终端 overlay |
| **[EDEngineer](https://github.com/msarilar/EDEngineer)**（已归档） | 追踪飞船材料/数据/货物——工程升级管理 |

## 战斗与任务工具

| 工具 | 用途 |
|:---|:---|
| **[OD Elite Tracker](https://github.com/WarmedxMints/ODEliteTracker)** | 战斗/任务追踪——Pirate Massacre、贸易任务、殖民仓库进度、BGS、Powerplay、采矿会话与航母。是 **ODMissionStacker / Massacre Stack Manager** 的继任者（旧项目 2025-10-23 归档） |
| **[EDTools PvE](https://edtools.cc/pve)** | 查询只向单一目标星系发布海盗 Massacre 任务的源星系，按参考星系与半径筛选，规划叠任务 |
| **[I.N.T.R.A.](https://iniv.space/intra/)**（[EDCodex](https://edcodex.info/?m=tools&entry=571)） | 赏金猎人任务/目标星系配对——按有用派系数、超巡距离、CNB/RES 与 Powerplay 效果排序；含 EDMC 插件与赏金统计 |

> Massacre 叠任务的机制（击杀优先计入最早接受的任务）见 [[missions#暗杀与屠杀]]；猎场与赏金见 [[bounty-hunting]]。

## 视觉、HUD 与 VR

| 工具 | 用途 |
|:---|:---|
| **[EDHM UI](https://github.com/BlueMystical/EDHM_UI)** | EDHM HUD 颜色模组的图形界面——内置最新 EDHM、社区主题、Horizons/Odyssey 兼容，可按元素调色（夜视/护盾/热信号等） |
| **[Touch Portal](https://www.touchportal.com/)** | 将手机/平板当宏按键面板使用 |
| **[ICARUS Terminal](https://github.com/iaincollins/icarus)** | 终端风格沉浸式仪表盘——JavaScript可定制 |

## 轻型 / 配套工具

| 工具 | 用途 |
|:---|:---|
| **[EDDLite](https://github.com/EDDiscovery/EDDLite)** | 轻型日志读取器——Inara/EDSM/EDDN 集成 |
| **[Trade Computer Extension Mk.II](https://forums.frontier.co.uk/threads/trade-computer-extension-mk-ii.223056/)**（论坛发布帖） | 多功能交易/探索 HUD 叠加层 |
| **[EliteMining](https://github.com/Viper-Dude/EliteMining)** | 采矿伴侣——实时会话追踪+61,000+预载热点位置 |

## BGS与势力工具

| 工具 | 用途 |
|:---|:---|
| **[EliteBGS](https://elitebgs.app/)** | BGS数据分析、派系追踪（注：Web版本核心仓库最后更新2023年11月，依赖已关闭的EDDB。考虑使用更活跃的**BGS-Tally**替代） |
| **[Colonia Census](https://cdb.sotl.org.uk/)** | 详细的BGS行动效果数据库 |
| **[BGS-Tally](https://github.com/aussig/BGS-Tally)**（Aussi's BGS Tally） | 个人BGS活动记录与汇报（EDMC 插件） |
| **[Novaforce BGS Guide](https://novaforce.com/guides/bgs/)** | BGS参考资源（另有 [PDF 版](https://sinc.science/bgsguide.pdf)） |
| **[Remlok Industries BGS Guide](http://en.remlok-industries.fr/the-background-simulation-guide-elite-dangerous/)** | BGS参考（最近更新2020年2月，缺乏Odyssey/PP2.0/殖民覆盖。建议补充使用sinc.science 2025版） |

## 殖民工具

| 工具 | 用途 |
|:---|:---|
| **[Raven Colonial](https://ravencolonial.com/)** | 网页星系规划工具 |
| **[DaftMav's Spreadsheet](https://docs.google.com/spreadsheets/d/1jsZOzNJSnPIWlU88puOc9gQXvsw-MGp8meoQ6k-Yj-Y)** | 殖民模拟电子表格 |
| **[Ian Doncaster's Hybrid Market Planner](https://cdb.sotl.org.uk/specialisation/hybrid)** | 复合经济市场规划 |
| **[殖民物流需求统计表](https://www.kdocs.cn/l/ces2uv6wMNji)** | 中文社区半自动建材规划 |

## 承包商与货运社区

| 组织 | 服务 | 平台 |
|:---|:---|:---|
| **[SCCN](https://sccn.space/)** (System Colonization Contractors) | 殖民承包建设 | 官网 |
| **F.R.E.I.G.H.T.** | 货运服务 | Discord |
| **[Operation Ida](https://www.operationida.com/)** | 大规模空间站修复/建设 | 官网 |
| **CTN** (Colonizers Trade Network) | 殖民贸易网络（公开文档有限，可能与SCCN重叠） | Discord |
| **FCOC** (Fleet Carrier Owners Club) | 航母服务交易，另提供**免费航母班车**：搭便车往返 Bubble ↔ Colonia / Beagle Point 等远方（Discord 的 Live Departures 频道有班次表，绝大多数免费、欢迎氚捐赠；常配船坞与配船服务）；另有氚补给/救援 | [r/FCOC](https://www.reddit.com/r/FCOC/) / [Discord](https://discord.gg/fcoc) |
| **[PTN](https://pilotstradenetwork.com/)** (Pilots Trade Network) | 贸易网络，货运/承包订单主要在其 Discord 频道发布 | 官网 / [Discord](https://discord.gg/ptn) |

> 玩家雇佣运殖民建材的订单**主要来自各组织的 Discord 频道**（如 [PTN Discord](https://discord.gg/ptn)、F.R.E.I.G.H.T.、SCCN 等）；加入组织 Discord 后看对应货运/承包频道。国内社区也通过各大精英危险 QQ/微信群发布订单。常见报价约 **20,000–100,000 Cr/吨**，按距离浮动（用户口径）；旧记录写“中文社区 100,000–200,000 Cr/吨”，但用户更正上限**到不了 200,000 Cr/吨**，实际约 ≤100,000 Cr/吨。英文社区 PTN 标准最低约为 10,000 Cr/吨。利润率随供需大幅波动。

## 救援、反异形与开发社区

| 组织 | 服务 | 网址 |
|:---|:---|:---|
| **Fuel Rats** | 全银河免费燃料救援——耗尽燃料时按官网流程呼叫 | [fuelrats.com](https://fuelrats.com/) |
| **Hull Seals** | 船体/座舱/SRV 维修救援，与 Fuel Rats 互补 | [hullseals.space](https://hullseals.space/) |
| **AXI** (Anti-Xeno Initiative) | 反 Thargoid 战术、配装与社区枢纽 | [antixenoinitiative.com](https://antixenoinitiative.com/) · [AXI Wiki](https://wiki.antixenoinitiative.com/) |
| **EDCD** (Elite Dangerous Community Developers) | EDMC、EDDI、EDDiscovery、EDDLite 等开源工具的 GitHub 组织 | [github.com/EDCD](https://github.com/EDCD) |

## BGS外交平台

| 平台 | 用途 |
|:---|:---|
| **ED BGS Discord** | BGS争端与外交协调的首要地点 |
| **南境外交 (Southern Edge Diplomacy)** | 特定区域外交 |
| **各势力Discord** | 势力范围内的派系协调 |

## 常用网页与参考站点

| 站点 | 内容 |
|:---|:---|
| **[EDSM](https://www.edsm.net/)** | 星系/站点数据库、路线规划、远征日志、社区活动 |
| **[Inara](https://inara.cz/elite/)** | 综合数据库、贸易路线、工程师与材料查询（见上方必备工具） |
| **[Spansh](https://spansh.co.uk/)** | 贸易/殖民/探索路线规划（见上方必备工具） |
| **[Elite Dangerous Wiki (Fandom)](https://elite-dangerous.fandom.com/)** | 基础游戏信息 |
| **[EDCodex](https://edcodex.info/)** | 第三方工具目录——按类别索引官网/GitHub 与下载链接 |
| **[EDAstro](https://edastro.com/)** | 星系、探索路线与社区数据可视化 |
| **[Canonn Research](https://canonn.science/)** | 外星生物、Thargoid、Guardian 研究数据库 |
| **[Frontier Forums](https://forums.frontier.co.uk/)** | 官方论坛——公告、更新讨论、工具发布帖 |
| **[Elite Dangerous 官网](https://www.elitedangerous.com/)** | 官方新闻、更新公告、购买入口 |
| **[Galnet](https://www.elitedangerous.com/news/galnet)** | 官方新闻与银河事件 |
| **[Frontier Issue Tracker](https://issues.frontierstore.net/)** | 官方问题追踪——提交/确认 bug |
| **[Novaforce BGS](https://novaforce.com/guides/bgs/)** | BGS指南与冲突规则表 |
| **[Remlok Industries](http://en.remlok-industries.fr/the-background-simulation-guide-elite-dangerous/)** | BGS状态参考 |
| **[r/EliteDangerous](https://www.reddit.com/r/EliteDangerous/)** | Reddit主社区 |
| **[r/EliteMiners](https://www.reddit.com/r/EliteMiners/)** | 采矿专版（采矿船配置与市场分析） |
| **[r/EliteOutfitters](https://www.reddit.com/r/EliteOutfitters/)** | 飞船配置讨论 |

## 相关页面

- [[new-player-guide]] — 新手入门（含基本工具推荐）
- [[player-groups]] — 知名玩家组织、PMF 与招募渠道
- [[bgs-manipulation]] — BGS日常操作中如何利用这些工具
- [[colonization-planning]] — 殖民规划工具使用
- [[trade-optimization]] — 贸易工具与社区承包商
- [[diplomacy]] — 外交平台列表
- [[engineering]] — 使用Inara查询工程师需求
- [[source-ed-bgs-guide]] — BGS指南的参考书目附录
- [[source-ed-colonization-guide]] — 殖民手册的链接与资源附录
- [[source-ed-steam-beginner-guide]] — Steam 新手教学

## 来源

- [[source-ed-bgs-guide]] — BGS 指南（"BGS必备的互联网资源与软件工具箱"章节）
- [[source-ed-colonization-guide]] — 殖民手册（附录B链接和资源）
- [[source-ed-steam-beginner-guide]] — Steam 新手教学（工具推荐分散在各章中）

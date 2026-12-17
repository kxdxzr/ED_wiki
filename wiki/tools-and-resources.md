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
- **常用直达**: [贸易路线](https://spansh.co.uk/trade) · [殖民规划](https://spansh.co.uk/colonisation) · [财富之路（Road to Riches）](https://spansh.co.uk/riches) · [舰队航母路线](https://spansh.co.uk/fleet-carrier)（可选 **Player Carrier / Squadron Carrier**，后者按 mass 15,000 t / capacity 60,000 t 计算氚消耗） · [星系搜索](https://spansh.co.uk/search)
- **核心工具**:
  - **贸易路线规划**: 寻找当前最优贸易路线
  - **殖民搭桥规划 (Colonization Plotter)**: 设计向远方星系的搭桥链
  - **财富之路 (Road to Riches)**: 生成高价值探索路线——快速获取探索数据的首选工具

### Coriolis / EDSY
- **网址**: [coriolis.io](https://coriolis.io) / [edsy.org](https://edsy.org)（旧 `coriolis.edcd.io` 域名已失效）
- **用途**: 飞船配置模拟器——在购买和改造前模拟飞船各项性能
- EDSY提供更详细的能量/热量数值计算

## 综合筛选：Elite Dangerous Filter

> **本库维护者 CMDR kxdxzr 开发的社区工具**，与 Frontier 无关。[GitHub](https://github.com/kxdxzr/Elite_dangerous_Filter) · [Releases](https://github.com/kxdxzr/Elite_dangerous_Filter/releases/latest)（GPL-3.0-only；早期 MIT 授权仍有效）。Windows x64 EXE 可直接下载（版本号见上方 Releases 链接），**无需安装 Python 或 API 密钥**；也可 Python 3.10+ 从源码运行（`python filter_gui.py`，仅需 tkinter）。未签名，Windows 可能提示 Unknown publisher / SmartScreen——请从项目 release 页下载并用 `certutil -hashfile EliteDangerousFilter.exe SHA256` 对照 `SHA256SUMS.txt`。数据目录 `%LOCALAPPDATA%\EliteDangerousFilter`，升级前先备份（beta 与 stable 共用该目录）。

| 功能 | 说明 |
|------|------|
| 自由组合条件筛选 | 以多个参考星系的距离、交集与外部范围，叠加站点设施、经济、派系与数据新鲜度；**同行内多项为 OR、不同行为 AND**；模块按已确认的 class/rating 组合筛选；行星与独立环带分组、站点/派系数量、最近有人星系距离等条件可组合 |
| 满配站点查询 | 按已知目录核对**同一站点**是否同时有全部所需模块（含折扣、AX、Universal 控制器、Merc、舰船/装甲、Guardian 经纪人要求）；**排除航母与 要塞航母（Stronghold Carrier）** |
| 工程师沿途采购 | 为每件物品单独指定规格，找一座能一次买齐、**且在你前往 25 位飞船工程师的路上**的站点；可比较停机坪、到达距离、数据新鲜度与折扣 |
| 殖民候选 | 按区域、邻近有人空间、价值、行星与环带筛选零人口、明确无许可、无站点的星系。**注意**：当前"无站点"检查仍包含普通航母（只排除纯航母星系），不支持建造槽位计数；候选不等于一定可宣称 |
| 海盗猎场（测试中） | 结合 EDTools 任务配对与站点记录、Spansh 派系/控制势力、源站可达性与目标环带；最小任务派系数设为 0 可查任务目录外的 RES 星系。**不是实时任务板** |
| 稀有商品目标 | 142 个来源条目 / 138 个星系，按星系分组并按关联势力筛选，另有实验性的中子星对齐几何过滤 |
| 航母停泊参考 | 按记录到的航母数量上限筛 ≤50 ly 内星系——**不是实时空位** |
| 中点系统 | 找靠近两个参考星系几何中点的星系，并显示到两端的距离 |
| 会话与导出 | 中英切换、System/Light/Dark 外观、条件保存与会话恢复、CSV 导出（前 5 行为作者/项目/版本/时区时间/项目 URL 的来源信息，不能硬编码跳过 6 行） |

**数据来源**：Spansh（星系/站点/派系/天体）、EDSM（坐标与同市场装备身份佐证）、EDTools / CMDR VicTic（任务配对与 RES/CNB 记录，非实时任务 API）、Inara（稀有商品目标模板）。

> **重要限制**：数据不保证实时或全银河完整；首次全量扫描可能数分钟到十几分钟（默认以 Sol 中心 20,000 ly 内的最宽名单起步，主要覆盖 Bubble）；后续条件复用本地库存，换参考星系只补缺失坐标，扩大半径不会发现名单外站点。库存缓存会显示年龄，付款前须在游戏内核实。**折扣**只用公开的通用规则、不叠加；选势力时工程师采购会单独标注"最高等级个人武器折扣"假设，选 None 则只按公共折扣。**规划不是航线**：工程师额外跳跃是估算，中子对齐只做几何判断。完整中子路线规划已拆到独立项目 `Elite_dangerous_Neutron_Planner`，本工具不再内置。

## 探索工具

| 工具 | 用途 |
|:---|:---|
| **[Elite Observatory](https://observatory.xjph.net/)**（含 [BioInsights](https://edjp.colacube.net/observatory) 插件） | Journal 监视器 + 插件框架；内置 Explorer（有趣天体标记）/ Botanist（生物信号记录），BioInsights 预测物种与花色价值，详见下方 |
| **[Exploration Buddy (EDEB)](https://www.panostrede.de/EDEB/)** | 路线/天体/生物预测与估值面板，跟随游戏航线或导入 Spansh 路线；语音播报、双屏/透明 HUD，详见下方 |
| **[EDDiscovery](https://github.com/EDDiscovery/EDDiscovery)** | 船长日志 + 2D/3D 银河图、远征规划、50+ 面板与语音/插件生态；**2026-11-26 起核心代码转私有**，详见下方 |
| **[SRV Survey](https://github.com/njthomson/SrvSurvey)** | 地表探索叠加层——有机体采样、经纬导航、Guardian 遗址、探索估值等，详见下方功能详解 |
| **[EDSM (Elite Dangerous Star Map)](https://www.edsm.net/)**（[星系搜索](https://www.edsm.net/en/search/systems) / [路线规划](https://www.edsm.net/en/route) / [远征](https://www.edsm.net/en/expeditions)） | 约 1 亿星系 / 4.8 亿天体的社区数据库与 REST API；坐标众包、飞行日志、站点/市场/派系/流量数据，详见下方 |
| **[EDISON](https://forums.frontier.co.uk/threads/e-d-i-s-o-n-orbital-and-surface-navigation-waypoints.372326/)**（[EDCodex](https://edcodex.info/?m=tools&entry=431)，论坛发布帖） | 行星坐标导航——读取 `status.json` 的坐标/朝向/高度，计算轨道或地表 waypoint 航线；HUD 箭头 + 语音，可导入导出 CSV。v5.1（2019），**基本已停更**，详见下方 |

### Elite Observatory / BioInsights 功能详解

> 来源：[官网](https://observatory.xjph.net/) / [BioInsights](https://edjp.colacube.net/observatory)（Windows，读取 Journal + `status.json` 实时监视；插件双击 `.eop` 安装）

- **核心**：`Read All` 批量扫描历史 Journal，`Start Monitor` 实时监听新事件并弹窗通知。
- **Explorer 插件**（内置）：标记有趣天体——嵌套卫星、牧羊卫星、高偏心率轨道、碰撞双星、适合 FSD 注入的天体等，可自定义判据。
- **Botanist 插件**（内置）：按天体记录生物信号数、已扫描物种、是否已分析、CCR。
- **BioInsights**：按 FSS 扫描与天体/恒星属性预测属与种，显示信号数、高价值标记、新 Codex 标记、属/种/花色及所需恒星或材料、基础价（不含首录加成）、CCR；未扫描生物以蓝色菱形标记，随 DSS/采样逐步收窄预测。
- 其他第三方插件：Evaluator（天体估值）、GeoPredictor、Signal Monitor 等。预测为概率性，采样确认前可能出错。

### Exploration Buddy (EDEB) 功能详解

> 来源：[项目页](https://www.panostrede.de/EDEB/)（Windows，当前 v2.7.9；无代码签名，SmartScreen 会告警）

- **路线视图**：跟随游戏航线或导入 Spansh Exact Plotter 路线；显示恒星型、距离、可舀星、探索状态、EDSM 估值、高价值/可地球化/可着陆天体数、发现者；可导出/导入路线并自动复制下一星系。
- **天体视图**：天体/非天体总数、生物与地质信号数、地球化状态、EDSM 估值、DSS 状态、可着陆天体的大气/温度/重力、首发现与发现者。
- **生物预测**：按 Canonn 统计从大气/类型/重力/温度/火山活动/恒星型预测物种，DSS 后收窄；实时显示 CCR 扇形是否在采样范围内。
- **收益与历史**：记录本次航行与总历史，估算含Vista 基因学（Vista Genomics）的总收益，出售后可重置。
- **语音**：可配置事件语音、占位符、语速音量；双屏 / 透明 HUD 覆盖层，颜色可定制。需 EDMC / EDDLite 等连接器补全 EDSM 数据。

### EDDiscovery / EDSM / EDISON 要点

- **EDDiscovery**：船长日志（材料/商品/任务状态）、2D 与 3D 银河图及旅行史、远征规划；插件生态含语音朗读/识别、快捷键、摇杆输入、OBS overlay、事件 MP3、聊天台；集成 EDSM / Inara / Spansh / Coriolis / EDDN / Canonn 等，支持第三方 DLL 与 Python 插件；可在另一台机器读日志，Linux 经 Mono 可有限运行。**2026-11-26 起核心代码因 AI 抓取转私有，GitHub 仅剩公开部分，协作转 Discord**（来源：项目 README）。
- **EDSM**：约 **1.005 亿星系**（约 9,990 万有坐标）与约 **4.8 亿天体**；众包坐标三角定位（橙色=计算未确认、绿色=多次飞行日志确认）、飞行日志/日志本/书签/流量/等级与航母追踪；REST API 提供星系坐标/许可/派系/人口、天体与估值、站点/市场/船坞/配船、派系、流量、死亡，以及球形/立方体查询与每日 JSON 转储。需 EDMC / EDDiscovery / EDDI 等上传数据。
- **EDISON**：HUD 箭头（转弯方向与幅度、对准显示 O、接近时给出下降俯仰角）+ 语音导航；恒向线或大圆航线；waypoint 分类/已访问标记/距 Sol 与当前位置距离/CSV 导入导出；半径可从 Journal 或 EDSM 获取。后台/最小化可运行；VR 不显示 HUD 但语音可用。**论坛帖最后更新 2019-09、v5.1 beta，基本停更**；杀软可能误报需加白名单。

### SRV Survey 功能详解

> 来源：[SRV Survey GitHub](https://github.com/njthomson/SrvSurvey) / [项目 Wiki](https://github.com/njthomson/SrvSurvey/wiki)（GPL-3.0，独立第三方工具）。原理：读取 PC 版游戏写入的 Journal 日志，按事件在游戏画面上叠加窗口并实时更新；多数功能全自动，启动后无需操作，窗口在相关事件触发时出现、不再需要时自动关闭，各窗口可在设置里单独关闭。安装：推荐 Microsoft Store 签名版（更新较慢但更稳）；GitHub Releases 未签名版更新频繁（解压运行 setup.exe，升级需先手动卸载旧版，但保留设置与调查数据）；也可直接解压运行 exe（Downloads 目录可能被防火墙/杀软拦截）。

> **国内网络提示**（用户实测口径）：在中国大陆**首次启动需要开 VPN** 才能完成信息同步；后续使用偶尔也需要 VPN。若首次启动卡在同步阶段，先挂 VPN 完成初始化，之后日常使用一般不需要一直开着。

| 功能 | 说明 |
|------|------|
| 外星生物学扫描 | 记录每次有机体扫描位置与 CCR（下次采样所需距离），追踪预计收益；可用游戏内本地消息命令 `+tus` / `+bac` 等按属名前缀添加命名追踪点（每名最多 4 个、按距离排序），`-<名>` / `=<名>` / `--<名>` / `---` 分别删除最近 / 最远 / 该组全部 / 所有组 |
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
| **[EDCoPilot](https://www.razzafrag.com/)** | 免费 Windows 语音副驾驶——40+ 信息面板、书签与自动设航线、地点查询、Spansh 路由与安全提醒，详见下方 |
| **[COVAS:NEXT](https://ratherrude.github.io/Elite-Dangerous-AI-Integration/)** | 自然语言 AI 副驾，可**实际操控飞船**（开火/推力/PIP/跳跃/停靠等）；Whisper 语音转文字 + TTS + 视觉，详见下方 |
| **[Voice Attack](https://voiceattack.com/) + [HCS Voice Packs](https://www.hcsvoicepacks.com/)** | 语音宏引擎 + Frontier 官方授权角色语音包（Shatner / Spiner 等），详见下方 |
| **[EDDI](https://github.com/EDCD/EDDI)** | 事件语音播报 + 人格脚本，材料/货舱/任务/航母监控与 EDDN/EDSM/Inara 上报；EDDI 5.x 需 VoiceAttack 2，详见下方 |


### 语音与 AI 助手功能详解

> 来源：[EDCoPilot 功能页](https://www.razzafrag.com/featurelist)、[COVAS:NEXT 文档](https://ratherrude.github.io/Elite-Dangerous-AI-Integration/)、[VoiceAttack](https://voiceattack.com/)、[HCS Voice Packs](https://www.hcsvoicepacks.com/)、[EDDI README](https://github.com/EDCD/EDDI)。

- **EDCoPilot**（免费，Windows）：40+ 面板（天体/站点、飞船/模块/套装/武器库存、**蓝图需求 vs 现有材料**、会话与生涯统计、采矿价格、任务、事件史、生物）；无限书签 + 自动设航线（含中子路线 Auto Jump）；地点查询（买/卖商品、船、模块、材料商、科技经纪人、Vista 基因学、救援巨船、热点）并自动规划；Spansh 支持的 财富之路 / 中子高速 / 航母 / 1–10 跳贸易路线；可舀星警告、海盗扫描/拦截提醒、停机坪指引、limpet 提醒、生物 CCR 提示。**注意**：收集遥测（指挥官名、版本、会话时长/交互计数、语音日志警告、崩溃报告，14 天后清除），需接受 EULA。
- **COVAS:NEXT**（自然语言 AI）：无固定口令，接 OpenAI / OpenRouter / 本地 OpenAI 兼容端点；通过 function calling **实际操控游戏**（开火、推力、PIP、散热片、chaff、ECM、FSD、停靠、补给、SRV 与步行动作），可逐类开关；Whisper PTT 语音转文字 + TTS + 可选截图视觉；可查 EDSM / Spansh / Galnet 与工程师/蓝图/材料，交叉现有库存与解锁进度；对所有 Journal 事件做可开关的反应；HUD overlay、长期记忆、插件系统，支持 Linux。**注意**：推荐 OpenAI 约 **$0.10/小时**；杀软常误报；语音激活模式会自打断，建议 PTT。
- **VoiceAttack**（Windows，付费）：把语音变成额外控制器，可自建命令控制游戏与桌面应用；宏引擎支持循环/条件/变量/插件、动态 TTS 回复、播放音效音乐、鼠标/摇杆/热键触发、VR 友好。**免费试用限 1 个配置档 / 20 条命令**，注册后解锁；EDDI 需 VoiceAttack 2。
- **HCS Voice Packs**（Frontier **官方授权**、付费）：科幻演员配音的角色语音包（William Shatner、Brent Spiner、Marina Sirtis 等）+ VoiceAttack 命令脚本；HCS Hub 管理安装与更新；**Singularity Plus**（$21/年）让 Astra 基于实时银河数据播报事件并带座舱全息投影；Commander Pass（$161/年，45 个 ED 语音包）与 Officers' Club（$241/年，123 个跨游戏语音包）。单买语音包永久保留，订阅权益随订阅失效；配音以英语为主。
- **EDDI**：把游戏事件变成语音播报（跳跃/停靠/探索/任务），可选人格与 Cottle 脚本自定义；Windows TTS / Polly / Azure 语音；向 VoiceAttack 暴露指挥官/飞船/星系/事件变量并可触发命令；材料监控（最低/目标数量与阈值事件）、货舱（自有/赃物/任务）、任务状态与剩余时间、书签与 POI、航线检查、母星/空间站、罚款/赏金与 Interstellar Factors 查询；向 EDDN / EDSM / Inara 上报。**注意**：读 Journal 而非实时遥测，5.x 需 VoiceAttack 2。
## 工程与材料工具

| 工具 | 用途 |
|:---|:---|
| **[Odyssey Materials Helper (EDOMH)](https://github.com/jixxed/ed-odyssey-materials-helper)**（[官网](https://edomh.nl)） | Journal + Frontier API 实时追踪飞船与步行材料，工程/解锁进度、配装模拟、航母库存、EDSY 愿望单导入、数据终端 AR overlay，详见下方 |
| **[EDEngineer](https://github.com/msarilar/EDEngineer)**（**2025-07-04 已归档**） | 置顶透明 overlay 显示材料/数据/货物 + 蓝图进度与可做提醒；旧版工具，详见下方 |


### 材料与工程工具详解

> 来源：[EDOMH 官网](https://edomh.nl) / [GitHub README](https://github.com/jixxed/ed-odyssey-materials-helper)、[EDEngineer README](https://github.com/msarilar/EDEngineer)。

- **EDOMH**：Journal + Frontier API 实时追踪飞船与 Odyssey 步行材料；工程指南显示武器/套装/飞船升级与工程师解锁**所需 vs 现有**材料；配装模拟器预览改动效果；航母库存与在途订单监控；可从 EDSY / Coriolis 或内置编辑器导入愿望单并分享；数据终端 AR overlay 标出每件物品的相关性，另有酒保 overlay 与 CG 视图。**注意**：源码 MIT，但官方二进制含专有组件、适用 EULA。
- **EDEngineer**（旧版，已归档）：始终置顶的透明 overlay 显示当前材料/数据/货物；全部工程蓝图可排序筛选并跟踪进度；购物清单、阈值与收藏蓝图的 Windows toast 提醒；全局显隐快捷键默认 **Ctrl+F10**，托盘图标可改键/退出；记住筛选与收藏状态，支持多指挥官。**注意**：仓库 2025-07-04 归档只读，需窗口模式运行， Odyssey 套装/配装支持有限——目前以 EDOMH 为主。
## 战斗与任务工具

| 工具 | 用途 |
|:---|:---|
| **[OD Elite Tracker](https://github.com/WarmedxMints/ODEliteTracker)** | 战斗/任务/殖民/BGS/PP/采矿/航母追踪 + 殖民路线规划与市场 overlay；需 .NET 9，**ODMissionStacker / Massacre Stack Manager 的继任者**，详见下方 |
| **[EDTools PvE](https://edtools.cc/pve)** | 查“ massacre 任务全指向同一目标星系”的源星系，按参考星系/半径/停机坪/数量阈值筛选；纯网页，详见下方 |
| **[I.N.T.R.A.](https://iniv.space/intra/)**（[EDCodex](https://edcodex.info/?m=tools&entry=571)） | 赏金任务/目标星系配对，分 **Shop（接任务）/ Arena（打海盗）** 两套分析；派系/PP/人口/危险度/CNB 筛选，EDMC 插件上报，详见下方 |

> Massacre 叠任务的机制（击杀优先计入最早接受的任务）见 [[missions#暗杀与屠杀]]；猎场与赏金见 [[bounty-hunting]]。


### 战斗与任务工具详解

> 来源：[OD Elite Tracker README](https://github.com/WarmedxMints/ODEliteTracker)、[EDTools](https://edtools.cc/)（CMDR VicTic，v0.06 / 2026-02-04）、[INTRA 帮助页](https://iniv.space/intra/help/)。

- **OD Elite Tracker**（Windows WPF，需 **.NET 9 桌面运行时**，GitHub Releases 更新频繁）：追踪 Pirate Massacre / 贸易任务 / 殖民仓库进度 / BGS / Powerplay 功勋 / 采矿会话 / 舰队航母（可区分个人与中队航母）；殖民路线规划可导入游戏航线、保存路线、应用内导出或 Spansh JSON，并标记已建星系与枢纽；另有 Spansh 贸易规划支持、关注市场 overlay、实时船况（当前/总跳跃距离）overlay。
- **EDTools PvE**（纯网页）：找出"海盗 Massacre 任务全部指向同一个目标星系"的源星系，用于叠任务；输入参考星系、半径（ly）、"仅大停机坪"与"每个目标至少几个源"阈值。属 EDTools 工具集（另有 Rare、Distances、Sphere、财富之路、Miner's Tool、Hotspots 等）。**注意**：数据为社区收集，随 BGS 变化可能过时。
- **I.N.T.R.A.**（网页 + EDMC Agent 插件）：按参考星系、派系归属（帝国/联盟/联邦）、星港/前哨、人口、危险度、CNB 与 Powerplay 归属/存在筛选；**Shop** 分析负责找"任务多"的接单星系，**Arena** 分析负责找"好打"的海盗猎场；EDDN 为主要数据来源，覆盖取决于玩家上报，"最佳"星系每日变化，报告是快照。
## 视觉、HUD 与 VR

| 工具 | 用途 |
|:---|:---|
| **[EDHM UI](https://github.com/BlueMystical/EDHM_UI)** | EDHM HUD 配色模组 GUI（v3.0.72）——内置核心、社区主题、按元素调色，Horizons/Odyssey 兼容，详见下方 |
| **[Touch Portal](https://www.touchportal.com/)** | 手机/平板宏按键面板——多动作按钮/逻辑层/滑块，内置 ED 插件；免费版 2 页 4×2，Pro $13.99 一次性，详见下方 |
| **[ICARUS Terminal](https://github.com/iaincollins/icarus)** | 终端风格第二屏仪表盘（星图/船况/蓝图/航线），支持 VR overlay 与浏览器 remot 显示；**早期访问、全为预发布版**，详见下方 |


### 视觉 / HUD 工具详解

> 来源：[EDHM UI README](https://github.com/BlueMystical/EDHM_UI)、[Touch Portal](https://www.touchportal.com/)、[ICARUS README](https://github.com/iaincollins/icarus)。

- **EDHM UI**：EDHM HUD 颜色模组的图形界面，内置最新核心（无需单独装），自带大量社区主题，可按元素调色（夜视、护盾、热信号等），完整支持 Horizons 与 Odyssey，6 种语言。Windows + .NET Framework 4.52+；首次运行需指定游戏目录。仅改变外观，不影响游戏机制，也不含 FDev 付费内容。
- **Touch Portal**：把手机/平板变成桌面宏按键面板；按钮支持多动作、逻辑层、反馈与滑块，单页最多 110 键、页数不限（Pro）；内置键鼠模拟、OBS、Streamlabs、Twitch、Philips Hue、声音、HTTP 请求与逻辑函数；有社区制作的 **Elite Dangerous 插件**（需 Pro）。宿主机 Windows 10/11 64 位或 macOS 10.13.6+，客户端 Android 5+ / iOS 12+；免费版 2 页 4×2，Pro $13.99 一次性。授权与商店账号绑定，**Android / iOS 不互通**。
- **ICARUS Terminal**：沉浸式上下文仪表盘，面板含星系图、星系列表、船况、工程师蓝图、导航航线；可作原生窗口、跨屏、VR/超宽屏 overlay，或在手机/平板/另一台电脑的浏览器里远程显示（竖屏横屏自适应）；数据来自 Journal 内存流、不落盘；集成 EDSM / EDDB / INARA / EDCD。Windows 10+，约 20 MB 安装包。**早期访问，所有版本都是预发布版**；Web UI 在 Chrome 最佳；作者目前不接受代码贡献与 bug 报告。
## 轻型 / 配套工具

| 工具 | 用途 |
|:---|:---|
| **[EDDLite](https://github.com/EDDiscovery/EDDLite)** | 轻型日志读取器——实时事件/船况、自动上报 Inara/EDSM/EDDN/IGAU、当前配装直达 Coriolis、截图转换，详见下方 |
| **[Trade Computer Extension Mk.II](https://forums.frontier.co.uk/threads/trade-computer-extension-mk-ii.223056/)**（论坛发布帖） | 全功能游戏内 HUD 叠加——贸易顾问/航线/中子公路/行星导航/星图与个人日志，无需 Alt-Tab，详见下方 |
| **[EliteMining](https://github.com/Viper-Dude/EliteMining)** | 采矿伴侣——80,000+ 热点查找、卖货比价、会话统计、Powerplay 功勋采矿与可选 VoiceAttack 自动化，详见下方 |


### 轻型 / 配套工具详解

> 来源：[EDDLite README](https://github.com/EDDiscovery/EDDLite)、[TCE 论坛帖](https://forums.frontier.co.uk/threads/trade-computer-extension-mk-ii.223056/)、[EliteMining README](https://github.com/Viper-Dude/EliteMining)。

- **EDDLite**（Eddiscovery 的"轻量版"）：读 Journal 追踪旅行/战斗/贸易/等级，显示实时事件与当前状况；自动上报 **Inara / EDSM / EDDN / IGAU**；从当前位置直达 EDSM / Inara / EDDB / Spansh 对应页面，以及把当前配装送到 Coriolis / ED Shipyard；内置截图格式转换（bmp→其他）。Windows PC 独占，占用 <1 MB 数据 / <50 MB 内存。维护较轻（Wiki 最后更新 2023）。
- **Trade Computer Extension Mk.II (TCE)**：**游戏内 HUD 叠加、无需 Alt-Tab**，自动检测位置。贸易：Trade Advisor（当前位置到目的地的最佳货）、Trade Scout（双向路线）、路线规划、约 342,000 个市场与 TCE-Relay 众包价格；导航：中子公路、精确行星表面导航与 waypoint；制图：星图/行星图/个人探索记录与统计/持久日志；另有 BGS 派系追踪、多指挥官、最多 5 屏与 5 种语言。Windows + .NET Framework 4.8，最新 1.9.6.0（2025-03-05）。**注意**：市场数据库需自行填充或用 TCE-Relay（预处理可能极慢且 `\DUMP` 目录可达约 10 GB）；未签名可能被安全软件拦截。
- **EliteMining**：独立采矿伴侣。热点查找覆盖 **80,000+** 热点与全银河环带数据（矿种/环型/距离/热点数 1–20、161 处重叠与 71 处 RES）；市场支持 **Sell My Hold**（一站/周边/两站，任务货物保留）与最多 5 种矿物比价；会话追踪含实时探矿报告、货舱/材料、历史与图表；**Powerplay 功勋采矿**（本势力 Fortified/Stronghold 最近星系 + 最佳无主买家）；船/航母路线规划（含氚与补给）；任务自动从 Journal 导入。Windows 10/11 64 位、约 500 MB；可选 VoiceAttack 集成（含 EliteVA 配置）实现语音/热键循环。**注意**：Python 打包常被杀软误报；自动切换火组要求 A–H 八组全填满。
## BGS与势力工具

| 工具 | 用途 |
|:---|:---|
| **[EliteBGS](https://elitebgs.app/)** | 近 10 天影响力曲线、状态涨跌、pin 监控面板、tick 时间与历史、v5 REST API 与 Discord 机器人；**v4 API 已移除**，详见下方 |
| **[Colonia Census](https://cdb.sotl.org.uk/)** | Colonia 区域（~74 星系） BGS 普查 + 经济/专精/物流/任务/配船工具与冲突事件报告，详见下方 |
| **[BGS-Tally](https://github.com/aussig/BGS-Tally)**（Aussi's BGS Tally） | EDMC 插件——自动记录 BGS/地面 CZ/殖民/PP/Thargoid 活动、航母订单、CMDR 互动，可生成 Discord 汇报，详见下方 |
| **[Novaforce BGS Guide](https://novaforce.com/guides/bgs/)** | BGS参考资源（另有 [PDF 版](https://sinc.science/bgsguide.pdf)） |
| **[Remlok Industries BGS Guide](http://en.remlok-industries.fr/the-background-simulation-guide-elite-dangerous/)** | BGS参考（最近更新2020年2月，缺乏Odyssey/PP2.0/殖民覆盖。建议补充使用sinc.science 2025版） |


### BGS 工具详解

> 来源：[EliteBGS](https://elitebgs.app/) / [BGS-Tally README](https://github.com/aussig/BGS-Tally)、[Colonia Census](https://cdb.sotl.org.uk/)。

- **EliteBGS**：近 10 天星系/派系影响力曲线、待定与恢复中状态及涨跌标记；Discord OAuth 登录后可用 pin 面板监控指定派系/星系；v5 API（Swagger 文档）提供派系、星系、站点、tick 的时间范围查询与筛选；另有 tick 时间/历史端点、报警页、BGSBot Discord 机器人，以及供认证派系代表手动修正罕见星系数据的入口。**注意**：旧 v4 API（基于已关闭的 EDDB）在 v7.1.0 中已移除，请用 v5；数据依赖 EDDN 探访或人工修正。
- **Colonia Census**：Colonia 区域（约 74 星系、半径约 46 ly）的 BGS 普查——人口、站点/派系、经济/政府/状态汇总，星系/派系/巨船/设施目录与地图、距离与区域比较；报告含流量、犯罪、赏金、控制、势力范围、状态及冲突/事件列表；经济工具含效应、专精、贸易、物流、任务、配船、船厂、工程师，可选登录记录进度，另有 Discord 机器人。**注意**：仅区域覆盖，非全银河；社区数据可能滞后。
- **BGS-Tally**（EDMC 插件）：自动记录 BGS、地面/太空 CZ（含定居点名）、殖民、Powerplay 功勋与 Thargoid 战争活动；追踪航母货物/买卖订单/跳跃；CMDR 互动记录（自动 Inara 查询）；可生成 Discord 友好文本、webhook 自动报送；每 tick 本地 JSON 文件并提供 API 供其他站点聚合。v3 起自动更新，Crowdin 多语言。**注意**：数据默认留在本地，需自行配置 Discord / API。
## 殖民工具

| 工具 | 用途 |
|:---|:---|
| **[Raven Colonial](https://ravencolonial.com/)** | 星系规划器——导入 Spansh、预测经济/强弱链/得分、施工进度与建材汇总、SrvSurvey/EDMC 实时同步、公开 API，详见下方 |
| **[DaftMav's Spreadsheet](https://docs.google.com/spreadsheets/d/1jsZOzNJSnPIWlU88puOc9gQXvsw-MGp8meoQ6k-Yj-Y)** | 8 个殖民规划页 + 运输/统计/商品页，OCR 截图识别货量、航母余量、外部布局自动更新，详见下方 |
| **[Ian Doncaster's Hybrid Market Planner](https://cdb.sotl.org.uk/specialisation/hybrid)** | 选经济组合（含 Contraband）后对比传统/殖民经济，给出每种商品的供需档位与进出口方向，详见下方 |
| **[殖民物流需求统计表](https://www.kdocs.cn/l/ces2uv6wMNji)** | 中文社区半自动建材规划 |


### 殖民工具详解

> 来源：[Raven Colonial](https://ravencolonial.com/) / [EDCodex 条目](https://edcodex.info/?entry=613&m=tools)、[DaftMav 表格（论坛帖）](https://forums.frontier.co.uk/threads/635762/)、[Hybrid Market Planner](https://cdb.sotl.org.uk/specialisation/hybrid)。

- **Raven Colonial**：星系规划器——从 Spansh 导入天体与港口，按规划/施工/完成阶段添加设施，预测经济、强弱链、星系得分与"待修正事项"，支持地图/表格视图与快照对比；通过 SrvSurvey 客户端或兼容 EDMC 插件实时跟踪施工进度、工地与关联航母的货物；跨多个工地汇总购物清单、对比航母库存并搜索附近市场；另有 `/table`（可筛选建造数据库）与 `/sys`（识别已完成建造）、社区排行榜与公开只读 v2 API。**注意**：保存只需账号名（无密码/邮箱），别用 CMDR 名以保护隐私；数据依赖 Spansh/EDSM/EDDN，可能不全；"科技值"是 Raven 的模型估算而非官方绝对值；与 SrvSurvey 同开 EDMC 插件时需关掉重复功能，旧 `toemaus313` 插件已过时。
- **DaftMav's Spreadsheet**（Google Sheet，v3.3）：8 个 Colony 规划页（CP 递增成本、建造勾选、布局选择与观测人口/得分/已知 bug）；Hauling 页含 OCR 截图识别精确货量，跨页汇总并跟踪船/航母余量；Stats / Commodities 页给出设施经济影响、T2/T3 点数、星系统计与商品产销；外部布局数据自动更新。**注意**：需"制作副本"才能用下拉菜单；货量为±约 2–10% 的估算，主港口有附加成本；数据由社区维护，2025-04 后港口经济规则变化、部分商品表到 2026-06 才修正。
- **Ian Doncaster's Hybrid Market Planner**：从 11 种经济（含新的 **Contraband** 服务型、旧的 **Service** 型）中挑组合，可切换 **Traditional economy / Colonisation economy** 两种计算模式，逐商品给出 Very Low → Very High 的供需估计及哪些经济出口/进口该商品。**注意**：假设政治状态为 None，给的是期望区间而非实时市价。
## 承包商与货运社区

| 组织 | 服务 | 平台 |
|:---|:---|:---|
| **[SCCN](https://sccn.space/)** (System Colonization Contractors) | 殖民承包商社区——货运订单/职位列表、Hub Finder 找最近材料源、在建项目与航母支持，详见下方 | 官网 / Discord |
| **F.R.E.I.G.H.T.** | 货运服务 | Discord |
| **[Operation Ida](https://www.operationida.com/)** | 老牌空间站修复团体，已转向殖民支援——SysCol 求助表、排行榜（含历史修复战）、3D 地图，详见下方 | 官网 |
| **CTN** (Colonizers Trade Network) | 殖民贸易网络（公开文档有限，可能与SCCN重叠） | Discord |
| **FCOC** (Fleet Carrier Owners Club) | 航母服务交易，另提供**免费航母班车**：搭便车往返 Bubble ↔ Colonia / Beagle Point 等远方（Discord 的 Live Departures 频道有班次表，绝大多数免费、欢迎氚捐赠；常配船坞与配船服务）；另有氚补给/救援 | [r/FCOC](https://www.reddit.com/r/FCOC/) / [Discord](https://discord.gg/fcoc) |
| **[PTN](https://pilotstradenetwork.com/)** (Pilots Trade Network) | 贸易网络，货运/承包订单主要在其 Discord 频道发布 | 官网 / [Discord](https://discord.gg/ptn) |

> 玩家雇佣运殖民建材的订单**主要来自各组织的 Discord 频道**（如 [PTN Discord](https://discord.gg/ptn)、F.R.E.I.G.H.T.、SCCN 等）；加入组织 Discord 后看对应货运/承包频道。国内社区也通过各大精英危险 QQ/微信群发布订单。常见报价约 **20,000–100,000 Cr/吨**，按距离浮动（用户口径）；旧记录写“中文社区 100,000–200,000 Cr/吨”，但用户更正上限**到不了 200,000 Cr/吨**，实际约 ≤100,000 Cr/吨。英文社区 PTN 标准最低约为 10,000 Cr/吨。利润率随供需大幅波动。

## 救援、反异形与开发社区

| 组织 | 服务 | 网址 |
|:---|:---|:---|
| **燃油鼠（Fuel Rats）** | 全银河免费燃料救援——耗尽燃料时按官网流程呼叫 | [fuelrats.com](https://fuelrats.com/) |
| **船体海豹（Hull Seals）** | 船体/座舱/SRV 维修救援，与 燃油鼠 互补 | [hullseals.space](https://hullseals.space/) |
| **AXI** (Anti-Xeno Initiative) | 反 Thargoid 战术、配装与社区枢纽 | [antixenoinitiative.com](https://antixenoinitiative.com/) · [AXI Wiki](https://wiki.antixenoinitiative.com/) |
| **EDCD** (Elite Dangerous Community Developers) | EDMC、EDDI、EDDiscovery、EDDLite 等开源工具的 GitHub 组织 | [github.com/EDCD](https://github.com/EDCD) |

### 承包商与救援组织详解

> 来源：[SCCN](https://sccn.space/) / [Operation Ida](https://www.operationida.com/) / [燃油鼠](https://fuelrats.com/) / [船体海豹](https://hullseals.space/) / [AXI](https://antixenoinitiative.com/)。

- **SCCN**：殖民承包商社区，网站 + Discord 机器人"command network"；Hauling Platform / Hauling Jobs 有实时订单与筛选；**Hub Finder** 输入当前星系与材料即可找最近货源并配星图；另列急需运输的在建项目、Jumpstart Program 与 Galactic Development Fronts，支持航母。**注意**：实际职位数据由 JS 加载，完整协作需加入 Discord。
- **Operation Ida**：历史上组织受损空间站修复运输（Pleiades、Bubble、女巫头、煤袋；Thargoid 与 NMLA 战役），有历史修复与第二次 Thargoid 战争排行榜；现提供 SysCol Help Request Form 支援殖民，另有 3D 地图与共享表格。**注意**：修复战役是历史内容（最后一波约 3307），站点多为档案。
- **燃油鼠**：全银河免费**燃料**救援。官网 "Get Fuel" 走 IRC（`qms.fuelrats.com`）提交求救；另有闲聊 IRC、志愿者注册（Become a Rat）与 Rat 登录、Grafana 公开统计与排行榜、博客与周边。**注意**：出现"氧气耗尽"倒计时时按其指引立即退出到主菜单；救援靠 IRC 协调。
- **船体海豹**：全银河**船体/座舱/SRV 维修**救援组（成立于 3311-01），官网 Request a Repair；知识库含 SOP、术语、IRC 设置、加入指引、活动与翻译；HalpyBOT IRC 助手可查询命令。**注意**：部分 SOP 页面自标"未完全更新"，与 燃油鼠 分工（燃料找 燃油鼠）。
- **AXI (Anti-Xeno Initiative)**：反 Thargoid 社区枢纽——新闻与 AX 活动（如 Finance Friday）、防御/警戒与排行榜；Wiki 有配船与配装理论、配装库、基础/进阶/速通战斗指南、敌人与特殊攻击资料；AX Academy 视频、Discord 导师制、可选中队 AXIN 与私团，与 Canonn 合作。**注意**：非官方，Wiki 编辑需 Discord 身份组。

## BGS外交平台

| 平台 | 用途 |
|:---|:---|
| **ED BGS Discord** | BGS争端与外交协调的首要地点 |
| **南境外交 (Southern Edge Diplomacy)** | 特定区域外交 |
| **各势力Discord** | 势力范围内的派系协调 |


## 舰队航母计算工具

| 工具 | 网址 | 用途 |
|:---|:---|:---|
| **NEWP Fleet Carrier Calculator** | https://newp.io/fc-calculator | 购买成本 + 周维护 + 每跳氚耗 + 存款续航，服务三态、可分享链接 |
| **Wanderer's Toolbox** | https://wanderer-toolbox.com/useful-tools/fleet-carrier-calculator | 个人/中队航母，含月/年/3 年/5 年长期维护 |
| **PTN Carrier Calculator** | https://pilotstradenetwork.com/tools/carrier-calculator | 个人/中队航母总价与周/月/年维护、跳跃成本 |
| **cmdralexxxa** | https://cmdralexxxa.github.io/carriercostcalc | 简洁版购买价/周维护/剩余货舱 |
| **Spansh Fleet Carrier Router** | https://spansh.co.uk/fleet-carrier | 航线逐跳氚耗与补给规划 |

> **CMDRs Toolbox（含 FCC）已关停**，其链接不再可用。真实周账单以游戏内 Codex（Commander → Stats → Fleet Carriers）为准；详见 [[fleet-carriers]]「航母计算工具」。

## 航母自动驾驶：CATS

**CATS（Carrier Administration and Traversal System）** 是社区里最常被提到的**舰队航母自动驾驶**工具——上半是「多航母管理面板」，下半是「自动规划 + 自动跳跃」的飞行计算机。作者 mck-9061，MIT 许可，GitHub https://github.com/mck-9061/CATS（release 提供安装包，管理面板与 traversal 一起装）。

| 模块 | 能做什么 |
|:---|:---|
| **管理界面（Admin）** | 通过 Frontier 官方 API **只读**拉取多账号、多艘航母的名称、呼号、信用点、燃料、当前星系，以及货舱与市场数据 |
| **航线执行（Traversal）** | 自动规划跳跃、**自动跳**（autojumper / flight computer，直接驱动游戏界面）、氚补给流程、到达时间估算、按实际跳跃耗时校正（应对 >15 分钟的长跳）、Discord 通知、从 Spansh 航母航线规划器导入路线或用 Spansh API 自动生成两点间路线、检查氚是否够（仅个人航母） |

### 使用前提（踩坑点）

- **仅 Windows**（Linux 走 Proton/Wine 可用，macOS 未测试）；**PC 账号 + Odyssey**——管理面板在 Live Horizons 也能用，但自动跳只支持 Odyssey。
- **游戏必须跑在主显示器全屏**；官方支持 1920×1080，其他分辨率为实验性支持（`resolutions.md` 有清单）。
- **必须用默认键位**：自定义键位、手柄、HOTAS 都要先备份 binds，再重置成默认键盘 + 鼠标，否则自动跳会按错键。
- 开始前：停靠在自己航母上，光标停在 **Carrier Services**、右侧内面板回到 home 标签页；填 Journal 目录与航线（每行一个星系，或直接粘 Spansh FC plotter 的 CSV / 纯文本列表）；选起点后点 **Run CATS**，再切回游戏窗口。
- **氚补给要先在选项里配对**：按 README 选 `Refuelling mode`（个人航母 `Personal (First 8 items)` / `Personal (After 8 items)`、中队航母 `Squadron`）并填 `Tritium slot`，否则自动补油不工作；个人航母建议用 ≥200 t 货舱的船并把航母油箱加满（1,000 t）。
- 可选开关：`Automatically plot jumps`（关掉则到点弹窗提醒你自己 plot）、`Power saving mode`（实验性，跳与跳之间关开游戏，需 Steam 版）。

### 风险（用之前必须先知道）

**1. 封号风险——真实存在，不是吓唬**

- 自动跳是靠程序**模拟键鼠输入**驱动游戏界面，属于 Frontier 条款中禁止的**自动化操作**，README 原话即「技术上违反 Frontier 的 TOS」。
- 截至 2026 年**没有公开的、因航母自动跳被封号的案例**；但这只说明「目前没被处理」，**不等于官方默许**——条款一直有效、执法频率不固定，不能拿「没人被封」当安全依据。作者明确不为账号风险负责，真被处理也无处申诉。
- **只有 Admin 管理面板是安全的**：它只读 Frontier 官方 API，不向游戏发送任何输入。

**2. 误操作风险——更常见，也更贵**

- **焦点被抢走就出事**：自动跳期间必须让 Elite 保持前台全屏。弹窗、Steam / Discord 通知或你自己点一下别的窗口，脚本的按键就会打到别处；等焦点回来时它仍以为自己在航母菜单里，**对着错误界面继续按键**——可能误触出售、货物转移、卸载服务，甚至把航母 plot 到错误星系。
- **键位不是默认值 = 直接跑偏**：自定义键位、手柄、HOTAS 都会让模拟的 W/S/空格 落到别的功能上，必须先备份 binds 再重置为默认键鼠。
- **`Tritium slot` 填错**会操作到另一条商品条目，把不该动的货搬进/搬出油箱或货舱，往往转掉几百吨才发现。
- **跳错很难回头**：航母跳跃的 15 分钟倒计时里**只有前约 5 分钟能取消**（T-10:00 起锁定），而自动化流程会紧接着跑下一跳——等你发现起点或星系选错，往往已过取消窗口，只能烧掉十几分钟加氚飞完再返程；几百跳的长航线尤其亏。
- **AFK 跑长途是最危险的用法**：无人看着，出错时没人能按停。
- 出问题后 **Frontier 客服基本不会为第三方工具造成的损失兜底**——误卖的模块、误转的氚、错位的航母都得自己承担。

**3. 降低风险的最低做法**：先用 3–5 跳的短航线跑通，确认键位与氚补给都正确；跑长途时人在旁边并关掉所有通知；不要长期无人值守。

> **与计算器的分工**：NEWP / Wanderer / PTN / Spansh FC Router 只**算**（成本、氚耗、路线），CATS 负责**真的跳**并把进度推到 Discord；长距离搬航母通常是 Spansh 规划 → CATS 执行。**脚本类工具都有封号与误操作风险，不是「装上就能闭眼用」**。

> **分支项目 CTS**：EDCodex 上另有 **CTS（Carrier Traversal System）** https://github.com/congenial-acorn/CTS ，作者 congenial-acorn，是 CATS 的重构分支（README 明说大部分代码来自 mck-9061/CATS），无 GUI、直接驱动游戏界面、支持 Linux（Proton/Wine）；功能相近，选一个用即可，不要当成两个不同原理的工具。

## 数据库链接（问「数据库链接」时看这里）

| 数据库 | 链接 | 用途 |
|:---|:---|:---|
| **EDSM**（Elite Dangerous Star Map） | https://www.edsm.net/ | 星系 / 天体坐标数据库（约 1 亿星系、4.8 亿天体）、路线规划、远征日志、REST API |
| **Inara** | https://inara.cz/elite/ | 综合数据库——星系、站点、商品、贸易路线、工程师与材料、中队 |
| **Spansh** | https://spansh.co.uk/ | 星系 / 站点 / 商品数据库 + 贸易、殖民、中子星、航母路线规划 |
| **EDAstro** | https://edastro.com/ | 约 2.08 亿星系数据库、探索热力图、Galactic Records、GEC POI 目录、公开 API |
| **Canonn Research** | https://canonn.science/ | Thargoid / Guardian / 外星生物研究数据库 |
| **EliteBGS** | https://elitebgs.app/ | BGS 派系 / 星系影响力曲线与 v5 API |
| **EDCD FDevIDs** | https://github.com/EDCD/FDevIDs | 游戏内物品 / 模块 / 飞船的数字身份对照（不是站点库存） |

> **与「工具仓库链接」区分**：Elite Dangerous Filter 的 GitHub（https://github.com/kxdxzr/Elite_dangerous_Filter）是**本库维护者开发的筛选工具源码仓库**，不是数据库。问「数据库链接」时应答上面的 EDSM / Inara / Spansh / EDAstro / Canonn / EliteBGS，不要答工具仓库。

## 常用网页与参考站点

| 站点 | 内容 |
|:---|:---|
| **[EDSM](https://www.edsm.net/)** | 星系/站点数据库、路线规划、远征日志、社区活动 |
| **[Inara](https://inara.cz/elite/)** | 综合数据库、贸易路线、工程师与材料查询（见上方必备工具） |
| **[Spansh](https://spansh.co.uk/)** | 贸易/殖民/探索路线规划（见上方必备工具） |
| **[Elite Dangerous Wiki (Fandom)](https://elite-dangerous.fandom.com/)** | 基础游戏信息 |
| **[EDCodex](https://edcodex.info/)** | 第三方工具/论坛/视频/社区维基目录，支持搜索、RSS 与公开 API，另有时间线/飞船/签名生成器，详见下方 |
| **[EDAstro](https://edastro.com/)** | 交互式银河图/星区查看器、**探索热力图**（已访问星系密度）、Galactic Records、旅行史视频生成器、约 2.08 亿星系数据库与 API，详见下方 |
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


### 参考站点详解

> 来源：[EDCodex](https://edcodex.info/) / [EDAstro API 说明](https://edastro.com/api-details.html) / [数据来源说明](https://edastro.com/datasources.html)。

- **EDCodex**：社区维护的第三方工具、论坛帖、视频与社区站/维基"完整列表"，支持搜索与多个 RSS（登录后可个性化），提供公开 API；附带 Elite Dangerous 时间线、飞船与资料片索引、签名生成器；注册用户可提交条目、收藏与管理，作者可认领条目。**注意**：社区维护，条目可能过时（站点有状态标记）。
- **EDAstro**：交互式银河图与星区查看器、地图/图表库、Galactic Records、**探索热力图**（见下条）、旅行史视频生成器、探索提示与飞船模板、舰船命名生成器；约 **2.08 亿星系**社区数据库，有公开 API，支持 EDMC / EDDiscovery / EDDN 上传；同时托管下述 GEC 社区 POI 目录。**注意**：依赖玩家上报，站点明示数据"可能不完全准确"，非 Frontier 官方。
- **探索热力图（Exploration Heat Map / Visited Systems Heat Map）**：EDAstro 的 [Visited Systems 图](https://edastro.com/mapcharts/galaxy.html) 按玩家上报的已访问星系数给每个像素着色，分 **Indexed Heat Map（线性）**与 **Logarithmic Heat Map（对数）**，另有 Region / Sector 叠加、Monochrome、每 10 ly 内 10+/20+ 星系筛选以及 **Exploration Saturation（探索饱和度）**图；[说明页](https://edastro.com/mapcharts/descriptions.html) 明确统计的是 EDDN / EDSM 上报密度、用来看「哪里容易遇到已标注星系」，**不等于真实探索度或天体分布**；[旅行史热力图视频](https://edastro.com/mapcharts/video.html) 每周更新（带衰减 / 衰减+累计）。**非游戏内功能、非 Frontier 官方**。
- **GEC（Galactic Exploration Catalog，银河探索目录）**：托管在 EDAstro 的社区 **POI（兴趣点）** 共享系统，玩家投稿有趣、美丽、稀有或异常的**永久性**地标（临时/会消失的现场不予收录），按类别（Community、Deep Space Outpost、Green Gas Giants、Nebulae、Notable Stellar Phenomena、Planetary Features、Sights and Scenery、Stellar Features、Tourist Beacons 等）与银河区域浏览；有管理员审批、探索者 **1–5 星评分**与员工精选、`Report POI` 报错机制，提交时若该星系在 EDSM 有 GMP 条目会自动关联。公开 API：`/gec/json/all`、`/combined`（GEC+GMP）、`/rare`、`/single/{ID}`、`/nearest/{x}/{y}/{z}`、`/categories`、`/stats`，采用 EDSM 的 GMP-JSON 格式；EDMC / EDDiscovery 支持上传数据。投稿要求：英文、附截图、地表坐标、不得重复或过度投稿、避免商业名/流行文化/在世人物命名。**内容许可 CC BY-NC-SA 3.0**（与本库 CC BY-NC-SA 4.0 同系列兼容，但引用具体条目文字仍须保留原署名并以相同方式共享），非 Frontier 官方。主页 https://edastro.com/gec ；规则 https://edastro.com/gec/rules ；API 说明 https://edastro.com/gec/APIinfo 。
## 相关页面

- [[new-player-guide]] — 新手入门（含基本工具推荐）
- [[player-groups]] — 知名玩家组织、PMF 与招募渠道
- [[bgs-manipulation]] — BGS日常操作中如何利用这些工具
- [[colonization-planning]] — 殖民规划工具使用
- [[trade-optimization]] — 贸易工具与社区承包商
- [[diplomacy]] — 外交平台列表
- [[engineering]] — 使用Inara查询工程师需求
- [[fleet-carriers]] — 航母成本/维护计算器与 CATS 自动驾驶的分工
- [[source-ed-bgs-guide]] — BGS指南的参考书目附录
- [[source-ed-colonization-guide]] — 殖民手册的链接与资源附录
- [[source-ed-steam-beginner-guide]] — Steam 新手教学

## 来源

- [[source-ed-bgs-guide]] — BGS 指南（"BGS必备的互联网资源与软件工具箱"章节）
- [[source-ed-colonization-guide]] — 殖民手册（附录B链接和资源）
- [[source-ed-steam-beginner-guide]] — Steam 新手教学（工具推荐分散在各章中）
- CATS / CTS 仓库 — https://github.com/mck-9061/CATS （README，2026-12-16 读取）、https://github.com/congenial-acorn/CTS 与 EDCodex 条目 https://edcodex.info/?m=tools&entry=621 （CTS 说明与分叉关系）

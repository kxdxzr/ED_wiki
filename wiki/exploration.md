---
tags: [entity, exploration, career, odyssey]
type: entity
---

# 探索 (Exploration)

## 概述

探索是 Pilots Federation 认可的飞行员职业之一：驾驶舰船前往有人空间（Bubble）之外，扫描星系并出售星图数据赚取信用点与 Pilots Federation 探索等级。核心工具链是**发现扫描器（Discovery Scanner）→ 全光谱星系扫描器（FSS）→ 详细地表扫描器（DSS）**，出售对象是 Universal Cartographics（空间站服务）或特定**舰队航母**的 Cartographics 服务。

探索收入同时推进探索等级、与地球化候选（[[colonization]]）、Codex 图鉴（[[galaxy]]）、外星生物学采样（[[exobiology]]，见该页）都有交叉。

[[galaxy-map]] · [[celestial-bodies]] · [[ranks]] · [[ships]] · [[fleet-carriers]] · [[odyssey]] · [[colonization]] · [[ship-operations]]

## 探索等级

等级按**出售星图数据的累计利润**计算（另计：远离 Sol 驾驶 SRV、发现新材料、完成 VIP 客运任务等也有少量进度）。以下利润阈值为社区统计估算，官方未公开精确数字。Elite I–V 威望等级为 Odyssey 时代新增（Horizons/Odyssey v4.0+ 客户端均可推进）。

> 来源：Fandom Explorer 页（2026-11-11 抓取）。

| 等级 | 累计利润要求 (Cr) |
|------|------------------|
| Aimless | 0 |
| Mostly Aimless | 40,000 |
| Scout | 270,000 |
| Surveyor | 1,140,000 |
| Trailblazer | 4,200,000 |
| Pathfinder | 10,000,000 |
| Ranger | 35,000,000 |
| Pioneer | 116,000,000 |
| Elite | 320,000,000 |
| Elite I | 640,000,000 |
| Elite II | 945,000,000 |
| Elite III | 1,255,400,000 |
| Elite IV | 1,570,000,000 |
| Elite V | 1,884,000,000 |

每级附带专属舰船/套装贴花（Decal）。探索 Elite 等级解锁 Shinrarta Dezhra 许可（与全职业 Elite 共享，见 [[ranks]]）。

## 扫描工具链（Analysis Mode）

Beyond 3.3 起探索工具统一在**分析模式**（Analysis Mode）下工作：

1. **Honk（发现扫描）**——进入未扫描星系后按发现扫描器，一次性揭示所有天体的"存在信号"（约 500 Cr/天体起底价），社区因扫描音效称"honk"。
2. **FSS（全光谱星系扫描器）**——在分析界面调频逐个"解算"信号，获得天体的完整扫描数据（类型/质量等）。Discovery Scanner 等级只影响自动揭示距离，不影响数据价值。
3. **DSS（详细地表扫描器）**——**在超巡中**接近天体、减速到低/最低超巡速度后，向表面发射探针绘制地表（需分析模式）；**90% 覆盖后自动补全**；探针数不超过效率目标可获得**效率奖励**（效率目标随天体半径变化）。星带（asteroid cluster）扫描**无收益**，同一条带内扫描一处即自动"发现"整条带。

具体按键与操作流程见 [[ship-operations]]（FSS/DSS 探索节）。

> DSS 模块选择：优先**预改 V1**（人类科技商），探针半径 40；常规 G5 只有 30。详见 [[modules-optional]] 的 DSS 段。

## 数据出售规则

- 出售入口：空间站 Starport Services 的 **Universal Cartographics** 标签页；部分舰队航母若开放 Cartographics 服务也可出售（见 [[fleet-carriers]]）。
- **距离限制**：不能在距数据来源星系 20 ly 以内的空间站出售。
- 标签归属按**出售**判定：最先出售数据的人获得 "First Discovered By"（FSS 首发现）/"First Mapped By"（DSS 首测绘）标签，而不是最先扫描的人。标签在星系图悬停/选中该天体时对全服玩家可见。
- 首绘（First Mapped）另有 **+50% 出售加成**，同时天体打上 First Mapped 标签；未亲自扫描的玩家看到的仍是 "Unexplored"。

## 价值计算

### 影响价值的因素

- **数据质量层级**：Honk 底价（约 500 Cr）＜ FSS 完整扫描 ＜ DSS 测绘 ＜ 首发现/首绘加成。
- **天体类型**：最值钱的行星是 Earth-like World（ELW）、Water World（WW）、Ammonia World（AW）和一切可地球化候选；最值钱的恒星是黑洞和中子星。最不值钱的是岩石/冰/岩冰天体（社区统称 "rice"）。
- **可地球化性**：位于恒星宜居带（Goldilocks zone）的候选获得倍率——可地球化候选只出现在 Water World（约 2×）、High Metal Content（约 6×）、Metal-Rich 与 Rocky（约 3×）。
- **质量**：同类天体内质量越大越值钱（可地球化除外时仍小于更高级类天体）。
- **首发现（FD）**：FSS 首发现标签带来显著加成（见下表 FSS+FD 列）。

### 不影响价值的因素

出售点距离（20 ly 规则除外）、外观特征（颜色/陨石坑/峡谷）、材料含量、可着陆性、轨道参数（半长轴/偏心率/倾角等）、恒星物性（质量/绝对星等/年龄/半径/自转/表面温度）、行星物性（半径/自转/温度/大气/火山/气压）。

### 扫描价值表

> 来源：Fandom Explorer 页（2026-11-11 抓取）；数值自 Beyond 3.3 起沿用，为**中位质量**天体的收益。

| 天体类型 | 可地球化 | FSS | FSS+FD | FSS+DSS | FSS+FD+DSS |
|----------|----------|-----|--------|---------|------------|
| Ammonia World | 否 | 143,463 | 373,004 | 597,762 | 1,724,965 |
| Earth-like World | 否 | 270,290 | 702,753 | 1,126,206 | 3,249,900 |
| Water World | 否 | 99,747 | 259,343 | 415,613 | 1,199,337 |
| Water World | 是 | 268,616 | 698,400 | 1,119,231 | 3,229,773 |
| High Metal Content | 否 | 14,070 | 36,581 | 58,624 | 169,171 |
| High Metal Content | 是 | 163,948 | 426,264 | 683,116 | 1,971,272 |
| Icy Body | 否 | 500 | 1,300 | 1,569 | 4,527 |
| Metal Rich Body | 否 | 31,632 | 82,244 | 131,802 | 380,341 |
| Rocky Body | 否 | 500 | 1,300 | 1,476 | 4,260 |
| Rocky Body | 是 | 129,504 | 336,711 | 539,601 | 1,557,130 |
| Rocky Ice Body | 否 | 500 | 1,300 | 1,752 | 5,057 |
| Class I Gas Giant | 否 | 3,845 | 9,997 | 16,021 | 46,233 |
| Class II Gas Giant | 否 | 28,405 | 73,853 | 118,354 | 341,536 |
| Class III Gas Giant | 否 | 995 | 2,587 | 4,145 | 11,963 |
| Class IV Gas Giant | 否 | 1,119 | 2,910 | 4,663 | 13,457 |
| Class V Gas Giant | 否 | 966 | 2,510 | 4,023 | 11,609 |
| 氨基生命气巨 | 否 | 774 | 2,014 | 3,227 | 9,312 |
| 水基生命气巨 | 否 | 883 | 2,295 | 3,679 | 10,616 |
| Helium-Rich 气巨 | 否 | 900 | 2,339 | 3,749 | 10,818 |
| Water Giant | 否 | 667 | 1,734 | 2,779 | 8,019 |

- FSS = 仅 FSS 扫描；FSS+FD = 获得首发现；FSS+DSS = 测绘且达到效率目标但非首绘；FSS+FD+DSS = 首发现 + 首绘 + 效率目标全达成（收益最高组合）。
- 恒星扫描、黑洞/中子星、信号源等另有独立数值；黑洞/中子星首发现收益显著高于普通恒星。
- **GGG（Green Gas Giant，绿色气态巨行星）**：带绿色着色气巨的社区叫法。它是**视觉变体，不是独立天体类别**，扫描收益按对应气巨等级（Class I–V 或带生命/富氦）计算，不会因为是绿色而额外加成。

> 恒星光谱型、行星/气巨全类型的中英对照与稀有度（含 Wolf-Rayet、碳星、氦气巨、水巨等稀有目标）见 [[celestial-bodies]]；本页只列收益。

## 选星技巧（高价值目标）

- 行星价值优先找 **F/G/K 类恒星**（最接近 Sol 的光谱型）系统；中子星系统出 ELW 的概率意外地高。
- O/B 类恒星系统年轻炽热，类地体少；M/L/T/Y 低温系统以冰体为主。
- 黑洞与中子星本身即高价值扫描目标，首发现尤甚。
- 可地球化候选肉眼不可辨，必须 FSS 后看星系图标注；粗判：行星质量下限约为火星（0.1 地球质量/0.5 地球半径），宜居带半径≈√(恒星质量) AU（1 太阳质量≈1 AU），250–300 K 表温最理想，无大气也有候选。
- WW 本身即使不可地球化也有价值；气巨价值与有无生命基本无关。

## 燃料舀取

- 只能从**主序星**舀取：O/B/A/F/G/K/M，记忆口诀 "KGB-FOAM"。
- 低温恒星（M/K）更安全；F 及以上高温星容易过热，贴边时注意热管理（见 [[ship-operations]]）。
- Honk 可以在舀油的同时进行——边舀边收底价数据，不减速也有收入。
- 燃料耗尽可呼叫 Fuel Rats（见 [[player-groups]]）。

## 深空补给点

| 类型 | 特点 |
|------|------|
| 小行星基地（Asteroid Base） | 固定设施，多数服务正常价格；多位于 Bubble 附近的星云 |
| 舰队航母 | 可移动到银河任意处；服务/价格由舰长自定义（可能有限流、限 dock、收税），见 [[fleet-carriers]] |
| Colonia 地区 | 独立殖民地港口群 |
| Colonia Connection Highway | Bubble ↔ Colonia 沿途补给链 |
| Stuemeae FG-Y d7561 | 银心区域的老牌深空港口 |
| DSSA（Deep Space Support Array） | 2020 年建成的社区航母网络，每个 Galactic Region 至少一台救援/补给航母 |

另有非序列天体（Non-Sequence Objects）小技巧：星系图关掉所有恒星类型过滤后，残影小黑点多为黑洞系统。

### DSSA / STAR 深空补给航母

> 来源：[DSSA 公开航母表（Elite Dangerous Utilities，数据取自 DSSA Spreadsheet）](https://edutilities.redsupergiant.uk/customtable/display?id=dssa) / [DSSA 论坛帖](https://forums.frontier.co.uk/threads/the-deep-space-support-array-dssa-a-fleetcomm-initiative.540166/) / [FCOC STAR 倡议公告](https://forums.frontier.co.uk/threads/introducing-the-star-strategic-tritium-rescue-initiative.600140)。距 Sol 距离由 Spansh `/api/systems/search` 逐星系查询（2026-11-29）。

**DSSA（Deep Space Support Array）** 是 FleetComm 发起的社区项目：在银河各区域部署常驻玩家航母，提供接近标准空间站的服务（维修、军械库、船坞、配船、Universal Cartographics、Vista Genomics、酒吧、Pioneer Services 等），供深空探索者补给、修船、卖数据。**STAR（Strategic Tritium & Rescue）** 由 FCOC、DSSA、Fuel Rats 与 Hull Seals 联合运营，维护约 30 个带氚的补给站与救援航母，并从 Bubble / Colonia Bridge 运送补贴氚。STAR 的氚补给站清单在 FCOC Discord 的 `#tritium-depots` 频道（见 [[tools-and-resources]] 的 FCOC 条目），官网无公开完整表。

下表是从 DSSA 公开表（97 条）中挑出的 **20 台代表性航母**；"捐赠"列是该航母请求的物品，不是已确认库存：

| 呼号 | 名称 | 星系 | 区域 | 距 Sol (ly) | 主要服务 | 捐赠请求 |
|------|------|------|------|-------------|----------|----------|
| V6W-63K | **[DSSA-HQ] Procul Umbra** | Smootoae QY-S d3-202 | Formorian Frontier | 51,798 | 全服务（维修/补给/船坞/配船/UC/Vista/酒吧/Pioneer） | — |
| X2J-19Z | DSSA Distant Worlds | **Beagle Point** | The Abyss | 65,279 | 全服务 + 安全仓库 | Tritium |
| TFF-34Z | DSSA Sleeper Service | Oorb Broae DF-A e6 | Galactic Centre | 29,929 | 维修/军械/配船/UC | Tritium |
| K8N-LTJ | DSSA Pride of Tel Fyr | Aiphaisty OD-T e3-4 | Outer Orion-Perseus Conflux | 38,582 | 补给/维修/船坞/配船/安全仓库/UC | Tritium |
| QBN-LKW | [EDS] DSSA Enigma | Hypuejaa RT-Q e5-83 | Inner Orion-Perseus Conflux | 30,442 | 全服务 + 安全仓库 | Tritium |
| TZN-77T | Voqooway Eternal | Voqooe BI-H d11-864 | Odin's Hold | 18,509 | 维修/船坞/配船/UC/Vista/Pioneer | 氚与其他开采物 |
| QLZ-NQZ | DSSA Ironside | Plaa Aec RY-B b41-1 | Hawking's Gap | 10,881 | 补给/维修/军械/船坞/配船 | Tritium |
| FHH-7QZ | DSSA King's Pass | Nuekea RP-M d8-161 | Norma Expanse | 16,718 | 补给/维修/军械/船坞/配船/UC | Tritium |
| MNG-B0Z | DSSA Nereus' Deep | Engopr YH-L b14-2 | Achilles's Altar | 24,658 | 全服务 | Tritium |
| QHW-0XX | DSSA Dryman's Hope | Eock Prau WD-T d3-1 | Dryman's Point | 32,891 | 全服务 + 安全仓库 | Tritium |
| KBZ-B0Z | DSSA Callisto | Phraa Blao HO-S c20-7 | Arcadian Stream | 36,206 | 补给/维修/船坞/配船/UC/Vista/酒吧 | Tritium |
| X8N-0KL | DSSA Bougainville | Eock Bluae QL-X c1-1 | Trojan Belt | 31,594 | 补给/维修/赏金兑现/船坞/配船/UC | Tritium |
| X5N-57Y | DSSA Gam Nine | Pla Aick GA-A e1 | Lyra's Song | 35,413 | 全服务 | Tritium |
| Y6K-74Z | DSSA Glomar Explorer | Oob Aoscs BW-E d11-52 | Norma Expanse | 24,619 | 全服务 + 安全仓库 | Tritium |
| KHL-6QT | DSSA Tiamat | Blie Eun RS-U e2-2 | Vulcan Gate | 23,899 | 补给/维修/军械/UC/Vista | Tritium |
| K5M-3KH | DSSA Destiny Ascension | Scheau Blao TB-A c28-271 | Ryker's Hope | 33,740 | 全服务 | — |
| VFT-WVF | DSSA Sea Of Silence | Cumbuia BL-P e5-44 | Orion-Cygnus Arm | 28,057 | 补给/维修/军械/UC/Vista | UC、Vista |
| T2X-16T | DSSA GILLES VILLENEUVE | Abairdy XR-I b26-0 | Sagittarius-Carina Arm | 45,172 | 全服务 | Tritium |
| V8K-N0X | DSSA Undaunted | Eishoqs QM-J c10-1 | Outer Arm | 32,128 | 补给/维修/军械/UC/Vista/酒吧/Pioneer | Tritium |
| T4Z-T6B | DSSA Vermilion | Scheau Prou OI-Z d1-1 | Aquila's Halo | 43,968 | 全服务 | Tritium |

> ⚠️ **使用注意**：DSSA 表为社区维护，完整 97 条见上方链接；表中 "Until" 日期有多条已过期（如 2023–2025），**可能已退役或搬迁**，出发前务必在游戏内/EDMC/Inara 核对航母是否仍在、服务是否在线、是否有停靠限制。玩家航母由私人运营，"捐赠"只是请求，不保证有货；STAR 氚价通常高于市场但可救急。**不要把本表当作实时导航数据**。

## 日志与景点

- **Tourist Beacon**：全银河 700+ 处，多为纯文本日志。
- **地标星系**：银河之巅（HIP 58832 / Rackham's Peak）、Collection of Wonders、Great Annihilator、Mitterand Hollow 等见 [[galaxy]]。
- **废弃聚居地**：INRA 基地、Project Dynasty 站点等，含音频日志（AX 剧情线相关，见 [[anti-xeno]]）。
- **世代飞船（Generation Ship）**：全部可通过 Ship Log Uplink 下载音频日志（背景见 [[fsd-technology]]）。
- 着陆与足迹：默认 **Planetary Approach Suite** 可降零大气天体；**Advanced Planetary Approach Suite** 可降 0–0.1 atm 微弱大气天体。无人天体着陆自动获得 **First Footfall（首足）** 标签并有探索加成；离 Bubble 越远原始天体越多。

## 与其他系统的关系

- **VIP 客运任务**：完成 VIP 观光任务计入探索等级进度（见 [[missions]]）。
- **行星与大气**：行星档案字段、大气类型/成分与可着陆条件见 [[celestial-bodies#大气与可着陆条件]]。
- **地球化候选**：探索发现的 Terraforming Candidate 星系是殖民扩张的目标池（见 [[colonization]]、[[colonization-planning]]）。
- **外星生物学**：Odyssey 的太空生物采样出售给 Vista Genomics，独立于 Universal Cartographics（见 [[exobiology]]）。
- **探索船推荐**：见 [[ships]]（探索船分类与 SCO 优化船）。

## 版本历史

- Beyond 3.3（2018-12）：Analysis Mode 重做探索玩法，Honk/FSS/DSS 三件套成型，效率奖励与首绘加成实装。
- Odyssey（2021-05）：探索 Elite I–V 威望等级实装；First Footfall 实装。
- 2020：社区 DSSA 深空航母网络完工。

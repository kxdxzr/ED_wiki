---
tags: [entity, exploration, career, odyssey]
type: entity
---

# 探索 (Exploration)

## 概述

探索是**飞行员联合会（Pilots Federation）**认可的飞行员职业之一：驾驶舰船前往有人空间（Bubble）之外，扫描星系并出售星图数据赚取信用点与飞行员联合会探索等级。核心工具链是**发现扫描器（Discovery Scanner）→ 全光谱星系扫描器（FSS）→ 详细表面扫描仪（DSS）**，出售对象是寰宇制图（Universal Cartographics，空间站服务）或特定**舰队航母**的 Cartographics 服务。

探索收入同时推进探索等级、与地球化候选（[[colonization]]）、Codex 图鉴（[[galaxy]]）、外星生物学采样（[[exobiology]]，见该页）都有交叉。

[[galaxy-map]] · [[celestial-bodies]] · [[ranks]] · [[ships]] · [[fleet-carriers]] · [[odyssey]] · [[colonization]] · [[ship-operations]]

## 探索等级

等级主要按**出售星图数据的累计利润**计算；其他推进方式：**驾驶 SRV**（所处星系离 Sol 越远，推进越多——指在远离 Sol 的星系里开 SRV，不是开着 SRV 离开 Sol）、在行星/卫星表面采集材料（**首次发现新材料有显著加成**）、完成 VIP 客运任务。以下利润阈值为社区统计估算，官方未公开精确数字。Elite I–V 威望等级为 Odyssey 时代新增（Horizons/Odyssey v4.0+ 客户端均可推进）。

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

1. **发现扫描（Honk）**——进入未扫描星系后按发现扫描器，一次性揭示所有天体的"存在信号"（约 500 Cr/天体起底价），社区因扫描音效得名。
2. **FSS（全光谱星系扫描器）**——在分析界面调频逐个"解算"信号，获得天体的完整扫描数据（类型/质量等）。当前版本的 发现扫描器 与 FSS 都是**所有飞船内置、无等级**的扫描器（旧版 Basic/Intermediate/Advanced 三档 D-Scan 已于 3.3 移除）；数据价值由扫描深度决定（发现扫描底价 ＜ FSS 完整扫描 ＜ DSS 测绘），与模块等级无关。
3. **DSS（详细表面扫描仪）**——**在超巡中**接近天体、减速到低/最低超巡速度后，向表面发射探针绘制地表（需分析模式）；**90% 覆盖后自动补全**；探针数不超过效率目标可获得**效率奖励**（效率目标按天体质量确定，约 2–22 枚）。星带（asteroid cluster）扫描**无收益**，同一条带内扫描一处即自动"发现"整条带。

具体按键与操作流程见 [[ship-operations]]（FSS/DSS 探索节）。

> DSS 模块选择：优先**预改 V1**（人类科技商），探针半径 40；常规 G5 只有 30。详见 [[modules-optional]] 的 DSS 段。

### DSS 效率扫描（Efficiency Target）

DSS 测绘收益由「扫描深度」和「是否达到效率目标」共同决定。效率目标显示在 DSS 界面右下角，是完成本次测绘允许使用的**探针数上限**，**按天体质量**确定（不是按半径），范围约 **2–22 枚**：小卫星常见 2 枚，气态巨行星可达 21–22 枚，高价值世界（HMC、水世界、氨基世界、类地世界）通常 6–7 枚。

**奖励机制**：若命中探针数 **≤ 效率目标**，出售数据时获得效率奖励——测绘档收益由 FSS 完整扫描的 **4 倍**提高到 **5 倍**，相当于在普通 DSS 测绘基础上 **+25%**。超过目标数仍可完成测绘，但没有效率奖励。该奖励与首发现（First Discovery）、首绘（First Mapped By）标签的加成叠加，具体数值见下方「各天体扫描收益」表。

**操作要点**：
- 只能在**超巡**中使用，减速到低/最低油门（约 **30 km/s**）；锁定目标天体、处于分析模式，并将 DSS 加入火力组后按扳机打开探针界面。
- 探针弹匣 3 发，几秒内自动补充，实际可连续发射，不必等上一枚命中。
- 探针沿引力弧线飞行：瞄天体正中为正面、地平线标记为两侧、越过地平线为背面；在「MISS」提示出现的临界角度稍内侧发射，可绕过正面落到背面。
- 覆盖率达到 **90%** 即自动补全到 100%，无需追求逐点覆盖。
- 距离天体越近，弧线越好控制、飞行时间越短，越容易把探针送到背面。
- 环带同样可用探针揭示资源热点：单个环带只需 **1 枚**；若环系有缝隙分成多段（如 B/C 环），**每个分段各需 1 枚**。

**探针半径**：游戏内 stock 显示 **20**；常规工程师的扩大探针扫描半径（Expanded Probe Scanning Radius）满级 G5 为 **30**，人类科技经纪商预改 V1 为 **40**（相当于 +100%），见 [[modules-optional]] 的 DSS 段。

## 数据出售规则

- 出售入口：空间站 Starport Services 的 **寰宇制图** 标签页；部分舰队航母若开放 Cartographics 服务也可出售（见 [[fleet-carriers]]）。
- **距离限制**：不能在距数据来源星系 20 ly 以内的空间站出售。
- 标签归属按**出售**判定：最先出售数据的人获得 "First Discovered By"（FSS 首发现）/"First Mapped By"（DSS 首测绘）标签，而不是最先扫描的人。标签在星系图悬停/选中该天体时对全服玩家可见。
- 首绘（First Mapped）另有 **+50% 出售加成**，同时天体打上 First Mapped 标签；未亲自扫描的玩家看到的仍是 "Unexplored"。

## 价值计算

### 影响价值的因素

- **数据质量层级**：发现扫描底价（约 500 Cr）＜ FSS 完整扫描 ＜ DSS 测绘 ＜ 首发现/首绘加成。
- **天体类型**：最值钱的行星是 Earth-like World（ELW）、水世界（Water World，WW）、Ammonia World（AW）和一切可地球化候选；最值钱的恒星是黑洞和中子星。最不值钱的是岩石/冰/岩冰天体（社区统称 "rice"）。
- **可地球化性**：位于恒星宜居带（Goldilocks zone）的候选获得倍率——可地球化候选只出现在水世界（约 2×）、高金属含量天体（High Metal Content，约 6×）、Metal-Rich 与 Rocky（约 3×）。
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

> 恒星光谱型、行星/气巨全类型的中英对照与稀有度（含沃尔夫-拉叶（Wolf-Rayet）、碳星、氦气巨、水巨等稀有目标）见 [[celestial-bodies]]；本页只列收益。

## 选星技巧（高价值目标）

- 行星价值优先找 **F/G/K 类恒星**（最接近 Sol 的光谱型）系统；中子星系统出 ELW 的概率意外地高。
- O/B 类恒星系统年轻炽热，类地体少；M/L/T/Y 低温系统以冰体为主。
- 黑洞与中子星本身即高价值扫描目标，首发现尤甚。
- 可地球化候选肉眼不可辨，必须 FSS 后看星系图标注；粗判：行星质量下限约为火星（0.1 地球质量/0.5 地球半径），宜居带半径≈√(恒星质量) AU（1 太阳质量≈1 AU），250–300 K 表温最理想，无大气也有候选。
- WW 本身即使不可地球化也有价值；气巨价值与有无生命基本无关。

## 燃料舀取

- 只能从**主序星**舀取：O/B/A/F/G/K/M，记忆口诀 "KGB-FOAM"。
- 低温恒星（M/K）更安全；F 及以上高温星容易过热，贴边时注意热管理（见 [[ship-operations]]）。
- 发现扫描可以在舀油的同时进行——边舀边收底价数据，不减速也有收入。
- 燃料耗尽可呼叫燃油鼠（Fuel Rats），见 [[player-groups]]。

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

**DSSA（Deep Space Support Array）** 是 FleetComm 发起的社区项目：在银河各区域部署常驻玩家航母，提供接近标准空间站的服务（维修、军械库、船坞、配船、寰宇制图、Vista 基因学（Vista Genomics）、酒吧、Pioneer Services 等），供深空探索者补给、修船、卖数据。**STAR（Strategic Tritium & Rescue）** 由 FCOC、DSSA、燃油鼠 与 Hull Seals 联合运营，维护约 30 个带氚的补给站与救援航母，并从 Bubble / Colonia Bridge 运送补贴氚。STAR 的氚补给站清单在 FCOC Discord 的 `#tritium-depots` 频道（见 [[tools-and-resources]] 的 FCOC 条目），官网无公开完整表。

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

### Colonia Bridge 全部站点

> 来源：[Colonia Connection Highway（Fandom ED Wiki 镜像，CC BY-SA）](https://elite.mistflux.co.uk/wiki/Colonia_Connection_Highway)，页面最后编辑 2026-01-20；阶段与数量另见官方 Galnet（[第一期 30 艘](https://www.elitedangerous.com/en-US/news/galnet/twin-initiatives-for-colonia-bridge-project)、[第二期再 26 艘](https://www.elitedangerous.com/en-US/news/galnet/colonia-bridge-project-extended-to-3308)、[第三期 6 座 Ocellus 星港](https://www.elitedangerous.com/news/galnet/additional-services-planned-for-colonia-bridge)）。

**Colonia Bridge** 是 Brewer Corporation 与 Colonia Council 于 3307-10-07 启动的补给链工程：第一期 30 艘固定巨船（3307-10-28）、第二期再 26 艘（3307-11-25），共 **56 艘 CB 巨船**，每 400–500 ly 一站；第三期（3308-01-06～28）在关键位置建成 **6 座 Ocellus 星港**；第四期（3308-02-10～03-10）补齐服务。截至 3308-01-27，整条 Colonia Connection Highway 有 **65 个有人星系、82 个港口**，从 Alcor 延伸到 Colonia。

**56 艘 Colonia Bridge 巨船**（距 Sol / 距 Colonia 为 Fandom 表中记录的直线距离，单位 ly）：

| 编号 / 名称 | 星系 | 阶段 | 距 Sol | 距 Colonia |
|-------------|------|------|--------|------------|
| CB-1 Argon's Reach | Col 359 Sector UM-T c4-6 | 第1期 | 335 | 21,705 |
| CB-2 Memories of Oresrati | Snake Sector OD-S b4-2 | 第1期 | 610 | 21,441 |
| CB-3 Geo Chandler Memorial | IC 1287 Sector RO-Q b5-1 | 第1期 | 1,007 | 20,997 |
| CB-4 Danieros Serenity | Pru Euq WO-D b53-8 | 第1期 | 1,387 | 20,665 |
| CB-5 Ultzer-Noromia | Bleae Thua KY-L c7-12 | 第1期 | 1,849 | 20,294 |
| CB-6 Carbis Bay | Blu Thua AI-A c14-10 | 第1期 | 2,105 | 20,112 |
| CB-7 Endless Flight | Bleae Thua WD-M b49-1 | 第1期 | 2,563 | 19,676 |
| CB-8 Tamandua | Smojue PZ-R c4-5 | 第1期 | 3,003 | 19,282 |
| CB-9 Monolith | Smojue IY-Q b32-1 | 第1期 | 3,488 | 18,825 |
| CB-10 EVERGREEN | Droju OH-T a99-0 | 第1期 | 3,851 | 18,467 |
| CB-11 Junoo's Leap | NGC 6530 Sector ZE-X b2-0 | 第1期 | 4,215 | 18,115 |
| CB-12 The Plutonium Pearl | Lagoon Sector NI-S b4-10 | 第1期 | — | — |
| CB-13 The Pit Stop | Bleia Dryiae HK-Y c17-9 | 第1期 | 4,875 | 17,472 |
| CB-14 Ashwin's Delight | Trifid Sector GW-W d1-220 | 第1期 | 5,221 | 17,148 |
| CB-15 Sevastopol | Bleia Dryiae EE-E d13-178 | 第1期 | 5,336 | 16,905 |
| CB-16 Colonia Bridge | Omega Sector VE-Q b5-15 | 第1期 | 5,513 | 16,612 |
| CB-17 Tsumago | Gria Drye IR-F a38-10 | 第1期 | 5,960 | 16,171 |
| CB-18 RBNF Orbital | Byeia Eurk OC-I b37-13 | 第1期 | 6,389 | 15,744 |
| CB-19 Kastilione's Vault | Byeia Eurk IE-L b49-4 | 第1期 | 6,686 | 15,447 |
| CB-20 Colonia Bridge | Eagle Sector IR-W d1-117 | 第1期 | 7,018 | 15,113 |
| CB-21 Ragnar's Rest | Plaa Aescs QD-T c3-28 | 第1期 | 7,249 | 14,808 |
| CB-22 Colonia Bridge | Lysoosms YS-U d2-61 | 第1期 | 7,467 | 14,555 |
| CB-23 Colonia Bridge | Rohini | 第1期 | 7,692 | 14,315 |
| CB-24 Colonia Bridge | Nyeajaae SC-B b33-7 | 第1期 | 8,139 | 13,864 |
| CB-25 Colonia Bridge | Nyeajaae NB-Q b52-14 | 第1期 | 8,607 | 13,397 |
| CB-26 Passarola | Flyiedge VN-W c4-51 | 第2期 | 9,028 | 12,976 |
| CB-27 Stargazer's Legacy | Flyiedge KP-K b27-6 | 第2期 | 9,475 | 12,528 |
| CB-28 Red Panda Rest Stop | Flyiedge JE-Z b46-9 | 第2期 | 9,954 | 12,049 |
| CB-29 P.T.N. Profit's Prophet | Skaude DR-A c2-1 | 第2期 | 10,377 | 11,627 |
| CB-30 Ironstar Varangia | Skaude ZK-X e1-203 | 第2期 | 10,825 | 11,185 |
| CB-31 Leaping Frog | Skaudai GM-S b35-5 | 第2期 | 11,245 | 10,770 |
| CB-32 Song of Deimos | Skaudai AO-V b47-0 | 第2期 | 11,522 | 10,493 |
| CB-33 Jewel of Pirigen | Skaudai CH-B d14-34 | 第2期 | 11,797 | 10,220 |
| CB-34 Hotel Canonnia | Prua Phoe MI-B b17-5 | 第2期 | 12,216 | 9,799 |
| CB-35 Amanogawa Tenjin | Prua Phoe VF-M d8-1046 | 第2期 | 12,633 | 9,386 |
| CB-36 Reaper's Respite | Prua Phoe PI-I b55-3 | 第2期 | 13,098 | 8,916 |
| CB-37 Mami Wata | Clooku VJ-E b16-27 | 第2期 | 13,568 | 8,443 |
| CB-38 Senner's Triumphal Rush | Clooku AA-Q b37-41 | 第2期 | 14,035 | 7,973 |
| CB-39 Dumont's Demoiselle | Clooku QA-E c28-713 | 第2期 | 14,454 | 7,561 |
| CB-40 MANLALAKBAY | Stuelou UT-E b17-51 | 第2期 | 14,920 | 7,100 |
| CB-41 S. Daskalova | Stuelou VV-X c17-395 | 第2期 | 15,306 | 6,718 |
| CB-42 Colonia's Endeavour | Gandharvi | 第2期 | — | — |
| CB-43 PBO Headquarters | Blua Eaec RD-Z d1-1228 | 第2期 | 16,070 | 5,962 |
| CB-44 Entire Prize | Blua Eaec WW-E c14-1293 | 第2期 | 16,455 | 5,579 |
| CB-45 Inter Mundos | Blua Eaec US-Z b46-4 | 第2期 | 16,896 | 5,132 |
| CB-46 Viride Umbrella | Boelts ZN-Y b5-69 | 第2期 | 17,348 | 4,677 |
| CB-47 Manatee Lounge | Boelts UB-P b24-98 | 第2期 | 17,788 | 4,238 |
| CB-48 The Butinière | Boelts YK-P c21-5 | 第2期 | 18,224 | 3,798 |
| CB-49 Lajeado | Eoch Flyuae PL-D c138 | 第2期 | 18,687 | 3,324 |
| CB-50 The Green Star | Eoch Flyuae ZU-Y b17-16 | 第2期 | 19,100 | 2,907 |
| CB-51 Constellation | Kashyapa | 第2期 | 19,470 | 2,532 |
| CB-52 Nikita Orbital | Eoch Flyuae QK-E d12-2118 | 第1期 | 19,923 | 2,081 |
| CB-53 Aburaya | Dryio Flyuae KV-P b8-112 | 第1期 | 20,370 | 1,637 |
| CB-54 Hussars Inn | Dryooe Flyou NQ-G b27-103 | 第1期 | 20,821 | 1,193 |
| CB-55 V.I.T.R.I.O.L | Dryooe Flyou WB-T b47-10 | 第1期 | 21,306 | 704 |
| CB-56 Colonia Bridge | Eol Prou GE-A c1-291 | 第1期 | 21,659 | 343 |

**6 座 Colonia Bridge Ocellus 星港**（均建在同一星系的 CB 巨船旁，距离沿用该星系记录）：

| 星港 | 星系 | 同星系巨船 | 距 Sol | 距 Colonia |
|------|------|------------|--------|------------|
| Zerreiss Station | Pru Euq WO-D b53-8 | CB-4 Danieros Serenity | 1,387 | 20,665 |
| Helgrind Gateway | NGC 6530 Sector ZE-X b2-0 | CB-11 Junoo's Leap | 4,215 | 18,115 |
| Vladmir McDoogle's Triumph | Flyiedge VN-W c4-51 | CB-26 Passarola | 9,028 | 12,976 |
| Canonn Complex | Prua Phoe MI-B b17-5 | CB-34 Hotel Canonnia | 12,216 | 9,799 |
| Promium Relay | Blua Eaec WW-E c14-1293 | CB-44 Entire Prize | 16,455 | 5,579 |
| Venatores Hub | Eoch Flyuae QK-E d12-2118 | CB-52 Nikita Orbital | 19,923 | 2,081 |

> **注意**：原表 `CB-12 The Plutonium Pearl` 与 `CB-42 Colonia's Endeavour` 未给出距离，记“—”。表中还混有非 Bridge 的顺路站点（Mammon Monitoring Facility、Hillary Depot、Eagle Sector Secure Facility、Caravanserai 等 Colonia Connection / Blue Star Line / Detention Centre / Asteroid Base），它们不属于 56+6 的 Colonia Bridge 工程。距离为社区记录，不保证随版本更新。
## 日志与景点

- **Tourist Beacon**：全银河 700+ 处，多为纯文本日志。
- **未注册通讯信标（Unregistered Comms Beacon / UCB）**：自动卫星定时播放**加密音频**，多在整点、部分在 15/30/45 分；需靠近 500 m 内锁定收听，内容通常要解码，**多与社区解谜/剧情谜题相关**（Formidine Rift、Conflux 的 Dynasty 站点、Sol/Achenar/Gateway 数字信标等，见 Canonn Codex）；详见 [[signal-sources]]。
- **地标星系**：银河之巅（HIP 58832 / Rackham's Peak）、Collection of Wonders、Great Annihilator、Mitterand Hollow 等见 [[galaxy]]。
- **废弃聚居地**：INRA 基地、Project Dynasty 站点等，含音频日志（AX 剧情线相关，见 [[anti-xeno]]）。
- **世代飞船（Generation Ship）**：全部可通过 Ship Log Uplink 下载音频日志（背景见 [[fsd-technology]]）。
- **探索热力图（第三方，非游戏内功能）**：EDAstro 的 visited-systems heat map 用颜色显示玩家上报星系密度（Indexed / Logarithmic、Region/Sector 叠加、探索饱和度），可用来找「哪里已被探索 / 哪里偏门」；**只反映上报数据，不等于真实探索度**。入口与口径见 [[tools-and-resources]]「参考站点详解」EDAstro 条。
- 着陆与足迹：默认 **行星进近套件（Planetary Approach Suite）** 可降零大气天体；**高级行星进近套件（Advanced Planetary Approach Suite）** 可降 0–0.1 atm 微弱大气天体。无人天体着陆自动获得 **首踩（First Footfall）**标签并有探索加成；离 Bubble 越远原始天体越多。

## 与其他系统的关系

- **VIP 客运任务**：完成 VIP 观光任务计入探索等级进度（见 [[missions]]）。
- **行星与大气**：行星档案字段、大气类型/成分与可着陆条件见 [[celestial-bodies#大气与可着陆条件]]。
- **地球化候选**：探索发现的 Terraforming Candidate 星系是殖民扩张的目标池（见 [[colonization]]、[[colonization-planning]]）。
- **外星生物学**：Odyssey 的太空生物采样出售给Vista 基因学，独立于寰宇制图（见 [[exobiology]]）。
- **探索船推荐**：见 [[ships]]（探索船分类与 SCO 优化船）。

## 版本历史

- Beyond 3.3（2018-12）：Analysis Mode 重做探索玩法，发现扫描/FSS/DSS 三件套成型，效率奖励与首绘加成实装。
- Odyssey（2021-05）：探索 Elite I–V 威望等级实装；首踩实装。
- 2020：社区 DSSA 深空航母网络完工。

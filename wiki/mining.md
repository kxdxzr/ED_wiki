---
tags: [entity, mining, trade, bgs]
type: entity
date: 2026-11-20
---

# 采矿 (Mining)

## 概述

采矿是精英：危险中获取矿物和金属的核心活动，同时也是BGS贸易桶的重要组成部分。当前版本有两条并行的采矿线：

- **太空采矿**：飞船在行星环或小行星带作业，分 **激光**（表面矿床）、**次表层导弹**、**核心爆破** 三种取矿方式。
- **地表热点采矿**：4.4.1.0（2026-09-02）随 **Rhino SRV** 加入，用轨道 DSS 找地表矿点，部署 **Mining Rig** 自动抽取，再用 Rhino 的货舱与精炼厂（Refinery）回收。

采矿是一种稳定的信用币来源，也用于获取工程改造材料（原始类）。BGS 中采矿活动属于贸易桶，可在当地产生影响力效应。参见 [[bgs-manipulation]]。

商品价格与矿物类型速查见 [[commodities]]（261 种标准商品）与 [[rare-commodities]]（143 种稀有商品），总览见 [[commodities-and-materials]]；`raw/commodities/_index.json` 收录全部 404 种商品。

## 矿床类型与工具

| 矿床 | 位置 | 对应工具 | 要点 |
|------|------|----------|------|
| **表面矿床 (Surface Deposit)** | 小行星表面 | Mining Laser / Mining Volley Repeater | 最基础、最稳定的取矿方式；碎片用货舱勺或收集无人机（Collector Limpet）回收 |
| **次表层矿床 (Sub-surface Deposit)** | 小行星浅层 | Sub-surface Displacement Missile | 导弹钻入后按住扳机，在界面提示的最佳时机释放；C1 弹药少，优先 C2 |
| **深层核心 (Deep Core)** | 小行星核心 | Seismic Charge Launcher + Abrasion Blaster | 向裂缝装药并调到最佳当量后引爆；裂开后用磨料爆破器打掉表面矿床 |
| **地表热点 (Surface Deposit)** | 可着陆行星表面 | Rhino + Mining Rig | 轨道 DSS 发现紫色信号；部署钻机自动抽取，Rhino 回收并精炼 |

辅助装备：

- **详细表面扫描仪（Detailed Surface Scanner，DSS）**：向行星环发射探针可显示热点；对可着陆行星扫描可发现地表采矿信号。
- **脉冲波分析仪（Pulse Wave Analyser）**：在环带中脉冲扫描，高亮有可采矿床（尤其核心）的小行星。
- **Prospector Limpet**：查看小行星成分与矿床位置；勘探过的岩石产量提升（社区实测：E 1.5× / D 2× / C 2.5× / B 3× / A 3.5×，Frontier 未公布）。
- **收集无人机**：自动收集碎片，是吨/小时的关键。
- **精炼厂**：把碎片精炼成商品；高级精炼厂最多 10 个料仓，可同时处理多种矿。
- **Cargo Scoop / Cargo Rack**：收集碎片与装载成品。

## 采矿方式

### 激光采矿 (Laser Mining)
- **适用矿物**: 铂金(Platinum)、锇(Osmium)、溴榄石(Bromellite)、钐(Samarium)等
- **必需装备**: 采矿激光(Mining Laser)、精炼厂(Refinery)、收集无人机(Collector Limpet)
- **最佳地点**: 铂金重叠热点(Platinum Hotspot Overlap)
- **效率**: 约5000万Cr/小时（Python 配置；Type-11 Prospector 可进一步提高）

### 次表层采矿 (Sub-surface Mining)
- 用**浅层开采导弹（Sub-surface Displacement Missile）**打击岩石上标记的次表层矿床。
- 命中后界面会出现一条能量/进度条，按住扳机让导弹在岩石内推进，在最佳区间释放才能取得完整碎片；过早或过晚都会减产。
- 适合在环带中遇到高价值次表层矿（如 icy 环的 Tritium、LTD）时补充收益，不必只盯着核心。

### 核心爆破采矿 (Core Mining)
- **适用矿物**: 虚空蛋白石(Void Opals)、低温钻石(LTDs)、铝榴石(Alexandrite)等
- **必需装备**：脉冲波分析仪（Pulse Wave Analyser）、震波装药发射器（Seismic Charge Launcher）、磨蚀激光（Abrasion Blaster）
- **流程**:
  1. 使用脉冲波分析仪扫描小行星带 → 寻找发亮目标
  2. 探测无人机附着小行星 → 确认核心裂隙
  3. 在裂隙中放置地震炸药 → 调到最佳当量后引爆
  4. 用磨料爆破器打掉裂开后暴露的表面矿床，收集碎片
- **最佳飞船**: **Type-11 Prospector**（激光/核心/次表层不换装，机动性足以穿梭碎块堆）；**Python 现在只是预算/廉价选择**，不再是采矿首选

### 地表热点采矿（Rhino，4.4.1.0）
- **前置**：Odyssey + **Rhino SRV**（Vodel，60,387 Cr）与 **Large Planetary Vehicle Hangar**（大型行星车机库；普通 PVH 装不下 Rhino；**Mk II 版只是更轻的同容量变体，仅 Ana2 / 里海 / PC2 / T11 可装**）。**注意**：该机库只能装在**具备舰载机库（SLF bay / Vessel Hangar）搭载能力**的船上（兼容舰共 14 艘，含 Anaconda Mk II，全部为 SLF-capable），但**不需要实际装备 SLF 或配 NPC 船员**；反过来也成立：EDSY 中 Large PVH 与 Vessel Hangar 的 `reserved` 船表完全一致（同为 14 艘），**能装 SLF 机库的船也能装大型 PVH**；只是槽位等级不同（Vessel Hangar C5–C7，Large PVH C2/C4/C6），槽位不足时不能同时装。
- **找矿**：轨道上用 DSS 扫描可着陆行星，行星表面会出现新的采矿信号；在轨道巡航中选中信号，可在左侧 Contacts 面板看到该点的具体矿物与材料。
- **部署（关键：不能落地）**：飞船必须**悬停**在离地约 **30 m 以内**，落地后反而没有部署选项——这与 Scarab / Scorpion 的「着陆→机库滑出」相反。**高于阈值时部署项根本不可用，HUD 只显示 `Altitude too high`**（不是弹窗、也没有「警告后仍可强投」），必须继续下降，压进阈值后 Deploy 才出现；按下后 Rhino 从悬停的母舰**垂直自由下落到地面**，既不弹射也不走机库滑轨。落地后驶入目标区开启**行星矿物扫描仪（Planetary Mineral Scanner）**，地面矿床以紫色高亮。
  - 「约 30 m」是社区实测口径（INARA 日志、ED Field Manual、Buur Pit / Mile 13 / Dynobot 演示视频一致），**Frontier 未公布精确数值**；实操中 20–30 m 都能成功投放，未见有人做出「31 m 失败 / 30 m 成功」的精确阈值测试。
  - 已知问题：**Panther Clipper Mk II** 悬停时船体贴在 0 km（车体压在地形上）而非约 30 m，对位投放困难（Frontier issue tracker #87752，社区报告）。
- **放钻机**：把车停在矿床上方，用次要射击键（钻机舱）**按住**部署 Mining Rig；同一矿点可部署多台，但**钻机之间需保持约 75 m 间距**（社区实测，部分报告 75–100 m）才能放下——这是单一矿点往往放不满 6 台的原因。
- **回收**：钻机自动工作并装满内部存储（每台 12 单位）；在 Contacts 中选择钻机 → **Prepare for mineral collection**，钻机折叠后把车开到其正上方回收，矿石进入 Rhino 的机载精炼厂。
- **转运**：Rhino 货舱 **72 t**，可召回母船后把成品转移至飞船货架。回收/装卸**不需要悬停**：把母舰叫来（着陆或低空悬停都行），地面出现黄色登机框，把车开进框内 Board，或在面板 4 用 **Transfer** 直接转运货物，Rhino 由自身推进器抬升入舱。

| Rhino / Mining Rig 数据 | 数值 |
|------------------------|------|
| Rhino 价格 / 座位 | 60,387 Cr / 3 人（支持 multicrew） |
| Rhino 货舱 | 72 t |
| Rhino 极速 / 装甲 / 护盾 | 45 m/s / 324 / 80 |
| 随车钻机总数 | 12 台 |
| 同时部署上限 | 6 台（硬上限；另需钻机间距约 75 m 才能部署下一台，社区实测，单一矿点常放不满 6 台） |
| 单台钻机内部存储 | 12 单位 |
| 热点耗尽后补给 | 约 2 周 |

> 地表热点与环带热点一样会被采空；2026-09 的社区测试确认地表矿床约两周刷新。钻机可现场 synth 补充。

## 环带矿物表

下表列出可在行星环中采到的 30 种商品、是否存在 **热点**，以及四种环类型各自支持的矿床。**★ = 可形成热点**；**核 = 核心爆破**；**激 = 激光 / 磨料 / 次表层**；**核+激 = 两种矿床都有**；**— = 无**。

| 商品 | 类型 | 银河均价 (Cr) | 热点 | Rocky | Metal Rich | Metallic | Icy |
|------|------|--------------:|:----:|:-----:|:----------:|:--------:|:---:|
| Hydrogen Peroxide | Chemicals | 3,160 | — | — | — | — | 激 |
| Water | Chemicals | 278 | — | — | — | — | 激 |
| Cobalt | Metals | 3,762 | — | 激 | — | — | — |
| Gold | Metals | 47,610 | — | — | 激 | 激 | — |
| Osmium | Metals | 45,198 | — | — | 激 | 激 | — |
| Palladium | Metals | 50,639 | — | — | — | 激 | — |
| Platinum | Metals | 58,263 | ★ | — | 核 | 核+激 | — |
| Praseodymium | Metals | 8,620 | — | — | 激 | 激 | — |
| Samarium | Metals | 25,852 | — | 激 | 激 | 激 | — |
| Silver | Metals | 37,223 | — | — | 激 | 激 | — |
| Alexandrite | Minerals | 217,277 | ★ | 核 | 核 | — | 核 |
| Bauxite | Minerals | 1,140 | — | 激 | — | — | — |
| Benitoite | Minerals | 149,395 | ★ | 核 | — | — | — |
| Bertrandite | Minerals | 18,817 | — | — | 激 | 激 | — |
| Bromellite | Minerals | 30,424 | ★ | — | — | — | 核+激 |
| Coltan | Minerals | 6,163 | — | 激 | 激 | — | — |
| Gallite | Minerals | 11,915 | — | 激 | 激 | 激 | — |
| Grandidierite | Minerals | 197,292 | ★ | — | — | — | 核 |
| Indite | Minerals | 11,389 | — | 激 | 激 | 激 | — |
| Lepidolite | Minerals | 771 | — | 激 | 激 | — | — |
| Lithium Hydroxide | Minerals | 5,673 | — | — | — | — | 激 |
| Low Temperature Diamonds | Minerals | 106,353 | ★ | — | — | — | 核+激 |
| Monazite | Minerals | 200,975 | ★ | 核 | 核 | 核 | — |
| Musgravite | Minerals | 198,613 | ★ | 核 | — | — | — |
| Painite | Minerals | 53,016 | ★ | — | 核 | 核+激 | — |
| Rhodplumsite | Minerals | 176,839 | ★ | 核 | 核 | 核 | — |
| Rutile | Minerals | 2,083 | — | 激 | — | — | — |
| Serendibite | Minerals | 172,711 | ★ | 核 | 核 | 核 | — |
| Uraninite | Minerals | 2,957 | — | 激 | 激 | — | — |
| Void Opals | Minerals | 135,214 | ★ | — | — | — | 核 |

> **口径提醒**：环带表来自 Fandom `Miner`（2026-11-20 抓取，原表更新不频繁），与商品库 `producer` 字段对个别商品的口径可能不同（例如 Diamond 在商品库标为 Surface Mining only，环带表未列）。实际矿床以游戏内 DSS / 勘探无人机读数为准。Alexandrite 的 Rocky 环在本表只标「核」（核心爆破），不是「核+激」；原表更新不频繁，遇到时以勘探结果确认。

## 地表热点矿物表

下表是 Rhino 地表热点可采的商品、出现的地体类型，以及社区统计的卖价。**HMC = High Metal Content World，MR = Metal Rich Body，Rocky = Rocky Body，岩冰 = Rocky Ice World，Icy = Icy Body**。

| 商品 | 类型 | 银河均价 (Cr) | HMC | Metal Rich | Rocky | 岩冰 | Icy | 表内均价 / 最高 (Cr) |
|------|------|--------------:|:---:|:----------:|:-----:|:----:|:---:|---------------------:|
| Helium | Chemicals | 73,920 | ✔ | ✔ | ✔ | ✔ | — | 102,861 / 591,360 |
| Helium-3 | Chemicals | 76,079 | — | — | — | — | ✔ | 96,223 / 553,040 |
| Tritium | Chemicals | 51,707 | — | — | — | — | ✔ | 53,311 / 61,894 |
| Gold | Metals | 47,610 | ✔ | ✔ | ✔ | — | — | 48,005 / 282,678 |
| Iridium | Metals | 129,763 | ✔ | ✔ | ✔ | — | — | 208,463 / 1,038,104 |
| Lithium | Metals | 1,772 | ✔ | ✔ | ✔ | — | — | 2,099 / 2,892 |
| Osmium | Metals | 45,198 | ✔ | ✔ | ✔ | — | — | 56,471 / 273,000 |
| Palladium | Metals | 50,639 | ✔ | ✔ | ✔ | ✔ | — | 52,167 / 302,136 |
| Platinum | Metals | 58,263 | ✔ | ✔ | ✔ | — | — | 70,998 / 333,030 |
| Samarium | Metals | 25,852 | ✔ | ✔ | ✔ | — | — | 28,362 / 154,266 |
| Silver | Metals | 37,223 | ✔ | ✔ | ✔ | — | — | 37,743 / 219,318 |
| Tantalum | Metals | 4,044 | ✔ | ✔ | ✔ | — | — | 14,360 / 15,582 |
| Thorium | Metals | 11,317 | ✔ | ✔ | ✔ | — | — | 12,297 / 12,917 |
| Titanium | Metals | 1,208 | ✔ | ✔ | ✔ | — | — | 4,800 / 5,865 |
| Uranium | Metals | 2,869 | ✔ | ✔ | ✔ | — | — | 7,599 / 8,587 |
| Alexandrite | Minerals | 217,277 | — | — | ✔ | — | — | 229,207 / 714,088 |
| Bastnasite | Minerals | 66,401 | — | — | ✔ | — | — | 78,583 / 531,208 |
| Deuterium | Minerals | 34,171 | — | — | ✔ | ✔ | ✔ | 40,762 / 273,368 |
| Diamond | Minerals | 90,081 | ✔ | ✔ | ✔ | — | — | 134,784 / 720,648 |
| Grandidierite | Minerals | 197,292 | — | — | ✔ | — | — | 213,547 / 571,800 |
| Haematite | Minerals | 1,791 | ✔ | ✔ | ✔ | ✔ | — | 2,800 / 10,044 |
| Jadeite | Minerals | 42,383 | — | — | ✔ | — | — | 42,770 / 179,421 |
| Low Temperature Diamonds | Minerals | 106,353 | — | — | ✔ | ✔ | ✔ | 130,184 / 384,562 |
| Magnesite | Minerals | 31,985 | — | — | ✔ | — | — | 38,198 / 255,880 |
| Monazite | Minerals | 200,975 | — | — | ✔ | — | — | 268,661 / 865,908 |
| Olivine | Minerals | 26,242 | — | — | ✔ | ✔ | — | 31,417 / 209,936 |
| Periclase Dunite | Minerals | 129,763 | — | — | ✔ | — | — | 204,168 / 1,038,104 |
| Quartz Pyroxenite | Minerals | 39,009 | — | — | ✔ | — | — | 46,469 / 312,072 |
| Rhodplumsite | Minerals | 176,839 | ✔ | — | ✔ | — | — | 187,921 / 826,249 |
| Ruby | Minerals | 73,655 | ✔ | ✔ | ✔ | — | — | 110,381 / 589,240 |
| Sapphire | Minerals | 81,044 | ✔ | ✔ | ✔ | — | — | 128,050 / 648,352 |
| Serendibite | Minerals | 172,711 | — | — | ✔ | — | — | 188,438 / 570,948 |
| Thortveitite | Minerals | 129,763 | — | — | ✔ | — | — | 203,892 / 1,038,104 |
| Uraninite | Minerals | 2,957 | — | — | ✔ | — | — | 3,006 / 17,166 |

> 地表表来自 Frontier 论坛 `Rhino Surface Hotspot list`（Connor11223，2026-09-04），经 Fandom `Miner` 转载；**表内均价/最高是社区统计的成交价，不是银河均价**，会随经济类型、需求与 BGS 状态大幅波动。最高价常见于需求叠加（Investment / 安居乐业（Civil Liberty） / 海盗袭击（Pirate Attack） 等）或偏远高价站。

## 价格与收益观察

- **高价值矿必须按采矿方式区分——获取效率差异很大，不能只看单价**：
  - **核心爆破（Seismic Charge，需探矿找有裂隙的小行星）**：Alexandrite（GAP 217,277）、Monazite（200,975）、Musgravite（198,613）、Grandidierite（197,292）、Rhodplumsite（176,839）、Serendibite（172,711）、Benitoite（149,395）、Void Opals（135,214）、LTD（106,353）。**单价最高，但找点 + 炸矿 + 收碎片耗时长，单位时间吨数低**，适合追求单趟高价的玩法。
  - **激光 / 次表层（Metallic / Icy 热点，连续输出 + 收集器回收）**：代表 Platinum（58,263，Metallic 核+激）、LTD（106,353，Icy 核+激，也可核心）。**单价低于核心矿，但吨/小时稳定**；成型矿船（[[mining#采矿船推荐|Type-11 Prospector]] + 采矿连发器 + Mk II 采矿多用途控制器）长期刷钱常优于追高单价核心矿。
  - **地表钻机（Rhino + Mining Rig，4.4.1.0）**：Monazite（社区均价 268,661）、Alexandrite（229,207）、Grandidierite（213,547）、Iridium（208,463）、Periclase Dunite（204,168）、Thortveitite（203,892）、Serendibite（188,438）、Rhodplumsite（187,921）。优势是**单人最多 6 台钻机并行**，适合等待核心刷新或跑图途中顺路采；缺点是部署/回收繁琐（钻机需相隔约 75 m，单一矿点常放不满 6 台），**单位时间收益未必超过成型环带矿船**。
- 同一商品在环带表与地表表中的价格不可直接比较：前者是商品库**银河均价**，后者是社区统计**卖价**；同一矿也能用不同方式采（如 Monazite / Alexandrite 环带核心与地表均可），效率与价格口径都不同，实际交易看 Inara / Spansh 的实时需求。
- **「高价值矿」不是 HGE**：HGE（High Grade Emissions，高等级排放信号）掉落的是 **G5 制造材料**，没有商品价格；高价值矿指可买卖的矿产品，其**银河均价（GAP）**见 [[commodities]] 与 `raw/commodities/_index.json`，环带表与地表表也逐项列出 GAP（地表表另列社区成交均价/最高价）。例：Alexandrite 217,277、Monazite 200,975、Musgravite 198,613、Grandidierite 197,292、Void Opals 135,214 Cr。
- **最高价值范围（地表社区成交「表内均价 → 最高」，不是保底价）**：Iridium 208,463 → **1,038,104**、Periclase Dunite 204,168 → **1,038,104**、Thortveitite 203,892 → **1,038,104**、Monazite 268,661 → **865,908**、Rhodplumsite 187,921 → **826,249**、Alexandrite 229,207 → **714,088**、Grandidierite 213,547 → **571,800**、Serendibite 188,438 → **570,948** Cr/t。最高值常来自需求叠加（Investment / 安居乐业（Civil Liberty） / 海盗袭击（Pirate Attack））或偏远高价站，波动很大；环带核心矿表只有 GAP，没有可靠的最高成交样本。

## 采矿船推荐

> 当前版本的默认答案是 **Type-11 Prospector**。它是唯一为采矿专门设计的飞船，专属武器与无人机控制器通常让它的吨/小时效率高于通用船。需要大型船时选 **Anaconda Mk II**——它是唯一能装 采矿连发器（Mining Volley Repeater） 的大型船，750 t 货舱 + C8 配电 + SCO 优化；Cutter / Panther Clipper Mk II 仅在特定货量需求下考虑。

### Type-11 Prospector（首选）

| 项目 | 数据 |
|:---|:---|
| 价格 / 停机坪 | 67,861,850 Cr（含默认配置）/ **中型** |
| 采矿武器槽 | 1×C3 + 2×C2 + 1×C1；另有 1×C2、3×C1 普通武器槽 |
| 配电 | **C7**——同级最大，采矿激光可长时间连续输出 |
| 可选内部 | 12 个（6/6/6/5/5/5/5/4/3/2/1/1），含 1 个 C5 专用无人机控制器槽、1 个 C5 舰载机库槽 |
| 最大货舱 | 288 t（默认 64 t） |
| 其他 | SCO 优化、4 个功能挂载、3 人船员 |

**专属优势**：

- **采矿连发器**（C3 大型采矿武器槽；Anaconda Mk II 也可装）：发射激光弹丸，提高碎片数量与高密度碎片概率；单靠它就能高效采完一颗小行星，不需要再堆普通采矿激光。
- **Mk II 采矿多用途无人机控制器（Mk II Mining Multi-Limpet Controller，5A）**：14 架无人机，采集/勘探二合一，一台顶多台普通控制器，省下槽位给货架。**这是 T11 相比 Anaconda Mk II 的核心优势**：Ana2 装不了 T11 专属的 5A Mk II 控制器（EDSY `reserved` 仅 T11），只能用普通控制器拼收集量——C3 Mining 多用途 4 架、7C/A Universal 8 架，或 Class 5/7 专用收集控制器 3/4 架。即使 Ana2 能装 2 门 采矿连发器，收集效率也难以匹配双 Repeater 的碎片产出（用户口径，实际取决于具体配装）。
- **MGPC 载体**：C7 配电在中型船里相对宽裕，因此 T11 也是 **MGPC（Modified 守护者等离子充能器（Guardian Plasma Charger），预改造守护者等离子充能器）** 不错的载体——该武器伤害极高，对配电余量要求较高；AX 用法见 [[anti-xeno]]。
- 12 个可选内部 + C7 配电 + 中型停机坪：容量、持续输出与出售点选择三者兼顾，且不换装即可切换激光/核心/次表层采矿。
- 机动性足以钻进核心爆破后的碎块堆，不像传统大型矿船那样笨重。

**注意**：

- 货舱上限约 288 t，单趟货量不如 Anaconda Mk II（750 t）/ Cutter / Panther Clipper Mk II；大型船减少回站次数，长时段批量刷同一种矿时仍有价值。
- **2026-01-22 已开放信用币购买**（官方 Galnet “Type-11 Prospector Enters Full Production”），ARX 抢先期已结束。

### Anaconda Mk II（大型首选）

| 项目 | 数据 |
|:---|:---|
| 价格 / 停机坪 | 384,958,850 Cr（含默认配置）/ 大型（需 Odyssey） |
| 采矿武器槽 | 1×C4 + 4×C3 + 2×C1（均可装采矿工具；Volley Repeater 用 C4/C3） |
| 配电 | **C8**——可同时驱动多门采矿激光 |
| 可选内部 | 12 个（8/7/7/6/5/5/5/4/4/3/2/1），含 1 个 C6 专用货舱 |
| 最大货舱 | **750 t**（默认 208 t） |
| 其他 | SCO 优化、8 个功能挂载、4 人船员、可载舰载机 |

- 与 T11 同样能装 **采矿连发器**，但货舱约为 T11 的 2.6 倍，适合长时间单点开采、减少回站。
- 没有 T11 专属的 5A Mk II 采矿多用途无人机控制器（14 架）；可用 C3 Mining 多用途（4 架）、7C/A Universal（8 架）或 Class 5/7 专用收集控制器（3/4 架）组合，但收集量仍受限，难以匹配 2 门 采矿连发器 的碎片产出（见上方 Type-11 Prospector 节）。
- 船体大、转向慢，在**海盗密集的 Haz RES**（主要以击杀海盗的战斗场景为主）不如中型船灵活；纯核心爆破仍优先 T11 / Python。

### 按需求选择

| 飞船 | 定位 | 说明 |
|:---|:---|:---|
| **Type-11 Prospector** | **默认首选 / 全能** | 吨/小时通常最高；专属采矿模块；中型停机坪 |
| **Anaconda Mk II** | **大型首选** | 750 t 货舱、C8 配电、同样能装 Mining Volley Repeater；需 Odyssey |
| Imperial Cutter | 传统大型激光 | 4 门采矿激光 + 512 t 货舱，需帝国军衔；无 Volley Repeater |
| Panther Clipper Mk II | 最大货舱 | 1,238 t 货舱，回站次数最少；无 Volley Repeater，转向笨重 |
| Anaconda（旧型） | 武装采矿 / 高海盗威胁区 | 跳跃好、无需军衔，可带武器自卫；适合以**击杀海盗为主、顺带采矿**的 RES 场景，不是采矿效率首选 |
| Python | 预算 / 纯核心 | 中型、灵活、便宜；核心爆破穿梭碎片方便 |
| Type-8 | 核心爆破 | SCO 优化、灵活；C4 配电弱，不适合激光 |
| Krait Mk II | 激光替代 | 与 Python 同级的中型平台 |
| Asp Explorer | 入门 | 最低推荐采矿船，激光/核心均可 |
| Type-9 | 预算大型 | 货舱大但慢、怕海盗 |
| Type-10 | 重装防御 / 高海盗威胁区 | 在 Haz RES 这类战斗场景生存力强，可边打边挖；采矿效率仍不如专用船 |

> 配置模板见 [[source-ed-bgs-guide]] 的采矿船配置表。Corsair 等中型新船在 Type-11 面前已无效率优势。Rhino 需要 **Large Planetary Vehicle Hangar**（普通版即可；**Mk II 只是更轻的同容量变体，不是必需**），选船时记得预留槽位。

> **RES 的两种语境**：RES 本身能提升采矿产出（见 [[mining#资源点类型]]），但它同时是最常见的击杀海盗地点。上表中 Anaconda（旧型）/Type-10 的“适合 Haz RES”指**战斗生存与自卫**（击杀海盗为主、顺带采矿），不是采矿效率推荐；纯采矿仍看 [[mining#采矿船推荐]] 的默认首选 T11。

## 采矿与BGS

- 采矿出售矿物属于**贸易桶** → 可提升控制派系影响力
- 团队采矿任务(50M Cr)是极高效的影响力与信用币双收手段
- 在扩张状态的星系中，团队采矿任务刷新频率高
- 铂金开采出售配合经济繁荣状态效果翻倍
- 将采矿获得的锇/溴榄石等任务矿物储存到航母，用于后续补交任务

### 在BGS-殖民中的应用
- 精炼厂星系的采矿产出（钢、钛、铝等建材）极大便利殖民建设
- 建设新一批星系时，**最先建设精炼厂星系**
- 本地精炼厂大幅减少殖民建材的运输距离

## 资源点类型

| 类型 | 海盗 | 产出 | 安保 | 说明 |
|:---|:---|:---|:---|:---|
| 常规小行星带 | 低 | 低 | 低 | 适合练习 |
| Low RES | 低 | 正常 | 有 | 新手推荐 |
| Medium RES | 中 | 略高 | 有 | 有安保巡逻 |
| High RES | 高 | 高 | 有 | 产出更好 |
| **Haz RES** | 极高 | 很高 | **无** | 无安保——20km内产出翻倍。出港后让海盗扫描你（空仓=安全）再开始采矿 |
| **热点重叠区** | 不定 | **最高** | 不定 | 2-3个 Platinum 热点重叠=最佳收益 |

### 激光采矿找点与效率（社区口径）

> 激光铂金是目前主流采矿玩法，但效率**高度依赖选点**：同样的船，在错误环里或单热点里可能只有正确重叠点的几分之一收益。以下为 SiriusCorp《Laser Mining Guide – Platinum Meta》（2026-01）与社区口径；数据会随版本/市场变化。

**1. 矿种与环类型（最容易踩的坑）**

- **Platinum 只能从 Metallic（金属）环激光开采**；Metal-rich（富金属）环里即使显示 Platinum 热点，也只能出核心矿，不能激光采。别看到 “Hotspot” 就下矿。
- 若天体有两个环，**靠内的 Ring A 才是 Metallic**（Ring 命名由内向外 A/B/C）。
- 激光采矿矿种：Platinum ⭐、Painite、Osmium（常与 Pt 伴生）；LTD 已被重削，不推荐。核心矿另见 [[mining#采矿方式]]。

**2. 热点与重叠**

- 用 **DSS** 探测行星环，寻找 **Platinum 热点**；**2–3 个热点重叠**是收益最高的点，重叠虽被削弱但仍明显优于单热点。
- 找最近重叠用 **Miner's Tool**（https://edtools.cc/miner）；社区汇总的知名重叠：
  - **Omicron Capricorni B** B1 Ring A（2× Pt 重叠，距 Sol 约 130 ly，有社区映射）
  - **Col 285 Sector KM-V d2-106** Planet 5 Ring A（2× Pt 重叠）
  - **Hyades Sector DB-X d1-112** Planet 2 Ring A（Pt/Painite 重叠）、**HIP 100449** Planet 5 Ring A（Pt/Painite）
  - **GCRV 1568** AB1 Ring A（2× Painite）
- 进入重叠区时往黄/橙圈叠加处下环；看不到圈时按 waypoint 中间下，或重登客户端。下降别太快，避免紧急制动损伤。

**3. RES 与海盗**

- **Haz RES 20 km 内产出翻倍**但无安保；Low / Medium / High RES 有安保巡逻、产出依次提高。
- 进环后先等约 **2 分钟**让 NPC 海盗 scan 你，扫完不会再刷；若 5 分钟无人则可开工。空仓时扫描通常安全。
- **不要为多装货拆护盾**；意外一次就可能损失数小时收益。

**4. 装备细节**

- **Prospector 必须 A 级**：等级越高，单块岩石出的碎片越多；**多用途无人机控制器（Multi Limpet Controller）不要当 Prospector 用**（C 级会显著减少碎片），只拿它当 collector 可以。
- **T11 专属**：采矿连发器 自带额外碎片，不要再装普通采矿激光；瞄准避免打碎碎片或打到自己，也不建议带战斗机/武器。
- 把搜集的碎片加入 Ignore 列表，避免精炼槽被不想要的矿堵住。

**5. 卖点与航行**

- 市场是动态的：用 **Inara** 查 Platinum，以当前星系为参考，筛卖价与停机坪；**只选 1 小时内更新**的站，老数据往往需求已被别人吃满。
- 站需求至少是你货量的 **4 倍**，否则触发 Bulk Tax 压低单价；也可卖给本星系正在收购的**舰队航母**（价略低但省路）。
- 在矿点附近站存一份**油勺（Fuel Scoop）+ FSD Booster**，卖货航程把 Collector 控制器换下来。
- 常见卖价约 **250k–300k+ Cr/吨**；Osmium 常与 Pt 一起挖到（约 360k Cr/吨），Gold/Silver/Palladium/Painite 也有价值。一次别供应超过站需求 10%。

> 更高阶的效率来自 **Mapped Mining（映射采矿）**：记住高产小行星的精确位置形成固定开采序列（见下节）。

### 映射采矿（Mapped Mining）

最高效率——提前记忆高产小行星的精确位置形成开采序列，跳过找矿探测时间。社区映射路线见 r/EliteMiners 的汇总帖；常见映射点如 Omicron Capricorni B B1 Ring A。映射会随版本/热点调整失效，出发前核对最近更新。

## 相关页面

- [[ships]] — 飞船全属性表与采矿船摘要
- [[modules]] — 采矿激光、勘探/收集无人机控制器与精炼机数值
- [[commodities]] — 全部标准商品与价格
- [[materials]] — 原材料与工程材料
- [[bgs-manipulation]] — 采矿在BGS贸易桶中的作用
- [[economy-types]] — 提取/精炼/工业经济链
- [[trade-optimization]] — 矿物贸易与运输
- [[colonization-planning]] — 精炼厂选址（含建材自给策略）
- [[engineering]] — 采矿获取工程材料
- [[source-ed-steam-beginner-guide]] — 原始资料来源

## 来源

- [[source-ed-steam-beginner-guide]] — Steam 新手教学 2026 版（第53-55章）
- [[source-ed-bgs-guide]] — BGS 指南（采矿船配置、采矿与贸易桶）
- Fandom ED Wiki：`Miner`（环带矿床表、地表热点表、Rhino 流程，2026-11-20 抓取）、`Rhino`、`Mining Rig`、`Alexandrite`、`Painite`、`Low Temperature Diamonds`、`Void Opals` 等商品页。
- Frontier Forums：`Rhino Surface Hotspot list`（Connor11223，2026-09-04）、钻机需相隔约 75 m 的玩家反馈（`The Rhino, and mining rigs` / `take your first look at the Rhino`）；Reddit：地表矿床约两周刷新（2026-09-19）、钻机间距约 75 m 实测（r/EliteDangerous）。
- Rhino 投放高度：INARA 日志《4. The New Rhino and Surface Mining》（Skorpion61，2026-09-08，「hover 30 m or less, cannot land to deploy」）、ED Field Manual《Surface Mining with the Rhino》（2026-09-14 版，引 Buur Pit / Mile 13 演示）、演示视频实际投放高度 20–24 m（Dynobot《Intro To Surface Mining》提示 `Altitude too high`；Mile 13《The Rhino Is Here!》明言「30 m or less」）。**Frontier 官方 4.4.1.0 更新说明未给出该数值**，故标为社区口径。
- Frontier Issue Tracker #87752 — Panther Clipper Mk II 悬停停留在 0 km、船体贴地而非约 30 m，导致 Rhino 对位困难（社区报告）。
- `raw/commodities/_index.json` — 商品类型与银河均价（404 种商品）。

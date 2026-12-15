---
tags: [entity, odyssey, engineering, materials, catalog]
type: entity
date: 2026-11-22
---

# Odyssey 材料全表 (Odyssey Materials Catalog)

## 概述

Odyssey 地面工程使用一套与飞船工程**完全独立**的材料池，社区常称**“步战材料”**或**“腿子材料”**。本页收录 **200 种可存储材料**：33 种资产（Assets，组件）、44 种物品（Goods）、123 种数据（Data）；另有 6 种消耗品。材料用于套装/武器升级、14 种套装改装与 11 种武器改装的消耗、以及地面工程师解锁与推荐。

> **佐证情况**：33 种资产及全部酒保值已由 Inara 逐项核对一致；**200 / 44 / 123 的精确分类数为 Fandom 快照**，EDCD FDevIDs 的 `microresources.csv` 仅 196 条记录，Inara 还列有本页 44 种物品之外的条目，目录可能不完整。升级/改装数量与信用点成本未找到独立来源，以 Fandom 口径为准。

> **术语澄清**：社区说的**“腿子”指 Odyssey 步行战斗**（地面 CZ、定居点、Operations 步战段），不是飞船或 SRV；“奥德赛材料 / 步战材料 / 腿子材料”就是本页这套套装与手持武器材料，**不能用于飞船模块**。飞船材料见 [[materials]]。术语总表见 [[abbreviations]]。

- 工程机制与改装效果见 [[engineering]]、[[engineering-blueprints]]
- 地面玩法与套装/武器见 [[odyssey]]
- 飞船材料（Raw/Manufactured/Encoded）见 [[materials]]；材料交易商规则见 [[materials-trading]]
- 原始数据：Fandom ED Wiki 各物品页的 `OdysseyItemInfobox`（2026-11-19 抓取）、`raw/engineering-manifest-5-odyssey.md`（2026-07-23）、EDOMH 本地化表

> **数据口径**：物品页的分类、售价、酒保兑换值与来源为 Fandom 快照；升级数量以套装/武器物品页为准。本地旧清单 `raw/engineering-manifest-5-odyssey.md` 的 G1→G5 数量（1/5/10/15）和工程师分配已过时，本页不采用；工程师会面/推荐条件以 Fandom 工程师页为准。社区数据可能随补丁变化。

## 材料分类与规则

| 类别 | 数量 | 存放 | 主要用途 | 酒保交易 |
|------|------|------|----------|----------|
| **Assets — Chemical** 化学品 | 10 | 飞船材料仓库（上限 1000） | 套装升级、化学类改装 | 可交换（仅限 Chemical 内） |
| **Assets — Circuit** 电路 | 12 | 飞船材料仓库（上限 1000） | 武器升级、电子类改装 | 可交换（仅限 Circuit 内） |
| **Assets — Tech** 科技 | 11 | 飞船材料仓库（上限 1000） | 套装/武器升级、技术类改装 | 可交换（仅限 Tech 内） |
| **Goods** 物品 | 44 | 飞船材料仓库（上限 1000） | 升级、工程师解锁、任务目标 | 只能出售 |
| **Data** 数据 | 123 | 飞船材料仓库（上限 1000） | 升级、改装、工程师解锁 | 只能出售 |
| **Consumables** 消耗品 | 6 | 背包（占物品格） | 战斗/探索消耗 | 不可交易 |

关键规则：

- **背包与仓库分离**：套装背包按资产 / 物品 / 数据分别计容（见下表）；飞船材料仓库按资产 / 物品 / 数据各 1000 单位。
- **资产可交换，物品/数据只能卖**：站点大厅的 Bartender（酒保）只在 Chemical / Circuit / Tech 各自类别内交换资产；物品与数据出售换信用点，不能互换。
- **酒保按 barter 值折算**：每种 Asset 有独立的兑换值（见下表），跨级交换有损耗，向下兑换（高 value → 低 value）通常更划算。具体比例以游戏内为准。
- **数据下载可能违法**：定居点数据端口中部分数据属于非法下载，会触发警报与武装响应；下载前先看清标记，或在低风险时段操作。
- **重置实例 ≠ relog**：定居点储物柜与数据端口要在**离开实例后**（超巡离开再降回）才重新生成；在定居点内重登反而会让当前实例的容器保持空置。只有**任务目标**的 Impact Site（如回收 Memory Chip 的卫星）会在 relog 后重生，且不要拾取任务物品。

套装背包基础容量：

| 套装 | Assets | Goods | Data | 合计 |
|------|---------|-------|------|------|
| **Maverick** | 60 | 40 | 20 | 120 |
| **月神套装（Artemis）** | 40 | 20 | 10 | 70 |
| **Dominator** | 20 | 10 | 10 | 40 |

> `Extra Backpack Capacity` 改装在上述基础上叠加增量（Maverick +60/+40/+20，月神套装 +40/+20/+10，Dominator +20/+10/+10），但**不增加消耗品携带量**——尽管游戏内描述写成“consumable capacity”。
>
> 建筑代码：AGRI 农业、HAB 居住、LAB 实验室、SEC 安保、RES 研究、PROC 加工、STO 仓储、EXT 提取、PWR 能源、CMD 指挥、DORM 宿舍、OPR 运营、IND 工业。

## 升级材料 (G1→G5)

套装与武器出厂为 G1；G2→G5 共 **4 次升级**，每次解锁 1 个改装槽，最多 4 个改装。升级在 **Pioneer Supplies** 柜台进行，消耗材料 + 信用点。

### 套装升级（每件）

所有套装共用同一套数量，仅“专用 Asset”不同：

| 升级 | Suit Schematic | Health Monitor | Manufacturing Instructions | 专用 Asset | Graphene | 信用点 |
|------|----------------|----------------|----------------------------|------------|----------|--------|
| G1→G2 | 1 | 1 | 1 | 2 | 2 | 600,000 |
| G2→G3 | 2 | 2 | 2 | 5 | 5 | 2,250,000 |
| G3→G4 | 4 | 4 | 4 | 9 | 9 | 4,500,000 |
| G4→G5 | 5 | 5 | 5 | 12 | 12 | 7,500,000 |
| **单件合计** | **12** | **12** | **12** | **28** | **28** | **14,850,000** |

专用 Asset：

| 套装 | 专用 Asset | 类型 |
|------|------------|------|
| **Maverick**（马弗里克） | Carbon Fibre Plating | Tech |
| **月神套装（Artemis）** | Aerogel | Chemical |
| **Dominator**（主宰） | Titanium Plating | Tech |

> 三套套装全部升到 G5：Suit Schematic ×36、Health Monitor ×36、Manufacturing Instructions ×36、Graphene ×84、三种专用 Asset 各 ×28、信用点约 44.55M。

### 武器升级（每把）

| 升级 | Weapon Schematic | 专用 Gas | 专用 Asset 1 | 专用 Asset 2 | Manufacturing Instructions | 信用点（Karma/TK） | 信用点（Manticore） |
|------|------------------|----------|--------------|--------------|----------------------------|--------------------|----------------------|
| G1→G2 | 1 | 1 | 2 | 2 | 1 | 500,000 | 700,000 |
| G2→G3 | 2 | 2 | 5 | 5 | 2 | 1,875,000 | 2,625,000 |
| G3→G4 | 4 | 4 | 9 | 9 | 4 | 3,750,000 | 5,250,000 |
| G4→G5 | 5 | 5 | 12 | 12 | 5 | 6,250,000 | 8,750,000 |
| **单把合计** | **12** | **12** | **28** | **28** | **12** | **12,375,000** | **17,325,000** |

按制造商：

| 制造商 | 型号 | 专用 Gas | 专用 Asset 1 | 专用 Asset 2 |
|--------|------|----------|--------------|--------------|
| **Kinematic (Karma)** | AR-50、C-44、P-15、L-6 | Compression-Liquefied Gas | Tungsten Carbide（Tech） | Weapon Component（Tech） |
| **Takeda (TK)** | Aphelion、Eclipse、Zenith | Ionised Gas | Microelectrode（Circuit） | Optical Fibre（Circuit） |
| **Manticore** | Executioner、Intimidator、Oppressor、Tormentor | Ionised Gas | Chemical Superbase（Chemical） | Microelectrode（Circuit） |

> TK 页面缺失 G3/G5 信用点，按同制造商同级 Karma 数值（1.875M / 6.25M）补全后合计 12.375M；Manticore 合计以 Executioner 为例为 17.325M。实际数值以游戏内为准。

### 规划建议

- **先升 1 套套装 + 1–2 把武器**，不要三套齐升；Graphene 与 Manufacturing Instructions 是共同瓶颈。
- G3 预改造装备可直接从 G3 开始改装，**跳过 G2–G3 的材料**；每周四维护后检查高人口军事经济空间站的 Pioneer Supplies。
- 多余资产通过酒保同类别兑换，优先换成 Graphene、Weapon Component、Microelectrode 等通用高消耗项。

## 改装材料 (Modifications)

套装与武器各有 **4 个改装槽**，随 G2→G5 逐级解锁（G2 1 槽、G3 2 槽、G4 3 槽、G5 4 槽）。每次改装支付一次材料 + 信用点；同一改装不能重复安装。下表费用来自 Fandom 各改装页（2026-11-19 抓取）。

### 套装改装（14 种）

| 改装 | 效果 | 材料（数量） | 信用点 | 可安装工程师 |
|------|------|--------------|--------|--------------|
| Added Melee Damage | 提高近战伤害 | Epinephrine ×5、Micro Thrusters ×8、Combat Training Material ×5、Combatant Performance ×5 | 页面未列 | Eleanor Bresa、Jude Navarro、Kit Fowler |
| Combat Movement Speed | 提高战斗状态移动速度 | Evacuation Protocols ×5、Genetic Research ×3、Epinephrine ×5、PH Neutraliser ×8 | 750,000 | Baltanos、Terra Velasquez、Yarden Bond |
| Damage Resistance | 提高伤害抗性 | Titanium Plating ×3、Carbon Fibre Plating ×3、Epoxy Adhesive ×8、Weapon Inventory ×5、Ballistics Data ×5 | 750,000 | Eleanor Bresa、Jude Navarro、Uma Laszlo |
| Enhanced Tracking | 增强目标追踪 | Transmitter ×3、Circuit Board ×3、Topographical Surveys ×5、Stellar Activity Logs ×5、Spectral Analysis Data ×5 | 750,000 | Domino Green、Oden Geiger、Rosa Dayette |
| Extra Ammo Capacity | 增加弹药携带量 | Weapon Component ×3、Recycling Logs ×8、Weapon Test Data ×5、Production Reports ×5 | 750,000 | Eleanor Bresa、Jude Navarro、Kit Fowler |
| Extra Backpack Capacity | 提高背包容量（见上方容量表） | Epoxy Adhesive ×5、Memory Chip ×3、Weapon Inventory ×5、Chemical Inventory ×5、Digital Designs ×5 | 750,000 | Domino Green、Rosa Dayette、Wellington Beck |
| Faster Shield Regen | 提高护盾恢复速度 | Reactor Output Review ×5、Ion Battery ×3、Micro Transformer ×8、Electrical Wiring ×8 | 750,000 | Eleanor Bresa、Kit Fowler、Uma Laszlo |
| Improved Battery Capacity | 提高电池容量 | Reactor Output Review ×5、Maintenance Logs ×8、Ion Battery ×3、Micro Supercapacitor ×5、Electrical Wiring ×5 | 750,000 | Oden Geiger、Rosa Dayette、Wellington Beck |
| Improved Jump Assist | 增强跳跃/喷气背包辅助 | G-Meds ×5、Micro Thrusters ×3、Motor ×5、Topographical Surveys ×5 | 750,000 | Baltanos、Hero Ferrari、Yarden Bond |
| Increased Air Reserves | 增加氧气储备 | Oxygenic Bacteria ×5、PH Neutraliser ×8、Pharmaceutical Patents ×3、Air Quality Reports ×8 | 750,000 | Baltanos、Hero Ferrari、Terra Velasquez |
| Increased Sprint Duration | 延长冲刺时间 | Oxygenic Bacteria ×5、Chemical Catalyst ×8、Troop Deployment Records ×3、Gene Sequencing Data ×3、Clinical Trial Records ×3 | 750,000 | Baltanos、Hero Ferrari、Terra Velasquez |
| Night Vision | 开启夜视 | Surveillance Equipment ×5、Surveillance Logs ×3、Radioactivity Data ×3、NOC Data ×3、Circuit Switch ×5 | 1,000,000 | Oden Geiger、Yi Shen |
| Quieter Footsteps | 降低脚步声 | Settlement Assault Plans ×3、Tactical Plans ×5、Patrol Routes ×5、Micro Hydraulics ×3、Viscoelastic Polymer ×8 | 1,000,000 | Yarden Bond、Yi Shen |
| Reduced Tool Battery Consumption | 降低工具耗电 | Electrical Fuse ×3、Micro Transformer ×5、Electrical Wiring ×8、Reactor Output Review ×5 | 500,000 | Domino Green、Rosa Dayette、Wellington Beck |

### 武器改装（11 种，部分按制造商分列）

| 改装 | 效果 | 适用 | 材料（数量） | 信用点 | 可安装工程师 |
|------|------|------|--------------|--------|--------------|
| Audio Masking | 声音掩蔽，降低射击声 | 全武器 | Audio Logs ×3、Patrol Routes ×5、Scrambler ×5、Transmitter ×8、Circuit Board ×3 | 1,000,000 | Yarden Bond、Yi Shen |
| Faster Handling | 提高开镜/操作速度 | 全武器 | Viscoelastic Polymer ×3、Operational Manual ×5、Combatant Performance ×5、Combat Training Material ×5 | 500,000 | Baltanos、Hero Ferrari、Yarden Bond |
| Greater Range | 增加射程 | Karma | Metal Coil ×10、RDX ×10、Weapon Component ×5、Ballistics Data ×10、Topographical Surveys ×10 | 500,000 | Domino Green、Rosa Dayette、Wellington Beck |
| Greater Range | 增加射程 | TK | Optical Lens ×3、Micro Transformer ×8、Circuit Board ×3、Stellar Activity Logs ×5、Risk Assessments ×8 | 500,000 | Domino Green、Rosa Dayette、Wellington Beck |
| Greater Range | 增加射程 | Manticore | Electromagnet ×10、Motor ×5、Electrical Fuse ×5、Chemical Formulae ×10、Mineral Survey ×15 | 500,000 | Domino Green、Rosa Dayette、Wellington Beck |
| Headshot Damage | 提高爆头伤害 | Karma | Weapon Test Data ×10、Medical Records ×5、Chemical Catalyst ×10、RDX ×15、Weapon Component ×5 | 500,000 | Uma Laszlo、Yi Shen |
| Headshot Damage | 提高爆头伤害 | TK | Spectral Analysis Data ×10、Biometric Data ×5、Ion Battery ×10、Optical Lens ×5、Scrambler ×10 | 750,000 | Uma Laszlo、Yi Shen |
| Headshot Damage | 提高爆头伤害 | Manticore | Chemical Experiment Data ×10、Blood Test Results ×5、Ion Battery ×10、Electromagnet ×10、Micro Supercapacitor ×15 | 500,000 | Uma Laszlo、Yi Shen |
| Improved Hip Fire Accuracy | 提高腰射精度 | Karma | Extraction Yield Data ×10、Biometric Data ×5、Combatant Performance ×10、Viscoelastic Polymer ×10、RDX ×10 | 500,000 | Baltanos、Terra Velasquez、Yarden Bond |
| Improved Hip Fire Accuracy | 提高腰射精度 | TK | Radioactivity Data ×3、Combatant Performance ×5、Metal Coil ×5、Optical Lens ×3、Electrical Wiring ×8 | 500,000 | Baltanos、Terra Velasquez、Yarden Bond |
| Improved Hip Fire Accuracy | 提高腰射精度 | Manticore | Chemical Patents ×5、Combatant Performance ×10、Chemical Catalyst ×10、Electromagnet ×10、Metal Coil ×10 | 500,000 | Baltanos、Terra Velasquez、Yarden Bond |
| Magazine Size | 增加弹匣容量 | 全武器 | Weapon Component ×3、Tungsten Carbide ×3、Metal Coil ×5、Weapon Test Data ×5、Security Expenses ×3 | 750,000 | Eleanor Bresa、Jude Navarro、Kit Fowler |
| Noise Suppressor | 加压环境消音 | 全武器 | Viscoelastic Polymer ×8、Weapon Component ×3、Atmospheric Data ×5、Mining Analytics ×5 | 1,000,000 | Baltanos、Hero Ferrari、Terra Velasquez |
| Reload Speed | 提高换弹速度 | 全武器 | Micro Hydraulics ×5、Electromagnet ×5、Operational Manual ×5、Production Reports ×5、Combat Training Material ×5 | 500,000 | Eleanor Bresa、Jude Navarro、Uma Laszlo |
| Scope | 增加或强化瞄准镜 | 全武器 | Spectral Analysis Data ×5、Biometric Data ×3、Optical Lens ×5、Optical Fibre ×3 | 500,000 | Oden Geiger、Rosa Dayette、Wellington Beck |
| Stability | 提高稳定性 | 全武器 | Viscoelastic Polymer ×5、Micro Hydraulics ×5、Mining Analytics ×5、Risk Assessments ×8 | 500,000 | Domino Green、Oden Geiger、Rosa Dayette |
| Stowed Reloading | 收起时自动换弹 | 全武器 | Digital Designs ×5、Operational Manual ×5、Production Schedule ×5、Circuit Board ×3、Encrypted Memory Chip ×8 | 1,000,000 | Eleanor Bresa、Kit Fowler、Uma Laszlo |

> **费用核对提示**：`Added Melee Damage` 的 Fandom 页面未列信用点；其余条目均按页面原值。`Greater Range` / `Headshot Damage` / `Improved Hip Fire Accuracy` 的成本随武器制造商变化，因此分三行列出。改装效果与工程师可用性可能随补丁调整，以游戏内工程师界面为准。

## Assets 全表（33 种）

资产是 Odyssey 的微材料，分为 Chemical / Circuit / Tech 三类。表中“酒保值”为 Bartender 交换用的 barter 值；“售价”为直接出售给酒保的信用点。

### 化学品 Chemical（10）

| 材料 | 酒保值 | 售价 (Cr) | 常见容器 | 用途（升级/改装） |
|------|--------|-----------|----------|-------------------|
| Aerogel | 9 | 500 | 工业储物柜、研究储物柜 | 月神套装升级 |
| Chemical Catalyst | 7 | 400 | 定居点储物柜 | 爆头伤害、腰射精度、冲刺时间 |
| Chemical Superbase | 9 | 500 | 定居点储物柜 | Manticore 武器升级 |
| Epinephrine | 5 | 300 | 定居点储物柜 | 近战伤害、战斗移动 |
| Epoxy Adhesive | 5 | 300 | 定居点储物柜 | 伤害抗性、背包容量 |
| Graphene | 23 | 1,300 | AGRI/HAB/LAB/SEC/RES 建筑储物柜 | 三套装升级 |
| Oxygenic Bacteria | 5 | 300 | 定居点储物柜 | 氧气储备、冲刺时间 |
| PH Neutraliser | 5 | 300 | 定居点储物柜 | 战斗移动、氧气储备 |
| RDX | 7 | 400 | 定居点储物柜 | 更大射程、爆头伤害、腰射精度 |
| Viscoelastic Polymer | 11 | 600 | 定居点储物柜 | 快速操作、腰射精度、消音器、轻脚步、稳定性 |

### 电路 Circuit（12）

| 材料 | 酒保值 | 售价 (Cr) | 常见容器 | 用途（升级/改装） |
|------|--------|-----------|----------|-------------------|
| Circuit Board | 9 | 500 | 定居点储物柜 | 声音掩蔽、增强追踪、更大射程、收起换弹 |
| Circuit Switch | 4 | 200 | 工业/研究/安保储物柜 | 夜视 |
| Electrical Fuse | 5 | 300 | 定居点储物柜 | 更大射程、工具省电 |
| Electrical Wiring | 9 | 500 | 定居点储物柜 | 护盾恢复、电池容量、腰射精度、工具省电 |
| Electromagnet | 9 | 500 | 定居点储物柜 | 更大射程、爆头伤害、腰射精度、换弹速度 |
| Ion Battery | 9 | 500 | 定居点储物柜 | 护盾恢复、爆头伤害、电池容量 |
| Metal Coil | 9 | 500 | 定居点储物柜 | 更大射程、腰射精度、弹匣容量 |
| Microelectrode | 16 | 900 | 定居点储物柜 | TK 武器升级、Manticore 武器升级 |
| Micro Supercapacitor | 5 | 300 | 定居点储物柜 | 爆头伤害、电池容量 |
| Micro Transformer | 7 | 400 | 定居点储物柜 | 护盾恢复、更大射程、工具省电 |
| Motor | 5 | 300 | 定居点储物柜 | 更大射程、跳跃辅助 |
| Optical Fibre | 11 | 600 | 定居点储物柜 | TK 武器升级、瞄准镜 |

### 科技 Tech（11）

| 材料 | 酒保值 | 售价 (Cr) | 常见容器 | 用途（升级/改装） |
|------|--------|-----------|----------|-------------------|
| Carbon Fibre Plating | 11 | 600 | 定居点储物柜 | Maverick 套装升级、伤害抗性 |
| Encrypted Memory Chip | 4 | 200 | 定居点储物柜 | 收起换弹 |
| Micro Hydraulics | 7 | 400 | 定居点储物柜 | 轻脚步、换弹速度、稳定性 |
| Micro Thrusters | 5 | 300 | 定居点储物柜 | 近战伤害、跳跃辅助 |
| Memory Chip | 4 | 200 | 定居点储物柜 | 背包容量 |
| Optical Lens | 9 | 500 | 定居点储物柜 | 更大射程、爆头伤害、腰射精度、瞄准镜 |
| Scrambler | 5 | 300 | 定居点储物柜 | 声音掩蔽、爆头伤害 |
| Titanium Plating | 11 | 600 | Industrial/Tourism 定居点；PROC/PWR 建筑工业储物柜 | Dominator 套装升级、伤害抗性 |
| Transmitter | 5 | 300 | 定居点储物柜 | 声音掩蔽、增强追踪 |
| Tungsten Carbide | 11 | 600 | Industrial 定居点；EXT/LAB/PROC/STO 建筑工业/研究储物柜 | Karma 武器升级、弹匣容量 |
| Weapon Component | 18 | 1,000 | 定居点储物柜 | Karma 武器升级、额外弹药、更大射程、爆头伤害、弹匣容量、消音器 |

> 用途列来自 Fandom 物品页，部分页面未列全；套装/武器升级必用项已在上方升级表单列。资产的“常见容器”只列已确认的容器类型，未列出的按“定居点储物柜”通用处理。

## Goods 全表（44 种）

物品多为任务目标、工程师推荐材料或高价值战利品；只有 7 种直接参与套装/武器升级。

### 升级用 Goods（7）

| 材料 | 售价 (Cr) | 常见来源 | 用途 |
|------|-----------|----------|------|
| Compression-Liquefied Gas | 35,000 | 多类型建筑储物柜（RES/PWR/IND/EXT/AGRI） | Karma 武器升级 |
| G-Meds | 10,000 | 储物柜、任务奖励 | 跳跃辅助 |
| Health Monitor | 10,000 | 工业定居点储物柜（IND） | 三套装升级 |
| Ionised Gas | 35,000 | 储物柜、任务奖励 | TK / Manticore 武器升级 |
| Suit Schematic | 50,000 | High Tech/Industrial 定居点；CMD、PWR 建筑 | 三套装升级 |
| Surveillance Equipment | 10,000 | 储物柜、任务奖励 | 夜视 |
| Weapon Schematic | 35,000 | High Tech/Industrial/Military 定居点；CMD、PWR、STO 建筑 | 全武器升级 |

> **Power Regulator 不是升级材料**：它用于定居点反应堆供电/窃取任务，不能用于套装升级。旧清单把它列入套装升级材料是错误的，已在本页更正。

### 其他 Goods（37）

| 材料 | 售价 (Cr) | 常见来源 |
|------|-----------|----------|
| Biochemical Agent | 125,000 | 储物柜、任务奖励 |
| Lazarus | 125,000 | 储物柜、任务奖励 |
| Genetic Repair Meds | 100,000 | 工业储物柜、研究储物柜 |
| Synthetic Genome | 100,000 | 储物柜、任务奖励 |
| Californium | 100,000 | Extraction 定居点 Habitat/Storage 储物柜 |
| True Form Fossil | 100,000 | 储物柜、任务奖励 |
| Mutagenic Catalyst | 75,000 | 储物柜、任务奖励 |
| Synthetic Pathogen | 75,000 | 研究储物柜 |
| Petrified Fossil | 75,000 | 储物柜、任务奖励 |
| Hush | 75,000 | 储物柜、任务奖励 |
| Vehicle Schematic | 70,000 | 储物柜、任务奖励 |
| Power Regulator | 50,000 | 调节器舱（PWR 建筑） |
| Agricultural Process Sample | 50,000 | 储物柜、任务奖励 |
| Chemical Process Sample | 50,000 | 储物柜、任务奖励 |
| Refinement Process Sample | 50,000 | 储物柜、任务奖励 |
| Pyrolytic Catalyst | 35,000 | 研究储物柜 |
| Biological Sample | 35,000 | 储物柜、任务奖励 |
| Chemical Sample | 35,000 | 储物柜、任务奖励 |
| Cast Fossil | 35,000 | 储物柜、任务奖励 |
| Inertia Canister | 35,000 | 储物柜、任务奖励 |
| Inorganic Contaminant | 35,000 | 储物柜、任务奖励 |
| Building Schematic | 25,000 | 储物柜、任务奖励 |
| Ship Schematic | 25,000 | 储物柜、任务奖励 |
| Deep Mantle Sample | 25,000 | 储物柜、任务奖励 |
| InSight Data Bank | 25,000 | 储物柜、任务奖励 |
| Push | 25,000 | High Tech 定居点 DORM 建筑；货箱/储物柜 |
| Microbial Inhibitor | 20,000 | 储物柜、任务奖励 |
| InSight Entertainment Suite | 20,000 | 储物柜、任务奖励 |
| Degraded Power Regulator | 15,000 | 所有类型定居点；PWR 建筑反应堆储物柜 |
| Personal Computer | 15,000 | 储物柜、任务奖励 |
| InSight | 15,000 | 储物柜、任务奖励 |
| Universal Translator | 10,000 | 储物柜、任务奖励 |
| Compact Library | 10,000 | 储物柜、任务奖励 |
| Personal Documents | 10,000 | 储物柜、任务奖励 |
| Infinity | 10,000 | 储物柜、任务奖励 |
| Nutritional Concentrate | 10,000 | 储物柜、任务奖励 |
| Genetic Sample | — | 储物柜、任务奖励 |

> 工程师推荐用物品：Push（Domino → Kit）、Surveillance Equipment（Kit → Yarden）、Genetic Repair Meds（Jude → Terra）、InSight Entertainment Suite（Wellington → Uma）。详见下方“工程师解锁与推荐”。
>
> 来源列优先采用 Fandom 物品页的 settlement / building / container 字段；标为“储物柜、任务奖励”的条目在该页没有更细来源，按通用来源处理，不代表只能从这两处获得。

## Data 全表（123 种）

数据从定居点数据端口下载，或在任务中作为目标/奖励获得；**不能与酒保交换**，只能出售。下载是否违法取决于端口权限与任务标记：私有/受限端口、Virus 上传等会触发警报与武装响应；普通公开端口可安全下载。

### 升级/改装用 Data（43）

| 数据 | 售价 (Cr) | 已知产地 | 对应升级/改装 |
|------|-----------|----------|----------------|
| NOC Data | 25,000 | 定居点数据端口 | 夜视 |
| Biometric Data | 24,000 | High Tech 数据端口 | 爆头伤害、腰射精度、瞄准镜 |
| Clinical Trial Records | 24,000 | 定居点数据端口 | 冲刺时间 |
| Chemical Patents | 21,000 | 定居点数据端口 | 腰射精度 |
| Genetic Research | 21,000 | High Tech、Industrial 数据端口 | 战斗移动 |
| Pharmaceutical Patents | 21,000 | 定居点数据端口 | 氧气储备 |
| Settlement Assault Plans | 20,000 | 定居点数据端口 | 轻脚步 |
| Medical Records | 19,000 | 定居点数据端口 | 爆头伤害 |
| Surveillance Logs | 19,000 | 定居点数据端口 | 夜视 |
| Blood Test Results | 18,000 | 定居点数据端口 | 爆头伤害 |
| Tactical Plans | 18,000 | 定居点数据端口 | 轻脚步 |
| Audio Logs | 17,000 | 定居点数据端口 | 声音掩蔽 |
| Gene Sequencing Data | 17,000 | 定居点数据端口 | 冲刺时间 |
| Radioactivity Data | 16,000 | 各类型定居点数据端口 | 腰射精度、夜视 |
| Security Expenses | 16,000 | 定居点数据端口 | 弹匣容量 |
| Troop Deployment Records | 16,000 | 定居点数据端口 | 冲刺时间 |
| Weapon Test Data | 15,000 | 定居点数据端口 | 额外弹药、爆头伤害、弹匣容量 |
| Patrol Routes | 14,000 | 定居点数据端口 | 声音掩蔽、轻脚步 |
| Spectral Analysis Data | 13,000 | 定居点数据端口 | 增强追踪、爆头伤害、瞄准镜 |
| Ballistics Data | 12,000 | 定居点数据端口 | 伤害抗性、更大射程 |
| Chemical Experiment Data | 12,000 | 定居点数据端口 | 爆头伤害 |
| Digital Designs | 12,000 | 定居点数据端口 | 背包容量、收起换弹 |
| Topographical Surveys | 12,000 | High Tech、Extraction 数据端口 | 增强追踪、更大射程、跳跃辅助 |
| Production Reports | 11,000 | 定居点数据端口 | 额外弹药、换弹速度 |
| Chemical Formulae | 10,000 | 定居点数据端口 | 更大射程 |
| Production Schedule | 10,000 | Agricultural 数据端口 | 收起换弹 |
| Chemical Inventory | 9,000 | Mining 数据端口 | 背包容量 |
| Combat Training Material | 9,000 | Military 数据端口 | 近战伤害、快速操作、换弹速度 |
| Evacuation Protocols | 9,000 | 定居点数据端口 | 战斗移动 |
| Manufacturing Instructions | 9,000 | Industrial、Extraction 数据端口；Impact Site | 三套装升级、全武器升级 |
| Stellar Activity Logs | 9,000 | 定居点数据端口 | 增强追踪、更大射程 |
| Weapon Inventory | 9,000 | 定居点数据端口 | 伤害抗性、背包容量 |
| Combatant Performance | 8,000 | 定居点数据端口 | 近战伤害、快速操作、腰射精度 |
| Reactor Output Review | 8,000 | 定居点数据端口 | 护盾恢复、电池容量、工具省电 |
| Mining Analytics | 7,000 | 定居点数据端口 | 消音器、稳定性 |
| Operational Manual | 7,000 | 定居点数据端口 | 快速操作、换弹速度、收起换弹 |
| Extraction Yield Data | 6,000 | 定居点数据端口 | 腰射精度 |
| Mineral Survey | 5,000 | 定居点数据端口 | 更大射程 |
| Atmospheric Data | 4,000 | Extraction 数据端口 | 消音器 |
| Air Quality Reports | 3,000 | Tourist 数据端口 | 氧气储备 |
| Maintenance Logs | 2,000 | 定居点数据端口 | 电池容量 |
| Recycling Logs | 2,000 | Tourist 数据端口 | 额外弹药 |
| Risk Assessments | 2,000 | 定居点数据端口 | 更大射程、稳定性 |

> `Manufacturing Instructions` 是最关键的通用数据：每件装备从 G2 升到 G5 共需 12 个，且 Rosa Dayette → Yi Shen 的推荐还要 10 个。优先刷 Industrial/Extraction 定居点数据端口与行星表面的 Impact Site。

### Powerplay 数据（7）

Powerplay 2.0 任务数据，不参与地面工程；主要用于势力任务与情报交付。

| 数据 | 售价 (Cr) | 已知产地 |
|------|-----------|----------|
| Power Classified Data | 35,000 | 定居点数据端口 |
| Power Research Data | 21,000 | 定居点数据端口 |
| Power Association Data | 18,000 | Agriculture 数据端口 |
| Power Industrial Data | 17,000 | 定居点数据端口 |
| Power Political Data | 12,000 | 定居点数据端口 |
| Power Injection Malware | — | Power 联系人（Fortified/Stronghold）；用于 Acquisition 系统数据端口 |
| Power Tracker Malware | — | Power 联系人（Fortified/Stronghold）；用于 Undermining 系统数据端口 |

> 这两种 Malware 不是定居点随机掉落：从本方 Power 联系人处领取，随后分别上传到 Acquisition / Undermining 系统的定居点数据端口。它们服务于 Powerplay 2.0，不参与地面工程。

### 其他 Data（73）

任务目标、情报、势力/殖民相关数据；多数只能出售或用于特定任务，不参与工程。

| 数据 | 售价 (Cr) | 已知产地 |
|------|-----------|----------|
| Biological Weapon Data | 35,000 | 定居点数据端口 |
| Chemical Weapon Data | 34,000 | 定居点数据端口 |
| Kompromat | 33,000 | Military 数据端口 |
| Enhanced Interrogation Recordings | 30,000 | Industrial 数据端口 |
| Espionage Material | 29,000 | Industrial 数据端口 |
| Slush Fund Logs | 27,000 | 定居点数据端口 |
| Smear Campaign Plans | 26,000 | Military、Tourist 数据端口 |
| Xeno-Defence Protocols | 25,000 | 定居点数据端口 |
| AX Combat Logs | 24,000 | 定居点数据端口 |
| Interrogation Recordings | 23,000 | 定居点数据端口 |
| Network Security Protocols | 23,000 | 定居点数据端口 |
| Criminal Records | 22,000 | 定居点数据端口 |
| Settlement Defence Plans | 22,000 | 定居点数据端口 |
| Employee Genetic Data | 20,000 | High Tech 数据端口 |
| Internal Correspondence | 20,000 | 定居点数据端口 |
| Prisoner Logs | 19,000 | 定居点数据端口 |
| VIP Security Detail | 18,000 | 定居点数据端口 |
| Fleet Registry | 17,000 | 定居点数据端口 |
| Propaganda | 17,000 | Extraction 数据端口 |
| Shareholder Information | 17,000 | 定居点数据端口 |
| Faction Donator List | 16,000 | Tourist 数据端口 |
| Tax Records | 16,000 | 定居点数据端口 |
| Conflict History | 15,000 | 定居点数据端口 |
| Faction Associates | 15,000 | 定居点数据端口 |
| Interview Recordings | 15,000 | 定居点数据端口 |
| Blacklist Data | 14,000 | 定居点数据端口 |
| Virology Data | 14,000 | Industrial 数据端口 |
| Next of Kin Records | 13,000 | 定居点数据端口 |
| Vaccine Research | 13,000 | 定居点数据端口 |
| Campaign Plans | 12,000 | 定居点数据端口 |
| Hydroponic Data | 12,000 | 定居点数据端口 |
| Seed Geneology | 11,000 | 定居点数据端口 |
| Exploration Journals | 10,000 | Tourist、Extraction 数据端口 |
| Geological Data | 10,000 | 定居点数据端口 |
| Political Affiliations | 10,000 | Tourist 数据端口 |
| Patient History | 9,000 | 定居点数据端口 |
| Census Data | 8,000 | Military 数据端口 |
| Duty Rota | 8,000 | Military、Extraction 数据端口 |
| Purchase Records | 8,000 | Tourist 数据端口 |
| Residential Directory | 8,000 | 定居点数据端口 |
| Classic Entertainment | 7,000 | Tourist 数据端口 |
| Incident Logs | 7,000 | 定居点数据端口 |
| Sales Records | 7,000 | Tourist 数据端口 |
| Financial Projections | 6,000 | 定居点数据端口 |
| Network Access History | 6,000 | 定居点数据端口 |
| Payroll Information | 6,000 | 定居点数据端口 |
| Personal Logs | 6,000 | 定居点数据端口 |
| Visitor Register | 6,000 | Tourist 数据端口 |
| Employee Directory | 5,000 | Tourist、Extraction 数据端口 |
| Opinion Polls | 5,000 | Tourist 数据端口 |
| Plant Growth Charts | 5,000 | AGRI 数据端口 |
| Accident Logs | 4,000 | Tourist 数据端口 |
| Employee Expenses | 4,000 | 定居点数据端口 |
| Purchase Requests | 4,000 | 定居点数据端口 |
| Union Membership | 4,000 | Military 数据端口 |
| Vaccination Records | 4,000 | 定居点数据端口 |
| Cocktail Recipes | 3,000 | 定居点数据端口 |
| Employee History | 3,000 | 定居点数据端口 |
| Multimedia Entertainment | 3,000 | Tourist 数据端口 |
| Photo Albums | 3,000 | 定居点数据端口 |
| Literary Fiction | 2,000 | Tourist 数据端口 |
| Travel Permits | 2,000 | Tourist 数据端口 |
| Cat Media | 1,000 | 各类型定居点数据端口 |
| Culinary Recipes | 1,000 | 定居点数据端口 |
| Faction News | 1,000 | 定居点数据端口 |
| Geographical Data | 1,000 | 定居点数据端口 |
| Influence Projections | 1,000 | 定居点数据端口 |
| Job Applications | 1,000 | 定居点数据端口 |
| Meeting Minutes | 1,000 | Extraction 数据端口 |
| Crop Yield Analysis | — | 定居点数据端口 |
| Security Plans | — | 定居点数据端口 |
| Spyware | — | 定居点数据端口 |
| Virus | — | 仅特定地面任务（非法上传，耗时 90 秒） |

### 按经济类型找数据（速查）

| 定居点经济 | 常见数据端口 | 代表数据 |
|------------|--------------|----------|
| **Agricultural** | AGRI | Production Schedule、Plant Growth Charts、Power Association Data |
| **Extraction** | EXT | Topographical Surveys、Manufacturing Instructions、Atmospheric Data、Propaganda、Exploration Journals |
| **Industrial** | IND | Genetic Research、Manufacturing Instructions、Enhanced Interrogation Recordings、Espionage Material、Virology Data |
| **High Tech** | LAB | Biometric Data、Genetic Research、Topographical Surveys、Employee Genetic Data |
| **Military** | SEC / CMD | Combat Training Material、Kompromat、Smear Campaign Plans、Census Data、Union Membership |
| **Tourist** | HAB / CMD | Air Quality Reports、Recycling Logs、Faction Donator List、Political Affiliations、Opinion Polls、Classic Entertainment |
| **Mining** | EXT | Chemical Inventory |

> 只列本页“已知产地”中已确认的经济类型；同一数据也可能在其他经济类型出现，刷取前以游戏内数据端口为准。表中价格为 Fandom 记录值，“—”表示该页未给出售价，不代表游戏内为 0。

## 消耗品（6 种）

| 消耗品 | 中文 | 用途 | 价格 (Cr) |
|--------|------|------|----------:|
| Energy Cell | 能量电池 | 恢复套装电池（工具、护盾、喷气背包） | 1,000 |
| Medkit | 医疗包 | 恢复生命值 | 1,000 |
| Frag Grenade | 破片手榴弹 | 范围杀伤 | 2,000 |
| Shield Disruptor | 护盾干扰器 | EMP，破坏护盾 | 2,000 |
| Shield Projector | 护盾投射器 | 部署临时护盾 | 2,000 |
| E-Breach | 电子骇入器 | 绕过电子锁与安保（非法） | 25,000 |

> 消耗品在 Pioneer Supplies 购买、定居点拾取或任务奖励获得；不占飞船材料仓库。价格为 Pioneer Supplies 参考价（2026-11-22 核对）。E-Breach 属非法物品，只在无政府派系控制的站点 Pioneer Supplies 出售；其他消耗品在多数 Pioneer Supplies 有售。

## 工程师解锁与推荐

地面工程师分 **Bubble 9 位**与 **Colonia 4 位**。解锁链的两位关键角色：

- **会面条件（Meeting Requirements）**：满足后才能在该工程师处改装。
- **推荐条件（Referral Requirements）**：向该工程师提交指定材料，才能得知下一位工程师的位置。

> 部分会面条件要求“向酒保出售”指定数据/物品（出售后不保留）；推荐条件则是“交给工程师”（同样消耗）。两者不要混淆。

### 材料速查

| 材料 | 类型 | 数量 | 用途 | 获取提示 |
|------|------|------|------|----------|
| Push | Goods | 5 | Domino Green → Kit Fowler 推荐 | High Tech 定居点 DORM 建筑；货箱/储物柜 |
| Surveillance Equipment | Goods | 5 | Kit Fowler → Yarden Bond 推荐 | 储物柜、任务奖励 |
| Settlement Defence Plans | Data | 5 | Hero Ferrari → Wellington Beck 推荐 | 高安保定居点数据端口 |
| InSight Entertainment Suite | Goods | 5 | Wellington Beck → Uma Laszlo 推荐 | 储物柜、任务奖励 |
| Genetic Repair Meds | Goods | 5 | Jude Navarro → Terra Velasquez 推荐 | 工业/研究储物柜 |
| Financial Projections | Data | 15 | Terra Velasquez → Oden Geiger 推荐 | 公司/工业数据端口 |
| Opinion Polls | Data | 5（出售） | Kit Fowler 会面 | Tourist 数据端口 |
| Smear Campaign Plans | Data | 5（出售） | Yarden Bond 会面 | Military/Tourist 数据端口 |
| Cat Media / Classic Entertainment / Multimedia Entertainment | Data | 合计 15（出售） | Wellington Beck 会面 | Tourist 数据端口 |
| Biological Sample / Employee Genetic Data / Genetic Research | Goods + Data | 合计 20（出售） | Oden Geiger 会面 | 生物/研究类定居点 |
| Culinary Recipes / Cocktail Recipes | Data | 合计 10（出售） | Rosa Dayette 会面 | Colonia 定居点数据端口 |
| Faction Associates | Data | 10 | Baltanos → Yi Shen 推荐 | 定居点数据端口 |
| Digital Designs | Data | 10 | Eleanor Bresa → Yi Shen 推荐 | 定居点数据端口 |
| Manufacturing Instructions | Data | 10 | Rosa Dayette → Yi Shen 推荐 | Impact Site、工业数据端口 |

### Bubble 工程师（9 位）

> 位置列只写星系名（不写天体编号），定居点为工程师工坊所在建筑；改装名按「套装 / 武器」排列。按改装反查工程师见下方表格。

| 工程师 | 位置（星系 / 定居点） | 会面条件 | 推荐条件（提交 → 解锁） | 提供改装（套装 / 武器） |
|--------|----------------------|----------|--------------------------|------------------------|
| **Domino Green** | Orishis / The Jackrabbit | 乘坐 Apex 穿梭机累计 100 ly | 5× Push → Kit Fowler | Enhanced Tracking、Extra Backpack Capacity、Reduced Tool Battery Consumption / Greater Range、Stability |
| **Kit Fowler** | Capoya / The Last Call | 向酒保出售 5× Opinion Polls | 5× Surveillance Equipment → Yarden Bond | Added Melee Damage、Extra Ammo Capacity、Faster Shield Regen / Magazine Size、Stowed Reloading |
| **Yarden Bond** | Bayan / Salamander Bank | 向酒保出售 5× Smear Campaign Plans | 无 | Combat Movement Speed、Improved Jump Assist、Quieter Footsteps / Audio Masking、Faster Handling、Improved Hip Fire Accuracy |
| **Hero Ferrari** | Siris / Nevermore Terrace | 完成 10 次低威胁地面冲突区 | 5× Settlement Defence Plans → Wellington Beck | Improved Jump Assist、Increased Air Reserves、Increased Sprint Duration / Faster Handling、Noise Suppressor |
| **Wellington Beck** | Jolapa / Beck Facility | 向酒保出售合计 15× Cat Media / Classic Entertainment / Multimedia Entertainment | 5× InSight Entertainment Suite → Uma Laszlo | Extra Backpack Capacity、Improved Battery Capacity、Reduced Tool Battery Consumption / Greater Range、Scope |
| **Uma Laszlo** | Xuane / Laszlo's Resolve | 与 Sirius Corporation 声望降至 Unfriendly 或更低 | 无 | Damage Resistance、Faster Shield Regen / Headshot Damage、Reload Speed、Stowed Reloading |
| **Jude Navarro** | Aurai / Marshall's Drift | 完成 10 次 Restore/Reactivate 地面任务 | 5× Genetic Repair Meds → Terra Velasquez | Added Melee Damage、Damage Resistance、Extra Ammo Capacity / Magazine Size、Reload Speed |
| **Terra Velasquez** | Shou Xing / Rascal's Choice | 完成 6 次 Covert Heist / Covert Theft 任务 | 15× Financial Projections → Oden Geiger | Combat Movement Speed、Increased Air Reserves、Increased Sprint Duration / Improved Hip Fire Accuracy、Noise Suppressor |
| **Oden Geiger** | Candiaei / Ankh's Promise | 向酒保出售合计 20× Biological Sample / Employee Genetic Data / Genetic Research | 无 | Enhanced Tracking、Improved Battery Capacity、Night Vision / Scope、Stability |

解锁链：

```
Domino Green → Kit Fowler → Yarden Bond
Hero Ferrari → Wellington Beck → Uma Laszlo
Jude Navarro → Terra Velasquez → Oden Geiger
```

### Colonia 工程师（4 位）

> 位置列只写星系名（不写天体编号）；改装名按「套装 / 武器」排列。

| 工程师 | 位置（星系 / 定居点） | 会面条件 | 推荐条件（提交 → 解锁） | 提供改装（套装 / 武器） |
|--------|----------------------|----------|--------------------------|------------------------|
| **Baltanos** | Deriso / The Divine Apparatus | 与 Colonia Council 声望达到 Friendly 或更高 | 10× Faction Associates → Yi Shen | Combat Movement Speed、Improved Jump Assist、Increased Air Reserves、Increased Sprint Duration / Faster Handling、Improved Hip Fire Accuracy、Noise Suppressor |
| **Eleanor Bresa** | Desy / Bresa Modifications | 在 Colonia 星系停靠并下船 5 个定居点 | 10× Digital Designs → Yi Shen | Added Melee Damage、Damage Resistance、Extra Ammo Capacity、Faster Shield Regen / Magazine Size、Reload Speed、Stowed Reloading |
| **Rosa Dayette** | Kojeara / Rosa's Shop | 在 Colonia 向酒保出售合计 10× Culinary Recipes / Cocktail Recipes | 10× Manufacturing Instructions → Yi Shen | Enhanced Tracking、Extra Backpack Capacity、Improved Battery Capacity、Reduced Tool Battery Consumption / Greater Range、Scope、Stability |
| **Yi Shen** | Einheriar / Eidolon Hold | 完成 Baltanos、Eleanor Bresa、Rosa Dayette 的推荐条件 | 无 | Night Vision、Quieter Footsteps / Audio Masking、Headshot Damage |

> Colonia 工程师通常比 Bubble 对应工程师更容易解锁：不要求罕见的 Opinion Polls、Smear Campaign Plans 等。但位于 Colonia（约 22,000 ly），适合长期驻扎该区域的玩家。

### 工程师 → 提供改装

按“想装的改装”反查工程师；与上方工程师表的「提供改装」列互为正向/反向索引。13 位工程师的可装改装已按 ED Field Manual 与 Fandom 工程师页逐位核对，两处表格与来源一致（2026-12-04）。

| 工程师 | 套装改装 | 武器改装 |
|--------|----------|----------|
| **Domino Green** | Enhanced Tracking、Extra Backpack Capacity、Reduced Tool Battery Consumption | Greater Range、Stability |
| **Kit Fowler** | Added Melee Damage、Extra Ammo Capacity、Faster Shield Regen | Magazine Size、Stowed Reloading |
| **Yarden Bond** | Combat Movement Speed、Improved Jump Assist、Quieter Footsteps | Audio Masking、Faster Handling、Improved Hip Fire Accuracy |
| **Hero Ferrari** | Improved Jump Assist、Increased Air Reserves、Increased Sprint Duration | Faster Handling、Noise Suppressor |
| **Wellington Beck** | Extra Backpack Capacity、Improved Battery Capacity、Reduced Tool Battery Consumption | Greater Range、Scope |
| **Uma Laszlo** | Damage Resistance、Faster Shield Regen | Headshot Damage、Reload Speed、Stowed Reloading |
| **Jude Navarro** | Added Melee Damage、Damage Resistance、Extra Ammo Capacity | Magazine Size、Reload Speed |
| **Terra Velasquez** | Combat Movement Speed、Increased Air Reserves、Increased Sprint Duration | Improved Hip Fire Accuracy、Noise Suppressor |
| **Oden Geiger** | Enhanced Tracking、Improved Battery Capacity、Night Vision | Scope、Stability |
| **Baltanos** | Combat Movement Speed、Improved Jump Assist、Increased Air Reserves、Increased Sprint Duration | Faster Handling、Improved Hip Fire Accuracy、Noise Suppressor |
| **Eleanor Bresa** | Added Melee Damage、Damage Resistance、Extra Ammo Capacity、Faster Shield Regen | Magazine Size、Reload Speed、Stowed Reloading |
| **Rosa Dayette** | Enhanced Tracking、Extra Backpack Capacity、Improved Battery Capacity、Reduced Tool Battery Consumption | Greater Range、Scope、Stability |
| **Yi Shen** | Night Vision、Quieter Footsteps | Audio Masking、Headshot Damage |

## 获取路线

### 1. 定居点储物柜（Assets / Goods）

- 进入定居点后搜刮 Locker、Research Locker、Security Locker、Industrial Locker 等；高安保定居点的 Security Locker 产出更好。
- 需要 **Maverick 套装 + Arc Cutter** 切割面板；E-Breach 可开电子锁（非法）。
- 重置容器靠**超巡离开再降回**同一地点（不是 relog）——2021 年起在定居点内重登会让当前实例的储物柜保持空置，这是反刷机制。这是刷 Graphene、Weapon Component、Tungsten Carbide 等的主力方式。
- 农业/研究/安保建筑是 Graphene 的高概率点；工业建筑偏向 Tech 类。

### 2. 数据端口（Data）

- 用 **Profile Analyzer** 下载数据；普通数据可安全下载，非法数据（如 Spyware、Virus、部分 Powerplay 相关数据）会触发警报与武装响应。
- 数据端口随定居点实例一起重置（**超巡离开再返回**，relog 无效）；高价值数据集中在对应经济类型：Military（战斗/情报）、High Tech（生物/基因）、Industrial（工业/势力）、Tourist（舆论/娱乐）。
- 需要特定工程师解锁数据时，优先找对应经济类型的定居点，不要盲目刷。

### 3. Impact Site（撞击点）

**Impact Site** 是行星表面的随机 POI，用 DSS 扫描行星后出现，不是固定坐标；降落后步行或开 SRV 搜刮。威胁等级决定内容：

| Threat | 现场 | 主要产出 |
|--------|------|----------|
| **1** | 坠毁卫星；维护面板可用 Arc Cutter 切开 | Assets；上部数据端口可下载 Data / Data Point Intel Package |
| **2** | 坠毁导航信标；可能有派系守卫，Conflict 星系更常见 | Data / Assets |
| **3** | 坠毁卫星；5 名罪犯守卫 | 战斗 + Data / Assets |

- 只有**任务目标**的撞击点会随 relog 重生（典型：接「从残骸回收 Memory Chip」类任务后找到的大卫星/探测器）；**不要拾取任务目标物品**，否则重登后点位不再刷新。
- 非任务的 Impact Site / Irregular Marker 是限时实例：relog 不保证刷新（部分时期需完全退出到桌面），更可靠的是超巡离开再返回；点位与战利品会重新随机，不能保证同一坐标。
- 每个实例的数据点只能下一次；因此 **Manufacturing Instructions** 最稳的来源是任务奖励，其次才是任务撞击点反复刷。
- 也会出其他数据与物品；Threat 3 需要先清掉守卫。
- 具体点位随实例变化，社区坐标只能作为“该行星有 Impact Site”的参考，不能保证每次同一位置。

### 4. 任务奖励

> **很多材料的最快获取方式其实是做任务**，而不是反复重置实例刷容器/数据端口——任务会按完成次数稳定给指定物品，且不受容器随机刷新影响。典型：Power Regulator（任务奖励比坠机点更快、更可靠，坠机点开出可用调节器的概率极低）、Suit/Weapon Schematic（任务奖励常见且可靠）、Biochemical Agent / Lazarus 等高价值违禁品，以及部分 Data。接任务前先看任务板奖励，再决定要不要去刷点。

- **Restore / Reactivate Power** 任务奖励 Power Regulator（定居点供电），也是 Jude Navarro 的会面任务类型。
- 递送、采购、回收、Covert Heist/Theft 等任务奖励物品/数据；Covert 任务同时用于 Terra Velasquez 解锁。
- 任务板是获取高价值物品（Biochemical Agent、Lazarus 等）的稳定途径。

### 5. 酒保（Bartender）

- 站点大厅的 Bartender 提供 **Sell**（出售物品/数据）与 **Trade**（交换资产）。
- Trade 只在 Chemical / Circuit / Tech 各自类别内进行；用 barter 值折算，向下兑换更划算。
- 工程师会面要求“出售”的数据，直接卖给任意站点酒保即可；不需要特定站点。

### 6. Pioneer Supplies 预改造装备

- 高人口（>10 亿）军事经济空间站的 Pioneer Supplies 出售 **G2–G3 预改造**套装/武器。
- 库存每周四维护后刷新，全服共享、先到先得；用 Inara 查询最近的库存。
- G3 预改造可直接改装到 G5，省去 G2–G3 的升级材料，是新手最快的起步方式。

## 刷取优先级

| 目标 | 瓶颈材料 | 建议 |
|------|----------|------|
| 单套套装 G5 | Manufacturing Instructions ×12、Graphene ×28、Suit Schematic ×12、Health Monitor ×12、专用 Asset ×28 | 先定 1 套（Maverick 通用 / 月神套装 生物 / Dominator 战斗），只升这一套 |
| 单把武器 G5 | Manufacturing Instructions ×12、Weapon Schematic ×12、专用 Gas ×12、两种专用 Asset 各 ×28 | 只升常用 1–2 把；Karma/TK 较便宜，Manticore 最贵 |
| 三套套装全 G5 | Graphene ×84、Manufacturing Instructions ×36、Suit Schematic ×36、Health Monitor ×36 | 长期目标；先靠酒保把多余 Assets 换成 Graphene |
| 全武器 G5 | 各制造商专用 Asset 大量重复 | 不推荐；按制造商选择 1–2 把即可 |
| 工程师全解锁 | Opinion Polls、Smear Campaign Plans、Financial Projections 等 | 按解锁链顺序做；Colonia 链可跳过 Bubble 的稀有数据 |

推荐顺序：

1. **先看任务板**：很多材料（Power Regulator、Schematic、高价值违禁品、部分 Data）做任务比反复刷容器/端口更快更可靠，有合适奖励就优先接。
2. **再刷 Manufacturing Instructions**：Impact Site 或 Industrial/Extraction 数据端口，所有升级都缺。
3. **再刷 Graphene**：农业/研究/安保储物柜，三套套装共需 84 个。
4. **确定主用套装与武器**，不要平均升级。
5. **每周四看 Pioneer Supplies**：G3 预改造能跳过大量材料。
6. **按工程师链解锁**：先 Domino Green、Hero Ferrari、Jude Navarro 三位公开起点。

## 相关页面

- [[engineering]] — 工程改造总览、改装效果与工程师位置
- [[engineering-blueprints]] — 飞船工程蓝图全表
- [[odyssey]] — 地面玩法、套装/武器、定居点
- [[materials]] — 飞船材料目录（Raw/Manufactured/Encoded）
- [[materials-trading]] — 材料交易商与兑换率
- [[missions]] — 地面任务类型与奖励
- [[exobiology]] — 月神套装与基因采样
- [[operations]] — 小队行动与红币

## 来源

- Fandom ED Wiki：`Assets`、`Goods`、`Data` 分类页；各物品页 `OdysseyItemInfobox`；`Maverick Suit`、`Artemis Suit`、`Dominator Suit`、`Karma AR-50`、`TK Aphelion`、`Manticore Executioner` 升级表；25 个套装/武器改装页的 Modification Cost 与可安装工程师；`Extra Backpack Capacity` 容量表；13 位地面工程师页（2026-11-19 抓取）。
- Inara Engineers 列表（2026-11-19 抓取）：核对 13 位地面工程师的基地/星系、会面/推荐条件与可提供改装，和 Fandom 交叉验证。
- `raw/engineering-manifest-5-odyssey.md`（2026-07-23）：工程师位置、旧版材料清单与获取指南；升级数量与工程师分配已按物品页更正。
- EDOMH（ED Odyssey Materials Helper）本地化表：消耗品中文名与分类。
- 社区口径：酒保兑换、实例重置、Impact Site、Pioneer Supplies 刷新规则；具体数值以游戏内为准。
- Frontier Forums《Resetting Instances》(2026-04)、《Manufacturing Instructions》(2022-12 / 2025-04)、《data ports at impact sites no longer reset after changing instances》(2022-08)：定居点内 relog 会清空当前实例战利品、需超巡往返重置；只有任务目标 POI 可 relog 重生（2026-12-15 核对）。
- Frontier 论坛《Everything We Know about Engineers and Materials in Odyssey》：Power Regulator 任务奖励比坠机点更快更可靠、Schematic 任务奖励常见且可靠（2026-12-07 核对）。

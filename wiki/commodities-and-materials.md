---
tags: [entity, commodities, materials, trade, engineering, bgs]
type: entity
---

# 商品与材料 (Commodities & Materials)

## 概述

本页汇总精英：危险中的**商品（Commodities）**与**工程材料（Materials）**目录，数据来自 Fandom ED Wiki 的结构化信息框，作为本地知识库的补充。商品价格、材料来源和用途会随版本变化；涉及飞船数值、工程改造配方或站点库存时，仍以本地当前数据库和游戏内数据为准。

相关页面：[[engineering]]、[[mining]]、[[trade-optimization]]、[[bgs]]、[[economy-types]]、[[ships]]。

## 详细目录

- [[commodities]] — 261 种标准商品的完整目录，按 15 个类型分组，含 GAP、生产/消费经济和游戏内描述
- [[rare-commodities]] — 143 种稀有商品的完整目录，含已知销售点、GAP 和描述
- [[materials]] — 146 种工程材料的完整目录，含等级、工程/合成/SRV 用途、来源和描述

## 商品 (Commodities)

### 规模与分类

本地补充目录共收录 **404 种商品**：

- **261 种标准商品**（Commodity）
- **143 种稀有商品**（Rare Commodity）

> **口径**：以上为 Fandom 快照（2026-11-08）计数；EDCD FDevIDs 与游戏内注册表另有新条目（如 Nerve Agents、Curated Commodity Package、Thargoid 组织样本等），**不是游戏注册表全量**。稀有商品现行可购买口径为 140 种，另 3 种为已移除活动品。

商品按 15 个标准类型分类：

| 类型 | 数量 | 典型商品 |
|------|-----:|----------|
| Salvage（打捞/残骸） | 92 | Thargoid 组织样本、残骸货物、事件物品 |
| Foods（食品） | 51 | 谷物、肉类、咖啡、茶、酒 |
| Minerals（矿物） | 40 | Painite、Void Opals、Alexandrite、Low Temperature Diamonds |
| Legal Drugs（合法药物） | 36 | 酒类、烟草、兴奋剂 |
| Consumer Items（消费品） | 34 | 服装、家用电器、奢侈品 |
| Metals（金属） | 28 | Gold、Silver、Platinum、Osmium |
| Machinery（机械） | 28 | 采矿设备、反应堆、动力单元 |
| Technology（科技） | 21 | 高级催化剂、医疗设备、计算机 |
| Chemicals（化学品） | 19 | Tritium、聚合物、杀虫剂 |
| Medicines（药品） | 16 | 基础药物、高级药物、兴奋剂 |
| Textiles（纺织品） | 13 | 布料、皮革、合成纤维 |
| Weapons（武器） | 10 | 非致命武器、反应装甲、战斗武器 |
| Industrial Materials（工业材料） | 9 | Meta-Alloys、CMM Composite、绝缘膜 |
| Waste（废物） | 4 | 生活垃圾、有毒废物 |
| Slavery（奴隶） | 3 | 奴隶、帝国奴隶 |

### 常用商品速查

| 商品 | 类型 | 银河平均价 (Cr) | 主要获取方式 |
|------|------|----------------:|--------------|
| Gold | Metals | 47,610 | 提取/精炼经济购买；金属环带采矿 |
| Silver | Metals | 37,223 | 提取/精炼经济购买；采矿 |
| Platinum | Metals | 58,263 | 金属环带激光采矿 |
| Osmium | Metals | 45,198 | 金属环带激光采矿 |
| Painite | Minerals | 53,016 | 核心爆破采矿 |
| Void Opals | Minerals | 135,214 | 核心爆破采矿 |
| Low Temperature Diamonds | Minerals | 106,353 | 核心爆破采矿 |
| Alexandrite | Minerals | 217,277 | 核心爆破采矿 |
| Bromellite | Minerals | 30,424 | 激光采矿；高科经济消耗 |
| Tritium | Chemicals | 51,707 | 精炼经济购买；舰队航母燃料 |
| Meta-Alloys | Industrial Materials | 195,453 | Thargoid Barnacle、Maia 的 Darnielle's Progress |

> 表中价格为 Fandom 记录的银河平均价（GAP），不是实时市场价。实际买卖价、库存和需求请查 Inara、Spansh 或游戏内市场。

### 稀有商品 (Rare Commodities)

稀有商品只在特定站点出售，通常有独特的背景描述和较高的售价。目录中 143 种稀有商品绝大多数带 `location` 字段（少数缺失），格式通常为“站点, 星系”。

| 商品 | 类型 | GAP (Cr) | 已知销售点 |
|------|------|---------:|------------|
| Aepyornis Egg | Foods | 2,654 | Glushko Station, 47 Ceti |
| Aganippe Rush | Medicines | 14,220 | Julian Market, Aganippe |
| Alacarakmo Skin Art | Consumer Items | 1,421 | Weyl Gateway, Alacarakmo |
| Altairian Skin | Consumer Items | 8,432 | Solo Orbiter, Altair |
| Albino Quechua Mammoth Meat | Foods | 9,687 | Crown Ring, Quechua |

完整列表见 `raw/commodities/_rare.json`。购买前应再次核对站点和价格，Fandom 记录可能滞后。

### 商品与 BGS / 贸易

- **经济类型**决定港口生产、消费和需求：农业、提取、精炼、工业、高科、军事、旅游、地球化、服务。详见 [[economy-types]]。
- **强链/弱链**会改变港口对特定商品的生产和消耗；详见 [[strong-weak-links]]。
- **BGS 贸易桶**：在港口买卖商品会产生贸易影响力；大宗交易有递减和“卡特税”效应。详见 [[bgs-manipulation]]、[[trade-optimization]]。
- **殖民运输**：CMM Composite、Insulation Membrane、Steel、Titanium、Aluminium 等建材是殖民工地的主要需求；详见 [[colonization]]。
- **采矿**：Painite、Void Opals、Alexandrite、LTD、Platinum、Osmium、Bromellite 等矿物/金属是采矿收益核心；详见 [[mining]]。

## 材料 (Materials)

### 规模与分类

本地补充目录共收录 **146 种工程材料**：

| 类别 | 数量 | 说明 |
|------|-----:|------|
| Raw（原始） | 28 | 行星表面、陨石、环带采矿、生物群落获取 |
| Manufactured（制造） | 71 | 飞船残骸、信号源、任务奖励、定居点打捞 |
| Encoded（编码） | 47 | 扫描数据点、尾流、数据信标、任务奖励 |

### 等级分布

| 等级 | 数量 | 说明 |
|------|-----:|------|
| Very Common | 27 | 最常见，G1 改造大量使用 |
| Common | 29 | 常见 |
| Standard | 37 | 中等 |
| Rare | 30 | 较稀有 |
| Very Rare | 23 | 最稀有，G5 改造和高阶合成常用 |

> `gradeRank` 在 JSON 中为 1-5，便于排序。Fandom 的等级记录可能与游戏内材料交易商界面略有差异；以游戏内当前版本为准。

### 工程用途

- **104 种材料**至少出现在一个工程改造蓝图中（`engineeringUses`）。
- **64 种材料**出现在飞船合成配方中（`synthesisUses`）。
- **136 种材料**有至少一个已知用途；**10 种**没有已知用途（多为 Thargoid/Guardian 材料）。

示例：

| 材料 | 类别 | 等级 | 工程用途（示例） |
|------|------|------|------------------|
| Antimony | Raw | Rare | Heavy Duty Shield Booster |
| Arsenic | Raw | Common | Increased Range Frame Shift Drive、Reinforced Shield Generator、Fast Scan Scanner |
| Chemical Manipulators | Manufactured | Rare | Charge Enhanced Power Distributor、Increased Range Frame Shift Drive、Overcharged Power Plant |
| Datamined Wake Exceptions | Encoded | Very Rare | Increased Range Frame Shift Drive |

完整用途见 `raw/materials/_index.json` 的 `engineeringUses` / `synthesisUses` 字段；工程改造数值和配方以 [[engineering-blueprints]] 与 [[engineering-experimental]] 为准（EDSY 2026-10-21）。

### 材料来源

`raw/materials/_index.json` 的 `sources` 字段按来源分组：

```json
"sources": [
  { "group": "Surface Prospecting", "items": ["Mesosiderite", "Metallic Meteorite", "Bronzite Chondrite"] },
  { "group": null, "items": ["Asteroid Mining", "Mission reward"] }
]
```

- `group` 为 `null` 时表示 Fandom 没有给出冒号分组，条目为独立来源。
- 常见来源包括：行星表面勘探、陨石/露头、环带采矿、飞船残骸、HGE/信号源、任务奖励、材料交易商兑换。
- 材料交易商可按比例跨级/跨类交换；详见 [[engineering]]。

### 材料与工程改造

- 工程改造分 G1-G5，每级消耗不同材料；G5 改造通常需要 Rare/Very Rare 材料。
- 实验效果（Experimental Effects）在改造达到一定等级后解锁，每个模块只能有一个；具体效果与材料消耗以工程界面/本地工程资料为准。
- 常用 G5 材料：Core Dynamics Composites、Proto Heat Radiators、Proto Radiolic Alloys、Imperial Shielding、Military Grade Alloys、Military Supercapacitors、Pharmaceutical Isolators、Datamined Wake Exceptions 等。
- 材料交易商可将 G5 材料向下兑换为 G1-G4，是补足低级材料的核心手段。
- 完整工程师位置、解锁条件和改造专长见 [[engineering]] 与 `raw/engineers-database.md`。

## 数据文件

| 文件 | 内容 |
|------|------|
| `raw/commodities/_index.json` | 404 种商品完整目录 |
| `raw/commodities/_by_type.json` | 按 15 种商品类型分组 |
| `raw/commodities/_rare.json` | 143 种稀有商品及已知销售点 |
| `raw/commodities/_summary.json` | 商品计数、价格覆盖和注意事项 |
| `raw/materials/_index.json` | 146 种材料完整目录 |
| `raw/materials/_by_category.json` | 按 Raw/Manufactured/Encoded 分组 |
| `raw/materials/_by_grade.json` | 按等级分组 |
| `raw/materials/_summary.json` | 材料计数、用途/来源覆盖和注意事项 |
| `raw/ship/_fandom_supplement.json` | 49 艘飞船的 Fandom 描述性补充（制造商、尺寸、年份、描述等） |

## 数据来源与权威性

- **来源**：Fandom ED Wiki（elite-dangerous.fandom.com），快照日期 2026-11-08。
- **商品价格**：`galacticAveragePrice` 是银河平均价（GAP），不是实时市场价；不能用于判断某站库存或买卖价差。
- **覆盖缺口**：3 种商品无 GAP；2 种商品无游戏内描述；18 种材料无来源记录；10 种材料无已知用途。
- **冲突处理**：
  1. 飞船数值、槽位、最大货舱、跳跃距离等以 `raw/ship/` 的 EDSY 数据为准。
  2. 工程改造数值、配方和工程师条件以 [[engineering-blueprints]]、[[engineering-experimental]]（EDSY）与 `raw/engineers-database.md` 为准；旧 `raw/engineering-manifest-*.md` 仅为历史存档。
  3. 商品/材料的描述、价格和来源若与本地当前数据库或游戏内数据冲突，以本地/当前数据为准。
  4. Fandom 缺失的字段保留 `null` 或空数组，不反推、不猜测。
- **Type-7 案例**：EDSY 的内部槽位和最大货舱是正确的；Fandom/官方商店页面仍显示部分旧补丁数值，不应据此覆盖 EDSY。

## 快速查询示例

```js
// 查某个商品
const commodities = require('./raw/commodities/_index.json');
const gold = commodities.find((c) => c.name === 'Gold');
console.log(gold.galacticAveragePrice); // 47610

// 查某个材料的工程用途
const materials = require('./raw/materials/_index.json');
const antimony = materials.find((m) => m.name === 'Antimony');
console.log(antimony.engineeringUses); // ['Heavy Duty Shield Booster']

// 查飞船的制造商和尺寸
const supp = require('./raw/ship/_fandom_supplement.json');
const anaconda = supp.ships.find((s) => s.fdname === 'AnacondaMkII');
console.log(anaconda.manufacturer, anaconda.dimensions);
```

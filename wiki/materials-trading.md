---
tags: [entity, materials, engineering, trading]
type: entity
---

# 材料交易 (Materials Trading)

## 概述

**Material Trader（材料交易商）** 是部分站点上的联系人，用**一种材料**换取**另一种材料的数量**。交易商分三类，各自只处理一类材料：

| 交易商类型 | 只交易 | 常见经济类型 |
|------------|--------|--------------|
| Raw Materials Trader | 原始材料（Raw） | Refinery、Extraction |
| Manufactured Materials Trader | 制造材料（Manufactured） | Extraction、Industrial |
| Encoded Materials Trader | 编码材料（Encoded） | High Tech、Military |

材料不占货舱、不影响飞船质量，切换飞船/SRV/SLF 后仍可使用，死亡也不会丢失。交易商**只换不卖**，不能用信用币购买材料。

## 存储上限

每种材料按等级有独立上限：

| 等级 | 稀有度 | 每种材料上限 |
|------|--------|--------------|
| G1 | Very Common | 300 |
| G2 | Common | 250 |
| G3 | Standard | 200 |
| G4 | Rare | 150 |
| G5 | Very Rare | 100 |

> Raw 材料只有 G1–G4，没有 G5；Manufactured/Encoded 才有 G1–G5。交易前先看上限，G5 刷到 100 就停，避免浪费。

## 交易商位置与出现条件

除了经济类型，还有以下限制：

- 一般只出现在**中/高治安**、人口 **100 万–2200 万**的星系。
- **无政府派系控制的星系没有材料交易商**；无政府派系控制的站点也没有。
- 站点处于**受损、维修中、Lockdown** 状态时，交易商不可用。
- 需要 **Horizons**（Beyond 3.0，2018-02-27 加入）。

查找方式：

- 星系图 → Map 模式 → Services → 勾选对应交易商类型。
- Inara 的 “Nearest” 页面，选 Material Trader。
- EDSM 站点搜索，Facilities 过滤 Material Trader。

## 交换界面怎么读

交易商的界面是一张表：

- **同一列** = 同一等级（Grade）。
- **同一行** = 同一类别（Category）。
- 三类材料各自独立，不能拿 Raw 换 Manufactured，也不能拿 Manufactured 换 Encoded。

因此，换材料前要先确认目标材料属于哪个**类别**；跨类别比同类别贵得多。

### Raw 类别（7 类）

| 类别 | G1 示例 | G4 示例 |
|------|---------|---------|
| Raw 1 | Carbon | Yttrium |
| Raw 2 | Phosphorus | Technetium |
| Raw 3 | Sulphur | Ruthenium |
| Raw 4 | Iron | Selenium |
| Raw 5 | Nickel | Tellurium |
| Raw 6 | Rhenium | Polonium |
| Raw 7 | Lead | Antimony |

### Manufactured 类别（10 类）

| 类别 | G1 示例 | G5 示例 |
|------|---------|---------|
| Chemical | Chemical Storage Units | Pharmaceutical Isolators |
| Thermic | Tempered Alloys | Military Grade Alloys |
| Heat | Heat Conduction Wiring | Proto Heat Radiators |
| Conductive | Basic Conductors | Biotech Conductors |
| Mechanical Components | Mechanical Scrap | Improvised Components |
| Capacitors | Grid Resistors | Military Supercapacitors |
| Shielding | Worn Shield Emitters | Imperial Shielding |
| Composite | Compact Composites | Core Dynamics Composites |
| Crystals | Crystal Shards | Exquisite Focus Crystals |
| Alloys | Salvaged Alloys | Proto Radiolic Alloys |

### Encoded 类别（6 类）

| 类别 | G1 示例 | G5 示例 |
|------|---------|---------|
| Emission Data | Exceptional Scrambled Emission Data | Abnormal Compact Emissions Data |
| Wake Scans | Atypical Disrupted Wake Echoes | Datamined Wake Exceptions |
| Shield Data | Distorted Shield Cycle Recordings | Peculiar Shield Frequency Data |
| Encryption Files | Unusual Encrypted Files | Adaptive Encryptors Capture |
| Data Archives | Anomalous Bulk Scan Data | Classified Scan Fragment |
| Encoded Firmware | Specialised Legacy Firmware | Modified Embedded Firmware |

## 兑换率

### 记住三条规则

1. **同类别、换低一级**：1 → 3（1 个高级换 3 个低一级）。
2. **同类别、换高一级**：6 → 1（6 个低一级换 1 个高一级）。
3. **跨类别**：在同类别结果上再多付 **6 倍**成本。

合并成公式：

> 成本倍率 = C × 6^（目标比来源高的级数）÷ 3^（目标比来源低的级数）

同类别时 **C = 1**，跨类别时 **C = 6**。这里的“成本”指需要多少输入才能换 1 个输出。跨类别时，即使等级相同也要 6 个换 1 个。

### 同类别兑换矩阵

行 = 输出，列 = 输入；单元格 `a → b` 表示 `a` 个输入换 `b` 个输出。

| 输出 \ 输入 | G1 | G2 | G3 | G4 | G5 |
|-------------|----|----|----|----|----|
| G1 | — | 1 → 3 | 1 → 9 | 1 → 27 | 1 → 81 |
| G2 | 6 → 1 | — | 1 → 3 | 1 → 9 | 1 → 27 |
| G3 | 36 → 1 | 6 → 1 | — | 1 → 3 | 1 → 9 |
| G4 | 216 → 1 | 36 → 1 | 6 → 1 | — | 1 → 3 |
| G5 | 1296 → 1 * | 216 → 1 | 36 → 1 | 6 → 1 | — |

### 跨类别兑换矩阵

| 输出 \ 输入 | G1 | G2 | G3 | G4 | G5 |
|-------------|----|----|----|----|----|
| G1 | 6 → 1 | 2 → 1 | 2 → 3 | 2 → 9 | 2 → 27 |
| G2 | 36 → 1 | 6 → 1 | 2 → 1 | 2 → 3 | 2 → 9 |
| G3 | 216 → 1 | 36 → 1 | 6 → 1 | 2 → 1 | 2 → 3 |
| G4 | 1296 → 1 * | 216 → 1 | 36 → 1 | 6 → 1 | 2 → 1 |
| G5 | 7776 → 1 * | 1296 → 1 * | 216 → 1 * | 36 → 1 | 6 → 1 |

`*` 表示该兑换**无法完成**：所需输入超过对应等级的存储上限（例如 1296 个 G1 超过 300 上限）。游戏要求一次性持有全部输入，不能分批凑。

### 例子

- 同类别：G3 `Open Symmetric Keys` → G5 `Adaptive Encryptors Capture`，需要 **36 → 1**。
- 跨类别同等级：G5 `Adaptive Encryptors Capture` → G5 `Peculiar Shield Frequency Data`，需要 **6 → 1**。
- 跨类别 + 升两级：G3 `Open Symmetric Keys` → G5 `Datamined Wake Exceptions`，需要 **216 → 1**。

## 交易策略

1. **不要从 G1 硬换 G5**。同类别 1296:1、跨类别 7776:1，绝大多数情况不可行；直接去刷 G5 更划算。
2. **G5 向下换**是补低级材料的好办法：1 个 G5 同类别可换 81 个 G1；跨类别时按 2 个 G5 换 27 个 G1 计，单个 G5 约换 13 个 G1。
3. **跨类别只用来补缺口**。同等级跨类别是 6:1；向低级换则是在 1:3 的基础上再打 6 倍折扣。能同类别解决就不要跨类别。
4. **注意上限**：G5 上限 100，G4 150，G3 200；刷 HGE 时容易溢出。
5. **先工程后交易**：把要用的 G5 留够，剩下的再向下换；不要为了补 G1 把关键 G5 换光。
6. **交易商位置会随 BGS 变化**：Lockdown、战争、派系更替都可能让交易商消失；出发前用 Inara 确认。

## 材料怎么来

| 类型 | 主要来源 | 高效刷法 |
|------|----------|----------|
| Raw | 地表勘探、采矿、任务奖励 | Brain Trees 坐标点（Synuefe / HR 3230 / 35 G. Carinae，按坐标直飞，Flak + 无人机）、旧果子园水晶碎片（旧版路线，按坐标）、Crashed Anaconda、SRV 探矿 |
| Manufactured | 残骸、信号源、任务奖励 | HGE（G4/G5）、Combat Aftermath；Dav's Hope 主要出 G1–G4 |
| Encoded | 扫描数据点、尾流、任务奖励 | HIP 12099 1 B 的 Jameson 坠机点（9 个扫描点）、繁忙站点扫高能量尾流、Encoded Emissions |

详细路线与坐标见 [[engineering]] 的“飞船材料最佳获取点”节；HGE 的状态-材料对应表见 [[signal-sources]]。常见交易商示例（会随 BGS 变动）：

- Raw：Solo Orbiter，Altair
- Manufactured：Patterson Enterprise，Sirius
- Encoded：Gateway，Diaguandri

## 与其他系统的关系

- [[engineering]] — 材料用途、刷取路线、工程师解锁
- [[engineering-blueprints]] — 每条蓝图的具体材料需求
- [[materials]] — 146 种材料目录与来源
- [[signal-sources]] — HGE/编码排放（Encoded Emissions）/战斗余波（Combat Aftermath）
- [[exploration]] — 探索数据与材料任务
- [[mining]] — 原始材料与采矿
- [[anarchy-factions]] — 为什么无政府星系通常没有材料交易商
- [[trade-optimization]] — 贸易与运输

## 来源

- Fandom ED Wiki：Material Trader、Materials（2026-11-11 抓取）。
- 本地 [[engineering]]、[[materials]]、[[signal-sources]] 的既有口径；兑换率与 Fandom 表一致（同类别 1:3 / 1:6，跨类别 6:1）。

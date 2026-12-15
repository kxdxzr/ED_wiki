---
tags: [entity, anti-xeno, thargoid, travel]
type: entity
---

# 超空间拦截 (Thargoid Hyperdiction)

## 概述

Hyperdiction 指玩家在**两个不同星系间进行超空间跳跃**时被一只或多只 Thargoid Interceptor（八角）强行拉出巫术空间。玩家被拉回起跳星系、出现在偏离起跳点约 **5–20 kLs** 或更远处，飞船失控旋转、UI 故障，随后面对 **1–4 只八角**；领队（通常等级最高）释放 **EMP 停机脉冲**，无 SFN 则停机约 **30 秒**。

## 触发条件与区域

- 现行发生区域：**昴宿（Pleiades，Merope 约 175 ly）** 与 **女巫头（Witch Head，Witch Head Sector IR-W C1-9 约 75 ly）** 的跃迁进出。煤袋 / 加州目前无此机制的现行记录；wiki 统一采用 [[signal-sources]] 的区域半径口径（AX 手册旧值「Merope 100 ly」已过时）。
- 绝大多数 pilots **需被「标记（marked）」**才会触发：收集一个 **Thargoid Sensor**（八角坠毁点可拾取）即**永久标记**，解锁约 **20%** 拦截率；货舱里**持有** Sensor 不会提高概率，只解锁该概率。**航母上买的 Sensor 无效，必须在 NHSS 收集**（译注口径，待进一步核实）。
- 统计（CMDR Maligno / Cannon）：Celaeno↔Asterope 往返实测 **20.7%**；携带 16 t Meta-Alloys 为 **21.6%**、后续 64 t 亦无差异——**带超合金不会提高拦截率**（旧说法已推翻）。约 500 次跳跃复测仍约 20%。
- ⚠️ 手册称 **Incursion / Infestation 星系有独立拦截率**、无需标记——这两个状态现已废弃（3310-12 战争结束），不要按现行机制引用，见 [[system-states]]、[[conflict-zones]]。

## 如何识别

- 跳跃开始时座舱摆件**不晃动**、目标恒星不振动，而是有节奏地变暗/闪烁；正常跃迁中恒星会稳定增大变亮（开启 Camera Shake 时会有抖动）。
- 随后警报响起并被拉出超空间。

## 拦截规模统计

社区研究（CMDR Maligno，**539 例**）共观测到 **13 种**拦截队组合，完整频率表（AX 手册 2 册 2/10 号文原表）：

| # | 组合 | 次数 | 概率 |
|:--|:--|--:|--:|
| 1 | Cyclops ×1 | 134 | 24.9% |
| 2 | Cyclops ×2 | 85 | 15.8% |
| 3 | Cyclops ×3 | 56 | 10.4% |
| 4 | Basilisk ×1 | 51 | 9.5% |
| 5 | Cyclops ×1 + Basilisk ×1 | 31 | 5.6% |
| 6 | Cyclops ×2 + Basilisk ×1 | 31 | 5.6% |
| 7 | Basilisk ×2 | 29 | 5.4% |
| 8 | Medusa ×1 | 51 | 9.5% |
| 9 | Cyclops ×3 + Medusa ×1 | 23 | 4.3% |
| 10 | Basilisk ×2 + Medusa ×1 | 17 | 3.2% |
| 11 | Hydra ×1 | 16 | 3.0% |
| 12 | Basilisk ×3 + Hydra ×1 | 8 | 1.5% |
| 13 | Medusa ×2 + Hydra ×1 | 7 | 1.3% |

- 仅 1–2 只 Cyclops 最常见（合计约 **40.7%**）；含 Hydra 的极罕见——539 例中仅 **31 例**含 Hydra，其中 **8 例 Hydra + 3 Basilisk**、**7 例 Hydra + 2 Medusa**。
- 单 Hydra（不带其它八角）约占含 Hydra 案例的 **52%**，比带队 Hydra 更常见。
- **未观测到双 Hydra 或双 Medusa**（不代表不存在，只是极罕见）。
- ⚠️ 这是**抽样统计，不是刷怪规则**：表内概率只反映该调查期内的分布；4.5.0.0 后 Interceptor 的出现已不依赖 Incursion 状态，不要把它当成「刷 Hydra 的概率就是 3%」来推算。

## 生存流程（摘要）

不战斗也能生存：**速度 ≥450 m/s + SFN + 2×ECM + 2×Heatsink + FA-OFF 漂移 + 跳走**。被拉出后立即 boost 远离、放散热片保持热信号 <20%，按 ECM 防 FSD 重启导弹；携带 Thargoid / Guardian 货物则立即丢弃，否则八角转敌对。完整步骤与装备表见 [[ship-operations]] 的 Hyperdiction 节；战斗见 [[anti-xeno]]。

## 相关页面

- [[ship-operations]] — 生存流程与装备
- [[anti-xeno]] — 反异形战斗
- [[signal-sources]] — 区域半径与固定点位
- [[ax-known-bugs]] — EMP 无预警等已知 Bug
- [[source-ax-manual]] — AX 手册摘要

## 来源

- AX 手册 2 册《2.如何寻找 Thargoids》《10.超空间拦截》（AXI / Cannon Research、CMDR Maligno 社区实测，非官方）

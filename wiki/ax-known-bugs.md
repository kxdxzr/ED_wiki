---
tags: [entity, anti-xeno, bugs]
type: entity
---

# 已知 AX Bug 清单 (Known Anti-Xeno Bugs)

## 概述

本页整理 AX 手册 4 册《已知的 AX Bug》中 **AX 相关、仍被标记待处理** 的条目，带 Frontier Issue Tracker 链接与状态。清单由社区维护，issue 编号多为 **2018–2019 年**，状态会变化（例如「Fixed」后来被回退），**不要把历史状态当现行结论**；3310-12 战争结束与 4.5.0.0（2026-12-09）后的现状需重新评估。非 AX 的「OTHER BUGS」表（采矿、聊天、HUD 等 16 条）不入库。

## 仍待处理的 AX Bug

| Issue | 描述 | 状态 | 备注 |
|:---|:---|:---|:---|
| [2440](https://issues.frontierstore.net/issue-detail/2440) | Invincible Heart（无敌心脏） | Acknowledged | **reverted from fixed**，修复被回退、当前仍存在 |
| [2479](https://issues.frontierstore.net/issue-detail/2479) | Shutdown pulses without warning（EMP 无预警） | Acknowledged | SFN 时机说明应补注「可能没有 Energy Surge Detected 预警」 |
| [9629](https://issues.frontierstore.net/issue-detail/9629) | Teleporting Swarm Explosion | Confirming | — |
| [2474](https://issues.frontierstore.net/issue-detail/2474) | Undead goids | Acknowledged | — |
| [2475](https://issues.frontierstore.net/issue-detail/2475) | 击毁 Interceptor 不发战斗债券 | Acknowledged | — |
| [2477](https://issues.frontierstore.net/issue-detail/2477) | Invisible / zero capacity Swarms | Acknowledged | — |
| [3632](https://issues.frontierstore.net/issue-detail/3632) | 炮塔 AXMC 在目标 >2 km 时不开火 | Confirming | 备注「多数武器也如此」 |
| [237](https://issues.frontierstore.net/issue-detail/237) | 行星表面附近 Interceptor 不释放虫群 | Acknowledged | [[anti-xeno]] 的「地面站练习法」实为利用此 Bug，不是设计机制 |
| [16808](https://issues.frontierstore.net/issue-detail/16808) | Research Limpet 更容易失败 | 无状态 | — |
| — | Xeno Scanner 距离过短 | TODO | 无 issue 链接 |
| — | AX CZ 卡在 scout 阶段 | TODO | 旧 Incursion 时代问题，现行 AXCZ 见 [[conflict-zones]] |
| — | AX CZ 多重进度条 | TODO | 同上 |

## 已修复 / 历史条目

以下只作历史记录，**不是现行问题**：Gauss Sound Bug（194，Fixed）、Heat Bug（180，Fixed）、Swarm Scaling Bug（185，Fixed）、Flak Bug（193，Fixed）、Missing flak explosions（828，Fixed）、SFN beeping bug（1154，Invalid，重复项已修）、scout kills not giving bonds（11896，Fixed）、Wing Mission 单独完成不结算（2670，Fixed）、Gauss / NHSS rarity in Infestation（176，Fixed，维护者自注「really?」）、Instance splitting（2476，Fixed，自注「really?」）、Heart cycle reset（2478，Fixed，自注「really?」）。

状态为 **expired** 的条目（Thargoid Phantom 1544、Incursion 星系军事拦截过多 1711、Hydra 击杀不计入 2332、Thargoid Scout 任务刷 Probe NHSS 2745、瞬时击杀 Interceptor 2860、AXMC 须设 Target Only 2973、超过 200 只 Thargon 的虫群 252）早已失效。**By design**：Low Canopy Integrity（1081）。维护者批注如「really?」「maybe redo」「not entirely true」属主观备注，不作官方确认。

## 相关页面

- [[anti-xeno]] — 反异形战斗与 SFN 使用时机
- [[thargoid-combat-mechanics]] — 心脏 / 虫群 / 护盾机制
- [[conflict-zones]] — AXCZ 现行区域与流程 Bug
- [[source-ax-manual]] — AX 手册摘要

## 来源

- AX 手册 4 册《11.已知的 AX Bug》（社区维护清单）与 3 册《6.AXCZ 作战指南》「已知 BUG」节
- Frontier Issue Tracker（社区提交与官方状态标注）

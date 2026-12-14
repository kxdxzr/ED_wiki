---
tags: [source-summary, anti-xeno, thargoid]
source: "AX 手册（AXI 反异形资料汇总，4 分册）"
author: "社区编译：AXI / Cannon Research / CMDR Maligno / CMDR Mechan 等"
date: 2026-12-14
url: "本地归档 raw/AX/（无公开统一网址）"
---

# AX 手册（资料摘要）

## 概述

这是一份中文社区编译的 **AX（Anti-Xeno，反异形）资料合集**，归档于 `raw/AX/`，共 **37 个 docx/xlsx 文件**，分 4 册：船只装配与魔改、Thargoid 机制详解、AX 战斗指南、AXI 测试数据汇总。内容主体来自 **AXI Wiki / Cannon Research / Frontier Issue Tracker** 与多位 CMDR 的实测，属于**社区资料，不是 Frontier 官方数据**。

本页记录 Ingest 的分类决策与缺口；具体知识已拆分到 [[thargoid-combat-mechanics]]、[[hyperdiction]]、[[ax-known-bugs]]、[[ax-advanced-tactics]]，并补充到 [[anti-xeno]]、[[signal-sources]]、[[ship-operations]]、[[conflict-zones]]、[[modules-optional]]、[[guardian-technology]]。

## 资料构成

| 分册 | 文件数 | 文本可提取情况 |
|:---|:---|:---|
| 1. AX 船只的装配与魔改 | 6 | 装配指南/模组说明正文完整；进阶 AX 装配、挂点收束、超合金点位主要靠截图与外链 |
| 2. Thargoids 及其机制详解 | 10 | 心脏/护盾/虫群/特殊攻击/全变体数值正文完整；NHSS 频数表、13 种拦截组合明细在图片中 |
| 3. AX 战斗指南 | 10 | 战斗流程/AXCZ/Wing/大型船/无盾中船正文为主；部分配装表为截图 |
| 4. AXI 测试数据汇总 | 11 | 全变体数据、护盾伤害测试、AX Bug 清单、高斯弹药表为纯文本；Distress Call 频率、腐蚀抗性表格在图片中 |

## 入库决策（A / B / C）

| 类别 | 内容 | 落点 |
|:---|:---|:---|
| A 补充 | NHSS 威胁等级→内容物表、静态遇险呼叫点位、心脏/护盾/虫群/特殊攻击精确机制、拦截机数值、高斯弹药消耗、GMRP/GSRP/GHRP 定位、SFN/Xeno 扫描仪操作、AXCZ 战争券与飞碟变种识别 | [[signal-sources]]、[[thargoid-combat-mechanics]]、[[modules-optional]]、[[guardian-technology]]、[[conflict-zones]] |
| B 新建 | 战斗机制百科、超空间拦截、已知 AX Bug、Wing/复数八角/大型船/无盾进阶战术 | [[thargoid-combat-mechanics]]、[[hyperdiction]]、[[ax-known-bugs]]、[[ax-advanced-tactics]] |
| C 矛盾/过时 | 「AXCZ 出现时星系进入 Incursion 状态」「Merope 周围 100 ly」「飞碟经验与 Elite NPC 相当」「星际赏金旧值」 | 一律以 wiki 现行口径为准：AXCZ 仅在加州星云、昴宿 175 ly、Incursion 为废弃状态；旧值只作历史注记 |

## 版本与口径警示（重要）

1. **AXCZ / Incursion 已过时**：手册写「AXCZ 出现时星系进入 Incursion 状态、去 AXI Discord #defense-targets 看列表」。3310-12 第二次 Thargoid 战争结束后 Incursion/Infestation 是**未实装或已弃用状态**；现行唯一已知 AXCZ 区域是**加州星云**（BA-A e6 / HR-W d1-28 / JH-V c2-12），见 [[conflict-zones]]、[[system-states]]。
2. **区域半径**：手册用 Merope **100 ly**，wiki 现行口径为 **175 ly**（[[signal-sources]]）；女巫头 75 ly、煤袋 60 ly、加州 100 ly 一致。
3. **赏金数值内部冲突**：手册一篇给 Cyclops 2M / Basilisk 6M / Medusa 10M / Hydra 15M Cr，另一篇给 8M / 24M / 40M / 60M Cr。两套均为历史值，战斗债券以 [[conflict-zones]] 现行表为准。
4. **工程抗性上限**：手册的伤害测试早于 Patch 4.3.0.1（2025-12-11）——工程护盾/船体抗性**每种伤害类型分别硬上限 75%**；照手册无限堆 GHRP/MAHRP 会撞上限。见 [[engineering]]。
5. **4.5.0.0（Law & Disorder）**：KWS、星际代理人已移除，被动扫描即显示赏金。手册中涉及这些的旧表述不再适用。
6. **Modified Guardian 武器**：手册只写普通 Guardian 武器；wiki 现行口径是三种 Modified 武器（Gauss/Plasma/Shard）**全部只在 Mbooni 的 Prospect's Deep 出售、全部需 Mbooni 许可**。不可把手册的普通武器推荐直接当成 Modified 版本，见 [[guardian-technology]]。

## 文本缺口（未入库，待补图）

- **NHSS 内容物出现频数一览**（2 册 2 号文）：仅文字结论入库，具体频率表是图片。
- **13 种超空间拦截组合的完整频率表**（2 册 10 号文）：Maligno 的文字结论已入库，明细表是图片。
- **Distress Call 生成物频率表**（4 册 10 号文）：7 张图片承载全部数字；仅文字结论入库。
- **腐蚀抗性研究对比表**（4 册 4 号文）：结论入库，表格是图片。
- **配装截图**（Coriolis/EDSY 链接与图片）：进阶装配、挂点收束、刷飞碟配装无法从文本核实。

> 当前环境没有 OCR 工具，上述图片表格未提取；如需精确频率，须回看 `raw/AX/` 原始 docx 中的图片。

## 相关页面

- [[anti-xeno]] — 反异形战斗总览
- [[thargoid-combat-mechanics]] — 八角机制与 AXI 数值
- [[hyperdiction]] — 超空间拦截
- [[ax-known-bugs]] — 已知 AX Bug
- [[ax-advanced-tactics]] — Wing / 复数八角 / 大型船进阶战术

## 来源

- 本地归档：`raw/AX/`（37 个 docx/xlsx，社区编译，无统一公开网址）
- 上游社区来源：AXI Wiki、Cannon Research、Frontier Issue Tracker、CMDR Maligno / Mechan / Avasa Siuu 等实测

---
tags: [entity, modules, outfitting, engineering]
type: entity
---

# 飞船模块目录 (Modules)

## 概述

本页是本地 EDSY 模块数据库的 wiki 目录，覆盖 **958 个模块变体 / 68 个模块类型**（含标准、Guardian、AX、势力专属、预工程与 Mk II 变体）。模块数值来自 EDSY `eddb.js`（主体 Last-Modified 2026-10-21，提取日期 2026-11-07；**7 个新变体取 2026-12-06 快照**），是**未工程改造的 stock 数值**；工程改造后的数值请用 EDSY 配船器计算。各分类页末尾的“机制补充”另汇总了 Fandom 的武器/模块使用机制，数值仍以 EDSY 表为准。

[[modules]] · [[modules-core]] · [[modules-optional]] · [[modules-weapons]] · [[modules-utility]]

## 分类统计

| 分类 | 页面 | 类型数 | 变体数 |
|------|------|-------:|-------:|
| 核心内部模块 (Core Internals) | [[modules-core]] | 10 | 294 |
| 可选内部模块 (Optional Internals) | [[modules-optional]] | 27 | 465 |
| 功能挂载 (Utility Mounts) | [[modules-utility]] | 10 | 37 |
| 武器槽 (Hardpoints) | [[modules-weapons]] | 21 | 162 |
| **合计** | — | **68** | **958** |

> `raw/module/isbs.json` 另存 3 个已内置化的 Discovery Scanner 旧变体，不计入上表的 958/68；它们保留用于历史配船解析。

## 类型索引

| 代码 | 类型 | 分类 | 变体数 |
|------|------|------|-------:|
| `cpp` | Power Plant（发电机） | 核心内部模块 | 42 |
| `ct` | Thrusters（推进器） | 核心内部模块 | 39 |
| `cfsd` | Frame Shift Drive（FSD） | 核心内部模块 | 30 |
| `cfsdo` | Frame Shift Drive (SCO)（SCO FSD） | 核心内部模块 | 36 |
| `cls` | Life Support（生命维持） | 核心内部模块 | 40 |
| `cpd` | Power Distributor（电力分配器） | 核心内部模块 | 48 |
| `cs` | Sensors（传感器） | 核心内部模块 | 40 |
| `cft` | Fuel Tank（燃料箱） | 核心内部模块 | 8 |
| `cbh` | Bulkheads（船体装甲） | 核心内部模块 | 10 |
| `cch` | Cargo Hatch（货舱门） | 核心内部模块 | 1 |
| `isg` | Shield Generator（护盾发生器） | 可选内部模块 | 55 |
| `iscb` | Shield Cell Bank（护盾电池） | 可选内部模块 | 40 |
| `iafmu` | Auto Field-Maintenance Unit（自动现场维修单元） | 可选内部模块 | 40 |
| `isrp` | Guardian Shield Reinforcement（守护者护盾强化） | 可选内部模块 | 10 |
| `ihrp` | Hull Reinforcement Package（船体强化包） | 可选内部模块 | 20 |
| `imrp` | Module Reinforcement Package（模块强化包） | 可选内部模块 | 20 |
| `imahrp` | Meta-Alloy Hull Reinforcement（Meta 合金船体强化） | 可选内部模块 | 10 |
| `ifs` | Fuel Scoop（燃料勺 / 油勺） | 可选内部模块 | 40 |
| `ifsdb` | Guardian FSD Booster（守护者FSD增强器） | 可选内部模块 | 5 |
| `iss` | Detailed Surface Scanner（详细表面扫描仪） | 可选内部模块 | 1 |
| `icr` | Cargo Rack（货架） | 可选内部模块 | 17 |
| `ir` | Refinery（精炼机） | 可选内部模块 | 20 |
| `ifsdi` | Frame Shift Drive Interdictor（FSD 拦截器） | 可选内部模块 | 20 |
| `iex` | Experimental Weapon Stabiliser（实验武器稳定器） | 可选内部模块 | 3 |
| `iclc` | Collector Limpet Controller（收集无人机控制器） | 可选内部模块 | 20 |
| `iplc` | Prospector Limpet Controller（勘探无人机控制器） | 可选内部模块 | 20 |
| `irlc` | Repair Limpet Controller（维修无人机控制器） | 可选内部模块 | 20 |
| `iftlc` | Fuel Transfer Limpet Controller（燃料传输无人机控制器） | 可选内部模块 | 20 |
| `ihblc` | Hatch Breaker Limpet Controller（货舱破解无人机控制器） | 可选内部模块 | 21 |
| `idlc` | Decontamination Limpet Controller（去污无人机控制器） | 可选内部模块 | 4 |
| `inlc` | Recon Limpet Controller（侦察无人机控制器） | 可选内部模块 | 4 |
| `islc` | Research Limpet Controller（研究无人机控制器） | 可选内部模块 | 1 |
| `imlc` | Multi Limpet Controller（多用途无人机控制器） | 可选内部模块 | 11 |
| `ipc` | Passenger Cabin（客舱） | 可选内部模块 | 23 |
| `ipvh` | Planetary Vehicle Hangar（行星车库） | 可选内部模块 | 18 |
| `ifh` | Vessel Hangar（舰载机机库） | 可选内部模块 | 12 |
| `ifa` | Docking Computer / Supercruise Assist（停靠电脑 / 超巡辅助） | 可选内部模块 | 3 |
| `usb` | Shield Booster（护盾增强器） | 功能挂载 | 5 |
| `ukws` | Kill Warrant Scanner（赏金扫描仪） | 功能挂载 | 5（4.5.0.0 已移除，历史数据） |
| `ufsws` | Frame Shift Wake Scanner（FSD 尾流扫描仪） | 功能挂载 | 5 |
| `ucs` | Manifest Scanner（货单扫描仪） | 功能挂载 | 5 |
| `upwa` | Pulse Wave Analyser（脉冲波分析仪） | 功能挂载 | 5 |
| `ucl` | Chaff Launcher（箔条发射器） | 功能挂载 | 1 |
| `uec` | Electronic Countermeasure（电子对抗） | 功能挂载 | 1 |
| `upd` | Point Defence（点防御炮塔） | 功能挂载 | 1 |
| `uhsl` | Heat Sink Launcher（散热片发射器） | 功能挂载 | 2 |
| `uex` | Xeno Scanner / Neutraliser（异形扫描仪 / 中和器） | 功能挂载 | 7 |
| `hpl` | Pulse Laser（脉冲激光） | 武器槽 | 12 |
| `hul` | Burst Laser（爆裂激光） | 武器槽 | 12 |
| `hel` | Beam Laser（光束激光） | 武器槽 | 12 |
| `hmc` | Multi-cannon（多管机炮） | 武器槽 | 14 |
| `hc` | Cannon（加农炮） | 武器槽 | 12 |
| `hfc` | Fragment Cannon（碎片炮） | 武器槽 | 10 |
| `hrg` | Rail Gun（电磁炮） | 武器槽 | 3 |
| `hpa` | Plasma Accelerator（等离子加速器） | 武器槽 | 5 |
| `hmr` | Missile Rack（导弹架） | 武器槽 | 10 |
| `htp` | Torpedo Pylon（鱼雷发射器） | 武器槽 | 3 |
| `hm` | Mine Launcher（水雷发射器） | 武器槽 | 6 |
| `hmtl` | Mining Laser（采矿激光） | 武器槽 | 8 |
| `hmtm` | Sub-surface Missile / Seismic Charge（次表面导弹 / 震爆炸药） | 武器槽 | 7 |
| `hexgg` | Guardian Gauss Cannon（守护者高斯炮） | 武器槽 | 2 |
| `hexgp` | Guardian Plasma Charger（守护者等离子充能器） | 武器槽 | 6 |
| `hexgs` | Guardian Shard Cannon（守护者碎片炮） | 武器槽 | 6 |
| `hextp` | Guardian Nanite Torpedo（守护者纳米鱼雷） | 武器槽 | 2 |
| `hexxc` | AX Multi-cannon（AX 多管机炮） | 武器槽 | 10 |
| `hexxm` | AX Missile Rack（AX 导弹架） | 武器槽 | 8 |
| `hex` | Remote Release / Enzyme（遥控释放 / 酶导弹） | 武器槽 | 5 |
| `hexsc` | Shock Cannon（震荡炮） | 武器槽 | 9 |

## Mk II 变体索引

> EDSY 2026-10-21 中含 **28 个 Mk II 型号**（34 条记录；Mk II Large PVH 与 Mk II Vessel Hangar 各有零价/付费两条重复记录）；**2026-12-06 快照另增 5D Mk II Cargo Rack（Cap: 48，190,000 Cr）**，合计 29 个型号 / 35 条记录。它们分散在核心、可选与武器页，本表按类型汇总。**Mk II 不一定是纯升级**：部分只是更轻、更省电，部分绑定特定飞船的专用槽位。

| 分类 | Mk II 模块 | 级别/评级 | 关键差异 | 兼容/专属（EDSY reserved） | 详情 |
|------|-----------|----------|----------|---------------------------|------|
| 核心 / 推进器 | **Mk II Agile Boost Thrusters** | 5A | opt mass 840 t；Kestrel Mk II 专用 | Kestrel Mk II | [[modules-core]] |
| 核心 / 推进器 | **Mk II Gravity Optimised Thrusters** | 7A | opt mass 2,160 t；Caspian Explorer 专用 | Caspian Explorer | [[modules-core]] |
| 核心 / FSD | **Mk II Supercharge Optimised FSD (SCO)** | 8A | opt mass 4,670 t；SCO；Caspian Explorer 专用 | Caspian Explorer | [[modules-core]] |
| 核心 / 装甲 | **Mk II Ablative 装甲（5 种）** | 1C / 1B / 1A | 抗性与同级标准装甲相同，但允许更陡、更快的大气进入 | Anaconda Mk II、Caspian Explorer | [[modules-core]] |
| 可选 / 货架 | **Mk II Cargo Rack** | **5D** / 6D / 7D / 8D | 比同级标准货架 +50% 容量：48 / 96 / 192 / 384 t（`reserved` 均为 63 / 18 / 19） | Panther Clipper Mk II、Anaconda Mk II、Copperhead | [[modules-optional]] |
| 可选 / 客舱 | **Mk II Economy / Business Passenger Cabin** | Economy 2D–6D；Business 3C–6C | 容量高于同级标准客舱（多数 +50%）；无 First/Luxury | Lynx Highliner | [[modules-optional]] |
| 可选 / 无人机 | **Mk II Mining Multi-Limpet Controller** | 5A | 14 架无人机；采集速度更快 | Type-11 Prospector | [[modules-optional]] |
| 可选 / 行星车库 | **Mk II Large Planetary Vehicle Hangar** | 2F / 4F / 6F | 比标准 Large PVH 更轻、更省电；可载 Rhino | Anaconda Mk II、Type-11 Prospector、Caspian Explorer、Panther Clipper Mk II | [[modules-optional]] |
| 可选 / 舰载机库 | **Mk II Vessel Hangar** | 5D / 6D / 7D | 容量与同级标准相同，质量减半（20/40/60 → 10/20/30 t） | Anaconda Mk II、Type-11 Prospector、Caspian Explorer、Panther Clipper Mk II | [[modules-optional]] |
| 武器 | **Mk II Plasma Shock Accelerator** | 3B 固定 | 109.3 DPS、60 穿甲、3,000 m 射程 | Kestrel Mk II | [[modules-weapons]] |

### 名称差异与未列入项

- **Mk II Vessel Bay**（游戏内/补丁说明）= **Mk II Vessel Hangar**（EDSY 与 wiki 表）
- **Mk II Mining Repeater**（补丁/社区）= **Mining Volley Repeater**（EDSY 与 wiki 表）
- **Operations Multi Limpet Controller**（Fandom）= **Operations Limpet Controller**（EDSY 与 wiki 表）
- **Mk II Discovery / Biological Scanner**：Nomad 舰载机（SLV）的机体内置扫描仪，不是独立可选模块，因此不在本表；Nomad 本身属于 Ship-Launched Vessel，不在 50 艘飞船的属性表内

> 兼容/专属列来自 EDSY 的 `reserved` 字段，表示该模块只能装入对应飞船的专用槽位；不表示这些飞船只能装这一种模块。

## 4.5.0.0 新增模块（Law & Disorder，2026-12-09）

> 官方前瞻口径为 **4 个新模块**（走私 / 海盗向）；另在更新说明中单列 **2 个 Merc Gear 新模块**，两者分开列出。**4 个新模块及 Mk II 5D 货架已并入本地 `raw/module/` 库与上方分类表**（取 EDSY 2026-12-06 快照；下方列其数值）；**Merc Gear 两件已由 EDSY 2026-12-10 快照收录**（蓝图 `wpn_rpl`、`cpp_he5`/`cpp_he6`，预改预设 `833200`、`415102`/`416102`，数值见下方两表与 [[engineering-blueprints]]；本地 `raw/module/` 仍为 2026-10-21 主体快照，不另计变体）。另：**Kill Warrant Scanner（赏金扫描仪）已在该版本移除**，持有模块按价值退还信用币（在 Squadron bank 中的退至银行）；`modules-utility.md` 中的 KWS 表仅为历史数据。同版本 **Experimental Weapon Stabiliser** 的模块分类改为 Experimental。

### 四个新模块（走私 / 海盗向）

| 中文名 | 英文名 | 分类 | 归属 | 效果 |
|--------|--------|------|------|------|
| 货舱清单扫描中和器 | Manifest Scan Neutraliser | 功能挂点 | **Copperhead 专属** | 需提前触发，使在生效期间完成的货舱扫描向扫描方显示空货舱 |
| 热排放稳定器 | Emissions Sink Stabiliser | 可选内部（2 级） | **Copperhead 专属** | 静默飞行时护盾不再关闭（约 50% 上限）；代价是武器 / 系统电容容量与回充、极速与 Boost 下降 |
| 扫描扰频器 | Scanner Scrambler | 功能挂点 | 全船可用 | 被动延长被动扫描与货舱扫描耗时，为规避扫描争取时间 |
| FSD 失稳器 | Frame Shift Drive Destabiliser | 水雷发射器（小 / 中 / 大型武器槽） | 全船可用 | 布设后在周围制造质量锁，阻止目标快速逃离；弹体可被击毁解除效果 |

**EDSY 2026-12-06 数值**（`eddb.js`，stock、未工程改造；`reserved:19` = Copperhead 专属）：

| 模块 | EDSY ID | 价格 (Cr) | 级别 / 评级 | 质量 (t) | 功耗 (MW) | 关键字段 |
|------|---------|----------:|-------------|---------:|----------:|----------|
| Manifest Scan Neutraliser | 58053 | 1,041,480 | 0 / E | 3.00 | 0.40 | `ecmpwr` 10、`ecmdur` 3.0 s、`ecmheat` 50、`ecmcool` 5；`reserved:{19:1}` |
| Emissions Sink Stabiliser | 13261 | 1,345,300 | 2 / F | 0.00 | 0.90 | `srshield` 50、`srspeed` 75、武器 / 系统电容容量与回充均 50；`reserved:{19:1}` |
| Scanner Scrambler | 58064 | 824,070 | 0 / F | 0.50 | 0.20 | EDSY 尚未给出扫描耗时倍率字段，效果以官方说明为准 |
| FSD Destabiliser Mine Launcher | 80192 / 80292 / 80392 | 1,849,790 / 3,768,230 / 6,256,140 | 1 / 2 / 3，I | 4.00 | 0.40 | 固定（`F`）水雷发射器，弹匣 + 备弹 1+1，重装 6.6 s；`aoerng` 25（EDSY 单位 **KM**，描述为 "Range of the effect"，即距布设点 **25 km 半径**，非直径；官方说明未给直径口径） |

> EDSY 的 `srshield` 50 / `srspeed` 75 说明静默飞行时护盾上限约 **50%**、极速约 **75%**；与官方商店页「half-strength shields」一致。
>
> **AoE 口径**：EDSY `aoerng` 属性表标注 `unit: KM`、`desc: Range of the effect`，因此 FSD 失稳器的 25 是 **25 km 效果半径**，不是直径，也不是 25 m。
>
> **魔改口径（社区测试 vs EDSY）**：EDSY 的 3 个 FSD 失稳器条目**没有** `noblueprints` / `noexpeffects` 限制字段，数据层面会按普通水雷发射器认为可套用 Mine Launcher 蓝图（High Capacity / Lightweight / Rapid Fire / Sturdy）与地雷实验效果。但**社区实测反馈是游戏内无法对该模块进行工程魔改**（用户口径，2026-12-10）；官方更新说明未提及魔改支持。两者冲突，此处按「EDSY 数据如此、实际以游戏内为准」记录，不把 EDSY 的可魔改推断当作已证实事实；尚未找到可引用的公开实测来源，待进一步核实。
>
> 同一份 2026-12-06 快照还新增 **5D Mk II Cargo Rack（Cap: 48，190,000 Cr）**（`reserved:{63:1,18:1,19:1}` = Panther Clipper Mk II / Anaconda Mk II / Copperhead），已并入上方 Mk II 索引；这不属于 Law & Disorder 的 4 个新模块。**Merc Gear 两件已由 EDSY 2026-12-10 快照收录**（见下）。

### 另增的两个 Merc Gear 模块

| 中文名 | 英文名 | 分类 | 效果 |
|--------|--------|------|------|
| 急速等离子加速器 | Rapid Plasma Accelerator | 大型武器槽 | 增加弹丸飞行时间与射速，整体更易命中目标 |
| 超低排放发电装置 | Super Low Emissions Powerplant | 核心内部 | 「低排放」发电装置的替代版本，显著降低废热系数（提升散热表现） |

> **EDSY 2026-12-10 快照**（HTTP Last-Modified 2026-12-10；两件均为 Merc Gear 预改造模块，红币购买、G1 起步，需对应预改造蓝图升 G2–G5）：
> - **Rapid Plasma Accelerator**：3B 固定 Plasma Accelerator 预改（预设 `833200`；蓝图 `wpn_rpl`，`PlasmaAccelerator_Rapid`）。G5 满级：伤害 83.40→66.72（−20%）、热负荷 21.75→22.40（+3%）、弹速 875→1,388.9 m/s（+58.73%，EDSY 百分比口径）、连发间隔 3.45→2.76 s（−20%）、装填 6.0→4.8 s（−20%）；DPS 24.17 不变。蓝图 G2–G5 红币单价在 EDSY 为 `TODO: merccoin 0,?`，**模组价与逐级红币价待核实**（Almanac-Core 尚未收录）。
> - **Super Low Emissions Powerplant**（EDSY 名 **Heat Efficient**）：5A / 6A Power Plant 预改（预设 `415102` / `416102`；蓝图 `cpp_he5` / `cpp_he6`，`PowerPlant_HeatEfficientS5C5` / `S6C5`）。G5 满级：质量 −20%（10→8 t / 20→16 t）、完整度 −18.8%（106→86.07 / 124→100.69）、功率 −11.28%（20.40→18.10 MW / 25.20→22.36 MW）、废热系数 −75%（0.40→0.10）。EDSY 蓝图红币 `0,5,8,15,20`（G2–G5 每 roll）→ 总消耗 **194 红币**；**模组价待核实**。
> - 完整 G1–G5 数值与材料见 [[engineering-blueprints#4.5.0.0 新增 MercGear 预改造蓝图（EDSY 2026-12-10）]]、满级表见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]、价格表见 [[engineering#MercGear — Merc Coins 改造项目]]。

## 如何读表

- **级别 (Class)**：模块尺寸 0-8，越大通常越重、越强、越贵；飞船槽位只能安装同级或更小的模块。功能挂载通常为 Class 0。
- **评级 (Rating)**：A-E 为常规评级，A 通常最佳、E 最便宜；I/H 等为特殊或固定评级。
- **价格 (Cr)**：EDSY 记录的模块基础价格，不含工程改造与势力专属折扣。
- **功耗 (MW)**：模块占用的电力；配装时总功耗不能超过发电机输出。
- **PD 消耗 (MW)**：武器或部分 Utility 从配电器电容取用的 Distributor Draw（非光束武器按每发、光束按每秒）；与“功耗 (MW)”的发电机负载不是同一属性。
- **质量 (t)**：模块质量，影响跳跃距离与推进性能。
- **武器槽**：固定（F）伤害最高、万向（G）自动追踪、炮塔（T）自动开火但伤害最低。
- **总弹药**：包含弹匣与备弹；能量武器通常为 `—`。

## 数据口径

- 模块数值为 **stock（未工程改造）** 数据；工程改造后的属性、实验效果与材料消耗见 [[engineering]]。
- 模块名称保留游戏内英文名；类型名提供中英对照。
- 势力专属模块（如 Pacifier、Imperial Hammer、Prismatic Shield Generator）与预工程模块按 EDSY 记录列入对应类型；各势力解锁等级见 [[powerplay#势力模块解锁顺序]]。
- 与游戏内当前版本冲突时，以游戏内 outfitting 界面为准；EDSY 数据可能随版本更新。
- 原始数据：`raw/module/_index.json`、`raw/module/_by_type.json`、`raw/module/{mtype}.json`；字段说明见 `raw/module/README.md`。

## 相关页面

- [[ships]] — 50 艘飞船的属性与槽位
- [[engineering]] — 模块工程改造、实验效果与材料
- [[ship-operations]] — 飞船操作与配装基础
- [[mining]] — 采矿激光、无人机控制器与精炼机
- [[anti-xeno]] — Guardian/AX 武器与功能模块
- [[modules-core]]、[[modules-optional]]、[[modules-weapons]]、[[modules-utility]]

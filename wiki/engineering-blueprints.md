---
tags: [entity, engineering, blueprints, catalog]
type: entity
date: 2026-11-09
---

# 工程改造蓝图全表 (Engineering Blueprints)

## 概述

本页是 EDSY 工程改造蓝图数据的完整整理，覆盖 **90 条蓝图**（常规、Merc、预改造专用及装饰/未实装条目）的 G1-G5 属性修正与材料；2026-12-10 EDSY 快照新增 3 条 Merc 预改造蓝图（`wpn_rpl`、`cpp_he5`、`cpp_he6`，见下方《4.5.0.0 新增 MercGear 预改造蓝图》）。实验效果单独见 [[engineering-experimental]]；工程系统总览见 [[engineering]]。

| 类别 | 数量 | 说明 |
|------|------|------|
| 常规武器蓝图 | 10 | Efficient、Overcharged、Long Range 等；适用武器见每条蓝图 |
| 常规核心内部 | 18 | 发电机、推进器、FSD、能量分配器、传感器 |
| 通用模块蓝图 | 4 | 轻型化、强化、护盾化、反守护者区域抗性 |
| 常规可选内部 | 14 | 护盾生成器、护盾电池、FSD 拦截器、HRP、详细表面扫描仪 |
| 常规功能模块 | 11 | 护盾增强器、弹药容量、扫描仪 |
| 常规装甲板 | 5 | 5 种抗性/重型/轻型化 |
| Merc 蓝图 | 6 | 需要红币（Merc Coins）；仅用于对应的 MercGear 模块 |
| 预改造模块蓝图 | 17 | 预改造模块的 G2-G5 升级路径；MercGear 变体消耗红币（2026-12-10 新增 Rapid Plasma `wpn_rpl`、Heat Efficient C5/C6 `cpp_he5`/`cpp_he6`） |
| 装饰性蓝图 | 4 | Decorative Green/Pink/Red/Yellow；不纳入常规表 |
| 未实装/不完整 | 1 | Exposing Seeker；EDSY 仅有 G1 数据且无材料 |
| **合计** | **90** | EDSY 2026-12-10 快照 `eddb.blueprint` 全量（2026-10-21 为 87 条，新增 3 条） |

## 数据口径

- 数据源：EDSY `eddb.js`。常规蓝图沿用 2026-10-21 快照（抓取于 2026-11-09）；2026-12-19 按线上 `eddb.js`（HTTP `Last-Modified: 2026-12-10`，`version 425009902`）补录新增的 `wpn_rpl`、`cpp_he5`、`cpp_he6` 三条 MercGear 预改造蓝图，其余条目未重抓。
- 表中数值为**高 roll（最大）百分比**，相对模块 stock 基础值；实际改造有随机范围。每一级的低 roll 通常等于上一级的高 roll，G1 低 roll 由 G2 反推（多数为 0）。
- 材料为**每次 roll** 的消耗；从 G1 提升到 G5 通常需要多次 roll，表中不是一次性总消耗。
- `+`/`-` 表示相对 stock 的增益/惩罚；`设为` 表示该属性被直接设定为指定值（伤害类型占比、连发弹数等）；`消除衰减` 表示伤害衰减起点被推到最大值。
- **Power Draw（功耗，MW）** 是模块对发电机 PP 的负载；**Distributor Draw（电容消耗）** 是对配电器 PD 的 WEP 电容消耗。两者是不同属性，不能把武器模块表的 Power Draw 当作 PD 消耗；[[modules-weapons]] 已分列这两项。
- 适用模块取自 EDSY `mtype.blueprints`，但**排除了仅用于预改造/Merc 变体的模块类型**：常规蓝图只列可从 G1 应用的模块，同时适用的预改造变体用“预改造变体另计”附注；预改造专用蓝图标注“仅预改造变体”，Merc 蓝图标注“仅 Merc 模块”。
- **本页优先于旧 `raw/engineering-manifest-*.md` 中的冲突数值**；旧清单保留作历史存档。

> ⚠️ **Multi-Cannon 旧数据差异**：旧 `raw/engineering-manifest-3-weapons.md` 把 Overcharged 写成伤害 +15%→+55%、材料为 Mechanical Scrap 系；EDSY / Inara 当前数据为伤害 +30%→+70%，材料依次为 Nickel → Conductive Components → Electrochemical Arrays → Zinc / Conductive Ceramics / Polymer Capacitors → Zirconium / Conductive Polymers / Modified Embedded Firmware。请以本页为准。

## 武器蓝图（10 条常规）

武器蓝图对所有适用武器共享同一套百分比修正；不同武器的 stock 基础值不同，最终绝对值按 [[modules-weapons]] 的基础值计算。

Multi-Cannon 另有 **红币预改造变体 Rapid Phase**（`wpn_rp`）。它属于预改造模块蓝图，不能对普通 MC 从 G1 应用；详见下方《预改造模块蓝图》。

### Overcharged（过充）

**蓝图 ID**：`wpn_oc` ｜ **适用**：光束激光、爆裂激光、加农炮、破片炮、多管机炮、等离子加速器、脉冲激光；预改造变体另计（AX 多管机炮、守护者等离子炮）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Damage（伤害） | +30% | +40% | +50% | +60% | +70% |
| Distributor Draw（电容消耗） | +15% | +20% | +25% | +30% | +35% |
| Thermal Load（热负荷） | +3% | +6% | +9% | +12% | +15% |
| Ammo Clip Size（弹匣容量） | -3% | -6% | -9% | -12% | -15% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Conductive Components | 1× Nickel、1× Conductive Components、1× Electrochemical Arrays | 1× Zinc、1× Conductive Ceramics、1× Polymer Capacitors | 1× Zirconium、1× Conductive Polymers、1× Modified Embedded Firmware |

### Efficient（高效）

**蓝图 ID**：`wpn_eff` ｜ **适用**：光束激光、爆裂激光、加农炮、破片炮、多管机炮、等离子加速器、脉冲激光

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Power Draw（功耗） | 0% | -12% | -24% | -36% | -48% |
| Damage（伤害） | +8% | +12% | +16% | +20% | +24% |
| Distributor Draw（电容消耗） | 0% | -15% | -25% | -35% | -45% |
| Thermal Load（热负荷） | -37.5% | -42.5% | -47.5% | -52.5% | -60% |
| **材料（每次 roll）** | 1× Sulphur | 1× Sulphur、1× Heat Dispersion Plate | 1× Exceptional Scrambled Emission Data、1× Chromium、1× Heat Exchangers | 1× Irregular Emission Data、1× Selenium、1× Heat Vanes | 1× Unexpected Emission Data、1× Cadmium、1× Proto Heat Radiators |

### High Capacity（高容量）

**蓝图 ID**：`wpn_hc` ｜ **适用**：加农炮、破片炮、地雷、导弹、多管机炮、电磁炮；预改造变体另计（实验性武器、AX 导弹架）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +20% | +30% | +40% | +50% | +60% |
| Power Draw（功耗） | +4% | +8% | +12% | +16% | +20% |
| Ammo Clip Size（弹匣容量） | +36% | +52% | +68% | +84% | +100% |
| Ammo Maximum（最大弹药量） | +36% | +52% | +68% | +84% | +100% |
| Burst Interval（连发间隔） | -2% | -4% | -6% | -8% | -10% |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Mechanical Scrap、1× Vanadium | 1× Mechanical Scrap、1× Vanadium、1× Niobium | 1× Mechanical Equipment、1× High Density Composites、1× Tin | 1× Mechanical Components、1× Proprietary Composites、1× Military Supercapacitors |

### Long Range（长距离）

**蓝图 ID**：`wpn_lr` ｜ **适用**：光束激光、爆裂激光、加农炮、多管机炮、等离子加速器、脉冲激光、电磁炮；预改造变体另计（守护者破片炮、采矿/磨蚀工具）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +10% | +15% | +20% | +25% | +30% |
| Power Draw（功耗） | +3% | +6% | +9% | +12% | +15% |
| Maximum Range（最大射程） | +20% | +40% | +60% | +80% | +100% |
| Damage Falloff Start（伤害衰减起点） | 消除衰减 | 消除衰减 | 消除衰减 | 消除衰减 | 消除衰减 |
| **材料（每次 roll）** | 1× Sulphur | 1× Sulphur、1× Modified Consumer Firmware | 1× Sulphur、1× Modified Consumer Firmware、1× Focus Crystals | 1× Modified Consumer Firmware、1× Focus Crystals、1× Conductive Polymers | 1× Cracked Industrial Firmware、1× Thermic Alloys、1× Biotech Conductors |

### Short Range（短距离）

**蓝图 ID**：`wpn_sr` ｜ **适用**：光束激光、爆裂激光、加农炮、多管机炮、等离子加速器、脉冲激光、电磁炮

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Damage（伤害） | +27% | +39% | +51% | +63% | +75% |
| Thermal Load（热负荷） | 0% | +10% | +20% | +30% | +40% |
| Maximum Range（最大射程） | -10% | -20% | -30% | -40% | -50% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Modified Consumer Firmware | 1× Nickel、1× Modified Consumer Firmware、1× Electrochemical Arrays | 1× Modified Consumer Firmware、1× Electrochemical Arrays、1× Conductive Polymers | 1× Cracked Industrial Firmware、1× Configurable Components、1× Biotech Conductors |

**Multi-Cannon 与 Overcharged 同级伤害对比**：两者相对原装都增加伤害，但 G1-G5 加成分别为 Overcharged +30/+40/+50/+60/+70%，Short Range +27/+39/+51/+63/+75%。因此 Overcharged 仅 G1-G2 加成略高，Short Range 在 G3-G5 略高；这比较的是蓝图伤害百分比，实际命中输出还受距离衰减影响。

### Rapid Fire（速射）

**蓝图 ID**：`wpn_rf` ｜ **适用**：爆裂激光、加农炮、破片炮、地雷、导弹、多管机炮、等离子加速器、脉冲激光；预改造变体另计（守护者高斯炮）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Damage（伤害） | -1% | -2% | -3% | -4% | -5% |
| Distributor Draw（电容消耗） | 0% | -5% | -15% | -25% | -35% |
| Burst Interval（连发间隔） | -8% | -17% | -26% | -35% | -44% |
| Reload Time（装填时间） | -25% | -35% | -45% | -55% | -65% |
| Jitter（散射角） | +0.5° | +0.5° | +0.5° | +0.5° | +0.5° |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Mechanical Scrap、1× Heat Dispersion Plate | 1× Specialised Legacy Firmware、1× Mechanical Equipment、1× Precipitated Alloys | 1× Modified Consumer Firmware、1× Mechanical Components、1× Thermic Alloys | 1× Precipitated Alloys、1× Configurable Components、1× Technetium |

### Sturdy（坚固）

**蓝图 ID**：`wpn_stu` ｜ **适用**：光束激光、爆裂激光、加农炮、破片炮、地雷、导弹、多管机炮、等离子加速器、脉冲激光、电磁炮、鱼雷

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +20% | +40% | +60% | +80% | +100% |
| Integrity（完整度） | +100% | +150% | +200% | +250% | +300% |
| Thermal Load（热负荷） | -10% | -15% | -20% | -25% | -30% |
| Armour Piercing（穿透力） | +20% | +30% | +40% | +50% | +60% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Shield Emitters | 1× Nickel、1× Shield Emitters、1× Tungsten | 1× Zinc、1× Tungsten、1× Molybdenum | 1× High Density Composites、1× Molybdenum、1× Technetium |

### Light Weight（轻型化）

**蓝图 ID**：`wpn_lw` ｜ **适用**：光束激光、爆裂激光、加农炮、破片炮、地雷、导弹、多管机炮、等离子加速器、脉冲激光、电磁炮、鱼雷

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -30% | -45% | -60% | -75% | -90% |
| Integrity（完整度） | -20% | -30% | -40% | -50% | -60% |
| Power Draw（功耗） | 0% | -10% | -20% | -30% | -40% |
| Distributor Draw（电容消耗） | 0% | -20% | -25% | -30% | -35% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Salvaged Alloys、1× Manganese | 1× Salvaged Alloys、1× Manganese、1× Conductive Ceramics | 1× Conductive Components、1× Phase Alloys、1× Proto Light Alloys | 1× Conductive Ceramics、1× Proto Light Alloys、1× Proto Radiolic Alloys |

### Focused（聚焦）

**蓝图 ID**：`wpn_foc` ｜ **适用**：爆裂激光、等离子加速器、脉冲激光

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Thermal Load（热负荷） | +1% | +2% | +3% | +4% | +5% |
| Armour Piercing（穿透力） | +40% | +60% | +80% | +100% | +120% |
| Maximum Range（最大射程） | +36% | +52% | +68% | +84% | +100% |
| Damage Falloff Start（伤害衰减起点） | +36% | +52% | +68% | +84% | +100% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Conductive Components | 1× Iron、1× Chromium、1× Conductive Ceramics | 1× Germanium、1× Focus Crystals、1× Polymer Capacitors | 1× Niobium、1× Refined Focus Crystals、1× Military Supercapacitors |

### Double Shot（双发）

**蓝图 ID**：`wpn_ds` ｜ **适用**：破片炮

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Maximum Range（最大射程） | -2% | -4% | -6% | -8% | -10% |
| Burst Rate of Fire（连发速率） | 设为 6 发/秒 | 设为 8 发/秒 | 设为 10 发/秒 | 设为 12 发/秒 | 设为 14 发/秒 |
| Burst Size（连发弹数） | 设为 2 发 | 设为 2 发 | 设为 2 发 | 设为 2 发 | 设为 2 发 |
| Ammo Clip Size（弹匣容量） | +15% | +20% | +25% | +30% | +35% |
| **材料（每次 roll）** | 1× Carbon | 1× Carbon、1× Mechanical Equipment | 1× Carbon、1× Mechanical Equipment、1× Cracked Industrial Firmware | 1× Vanadium、1× Mechanical Components、1× Security Firmware Patch | 1× High Density Composites、1× Configurable Components、1× Modified Embedded Firmware |

## 核心内部蓝图（18 条常规）

发电机、推进器、FSD、能量分配器与传感器。生命维持没有专属蓝图，使用下方“通用模块蓝图”的轻型化/强化/护盾化。

### Armoured（装甲化）

**蓝图 ID**：`cpp_arm` ｜ **适用**：发电机

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +4% | +8% | +12% | +16% | +20% |
| Integrity（完整度） | +40% | +60% | +80% | +100% | +120% |
| Power Capacity（发电容量） | +4% | +6% | +8% | +10% | +12% |
| Heat Efficiency（热效率） | -4% | -6% | -8% | -10% | -12% |
| **材料（每次 roll）** | 1× Worn Shield Emitters | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Shield Emitters、1× High Density Composites | 1× Vanadium、1× Shielding Sensors、1× Proprietary Composites | 1× Tungsten、1× Compound Shielding、1× Core Dynamics Composites |

### Low Emissions（低排放）

**蓝图 ID**：`cpp_le` ｜ **适用**：发电机

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +4% | +8% | +12% | +16% | +20% |
| Power Capacity（发电容量） | -3% | -6% | -9% | -12% | -15% |
| Heat Efficiency（热效率） | -25% | -35% | -45% | -55% | -65% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Irregular Emission Data | 1× Iron、1× Irregular Emission Data、1× Heat Exchangers | 1× Germanium、1× Unexpected Emission Data、1× Heat Vanes | 1× Niobium、1× Decoded Emission Data、1× Proto Heat Radiators |

### Overcharged（过充）

**蓝图 ID**：`cpp_oc` ｜ **适用**：发电机

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | -5% | -10% | -15% | -20% | -25% |
| Power Capacity（发电容量） | +12% | +19% | +26% | +33% | +40% |
| Heat Efficiency（热效率） | +5% | +10% | +15% | +20% | +25% |
| **材料（每次 roll）** | 1× Sulphur | 1× Heat Conduction Wiring、1× Conductive Components | 1× Heat Conduction Wiring、1× Conductive Components、1× Selenium | 1× Heat Dispersion Plate、1× Conductive Ceramics、1× Cadmium | 1× Conductive Ceramics、1× Chemical Manipulators、1× Tellurium |

### Clean Tuning（清洁调校）

**蓝图 ID**：`ct_ct` ｜ **适用**：推进器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | 0% | -4% | -8% | -12% | -16% |
| Power Draw（功耗） | 0% | +4% | +8% | +12% | +16% |
| Optimal Mass（引擎最优质量） | -2% | -4% | -6% | -8% | -10% |
| Optimal Multiplier（引擎最优系数） | +8% | +13% | +18% | +23% | +28% |
| Thermal Load（引擎热负荷） | -20% | -30% | -40% | -50% | -60% |
| **材料（每次 roll）** | 1× Sulphur | 1× Specialised Legacy Firmware、1× Conductive Components | 1× Specialised Legacy Firmware、1× Conductive Components、1× Unexpected Emission Data | 1× Modified Consumer Firmware、1× Conductive Ceramics、1× Decoded Emission Data | 1× Conductive Ceramics、1× Tin、1× Abnormal Compact Emissions Data |

### Dirty Tuning（肮脏调校）

**蓝图 ID**：`ct_dt` ｜ **适用**：推进器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | -3% | -6% | -9% | -12% | -15% |
| Power Draw（功耗） | +4% | +6% | +8% | +10% | +12% |
| Optimal Mass（引擎最优质量） | -2.5% | -5% | -7.5% | -10% | -12.5% |
| Optimal Multiplier（引擎最优系数） | +12% | +19% | +26% | +33% | +40% |
| Thermal Load（引擎热负荷） | +20% | +30% | +40% | +50% | +60% |
| **材料（每次 roll）** | 1× Specialised Legacy Firmware | 1× Specialised Legacy Firmware、1× Mechanical Equipment | 1× Specialised Legacy Firmware、1× Chromium、1× Mechanical Components | 1× Modified Consumer Firmware、1× Selenium、1× Configurable Components | 1× Cracked Industrial Firmware、1× Cadmium、1× Pharmaceutical Isolators |

### Strengthening（结构强化）

**蓝图 ID**：`ct_str` ｜ **适用**：推进器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +5% | +10% | +15% | +20% | +25% |
| Integrity（完整度） | +30% | +50% | +70% | +90% | +110% |
| Thermal Load（引擎热负荷） | -10% | -20% | -30% | -40% | -50% |
| **材料（每次 roll）** | 1× Carbon | 1× Heat Conduction Wiring、1× Vanadium | 1× Heat Conduction Wiring、1× Vanadium、1× Shielding Sensors | 1× Heat Dispersion Plate、1× High Density Composites、1× Compound Shielding | 1× Heat Exchangers、1× Proprietary Composites、1× Imperial Shielding |

### Increased Range（增加射程）

**蓝图 ID**：`cfsd_ir` ｜ **适用**：FSD、SCO FSD

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +10% | +15% | +20% | +25% | +30% |
| Integrity（完整度） | -3% | -6% | -9% | -12% | -15% |
| Power Draw（功耗） | +3% | +6% | +9% | +12% | +15% |
| Optimised Mass（FSD 最优质量） | +15% | +25% | +35% | +45% | +55% |
| **材料（每次 roll）** | 1× Atypical Disrupted Wake Echoes | 1× Atypical Disrupted Wake Echoes、1× Chemical Processors | 1× Phosphorus、1× Chemical Processors、1× Strange Wake Solutions | 1× Manganese、1× Chemical Distillery、1× Eccentric Hyperspace Trajectories | 1× Arsenic、1× Chemical Manipulators、1× Datamined Wake Exceptions |

### Faster Boot（快速启动）

**蓝图 ID**：`cfsd_fb` ｜ **适用**：FSD、SCO FSD

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | -3% | -6% | -9% | -12% | -15% |
| Boot Time（启动时间） | -20% | -35% | -50% | -65% | -80% |
| Optimised Mass（FSD 最优质量） | +3% | +6% | +9% | +12% | +15% |
| Thermal Load（FSD 热负荷） | +4% | +8% | +12% | +16% | +20% |
| **材料（每次 roll）** | 1× Grid Resistors | 1× Grid Resistors、1× Chromium | 1× Grid Resistors、1× Heat Dispersion Plate、1× Selenium | 1× Hybrid Capacitors、1× Heat Exchangers、1× Cadmium | 1× Electrochemical Arrays、1× Heat Vanes、1× Tellurium |

### Shielded（护盾化）

**蓝图 ID**：`cfsd_sh` ｜ **适用**：FSD、SCO FSD

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +4% | +8% | +12% | +16% | +20% |
| Integrity（完整度） | +25% | +50% | +75% | +100% | +125% |
| Optimised Mass（FSD 最优质量） | +3% | +6% | +9% | +12% | +15% |
| Thermal Load（FSD 热负荷） | -10% | -15% | -20% | -25% | -30% |
| **材料（每次 roll）** | 1× Nickel | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Zinc、1× Shielding Sensors | 1× Vanadium、1× High Density Composites、1× Compound Shielding | 1× Tungsten、1× Proprietary Composites、1× Imperial Shielding |

### Charge Enhanced（充能增强）

**蓝图 ID**：`cpd_ce` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Weapons Capacity（WEP 电容容量） | -1% | -2% | -3% | -4% | -5% |
| Weapons Recharge（WEP 电容充能） | +9% | +18% | +27% | +36% | +45% |
| Engines Capacity（ENG 电容容量） | -1% | -2% | -3% | -4% | -5% |
| Engines Recharge（ENG 电容充能） | +9% | +18% | +27% | +36% | +45% |
| Systems Capacity（SYS 电容容量） | -1% | -2% | -3% | -4% | -5% |
| Systems Recharge（SYS 电容充能） | +9% | +18% | +27% | +36% | +45% |
| **材料（每次 roll）** | 1× Specialised Legacy Firmware | 1× Specialised Legacy Firmware、1× Chemical Processors | 1× Grid Resistors、1× Modified Consumer Firmware、1× Chemical Distillery | 1× Hybrid Capacitors、1× Cracked Industrial Firmware、1× Chemical Manipulators | 1× Cracked Industrial Firmware、1× Chemical Manipulators、1× Exquisite Focus Crystals |

### Engine Focused（引擎聚焦）

**蓝图 ID**：`cpd_ef` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Weapons Capacity（WEP 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Weapons Recharge（WEP 电容充能） | -1% | -2% | -3% | -4% | -5% |
| Engines Capacity（ENG 电容容量） | +20% | +30% | +40% | +50% | +60% |
| Engines Recharge（ENG 电容充能） | +16% | +23% | +30% | +37% | +44% |
| Systems Capacity（SYS 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Systems Recharge（SYS 电容充能） | -3% | -6% | -9% | -12% | -15% |
| **材料（每次 roll）** | 1× Sulphur | 1× Sulphur、1× Conductive Components | 1× Anomalous Bulk Scan Data、1× Chromium、1× Electrochemical Arrays | 1× Unidentified Scan Archives、1× Selenium、1× Polymer Capacitors | 1× Classified Scan Databanks、1× Cadmium、1× Military Supercapacitors |

### High Charge Capacity（高容量充能）

**蓝图 ID**：`cpd_hc` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | +10% | +15% | +20% | +25% | +30% |
| Weapons Capacity（WEP 电容容量） | +10% | +18% | +26% | +34% | +42% |
| Weapons Recharge（WEP 电容充能） | -2% | -6% | -10% | -14% | -18% |
| Engines Capacity（ENG 电容容量） | +10% | +18% | +26% | +34% | +42% |
| Engines Recharge（ENG 电容充能） | -2% | -6% | -10% | -14% | -18% |
| Systems Capacity（SYS 电容容量） | +10% | +18% | +26% | +34% | +42% |
| Systems Recharge（SYS 电容充能） | -2% | -6% | -10% | -14% | -18% |
| **材料（每次 roll）** | 1× Sulphur | 1× Specialised Legacy Firmware、1× Chromium | 1× Specialised Legacy Firmware、1× Chromium、1× High Density Composites | 1× Modified Consumer Firmware、1× Selenium、1× Proprietary Composites | 1× Cracked Industrial Firmware、1× Proprietary Composites、1× Military Supercapacitors |

### Shielded（护盾化）

**蓝图 ID**：`cpd_sh` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | +40% | +80% | +120% | +160% | +200% |
| Mass（质量） | +3% | +6% | +9% | +12% | +15% |
| Power Draw（功耗） | -10% | -15% | -20% | -25% | -30% |
| **材料（每次 roll）** | 1× Worn Shield Emitters | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Shield Emitters、1× High Density Composites | 1× Vanadium、1× Shielding Sensors、1× Proprietary Composites | 1× Tungsten、1× Compound Shielding、1× Core Dynamics Composites |

### System Focused（系统聚焦）

**蓝图 ID**：`cpd_sf` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Weapons Capacity（WEP 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Weapons Recharge（WEP 电容充能） | -3% | -6% | -9% | -12% | -15% |
| Engines Capacity（ENG 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Engines Recharge（ENG 电容充能） | -1% | -2% | -3% | -4% | -5% |
| Systems Capacity（SYS 电容容量） | +20% | +30% | +40% | +50% | +60% |
| Systems Recharge（SYS 电容充能） | +16% | +23% | +30% | +37% | +44% |
| **材料（每次 roll）** | 1× Sulphur | 1× Sulphur、1× Conductive Components | 1× Anomalous Bulk Scan Data、1× Chromium、1× Electrochemical Arrays | 1× Unidentified Scan Archives、1× Selenium、1× Polymer Capacitors | 1× Classified Scan Databanks、1× Cadmium、1× Military Supercapacitors |

### Weapon Focused（武器聚焦）

**蓝图 ID**：`cpd_wf` ｜ **适用**：能量分配器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Weapons Capacity（WEP 电容容量） | +20% | +30% | +40% | +50% | +60% |
| Weapons Recharge（WEP 电容充能） | +16% | +23% | +30% | +37% | +44% |
| Engines Capacity（ENG 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Engines Recharge（ENG 电容充能） | -3% | -6% | -9% | -12% | -15% |
| Systems Capacity（SYS 电容容量） | -3% | -6% | -9% | -12% | -15% |
| Systems Recharge（SYS 电容充能） | -1% | -2% | -3% | -4% | -5% |
| **材料（每次 roll）** | 1× Sulphur | 1× Sulphur、1× Conductive Components | 1× Anomalous Bulk Scan Data、1× Hybrid Capacitors、1× Selenium | 1× Unidentified Scan Archives、1× Electrochemical Arrays、1× Cadmium | 1× Classified Scan Databanks、1× Polymer Capacitors、1× Tellurium |

### Light Weight（轻型化）

**蓝图 ID**：`cs_lw` ｜ **适用**：传感器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -20% | -35% | -50% | -65% | -80% |
| Integrity（完整度） | -10% | -20% | -30% | -40% | -50% |
| Scan Angle（扫描角度） | -5% | -10% | -15% | -20% | -25% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Salvaged Alloys、1× Manganese | 1× Salvaged Alloys、1× Manganese、1× Conductive Ceramics | 1× Conductive Components、1× Phase Alloys、1× Proto Light Alloys | 1× Conductive Ceramics、1× Proto Light Alloys、1× Proto Radiolic Alloys |

### Long Range（长距离）

**蓝图 ID**：`cs_lr` ｜ **适用**：传感器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +20% | +40% | +60% | +80% | +100% |
| Scan Angle（扫描角度） | -10% | -15% | -20% | -25% | -30% |
| Typical Emission（典型信号探测距离） | +15% | +30% | +45% | +60% | +75% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Hybrid Capacitors | 1× Iron、1× Hybrid Capacitors、1× Unexpected Emission Data | 1× Germanium、1× Electrochemical Arrays、1× Decoded Emission Data | 1× Niobium、1× Polymer Capacitors、1× Abnormal Compact Emissions Data |

### Wide Angle（广角）

**蓝图 ID**：`cs_wa` ｜ **适用**：传感器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Power Draw（功耗） | +10% | +20% | +30% | +40% | +50% |
| Scan Angle（扫描角度） | +40% | +80% | +120% | +160% | +200% |
| Typical Emission（典型信号探测距离） | -4% | -8% | -12% | -16% | -20% |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Mechanical Scrap、1× Germanium | 1× Mechanical Scrap、1× Germanium、1× Classified Scan Databanks | 1× Mechanical Equipment、1× Niobium、1× Divergent Scan Data | 1× Mechanical Components、1× Tin、1× Classified Scan Fragment |

## 通用模块蓝图（4 条）

这一组蓝图可跨多个模块类型使用，具体适用模块见每条蓝图的“适用”行。

> **不适用**：多用途无人机控制器（`imlc`，含 Mining / Operations / Rescue / Xeno / Universal / Mk II Mining）与 Repair、Decontamination、Recon、Research 控制器没有任何工程改造选项。上述通用蓝图只适用于 **Collector、Prospector、Fuel Transfer、Hatch Breaker** 四种基础控制器。

### Lightweight（轻型化）

**蓝图 ID**：`misc_lw` ｜ **适用**：箔条发射器、ECM、散热片发射器、击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、点防御炮塔、尾流扫描仪、生命维持、收集无人机控制器、燃料传输无人机控制器、货舱破门无人机控制器、勘探无人机控制器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -45% | -55% | -65% | -75% | -85% |
| Integrity（完整度） | -10% | -20% | -30% | -40% | -50% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Salvaged Alloys、1× Manganese | 1× Salvaged Alloys、1× Manganese、1× Conductive Ceramics | 1× Conductive Components、1× Phase Alloys、1× Proto Light Alloys | 1× Conductive Ceramics、1× Proto Light Alloys、1× Proto Radiolic Alloys |

### Reinforced（强化）

**蓝图 ID**：`misc_rf` ｜ **适用**：箔条发射器、ECM、散热片发射器、击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、点防御炮塔、尾流扫描仪、生命维持、收集无人机控制器、燃料传输无人机控制器、货舱破门无人机控制器、勘探无人机控制器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +30% | +60% | +90% | +120% | +150% |
| Integrity（完整度） | +60% | +120% | +180% | +240% | +300% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Shield Emitters | 1× Nickel、1× Shield Emitters、1× Tungsten | 1× Zinc、1× Tungsten、1× Molybdenum | 1× High Density Composites、1× Molybdenum、1× Technetium |

### Shielded（护盾化）

**蓝图 ID**：`misc_sh` ｜ **适用**：箔条发射器、ECM、散热片发射器、击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、点防御炮塔、尾流扫描仪、生命维持、AFMU、收集无人机控制器、燃料勺、燃料传输无人机控制器、货舱破门无人机控制器、勘探无人机控制器、精炼厂

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | +60% | +120% | +180% | +240% | +300% |
| Power Draw（功耗） | +20% | +40% | +60% | +80% | +100% |
| **材料（每次 roll）** | 1× Worn Shield Emitters | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Shield Emitters、1× High Density Composites | 1× Vanadium、1× Shielding Sensors、1× Proprietary Composites | 1× Tungsten、1× Compound Shielding、1× Core Dynamics Composites |

### Anti-Guardian Zone Resistance（反守护者区域抗性）

**蓝图 ID**：`misc_agzr` ｜ **适用**：守护者模块（高斯炮、等离子炮、破片炮、混合发电机、混合能量分配器、FSD 增幅器、HRP、护盾增强包、MRP）

**效果**：仅提供抗性/特殊效果，无公开的属性数值修正。

| 属性 | G1 |
|------|---|
| **材料（每次 roll）** | 2× Hardened Surface Fragments、1× Caustic Crystal、1× Tactical Core Chip |

## 可选内部蓝图（14 条常规）

护盾生成器、护盾电池、FSD 拦截器、HRP 与详细表面扫描仪。货舱架、燃料勺、MRP 的 Merc/预改造蓝图见后文。

### Enhanced, Low Power（增强低功耗）

**蓝图 ID**：`isg_elp` ｜ **适用**：护盾生成器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -18% | -26% | -34% | -42% | -50% |
| Integrity（完整度） | -5% | -10% | -15% | -20% | -25% |
| Power Draw（功耗） | -20% | -25% | -30% | -35% | -40% |
| Optimal Mass（护盾最优质量） | -2% | -3% | -4% | -5% | -6% |
| Optimal Strength（护盾最优强度） | +3% | +6% | +9% | +12% | +15% |
| **材料（每次 roll）** | 1× Distorted Shield Cycle Recordings | 1× Distorted Shield Cycle Recordings、1× Germanium | 1× Distorted Shield Cycle Recordings、1× Germanium、1× Precipitated Alloys | 1× Inconsistent Shield Soak Analysis、1× Niobium、1× Thermic Alloys | 1× Untypical Shield Scans、1× Tin、1× Military Grade Alloys |

### Kinetic Resistant（动能抗性）

**蓝图 ID**：`isg_kr` ｜ **适用**：护盾生成器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | +20% | +25% | +30% | +35% | +40% |
| Kinetic Resistance（动能抗性） | +10% | +20% | +30% | +40% | +50% |
| Thermal Resistance（热能抗性） | -3% | -6% | -9% | -12% | -15% |
| **材料（每次 roll）** | 1× Distorted Shield Cycle Recordings | 1× Distorted Shield Cycle Recordings、1× Modified Consumer Firmware | 1× Distorted Shield Cycle Recordings、1× Modified Consumer Firmware、1× Selenium | 1× Inconsistent Shield Soak Analysis、1× Focus Crystals、1× Mercury | 1× Untypical Shield Scans、1× Refined Focus Crystals、1× Ruthenium |

### Reinforced（强化）

**蓝图 ID**：`isg_rf` ｜ **适用**：护盾生成器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Optimal Strength（护盾最优强度） | +14% | +20% | +26% | +32% | +38% |
| Broken Regen Rate（破盾恢复速率） | -10% | -10% | -10% | -10% | -10% |
| Distributor Draw（护盾恢复电容消耗） | +4% | +6% | +8% | +10% | +12% |
| Kinetic Resistance（动能抗性） | +4.5% | +7.5% | +10.5% | +13.5% | +16.5% |
| Thermal Resistance（热能抗性） | +4.5% | +7.5% | +10.5% | +13.5% | +16.5% |
| Explosive Resistance（爆炸抗性） | +4.5% | +7.5% | +10.5% | +13.5% | +16.5% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Phosphorus、1× Conductive Components | 1× Phosphorus、1× Conductive Components、1× Mechanical Components | 1× Manganese、1× Conductive Ceramics、1× Configurable Components | 1× Arsenic、1× Conductive Polymers、1× Improvised Components |

### Thermal Resistant（热能抗性）

**蓝图 ID**：`isg_tr` ｜ **适用**：护盾生成器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | +20% | +25% | +30% | +35% | +40% |
| Kinetic Resistance（动能抗性） | -4% | -8% | -12% | -16% | -20% |
| Thermal Resistance（热能抗性） | +10% | +20% | +30% | +40% | +50% |
| **材料（每次 roll）** | 1× Distorted Shield Cycle Recordings | 1× Distorted Shield Cycle Recordings、1× Germanium | 1× Distorted Shield Cycle Recordings、1× Germanium、1× Selenium | 1× Inconsistent Shield Soak Analysis、1× Focus Crystals、1× Mercury | 1× Untypical Shield Scans、1× Refined Focus Crystals、1× Ruthenium |

### Rapid Charge（快速充能）

**蓝图 ID**：`iscb_rc` ｜ **适用**：护盾电池

| 属性 | G1 | G2 | G3 | G4 |
|------|---|---|---|---|
| Boot Time（启动时间） | +10% | +15% | +20% | +25% |
| Spin Up Time（启动时间） | -10% | -20% | -30% | -40% |
| Shield Reinforcement（护盾强化/秒） | +5% | +10% | +15% | +20% |
| Duration（护盾电池持续时间） | -6% | -12% | -18% | -24% |
| **材料（每次 roll）** | 1× Sulphur | 1× Grid Resistors、1× Chromium | 1× Sulphur、1× Hybrid Capacitors、1× Precipitated Alloys | 1× Chromium、1× Electrochemical Arrays、1× Thermic Alloys |

### Specialised（专精）

**蓝图 ID**：`iscb_sp` ｜ **适用**：护盾电池

| 属性 | G1 | G2 | G3 | G4 |
|------|---|---|---|---|
| Integrity（完整度） | -5% | -10% | -15% | -20% |
| Power Draw（功耗） | +10% | +15% | +20% | +25% |
| Boot Time（启动时间） | -8% | -16% | -24% | -32% |
| Shield Reinforcement（护盾强化/秒） | +4% | +6% | +8% | +10% |
| Thermal Load（护盾电池热负荷） | -6% | -12% | -18% | -24% |
| **材料（每次 roll）** | 1× Specialised Legacy Firmware | 1× Specialised Legacy Firmware、1× Conductive Components | 1× Exceptional Scrambled Emission Data、1× Conductive Components、1× Cracked Industrial Firmware | 1× Conductive Components、1× Cracked Industrial Firmware、1× Yttrium |

### Expanded Capture Arc（扩大捕获弧）

**蓝图 ID**：`ifsdi_eca` ｜ **适用**：FSD 拦截器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Power Draw（功耗） | +10% | +20% | +30% | +40% | +50% |
| Range（拦截距离） | -10% | -15% | -20% | -25% | -30% |
| Facing Limit（锁定角度） | +40% | +60% | +80% | +100% | +120% |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Unusual Encrypted Files、1× Mechanical Equipment | 1× Grid Resistors、1× Tagged Encryption Codes、1× Mechanical Components | 1× Mechanical Equipment、1× Strange Wake Solutions、1× Divergent Scan Data | 1× Mechanical Components、1× Eccentric Hyperspace Trajectories、1× Classified Scan Fragment |

### Longer Range（更远距离）

**蓝图 ID**：`ifsdi_lr` ｜ **适用**：FSD 拦截器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +10% | +15% | +20% | +25% | +30% |
| Power Draw（功耗） | +10% | +20% | +30% | +40% | +50% |
| Range（拦截距离） | +20% | +30% | +40% | +50% | +60% |
| Facing Limit（锁定角度） | -10% | -15% | -20% | -25% | -30% |
| **材料（每次 roll）** | 1× Unusual Encrypted Files | 1× Atypical Disrupted Wake Echoes、1× Tagged Encryption Codes | 1× Anomalous Bulk Scan Data、1× Anomalous FSD Telemetry、1× Open Symmetric Keys | 1× Unidentified Scan Archives、1× Strange Wake Solutions、1× Atypical Encryption Archives | 1× Classified Scan Databanks、1× Eccentric Hyperspace Trajectories、1× Adaptive Encryptors Capture |

### Blast Resistant（爆炸抗性）

**蓝图 ID**：`ihrp_br` ｜ **适用**：HRP（船体增强）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Hull Reinforcement（船体强化值） | +3% | +6% | +9% | +12% | +15% |
| Kinetic Resistance（动能抗性） | -2% | -4% | -6% | -8% | -10% |
| Thermal Resistance（热能抗性） | -2% | -4% | -6% | -8% | -10% |
| Explosive Resistance（爆炸抗性） | +12% | +19% | +26% | +33% | +40% |
| **材料（每次 roll）** | 1× Nickel | 1× Carbon、1× Zinc | 1× Salvaged Alloys、1× Vanadium、1× Zirconium | 1× Galvanising Alloys、1× Tungsten、1× Mercury | 1× Phase Alloys、1× Molybdenum、1× Ruthenium |

### Heavy Duty（重型）

**蓝图 ID**：`ihrp_hd` ｜ **适用**：HRP（船体增强）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +8% | +16% | +24% | +32% | +40% |
| Hull Reinforcement（船体强化值） | +24% | +36% | +48% | +60% | +72% |
| Kinetic Resistance（动能抗性） | +3% | +6% | +9% | +12% | +15% |
| Thermal Resistance（热能抗性） | +3% | +6% | +9% | +12% | +15% |
| Explosive Resistance（爆炸抗性） | +3% | +6% | +9% | +12% | +15% |
| **材料（每次 roll）** | 1× Carbon | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Shield Emitters、1× High Density Composites | 1× Vanadium、1× Shielding Sensors、1× Proprietary Composites | 1× Tungsten、1× Compound Shielding、1× Core Dynamics Composites |

### Kinetic Resistant（动能抗性）

**蓝图 ID**：`ihrp_kr` ｜ **适用**：HRP（船体增强）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Hull Reinforcement（船体强化值） | +3% | +6% | +9% | +12% | +15% |
| Kinetic Resistance（动能抗性） | +12% | +19% | +26% | +33% | +40% |
| Thermal Resistance（热能抗性） | -2% | -4% | -6% | -8% | -10% |
| Explosive Resistance（爆炸抗性） | -2% | -4% | -6% | -8% | -10% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Vanadium | 1× Salvaged Alloys、1× Vanadium、1× High Density Composites | 1× Galvanising Alloys、1× Tungsten、1× Proprietary Composites | 1× Phase Alloys、1× Molybdenum、1× Core Dynamics Composites |

### Light Weight（轻型化）

**蓝图 ID**：`ihrp_lw` ｜ **适用**：HRP（船体增强）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -8% | -12% | -16% | -20% | -24% |
| Hull Boost（船体加成） | +8% | +12% | +16% | +20% | +24% |
| Hull Reinforcement（船体强化值） | -4% | -8% | -12% | -16% | -20% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Conductive Components | 1× Iron、1× Conductive Components、1× High Density Composites | 1× Germanium、1× Conductive Ceramics、1× Proprietary Composites | 1× Conductive Ceramics、1× Tin、1× Military Grade Alloys |

### Thermal Resistant（热能抗性）

**蓝图 ID**：`ihrp_tr` ｜ **适用**：HRP（船体增强）

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Hull Reinforcement（船体强化值） | +3% | +6% | +9% | +12% | +15% |
| Kinetic Resistance（动能抗性） | -2% | -4% | -6% | -8% | -10% |
| Thermal Resistance（热能抗性） | +12% | +19% | +26% | +33% | +40% |
| Explosive Resistance（爆炸抗性） | -2% | -4% | -6% | -8% | -10% |
| **材料（每次 roll）** | 1× Heat Conduction Wiring | 1× Nickel、1× Heat Dispersion Plate | 1× Salvaged Alloys、1× Vanadium、1× Heat Exchangers | 1× Galvanising Alloys、1× Tungsten、1× Heat Vanes | 1× Phase Alloys、1× Molybdenum、1× Proto Heat Radiators |

### Expanded Radius（扩大半径）

**蓝图 ID**：`iss_er` ｜ **游戏内名称**：Expanded Probe Scanning Radius（扩大探针扫描半径）｜ **适用**：详细表面扫描仪

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Power Draw（功耗） | +10% | +20% | +30% | +40% | +50% |
| Mass（质量） | +20% | +40% | +60% | +80% | +100% |
| Probe Radius（探针半径） | +10% | +20% | +30% | +40% | +50% |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Mechanical Scrap、1× Germanium | 1× Mechanical Scrap、1× Germanium、1× Phase Alloys | 1× Mechanical Equipment、1× Niobium、1× Proto Light Alloys | 1× Mechanical Components、1× Tin、1× Proto Radiolic Alloys |

## 功能模块蓝图（11 条常规）

护盾增强器、干扰箔/散热片/点防御炮塔的弹药容量，以及击杀令/货单/尾流扫描仪。

### Blast Resistant（爆炸抗性）

**蓝图 ID**：`usb_br` ｜ **适用**：护盾增强器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| Thermal Resistance（热能抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| Explosive Resistance（爆炸抗性） | +7% | +12% | +17% | +22% | +27% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Conductive Components | 1× Iron、1× Conductive Components、1× Focus Crystals | 1× Germanium、1× Untypical Shield Scans、1× Refined Focus Crystals | 1× Niobium、1× Aberrant Shield Pattern Analysis、1× Exquisite Focus Crystals |

### Heavy Duty（重型）

**蓝图 ID**：`usb_hd` ｜ **适用**：护盾增强器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +100% | +150% | +200% | +250% | +300% |
| Integrity（完整度） | +3% | +6% | +9% | +12% | +15% |
| Power Draw（功耗） | +5% | +10% | +15% | +20% | +25% |
| Shield Boost（护盾加成） | +10% | +17% | +24% | +31% | +38% |
| **材料（每次 roll）** | 1× Grid Resistors | 1× Distorted Shield Cycle Recordings、1× Hybrid Capacitors | 1× Distorted Shield Cycle Recordings、1× Hybrid Capacitors、1× Niobium | 1× Inconsistent Shield Soak Analysis、1× Electrochemical Arrays、1× Tin | 1× Untypical Shield Scans、1× Polymer Capacitors、1× Antimony |

### Kinetic Resistant（动能抗性）

**蓝图 ID**：`usb_kr` ｜ **适用**：护盾增强器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | +7% | +12% | +17% | +22% | +27% |
| Thermal Resistance（热能抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| Explosive Resistance（爆炸抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| **材料（每次 roll）** | 1× Iron | 1× Grid Resistors、1× Germanium | 1× Salvaged Alloys、1× Hybrid Capacitors、1× Focus Crystals | 1× Galvanising Alloys、1× Untypical Shield Scans、1× Refined Focus Crystals | 1× Phase Alloys、1× Aberrant Shield Pattern Analysis、1× Exquisite Focus Crystals |

### Resistance Augmented（抗性增强）

**蓝图 ID**：`usb_ra` ｜ **适用**：护盾增强器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | -4% | -6% | -8% | -10% | -12% |
| Power Draw（功耗） | +5% | +10% | +15% | +20% | +25% |
| Kinetic Resistance（动能抗性） | +5% | +8% | +11% | +14% | +17% |
| Thermal Resistance（热能抗性） | +5% | +8% | +11% | +14% | +17% |
| Explosive Resistance（爆炸抗性） | +5% | +8% | +11% | +14% | +17% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Phosphorus、1× Conductive Components | 1× Phosphorus、1× Conductive Components、1× Focus Crystals | 1× Manganese、1× Conductive Ceramics、1× Refined Focus Crystals | 1× Conductive Ceramics、1× Refined Focus Crystals、1× Imperial Shielding |

### Thermal Resistant（热能抗性）

**蓝图 ID**：`usb_tr` ｜ **适用**：护盾增强器

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| Thermal Resistance（热能抗性） | +7% | +12% | +17% | +22% | +27% |
| Explosive Resistance（爆炸抗性） | -1% | -1.75% | -2.5% | -3.25% | -4% |
| **材料（每次 roll）** | 1× Iron | 1× Heat Conduction Wiring、1× Germanium | 1× Heat Conduction Wiring、1× Heat Dispersion Plate、1× Focus Crystals | 1× Heat Dispersion Plate、1× Untypical Shield Scans、1× Refined Focus Crystals | 1× Heat Exchangers、1× Aberrant Shield Pattern Analysis、1× Exquisite Focus Crystals |

### Ammo Capacity（弹药容量）

**蓝图 ID**：`ucl_ammo` ｜ **适用**：箔条发射器

| 属性 | G1 |
|------|---|
| Mass（质量） | +100% |
| Ammo Maximum（最大弹药量） | +50% |
| Reload Time（装填时间） | +10% |
| **材料（每次 roll）** | 1× Mechanical Scrap |

### Ammo Capacity（弹药容量）

**蓝图 ID**：`uhsl_ammo` ｜ **适用**：散热片发射器

| 属性 | G1 |
|------|---|
| Mass（质量） | +100% |
| Ammo Maximum（最大弹药量） | +40% |
| Reload Time（装填时间） | +50% |
| **材料（每次 roll）** | 1× Mechanical Scrap、1× Vanadium、1× Niobium |

### Ammo Capacity（弹药容量）

**蓝图 ID**：`upd_ammo` ｜ **适用**：点防御炮塔

| 属性 | G1 |
|------|---|
| Mass（质量） | +100% |
| Ammo Maximum（最大弹药量） | +50% |
| Reload Time（装填时间） | +10% |
| **材料（每次 roll）** | 1× Mechanical Scrap、1× Vanadium、1× Niobium |

### Fast Scan（快速扫描）

**蓝图 ID**：`scan_fs` ｜ **适用**：击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、尾流扫描仪

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Integrity（完整度） | -10% | -20% | -30% | -40% | -50% |
| Scanner Range（扫描距离） | -5% | -10% | -15% | -20% | -25% |
| Scan Time（扫描时间） | -20% | -35% | -50% | -65% | -80% |
| **材料（每次 roll）** | 1× Phosphorus | 1× Phosphorus、1× Flawed Focus Crystals | 1× Phosphorus、1× Flawed Focus Crystals、1× Open Symmetric Keys | 1× Manganese、1× Focus Crystals、1× Atypical Encryption Archives | 1× Arsenic、1× Refined Focus Crystals、1× Adaptive Encryptors Capture |

### Long Range（长距离）

**蓝图 ID**：`scan_lr` ｜ **适用**：击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、尾流扫描仪

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Power Draw（功耗） | +10% | +20% | +30% | +40% | +50% |
| Scanner Range（扫描距离） | +24% | +48% | +72% | +96% | +120% |
| Max Angle（最大角度） | -10% | -15% | -20% | -25% | -30% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Hybrid Capacitors | 1× Iron、1× Hybrid Capacitors、1× Unexpected Emission Data | 1× Germanium、1× Electrochemical Arrays、1× Decoded Emission Data | 1× Niobium、1× Polymer Capacitors、1× Abnormal Compact Emissions Data |

### Wide Angle（广角）

**蓝图 ID**：`scan_wa` ｜ **适用**：击杀令扫描仪（KWS，4.5.0.0 已移除，历史 EDSY 数据）、货单扫描仪、尾流扫描仪

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +20% | +40% | +60% | +80% | +100% |
| Max Angle（最大角度） | +40% | +80% | +120% | +160% | +200% |
| Scan Time（扫描时间） | +10% | +20% | +30% | +40% | +50% |
| **材料（每次 roll）** | 1× Mechanical Scrap | 1× Mechanical Scrap、1× Germanium | 1× Mechanical Scrap、1× Germanium、1× Classified Scan Databanks | 1× Mechanical Equipment、1× Niobium、1× Divergent Scan Data | 1× Mechanical Components、1× Tin、1× Classified Scan Fragment |

## 装甲板蓝图（5 条常规）

### Blast Resistant（爆炸抗性）

**蓝图 ID**：`cbh_br` ｜ **适用**：装甲板

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | -4% | -6% | -8% | -10% | -12% |
| Thermal Resistance（热能抗性） | -4% | -6% | -8% | -10% | -12% |
| Explosive Resistance（爆炸抗性） | +12% | +19% | +26% | +33% | +40% |
| **材料（每次 roll）** | 1× Nickel | 1× Carbon、1× Zinc | 1× Salvaged Alloys、1× Vanadium、1× Zirconium | 1× Galvanising Alloys、1× Tungsten、1× Mercury | 1× Phase Alloys、1× Molybdenum、1× Ruthenium |

### Heavy Duty（重型）

**蓝图 ID**：`cbh_hd` ｜ **适用**：装甲板

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | +10% | +15% | +20% | +25% | +30% |
| Hull Boost（船体加成） | +12% | +17% | +22% | +27% | +32% |
| Kinetic Resistance（动能抗性） | +1% | +2% | +3% | +4% | +5% |
| Thermal Resistance（热能抗性） | +1% | +2% | +3% | +4% | +5% |
| Explosive Resistance（爆炸抗性） | +1% | +2% | +3% | +4% | +5% |
| **材料（每次 roll）** | 1× Carbon | 1× Carbon、1× Shield Emitters | 1× Carbon、1× Shield Emitters、1× High Density Composites | 1× Vanadium、1× Shielding Sensors、1× Proprietary Composites | 1× Tungsten、1× Compound Shielding、1× Core Dynamics Composites |

### Kinetic Resistant（动能抗性）

**蓝图 ID**：`cbh_kr` ｜ **适用**：装甲板

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | +12% | +19% | +26% | +33% | +40% |
| Thermal Resistance（热能抗性） | -4% | -6% | -8% | -10% | -12% |
| Explosive Resistance（爆炸抗性） | -4% | -6% | -8% | -10% | -12% |
| **材料（每次 roll）** | 1× Nickel | 1× Nickel、1× Vanadium | 1× Salvaged Alloys、1× Vanadium、1× High Density Composites | 1× Galvanising Alloys、1× Tungsten、1× Proprietary Composites | 1× Phase Alloys、1× Molybdenum、1× Core Dynamics Composites |

### Light Weight（轻型化）

**蓝图 ID**：`cbh_lw` ｜ **适用**：装甲板

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Mass（质量） | -15% | -25% | -35% | -45% | -55% |
| Hull Boost（船体加成） | -1% | -2% | -3% | -4% | -5% |
| Kinetic Resistance（动能抗性） | +3% | +6% | +9% | +12% | +15% |
| Thermal Resistance（热能抗性） | +3% | +6% | +9% | +12% | +15% |
| Explosive Resistance（爆炸抗性） | +3% | +6% | +9% | +12% | +15% |
| **材料（每次 roll）** | 1× Iron | 1× Iron、1× Conductive Components | 1× Iron、1× Conductive Components、1× High Density Composites | 1× Germanium、1× Conductive Ceramics、1× Proprietary Composites | 1× Conductive Ceramics、1× Tin、1× Military Grade Alloys |

### Thermal Resistant（热能抗性）

**蓝图 ID**：`cbh_tr` ｜ **适用**：装甲板

| 属性 | G1 | G2 | G3 | G4 | G5 |
|------|---|---|---|---|---|
| Kinetic Resistance（动能抗性） | -4% | -6% | -8% | -10% | -12% |
| Thermal Resistance（热能抗性） | +12% | +19% | +26% | +33% | +40% |
| Explosive Resistance（爆炸抗性） | -4% | -6% | -8% | -10% | -12% |
| **材料（每次 roll）** | 1× Heat Conduction Wiring | 1× Nickel、1× Heat Dispersion Plate | 1× Salvaged Alloys、1× Vanadium、1× Heat Exchangers | 1× Galvanising Alloys、1× Tungsten、1× Heat Vanes | 1× Phase Alloys、1× Molybdenum、1× Proto Heat Radiators |

## Merc 与预改造装备（满级实际属性）

> 本节只列**满级实际属性**，不再列 G1–G5 逐级百分比表。来源：[EDSY `eddb.js`](https://edsy.org/eddb.js)（HTTP Last-Modified 2026-12-10；2026-12-19 补录 4.5.0.0 新增的 Rapid Plasma 与 Heat Efficient 5A/6A 三行），红币单价来自 Almanac-Core / Inara（2026-11；4.5.0.0 新增两件待核实）。满级实际值 = 普通版 stock 基础值 × (1 + EDSY G5 高 roll %)；`连发速率` / `连发弹数` / `弹丸数` / `抖动` / 占比类为**固定值**（直接取 EDSY 值，不是百分比），以游戏内工程师界面为准。无对应 stock 的条目只列 EDSY 百分比。

> ⚠️ EDSY 百分比是**相对 stock 的累计值**，不是逐级叠加；G5 已包含 G1–G4 的修正，不要重复乘 G1。游戏内实际 roll 可能低于高 roll 值，以工程师界面为准。

| 装备 | 满级实际属性（stock → G5） | 模组价 / 魔改总消耗 | 备注 |
|------|----------------------------|---------------------|------|
| Heavy Duty MRP (5D) | 质量 16→32.0; 完整度 350→437.5; 模块防护 60→75.0 | 450 红币 / 190 | 仅 Merc MRP |
| Balanced PD (5A) | 质量 20→22.0; 完整度 106→100.7; 功耗 0.74→0.666; WEP容量 41→49.6; WEP充能 4.3→5.289; ENG容量 29→35.1; ENG充能 2.5→3.075; SYS容量 29→35.1; SYS充能 2.5→3.075 | 500 红币 / 225 | 仅 Merc PD |
| Support Focused PD (3D/3A/4D/4A/6A) | WEP容量 18→13.5; WEP充能 2.1→1.68; ENG容量 14→20.3; ENG充能 1→1.45; SYS容量 14→20.3; SYS充能 1→1.4 | 300–550 红币 / 140 | 各规格基础值不同，表以 3D 为例 |
| Scoop Rate Enhanced（油勺） | 汲取速率 +50%; 功耗 +15% | —（普通油勺可直接改造） / 350 | 按 G1 买入计 340；无独立模块 |
| Extended Cargo Rack (6E) | 货舱容量 64→88.0 | 550 红币 / 250 (G2–G4) | 游戏内上限 G4，+37.5% |
| Long Range DSS | 探针半径 20→40.0 | 350 红币 / 165 | 仅 Merc DSS；EDSY 数组末位 +1 为笔误，按 +100% |
| Far-Reaching Abrasion Blaster | 完整度 40→20.0; 功耗 0.34→0.17; 电容消耗 2→1; 热负荷 2→1; 射程 1000→5,000; 衰减起点 1000→5,000 | 400 红币 / 165 | 采矿工具 |
| High-Yield Enzyme Missile Rack | 质量 4→6.4; 功耗 1.2→1.44; 伤害 5→5; 弹匣 8→16.0; 备弹 64→76.8 | 850 红币 / 370 | — |
| Double Screaming Fragment Cannon (1E) | 质量 2→3.2; 功耗 0.59→0.708; 射程 2000→1,850; 连发速率 18; 连发弹数 2; 弹匣 3→7.998; 备弹 180→302.0 | 800 红币 / 415 | 连发速率/弹数为固定值 |
| Long Range Mining Laser | 完整度 40→20.0; 功耗 0.5→0.25; 伤害 2→1.9; 电容消耗 1.5→0.75; 热负荷 2→0.34; 射程 500→2,500; 衰减起点 300→2,500 | 450 红币 / 190 | — |
| Rapid Phase Multi-Cannon | 射程 4000→2,000; 连发间隔 0.14→0.09996; 弹匣 100→400.0; 备弹 2100→6,401; 弹丸数 2; 抖动 3; 衰减起点 2000→1,800 | 850 红币 / 370 | 弹丸数/抖动为固定值 |
| Enduring Feedback Rail Gun | 质量 4→7.6; 功耗 1.63→2.2005; 伤害 41.5→36.5; 连发间隔 0.83→0.01743; 热负荷 20→20.0; 射程 3000→6,000; 衰减起点 1000→6,000; 备弹 80→160.0; 装填 1→1.25 | 950 红币 / 415 | 内置 Feedback Cascade |
| Drag Seeker Missile Rack | 质量 4→10.0; 功耗 1.2→1.5; 电容消耗 0.24→0.34008; 连发间隔 3→2.4; 弹匣 6→18.0; 备弹 18→54.0 | 800 红币 / 330 | — |
| Lightweight Thermal Seeker | 质量 4→0.4; 完整度 51→20.4; 功耗 1.2→0.96; 电容消耗 0.24→0.144; 连发间隔 3→2.7; 弹匣 6→12.0; 备弹 18→36.0 | 800 红币 / 330 | — |
| Lockdown Seeker Missile Rack | 质量 4→8.8; 完整度 51→102.0; 功耗 1.2→1.56; 伤害 40→54.0; 热负荷 3.6→3.24; 穿透 60→84.0; 连发间隔 3→2.7; 弹匣 6→12.0; 备弹 18→36.0 | 800 红币 / 330 | 3A 规格基础值更高 |
| Overloaded Beam Laser | 质量 16→48.0; 功耗 2.61→3.915; 伤害 41.4→82.8; 电容消耗 8.19→16.4; 热负荷 9.93→17.0 | 950 红币 / 415 | — |
| Regenerative Burst Laser | 功耗 1.04→1.248; 伤害 2.45→3.43; 电容消耗 0.49→0.7595; 射程 3000→6,000; 连发间隔 0.56→0.42; 衰减起点 500→4,800 | 750 红币 / 330 | — |
| Force Impact Cannon | 质量 +100%; 功耗 +60%; 伤害 −35%; 电容消耗 +40%; 连发间隔 +52.9%; 弹匣 +50%; 备弹 +60%; 动能占比 50% / 爆炸占比 50% | 850 红币 / 370 | 无对应普通武器 stock；仅列 EDSY 百分比 |
| Exposing Missiles | 质量 8→10.8; 功耗 1.62→1.8225; 伤害 40→38.4; 热负荷 3.6→7.344; 连发间隔 3→2.895; 弹匣 6→6.9996; 备弹 36→38.0; 装填 12→11.4 | 800 红币 / 330* | 仅 G1 数据，G2–G5 待核实 |
| Plasma Conversion（光束激光） | 功耗 +40%; 伤害 −11%; 热能占比 84.5% / 绝对伤害占比 15.5% | —（普通激光可直接改造） / 350 | 按 G1 买入计 340；占比为固定值 |
| Expanded Cargo Rack（扩容货舱） | 货舱容量 +35% | — / — | CG/科技 broker 预改，非 Merc |
| Rapid Plasma Accelerator (3B PA) | 伤害 83.40→66.72; 热负荷 21.75→22.40; 弹速 875→1,388.9 m/s; 连发间隔 3.450→2.760 s（射速 0.290→0.362/s）; 装填 6.0→4.8 s | 待核实 / 待核实 | 4.5.0.0 新增 MercGear；蓝图 `wpn_rpl`、EDSY 预改预设 `833200`；G5：伤害 −20%、热负荷 +3%、弹速 +58.73%、连发间隔 −20%、装填 −20%；DPS 24.17（不变）；EDSY TODO `merccoin 0,?` |
| Heat Efficient Powerplant（5A，Super Low Emissions） | 质量 10.00→8.00; 完整度 106→86.07; 功率 20.40→18.10; 废热系数 0.40→0.10 | 待核实 / 194 | 4.5.0.0 新增 MercGear；蓝图 `cpp_he5`（Heat Efficient C5）、EDSY 预改预设 `415102`（5A）；G5：质量 −20%、完整度 −18.8%、功率 −11.28%、废热系数 −75% |
| Heat Efficient Powerplant（6A，Super Low Emissions） | 质量 20.00→16.00; 完整度 124→100.69; 功率 25.20→22.36; 废热系数 0.40→0.10 | 待核实 / 194 | 4.5.0.0 新增 MercGear；蓝图 `cpp_he6`（Heat Efficient C6）、EDSY 预改预设 `416102`（6A）；百分比修正同 5A |

> 价格口径：`模组价` 为 Outfitting 购买 MercGear 变体的红币价；`魔改总消耗` 为 G2–G5 红币总额（每级 g 次 roll，Σ g × 单价）。见 [[engineering#MercGear — Merc Coins 改造项目]] 的价格表。

### 4.5.0.0 新增 MercGear 预改造蓝图（EDSY 2026-12-10）

> EDSY `eddb.blueprint` 于 2026-12-10 快照新增的 3 条 Merc 预改造蓝图（对应 4.5.0.0 两件 Merc Gear 模块）；G1 为模块自带等级（`mats[0]` 为空对象），G2–G5 逐级消耗如下，材料为每次 roll、百分比为高 roll。红币单价取自 EDSY 行尾 `TODO: merccoin` 注释；Almanac-Core 尚未收录这两件，**模组价格与 `wpn_rpl` 的 G2+ 单价待核实**。

| 蓝图 ID | 名称 | 适用（预改预设） | G1–G5 修正（高 roll） | 材料（每次 roll，G2 / G3 / G4 / G5） | EDSY merccoin |
|---------|------|------------------|------------------------|----------------------------------------|---------------|
| `wpn_rpl` | Rapid Plasma | 3B 固定 Plasma Accelerator（`833200`） | 伤害 −5/−6.67/−10/−15/−20%；热负荷 +1/+1/+1.34/+2/+3%；弹速 +10.2/+14.07/+22.7/+38.54/+58.73%；连发间隔 −5/−6.67/−10/−15/−20%；装填 −5/−6.67/−10/−15/−20% | G2：1× Mechanical Scrap、1× Vanadium、1× Conductive Components；G3：1× Mechanical Scrap、1× Vanadium、1× Electrochemical Arrays；G4：1× Mechanical Equipment、1× High Density Composites、1× Tin、1× Polymer Capacitors；G5：1× Mechanical Components、1× Proprietary Composites、1× Modified Embedded Firmware、1× Military Supercapacitors | `0,?`（G1 为 0，G2 起未知） |
| `cpp_he5` | Heat Efficient (C5) | 5A Power Plant（`415102`） | 质量 −5/−6.67/−10/−15.04/−20%；完整度 −6.25/−6.25/−8.33/−12.5/−18.8%；功率 −3.75/−3.75/−5/−7.5/−11.28%；废热系数 −18.75/−25/−37.5/−56.39/−75% | G2：1× Sulphur、1× Iron、1× Conductive Components；G3：1× Iron、1× Conductive Components、1× Heat Exchangers；G4：1× Conductive Components、1× Heat Exchangers、1× Conductive Ceramics、1× Heat Vanes；G5：1× Decoded Emission Data、1× Chemical Manipulators、1× Proto Heat Radiators、1× Exquisite Focus Crystals | `0,5,8,15,20` |
| `cpp_he6` | Heat Efficient (C6) | 6A Power Plant（`416102`） | 同 `cpp_he5` | 同 `cpp_he5` | `0,5,8,15,20` |

> `cpp_he5` / `cpp_he6` 的 EDSY merccoin 注释为 `0,5,8,15,20`（G1 0、G2 5、G3 8、G4 15、G5 20 红币/roll），按每级 g 次 roll 计算 G2–G5 魔改总消耗 = 2×5 + 3×8 + 4×15 + 5×20 = **194** 红币。

> EDSY `eddb.js` 将 `shotspd` 按普通百分比字段处理（`getBlueprintGradeRollAttrModifier` 对无 `modset`/`modadd`/`modmod` 标记的属性按 ÷100 倍率应用），故 `wpn_rpl` G5 +58.73% 换算为 875→1,388.9 m/s；若游戏内该字段显示为固定值，以游戏内为准。

## 装饰性与未实装条目

| ID | 名称 | 状态 | 说明 |
|----|------|------|------|
| `dec_g` | Decorative Green | 装饰性 | 仅改变武器颜色/装饰，伤害 -99%，无材料 |
| `dec_p` | Decorative Pink | 装饰性 | 同上 |
| `dec_r` | Decorative Red | 装饰性 | 同上 |
| `dec_y` | Decorative Yellow | 装饰性 | 同上 |
| `wpn_exp` | Exposing Seeker | 数据不完整 | EDSY 仅有 G1 数值且材料为空；商店可购买 **Exposing Missiles**（模组 800 + 魔改 330* = **1130*** 红币；魔改值仅见 Almanac 快照），逐级属性数值仍缺 |

## 与旧清单的差异

| 项目 | 旧 `raw/engineering-manifest-3-weapons.md` | EDSY 2026-10-21 |
|------|------------------------------------------|-------------------|
| Multi-Cannon 可用蓝图 | 只列 Overcharged / High Capacity / Long Range / Short Range | 8 条常规：Efficient、High Capacity、Lightweight、Long Range、Overcharged、Rapid Fire、Short Range、Sturdy；预改造 Rapid Phase 为 `wpn_rp`。Merc 蓝图 Plasma Conversion 仅限激光，不适用于 MC |
| MC Overcharged G5 伤害 | +55% | **+70%** |
| MC Overcharged G5 材料 | Mechanical Components、Modified Consumer Firmware、Biotech Conductors | **Zirconium、Conductive Polymers、Modified Embedded Firmware** |
| MC Efficient | 未列 | **有**：伤害 +8%→+24%，功耗/电容/热负荷大幅下降 |
| 其它武器 | 多为方向性描述 | 每条蓝图 G1-G5 完整数值与材料 |

## 数据缺口与注意事项

- `iss_lrd`（Merc Long Range DSS 预改造）G5 的 `proberad` 在 EDSY 原始数据中为 `1`（G4 为 `75.2`），按 Inara 蓝图 205 修正为 **+100%**（最终探针半径 40）；该蓝图仅适用于 Merc 模块。
- `icr_xcr`（Extended Cargo Rack）游戏内上限为 **G4**，G4 的 +34.4% 等同旧 G5。Inara 现值（2026-11-14）为 G2 15 / G3 20 / G4 40，G2–G4 总消耗 **250**；Almanac 2026-08 快照与 EDSY 仍保留旧版 G2–G5（5 / 10 / 15 / 30）和 G5 行，使用旧值会把总消耗低估为 100。以游戏内界面为准。
- `wpn_exp`（Exposing Seeker）EDSY 仅有 G1 数值；商店中的 Exposing Missiles 为 800 红币，G2–G5 魔改总消耗 330 仅见于 Almanac 2026-08 快照（当时取自 Inara）；Inara 现页显示“WORK IN PROGRESS”与占位值，逐级属性与红币单价待核实。
- `wpn_lrml`（Long Range Mining Laser 预改造）的热负荷数值与 Inara/Fandom 记录不一致（EDSY G5 为 -83%，Inara 为 -49%）；本页照录 EDSY，实际以游戏内为准。
- `misc_agzr`（反守护者区域抗性）为 G1 一次性应用；EDSY 的 3 个材料对象已合并为单次消耗。
- `wpn_fi`（Force Impact）在 EDSY 中材料全为空，保留数值但不保证可改造；红币成本 850 + 370 = 1220 来自 Inara/Almanac，材料消耗未知。
- 红币逐级单价主要来自 Almanac-Core `blueprint-merc-coin-costs.jsonc`（转自 Inara）；Extended Cargo Rack 按 Inara 2026-11 现值更新。总消耗按每级 g 次 roll 计算。与游戏内界面冲突时，以游戏内为准。
- EDSY 2026-12-10 快照新增 3 条 MercGear 预改造蓝图：`wpn_rpl`（Rapid Plasma，3B PA 预改 `833200`）、`cpp_he5` / `cpp_he6`（Heat Efficient C5/C6，5A/6A 发电机预改 `415102` / `416102`）。红币单价在 EDSY 仅为 TODO 注释：`wpn_rpl` 为 `0,?`（G2 起未知）；`cpp_he5` / `cpp_he6` 为 `0,5,8,15,20`（G2–G5 每次 roll 5/8/15/20，总消耗 **194**）。**Almanac-Core `pre-engineered.jsonc` 与 `blueprint-merc-coin-costs.jsonc`（2026-12-19 核对）尚未收录这两件，模组购买价与 Rapid Plasma 的 G2–G5 红币价待核实**，不要用估算值。
- 预改造/Merc 分类依据 Operations 4.4.0.0 官方说明与 wiki MercGear 段；EDSY 本身不标注蓝图类型。

## 相关页面

- [[engineering]] — 工程改造总览、工程师解锁、材料采集
- [[engineering-experimental]] — 86 条实验效果完整表
- [[modules-weapons]] — 武器 stock 基础数值
- [[modules-core]]、[[modules-optional]]、[[modules-utility]] — 模块 stock 基础数值
- [[materials]] — 材料目录与来源

## 来源

- EDSY `eddb.js` — https://edsy.org/eddb.js（常规蓝图 HTTP Last-Modified 2026-10-21；2026-12-10 快照新增 `wpn_rpl`、`cpp_he5`、`cpp_he6`，2026-12-19 核对）
- `raw/engineering/edsy-engineering.json` — 本页的机器可读原始提取（2026-11-21 快照、87 条；2026-12-10 新增 3 条仅见线上 EDSY，尚未写入 raw）
- Almanac-Core `data/ships/pre-engineered.jsonc`、`blueprint-merc-coin-costs.jsonc` — https://github.com/Elite-Dangerous-Almanac/Almanac-Core （MercGear 商店价、逐级红币成本；本地数据 2026-11 快照；2026-12-19 核对尚未收录 4.5.0.0 两件）
- `raw/engineering-manifest-{1-5}.md` — 旧版清单（保留作历史存档，冲突时以本页为准）
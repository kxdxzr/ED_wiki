---
tags: [entity, engineering, experimental, catalog]
type: entity
date: 2026-11-09
---

# 工程改造实验效果全表 (Experimental Effects)

## 概述

本页整理 EDSY `eddb.expeffect` 的全部 **86 条实验效果**，按适用模块分组。实验效果安装在蓝图改造之上，每个模块只能选择一个；材料为**固定一次性消耗**（不是逐级材料）。蓝图与 G1-G5 数值见 [[engineering-blueprints]]。

## 数据口径

- 数据源：EDSY `eddb.js`，HTTP `Last-Modified: 2026-10-21`（抓取于 2026-11-09）。
- 属性修正为相对 stock 的百分比；`设为` 表示直接设定伤害类型占比等绝对值。
- 材料为安装实验效果的一次性消耗，不随蓝图等级变化。
- 适用模块取自 EDSY `mtype.expeffects`；武器组列出具体武器类型，其余组由分组标题限定。若某组合只适用于预改造变体，会在适用列注明。
- 与游戏内工程师界面冲突时，以游戏内为准。

## 武器实验效果（40 条）

每条武器同一时间只能安装一个实验效果。效果中的 `设为` 表示伤害类型占比被直接设定。

| 实验效果 | 效果 | 属性修正 | 材料 | 适用武器 |
|----------|------|----------|------|----------|
| Auto Loader（自动装填） | 射击时自动装填，无需手动换弹 | — | 4× Mechanical Equipment、3× Mechanical Components、3× High Density Composites | 加农炮、多管炮；AX 多管炮为预改造变体 |
| Concordant Sequence（协同序列） | 提升友军护盾恢复；热负荷 +50% | Thermal Load（热负荷） +50% | 5× Focus Crystals、3× Modified Embedded Firmware、1× Zirconium | 光束激光、爆裂激光、脉冲激光 |
| Corrosive Shell（腐蚀弹） | 降低目标船体硬度，使目标受到的所有伤害提高；弹药上限 -20% | Ammo Maximum（最大弹药量） -20% | 5× Chemical Storage Units、4× Precipitated Alloys、3× Arsenic | 破片炮、多管炮 |
| Dazzle Shell（眩目弹） | 降低目标传感器灵敏度 | — | 5× Mechanical Scrap、4× Manganese、5× Hybrid Capacitors | 破片炮、等离子加速器 |
| Dispersal Field（扩散场） | 降低目标万向/炮塔跟踪能力 | — | 5× Conductive Components、5× Hybrid Capacitors、5× Irregular Emission Data、5× Worn Shield Emitters | 加农炮、等离子加速器 |
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Mechanical Scrap、5× Compact Composites、3× Vanadium | 全部常规武器 |
| Drag Munitions（拖拽弹药） | 降低目标速度 | — | 5× Carbon、5× Grid Resistors、2× Molybdenum | 破片炮、导弹 |
| Emissive Munitions（发光弹药） | 大幅提高目标信号特征；热负荷 +100% | Thermal Load（热负荷） +100% | 4× Mechanical Equipment、3× Unexpected Emission Data、3× Heat Exchangers、3× Manganese | 地雷、导弹、多管炮、脉冲激光 |
| Feedback Cascade（反馈级联） | 干扰目标护盾电池 | Damage（伤害） -20%；Thermal Load（热负荷） -40% | 5× Open Symmetric Keys、5× Shield Emitters、5× Filament Composites | 磁轨炮 |
| Flow Control（流量控制） | 功耗 -10% | Power Draw（功耗） -10% | 5× Mechanical Scrap、3× Hybrid Capacitors、1× Modified Embedded Firmware | 全部常规武器 |
| Force Shell（力场弹） | 将目标推离航线；弹速 -16.7% | Shot Speed（弹速） -16.67% | 5× Mechanical Scrap、5× Zinc、3× Phase Alloys、3× Heat Conduction Wiring | 加农炮 |
| FSD Interrupt（FSD 中断） | 目标 FSD 重启；伤害 -30%、连发间隔 +50% | Damage（伤害） -30%；Burst Interval（连发间隔） +50% | 3× Strange Wake Solutions、5× Anomalous FSD Telemetry、5× Mechanical Equipment、3× Configurable Components | 导弹 |
| High Yield Shell（高爆弹） | 增加目标模块伤害；伤害 -35%、连发间隔 +11.1%、动能/爆炸伤害占比各 50% | Damage（伤害） -35%；Burst Interval（连发间隔） +11.11%；Kinetic Damage（动能伤害占比） 设为 50%；Explosive Damage（爆炸伤害占比） 设为 50% | 5× Mechanical Scrap、3× Proto Light Alloys、3× Chemical Manipulators、5× Nickel | 加农炮 |
| Incendiary Rounds（燃烧弹） | 部分伤害转为热能；连发间隔 +5.3%、热负荷 +200%、动能占比 10%、热能占比 90% | Burst Interval（连发间隔） +5.26%；Thermal Load（热负荷） +200%；Kinetic Damage（动能伤害占比） 设为 10%；Thermal Damage（热能伤害占比） 设为 90% | 5× Heat Conduction Wiring、5× Phosphorus、5× Sulphur、3× Phase Alloys | 破片炮、多管炮；采矿/磨蚀工具为预改造变体 |
| Inertial Impact（惯性冲击） | 伤害 +50%、动能/热能占比各 50%、散射 +3° | Damage（伤害） +50%；Kinetic Damage（动能伤害占比） 设为 50%；Thermal Damage（热能伤害占比） 设为 50%；Jitter（散射角） +3° | 5× Flawed Focus Crystals、5× Distorted Shield Cycle Recordings、5× Atypical Disrupted Wake Echoes | 爆裂激光 |
| Ion Disruption（离子干扰） | 目标推进器重启 | — | 5× Sulphur、5× Phosphorus、3× Chemical Distillery、3× Electrochemical Arrays | 地雷 |
| Mass Lock Munition（质量锁定弹药） | 抑制目标 FSD | — | 5× Mechanical Equipment、3× High Density Composites、3× Aberrant Shield Pattern Analysis | 鱼雷 |
| Multi-Servos（多伺服） | 功耗 +5%、连发间隔 -2.9% | Power Draw（功耗） +5%；Burst Interval（连发间隔） -2.91% | 5× Mechanical Scrap、4× Focus Crystals、2× Conductive Polymers、2× Configurable Components | 爆裂激光、加农炮、破片炮、导弹、多管炮、等离子加速器、脉冲激光、磁轨炮 |
| Overload Munitions（过载弹药） | 热能/爆炸伤害占比各 50% | Thermal Damage（热能伤害占比） 设为 50%；Explosive Damage（爆炸伤害占比） 设为 50% | 5× Filament Composites、4× Tagged Encryption Codes、2× Aberrant Shield Pattern Analysis、3× Germanium | 地雷、导弹 |
| Oversized（超大化） | 功耗 +5%、伤害 +3% | Power Draw（功耗） +5%；Damage（伤害） +3% | 5× Mechanical Scrap、3× Mechanical Components、1× Ruthenium | 全部常规武器 |
| Penetrator Munitions（穿透弹药） | 增加目标模块伤害 | — | 5× Galvanising Alloys、3× Electrochemical Arrays、3× Zirconium | 导弹 |
| Penetrator Payload（穿透弹头） | 增加目标模块伤害 | — | 3× Mechanical Components、3× Tungsten、5× Anomalous Bulk Scan Data、3× Selenium | 鱼雷 |
| Phasing Sequence（相位序列） | 10% 伤害穿透护盾；伤害 -10% | Damage（伤害） -10% | 5× Focus Crystals、3× Aberrant Shield Pattern Analysis、3× Niobium、3× Configurable Components | 爆裂激光、多管炮、等离子加速器、脉冲激光 |
| Plasma Slug（等离子弹） | 用飞船燃料装填；伤害 -10%、弹药上限 -100% | Damage（伤害） -10%；Ammo Maximum（最大弹药量） -100% | 3× Heat Exchangers、2× Modified Embedded Firmware、2× Refined Focus Crystals、4× Mercury | 等离子加速器 |
| Plasma Slug（等离子弹） | 用飞船燃料装填；伤害 -10%、热负荷 -40%、弹药上限 -100% | Damage（伤害） -10%；Thermal Load（热负荷） -40%；Ammo Maximum（最大弹药量） -100% | 3× Heat Exchangers、2× Modified Embedded Firmware、2× Refined Focus Crystals、4× Mercury | 磁轨炮 |
| Radiant Canister（辐射罐） | 区域升温并干扰传感器 | — | 1× Polonium、3× Phase Alloys、4× Heat Dispersion Plate | 地雷 |
| Regeneration Sequence（再生序列） | 为友军护盾恢复；伤害 -10% | Damage（伤害） -10% | 3× Refined Focus Crystals、4× Shielding Sensors、1× Peculiar Shield Frequency Data | 光束激光、爆裂激光 |
| Reverberating Cascade（回响级联） | 损伤目标护盾生成器 | — | 2× Configurable Components、3× Classified Scan Databanks、4× Filament Composites、4× Chromium | 地雷、鱼雷 |
| Scramble Spectrum（扰乱光谱） | 目标模块故障；连发间隔 +11.1% | Burst Interval（连发间隔） +11.11% | 5× Crystal Shards、3× Untypical Shield Scans、5× Exceptional Scrambled Emission Data | 爆裂激光、脉冲激光 |
| Screening Shell（掩护弹） | 有效对抗弹药；装填时间 -50% | Reload Time（装填时间） -50% | 5× Mechanical Scrap、5× Distorted Shield Cycle Recordings、5× Modified Consumer Firmware、3× Niobium | 破片炮 |
| Shift-Lock Canister（移位锁定罐） | 区域 FSD 重启 | — | 5× Tempered Alloys、3× Strange Wake Solutions、5× Salvaged Alloys | 地雷 |
| Smart Rounds（智能弹） | 不伤害未锁定目标 | — | 5× Mechanical Scrap、3× Security Firmware Patch、3× Decoded Emission Data、3× Classified Scan Databanks | 加农炮、多管炮 |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Salvaged Alloys、5× Carbon、1× Tin | 全部常规武器 |
| Super Penetrator（超级穿透） | 增加目标模块伤害；热负荷 -40%、装填时间 +50% | Thermal Load（热负荷） -40%；Reload Time（装填时间） +50% | 3× Proto Light Alloys、3× Refined Focus Crystals、3× Zirconium、5× Untypical Shield Scans | 磁轨炮 |
| Super Penetrator (Pre-Eng)（超级穿透） | 增加目标模块伤害；装填时间 +50% | Reload Time（装填时间） +50% | 3× Proto Light Alloys、3× Refined Focus Crystals、3× Zirconium、5× Untypical Shield Scans | 磁轨炮 |
| Target Lock Breaker（锁定破坏者） | 目标失去锁定 | — | 5× Selenium、3× Security Firmware Patch、1× Adaptive Encryptors Capture | 等离子加速器 |
| Thermal Cascade（热级联） | 提高目标热负荷 | — | 5× Heat Conduction Wiring、4× Hybrid Capacitors、3× High Density Composites、5× Phosphorus | 加农炮、导弹 |
| Thermal Conduit（热导管） | 伤害随自身热量提高 | — | 5× Heat Dispersion Plate、5× Sulphur、5× Tempered Alloys | 光束激光、等离子加速器 |
| Thermal Shock（热冲击） | 提高目标热负荷；伤害 -10% | Damage（伤害） -10% | 5× Flawed Focus Crystals、3× Heat Resistant Ceramics、3× Conductive Components、3× Tungsten | 光束激光、爆裂激光、多管炮、脉冲激光 |
| Thermal Vent（热排放） | 命中目标时降低自身热量 | — | 5× Flawed Focus Crystals、3× Conductive Polymers、3× Precipitated Alloys | 光束激光 |

## 护盾增强器（6 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Blast Block（爆炸格挡） | 护盾加成 -1%、爆炸抗性 +2% | Shield Boost（护盾加成） -1%；Explosive Resistance（爆炸抗性） +2% | 5× Inconsistent Shield Soak Analysis、3× Heat Resistant Ceramics、3× Heat Dispersion Plate、2× Selenium |
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Distorted Shield Cycle Recordings、3× Galvanising Alloys、3× Shield Emitters |
| Flow Control（流量控制） | 功耗 -10% | Power Draw（功耗） -10% | 5× Inconsistent Shield Soak Analysis、3× Security Firmware Patch、3× Focus Crystals、3× Niobium |
| Force Block（力场格挡） | 护盾加成 -1%、动能抗性 +2% | Shield Boost（护盾加成） -1%；Kinetic Resistance（动能抗性） +2% | 5× Unidentified Scan Archives、3× Shielding Sensors、2× Aberrant Shield Pattern Analysis |
| Super Capacitors（超级电容） | 护盾加成 +5%、动能/热能/爆炸抗性 -2% | Shield Boost（护盾加成） +5%；Kinetic Resistance（动能抗性） -2%；Thermal Resistance（热能抗性） -2%；Explosive Resistance（爆炸抗性） -2% | 3× Untypical Shield Scans、5× Compact Composites、2× Cadmium |
| Thermo Block（热能格挡） | 护盾加成 -1%、热能抗性 +2% | Shield Boost（护盾加成） -1%；Thermal Resistance（热能抗性） +2% | 5× Anomalous Bulk Scan Data、3× Conductive Ceramics、3× Heat Vanes |

## 装甲板（4 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Angled Plating（倾斜装甲） | 船体加成 -3%、动能抗性 +8% | Hull Boost（船体加成） -3%；Kinetic Resistance（动能抗性） +8% | 5× Compact Composites、3× High Density Composites、3× Zirconium |
| Deep Plating（深层装甲） | 船体加成 +8%、动能/热能/爆炸抗性 -3% | Hull Boost（船体加成） +8%；Kinetic Resistance（动能抗性） -3%；Thermal Resistance（热能抗性） -3%；Explosive Resistance（爆炸抗性） -3% | 5× Compact Composites、3× Mechanical Equipment、2× Molybdenum |
| Layered Plating（分层装甲） | 船体加成 -3%、爆炸抗性 +8% | Hull Boost（船体加成） -3%；Explosive Resistance（爆炸抗性） +8% | 5× Heat Conduction Wiring、3× High Density Composites、1× Niobium |
| Reflective Plating（反射装甲） | 船体加成 -3%、热能抗性 +8% | Hull Boost（船体加成） -3%；Thermal Resistance（热能抗性） +8% | 5× Compact Composites、3× Heat Dispersion Plate、2× Thermic Alloys |

## 发电厂（4 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Grid Resistors、3× Vanadium、1× Proprietary Composites |
| Monstered（巨兽化） | 质量 +10%、发电容量 +5% | Mass（质量） +10%；Power Capacity（发电容量） +5% | 5× Grid Resistors、3× Vanadium、1× Polymer Capacitors |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Grid Resistors、3× Vanadium、1× Proto Light Alloys |
| Thermal Spread（热扩散） | 热效率 -10% | Heat Efficiency（热效率） -10% | 5× Grid Resistors、3× Vanadium、1× Heat Vanes |

## 推进器（5 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Iron、3× Hybrid Capacitors、1× Proprietary Composites |
| Drag Drives（拖拽驱动） | 引擎最优系数 +4%、引擎热负荷 +10% | Optimal Multiplier（引擎最优系数） +4%；Thermal Load（引擎热负荷） +10% | 5× Iron、3× Hybrid Capacitors、1× Security Firmware Patch |
| Drive Distributors（驱动分配器） | 引擎最优质量 +10% | Optimal Mass（引擎最优质量） +10% | 5× Iron、3× Hybrid Capacitors、1× Security Firmware Patch |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Iron、3× Hybrid Capacitors、1× Proto Light Alloys |
| Thermal Spread（热扩散） | 质量 +5%、引擎热负荷 -10% | Mass（质量） +5%；Thermal Load（引擎热负荷） -10% | 5× Iron、3× Hybrid Capacitors、1× Heat Vanes |

## FSD（5 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Deep Charge（深度充能） | 功耗 +5%、单跳最大燃料 +10% | Power Draw（功耗） +5%；Max Fuel per Jump（单跳最大燃料） +10% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Eccentric Hyperspace Trajectories |
| Double Braced（双重支撑） | 完整度 +25% | Integrity（完整度） +25% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Configurable Components |
| Mass Manager（质量优化） | 完整度 -8%、FSD 最优质量 +4% | Integrity（完整度） -8%；Optimised Mass（FSD 最优质量） +4% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Eccentric Hyperspace Trajectories |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Proto Light Alloys |
| Thermal Spread（热扩散） | FSD 热负荷 -10% | Thermal Load（FSD 热负荷） -10% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Heat Vanes、3× Grid Resistors |

## 能量分配器（5 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Cluster Capacitors（集群电容） | WEP/ENG/SYS 容量 +8%、充能 -2% | Weapons Capacity（WEP 电容容量） +8%；Weapons Recharge（WEP 电容充能） -2%；Engines Capacity（ENG 电容容量） +8%；Engines Recharge（ENG 电容充能） -2%；Systems Capacity（SYS 电容容量） +8%；Systems Recharge（SYS 电容充能） -2% | 5× Phosphorus、3× Heat Resistant Ceramics、1× Cadmium |
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Phosphorus、3× Heat Resistant Ceramics、1× Proprietary Composites |
| Flow Control（流量控制） | 功耗 -10% | Power Draw（功耗） -10% | 5× Phosphorus、3× Heat Resistant Ceramics、1× Conductive Polymers |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Phosphorus、3× Heat Resistant Ceramics、1× Proto Light Alloys |
| Super Conduits（超级导管） | WEP/ENG/SYS 容量 -4%、充能 +4% | Weapons Capacity（WEP 电容容量） -4%；Weapons Recharge（WEP 电容充能） +4%；Engines Capacity（ENG 电容容量） -4%；Engines Recharge（ENG 电容充能） +4%；Systems Capacity（SYS 电容容量） -4%；Systems Recharge（SYS 电容充能） +4% | 5× Phosphorus、3× Heat Resistant Ceramics、1× Security Firmware Patch |

## HRP（船体增强）（4 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Angled Plating（倾斜装甲） | 船体强化 -5%、动能抗性 +2% | Hull Reinforcement（船体强化值） -5%；Kinetic Resistance（动能抗性） +2% | 5× Tempered Alloys、3× Zirconium、5× Carbon、3× High Density Composites |
| Deep Plating（深层装甲） | 船体强化 +10%、动能/热能/爆炸抗性 -2% | Hull Reinforcement（船体强化值） +10%；Kinetic Resistance（动能抗性） -2%；Thermal Resistance（热能抗性） -2%；Explosive Resistance（爆炸抗性） -2% | 5× Compact Composites、3× Molybdenum、2× Ruthenium |
| Layered Plating（分层装甲） | 船体强化 -5%、爆炸抗性 +2% | Hull Reinforcement（船体强化值） -5%；Explosive Resistance（爆炸抗性） +2% | 5× Heat Conduction Wiring、3× Shielding Sensors、3× Tungsten |
| Reflective Plating（反射装甲） | 船体强化 -5%、热能抗性 +2% | Hull Reinforcement（船体强化值） -5%；Thermal Resistance（热能抗性） +2% | 5× Heat Conduction Wiring、3× Heat Dispersion Plate、1× Proto Light Alloys、4× Zinc |

## 护盾电池（5 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Boss Cells（首领电池） | 启动时间 +20%、护盾强化 +5% | Spin Up Time（启动时间） +20%；Shield Reinforcement（护盾强化/秒） +5% | 5× Chemical Storage Units、3× Chromium、1× Polymer Capacitors |
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Chemical Storage Units、3× Chromium、1× Yttrium |
| Flow Control（流量控制） | 功耗 -10% | Power Draw（功耗） -10% | 5× Chemical Storage Units、3× Chromium、1× Conductive Polymers |
| Recycling Cell（循环电池） | 持续时间 +10%、护盾强化 -5% | Duration（护盾电池持续时间） +10%；Shield Reinforcement（护盾强化/秒） -5% | 5× Chemical Storage Units、3× Chromium、1× Configurable Components |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Chemical Storage Units、3× Chromium、1× Proto Light Alloys |

## 护盾生成器（8 条）

| 实验效果 | 效果 | 属性修正 | 材料 |
|----------|------|----------|------|
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Configurable Components |
| Fast Charge（快速充能） | 护盾恢复速率 +15%、动能/热能/爆炸抗性 -1.5% | Regen Rate（护盾恢复速率） +15%；Broken Regen Rate（破盾恢复速率） +15%；Kinetic Resistance（动能抗性） -1.5%；Thermal Resistance（热能抗性） -1.5%；Explosive Resistance（爆炸抗性） -1.5% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Compound Shielding |
| Force Block（力场格挡） | 护盾最优强度 -3%、动能抗性 +8% | Optimal Strength（护盾最优强度） -3%；Kinetic Resistance（动能抗性） +8% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Decoded Emission Data |
| Hi-Cap（高容量） | 功耗 +10%、护盾最优强度 +6%、护盾能耗 +25% | Power Draw（功耗） +10%；Optimal Strength（护盾最优强度） +6%；Distributor Draw（护盾恢复电容消耗） +25% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Conductive Polymers |
| Lo-Draw（低功耗） | 功耗 -20%、护盾最优强度 -2%、护盾能耗 -20%、抗性 -1% | Power Draw（功耗） -20%；Optimal Strength（护盾最优强度） -2%；Distributor Draw（护盾恢复电容消耗） -20%；Kinetic Resistance（动能抗性） -1%；Thermal Resistance（热能抗性） -1%；Explosive Resistance（爆炸抗性） -1% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Conductive Polymers |
| Multi-Weave（多层编织） | 功耗 +10%、护盾能耗 +25%、动能/热能/爆炸抗性 +3% | Power Draw（功耗） +10%；Distributor Draw（护盾恢复电容消耗） +25%；Kinetic Resistance（动能抗性） +3%；Thermal Resistance（热能抗性） +3%；Explosive Resistance（爆炸抗性） +3% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Aberrant Shield Pattern Analysis |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Proto Light Alloys |
| Thermo Block（热能格挡） | 护盾最优强度 -3%、热能抗性 +8% | Optimal Strength（护盾最优强度） -3%；Thermal Resistance（热能抗性） +8% | 5× Worn Shield Emitters、3× Flawed Focus Crystals、1× Heat Vanes |

## 备注

- `wpnx_supe` 是预改造 Rail Gun 自带的 Super Penetrator；`hrgx_supe` 是普通磁轨炮可安装的版本，两者材料与修正略有差异。
- `wpnx_plsl` 与 `hrgx_plsl` 同名但分别用于等离子加速器和磁轨炮，热负荷修正不同。
- 武器组中同名效果（如 Double Braced、Flow Control）在不同模块组重复出现时，分别属于该组的实验效果池。
- EDSY 未给出部分效果的文字说明（`special` 为空），表中以属性修正为准。

## 相关页面

- [[engineering]] — 工程改造总览、工程师解锁、材料采集
- [[engineering-blueprints]] — 87 条蓝图的 G1-G5 数值与材料
- [[modules-weapons]]、[[modules-core]]、[[modules-optional]]、[[modules-utility]] — 模块 stock 基础数值
- [[materials]] — 材料目录与来源

## 来源

- EDSY `eddb.js` — https://edsy.org/eddb.js（HTTP Last-Modified 2026-10-21）
- `raw/engineering/edsy-engineering.json` — 本页的机器可读原始提取

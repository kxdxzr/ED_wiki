---
tags: [entity, engineering, experimental, catalog]
type: entity
date: 2026-11-12
---

# 工程改造实验效果全表 (Experimental Effects)

## 概述

本页整理 EDSY `eddb.expeffect` 的全部 **86 条实验效果**，按适用模块分组。实验效果安装在蓝图改造之上，每个模块只能选择一个；材料为**固定一次性消耗**（不是逐级材料）。蓝图与 G1-G5 数值见 [[engineering-blueprints]]。

## 数据口径

- 数据源：EDSY `eddb.js`，HTTP `Last-Modified: 2026-10-21`（抓取于 2026-11-09）。
- 属性修正为相对 stock 的百分比；`设为` 表示直接设定伤害类型占比等绝对值。
- 材料为安装实验效果的一次性消耗，不随蓝图等级变化。
- 适用模块取自 EDSY `mtype.expeffects`；武器组列出具体武器类型，其余组由分组标题限定。若某组合只适用于预改造变体，会在适用列注明。
- EDSY 的文字说明通常只有一句；「效果」列在不改动 EDSY 数值的前提下补充了机制说明，详细解释见[[#武器效果机制补充]]。
- 与游戏内工程师界面冲突时，以游戏内为准。

## 武器实验效果（40 条）

每条武器同一时间只能安装一个实验效果。效果中的 `设为` 表示伤害类型占比被直接设定。

| 实验效果 | 效果 | 属性修正 | 材料 | 适用武器 |
|----------|------|----------|------|----------|
| Auto Loader（自动装填） | 射击时持续自动补弹（约每 **1.5**（加农炮）/ **1.6**（多管机炮）个射击间隔补 1 发，社区实测近似；旧说「每 2 个」已过时），无需手动换弹 | — | 4× Mechanical Equipment、3× Mechanical Components、3× High Density Composites | 加农炮、多管机炮；AX 多管机炮为预改造变体 |
| Concordant Sequence（协同序列） | 命中 Wing 友军护盾时，短时间内大幅提高其护盾恢复速率（约 5 秒）；只对已激活护盾有效；热负荷 +50% | Thermal Load（热负荷） +50% | 5× Focus Crystals、3× Modified Embedded Firmware、1× Zirconium | 光束激光、爆裂激光、脉冲激光 |
| Corrosive Shell（腐蚀弹） | 命中船体后 5 秒内，目标船体硬度 -20、受到的所有船体伤害 +25%；不叠加；弹药上限 -20% | Ammo Maximum（最大弹药量） -20% | 5× Chemical Storage Units、4× Precipitated Alloys、3× Arsenic | 破片炮、多管机炮 |
| Dazzle Shell（眩目弹） | 命中后暂时降低目标传感器灵敏度：雷达显示更难读、锁定分辨率下降，远距离时可能脱离对方传感器 | — | 5× Mechanical Scrap、4× Manganese、5× Hybrid Capacitors | 破片炮、等离子加速器 |
| Dispersal Field（扩散场） | 命中后（效果与 Chaff 相近）干扰目标所有万向/炮塔武器的跟踪，无论目标是否锁定你；对固定武器无效 | — | 5× Conductive Components、5× Hybrid Capacitors、5× Irregular Emission Data、5× Worn Shield Emitters | 加农炮、等离子加速器 |
| Double Braced（双重支撑） | 完整度 +15% | Integrity（完整度） +15% | 5× Mechanical Scrap、5× Compact Composites、3× Vanadium | 全部常规武器 |
| Drag Munitions（拖拽弹药） | 命中后短时间内使目标 ENG 分配器无法为推进器提供额外推力（如 4 PIP 引擎不生效），不是直接扣速度 | — | 5× Carbon、5× Grid Resistors、2× Molybdenum | 破片炮、导弹 |
| Emissive Munitions（发光弹药） | 命中后一段时间内大幅提高目标信号特征，使冷船/静默运行目标更易被传感器发现和跟踪；热负荷 +100% | Thermal Load（热负荷） +100% | 4× Mechanical Equipment、3× Unexpected Emission Data、3× Heat Exchangers、3× Manganese | 地雷、导弹、多管机炮、脉冲激光 |
| Feedback Cascade（反馈级联） | 命中正在启动（约 5 秒 spin-up）的护盾电池时，按伤害比例削减该次护盾恢复量，最多 -90%；伤害 -20%、热负荷 -40% | Damage（伤害） -20%；Thermal Load（热负荷） -40% | 5× Open Symmetric Keys、5× Shield Emitters、5× Filament Composites | 电磁炮 |
| Flow Control（流量控制） | 功耗 -10% | Power Draw（功耗） -10% | 5× Mechanical Scrap、3× Hybrid Capacitors、1× Modified Embedded Firmware | 全部常规武器 |
| Force Shell（力场弹） | 命中时对目标施加冲量，将其推离原航向；弹速 -16.7% | Shot Speed（弹速） -16.67% | 5× Mechanical Scrap、5× Zinc、3× Phase Alloys、3× Heat Conduction Wiring | 加农炮 |
| FSD Interrupt（FSD 中断） | 命中后强制目标 FSD 重启，暂时无法超巡/跃迁；伤害 -30%、连发间隔 +50% | Damage（伤害） -30%；Burst Interval（连发间隔） +50% | 3× Strange Wake Solutions、5× Anomalous FSD Telemetry、5× Mechanical Equipment、3× Configurable Components | 导弹 |
| High Yield Shell（高爆弹） | 命中船体时可同时损伤弹道上的多个内部模块；伤害 -35%、连发间隔 +11.1%、动能/爆炸伤害占比各 50% | Damage（伤害） -35%；Burst Interval（连发间隔） +11.11%；Kinetic Damage（动能伤害占比） 设为 50%；Explosive Damage（爆炸伤害占比） 设为 50% | 5× Mechanical Scrap、3× Proto Light Alloys、3× Chemical Manipulators、5× Nickel | 加农炮 |
| Incendiary Rounds（燃烧弹） | 部分伤害转为热能；连发间隔 +5.3%、热负荷 +200%、动能占比 10%、热能占比 90% | Burst Interval（连发间隔） +5.26%；Thermal Load（热负荷） +200%；Kinetic Damage（动能伤害占比） 设为 10%；Thermal Damage（热能伤害占比） 设为 90% | 5× Heat Conduction Wiring、5× Phosphorus、5× Sulphur、3× Phase Alloys | 破片炮、多管机炮；采矿/磨蚀工具为预改造变体 |
| Inertial Impact（惯性冲击） | 伤害 +50%、动能/热能占比各 50%、散射 +3° | Damage（伤害） +50%；Kinetic Damage（动能伤害占比） 设为 50%；Thermal Damage（热能伤害占比） 设为 50%；Jitter（散射角） +3° | 5× Flawed Focus Crystals、5× Distorted Shield Cycle Recordings、5× Atypical Disrupted Wake Echoes | 爆裂激光 |
| Ion Disruption（离子干扰） | 命中后目标推进器强制重启，期间无法加速/机动，也无法启动 FSD | — | 5× Sulphur、5× Phosphorus、3× Chemical Distillery、3× Electrochemical Arrays | 地雷 |
| Mass Lock Munition（质量锁定弹药） | 鱼雷挂架实验效果，命中后一段时间内大幅降低目标 FSD 充能速度、延缓超巡逃逸；**不同于靠同级/更重船体产生的普通 Mass Lock** | — | 5× Mechanical Equipment、3× High Density Composites、3× Aberrant Shield Pattern Analysis | 鱼雷 |
| Multi-Servos（多伺服） | 功耗 +5%、连发间隔 -2.9% | Power Draw（功耗） +5%；Burst Interval（连发间隔） -2.91% | 5× Mechanical Scrap、4× Focus Crystals、2× Conductive Polymers、2× Configurable Components | 爆裂激光、加农炮、破片炮、导弹、多管机炮、等离子加速器、脉冲激光、电磁炮 |
| Overload Munitions（过载弹药） | 热能/爆炸伤害占比各 50% | Thermal Damage（热能伤害占比） 设为 50%；Explosive Damage（爆炸伤害占比） 设为 50% | 5× Filament Composites、4× Tagged Encryption Codes、2× Aberrant Shield Pattern Analysis、3× Germanium | 地雷、导弹 |
| Oversized（超大化） | 功耗 +5%、伤害 +3% | Power Draw（功耗） +5%；Damage（伤害） +3% | 5× Mechanical Scrap、3× Mechanical Components、1× Ruthenium | 全部常规武器 |
| Penetrator Munitions（穿透弹药） | 导弹穿透船体，直接损伤内部模块 | — | 5× Galvanising Alloys、3× Electrochemical Arrays、3× Zirconium | 导弹 |
| Penetrator Payload（穿透弹头） | 鱼雷必定穿透船体，并损伤弹道上的多个内部模块 | — | 3× Mechanical Components、3× Tungsten、5× Anomalous Bulk Scan Data、3× Selenium | 鱼雷 |
| Phasing Sequence（相位序列） | 护盾存在时，约 9-10% 伤害以绝对伤害穿过护盾直接打船体（无视抗性与距离衰减）；伤害 -10% | Damage（伤害） -10% | 5× Focus Crystals、3× Aberrant Shield Pattern Analysis、3× Niobium、3× Configurable Components | 爆裂激光、多管机炮、等离子加速器、脉冲激光 |
| Plasma Slug（等离子弹 / 油弹） | 用飞船燃料装填，弹药无限但每次射击消耗 **0.022 t 燃料（约 45 发/吨）**；伤害 -10%、弹药上限 -100% | Damage（伤害） -10%；Ammo Maximum（最大弹药量） -100% | 3× Heat Exchangers、2× Modified Embedded Firmware、2× Refined Focus Crystals、4× Mercury | 等离子加速器 |
| Plasma Slug（等离子弹 / 油弹） | 用飞船燃料装填，弹药无限但每次射击消耗 **0.022 t 燃料（约 45 发/吨）**；伤害 -10%、热负荷 -40%、弹药上限 -100% | Damage（伤害） -10%；Thermal Load（热负荷） -40%；Ammo Maximum（最大弹药量） -100% | 3× Heat Exchangers、2× Modified Embedded Firmware、2× Refined Focus Crystals、4× Mercury | 电磁炮 |
| Radiant Canister（辐射罐） | 爆炸范围内所有目标被显著加热，并暂时受到传感器干扰 | — | 1× Polonium、3× Phase Alloys、4× Heat Dispersion Plate | 地雷 |
| Regeneration Sequence（再生序列） | 光束命中 Wing 友军护盾时转为恢复其护盾（不能治疗自己）；伤害 -10% | Damage（伤害） -10% | 3× Refined Focus Crystals、4× Shielding Sensors、1× Peculiar Shield Frequency Data | 光束激光、爆裂激光 |
| Reverberating Cascade（回响级联） | 每发将武器伤害的 35% 直接打向目标护盾生成器，无视模块加固与抗性，护盾开/关均生效 | — | 2× Configurable Components、3× Classified Scan Databanks、4× Filament Composites、4× Chromium | 地雷、鱼雷 |
| Scramble Spectrum（扰乱光谱） | 命中船体时按概率使目标随机一个模块故障（约 10 秒）；触发后目标 10 秒内免疫再次触发；护盾命中不触发，不叠加；连发间隔 +11.1% | Burst Interval（连发间隔） +11.11% | 5× Crystal Shards、3× Untypical Shield Scans、5× Exceptional Scrambled Emission Data | 爆裂激光、脉冲激光 |
| Screening Shell（掩护弹） | 装填时间 -50%；破片弹可有效拦截来袭导弹、鱼雷和 Hatch Breaker | Reload Time（装填时间） -50% | 5× Mechanical Scrap、5× Distorted Shield Cycle Recordings、5× Modified Consumer Firmware、3× Niobium | 破片炮 |
| Shift-Lock Canister（移位锁定罐） | 爆炸范围内所有目标的 FSD 强制重启 | — | 5× Tempered Alloys、3× Strange Wake Solutions、5× Salvaged Alloys | 地雷 |
| Smart Rounds（智能弹） | 弹药在命中未锁定目标前自毁，只伤害当前锁定目标，避免误伤 | — | 5× Mechanical Scrap、3× Security Firmware Patch、3× Decoded Emission Data、3× Classified Scan Databanks | 加农炮、多管机炮 |
| Stripped Down（轻量化） | 质量 -10% | Mass（质量） -10% | 5× Salvaged Alloys、5× Carbon、1× Tin | 全部常规武器 |
| Super Penetrator（超级穿透） | 磁轨弹沿弹道损伤所有经过的模块；热负荷 -40%、装填时间 +50% | Thermal Load（热负荷） -40%；Reload Time（装填时间） +50% | 3× Proto Light Alloys、3× Refined Focus Crystals、3× Zirconium、5× Untypical Shield Scans | 电磁炮 |
| Super Penetrator (Pre-Eng)（超级穿透） | 磁轨弹沿弹道损伤所有经过的模块；装填时间 +50% | Reload Time（装填时间） +50% | 3× Proto Light Alloys、3× Refined Focus Crystals、3× Zirconium、5× Untypical Shield Scans | 电磁炮 |
| Target Lock Breaker（锁定破坏者） | 命中后强制目标丢失当前锁定；同一目标 5 秒冷却，且不阻止其重新锁定 | — | 5× Selenium、3× Security Firmware Patch、1× Adaptive Encryptors Capture | 等离子加速器 |
| Thermal Cascade（热级联） | 命中护盾时向目标注入大量热量 | — | 5× Heat Conduction Wiring、4× Hybrid Capacitors、3× High Density Composites、5× Phosphorus | 加农炮、导弹 |
| Thermal Conduit（热导管） | 自身热量 90%-150% 时伤害随热量线性提高，150% 时最高 +60% | — | 5× Heat Dispersion Plate、5× Sulphur、5× Tempered Alloys | 光束激光、等离子加速器 |
| Thermal Shock（热冲击） | 命中护盾或船体时向目标注入额外热量，可压制 NPC 的加速与高热武器；伤害 -10% | Damage（伤害） -10% | 5× Flawed Focus Crystals、3× Heat Resistant Ceramics、3× Conductive Components、3× Tungsten | 光束激光、爆裂激光、多管机炮、脉冲激光 |
| Thermal Vent（热排放） | 命中时持续排出自身热量，排热量随武器热负荷提高；未命中时按描述会增加热负荷（实际差异很小） | — | 5× Flawed Focus Crystals、3× Conductive Polymers、3× Precipitated Alloys | 光束激光 |

## 武器效果机制补充

EDSY 的文字说明通常只有一句，上表已把可确认的触发条件、时长和叠加规则补进「效果」列。这里再展开几条最容易误解的机制；带“约”的数值来自官方论坛或社区实测，版本更新后可能变化，与游戏内当前描述冲突时以游戏内为准。

### 故障与模块伤害

- **Scramble Spectrum（扰乱光谱）**：只有命中**船体**才会触发，命中护盾无效。每次命中按概率使目标**随机一个模块**故障，故障表现等同于该模块耐久低于 50%：武器可能停火或走火，推进器、FSD、发电机等可能失效或输出下降。故障约持续 10 秒；一旦触发，目标在 10 秒内免疫再次触发，因此不能同时故障多个模块，也不能靠多门炮叠加。多门 Scramble Spectrum 只会提高免疫结束后的触发频率；连发间隔 +11.1% 是安装代价。
- **High Yield Shell / Penetrator Munitions / Penetrator Payload / Super Penetrator**：这四者的共同点是打击内部模块，但方式不同。High Yield Shell 让加农炮弹在命中船体时同时损伤弹道上的多个模块；Penetrator Munitions 让导弹穿透船体；Penetrator Payload 让鱼雷必定穿透并损伤多个模块；Super Penetrator 让磁轨弹沿弹道损伤所有经过的模块。它们主要针对船体和内部模块，命中护盾时不会触发内部模块伤害。

- **Corrosive Shell（腐蚀弹）**：只在命中船体时生效，每次命中刷新 5 秒持续时间；期间目标船体硬度约 -20、所有来源的船体伤害 +25%。效果不叠加，一艘船装一门即可；弹药上限 -20%。

> **High Yield 名称消歧义**：① 震波装药发射器（Seismic Charge Launcher）的 "high-yield warhead" 烈性弹头描述，用于炸开裂隙小行星采深部核心矿；② 武器实验效果 **High Yield Shell（高爆弹）**，加农炮弹命中船体时损伤弹道上的多个模块；③ Merc 模块 High-Yield Enzyme Missile Rack。**不是星系名，也不是 HGE 信号检索词**——查 HGE 需给参考星系与材料。术语对照见 [[abbreviations]]、[[mining]]。

### 护盾与护盾电池

- **Phasing Sequence（相位序列）**：只有目标护盾存在时才有穿透意义。约 9-10% 的武器伤害以绝对伤害直接打船体，这部分不受目标抗性和距离衰减影响；武器总伤害 -10%。
- **Feedback Cascade（反馈级联）**：只在这发磁轨弹命中正在启动（spin-up，通常约 5 秒）的护盾电池时生效；每发按伤害比例削减该次护盾恢复量，最多削减 90%，通常 2-3 发中型电磁炮即可打满。电池进入恢复阶段后再命中无效。
- **Reverberating Cascade（回响级联）**：每发把武器伤害的 35% 直接打向目标护盾生成器，无视模块加固和抗性，且护盾开着或关闭都能生效。鱼雷约 42 点/发，地雷约 15.4 点/发。它的目标是护盾生成器，不是护盾本身。

### 热、信号与跟踪

- **Thermal Conduit（热导管）**：自身热量在 90%-150% 之间时，伤害随热量线性提高；150% 时达到上限 +60%。热量低于 90% 没有加成。
- **Thermal Vent（热排放）**：命中时排出自身热量，排热量与武器热负荷正相关；未命中时按游戏内描述会增加热负荷，但 Odyssey 3.0 后实测与普通光束差异很小。长距离改造可避免伤害衰减，是常见搭配。
- **Thermal Shock / Thermal Cascade（热冲击/热级联）**：前者命中护盾或船体都会给目标加热，后者主要在命中护盾时注入热量；两者都常用于压制 NPC 的加速和高热武器。
- **Emissive Munitions（发光弹药）**：大幅提高目标信号特征，便于传感器发现和万向/炮塔跟踪冷船或静默运行目标；不会破解 Chaff，也不叠加，一艘船装一门即可。
- **Dispersal Field / Dazzle Shell（扩散场/眩目弹）**：Dispersal Field 类似 Chaff，命中后干扰目标所有万向和炮塔武器，无论目标是否锁定你，对固定武器无效；Dazzle Shell 降低目标传感器灵敏度，使其雷达显示更难读、锁定分辨率下降，远距离时可能完全脱离对方传感器。
- **锁定破坏者（Target Lock Breaker）**：命中后强制目标丢失当前锁定；同一目标 5 秒冷却，且不阻止对方重新锁定。

### 推进与 FSD

- **Drag Munitions（拖拽弹药）**：不是直接扣速度，而是让目标 ENG 分配器的额外推力失效（例如 4 PIP 引擎不生效），持续数秒。
- **Mass Lock Munition / FSD Interrupt / Shift-Lock Canister / Ion Disruption**：分别造成 FSD 充能减速、FSD 强制重启、**地雷爆炸范围内 FSD 重启**、推进器重启（Ion Disruption 用在地雷上，推进器重启期间目标也无法启动 FSD）。FSD 重启类效果主要用于阻止目标逃脱，不造成额外伤害。

### 友军、弹药与燃料消耗

- **Concordant Sequence / Regeneration Sequence（协同序列/再生序列）**：只对 Wing 友军生效，不能治疗自己。Concordant Sequence 在约 5 秒内大幅提高友军护盾恢复速率，只对已激活护盾有效，不能加速破盾恢复；Regeneration Sequence 把光束伤害转为友军护盾恢复。
- **Screening Shell（掩护弹）**：装填时间减半，并让破片炮能有效拦截导弹、鱼雷和 Hatch Breaker 等来袭弹药。
- **Smart Rounds（智能弹）**：弹药在命中未锁定目标前自毁，只伤害当前锁定目标，避免误伤。
- **Auto Loader（自动装填）**：射击过程中持续自动补弹，约每 **1.5（加农炮）/ 1.6（多管机炮）** 个射击间隔补 1 发，长时间交火无需停火换弹。这是社区实测的近似值（Fandom 只说「补弹速度几乎跟上射速」）；旧资料「约每 2 个射击间隔补 1 发」已过时，不要按它硬算。来源：Frontier Forums《[Research] Auto Loader Mechanics》（taleden，2022）、Fandom《Auto Loader》。

#### Plasma Slug（油弹）油耗

**Plasma Slug** 是唯一直接用飞船燃料当弹药的效果，社区俗称“**油弹**”。每发固定消耗 **0.022 t** 燃料，**1 t 燃料 ≈ 45 发**；扣油发生在**装填弹匣**时，按实际装入的弹数计算——5 发 PA 弹匣装满一次约 **0.11 t**，电磁炮弹匣装 1 发约 **0.022 t**。所有适用武器的单发油耗相同，所以级别越大的武器，每吨燃料换来的伤害越高。

| 武器 | 燃料/发 (t) | 发/吨 | 每吨燃料伤害（裸船体，已含 -10%） |
|------|------------:|------:|----------------------------------:|
| 1D Railgun | 0.022 | 45 | 950 |
| 2B Railgun | 0.022 | 45 | 1,700 |
| 2B Imperial Hammer | 0.022 | 45 | 613 |
| 2C Plasma Accelerator | 0.022 | 45 | 2,222 |
| 3B Plasma Accelerator | 0.022 | 45 | 3,413 |
| 3B Advanced Plasma Accelerator | 0.022 | 45 | 1,413 |
| 4A Plasma Accelerator | 0.022 | 45 | 5,122 |

- **燃料就是弹药**：弹药上限 -100% 表示武器不再有独立弹仓；燃料耗尽后无法开火，也不会自动切回普通弹药。
- **和跳跃、SCO 共用同一箱油**：Plasma Slug 从飞船主油箱扣油，连续交火会实打实缩短跳距余量。小油箱船（如 8 t 级）约 360 发就见底；带 32 t 油箱的船约 1,440 发。
- **油勺 = 免费补弹**：在 KGBFOAM 恒星补油即可补满“弹药”，远航时没有补弹成本；但战斗后要先确认余油够下一次跳跃或 SCO 撤离。
- **高级弹药（社区俗称“金币弹”）**：泛指**所有高级弹药**（premium ammo），并非油弹专属，常规弹药武器也有。对 Plasma Slug（油弹）而言，合成高级弹药后只要**始终用油勺补油**就不会重置、可长期保留（“无限续杯”）——这是社区 bug，非官方机制，**可能随版本变化**。经 **CMDR Kaelzen** 于 **2026-11-29** 实测：**油弹 PA 版停靠 3R 只能维修，不能补弹药和油**，要维持金币弹必须用油勺补油；**油弹 RG 版则可以用 3R 补油**。其他武器与消耗品（含 **Chaff、Heat Sink、Shield Cell Bank** 的弹药）的高级弹药需在站点 **Advanced Maintenance（高级维护）** 里补充，**不是 Synthesis（合成）**；只有油弹 PA / RG 能靠油勺无限续杯。跳出星系：**2026-11-29 实测确认无星系跳跃限制**，RG 与 PA 都可跳出星系并保留高级弹药；早期社区所称“PA 版跳出会重置”不成立。拆下模块也会重置。来源：[Fandom Plasma Slug](https://elite-dangerous.fandom.com/wiki/Plasma_Slug)（只确认“油勺补油不重置”）；**上述 3R / 补油细节由 CMDR Kaelzen 实测提供（2026-11-29）；跳出星系无限制一项同为 2026-11-29 实测确认**。

> 油耗与每吨伤害来自 Fandom ED Wiki **Plasma Slug** 页（2026-11-17 抓取）；0.022 t/发与工具站 Plasma Slug Calculator 的 0.11 t/满弹匣一致。版本更新后以游戏内为准。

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

## 发电机（4 条）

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
| Mass Manager（质量管理器） | 完整度 -8%、FSD 最优质量 +4% | Integrity（完整度） -8%；Optimised Mass（FSD 最优质量） +4% | 5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Eccentric Hyperspace Trajectories |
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

- `wpnx_supe` 是预改造 Rail Gun 自带的 Super Penetrator；`hrgx_supe` 是普通电磁炮可安装的版本，两者材料与修正略有差异。
- `wpnx_plsl` 与 `hrgx_plsl` 同名但分别用于等离子加速器和电磁炮，热负荷修正不同。
- 武器组中同名效果（如 Double Braced、Flow Control）在不同模块组重复出现时，分别属于该组的实验效果池。
- EDSY 未给出部分效果的文字说明（`special` 为空），表中以属性修正为准。

## 相关页面

- [[engineering]] — 工程改造总览、工程师解锁、材料采集
- [[engineering-blueprints]] — 90 条蓝图的 G1-G5 数值与材料
- [[modules-weapons]]、[[modules-core]]、[[modules-optional]]、[[modules-utility]] — 模块 stock 基础数值
- [[materials]] — 材料目录与来源

## 来源

- EDSY `eddb.js` — https://edsy.org/eddb.js（实验效果为 2026-10-21 快照；2026-12-10 快照新增的 3 条 Merc 预改造蓝图见 [[engineering-blueprints]]）
- `raw/engineering/edsy-engineering.json` — 本页的机器可读原始提取
- Frontier Forums, "Does the Scramble Spectrum stack?"（Mark Allen，2016-08-05）— https://forums.frontier.co.uk/threads/does-the-scramble-spectrum-stack.278530/
- Frontier Forums, "Pulse vs. Burst for Scrambled Spectrum" — https://forums.frontier.co.uk/threads/pulse-vs-burst-for-scrambled-spectrum.434520/
- Elite Dangerous Wiki (Fandom), Experimental Effects 分类及各效果页面 — https://elite-dangerous.fandom.com/wiki/Category:Experimental_Effects
- Canonn Research, "Reverberating Cascade effect on shield generators" — https://canonn.science/codex/reverberating-cascade-effect-on-shield-generators/
- Steam Community, "Guide to Weapons and Equipment"（状态效果说明）— https://steamcommunity.com/sharedfiles/filedetails/?id=2714668006

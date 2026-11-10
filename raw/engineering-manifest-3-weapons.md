---
title: "Elite Dangerous 工程改造完整清单 — 武器"
type: reference
category: Weapons (Hardpoints)
date: 2026-07-23
source: "Inara.cz / Elite Dangerous Fandom Wiki / Community data (post-3.3 overhaul)"
---

# 工程改造清单 卷三：武器 (Weapons / Hardpoints)

> 武器蓝图的材料模式较为统一，以下列出每种武器的核心蓝图及代表性G5材料。

---

## 通用武器蓝图名称 (Universal Weapon Blueprints)

所有武器类型（激光、多管炮、轨道炮、等离子等）共享以下改造蓝图名称，但具体数值效果因武器类型而异：

| 蓝图 | 效果方向 | 推荐场景 |
|------|---------|---------|
| **Overcharged（过充）** | 大幅提高伤害(DPS)，增加电力消耗和热负荷 | PvE战斗、速杀 |
| **Efficient（高效）** | 降低电力消耗和热负荷，轻微降低伤害 | 持续战斗、热敏感配置 |
| **Long Range（长距离）** | 消除伤害衰减（最高达6km），增加弹速 | PvP、远距离交火 |
| **Short Range（短距离）** | 近距离极大伤害提升，但射程锐减 | 贴身格斗 |
| **Sturdy（坚固）** | 大幅增加integrity和armour piercing | 需要高穿透力的场景 |
| **Focused（聚焦）** | 增加射程和armour piercing，轻微增加热负荷 | 混合型 |
| **Lightweight（轻型化）** | 减少质量 | 探索船 |

---

## 1. Beam Laser（光束激光）— G5: Broo Tarquin / Mel Brandon (Colonia)

### Overcharged（过充）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Damage +15%, Power Draw +5%, Distributor Draw -5% | 1× Sulphur |
| G2 | Damage +25%, Power Draw +10%, Distributor Draw -10% | 1× Sulphur, 1× Conductive Components |
| G3 | Damage +35%, Power Draw +15%, Distributor Draw -15% | 1× Sulphur, 1× Conductive Components, 1× Electrochemical Arrays |
| G4 | Damage +45%, Power Draw +20%, Distributor Draw -20% | 1× Conductive Components, 1× Electrochemical Arrays, 1× Polymer Capacitors |
| G5 | Damage +55%, Power Draw +25%, Distributor Draw -25% | 1× Electrochemical Arrays, 1× Polymer Capacitors, 1× Exquisite Focus Crystals |

**[Exp]**: Thermal Vent（推荐）, Oversized, Stripped Down, Double Braced, Flow Control, Concordant Sequence, Regeneration Sequence, Thermal Shock

### Efficient（高效）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Power Draw -10%, Distributor Draw -10%, Damage -5% | 1× Sulphur |
| G2 | Power Draw -20%, Distributor Draw -20%, Damage -10% | 1× Sulphur, 1× Heat Dispersion Plate |
| G3 | Power Draw -30%, Distributor Draw -30%, Damage -15% | 1× Sulphur, 1× Heat Dispersion Plate, 1× Chemical Manipulators |
| G4 | Power Draw -40%, Distributor Draw -40%, Damage -20% | 1× Heat Dispersion Plate, 1× Chemical Manipulators, 1× Modified Consumer Firmware |
| G5 | Power Draw -50%, Distributor Draw -50%, Damage -25% | 1× Chemical Manipulators, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Thermal Vent, Oversized（注：Efficient + Thermal Vent = 热排放效果变差；建议 Long Range + Thermal Vent 以获得最佳冷却）

### Long Range（长距离）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Range +20%, Damage Falloff +20%, Power Draw +3%, Mass +10% | 1× Sulphur |
| G2 | Range +40%, Damage Falloff +40%, Power Draw +6%, Mass +15% | 1× Sulphur, 1× Conductive Components |
| G3 | Range +60%, Damage Falloff +60%, Power Draw +9%, Mass +20% | 1× Sulphur, 1× Conductive Components, 1× Focus Crystals |
| G4 | Range +80%, Damage Falloff +80%, Power Draw +12%, Mass +25% | 1× Conductive Components, 1× Focus Crystals, 1× Modified Consumer Firmware |
| G5 | Range +100%, Damage Falloff +100%, Power Draw +15%, Mass +30% | 1× Focus Crystals, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Thermal Vent（最佳冷却搭配）, Oversized

---

## 2. Burst Laser（脉冲串激光）— G5: Broo Tarquin / Mel Brandon (Colonia)

改造蓝图与 Beam Laser 相同：Overcharged / Efficient / Long Range / Focused / Short Range / Sturdy / Lightweight。
材料模式相同，G5用 Exquisite Focus Crystals。

**[Exp]**: Inertial Impact（将一半伤害转为动能、增加摇晃）, Oversized, Scramble Spectrum, Concordant Sequence, Phasing Sequence, Thermal Shock

---

## 3. Pulse Laser（脉冲激光）— G5: Broo Tarquin / Mel Brandon (Colonia)

改造蓝图：Overcharged / Efficient / Long Range / Focused / Rapid Fire / Sturdy / Lightweight。

### Rapid Fire（速射）— G5（Pulse Laser专属）
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Fire Rate +4%, Damage -2%, Distributor Draw +5% | 1× Nickel |
| G2 | Fire Rate +8%, Damage -4%, Distributor Draw +10% | 1× Nickel, 1× Mechanical Scrap |
| G3 | Fire Rate +12%, Damage -6%, Distributor Draw +15% | 1× Nickel, 1× Mechanical Scrap, 1× Mechanical Components |
| G4 | Fire Rate +16%, Damage -8%, Distributor Draw +20% | 1× Mechanical Scrap, 1× Mechanical Components, 1× Modified Consumer Firmware |
| G5 | Fire Rate +20%, Damage -10%, Distributor Draw +25% | 1× Mechanical Components, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Scramble Spectrum, Concordant Sequence, Emissive Munitions, Phasing Sequence, Thermal Shock, Oversized

---

## 4. Multi-Cannon（多管炮）— G5: Tod "The Blaster" McQuinn

### Overcharged（过充）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Damage +15%, Power Draw +5% | 1× Nickel |
| G2 | Damage +25%, Power Draw +10% | 1× Nickel, 1× Mechanical Scrap |
| G3 | Damage +35%, Power Draw +15% | 1× Nickel, 1× Mechanical Scrap, 1× Mechanical Components |
| G4 | Damage +45%, Power Draw +20% | 1× Mechanical Scrap, 1× Mechanical Components, 1× Modified Consumer Firmware |
| G5 | Damage +55%, Power Draw +25% | 1× Mechanical Components, 1× Modified Consumer Firmware, 1× Biotech Conductors |

**[Exp]**: Autoloader（推荐）, Corrosive Shell（推荐每船1个）, Oversized, Incendiary Rounds, Emissive Munitions, Thermal Shock, Smart Rounds

### High Capacity（高容量）— G5
（增加弹匣容量和总弹药量）

### Long Range（长距离）— G5
（增加弹速和射程，消除伤害衰减）

### Short Range（短距离）— G5
（极大提高近距离伤害，代价是射程锐减）

---

## 5. Cannon（加农炮）— G5: The Sarge / Marsha Hicks (Colonia)

### Overcharged（过充）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Damage +15%, Power Draw +5% | 1× Nickel |
| G2 | Damage +25%, Power Draw +10% | 1× Nickel, 1× Carbon |
| G3 | Damage +35%, Power Draw +15% | 1× Nickel, 1× Carbon, 1× Mechanical Components |
| G4 | Damage +45%, Power Draw +20% | 1× Carbon, 1× Mechanical Components, 1× Modified Consumer Firmware |
| G5 | Damage +55%, Power Draw +25% | 1× Mechanical Components, 1× Modified Consumer Firmware, 1× Biotech Conductors |

**[Exp]**: Autoloader, High Yield Shell, Oversized, Force Shell, Smart Rounds, Dispersal Field

### Long Range— G5 / High Capacity— G5 / Short Range— G5 / Sturdy— G5 / Lightweight— G5

---

## 6. Rail Gun（轨道炮）— G5: Tod "The Blaster" McQuinn

### Long Range（长距离）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Range +12%, Damage Falloff +20%, Mass +10% | 1× Iron |
| G2 | Range +24%, Damage Falloff +40%, Mass +15% | 1× Iron, 1× Conductive Components |
| G3 | Range +36%, Damage Falloff +60%, Mass +20% | 1× Iron, 1× Conductive Components, 1× Electrochemical Arrays |
| G4 | Range +48%, Damage Falloff +80%, Mass +25% | 1× Conductive Components, 1× Electrochemical Arrays, 1× Modified Consumer Firmware |
| G5 | Range +60%, Damage Falloff +100%, Mass +30% | 1× Electrochemical Arrays, 1× Modified Consumer Firmware, 1× Biotech Conductors |

**[Exp]**: Feedback Cascade（反护盾电池）, Super Penetrator（穿透船体打击模块）, Plasma Slug（用燃料当弹药）

### Short Range（短距离）— G5 / Sturdy（坚固）— G5 / Lightweight（轻型化）— G5

---

## 7. Plasma Accelerator（等离子加速器）— G5: Bill Turner

### Overcharged（过充）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G5 | Damage +55%, Power Draw +25%, Distributor Draw +25% | 1× Conductive Ceramics, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Plasma Slug（用燃料当弹药）, Oversized, Dispersal Field, Target Lock Breaker, Dazzle Shell, Phasing Sequence, Thermal Conduit（热度越高伤害越大——PvP meta）

### Efficient（高效）— G5 / Long Range（长距离）— G5 / Focused（聚焦）— G5 / Short Range（短距离）— G5 / Sturdy（坚固）— G5 / Lightweight（轻型化）— G5

---

## 8. Fragment Cannon（碎片炮）— G5: Zacariah Nemo

### Overcharged（过充）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G5 | Damage +55%, Power Draw +25% | 1× Conductive Ceramics, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Screening Shell（加快装填+对导弹/鱼雷/水雷额外伤害）, Corrosive Shell, Incendiary Rounds, Drag Munitions, Oversized

### Double Shot（双发）— G5 / High Capacity（高容量）— G5 / Rapid Fire（速射）— G5 / Sturdy（坚固）— G5

---

## 9. Missile Rack（导弹挂架）— G5: Liz Ryder

### High Capacity（高容量）— G5
| Grade | 效果 | 材料 |
|-------|------|------|
| G5 | Ammo +50%, Reload Time +25%, Mass +30% | 1× Mechanical Components, 1× Modified Consumer Firmware, 1× Military Grade Alloys |

**[Exp]**: Penetrator Munitions（穿透船体打模块）, FSD Interrupt（打断FSD充能）, Thermal Cascade, Oversized, Emissive Munitions, Drag Munitions

### Sturdy（坚固）— G5 / Lightweight（轻型化）— G5 / Rapid Fire（速射）— G5

---

## 10. Torpedo Pylon（鱼雷发射器）— G5: Liz Ryder / Petra Olmanova (Colonia)

### Lightweight（轻型化）— G5
### Sturdy（坚固）— G5

**[Exp]**: Mass Lock Munitions, FSD Interrupt, Reverberating Cascade, Penetrator Munitions

---

## 11. Mine Launcher（水雷发射器）— G5: Juri Ishmaak / Petra Olmanova (Colonia)

### High Capacity（高容量）— G5
### Sturdy（坚固）— G5 / Lightweight（轻型化）— G5 / Rapid Fire（速射）— G5 / Overcharged（过充）— G5

**[Exp]**: Shift-Lock Canister, Ion Disruptor, Reverberating Cascade, Emissive Munitions

---

## 实验效果速查表 (Popular Experimental Effects)

| 模块类型 | 实验效果 | 效果描述 | 推荐度 |
|----------|---------|---------|--------|
| Beam Laser | Thermal Vent | 击中目标时排出飞船热量（热量越高排出越多） | ⭐⭐⭐ |
| Multi-Cannon | Corrosive Shell | 击中后削弱目标船体抗性 +25%，全队受益。限1个生效 | ⭐⭐⭐ |
| Multi-Cannon | Autoloader | 射击中持续装填——无需手动装弹 | ⭐⭐⭐ |
| Multi-Cannon | Incendiary Rounds | 50%伤害转热能——用于打击护盾 | ⭐⭐ |
| Rail Gun | Feedback Cascade | 击中正在使用SCB的目标→抵消90%护盾恢复 | ⭐⭐⭐ |
| Rail Gun | Super Penetrator | 穿透船体直接损伤内部模块 | ⭐⭐⭐ |
| Plasma Accel | Thermal Conduit | 自身热量越高→伤害越大（PvP meta） | ⭐⭐⭐ |
| Plasma Accel | Plasma Slug | 用飞船燃料作为弹药→无限弹药 | ⭐⭐ |
| Fragment Cannon | Screening Shell | 装填速度+50%，对导弹/鱼雷/水雷额外伤害 | ⭐⭐⭐ |
| Missile Rack | FSD Interrupt | 命中后短暂禁用目标FSD | ⭐⭐⭐ |
| Torpedo Pylon | Reverberating Cascade | 穿透护盾直接伤害护盾生成器 | ⭐⭐ |
| All weapons | Oversized | 伤害+3%——永远不会错的基础选择 | ⭐⭐ |

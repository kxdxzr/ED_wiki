---
title: "Elite Dangerous 工程改造完整清单 — 核心内部模块"
type: reference
category: Core Internal Modules
date: 2026-07-23
source: "Inara.cz / Elite Dangerous Fandom Wiki / Community data (post-3.3 Engineering Overhaul)"
---

# 工程改造清单 卷一：核心内部模块 (Core Internal)

> **说明**: 自 Beyond Chapter Four (3.3) 工程改版以来，每级材料消耗固定（仅效果数值随机浮动）。`[Exp]` = 可用实验效果。

---

## 1. Power Plant（动力装置）

### Armoured（装甲强化）— G5: Hera Tani
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Integrity +40%, Heat Efficiency -4%, Power +4% | 1× Grid Resistors |
| G2 | Integrity +80%, Heat Efficiency -8%, Power +8% | 1× Grid Resistors, 1× Hybrid Capacitors |
| G3 | Integrity +120%, Heat Efficiency -12%, Power +12% | 1× Grid Resistors, 1× Hybrid Capacitors, 1× Electrochemical Arrays |
| G4 | Integrity +160%, Heat Efficiency -16%, Power +16% | 1× Hybrid Capacitors, 1× Electrochemical Arrays, 1× Polymer Capacitors |
| G5 | Integrity +200%, Heat Efficiency -20%, Power +20% | 1× Electrochemical Arrays, 1× Polymer Capacitors, 1× Military Grade Alloys |

**[Exp]**: Thermal Spread, Monstered

### Overcharged（过充）— G5: Hera Tani
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Power +12%, Heat Efficiency +5%, Integrity -10% | 1× Sulphur |
| G2 | Power +18%, Heat Efficiency +10%, Integrity -20% | 1× Sulphur, 1× Conductive Components |
| G3 | Power +26%, Heat Efficiency +15%, Integrity -30% | 1× Sulphur, 1× Conductive Components, 1× Electrochemical Arrays |
| G4 | Power +34%, Heat Efficiency +20%, Integrity -40% | 1× Conductive Components, 1× Electrochemical Arrays, 1× Polymer Capacitors |
| G5 | Power +42%, Heat Efficiency +25%, Integrity -50% | 1× Electrochemical Arrays, 1× Polymer Capacitors, 1× Military Grade Alloys |

**[Exp]**: Thermal Spread, Monstered, Stripped Down, Double Braced

### Low Emissions（低排放）— G5: Hera Tani
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Heat Efficiency -15%, Power -5% | 1× Iron |
| G2 | Heat Efficiency -30%, Power -10% | 1× Iron, 1× Grid Resistors |
| G3 | Heat Efficiency -45%, Power -15% | 1× Iron, 1× Grid Resistors, 1× Chemical Manipulators |
| G4 | Heat Efficiency -60%, Power -20% | 1× Grid Resistors, 1× Chemical Manipulators, 1× Conductive Ceramics |
| G5 | Heat Efficiency -75%, Power -25% | 1× Chemical Manipulators, 1× Conductive Ceramics, 1× Military Grade Alloys |

**[Exp]**: Thermal Spread, Monstered, Stripped Down, Double Braced

---

## 2. Thrusters（推进器）

### Dirty Drives（肮脏驱动）— G5: Professor Palin / Chloe Sedesi / Mel Brandon
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Optimal Multiplier +12%, Thermal Load +5% | 1× Specialised Legacy Firmware |
| G2 | Optimal Multiplier +19%, Thermal Load +10% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment |
| G3 | Optimal Multiplier +26%, Thermal Load +15% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment, 1× Mechanical Components |
| G4 | Optimal Multiplier +33%, Thermal Load +20% | 1× Mechanical Equipment, 1× Mechanical Components, 1× Modified Consumer Firmware |
| G5 | Optimal Multiplier +40%, Thermal Load +25% | 1× Mechanical Components, 1× Modified Consumer Firmware, 1× Pharmaceutical Isolators |

**[Exp]**: Drag Drives, Drive Distributors, Stripped Down, Double Braced, Thermal Spread

### Clean Drives（清洁驱动）— G5: Professor Palin / Chloe Sedesi
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Thermal Load -20%, Optimal Mass +5%, Power Draw +6% | 1× Specialised Legacy Firmware |
| G2 | Thermal Load -35%, Optimal Mass +5%, Power Draw +12% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment |
| G3 | Thermal Load -50%, Optimal Mass +5%, Power Draw +18% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment, 1× Conductive Components |
| G4 | Thermal Load -65%, Optimal Mass +5%, Power Draw +24% | 1× Mechanical Equipment, 1× Conductive Components, 1× Modified Consumer Firmware |
| G5 | Thermal Load -80%, Optimal Mass +5%, Power Draw +30% | 1× Conductive Components, 1× Modified Consumer Firmware, 1× Biotech Conductors |

**[Exp]**: Drag Drives, Drive Distributors, Stripped Down, Double Braced, Thermal Spread

### Reinforced（强化）— G5: Professor Palin / Chloe Sedesi
（增加 integrity，减少 thermal load，增加 mass）

### Drive Strengthening（驱动增强）

（仅增加 integrity）

---

## 3. Frame Shift Drive (FSD)（超空间引擎）

### Increased Range（增加跳跃距离）— G5: Felicity Farseer / Elvira Martuuk
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Optimal Mass +15%, Integrity -5%, Mass +3% | 1× Atypical Disrupted Wake Echoes |
| G2 | Optimal Mass +25%, Integrity -10%, Mass +6% | 1× Atypical Disrupted Wake Echoes, 1× Chemical Processors |
| G3 | Optimal Mass +35%, Integrity -15%, Mass +9% | 1× Atypical Disrupted Wake Echoes, 1× Chemical Processors, 1× Phosphorus |
| G4 | Optimal Mass +45%, Integrity -20%, Mass +12% | 1× Chemical Processors, 1× Phosphorus, 1× Datamined Wake Exceptions |
| G5 | Optimal Mass +55%, Integrity -25%, Mass +15% | 1× Phosphorus, 1× Datamined Wake Exceptions, 1× Arsenic |

**[Exp]**: Mass Manager（推荐4级以上FSD）, Deep Charge（推荐3级以下FSD）, Stripped Down, Double Braced, Thermal Spread

### Faster Boot Sequence（快速启动）— G5: Felicity Farseer / Elvira Martuuk
（减少FSD启动时间，不减少冷却时间）

### Shielded（护盾保护）— G5: Felicity Farseer / Elvira Martuuk
（增加FSD耐久性，减少被模块破坏的风险）

---

## 4. Life Support（生命维持系统）

### Lightweight（轻型化）— G4 max: Lori Jameson / G5: Etienne Dorn (Colonia)
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Mass -30%, Integrity -15% | 1× Iron |
| G2 | Mass -45%, Integrity -25% | 1× Iron, 1× Conductive Components |
| G3 | Mass -60%, Integrity -35% | 1× Iron, 1× Conductive Components, 1× Phase Alloys |
| G4 | Mass -75%, Integrity -45% | 1× Conductive Components, 1× Phase Alloys, 1× Proto Light Alloys |
| G5 | Mass -85%, Integrity -55% (Colonia only) | 1× Phase Alloys, 1× Proto Light Alloys, 1× Military Grade Alloys |

**[Exp]**: Stripped Down, Double Braced, Shielded, Reinforced

### Reinforced（强化）— G4 max: Lori Jameson
（增加 integrity 和 oxygen duration，增加 mass）

### Shielded（护盾保护）

（增加 integrity vs module damage）

---

## 5. Power Distributor（动力分配器）

### Charge Enhanced（充能增强）— G5: The Dweller / G5 (Colonia): Mel Brandon
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | SYS/ENG/WEP Recharge +10%, Capacity -1% | 1× Specialised Legacy Firmware |
| G2 | SYS/ENG/WEP Recharge +18%, Capacity -2% | 1× Specialised Legacy Firmware, 1× Grid Resistors |
| G3 | SYS/ENG/WEP Recharge +26%, Capacity -3% | 1× Specialised Legacy Firmware, 1× Grid Resistors, 1× Hybrid Capacitors |
| G4 | SYS/ENG/WEP Recharge +34%, Capacity -4% | 1× Grid Resistors, 1× Hybrid Capacitors, 1× Modified Consumer Firmware |
| G5 | SYS/ENG/WEP Recharge +42%, Capacity -5% | 1× Hybrid Capacitors, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Super Conduits, Cluster Capacitors, Stripped Down, Double Braced, Flow Control

### Engine Focused（引擎专注）— G5: The Dweller
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | ENG Recharge +16%, ENG Capacity +20%, SYS/WEP Recharge -1% | 1× Specialised Legacy Firmware |
| G2 | ENG Recharge +24%, ENG Capacity +30%, SYS/WEP Recharge -2% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment |
| G3 | ENG Recharge +32%, ENG Capacity +40%, SYS/WEP Recharge -3% | 1× Specialised Legacy Firmware, 1× Mechanical Equipment, 1× Hybrid Capacitors |
| G4 | ENG Recharge +40%, ENG Capacity +50%, SYS/WEP Recharge -4% | 1× Mechanical Equipment, 1× Hybrid Capacitors, 1× Modified Consumer Firmware |
| G5 | ENG Recharge +48%, ENG Capacity +60%, SYS/WEP Recharge -5% | 1× Hybrid Capacitors, 1× Modified Consumer Firmware, 1× Exquisite Focus Crystals |

**[Exp]**: Super Conduits, Cluster Capacitors, Stripped Down, Double Braced

### Weapon Focused（武器专注）— G5: The Dweller
### System Focused（系统专注）— G5: The Dweller
### High Charge Capacity（高容量）— G5: The Dweller

---

## 6. Sensors（传感器）

### Lightweight（轻型化）— G5: Lei Cheung / Juri Ishmaak / Lori Jameson / Bill Turner / Tiana Fortune
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Mass -30%, Integrity -15% | 1× Iron |
| G2 | Mass -45%, Integrity -25% | 1× Iron, 1× Hybrid Capacitors |
| G3 | Mass -60%, Integrity -35% | 1× Iron, 1× Hybrid Capacitors, 1× Phase Alloys |
| G4 | Mass -75%, Integrity -45% | 1× Hybrid Capacitors, 1× Phase Alloys, 1× Proto Light Alloys |
| G5 | Mass -85%, Integrity -55% | 1× Phase Alloys, 1× Proto Light Alloys, 1× Military Grade Alloys |

**[Exp]**: Stripped Down, Double Braced, Shielded

### Long Range（长距离）— G5: Lei Cheung / Juri Ishmaak / Lori Jameson / Bill Turner / Tiana Fortune
| Grade | 效果 | 材料 |
|-------|------|------|
| G1 | Range +12%, Mass +10%, Power Draw +3% | 1× Iron |
| G2 | Range +24%, Mass +15%, Power Draw +6% | 1× Iron, 1× Hybrid Capacitors |
| G3 | Range +36%, Mass +20%, Power Draw +9% | 1× Iron, 1× Hybrid Capacitors, 1× Focus Crystals |
| G4 | Range +48%, Mass +25%, Power Draw +12% | 1× Hybrid Capacitors, 1× Focus Crystals, 1× Refined Focus Crystals |
| G5 | Range +60%, Mass +30%, Power Draw +15% | 1× Focus Crystals, 1× Refined Focus Crystals, 1× Exquisite Focus Crystals |

**[Exp]**: Stripped Down, Double Braced, Shielded

### Wide Angle（广角）

（增加扫描弧宽度，减少范围）

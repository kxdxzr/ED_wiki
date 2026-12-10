# /raw/ship/ — Elite Dangerous Ship Database

**Source**: EDSY (edsy.org) eddb.js — 49 ships last modified 2026-10-21; Copperhead added from the 2026-12-06 snapshot
**Extraction date**: 2026-11-07
**Total ships**: 50 (16 Small + 22 Medium + 12 Large)

## File Structure

- `_index.json` — All 50 ships with complete stats (sorted by class then cost)
- `_by_class.json` — Ships grouped by landing pad size (keys: 1/2/3)
- `_by_size.json` — Legacy alias of `_by_class.json` (same grouping, kept for compatibility)
- `{ShipName}.json` — Individual ship files with full data (including stock loadout)

## Data Fields Per Ship

| Field | Description |
|-------|------------|
| id | EDSY internal ID |
| fdname | Frontier Developments internal name |
| name | In-game display name |
| stype | Ship role: mp=Multipurpose, co=Combat, ex=Exploration, fr=Freighter, pa=Passenger, mi=Mining, sh=Capital |
| class | Landing pad size: 1=Small, 2=Medium, 3=Large |
| cost | Base hull cost (Cr) |
| retail | Retail cost with stock modules (Cr) |
| topspd | Top speed (m/s) |
| bstspd | Boost speed (m/s) |
| mnv | Maneuverability rating |
| shields | Base hull shield attribute (before stock shield-generator mass curve) |
| armour | Base hull armour (before bulkhead hull boost) |
| mass | Hull mass (T) |
| heatcap | Heat capacity |
| hardness | Armour hardness rating |
| masslock | Mass Lock Factor |
| crew | Maximum crew seats |
| slots | Slot configuration: hardpoint[], utility[], component[] (core internals), military[], internal[] |
| stock | Stock loadout: slot-group arrays of module IDs from `/raw/module/` |
| slotnames | Optional internal slot names (raw EDSY labels; for a few recently rebalanced ships these labels can lag behind `slots.internal`, so treat `slots.internal` as authoritative) |
| reserved | Fixed slots that only accept certain module types (e.g. fuel tank/cargo rack/passenger cabin) |

## Slot Configuration

`component[]` array maps to core internals in order:
1. Bulkheads (Armour)
2. Power Plant
3. Thrusters
4. Frame Shift Drive
5. Life Support
6. Power Distributor
7. Sensors
8. Fuel Tank

## 装甲价格

- `_bulkheads.json` — 50 艘船的五种 Bulkheads（Copperhead 取 2026-12-06 快照） 价格（Lightweight / Reinforced / Military / Mirrored / Reactive），提取自 EDSY `eddb.js`（Last-Modified 2026-11-11）。
- 装甲与船体绑定，同一型号在不同船上价格不同；`lightweight` 为随船默认（0 Cr），其余为整件购入价。
- Anaconda Mk II 与 Caspian Explorer 使用 Mk II Ablative 系列，`reinforced`/`military`/`mirrored`/`reactive` 取该系列对应等级；`ablativeLightweight` 为付费的 Mk II Ablative Lightweight Alloy。

## Fandom 描述性补充

- `_fandom_supplement.json` — 原 49 艘船的制造商（Copperhead 暂无补充）、生产年份、尺寸、座位数、资料片要求、SCO 优化、游戏内描述等描述性字段。
- `FANDOM-SUPPLEMENT.md` — 字段说明、覆盖缺口和权威性规则。
- Fandom 的速度、护盾、装甲、质量、跳跃、货舱等数值**不导入**；这些字段以本目录的 EDSY 数据为准。
- `seats` 与 EDSY `crew`、`landingPad` 与 EDSY `class` 已对照，原 49 艘无冲突；Copperhead 无 Fandom 补充。

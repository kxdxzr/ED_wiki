# /raw/ship/ — Elite Dangerous Ship Database

**Source**: EDSY (edsy.org) eddb.js — last modified 2026-10-21
**Extraction date**: 2026-11-07
**Total ships**: 49 (16 Small + 21 Medium + 12 Large)

## File Structure

- `_index.json` — All 49 ships with complete stats (sorted by class then cost)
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

## Fandom 描述性补充

- `_fandom_supplement.json` — 49 艘船的制造商、生产年份、尺寸、座位数、资料片要求、SCO 优化、游戏内描述等描述性字段。
- `FANDOM-SUPPLEMENT.md` — 字段说明、覆盖缺口和权威性规则。
- Fandom 的速度、护盾、装甲、质量、跳跃、货舱等数值**不导入**；这些字段以本目录的 EDSY 数据为准。
- `seats` 与 EDSY `crew`、`landingPad` 与 EDSY `class` 已对照，本次 49 艘无冲突。

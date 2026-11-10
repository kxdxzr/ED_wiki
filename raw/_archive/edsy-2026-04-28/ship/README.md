# /raw/ship/ — Elite Dangerous Ship Database

**Source**: EDSY (edsy.org) eddb.js — last modified 2026-04-28
**Extraction date**: 2026-07-24
**Total ships**: 48 (16 Small + 21 Medium + 11 Large)

## File Structure

- `_index.json` — All 48 ships with complete stats (sorted by class then cost)
- `_by_class.json` — Ships grouped by landing pad size (keys: 1/2/3)
- `{ShipName}.json` — Individual ship files with full data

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
| shields | Base shield strength (MJ) |
| armour | Base armour rating |
| mass | Hull mass (T) |
| heatcap | Heat capacity |
| hardness | Armour hardness rating |
| masslock | Mass Lock Factor |
| crew | Maximum crew seats |
| slots | Slot configuration: hardpoint[], utility[], component[] (core internals), military[], internal[] |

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

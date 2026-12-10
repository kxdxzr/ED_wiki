# /raw/module/ — Elite Dangerous Module Database

**Source**: EDSY (edsy.org) eddb.js — 主体 last modified 2026-10-21; 7 new variants (FSD Destabiliser ×3, 5D Mk II Cargo Rack, Emissions Sink Stabiliser, Manifest Scan Neutraliser, Scanner Scrambler) added from the 2026-12-06 snapshot
**Extraction date**: 2026-11-07
**Total module variants**: 958 across 68 module types（另有 `isbs.json` 保留 3 个已内置化的 Discovery Scanner 旧变体）

> `hidden: 1` 的隐藏模块不入库——2026-12-02 从单类文件与 `_index.json`/`_by_type.json` 中移除 21 个，随后按用户决定恢复其中 7 个并去掉 `hidden` 标记：5 个 Mk II Ablative 装甲（Anaconda Mk II / Caspian Explorer 船专属）+ Anti-Corrosion Cargo Rack (Cap: 32/64)（社区目标奖励）。其余 14 个（Cap: 4 防腐货舱、Vessel/PVH 机库的船专属副本、Limpet Control）保持移除。后续抓取 EDSY 数据时同样需过滤隐藏模块，再按此例外清单恢复。

## File Structure

- `_index.json` — All modules grouped by type (mtype)
- `_by_type.json` — Same grouping, retained for compatibility
- `{mtype}.json` — Individual module type files, sorted by class/rating

> Since the 2026-11-07 refresh, individual files contain the full EDSY module record (all non-null fields), including type-specific stats such as damage/ammo, shield-generator mass curves, FSD parameters, cargo capacity, fuel capacity, and slot restrictions.

## Power Fields

- `pwrdraw` — Power Draw in MW: continuous load on the power plant (PP).
- `distdraw` — Distributor Draw in MW: WEP capacitor draw per shot, or per second for beam weapons. Present on hardpoints (`h*`), Chaff (`ucl`), and heat-sink launchers (`uhsl`).
- `genpwr` — shield-generator Distributor Draw in MW: SYS capacitor draw to recharge one shield unit (`isg` only).
- EDSY's `eps` (MW/s) is derived as `distdraw × rof` and is not stored.

Do not treat `pwrdraw` and `distdraw` as the same attribute.

## Module Type Codes (mtype)

### Core Internals
| mtype | Name | Variants |
|-------|------|----------|
| cpp | Power Plant / Guardian Hybrid Power Plant | 42 |
| ct | Thrusters / Enhanced Performance Thrusters / Mk II variants | 39 |
| cfsd | Frame Shift Drive | 30 |
| cfsdo | Frame Shift Drive (SCO) / Mk II SCO FSD | 36 |
| cls | Life Support | 40 |
| cpd | Power Distributor / Guardian Hybrid Power Distributor | 48 |
| cs | Sensors | 40 |
| cft | Fuel Tank | 8 |
| cbh | Bulkheads / Armour | 10 |
| cch | Cargo Hatch | 1 |

### Optional Internals
| mtype | Name | Variants |
|-------|------|----------|
| isg | Shield Generator / Bi-Weave / Prismatic | 55 |
| iscb | Shield Cell Bank | 40 |
| iafmu | Auto Field-Maintenance Unit | 40 |
| usb | Shield Booster | 5 |
| isrp | Guardian Shield Reinforcement | 10 |
| ihrp | Hull Reinforcement Package | 20 |
| imrp | Module Reinforcement Package | 20 |
| imahrp | Meta-Alloy Hull Reinforcement | 10 |
| ifs | Fuel Scoop | 40 |
| ifsdb | Guardian FSD Booster | 5 |
| iss | Detailed Surface Scanner | 1 |
| icr | Cargo Rack | 17 |
| ir | Refinery | 20 |
| isbs | Discovery Scanner (Basic/Intermediate/Advanced) — legacy, now built-in | 3 |
| ifsdi | Frame Shift Drive Interdictor | 20 |
| iex | Experimental Weapon Stabiliser / Emissions Sink Stabiliser | 3 |
| iclc | Collector Limpet Controller | 20 |
| iplc | Prospector Limpet Controller | 20 |
| irlc | Repair Limpet Controller | 20 |
| iftlc | Fuel Transfer Limpet Controller | 20 |
| ihblc | Hatch Breaker Limpet Controller | 20 |
| idlc | Decontamination Limpet Controller | 4 |
| inlc | Recon Limpet Controller | 4 |
| islc | Research Limpet Controller | 1 |
| imlc | Multi Limpet Controllers (6 types) | 11 |
| ipc | Passenger Cabin | 23 |
| ipvh | Planetary Vehicle Hangar | 12 |
| ifh | Vessel Hangar (Fighter Bay) | 6 |
| ifa | Flight Assist | 3 |

### Utility Mounts
| mtype | Name | Variants |
|-------|------|----------|
| ukws | Kill Warrant Scanner | 5 |
| ufsws | Frame Shift Wake Scanner | 5 |
| ucs | Manifest Scanner | 5 |
| upwa | Pulse Wave Analyser | 5 |
| ucl | Chaff Launcher | 1 |
| uec | Electronic Countermeasure | 1 |
| upd | Point Defence | 1 |
| uhsl | Heat Sink Launcher / Caustic Sink | 2 |
| uex | Xeno Scanner / SFN / Pulse Neutraliser / Manifest Scan Neutraliser / Scanner Scrambler | 7 |

### Weapons (Hardpoints)
| mtype | Name |
|-------|------|
| hpl | Pulse Laser / Pulse Disruptor |
| hul | Burst Laser / Cytoscrambler |
| hel | Beam Laser / Retributor |
| hmc | Multi-cannon / Advanced MC / Enforcer |
| hc | Cannon / Concord Cannon |
| hfc | Fragment Cannon / Pacifier |
| hrg | Rail Gun / Imperial Hammer |
| hpa | Plasma Accelerator / Advanced PA / Mk II |
| hmr | Missile Rack / Seeker / Advanced / Pack-Hound / FSD Disrupter |
| htp | Torpedo Pylon |
| hm | Mine Launcher / Shock Mine / FSD Destabiliser Mine Launcher |
| hmtl | Mining Laser / Mining Lance / Abrasion Blaster |
| hmtm | Seismic Charge / Sub-surface Missile / Extraction Missile / Mining Volley Repeater |
| hexgg | Guardian Gauss Cannon |
| hexgp | Guardian Plasma Charger |
| hexgs | Guardian Shard Cannon |
| hextp | Guardian Nanite Torpedo |
| hexxc | AX Multi-Cannon / Enhanced AX MC |
| hexxm | AX Missile Rack / Enhanced AX MR |
| hex | Remote Release Flak / Flechette / Enzyme Missile |
| hexsc | Shock Cannon |

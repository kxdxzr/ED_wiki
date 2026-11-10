---
tags: [entity, modules, outfitting, engineering]
type: entity
---

# 飞船模块目录 (Modules)

## 概述

本页是本地 EDSY 模块数据库的 wiki 目录，覆盖 **965 个模块变体 / 68 个模块类型**（含标准、Guardian、AX、势力专属与预工程变体）。模块数值来自 EDSY `eddb.js`（Last-Modified 2026-10-21，提取日期 2026-11-07），是**未工程改造的 stock 数值**；工程改造后的数值请用 EDSY 配船器计算。

[[modules]] · [[modules-core]] · [[modules-optional]] · [[modules-weapons]] · [[modules-utility]]

## 分类统计

| 分类 | 页面 | 类型数 | 变体数 |
|------|------|-------:|-------:|
| 核心内部模块 (Core Internals) | [[modules-core]] | 10 | 294 |
| 可选内部模块 (Optional Internals) | [[modules-optional]] | 27 | 477 |
| 功能挂载 (Utility Mounts) | [[modules-utility]] | 10 | 35 |
| 武器挂载 (Hardpoints) | [[modules-weapons]] | 21 | 159 |
| **合计** | — | **68** | **965** |

> `raw/module/isbs.json` 另存 3 个已内置化的 Discovery Scanner 旧变体，不计入上表的 965/68；它们保留用于历史配船解析。

## 类型索引

| 代码 | 类型 | 分类 | 变体数 |
|------|------|------|-------:|
| `cpp` | Power Plant（发电厂） | 核心内部模块 | 42 |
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
| `ifs` | Fuel Scoop（燃料勺） | 可选内部模块 | 40 |
| `ifsdb` | Guardian FSD Booster（守护者 FSD 助推器） | 可选内部模块 | 5 |
| `iss` | Detailed Surface Scanner（详细表面扫描仪） | 可选内部模块 | 1 |
| `icr` | Cargo Rack（货架） | 可选内部模块 | 17 |
| `ir` | Refinery（精炼机） | 可选内部模块 | 20 |
| `ifsdi` | Frame Shift Drive Interdictor（FSD 拦截器） | 可选内部模块 | 20 |
| `iex` | Experimental Weapon Stabiliser（实验武器稳定器） | 可选内部模块 | 2 |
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
| `ifa` | Docking Computer / Supercruise Assist（停靠电脑 / 超巡航辅助） | 可选内部模块 | 3 |
| `usb` | Shield Booster（护盾增强器） | 功能挂载 | 5 |
| `ukws` | Kill Warrant Scanner（赏金扫描仪） | 功能挂载 | 5 |
| `ufsws` | Frame Shift Wake Scanner（FSD 尾流扫描仪） | 功能挂载 | 5 |
| `ucs` | Manifest Scanner（货单扫描仪） | 功能挂载 | 5 |
| `upwa` | Pulse Wave Analyser（脉冲波分析仪） | 功能挂载 | 5 |
| `ucl` | Chaff Launcher（干扰箔发射器） | 功能挂载 | 1 |
| `uec` | Electronic Countermeasure（电子对抗） | 功能挂载 | 1 |
| `upd` | Point Defence（点防御） | 功能挂载 | 1 |
| `uhsl` | Heat Sink Launcher（散热片发射器） | 功能挂载 | 2 |
| `uex` | Xeno Scanner / Neutraliser（异形扫描仪 / 中和器） | 功能挂载 | 5 |
| `hpl` | Pulse Laser（脉冲激光） | 武器挂载 | 12 |
| `hul` | Burst Laser（爆裂激光） | 武器挂载 | 12 |
| `hel` | Beam Laser（光束激光） | 武器挂载 | 12 |
| `hmc` | Multi-cannon（多管机炮） | 武器挂载 | 14 |
| `hc` | Cannon（加农炮） | 武器挂载 | 12 |
| `hfc` | Fragment Cannon（碎片炮） | 武器挂载 | 10 |
| `hrg` | Rail Gun（磁轨炮） | 武器挂载 | 3 |
| `hpa` | Plasma Accelerator（等离子加速器） | 武器挂载 | 5 |
| `hmr` | Missile Rack（导弹架） | 武器挂载 | 10 |
| `htp` | Torpedo Pylon（鱼雷发射器） | 武器挂载 | 3 |
| `hm` | Mine Launcher（水雷发射器） | 武器挂载 | 3 |
| `hmtl` | Mining Laser（采矿激光） | 武器挂载 | 8 |
| `hmtm` | Sub-surface Missile / Seismic Charge（次表面导弹 / 震爆炸药） | 武器挂载 | 7 |
| `hexgg` | Guardian Gauss Cannon（守护者高斯炮） | 武器挂载 | 2 |
| `hexgp` | Guardian Plasma Charger（守护者等离子充能器） | 武器挂载 | 6 |
| `hexgs` | Guardian Shard Cannon（守护者碎片炮） | 武器挂载 | 6 |
| `hextp` | Guardian Nanite Torpedo（守护者纳米鱼雷） | 武器挂载 | 2 |
| `hexxc` | AX Multi-cannon（AX 多管机炮） | 武器挂载 | 10 |
| `hexxm` | AX Missile Rack（AX 导弹架） | 武器挂载 | 8 |
| `hex` | Remote Release / Enzyme（遥控释放 / 酶导弹） | 武器挂载 | 5 |
| `hexsc` | Shock Cannon（震荡炮） | 武器挂载 | 9 |

## 如何读表

- **级别 (Class)**：模块尺寸 0-8，越大通常越重、越强、越贵；飞船槽位只能安装同级或更小的模块。功能挂载通常为 Class 0。
- **评级 (Rating)**：A-E 为常规评级，A 通常最佳、E 最便宜；I/H 等为特殊或固定评级。
- **价格 (Cr)**：EDSY 记录的模块基础价格，不含工程改造与势力专属折扣。
- **功耗 (MW)**：模块占用的电力；配装时总功耗不能超过发电厂输出。
- **质量 (t)**：模块质量，影响跳跃距离与推进性能。
- **武器挂点**：固定（F）伤害最高、万向（G）自动追踪、炮塔（T）自动开火但伤害最低。
- **总弹药**：包含弹匣与备弹；能量武器通常为 `—`。

## 数据口径

- 模块数值为 **stock（未工程改造）** 数据；工程改造后的属性、实验效果与材料消耗见 [[engineering]]。
- 模块名称保留游戏内英文名；类型名提供中英对照。
- 势力专属模块（如 Pacifier、Imperial Hammer、Prismatic Shield Generator）与预工程模块按 EDSY 记录列入对应类型。
- 与游戏内当前版本冲突时，以游戏内 outfitting 界面为准；EDSY 数据可能随版本更新。
- 原始数据：`raw/module/_index.json`、`raw/module/_by_type.json`、`raw/module/{mtype}.json`；字段说明见 `raw/module/README.md`。

## 相关页面

- [[ships]] — 49 艘飞船的属性与槽位
- [[engineering]] — 模块工程改造、实验效果与材料
- [[ship-operations]] — 飞船操作与配装基础
- [[mining]] — 采矿激光、无人机控制器与精炼机
- [[anti-xeno]] — Guardian/AX 武器与功能模块
- [[modules-core]]、[[modules-optional]]、[[modules-weapons]]、[[modules-utility]]

---
tags: [entity, signals, exploration, materials, combat]
type: entity
---

# 信号源 (Signal Sources)

## 概述

**System Signal Source（星系信号源）** 是超巡中可被选为目标、飞过去的遭遇点。它通常意味着普通空间里至少有一艘船或人造物体；信号名称本身就提示了那里有什么船、在做什么。**Unidentified Signal Source（USS，不明信号源）** 是其中一个子类：必须先锁定并扫描，才会显示具体类型。

信号源有**威胁等级（Threat）0–9**：0 基本无害，9 极度危险。威胁等级是内容强度的粗略提示，不是绝对保证——同类型信号也可能刷出不同船型。

自 Beyond 3.3（2018-12）起，USS 是**半持久**对象：生成后会在原地保留一段时间，锁定后 HUD 会显示倒计时。USS 对每个玩家/实例独立；别人看不到你的 USS，但可以在你跳进去后跟随你的低能尾流信号进入。

## 刷新规则

USS 可出现在有人空间任何位置，偶尔也出现在无人星系；人口和交通流量越高，刷新越频繁。具体类型由以下因素决定：

- 星系归属（联邦/帝国/独立）
- 星系状态（经济繁荣（Boom）、战争（War）、瘟疫爆发（Outbreak）、内乱（Civil Unrest）等）
- 星系治安（Anarchy/Low/Medium/High）
- 所在空间区域

### 三种空间区域

| 区域 | 判定 | 特点 |
|------|------|------|
| Deep Space（深空） | 不在 Sphere of Influence、也不在 Shipping Lane 的任何空间 | 最快进入方式：从主星沿垂直于轨道面的方向飞约 200 ls |
| Shipping Lane（航道） | 从到达点到有人地点之间的常用路线 | 商船、海盗、客船多；NPC 流量大 |
| Sphere of Influence（SOI，影响球） | 天体或空间站周围、以该对象命名的区域 | 大小取决于质量；可着陆天体周围包含 Orbital Cruise 区域 |

> 扫描星系的 **Nav Beacon** 可以“催生”信号源：如果当前没有 HGE，扫描导航信标有时会让它出现。

### NHSS（非人类信号源）的刷新区域

NHSS 属于 USS，但**不是全银河均匀随机**——它集中在八角势力范围与历史事件发生过的星系（Fandom《Non-Human Signal Source》、AXI Wiki、NEWP 2026-11）：

| 区域 / 星系 | 口径 |
|------|------|
| **Pleiades（昴星团）** | Merope 周围约 **175 ly**；AXI 推荐 **Asterope、Sterope II、Merope**。**Asterope 始终有大量 NHSS**，多在主星与空间站周围；Sterope II 适合打 Hydra |
| **Coalsack（煤袋星云）** | Musca Dark Region PJ-P B6-1 周围约 **60 ly**；推荐 Musca Dark Region HM-V c2-17，高威胁 NHSS 密度高。**附近星系内/邻近没有空间站**，实际做法是把**舰队航母（Fleet Carrier）开过去当前进基地**，用于维修、补给弹药与 limpet、重整装备和存货；**这不是进入门槛**，普通船也能去，只是补给不便。材料商人在约 30 ly 内 |
| **Witch Head（女巫头星云）** | Witch Head Sector IR-W C1-9 周围约 **75 ly**；Odyssey 有性能问题报告 |
| **California（加州星云）** | HIP 18390 周围约 **100 ly**；目前唯一已知 AXCZ 区域 |
| **Deciat 等** | 有八角地面遗迹、或历史上发生过重大八角事件的星系也会刷 NHSS |
| **The Zoo（Pleiades Sector MI-S b4-0）** | 过去以「保证刷单体 Hydra」闻名；殖民后成为 AXI / XSF 总部，**现在几乎没有 NHSS**（旧攻略已过时） |

> **「固定」要分清两种**：① 上述星系/区域是**稳定高概率刷新点**，但单个 NHSS 本身是动态的，出现后约 **30 分钟**内消失，不是永久钉在某个坐标；② **真正静态**的是永久遇险呼叫 / 受损巨舰，可反复刷出拦截机、重登刷新——那是静态 POI，不是 NHSS。另外带 **Salvage（残骸罐）图标**的 NHSS 是「保证单体拦截机」实例（Threat 5–8），同样不是固定坐标。详见 [[anti-xeno]]、[[thargoid-combat-mechanics]]。

**已知静态 Distress Call / Megaship 点位**（AX 手册 2 册，社区记录）：**HR 1185**（昴宿，常驻遇险呼叫，刷多八角 / 单 Hydra）、**Wolf 636**（两处常驻，气泡内最合适）、**Delphi**（一处）、**Kamadhenu**（受损巨舰）、**Lwalama AB 2**、**LTT 8517 A**、**Merope 3 A**；**Deciat / Gree** 的受损巨舰同上。各点位刷出的八角种类分布见下节。

### 遇险呼叫抽样：HR 1185（社区统计）

CMDR Avasa Siuu 与 CMDR Maligno 在 **HR 1185** 的常驻遇险呼叫重登约 **800 次**，统计该点三个出生点位刷出的八角（AX 手册 4 册 10 号文）：

| 八角 | 1 号点 | 2 号点 | 3 号点 | 合计 | 各点占比 |
|:--|--:|--:|--:|--:|:--|
| Cyclops | 82 | 10 | 0 | 92 | 89.13% / 10.87% / 0 |
| Basilisk | 49 | 14 | 0 | 62 | 79.03% / 22.58% / 0 |
| Medusa | 25 | 13 | 4 | 42 | 59.52% / 30.95% / 9.52% |
| Hydra | 1 | 0 | 12 | 13 | 7.69% / 0 / 92.31% |

**双八角组合**（占全部 800 次重登的比例）：

| 组合 | 概率 | 例数 |
|:--|--:|--:|
| Medusa + Cyclops | 2.38% | 19 |
| Basilisk + Cyclops | 2.13% | 17 |
| Cyclops + Cyclops | 1.13% | 9 |
| Basilisk + Basilisk | 0.75% | 6 |
| Hydra + Cyclops | 0.63% | 5 |
| Medusa + Basilisk | 0.63% | 5 |
| Medusa + Medusa | 0.50% | 4 |
| Hydra + Basilisk | 0.25% | 2 |
| Hydra + Hydra | 0.13% | 1 |
| Hydra + Medusa | 0.00% | 0 |

结论（原作者口径）：

- 八角每升高一级，出现频率下降约 **5–6%**；不考虑拼凑 instance 时，约 **40%** 的重登至少能看到一只八角。
- **低级八角（Cyclops / Basilisk）只在 1、2 号点位**，**高级八角（Medusa / Hydra）集中在 2、3 号点位**；2 号点位以低级为主，3 号点位高级占比更高。
- **PG / Solo / Open 的生成率没有差别**（未测 Open，但 PG 与 Solo 一致，作者认为可外推）。
- `Hydra + Medusa` 记为 0.00% 是**样本没抽到**，不是真为 0——有玩家报告刷出过。

> ⚠️ 该抽样针对 **HR 1185 这一处** 2020 年代初的遇险呼叫，点位编号与生成率不保证在其他遇险呼叫或当前版本复现。

### NHSS 威胁等级 → 内容物（AX 手册社区口径）

| 威胁等级 | 内容 | 备注 |
|:---|:---|:---|
| Threat 2 | 1× Thargoid Probe | 无八角 |
| Threat 3 | 2× Scout（小飞碟） | 无八角 |
| Threat 4 | 4–7× Scout，或 1–2× 人类飞船 + 4–7× Scout | 一般 4× |
| Threat 5 | 1× Cyclops 或 4–8× Scout | — |
| Threat 6 | 1× Basilisk 或 1× Cyclops + 4× Scout | — |
| Threat 7 | 1× Medusa 或 1× Basilisk + 4× Scout | — |
| Threat 8 | 1× Hydra 或 1× Medusa + 4× Scout | 昴宿 T8 只出 Medusa + 4 Scout |
| Threat 9 | 1× Hydra + 4× Scout | 单独 Hydra 旧记录仅女巫头 |

> Threat 5–9 的变体区间与 wiki 现行口径吻合；**T2/T3/T4 是纯物件 / 飞碟档**。Meta-Alloys 来自藤壶森林（Barnacle Forest），**无腐蚀性、可放普通货舱**，T5–T7 NHSS 也有小概率产出；Maia 的 Darnielle's Progress 约每 10 分钟可买 1 个。详见 [[thargoid-combat-mechanics]]、[[ax-advanced-tactics]]。

#### 内容物频数（昴宿抽样，社区统计）

AXI 社区在**昴宿**按威胁等级抽样统计各内容物的出现率（AX 手册 2 册 2 号文）。样本：T3 30 / T4 100 / T5 120 / T6 202 / T7 100 / T8 30 / T9 30 例。

| 内容物 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Scouts（4–7） | 100.0% | 19.0% | 10.0% | 2.0% | 0 | 0 | 0 |
| Scout Swarm（12+） | 0 | 8.0% | 5.0% | 44.1% | 0 | 0 | 0 |
| Scouts + Interceptor | 0 | 0 | 0 | 16.3% | 39.0% | 100.0% | 100.0% |
| Scouts + NPC | 0 | 73.0% | 0 | 0 | 0 | 0 | 0 |
| Solo Interceptor | 0 | 0 | 60.0% | 29.2% | 33.0% | 0 | 0 |
| Solo Interceptor + Probe | 0 | 0 | 1.7% | 1.5% | 7.0% | 0 | 0 |
| Solo Interceptor + Sensor | 0 | 0 | 6.7% | 1.5% | 12.0% | 0 | 0 |
| Empty | 0 | 0 | 14.2% | 3.5% | 6.0% | 0 | 0 |
| Empty + Sensor | 0 | 0 | 0.8% | 2.0% | 2.0% | 0 | 0 |
| Empty + Probe | 0 | 0 | 1.7% | 0 | 1.0% | 0 | 0 |
| Empty + Probe + Sensor | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **实例总数** | 30 | 100 | 120 | 202 | 100 | 30 | 30 |

按物件汇总（有该物件的实例占比）：**拦截机** T5 68.3% / T6 48.5% / T7 91.0% / T8 100% / T9 100%；**探针** T5 3.3% / T6 1.5% / T7 8.0%；**传感器** T5 7.5% / T6 3.5% / T7 14.0%。

- **T8 / T9 在昴宿 100% 出「Scouts + Interceptor」**，没有例外样本，与「昴宿 T8 = Medusa + 4 Scout、T9 = Hydra + 4 Scout」的说法一致。
- **T4 有 73% 是「Scouts + NPC」**（人类飞船混在小飞碟里），纯飞碟只占 19%。
- **T6 内容最杂**：44.1% 是 12+ 的大虫群，29.2% 单体拦截机，16.3% 拦截机带虫群。

> ⚠️ 这是**抽样统计**，不是生成规则；同一星系不同时期分布会变，且抽样属于 Incursion/Infestation 尚存的时代，当前版本不要按比例精确推算。

抽样表与上面的**威胁等级表有两处细节对不上**（原表照录，未强行调和）：

1. **T3**：威胁表写「2× Scout」，抽样表的行标签却是「Scouts（4–7）」且 T3 列 30/30 = 100%。独立社区口径（Fandom / AXT 讨论）仍是 **T3 = 2 只 Scout**，所以该行在 T3 列应理解为「有 Scout」，**不表示真有 4–7 只**——抽样没区分 2 只还是 4–7 只。
2. **T5**：威胁表写「4–8× Scout」，抽样里却有 **5% 的 12+ 虫群**（另有 14.2% 空实例）。要么当时存在 12 只变体，要么作者按当时的刷怪口径分级，两种解释都无法从原表确认。

## USS 类型

| 名称 | 类型 | 威胁 | 内容与用途 |
|------|------|------|------------|
| Ceremonial Comms | USS | 0 | 婚礼/葬礼包船，非敌对；可听公共频道消息 |
| Combat Aftermath | USS | 0–1 | 残骸场 + 制造材料；与星系状态/治安无关 |
| Convoy Dispersal Pattern | USS | 0–4 | 运输船队临时降入普通空间；海盗的肥羊 |
| Degraded Emissions | USS | 0–4 | 最常见的信号之一；内容杂，可能是回收任务现场 |
| Distress Call | USS | 0–9 | 随机内容，通常是遇险 NPC；是 Weapons Fire 的变体，可作暗杀任务目标 |
| Encoded Emissions | USS | 0 | 制造材料 + 编码材料 |
| High Grade Emissions | USS | 0 | 稀有/极稀有制造材料；详见下文 HGE 表 |
| Mission Target | USS | 0–4 | 任务目标；通常只在接受任务后出现 |
| Non-Human Signal Source | USS | 0–9 | Thargoid 遭遇；威胁等级对应不同变体 |
| Pirate Activity Detected | 事件 | 5–7 | Civil Unrest 星系出现；多艘重武装海盗，可能带工程改造 |
| Search and Rescue Patrol | USS | 0 | 装备 Fuel Transfer Limpet 的巡逻船，可给没油的船加油 |
| Weapons Fire | USS | 1–5 | 主要是海盗；也可能有安保舰和中性船 |

> **SSS / 命名信号**：Cruise Ship、Seeking Foods、Seeking Meds 等在 Fandom 表中标为 SSS，指有明确名称的系统信号源，不需要先扫描解锁类型；不要与已移除的强信号源（Strong Signal Source）混淆。

## 固定与事件信号

| 名称 | 类型 | 说明 |
|------|------|------|
| Nav Beacon | 持久 | 有人星系主星附近；商船、海盗、安保、赏金猎人混流 |
| Resource Extraction Site | 持久 | 行星环内；矿工、海盗、安保；赏金狩猎主场（见 [[bounty-hunting]]） |
| Hotspot | 持久 | 行星环内的高浓度矿区；可爆破 motherlode |
| Megaship | 持久/主力舰 | 可打捞货物、数据、材料；不显示在系统图 |
| Tourist Beacon | 持久 | 旅游信标；提供历史/景点文本 |
| Listening Post | 持久 | 深空监听站；播放音频信息 |
| Unregistered Comms Beacon | 持久 | 未注册通讯信标（自动通讯卫星）；定时播放**加密音频**，多在整点、部分在 15/30/45 分；导航面板 1000 ls 内可见，脱离超巡后靠近 **500 m** 内锁定接收，不可扫描。**广播内容多与社区解谜/剧情谜题相关**——Formidine Rift / Conflux 的 Dynasty 信标（Keyed Caesar 密钥 `EXODUS`）、Sol/Achenar/Gateway 数字信标谜题、Nommai / Pirate Trader 等（Canonn Codex），不是普通背景音效 |
| Debris Field | 持久 | 残骸场；可打捞 |
| Notable Stellar Phenomena | 持久 | 独特有机/无机天体；可扫 Codex |
| Experimental Habitat | 持久 | 人造 NSP 变体；内部实体不能扫 Codex |
| Conflict Zone | 事件 | War/Civil War 战场；战斗债券（见 [[conflict-zones]]） |
| AX Conflict Zone | 事件 | **加州星云（当前唯一已知 AXCZ 区域）**；Thargoid 连续波次。旧版「Incursion 入侵星系」说法已过时（入侵为废弃状态） |
| Convoy Beacon | 事件 | 被拦截/攻击的贸易船队 |
| Crime Sweep | Powerplay | Arissa Lavigny-Duval 扩张专属冲突区 |
| Military Strike | Powerplay | Zachary Hudson / Denton Patreus 扩张专属冲突区 |
| Resistance Pocket | Powerplay | Archon Delaine 扩张专属冲突区 |
| Violent Protest | Powerplay | Simguru Pranav Antal 扩张专属冲突区 |
| Armed Revolt | Powerplay | Yuri Grom 专属冲突区 |
| Salvageable Wreckage | 事件 | 可打捞的货柜残骸 |
| Rogue Signal Source | 事件 | 最远 3 ly 可见；后来演变为 Thargoid Maelstrom |
| Seeking Foods | 命名信号 | Famine 星系；出售 Food Cartridges |
| Seeking Meds | 命名信号 | Outbreak 星系；出售 Basic Medicines |
| Seeking Weapons | 持久 | War/Civil War 附近；出售武器 |
| Cruise Ship | 命名信号 | 航道上的客船 |

## 高规格排放（High Grade Emissions，HGE）

HGE 是刷 **G4/G5 制造材料**的核心信号源：威胁 0，现场只有漂浮材料和偶尔一艘非敌对船（会自行离开）。掉落由**信号所属派系的归属与状态**决定：

| 归属/状态 | 主要 G5 材料 |
|-----------|--------------|
| 联邦星系 | Core Dynamics Composites、Proprietary Composites |
| 帝国星系 | Imperial Shielding |
| Civil Unrest | Improvised Components |
| War / Civil War | Military Grade Alloys、Military Supercapacitors |
| Boom / Expansion | Proto Heat Radiators、Proto Light Alloys、Proto Radiolic Alloys |
| Outbreak + 人口 > 1,000,000 | Pharmaceutical Isolators |

规则细节：

- 信号会分配给某个派系，内容按该派系的条件生成；一个派系满足多个条件时，按隐藏优先级选一种。联邦/帝国派系永远只出本阵营的复合材料/护盾，不会出其他 G5。
- HGE 常见于 **Deep Space**，偶尔在 SOI；人口 ≥100 万的高人口星系最常见，10 亿+ 更稳定。Frontier 未公布明确生成公式——**人口影响刷新频率，不改变掉落种类**（掉落由控制派系归属/状态决定）；上表 Pharmaceutical Isolators 的 `瘟疫爆发 + 人口 > 100 万` 是唯一把人口写进掉落判定的条件。佐证：[Inara 材料指南](https://inara.cz/elite/logbook/90280)、[edmining](https://edmining.com/material-mining)、Fandom 高规格排放 页；Issue Tracker 亦有玩家报告低人口系统不出 HGE，属玩家报告非官方说明。
- 联邦/帝国星系里的 HGE 状态通常显示为 `N/A` 或 `安居乐业（Civil Liberty）`。
- 刷法：用 Inara 找高人口 + 目标状态的星系 → 进 HGE → 收集无人机捡完 → 退出重登/重新进入刷新 → 重复到满仓。
- 材料上限：G5 每种 **100**，别刷过头（见 [[materials-trading]]）。

## 信号源与材料

| 信号 | 主要产出 |
|------|----------|
| Degraded Emissions | 杂项材料、任务物品 |
| Encoded Emissions | 制造材料 + 编码材料 |
| Combat Aftermath | 制造材料（残骸） |
| High Grade Emissions | G4/G5 制造材料 |
| 数据点扫描（定居点/坠机点） | 编码数据 |
| 高能量尾流扫描 | Wake Scans 类编码数据（如 Datamined Wake Exceptions） |

更系统的材料刷取路线见 [[engineering]] 的“飞船材料最佳获取点”节：HGE、Jameson 坠机点、脑树（Brain Trees） 坐标农场（按坐标直飞）、旧果子园水晶碎片（旧版路线）、Crashed Anaconda；兑换规则见 [[materials-trading]]，完整材料目录见 [[materials]]。

## 任务、探索与 AX

- **任务**：Mission Target 通常只在接受任务后出现；暗杀任务会引导你去特定 USS 找目标，可能先遇到受损运输船询问最后位置。
- **探索**：显著星体现象（Notable Stellar Phenomena，NSP）可扫 Codex；Tourist Beacon 提供景点文本、Listening Post 播放音频；**Unregistered Comms Beacon 的加密广播多与社区解谜/剧情谜题相关**（Formidine Rift、Conflux、Sol/Achenar/Gateway 数字信标等，见 Canonn Codex），不能当成一般背景音效。
- **反异形**：非人类信号源（Non-Human Signal Source，NHSS）是 Thargoid 遭遇的统称，威胁 0–9 对应不同变体与虫群规模；AX CZ 是连续波次战场。详见 [[anti-xeno]]。
- **Powerplay**：Crime Sweep、Military Strike、Resistance Pocket、Violent Protest、Armed Revolt 是各势力扩张期的特殊冲突区，债券以 Power 名义发行（见 [[powerplay]]）。

## 已移除的信号类型

以下旧信号已被移除或替换，旧攻略里仍可能出现：

- **弱信号源（Weak Signal Source）**：暗示少量船，常用于任务，可能刷走私 NPC。
- **强信号源**：暗示大量船，常用于任务，可能刷海盗。
- **Seeking Luxuries**：大型货船收购 Performance Enhancers。

## 相关页面

- [[materials-trading]] — 材料交易商与兑换率
- [[materials]] — 146 种材料目录
- [[engineering]] — 材料刷取路线与工程改造
- [[bounty-hunting]] — RES/NAV/CNB 与赏金
- [[conflict-zones]] — CZ、AX CZ、战斗债券
- [[anti-xeno]] — NHSS 与 Thargoid 威胁等级
- [[exploration]] — Codex、Tourist Beacon、NSP
- [[celestial-bodies]] — NSP、拉格朗日云与稀有天体分类
- [[powerplay]] — 势力冲突区
- [[ship-operations]] — 超巡与信号源操作

## 来源

- Fandom ED Wiki：System Signal Sources、Unidentified Signal Source、高规格排放、资源提取点（Resource Extraction Site），以及各 USS 子类型页面（2026-11-11 抓取）。
- 本地 [[engineering]]、[[materials]]、[[anti-xeno]]、[[conflict-zones]] 的既有口径。

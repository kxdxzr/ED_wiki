---
tags: [entity, combat, career, bounty]
type: entity
---

# 赏金狩猎 (Bounty Hunting)

## 概述

赏金狩猎是战斗职业的核心循环：找到被通缉（Wanted）的飞船，击毁它，获得**赏金券（Bounty Voucher）**，再到签发赏金的派系站点兑现。它同时推进 **Combat 等级**、提升与签发派系的**声望**，并影响星系的 BGS 治安滑块。

赏金狩猎和 [[conflict-zones]] 的战斗债券是两条不同的收入线：赏金来自“罪犯”，债券来自“战争中的敌方战斗人员”。两者可以叠加（例如 Massacre 任务 + CZ），但凭证类型和兑现地点不同。

## 识别目标

| 工具 | 作用 |
|------|------|
| Sensors 基础扫描 | 锁定目标后显示 `Clean` 或 `Wanted`；只反映**当前辖区** |
| Kill Warrant Scanner（KWS） | 扫描目标在所有辖区的赏金；绑定到开火组，对准目标“开火”直到完成 |
| Frame Shift Wake Scanner | 扫描高能量尾流，目标跳走时可追踪；只对高价值目标值得追 |
| Profile Analyser（步行） | 扫描步行目标，显示其犯罪记录；不能扫飞船 |

> **4.5.0.0（2026-12-09）变更（现行口径）**：Kill Warrant Scanner（KWS）已从游戏中移除，持有模块按价值退还信用币；**被动扫描即显示周围飞船的 UCB 与赏金总额，击毁即发放赏金（无论是否扫描）**。赏金可在**任意 Administrative Contact** 上交，不再有签发地加成；星际代理人（IF）已移除。本页下文涉及 KWS / IF 的段落为**旧版机制存档**；现行赏金与犯罪规则见 [[crime-and-punishment]]。

要点：

- **先扫再打**。目标未显示 `Wanted` 就开火，会给自己招来赏金。
- 基础扫描只显示当前辖区。`WARRANT` 表示目标只在其他辖区被通缉；在当前辖区击毁它**仍然算犯罪**。
- 在无政府星系，基础扫描通常不显示 `Wanted`，必须用 KWS 才能发现外系赏金；击毁后回签发系兑现（见 [[anarchy-factions]]）。
- KWS 扫描需要时间，目标可能反抗或跳走；优先扫大船/高价值目标。

## 猎场

### 资源提取点（Resource Extraction Site，RES）

行星环内的持久信号点，是赏金狩猎的主场。RES 会刷新矿工、海盗和安保飞船；强度越高，刷出的船越大、越多、赏金越高。

| RES 类型 | 刷新规模 | 激光采矿加成（20 km 内） | 备注 |
|----------|----------|--------------------------|------|
| Low RES | 低 | 约 +20% | 新手友好，安保响应快 |
| RES（普通） | 中 | 约 +50% | 平衡选择 |
| High RES | 高 | 约 +75% | 大船比例上升 |
| Hazardous RES（HazRES） | 极高 | 约 +100% | 无安保响应；但仍是法治空间，打清白船照样犯法 |

- 激光采矿加成是社区实测的近似值（±3%），与赏金狩猎无关，但顺路采矿时可用。
- HazRES 里没有安保来帮你，也没有安保来抓你；但**不是无政府空间**。打清白船仍会罚款，若在 6–9 分钟内击毁目标会升级为谋杀赏金。
- 刷新可以“重摇”：无人时重新进入 RES，或退出重登，船种/数量会重新生成。
- 高治安 + High/HazRES 通常是最佳组合；但随机性很大，运气差时 HighRES 也可能很空。

### 导航信标（Nav Beacon）/ 受干扰导航信标（Compromised Nav Beacon，CNB）

- **Nav Beacon**：每个有人星系主星附近都有；NPC 流量大，商船、海盗、安保、赏金猎人都会经过。适合新手和“边做任务边顺手打”。
- **受干扰导航信标（Compromised Nav Beacon，CNB）**：导航信标被入侵/攻击后的变体，进场 HUD 提示 `System Link Error: Security response unavailable`——**安保不会响应**，高赏金通缉船密集，适合有战斗配置的玩家。
  - **什么星系会有**：多见于**低治安（Low Security）**星系、海盗/犯罪派系影响力高的星系，也可见于中治安（Medium）星系并常伴随战争 / 内战状态；**并非只有无政府（Anarchy）星系才有**（社区实测与 CNB 星系列表一致）。社区认为犯罪派系影响力上升但未掌权时更容易出现，玩家也可通过 BGS 促成（非官方确认机制）。
  - **找法**：Bounty Hunting Systems 工具（Elite Dangerous Utilities / hozbase，带 `Has CNB` 列）可筛选附近 CNB；CNB 属固定信号源，需**离开空间站**、靠近约 **1,000 ls** 才会出现在导航面板，FSS 也可扫出。

### 空间站外围

在空间站/前哨站外悬停，扫描减速进站的目标。早期船小、没有 KWS 时可用；收益低于 RES，但胜在稳定、离补给近。

### 任务目标

- **Assassination（暗杀）**：任务会给出目标所在星系/信号源；目标多为海盗，也可能是政客、逃兵、恐怖分子。
- **Massacre（屠杀）**：击毁指定派系数量的飞船；可与 CZ 或其他猎场叠加。
- **Mission Target** 信号源只在接受对应任务后出现（见 [[missions]]）。

### 无政府星系 + KWS

无政府星系没有本地法律，基础扫描不显示 Wanted；用 KWS 找出在其他星系被通缉的目标，击毁后去签发系兑现。适合“顺手打猎”，但不适合新手——没有警察，目标也可能很强。

## 击杀判定（Kill Credit）

不需要抢到最后一击。满足以下条件即可获得赏金券：

1. 你对目标造成过有效命中。
2. 从你最后一次命中到目标被击毁，间隔较短（社区实测约 **15–30 秒**）。
3. 在这段时间内，没有**非队友玩家**攻击并命中过目标；NPC 的攻击不影响你的击杀归属。
4. 队友打出最后一击，只要你的最后命中在有效窗口内，你仍能获得凭证。

因此组队时不要吝啬开火；每人摸一下，击杀后都能分到凭证（具体分配以游戏内为准）。

## 赏金券与兑现

- **4.5.0.0 现行**：击毁飞船后赏金**直接发放**，并在**任意 Administrative Contact**（空间站 / 舰队航母）上交；不受签发派系是否在场限制，**无签发地加成**。
- 旧版（存档）：获得赏金券，在签发派系站点 Security Contact 兑现，或走星际代理人（IF，25% 手续费，**已移除**）。
- 凭证在飞船被击毁时**永久丢失**；打完一波先回站兑现，不要带着一大叠券去冒险。
- **4.5.0.0 起**：在目标星系上交赏金**不再有 BGS 治安加成**（旧版说法已不适用）。

### 典型赏金区间

> 以下为 Fandom 赏金券 页的旧版参考值（2020-11-30 平衡后整体提高 4–10 倍）。**4.5.0.0 起 KWS 已移除**，赏金按犯罪记录与船型结算；数值随船型、战斗等级浮动，页面本身也标注可能过时。

| 目标船型 | 参考赏金 (Cr) |
|----------|---------------|
| Sidewinder Mk I | 1,000 – 8,000 |
| Eagle Mk II / Imperial Eagle / Imperial Courier | 1,000 – 9,000 |
| Cobra Mk III / Mk IV | 5,000 – 35,000 |
| Viper Mk III / Mk IV | 10,000 – 30,000 |
| Asp Explorer | 约 14,000 |
| Adder / Hauler | 1,500 – 10,000 |
| Type-6 / Type-7 | 3,000 – 20,000 |
| Imperial Clipper、Federal Dropship/Gunship/Assault Ship、Python、Alliance Chieftain/Challenger/Crusader | 20,000 – 130,000 |
| Anaconda、Fer-de-Lance、Federal Corvette、Type-10 Defender | 50,000 – 300,000 |

旧版（存档）KWS 可显著提高总额；4.5.0.0 起赏金按全部犯罪记录总额计算，参考区间仍以船型为主。

## 收益优化

1. **扫描（旧版装 KWS 已移除）**：4.5.0.0 起被动扫描即显示 UCB 与赏金总额，击毁即发放；无需扫描器。
2. **选 High/HazRES**：大船比例高，单杀收益远高于普通 RES；但要有对应火力。
3. **组队**：队友互相摸目标，击杀后各自拿券；多人还能提高刷新数量（Open/Private 下 RES 刷新受在场指挥官数量影响）。
4. **叠加 Massacre 任务**：在 CZ 或 RES 刷指定派系，同时完成屠杀任务；注意 [[missions]] 里“多个 Massacre 任务击杀优先计入最早接受的任务”的规则，接任务前先规划。找任务源/目标星系用 **EDTools PvE** 或 **I.N.T.R.A.**，追踪任务进度用 **OD Elite Tracker**（见 [[tools-and-resources#战斗与任务工具]]）。
5. **叠加社区目标**：赏金类 CG 往往按兑现额计贡献；先看 CG 要求再决定猎场。
6. **顺路做 BGS（旧版）**：4.5.0.0 起赏金在任意 Administrative Contact 上交，无签发地 BGS 加成，IF 已移除。

## 飞船与配置

| 部位 | 推荐 |
|------|------|
| 核心 | 足够大的 Power Distributor、A 级 Thrusters、A 级 Sensors（远距离发现目标） |
| 功能 | KWS 已于 4.5.0.0 移除；被动扫描即显示 UCB 与赏金总额；Frame Shift Interdictor 用于主动拉人；Frame Shift Wake Scanner 可选 |
| 防御 | 护盾 + Shield Booster；装甲船可带 HRP/MRP |
| 武器 | 激光削盾 + Multi-Cannon 打船体；大船可上 Plasma Accelerator/Rail Gun |
| 移动 | SCO FSD 用于快速转场；Fuel Scoop 视路线而定 |

常见船型：Viper Mk III、Cobra Mk III、Vulture、Federal Assault Ship、Fer-de-Lance、Mamba、Python/Python Mk II、Asp Explorer、Federal Corvette、Imperial Cutter。工程改造优先推子、分电器、护盾与武器（见 [[engineering]]、[[ships]]）。

## 风险与误伤

- **误伤安保**：流弹、炮塔、AI 队友都可能打到安保。少量误伤有容忍度，但打残/击毁安保会立刻招来赏金。立即停火，确认是否变 Wanted。
- **已变 Wanted**：4.5.0.0 起赏金可在任意 Administrative Contact 上交，船体恶名度找 Record Cleaner（IF 已移除）；不要开恶名船回该派系港口（见 [[crime-and-punishment]]）。
- **恶名度**：击毁清白船 +1；被通缉后击毁追捕你的赏金猎人也会 +1。恶名高会招 Omnipol；**ATR** 一名现仅指 Pilots' Federation 对 PFB 的响应。
- **目标跳走**：不要盲目追进未知星系；高价值目标才值得用尾流扫描仪追。
- **队友误伤**：Team/Wing 内互相打到也会触发法律判定；开火前确认射线。

## 相关页面

- [[crime-and-punishment]] — 罚款/赏金/热船/恶名度/拘留中心
- [[security]] — 治安等级、Omnipol、治安滑块
- [[conflict-zones]] — 战斗债券、CZ、Massacre 叠加
- [[missions]] — 暗杀、屠杀、任务目标信号源
- [[anarchy-factions]] — 无政府星系与 KWS 狩猎
- [[signal-sources]] — RES/NAV/CNB/USS 的刷新机制
- [[engineering]] — 武器/护盾/推子改造
- [[ships]] — 战斗船与配置
- [[powerplay]] — 势力赏金与 Powerplay 冲突

## 来源

- Fandom ED Wiki：Bounty Hunter、赏金券、资源提取点、Bounty、Notoriety、Crime & Punishment（2026-11-11 抓取）。
- 本地 [[conflict-zones]]、[[missions]]、[[security]]、[[abbreviations]] 的既有口径。

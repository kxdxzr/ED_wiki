---
tags: [entity, combat, bgs, odyssey, powerplay]
type: entity
---

# 冲突区 (Conflict Zone, CZ)

## 概述

冲突区是星系内两个小派系处于 **战争（War）/ 内战（Civil War）** 状态时出现的临时战斗场地，分为两种形态：

- **太空冲突区**（Conflict Zone (Signal Source)）——舰船混战的临时信号源
- **地面冲突区**（Conflict Zone (On Foot)）——Odyssey 中围绕定居点的步兵争夺战

冲突区是战斗债券（Combat Bond）、屠杀（Massacre）任务和 BGS 战争胜负判定的核心场地。

[[anti-xeno]] · [[conflict-management]] · [[odyssey]] · [[powerplay]] · [[missions]]

## 太空冲突区 (Signal Source)

### 出现条件

- 仅出现在有派系处于战争 / 内战 状态的星系；星系图中可见
- 人口越多的星系越容易成为冲突中心
- 任何设施/派系状态为战争的星系**必有**冲突区
- 比资源开采点（RES）更难找；超级巡航中 1000 Ls 内自动显示在导航面板（站内不显示）
- 同一星系出现多个冲突区通常意味着大规模舰队战

### 机制

- 三种强度：**低/中/高强度**（Low/Medium/High Intensity）——强度越高敌舰越多越强、特殊目标出现越频繁
- 进入后通讯面板（Comms Panel）出现**选边界面**；选定后该派系舰船为友军、对方为敌军，面板持续播报双方战损与胜负走势
- 击杀敌舰获得**战斗债券凭证**（含助攻），可在本系统该派系控制的空间站兑现；通缉船另掉普通赏金券
- 击杀的舰船**不掉落材料**
- 右上角进度条显示战况；**全部玩家离开后冲突区重置**
- 部分场景会出现 AI 目标全部转向玩家的现象（六船围攻），被认为是 AI 优先级 bug，通常短时间内恢复

### 特殊目标

| 目标 | 说明 |
|------|------|
| **Captains（舰长）** | 大型工程改造船 |
| **Spec Ops（特勤）** | 中型工程改造船编队；**不计入屠杀任务计数** |
| **War Correspondent（战地记者）** | 需要保护的舰船 |
| **Propagandist（宣传员）** | 需要摧毁的舰船 |
| **主力舰（旗舰）** | 仅高强度出现，可成为目标 |

完成特殊目标推进冲突区胜利进度；胜利提升所选派系声望、降低敌方声望。

### 派系船型

出什么船取决于阵营：例如联邦派系会出动 Federal Dropship / Assault Ship / Gunship / Corvette；所有派系也会混用通用船型（Eagle 到 Anaconda）。部分船无论强度都带工程改造。

## 战斗债券数值 (Combat Bonds)

> 来源：Fandom Bonds 页（2026-11-11 抓取）。数值经历过 Powerplay 1.3 倍增、2020-12-08 全面上调、18.06 上调 Thargoid（Orthrus 反而下调）。

### 人类舰船

| 船 | 债券 (Cr) |
|------|------|
| F63 Condor | 20,000 |
| Gu-97 | 23,000 |
| Eagle | 40,000 |
| Cobra Mk III / Imperial Courier | 80,000 |
| Viper Mk III / Mk IV | 100,000 |
| Asp Scout | 120,000 |
| Asp Explorer | 140,000 |
| Vulture | 180,000 |
| Imperial Clipper / Federal Dropship / Assault Ship | 220,000 |
| Python | 260,000 |
| Anaconda | 360,000 |
| Federal Corvette | 400,000 |
| Imperial Cutter | 505,000 |
| Farragut / Majestic 主力舰 | 750,000 |

### Thargoid

| 单位 | 债券 (Cr) |
|------|------|
| Thargoid Scout I / II | 75,000 / 65,000 |
| Revenant | 25,000 |
| Banshee | 1,000,000 |
| Hunter | 4,500,000 |
| Cyclops | 8,000,000 |
| Orthrus | 15,000,000 |
| Basilisk | 24,000,000 |
| Medusa | 40,000,000 |
| Hydra | 60,000,000 |

AX 相关单位详见 [[anti-xeno]]。

### 打法提示（Fandom 社区口径）

- 债券面值低于赏金，但 CZ 是**合作战斗**：优先打 Corvette/Cutter/Anaconda/Python，用"选择最高威胁"键跟随友军集火；跟着友军滚雪球是标准打法
- **双重收益（double dip）**：同时接屠杀任务（杀 X 艘参战派系船）+ 在 CZ 战斗，债券与任务奖励双收；注意 Spec Ops 等特殊目标不计入任务

## 地面冲突区 (On Foot, Odyssey)

### 加入方式

**方式一：前线解决方案（Frontline Solutions，推荐，可重生）**

1. 在星系图筛选战争 / 内战 星系
2. 在该星系的空间站或地面港口降落
3. 大厅（Concourse）的 前线解决方案 桌台报名
4. 选择带 CZ 图标的行星 → 选择定居点 → 选边
5. 从 FS 桌台旁的专用电梯登上 FS 穿梭机（由 Vulture 改装），与最多 5 名其他玩家/NPC 一起被空投进战场

**方式二：自己开船进入（无 FS 重部署）**

- 在系统/行星图找到带黄色交叉剑图标的定居点，飞近后在通讯面板选边
- 飞船/SRV 均可参战；重伤后**不会**自动经 FS 重部署
- 基地防空炮塔可在数秒内摧毁你的飞船；战斗结束后停留过久，基地可能转为敌对
- 战斗中收起飞船会让后续撤离变难

### 强度与规则

- 强度三级：**Low / Medium / High**；NPC 越硬、伤害越高。**只有 FS 桌台**能查看各 CZ 的强度（Conflict Intensity）；导航面板的 + 号/盾标和星系图的威胁等级均与强度无关
- 战斗为 **12 v 12**：双方各 1,000 增援点；己方成员阵亡/重伤 **-5**
- 副目标：占领 **Alpha–Foxtrot** 六个控制点（同时最多 3 个激活）；站入光圈存活到 100% 即占领，敌方 **-50** 增援点，占领方全场每人获 **3,000 Cr** 债券
- 一方增援点归零且全员阵亡即判负；胜方可随时召唤穿梭机撤离，回 FS 兑现奖励与债券（自行进场者无穿梭机撤离，但仍可查看战报）

### NPC 兵种

| 兵种 | 特点 | 武器 |
|------|------|------|
| **Scout（侦察兵）** | 快速突击、较脆 | Karma C-44 / TK Eclipse 卡宾枪 |
| **Striker（打击者）** | 冲脸，室内 1-2 枪致人死地 | Manticore Intimidator |
| **Commando（突击手）** | 步兵主力，全距离交战 | Karma AR-50 / TK Aphelion / Manticore Oppressor |
| **Sharpshooter（狙击手）** | 远距离点杀、极脆 | Manticore Executioner |
| **Enforcer（执行者）** | 反制 SRV 与舰船 | Karma L-6（火箭）、近距换 P-15 / Tormentor |

### 指挥官装备建议（Fandom 口径）

- 套装选 **Dominator**（耐久与携带量）；CZ 内**无可搜刮 Assets/Goods**，Maverick 价值低；月神套装（Artemis）/Flight 套装太脆，避免使用
- 至少带**一把动能 + 一把激光**；电弧切割器（Arc Cutter） 可用于进入断电建筑
- 对舰最佳手持武器是 Karma L-6；舰船对地面目标普遍乏力，但 导弹挂架（Missile Rack） / Pack-Hound 的爆炸溅射适合打步兵

### 其他要点

- 地面 CZ **不是副本**：其他玩家可随时开船、SRV、SLF 闯入支援任意一方；闯入载具会被防御炮塔和 Enforcer 攻击
- 定居点断电时需 Energylink（可能还需 电弧切割器）开门；警报被禁用时门对双方开放
- 地面冲突区**无悬赏、无战利品**；Power 没有地面 CZ（Powers 不与小派系结盟）
- 重伤后立即在 FS 降落穿梭机上重生，可俯瞰地图并趁下降换装

## 势力冲突区 (Power CZ)

- Powerplay 1.3 加入；进入后被自动指派到**所宣誓的 Power** 一方；若参战双方都没有本 Power，则可自由选边
- Power CZ 的债券以 Power 名义发行（如 Pranav Antal），只能在该 Power 的 **要塞航母（Stronghold Carrier）** 的 战斗债券 Contact 兑现；详见 [[powerplay]]

## AX 冲突区 (AX Conflict Zone)

> ⚠️ **3312 现状**：第二次 Thargoid 战争已于 3310-12 结束，旧版「只在 **Incursion（入侵）** 状态星系出现」的说法**已过时**（入侵是未实装 / 已弃用的状态，见 [[system-states]]）。当前**唯一已知有 AXCZ 的区域是加州星云**（HIP 18390 周围约 100 ly；AXI Wiki 2025-02、NEWP 2026-11）。

| 星系 | AXCZ 内容 | 备注 |
|------|-----------|------|
| California Sector **BA-A e6** | 天体 4 附近 1× High + 1× Medium | Medium 在约 450 km 高度（轨道巡航内），两处均可用 |
| California Sector **HR-W d1-28** | 天体 3 附近（距主星约 260 ls）2× High + 1× Medium | 另一侧约 1.38 Mm 的第二个 High **无场景、不刷怪**，勿用 |
| California Sector **JH-V c2-12** | 天体 6 附近（约 45 ls）1× Medium | 可用 |

- 敌方为连续波次的 Thargoid Interceptor + Scout，末波包含 Hydra；场上有少量协助的飞行员联合会（Pilots Federation）飞船
- Beyond 3.3 加入；战术与配装详见 [[anti-xeno]]，找点见 [[signal-sources]]

**AXCZ 作战流程（AX 手册社区口径）**：第一波 **10–20 只 Scout**（多为 Marauder，特殊变种 Regenerator 绿雾无气泡盾、Berserker 红雾、Inciter 白粉闪电优先击杀），清完得 **100,000 Cr** 战争券；第二波 2 只八角 + Scout，清完 **5,000,000 Cr**；末波 Hydra **60,000,000 Cr** + 完成奖励 **10,000,000 Cr**。推荐带清洗无人机与 ≥4 级货舱、SFN、足够合成材料；详见 [[ax-advanced-tactics]]。

> ⚠️ 手册中「AXCZ 出现时星系进入 Incursion 状态、去 AXI Discord #defense-targets 看列表」是**旧版机制**（Incursion 已废弃）；现行 AXCZ 仅在上表加州星云区域。常见流程 Bug（无限 Scout、多重进度条、NPC 变敌对）见 [[ax-known-bugs]]。

## 与 BGS 的关系

- 太空/地面 CZ 都计入 **战争 / 内战** 的每日胜负判定；平局决胜因子也与 CZ 表现相关，详见 [[conflict-management]]
- 屠杀（Massacre）任务常以 CZ（游戏内称 warzone）为目标，可同时赚债券，详见 [[missions]]
- 战争类社区目标（CG）在 CZ 交战斗债券，必须在 CG 站点兑现，见 [[new-player-guide]]

## 收益参考

- 地面 CZ 对熟悉 FPS 的指挥官最友好：低强度单场约 50 万 Cr，高强度约 500 万–2,000 万 Cr（视技术、武器与套装等级）——Fandom 社区口径
- 太空 CZ 债券面值不高但可无限刷，配合屠杀任务双重收益

## 版本历史

| 版本 | 内容 |
|------|------|
| Powerplay 1.3（2015） | 战斗债券奖励翻倍；Power CZ 加入 |
| Beyond 3.3（2018） | AX Conflict Zone 加入 |
| 2020-12-08 平衡补丁 | 战斗债券与 AX 支付全面上调 |
| Odyssey（2021） | 地面冲突区加入 |
| Odyssey Update 7 | 地面 CZ 加入反舰炮塔与 Enforcer |
| 18.06（2024-05） | Thargoid Interceptor 债券上调（Orthrus 下调） |

## 来源

- Fandom ED Wiki：Conflict Zone (Signal Source)、Conflict Zone (On Foot)、反异形战区（AX Conflict Zone）、Bonds（2026-11-11 抓取）
- 冲突区术语沿用中文社区习惯叫法（冲突区/地面冲突区）；前线解决方案 游戏内中文作“前线解决方案”

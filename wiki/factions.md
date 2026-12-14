---
tags: [entity, bgs, factions]
type: entity
---

# 派系系统 (Factions)

## 概述

派系是BGS的核心参与者。每个已开发星系通常最多容纳**7个**地方派系（8个仅见于入侵、FDev手动植入PMF或旧有遗留系统等特殊情况，且通常为临时状态），派系的总影响力恒为**100%**。派系分为玩家地方派系（PMF）、NPC派系和"玩家受托派系"（Adopted Factions）。

### 三大超级大国背景

所有地方派系隶属于或独立于三大超级大国。它们的形成史塑造了今天的银河政治格局（详见 `raw/game_lore.md`）：

| | 联邦 (Federation) | 帝国 (Empire) | 联盟 (Alliance) |
|------|------|------|------|
| 成立 | 2242年 — **最古老** | 2292年(共和国)→2314年(帝国) | ~3230年 — **最年轻** |
| 首都 | Mars, Sol | Achenar | Alioth |
| 政体 | 企业民主制（Corporate Democracy） | 世袭专制君主制（Hereditary Autocratic Monarchy） | 去中心化合作社（Decentralised Cooperative） |
| 现任领袖 | President Felicia Winters | Emperor Arissa Lavigny-Duval | PM Edmond Mahon |
| 海军军衔 | 有 (联邦专属船/Sol许可) | 有 (帝国专属船/Achenar许可) | **无** |
| 特色 | 巨型企业与民主共存 | **帝国奴隶制**、荣誉文化 | 共识民主、独立防御力量 |

> **冷战**：2324–2325年的 **Achenar 战役**（联邦入侵，帝国以少胜多）奠定了两个超级大国间长达数百年的对峙（2325 年至 3312 年近千年）。和平条约年份**来源有分歧**：ED Fandom /《Elite Encounters RPG》记为 **2381 年**，英文维基与 Elite Wiki 记为 **2382 年**；但竞争从未停止。**联盟**是独立星系对两方都不满的第三条道路——无统一海军，完全依赖共识和合作社式自治。

## 派系类型

### 玩家地方派系 (PMF)
- 由Frontier Developments植入游戏
- 通常与一个玩家中队关联
- 拥有**母星系**（无法被撤退）
- 玩家可以采纳(Adopt)、提升(Boost)或打压(Reduce)任何派系

### NPC派系
- 由游戏自动生成
- 机制上与PMF无区别
- 注：部分NPC派系包含其母星系名，但这是趋势而非规则

### 受托派系 (Adopted Factions)
- 玩家照顾已停运的PMF或NPC派系
- 越来越常见

## 核心属性

### 声望 (Reputation)
- 从**敌对(Hostile)** → 不友好(Unfriendly) → 中立(Neutral) → **友善(Cordial, 15%)** → 友好(Friendly, 35%) → **同盟(Allied, 75%)**
- 同盟声望解锁最多任务选项和最高奖励
- 敌对时无法接任务和正常停靠
- 敌对声望每天自动恢复**极其少量**（BGS 指南原文，未给出具体百分比），直到回到不友善。友好和同盟声望**不会**被动衰减（但超级大国声望会缓慢衰减至75%）

**快速恢复声望方法**（按速度排序）:
1. 外星生物学数据（最快，不影响影响力）
2. 战斗赏金兑换券（快，但影响影响力）
3. 通用制图星图数据（较快，影响控制派系影响力）

> **REP vs INF（刷派系声望最容易混的一点）**：**REP = 声望（Reputation）**，属于**指挥官个人**，决定该派系对你的态度、任务选项与奖励，以及**同盟许可**——想拿派系许可要先刷到 Allied，看的是 REP。**INF = 影响力（Influence）**，属于**派系在某个星系**的权势，用于 BGS 操控、冲突与扩张，并不代表你与该派系的关系。任务结算选「声望奖励 REP++」涨个人声望；选「影响力奖励 INF++」涨该派系在该星系的影响力（多派系任务还要看具体受影响派系与星系）。刷声望可用外星生物学数据（最快，不影响影响力）或高价值任务/赏金；刷影响力见 [[influence-management]]、[[bgs-manipulation]]。许可条件见 [[permits]]。

### 影响力 (Influence)
- 反映派系在星系内的权势
- 所有派系总和恒为100%
- **>75%** → 扩张
- **<2.5%** → 撤退（非本土派系）

### 资产 (Assets)
- 空间站、前哨站、行星基地、地面定居点、设施和巨型飞船
- **控制资产** = 星系的主空间站（通常距A恒星最近的大型太空港）
- 有资产的派系影响力与敌方接近时会触发冲突
- 无资产派系可自由穿行而不会引发冲突

### 政府类型 (Government Type)
决定冲突类型（战争vs选举)、黑市开放与否、飞船库存范围:

**4大理念分类 (Ethos):**
| 理念 | 包含政府类型 | 黑市 | 非法任务概率 |
|------|-------------|------|--------------|
| **犯罪类 (Criminals)** | 无政府主义（Anarchy） | 开放 | 很多 |
| **社会类 (Social)** | 共产主义（Communism）、邦联（Confederacy）、合作（Cooperative）、民主（Democracy）、神权（Theocracy，部分） | 开放 | 一般 |
| **公司类 (Corporations)** | 公司（Corporate） | 关闭 | 一般 |
| **专制类 (Autocrats)** | 独裁（Dictatorship）、封建（Feudal）、赞助（Patronage）、监狱殖民地（Prison Colony）、神权（Theocracy，部分） | 关闭 | 一般 |

> ⚠️ "联邦(Federal)"是**超级大国隶属**而非政府类型——联邦旗下的派系可有多种政府类型。专制和公司派系在**内乱（Civil Unrest）**状态下会临时开放黑市。

> 飞船库存主要由星系经济类型、空间站类型和人口决定，政府类型间接影响可用服务。无政府主义空间站通常有更全面的飞船库存。

## 海军军衔 (Naval Rank)

联邦和帝国拥有海军军衔系统——解锁专属飞船和星系许可。联盟**无**军衔系统。完整的 14 级军衔表、飞船解锁和晋升机制见 [[ranks]]。

### 机制

- 完成对齐超级大国派系的任务获得**军衔进度**（不可见累积）
- 进度达到100%后，对齐派系（需Cordial+声望）会随机生成**海军晋升任务**（标题含"Federal Navy"或"Imperial Navy"）
- **进度可溢出**——即使卡在100%不晋升，超额进度不会浪费，可连续完成多个晋升任务

### 帝国军衔 → Imperial Cutter 解锁

> ⚠️ **Ngalinn ↔ Mainani 路线已被殖民系统毁掉。** Trailblazers 更新后，Ngalinn 周边星系被玩家大量殖民，快递任务不再全部指向 Mainani——而是随机分散至多个新殖民星系。经典的"两站 3.82ly 无限快递"策略已失效。

**当前推荐方法**:

1. ~~**检查 HIP 19972 周边** — 如果该区域尚未被殖民潮覆盖，快递任务可能仍可用~~ — **已基本失效**：截至 3312 年末，殖民潮已覆盖该区域，经典"两站快递"路线不再稳定，仅作历史参考
2. **Type-8 货运跳跃法**（快递失效后的主力方案）:
   - 装备 **无盾 Type-8**（≥392t 货舱，400t 推荐）+ FSD Booster
   - 在帝国对齐派系的站点筛选 Transportation 任务——按 Reputation 过滤，找 **5星声望奖励** + **122/147/196 吨**的货运任务
   - 装货→飞往最近目的地→交货→接该站的捐款和运输任务→继续跳跃——**不回头补充货物**，只接目的站的新帝国任务
   - **优点**: 不单调重复，你实际上会看到不同的星系和空间站
   - **缺点**: 比旧快递法慢，但当前最可靠
3. **捐款任务** — 始终接受所有帝国对齐派系的 Support 类捐款任务——每单~1-2% 进度。有足够 Cr 可以靠纯捐款+任务面板刷新跳过大量时间

**通用提示**：自动对接电脑强烈推荐；任务面板约每 **10 分钟**刷新（**部分替换、不是整板全刷**，起始分钟每天会变，不一定卡在 :10/:20/:30）；**切 Open↔Solo 已不能强制刷新任务板**（旧版「board flipping」已过时，不再有效），唯一例外是**海军晋升任务**——每次打开任务板都会变；军衔进度可溢出——卡在 100% 不晋升不会浪费超额努力。来源：NEWP《Missions》（2026-11）、Frontier Forums「Mission board refresh frequency」。

### 联邦军衔 → Federal Corvette 解锁

**推荐路线: Ochosi ↔ Chakpa** (含 HIP 67882 & HIP 67086 全环)

| 要素 | 详情 |
|------|------|
| 全环 | Perry's Folly (Ochosi) → Chakpa (Williams Dock & Chargraff Installation) → HIP 67882 → HIP 67086 → 返回 Ochosi |
| 方法 | 数据快递任务。仅接受对齐联邦派系的任务 |
| 船型 | 中小型船，跳距≥14光年 |
| 时间估算 | 联邦 Rear Admiral (Corvette 解锁) 约需**10小时**专注刷取 |

**替代路线: Ceos ↔ Sothis**（货运任务——REP++++/+++++，大型货船。注意 NPC 频繁拦截）。

### 提示

- **自动对接电脑** 强烈推荐——数百次的停靠/出港操作
- 只接**对齐超级大国的派系**的任务（帝国鹰徽/联邦星徽）
- 每次选择**声望奖励(REP)** 最大化军衔进度
- 完成晋升任务后**立即继续**——进度已持续累积

## 殖民中的派系分布

新建殖民星系的4个初始派系:
1. **60%** — 起始空间站控制派系
2. **20%** — 起始星系控制派系
3. **13%** — 中队绑定派系（或附近第三派系）
4. **7%** — 无政府主义派系

> 从中队所属星系开始殖民时，中队派系会进入第三位。

## 控制权变更

改变星系控制派系极其困难：
- 需要触发BGS战争（数周到数月）
- 涉及复杂的外交协调
- 殖民中初始派系分布一旦确定就很难改变

## 扩张与撤退

- [[expansion-strategy|扩张]]: 影响力>75%时自动触发，派系传播至附近星系
- 撤退: 非本土派系<2.5%时可能被逐出星系
- 本土派系（母星系）无法被撤退

## 常见/知名派系与组织

以下不是“每个星系都能遇到”的地方派系，而是贯穿背景设定、造船、任务与剧情的大型组织。它们常以地方派系（minor faction）的形式出现在特定星系，但知名度远超普通 NPC 派系。其中 **Pilots Federation（飞行员联合会）** 管理飞行员等级与星系许可。

| 名称 | 类型 | 总部/基地 | 简介 |
|------|------|------|------|
| **Pilots Federation** | 飞行员组织 | Shinrarta Dezhra | 2805 年成立，政治中立，代表全银河独立飞行员并授予“Commander”头衔；按贸易、探索、战斗、雇佣兵、外星生物学、CQC 六个领域评定等级，任一领域达到 Elite 即获 Founders World 许可 |
| **The Dark Wheel** | 秘密组织 | Shinrarta Dezhra（同名小派系） | 传说自星际旅行诞生起就存在的冒险者/调查者/寻宝者团体，主要目标之一是寻找 **Raxxla**；游戏内的同名小派系由独立飞行员中队建立，很可能只是借名的重建或模仿者 |
| **Sirius Corporation** | 巨型企业 | Sirius（需许可） | 最古老、最富有的巨型企业，被称为“第四超级大国”；主营聚变反应堆、Power Plant、氢燃料与 FSD，也涉足采矿、餐饮、豪华运输；总部只对 Sirius 盟友开放 |
| **Core Dynamics** | 联邦军工 | Sol | 联邦海军的主要飞船供应商，擅长高性能战斗船；产品从 Eagle 到 Farragut 级战列巡洋舰；子公司包括 Vodel（Scarab SRV）与 Imperial Dynamics；3307 年 Jupiter Division 分裂事件曾重创公司 |
| **Faulcon DeLacy** | 独立造船 | Reorte | 28 世纪成立，银河最大的飞船制造商之一，以耐用可靠的多用途/战斗船著称（Sidewinder、Viper、Cobra、Python、Anaconda）；曾收购 deLacy ShipWorks 与 Zorgon Peterson，三大超级大国都试图与其签独家合同但未成功 |
| **Lakon Spaceways** | 联盟造船 | Alioth | 银河最古老的船厂之一，以耐用、实用的货船与探索船闻名（Type 系列）；3307 年因财务危机与 Core Dynamics 恶意收购未遂，被联盟收购多数股权；生产 Type-10 Defender 与 Alliance Chieftain/Challenger/Crusader |
| **Gutamaya** | 帝国造船 | 帝国 | 3000 年由皇帝 Gaylen Trasken Duval 皇家特许成立，帝国海军主要供应商；以优雅流线设计著称（Imperial Courier/Clipper/Cutter），最初只供贵族，后因需求过大开放量产 |
| **Saud Kruger** | 豪华客运 | Bedaho | 专为富裕客户建造豪华客轮（Dolphin、Orca、Beluga）；子公司 Astrogator 经营大众探险度假；在帝国与独立空间拥有多处船厂 |
| **Zorgon Peterson** | 独立造船 | — | 3126 年起为 Faulcon DeLacy 子公司；产品线覆盖小型/中型运输与战斗船，同级别中跳跃能力突出；口号“finesse follows function”，3310 年推出探索船 Mandalay |
| **Brewer Corporation** | 巨型企业 | Minerva | 3100 年成立，建造 Coriolis 星港、武器平台与主力舰；3306 年推出 Drake 级舰队航母；3307 年启动 Colonia Bridge 工程，把 Bubble 与 Colonia 之间的补给站连成线 |
| **Azimuth Biotech** | 军工/生化企业 | Mbooni（Prospect's Deep） | 前身是 3303 年在 T Tauri 出现的 **Taurus Mining Ventures**，实为 Salvation 的白手套；3308 年更名 Azimuth Biotech，主导 Proteus Wave 计划，计划失败后声望崩塌 |
| **Nova Paresa**（原 Nova Imperium） | 帝国激进组织 | Paresa | 3304 年由 Duke Kaeso Mordanticus（“Imperator”）创立，主张传统主义与孤立主义，反对帝国与联邦/联盟合作对抗 Thargoid，并支持以 Hadrian Duval 取代 Arissa Lavigny-Duval；Paresa 战役失败、Mordanticus 被处决后遭全帝国清洗，势力衰落 |
| **Aegis** | 三国联合研究机构 | Duamta | 3303 年由联邦、帝国、联盟科学家联合成立，负责 Thargoid 情报、研究与防御/救援协调；3307 年因 Alexandria 失踪案被调查后解散，后又重组 |
| **Universal Cartographics** | 巨型企业 | — | 负责银河测绘；游戏内星系图、系统图与行星图均使用其数据；玩家可向其出售探索数据并提升 Explorer 等级 |

> 这些组织的“总部星系”常与游戏内的同名地方派系绑定；实际控制权会随 BGS 与剧情变化。船厂总部信息用于理解背景，不代表当前一定有折扣或库存。

## 相关页面

- [[bgs]] — BGS系统概述
- [[galaxy]] — 银河结构与著名星系（首都、Colonia、Pleiades 等）
- [[influence-management]] — 影响力管理
- [[expansion-strategy]] — 扩张策略
- [[conflict-management]] — 冲突管理
- [[diplomacy]] — 外交策略
- [[powerplay]] — 势力玩法
- [[lore]] — 三大超级大国与 Thargoid 战争的历史背景
- [[security]] — 政府类型决定治安特性（黑市、非法任务概率）

## 来源

- [[source-ed-bgs-guide]] — BGS指南（派系、声望、影响力章节）
- [[source-ed-colonization-guide]] — 殖民手册第3章（派系分布）
- Fandom ED Wiki：Pilots Federation、The Dark Wheel、Sirius Corporation、Core Dynamics、Faulcon DeLacy、Lakon Spaceways、Gutamaya、Saud Kruger、Zorgon Peterson、Brewer Corporation、Azimuth Biotech、Nova Paresa、Aegis、Universal Cartographics（抓取于 2026-11-10）

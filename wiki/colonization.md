---
tags: [entity, game-system, colonization]
type: entity
---

# 殖民系统 (Colonization)

## 概述

殖民是精英：危险于2025年2月26日（游戏内3311年）随"开拓者"（Trailblazers）更新推出（初为 Beta；2025-11-11 Dodec 更新结束 Beta 正式上线）的核心功能。玩家可以宣称无人星系、建造设施、成为**星系架构师**（System Architect），并将名字永久铭刻在银河系中。

### 历史背景

在长达七年的**第二次 Thargoid 战争（3303–3310）**中，8艘 Titan 母舰——每艘隐藏在称为 Maelstrom 的腐蚀性气体云中——入侵人类核心区。反异形飞行员团体（AXI 和独立指挥官）逐艘摧毁了这些 Titan，直至最后一艘——**Cocijo**——于 3310年12月17日抵达 **Sol 星系**，将**地球本身**置于直接威胁之下。社区协调轰炸行动摧毁了 Cocijo，Frontier 宣布：*"战争结束了。我们在自家门口战胜了敌人，现在是重建的时候了。"*

人类文明进入了**"不受束缚(Unbounded)"**的重建与扩张时代。殖民系统正是这一新时代的直接产物——**Brewer Corporation** 获得授权，向独立指挥官开放星系宣称权，人类边疆以空前速度向外扩展。

Colonia（专有地名，指第二人类聚居区，不是英文 colonization“殖民”的缩写）的先例证明，独立殖民可以在远离 Bubble 的地方茁壮成长——这个因 Jaques Station 在 3302年的**灾难性错误跳跃**而意外诞生的区域，如今拥有 72+ 星系、1,250万+ 人口，且**完全独立于三大超级大国**。Trailblazers 将这种力量交到了每位 Commander 手中。

## 殖民流程

### 1. 宣称星系

1. 在已居住星系的**殖民联系人**处操作
2. 支付一次性约 **2500万信用点**（具体金额随主港口类型浮动）
3. 宣称范围：距殖民联系人 **15光年**以内
4. 选择主港口类型（不可逆！）
5. 24小时内部署星系殖民信标
6. 4周内完成主港口建材运输（约**115-135%**标准量，即包含15-35%的基础设施税；社区实测通常为~120-134%）

### 2. 建造设施

完成主港口后，可同时建造最多5个设施。设施分三级：

| 等级 | CP消耗 | CP产出 | 示例 |
|------|--------|--------|------|
| T1 | 无 | 生成T2(Yellow) CP | 小型/中型聚居地、前哨站 |
| T2 | 消耗T2 CP | 生成T3(Green) CP | 大型聚居地、Coriolis空间站、枢纽 |
| T3 | 消耗T3 CP | 无 | Orbis/Ocellus空间站、行星港口 |

### 3. 建筑点（CP）递增成本

T2和T3港口的CP成本随建造数量递增（主港口不计入）：

| 数量 | T2港口成本 | T3港口成本 |
|------|-----------|-----------|
| 第1个 | 3 T2 | 6 T3 |
| 第2个 | 3 T2 | 6 T3 |
| 第3个 | 5 T2 | 12 T3 |
| 第4个 | 7 T2 | 18 T3 |
| 第N个 | 3+(n-2)×2 | (n-1)×6 |

> **关键策略**: 先建T3港口再建T2港口能大幅节省CP消耗。

## 设施类型

### 太空港口
- **T1**: 平民/商业/工业/犯罪/科学/军事前哨站
- **T2**: Coriolis空间站、小行星基地
- **T3**: Orbis空间站、Ocellus空间站、Dodec空间站（自2026-05-07可用游戏内材料建造；50,000 ARX 仅提供一次性即时完成）

### 行星设施
- **T1**: 平民/工业/科学前哨站、小型/中型聚居地
- **T2**: 大型聚居地、各类枢纽
- **T3**: 大型行星港口

### 轨道设施（不可停靠）
- 卫星设施、通讯设施、中继站、太空农场、海盗基地、军事设施、安全设施、研究设施、旅游设施、太空酒吧等

## 初始派系分布

殖民星系的初始4个派系:
1. **60%** - 起始空间站控制派系
2. **20%** - 起始星系控制派系
3. **13%** - 中队绑定派系（或附近第三派系）
4. **7%** - 无政府主义派系

> 从中队所属星系殖民时，中队派系会出现在第三位。

## 独占期

防止"偷袭"机制：
- 架构师独占: **30分钟**
- 中队独占: 额外 **23.5小时**
- 总计 **24小时**保护期
- 单人玩家建议创建单人中队以获得完整24小时保护

## 拆除设施

- 标记拆除 → 下周维护时移除
- 槽位和CP退还在维护时进行
- 主港口**不可拆除**
- 命名权ARX不退还
- CP 可变为负数（保留了使用已拆除设施点数的 T2/T3 设施）
- 依赖型设施需先拆子设施才能拆父设施
- 已投送到被取消工地的商品**丢失且不予退还**
- 已接受的任务随设施被删除

## 星系统计数据与空间站属性加成（主港口 / 后续设施）

每个设施在六项全星系统计数据上列出 **V 形标记**（属性加成）。**4.2.2.0（2025-11-11）殖民系统统计重平衡**：初始主港口权重大幅提高、后续设施权重降低，且**追溯适用于所有已殖民星系**。下表为现行值；旧殖民手册 / 社区指南的 beta 数值已过时，附在末列供比对。

| 属性 | 主港口（现行 4.2.2.0） | 后续设施（现行 4.2.2.0） | 旧值（已过时，4.2.2.0 前 beta） |
|:---|:---|:---|:---|
| 发展值 | **+20%** | **−60%** | 主港口 +40% / 后续 −10%（已过时） |
| 安全值 | **+40%** | **−20%** | 后续 −10%（已过时） |
| 生活质量 | **+40%** | **−52%** | 后续 −20%（已过时） |
| 科技值 | **+20%** | **−66%** | 后续 −25%（已过时） |
| 财富值 | **+40%** | **−70%** | 后续 −25%（已过时） |

> **口径**：上表是「主港口 vs 后续设施」的**星系级属性加成**，不是不同港口类型之间的差别。幸福度不在此表（无 V 形加成，影响每周 CR 奖励）。来源：官方 `raw/update logs/Patch4.2.2.0.md` §Colonisation。

各属性影响概述：

| 属性 | 已知影响 | 社区了解程度 |
|:---|:---|:---|
| **安全值** | 影响星系安全评级（低/中/高）、治安滑块长度；旧版星际代理人出现（4.5.0.0 已移除） | 较好 |
| **科技值** | 决定造船厂和配船服务上线（需35点）、影响船坞库存和模块范围 | 较好 |
| **发展值** | 影响市场中可用和需求的商品数量（具体范围和软上限尚未被社区确认） | 部分 |
| **财富值** | 可能影响经济滑块，确切方式尚不清楚 | 有限 |
| **生活质量** | 可能影响人口增长公式，确切方式尚不清楚 | 有限 |
| **幸福度** | 影响每周CR奖励（每周信用点 = 星系得分 × ≈10,000 × (1+幸福度)）；积极状态提升，消极状态降低；影响较小（很少变化超过±20%） | 有限 |

### 不同主港口类型的属性加成差异（社区观察，无固定值）

- **前哨站（Outpost）变体有专精**：Commercial / Industrial / Criminal / Civilian / Scientific / Military 各自给星系**不同的**属性加成。
- **星港（Coriolis / Orbis / Ocellus）不专精**，都是 Colony 经济；但开服社区样本显示 **Orbis / Ocellus 的加成幅度大于 Coriolis**（这两者彼此数值相同）。
- 社区帖曾列出具体数值（如 Coriolis 安全 −2 / 财富 +2 / 科技 +1；Orbis/Ocellus 安全 −3 / 财富 +7 / 科技 +6），但原作者与跟帖均明确说明**数值因星系而异、开服 beta 样本不准、只作规划参考**——**不要当固定值引用**。
- 真正稳定的类型差异在**建造成本、最大停机坪、人口上限与 CP / 经济链**，见 [[facilities]]、[[population]]、[[strong-weak-links]]。

> 来源：Steam 社区帖《Colonization: Primary Port Choices & Costs》（spam，2025-02，开服首日样本，作者自标 subject to change）；现行星系级加成以上方官方 4.2.2.0 表为准。

## 星系得分与每周CR奖励

每个星系有一个"得分"，基于建造的设施类型（人口不计入）。下表为 [[source-ed-colonization-guide|殖民手册]] 附录 C 的按设施详细得分（原始全表见手册原稿，链接见来源页；译本全文已从 `raw/` 移除）：

| 设施 | 得分 | 设施 | 得分 |
|------|------|------|------|
| Coriolis 空间站 | 8 | Asteroid 小行星空间站 | 8 |
| Ocellus 空间站 | 15 | Orbis 空间站 | 15 |
| Commercial Outpost 商业前哨站 | 3 | Industrial Outpost 工业前哨站 | 3 |
| Pirate Outpost 海盗前哨站 | 3 | Civilian Outpost 平民前哨站 | 3 |
| Scientific Outpost 科学前哨站 | 3 | Military Outpost 军事前哨站 | 3 |
| Satellite Installation 卫星设施 | 3 | Communication Installation 通讯设施 | 3 |
| Space Farm 太空农场 | 2 | Pirate Base Installation 海盗基地设施 | 3 |
| Mining/Industrial Installation 采矿/工业设施 | 2 | Relay Installation 中继设施 | 3 |
| Military Installation 军事设施 | 4 | Security Installation 安全设施 | 3 |
| Government Installation 政府设施 | 3 | Medical Installation 医疗设施 | 4 |
| Research Installation 研究设施 | 4 | Tourist Installation 旅游设施 | 3 |
| Space Bar Installation 太空酒吧设施 | 4 | Civilian Surface Outpost 平民地面前哨站 | 4 |
| Industrial Surface Outpost 工业地面前哨站 | 4 | Scientific Surface Outpost 科研地面前哨站 | 4 |
| Large Planetary Port 大型行星港口 | 15 | Agriculture Settlement 农业聚居地·小 | 1 |
| Agriculture Settlement 农业聚居地·中 | 2 | Agriculture Settlement 农业聚居地·大 | 4 |
| Mining Settlement 采矿聚居地·小 | 1 | Mining Settlement 采矿聚居地·中 | 2 |
| Mining Settlement 采矿聚居地·大 | 4 | Industrial Settlement 工业聚居地·小 | 1 |
| Industrial Settlement 工业聚居地·中 | 2 | Industrial Settlement 工业聚居地·大 | 4 |
| Military Settlement 军事聚居地·小 | 1 | Military Settlement 军事聚居地·中 | 2 |
| Military Settlement 军事聚居地·大 | 4 | Bio Settlement 生物聚居地·小 | 2 |
| Bio Settlement 生物聚居地·中 | 2 | Bio Settlement 生物聚居地·大 | 4 |
| Tourist Settlement 旅游聚居地·小 | 1 | Tourist Settlement 旅游聚居地·中 | 2 |
| Tourist Settlement 旅游聚居地·大 | 4 | Extraction Hub 提取枢纽 | 5 |
| Civilian Hub 平民枢纽 | 5 | Exploration Hub 探索枢纽 | 5 |
| Outpost Hub 前哨枢纽 | 5 | Scientific Hub 科研枢纽 | 5 |
| Military Hub 军事枢纽 | 5 | Refinery Hub 精炼枢纽 | 5 |
| High Tech Hub 高科枢纽 | 5 | Industrial Hub 工业枢纽 | 5 |

$$每周信用点 = 星系得分 \times \approx 10,000 \text{ Cr} \times (1 + 幸福度)$$

> 考虑到所涉及的努力，殖民支付的信用点非常少。一个高度建设的100分星系每周仅支付约100万Cr。作为参考，一艘舰队航母每周运营成本约3000万Cr。

### 架构师折扣
- 建造第10个设施后，作为架构师在该星系购买飞船和改装享受小幅折扣
- 折扣具体百分比未被FDev官方公布（社区估算约3%，非官方数据）
- 此折扣与势力玩法(PowerPlay)折扣叠加尚未经独立验证

## 常见问题 (FAQ)

**Q: 我的精炼厂不生产 CMM Composite 或 Insulation Membrane，为什么？**
- 只有**轨道**精炼厂生产 Insulation Membrane
- 只有**行星**精炼厂生产 CMM Composite 和 Ceramic Composite
- 要获得全套精炼商品，需要一个轨道+一个行星精炼厂

**Q: 如何制造 Battle Weapon、Combat Stabiliser？**
- **Battle Weapon**: 需要由共产主义（Communism）/ 独裁制（Dictatorship）/ 无政府主义（Anarchy）/ 封建制（Feudal）派系控制的高科、工业或**服务**经济港口
- **Combat Stabiliser**: 需要由无政府主义（Anarchy）/ 独裁制（Dictatorship）/ 共产主义（Communism）/ 封建制（Feudal）派系控制的高科港口（仅高科经济）
- **Emergency Power Unit**: 由 Akhenaten 星系30光年内的高科和精炼轨道港口生产，地面工业港口也可生产（不受30光年限制）；Trailblazer巨型飞船为第三个来源

**Q: 如何让星际代理人出现在我的空间站？（4.5.0.0 已移除，旧版存档）**
- ~~星际代理人在低安全值星系和无政府主义派系控制的 Odyssey 定居点生成~~（4.5.0.0 起 Interstellar Factors 已移除，罚款/赏金改在任意 Administrative Contact 处理）
- 殖民服务在每周维护时上线（非即时生成），星系地图显示也随维护更新

**Q: 如何让材料商人或技术经纪人出现？**
- 玩家殖民地目前**无法**拥有材料商人
- 人类技术经纪人需要建造 **Dodec（十二面体）T3 星港**（自2026年5月起可用游戏内材料建造，不再需要ARX购买；ARX（50,000）仅提供一次性即时完成）
- 守护者和天狼星技术经纪人目前不适用于玩家殖民地

**Q: 忘了自己在某星系建了什么，怎么查确切设施类型？**
- 点设施视图里的“拆除”——它只标记为每周拆除且可随时取消，但**拆除视图是游戏内唯一列出确切设施类型的地方**（见 [[facilities]] 的拆除规则）

**Q: 什么样的星系算“好星系”？**
- 没有地面槽位会极大限制选择；建议至少 **10 个地面 + 10 个太空建造槽位**，少于这个数就需要高度专精（见 [[colonization-planning]]）

**Q: 怎么让港口生成运输任务？**
- 设施在**每周四维护后上线**时生成运输任务；也有报告称部分空间站从未获得运输任务，仍在研究中

**Q: 玩家殖民星系的理论最大人口？**
- 假设每个类地行星周围都放 T3 港口并等待约一年达到 31 亿人口，理论上限约 **124 亿**；但超过 50 亿在实践中非常罕见，20 亿以上也不常见（指南口径，含 [待验证] 部分）

## 殖民动机

玩家进行殖民的四大动机：
1. **绘制地图**: 向开放世界添加新内容，拥有设施命名权，将名字永久铭刻在银河系中
2. **创建市场**: 在以前不存在市场（或资源匮乏）的区域创建或加强本地市场经济、增添新服务
3. **游戏奖励**: 每周CR奖励、架构师折扣、建材运输溢价（约20%）
4. **个人创意**: 沙盒游戏中的创造性表达

### 潜在的缺点

- 殖民将人类Bubble扩展到新星系，自然引入标准人类信号源类型。人类信号源是否机械性地"排挤"Thargoid信号源尚未经过独立验证（此说法为推测性质）
- 增加现有星系的任务目标范围 → 已确认削弱经典刷任务星系（如Robigo）效率
- 可能影响海盗大屠杀任务堆叠

## 命名与自定义

- 设施可使用随机生成名称（无限roll，最多重新分配5次）
- 支付 **5,000 ARX** 购买自定义命名权（单设施，购买后无限更改）
- 名称在星系中必须唯一；某些特殊字符和冒犯性字符串被禁止
- 所有设施名称在确认后立即更新（港口和非港口均立即生效）
- 自定义涂装需停靠在目标空间站并以架构师身份操作

## 殖民地与 PowerPlay 整合

### 殖民地如何进入势力系统

当主港口建造完成、殖民成功以后，殖民地变为一个 **"Uncontrolled Populated star system"**（不受势力控制的已开发星系）——此时它**自动成为 PowerPlay 的合法目标**。

> *"当星系殖民工程成功完成后…新建立的殖民地即为不受势力控制的已开发星系，有资格被势力通过 PowerPlay 扩展和控制。"* — Frontier 官方 Trailblazers 说明

### 获取流程

殖民地的 PP 获取遵循标准 PP 2.0 管线：

```
Uncontrolled → Expansion（开拓）→ Contested（争夺）→ Exploited → Fortified → Stronghold
```

**前提条件**: 殖民地必须在某个势力的 **Fortified（20 ly）** 或 **Stronghold（30 ly）** 星系范围内。如果距离太远，需先"搭桥"——殖民中间星系作为跳板。

**获取操作**:
- Pledged 指挥官在目标殖民地星系执行 PP 活动（运输势力商品、上交 Power Data A、贸易/探索数据等）
- **控制分数（Control Score）** 达到阈值即可获取。多方竞争时→最高分获胜，或多方同时达到阈值→进入 Contested 争夺
- 获取成功后系统变为 **Exploited**（最低控制级），然后可逐级巩固至 Fortified→Stronghold

### 关键限制

| 限制 | 说明 |
|------|------|
| **殖民运输不算功勋** | 殖民建设期间运输的数万吨商品**不贡献任何 PP 获取分数**——社区公认的机制脱节 |
| **单人获取极其困难** | 多位指挥官反馈即使达到 Rank 100 也对进度条影响甚微。强烈建议**协调大型中队**进行 |
| **架构师无特殊权力** | 殖民架构师在 PP 获取中**不享有任何特殊能力**——和其他玩家一样是普通参与者 |
| **功勋衰减** | 获取未占领星系当前 **0% 功勋加成**（3.4更新下调）。进攻性削弱敌方星系 +15%。防御性强化 −35% 固定惩罚 |
| **Control Score 每周衰减** | 衰减不会使系统低于当前状态的 **25%**——**仅衰减本身不会降级系统**，必须由敌方主动削弱 |

### 势力范围与 BGS 的区别

> ⚠️ **PowerPlay 控制与 BGS 派系控制是两层独立系统。** 一个星系可以同时拥有联邦对齐的地方派系（BGS层面）又被帝国势力控制（PP层面）——两者互不冲突，但 BGS 派系的影响力分布会**间接影响** PP 活动（如哪些派系提供任务、哪些服务可用等）。

### 战略考量

- **将殖民地搭桥为跳板**: 在 Fortified 30ly 边界处殖民→获取为 Exploited→巩固至 Fortified→以此为新起点再跳 20-30ly——**用殖民系统主动延伸你的势力范围**
- **打造经济引擎**: `economy-types.md` 中描述的经济强链弱链系统影响空间站市场产出——一个建造得当的殖民地可为 PP 盟友提供稳定的势力商品和补给
- **高人口=更难撼动**: `population.md` 的公式同样影响 PP——人口越高的殖民地越难被敌方削弱

## 社区深空殖民项目

> 来源：[System Colonisation（Fandom ED Wiki 镜像，CC BY-SA）](https://elite.mistflux.co.uk/wiki/System_Colonisation)、[Project Galtea 官网](https://projectgaltea.org)、[Frontier 论坛项目帖](https://forums.frontier.co.uk/threads/project-galtea-long-distance-colonization-project.643888)、[Epic Games / Frontier 访谈](https://store.epicgames.com/news/2025-was-huge-for-elite-dangerous-here-s-what-2026-has-to-offer)、[Deep Space Syndicate](https://www.dpss.space/colonisation)。数据截至 3312-11（2026-11），均为**社区项目**，非 Frontier 官方内容；进度数字会随时间变化。

| 项目 | 发起 / 参与 | 目标与进度 |
|------|-------------|------------|
| **Project Galtea**（Fandom 也写 Galatea） | GFJake 于 **3307-02-26**（2025-02-26，Trailblazers 上线当天）创立 | 建"第二个 Colonia"：目标距 Sol **24,481.15 ly**、Sgr A* 以东约 7,321.22 ly 的 **Arcadian Stream**。路线每约 **2,000 ly** 建补给点，分 Recon → Staging → Construction → Stabilisation → Expansion 五阶段。3312-05 突破 **10,000 ly**，3312-08 公路已从 Sol 延伸约 **14,000 ly**，峰值 **24 小时建 42 个前哨 / 推进 480 ly**；官网累计运输约 1.325 亿吨建材 |
| **Grand Tiberian Highway / SagWay** | **Mercs of Mikunn / Dukes of Mikunn** 联合盟友、中队与 500+ 独立飞行员 | 从 bubble 修路到 **Sagittarius A\***。前身 Lagoon Nebula Highway（3308-03 启动，3308-10-18 到达 4,200 ly 外的礁湖星云），后扩展改名并分叉：一支经 Trifid / Omega / Eagle 星云向 Colonia，一支经 Cat's Paw / NGC 6357 向银心。SagWay 于 **3312-09** 穿过 Hollow Veil Nebula（有 Guardian 遗迹）并抵达 **Hen 2-333 许可锁区**，据称向银心完成约 **60%**。Dukes of Mikunn 于 3312-10-24 成为首个**人口破 1 万亿**的派系（1,003,825,444,053 / 7,665 星系），3312-11 控制 8,013 星系 |
| **Sanguineous Rim Highway** | 社区协作 | 向 Seagull Nebula 延伸，3312-09 建补给枢纽，下一站 Rosetta Nebula；3312-09-24 时全银河殖民公路已超 **15,000 ly**（距 Sol） |
| **Shoulder of Orion Expedition** | 3308-03 启动，**400+ 玩家**组织化推进 | 不到一个月殖民近 **250 个星系**，从 bubble 向 Horsehead Nebula 外延伸出一条细长有人链 |
| **Deep Space Syndicate (DPSS)** | 玩家社区，设 Colonization Wing | 在 **Lupus Dark Region** 建"Gamma Lupi Bubble"，提供殖民培训、后勤与协调；自身 PMF 控制 bubble 与殖民区多数母星系 |

> 官方访谈（2026-01）给出的总体规模：截至 3312-02-16 已有 **101,862 个殖民星系、307,014 个太空设施、175,973 个地表设施**；Trailblazers 上线数月内玩家新增约 **8 万个有人星系**（原本 bubble 约 2 万）。这些是全局统计，不是单个项目的成绩。

## 相关页面

- [[economy-types]] — 港口的经济类型获取机制
- [[facilities]] — 设施与港口类型详解
- [[strong-weak-links]] — 强链与弱链机制
- [[colonization-planning]] — 殖民规划策略
- [[population]] — 人口系统
- [[ships]] — 殖民运输船配置
- [[bgs-manipulation]] — 殖民地对BGS的影响
- [[trade-optimization]] — 贸易与运输优化
- [[security]] — 安全值与治安考量
- [[powerplay]] — 殖民星系的势力整合

## 来源

- [[source-ed-colonization-guide]] — 精英：危险殖民手册

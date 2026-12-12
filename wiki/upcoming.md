---
tags: [entity, upcoming, preview]
type: entity
---

# 近期前瞻 (Upcoming Previews)

> 本页整理 Frontier 官方 Dev Log 的发布前瞻，作为历史记录保留。**Law & Disorder 相关内容已于 2026-12-09 随 4.5.0.0 实装**：Copperhead 规格见 [[ships]]，新模块见 [[modules]]，现行犯罪机制见 [[crime-and-punishment]]；版本记录见 [[version-history]]。

## 执法与秩序（Law & Disorder）（免费更新，2026-12-09）

一次主要免费更新（**已于 2026-12-09 实装**），重做犯罪、惩罚、海盗、走私、赏金与权威响应。现有体系见 [[crime-and-punishment]]、[[anarchy-factions]]。

### 犯罪检测与 UCB

- 犯罪不再“全知”：必须由权威**观察并确认**才会进入犯罪记录。
- 犯罪先生成 **UCB（Unconfirmed Bounty，未确认赏金）**：实例内其他人可合法攻击 UCB 持有者；击毁 UCB 持有者可获得该赏金。
- UCB 被权威舰 / Omnipol 扫描，或步行时被无线电举报，才转为正式赏金；**在确认前离开现场可清除 UCB**。
- 定居点物品大多只有被目击窃取才会标记为赃物；重要物品被扫描时仍会标记。
- 犯罪只关联 **Commander**，不再关联飞船或模块。

### 扫描改动

- **赏金扫描仪（KWS，Kill Warrant Scanner）移除**；扫描目标即可看到其全部犯罪并一次性领取总赏金。
- 实例内**被动获得**附近船只的名称、ID、派系、势力与 UCB 信息；UCB 可见使周围飞行员可合法自卫或领取赏金。
- 定向扫描显示飞行员姓名与法律身份，结果会广播给其他船只。
- **空间站匿名访问移除**：站方识别到罪犯会拒绝停靠；在禁火区开火会立刻暴露。

### 六档犯罪与罚款（Tier 0–5）

- 犯罪分 **6 档（Tier 0 Clean / 1 Fines / 2 Low / 3 Medium / 4 High / 5 Extreme）**，越高档权威响应越强；低档可现场缴纳罚款。
- 罚款不再因超时自动变赏金；累积到一定程度才会推入高档，最终变成赏金，最高档权威直接攻击。
- 停机坪滞留时 ATC 会先提出接管并帮你移出，而不是直接升级到致命武力。
- 禁火区展开武器或意外走火（未命中）只警告；继续开火才罚款。
- 可在任意有效地点缴纳；顶级两档需找 **记录清理（Record Cleaner）**，不能在 Administrative Contact 随便结清。11 月开发日志另提到 **Syndicate Administrators** 与**向当地 authorities 投案**也可作为处理途径。

### PvP 犯罪

- 玩家对玩家的犯罪由**飞行员联合会（Pilots Federation）**单独分档处理，响应来自 **ATR**，赏金清偿昂贵。
- 想纯 PvP 可关闭犯罪举报（turn off crime reporting）。

### 恶名度与 记录清理

- 现有 **Notoriety（恶名度）从玩家身上移除**，不再需要等待冷却。
- 恶名度改为**与飞船关联**：被通缉的飞船更容易被扫描，但海盗活动成功率更高；干净飞船可作伪装。
- **记录清理**：位于 Criminal 控制港口的新联系人，付费删除犯罪记录与船体恶名度。
- **星际代理人（Interstellar Factors） 移除**；清偿地点明确可见，不必去犯罪对象派系控制的星系。

### 海盗与走私

- 新增**货物索取系统**：可直接在游戏中向 NPC 船只索要货物，不再只能靠破舱无人机。
- 目标船会根据你的威胁、船体恶名度、“荣誉”声誉与**双方船只的相对实力**决定顺从或反抗；成功后货物可在黑市或 Criminal 星系公开市场出售。
- 走私大幅扩展：**Criminal Markets** 把高价值商品给执法星系的黑市联系人；安保越高考验越大、回报越高。
- 权威不再全知：阻止犯罪信息被传递即可规避记录；配合静默飞行与新模块。

### Criminal 星系

- 有人居住的 **Anarchy 星系改称 Criminal**；**Anarchy** 标签只留给无人星系（永远不会有权机构确认赏金）。
- Criminal 派系拥有治安等级与自己的权威舰（更像“保镖/执法者”，声誉低且带货多时可能反过来抢劫你）。
- 可发布赏金、上交赏金来推高 Criminal 派系影响力，以缓解无政府星系灭绝问题。

### 与 Powerplay 的关系

- 击杀其他势力船只视为战争行为，不发赏金，但仍会被普通权威视为敌对。
- “实施犯罪”类 PP 活动必须对普通平民实施，不能针对任何 Power。
- 权威响应也取决于你与当地控制势力的关系。

### 新模块与新船

| 内容 | 说明 |
|------|------|
| **Scanner Scrambler**（扫描扰频器） | 功能挂点，**全船可用**；被动延长被动扫描与货舱扫描耗时，为规避扫描争取时间；预构 Stellar / Galactic 已装 |
| **FSD Destabiliser**（FSD 失稳器） | **水雷发射器**（小 / 中 / 大型武器槽），全船可用；布设后在周围制造质量锁，阻止目标快速逃离；弹体可被击毁解除（PvP 拦截 / 海盗用）。官方前瞻曾称「单发武器」，实装为水雷 |
| **Manifest Scan Neutraliser**（货舱清单扫描中和器） | 功能挂点，**Copperhead 专属**；需提前触发，使扫描完成时对方看到空货舱 |
| **Emissions Sink Stabiliser**（热排放稳定器） | 可选内部（2 级），**Copperhead 专属**；静默飞行时护盾不再关闭（约 50% 上限），代价是电容与速度下降 |
| **Copperhead**（铜头蛇） | Faulcon DeLacy 中型走私船，**已随 4.5.0.0 于 2026-12-09 实装**（ARX 抢先）；中停机坪、默认 88 t 货舱、C7 配电、2 大型 + 4 中型武器槽、4 功能挂点；完整规格见 [[ships]] |

### 视觉与商店

- Criminal 星系港口远处即可看出归属：停靠门与内部改为紫色霓虹风格，步行社交区加入 Criminal 类 NPC。
- 游戏内 **ARX 商店改版**：统一店面、购物车与网页商店同步、自动登录、精选区、筛选与标签；商店移入主选单，在港口/航母中称为 **ARX Store**；港口、航母与 Holo-Me 外观可直接购买。

## 已实装的相关前瞻（2026-10-20）

- **Anaconda Mk II**：ARX 抢先体验上线，规格见 [[ships]]；官方数据显示 750 t 货舱、C8 配电、2 个 Mk II 采矿优化武器槽等。
- **旧船再平衡**：Asp Scout、Federal Dropship、Imperial Clipper、Type-6、Type-7、Viper Mk IV、Sidewinder、Eagle、Caspian、Mandalay 获得槽位/跳跃/护盾/机动调整（见 [[version-history]]）。
- **Found Adrift**：第 8 个免费 Operations 行动，见 [[operations]]。

## 相关页面

- [[version-history]] — 版本时间线
- [[crime-and-punishment]]、[[anarchy-factions]]、[[powerplay]]、[[pvp]] — 现行机制
- [[modules-optional]]、[[modules-weapons]] — 现有模块
- [[operations]] — Operations 行动列表

## 来源

- Frontier Dev Log：2026-09-24（执法与秩序 首次细节）、2026-10-14（犯罪系统、Anaconda Mk II 规格、旧船再平衡、Found Adrift）、2026-11-26（Copperhead、执法与秩序 视觉、新模块、ARX 商店），抓取于 2026-11-27。
- [4.5.0.0 更新说明](https://www.elitedangerous.com/news/updates/4-5-0-0)（2026-12-09，实装口径优先于前瞻）、[Copperhead ARX 抢先公告](https://www.elitedangerous.com/news/copperhead-available-now-arx-early-access)、[官方前瞻 / 设计访谈](https://www.elitedangerous.com/news/sneak-first-look-faulcon-delacys-copperhead)（2026-12-04）、[官方商店页规格](https://www.elitedangerous.com/store/ships/copperhead)。

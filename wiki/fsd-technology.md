---
tags: [entity, technology, lore]
type: entity
---

# 超光速引擎技术 (FSD Technology)

## 概述

Frame Shift Drive（FSD，时空系切换引擎）是人类当前使用的第五代超光速引擎——逆向工程自捕获的 Thargoid 船舰技术。本页面覆盖 FSD 的技术演进史、工作模式和游戏机制，工程改造详情参见 [[engineering]]。

> FSD 是首个融合**星系内超光速航行（超巡/Supercruise）**和**跨星系跳跃（超空间跳跃/Hyperspace Jump）**两种工作模式的引擎。"Frame Shift（时空系切换）"之名正是来源于它在星系参考系与超空间两套时空系之间切换的工作方式。

## 超光速引擎世代概览

| 世代                   | 时期         | 燃料         | 跳跃时间        | 系内FTL               | 结局                          |
| ---------------------- | ------------ | ------------ | --------------- | --------------------- | ----------------------------- |
| 第一代：世代飞船       | 2097–2150s   | 无（亚光速） | 数代人          | 无                    | 超空间技术突破后淘汰          |
| 第二代：早期超空间引擎 | ~2150s–2800s | 未知         | 慢              | 无                    | 仅限政府/企业                 |
| 第三代：Faraway（Quirium） | 2800s–3174   | Quirium      | **秒级**        | 无                    | 3174年 GalCop 解散→配方丢失   |
| 第四代：Type 2b        | 3174–3297    | 氢气         | **数小时–数天** | 无                    | 3297年 FSD 上市→瞬间淘汰      |
| **第五代：Frame Shift Drive** | 3297–至今    | 氢气/Tritium | **秒级**        | **有（超巡）**      | 当前标准                      |
| **第六代：SCO FSD**    | 3310–至今    | 氢气         | **秒级**        | **有（超巡+过充）** | 逆向工程自 Titan Taranis 残骸 |

> 世代计数从亚光速世代飞船起算；FSD 为第五代，SCO FSD 为第六代。

完整演进史参见 [[lore]] 的「超光速引擎与世界观」与 `raw/game_lore.md` 第十三章。

## FSD 双模式

### 超巡（Low Wake / Supercruise）

星系内超光速航行。压缩飞船前方的空间框架实现 FTL。

- 进入/退出受**质量锁定系数（Mass Lock Factor，MLF）**影响——被高 MLF 舰船拖慢充能
- 留下**超巡尾流（Low Wake Signature）**——可被尾流扫描仪读取
- 充能时间：~5秒

### 超空间 / 超空间跳跃（High Wake / Hyperspace Jump）

撕裂空间进入 Witchspace（超空间）维度，跨星系跳跃。

- **不受任何舰船的 Mass Lock 影响**——PvP 核心逃生机制
- 锁定目标星系的主恒星
- 留下**超空间尾流（High Wake Signature）**——可被尾流扫描仪追踪跳跃目的地
- 充能时间：~15秒


## 增加跳跃距离

| 方法                                   | 加成                | 说明                                                                                  |
| -------------------------------------- | ------------------- | ------------------------------------------------------------------------------------- |
| **FSD 工程改造 G5（Increased Range）** | 显著                | 最高优先级。Felicity Farseer / Elvira Martuuk 提供。实验效果 Mass Manager（质量管理器） |
| **Guardian FSD Booster**               | +4.0 ~ +10.5 ly     | 守护者技术助推器。每船限装一个。Tech Broker 一次性解锁全部 Class 1-5                  |
| **中子星 FSD 超充**                    | ×4（+300%）         | 飞入中子星喷流锥。每次消耗~1% FSD耐久。需 AFMU 维修                                   |
| **白矮星 FSD 超充**                    | ×1.5（+50%）        | 不推荐——射流有效距离短、需贴到引力圈很近，禁区/SOI 大、危险高、FSD 损伤更明显、加成少 |
| **FSD 注入合成**                       | +25% / +50% / +100% | 基础/标准/高级。单次跳跃消耗。不与中子星超充叠加                                      |
| **SCO FSD**                            | 比旧FSD多~8%        | 日常不激活过充即为净正面升级；**唯一结构性劣势是不能降级安装**（必须匹配槽位满级尺寸，低一级报 Incompatible Slot，不能像普通 FSD 装小一级减重） |
| **V1 预改造 SCO FSD（Pre-Engineered SCO FSD）**          | 两种 G5 改造叠加      | 人类科技经纪商用材料兑换；内置 G5 Increased Range + Faster Boot，**不自带实验效果**，Mass Manager 需自找工程师加（见下节） |

### V1 预改造 SCO FSD（Pre-Engineered SCO FSD）

Human Technology Broker 出售的 **Engineered Frame Shift Drive (SCO)**，即 **Pre-Engineered SCO FSD (V1)**。覆盖 **Class 2A–7A**，每级单独兑换（各需 1 个 TDC）。**这是材料兑换（purchase），不是一次性解锁（unlock）**：每交一次材料只得到 1 个模块，直接放进本地方舾装的存储；要第二台必须再交一份材料 + TDC，不能像已解锁模块那样用 Cr 无限购买。人类科技经纪商的其他预改造模块同理（Engineered FSD V1 非 SCO、预改 DSS V1、Engineered Seeker Missile Rack V1、Modified Mining Laser）；耐腐蚀货架、Enzyme 导弹架、Shock Cannon 等普通模块才是一次交材料后永久解锁、可用 Cr 续买。守护者 Modified 武器与救援巨舰的 Azimuth 强化 AX 多管机炮也是按次兑换。它自带 **G5 Increased Range + Faster Boot Sequence**：前者最优质量 **+55%**，后者最优质量 **+15%**、启动时间 −80%、热负荷 +20%（本库 `raw/engineering/edsy-engineering.json` 的 `cfsd_ir` / `cfsd_fb`）。玩家自己改造一个模块只能选其中一条蓝图，这才是它的核心优势；常被提到的「15% 提升」指 Faster Boot G5 的**最优质量 +15%**，并不是跃迁距离直接 +15%。**注意：模块不自带任何实验效果**——到手只有两种 G5 改造，需自己找 FSD 工程师附加实验效果（探索常用 Mass Manager）才能进一步增加航程；Fandom 原话是 *"An experimental effect can be applied to these drives at an FSD engineer, as with normal engineering."*。Fandom 口径为相对常规单蓝图工程改造约 **10% 跃迁距离提升**（随船体质量与驱动级别变化）；与「自行 G5 Increased Range + Mass Manager 的普通 SCO FSD」相比差距往往很小（常见 0–4 ly，部分船/级别普通 SCO 反而略胜），应以 EDSY 按具体配置实算为准。模块本身价值 0 Cr，因此不计入 rebuy。

**兑换材料**（INARA 科技经纪商表，2026-11-26；括号为存储上限）：

| 级别 | Titan Drive Component | Datamined Wake Exceptions | Tellurium | Electrochemical Arrays | Chemical Processors | Propulsion Elements |
|------|-----------------------|---------------------------|-----------|------------------------|---------------------|---------------------|
| 2A | 1 | 10 | 14 | 6 | 9 | 4 |
| 3A | 1 | 12 | 16 | 9 | 11 | 5 |
| 4A | 1 | 13 | 20 | 9 | 13 | 6 |
| 5A | 1 | 15 | 24 | 12 | 14 | 7 |
| 6A | 1 | 15 | 28 | 12 | 16 | 8 |
| 7A | 1 | 16 | 28 | 14 | 18 | 12 |

> 另有非 SCO 的 **Engineered Frame Shift Drive 5A**（Tellurium 26、Electrochemical Arrays 26、Chemical Processors 28、Datamined Wake Exceptions 18），不需要 TDC，但已被预改造 SCO FSD 全面超越。**它同样是人类科技经纪商按次兑换，不是一次性解锁**——每交一次材料只得到 1 个模块，要第二台需再交材料；所有预改 FSD（SCO 与非 SCO）均为按次兑换。

**Titan Drive Component（TDC）** 是关键门槛：

- **来源**：只能在**死亡 Titan 的残骸区**打捞（Titan Graveyard，见 [[alien-sites]]）；扫描货运船也可能发现载荷，可用 Manifest Scanner 识别。
- **风险**：TDC 是**腐蚀性货物**，在货舱中会产生周期性腐蚀伤害，可能损坏模块甚至货舱门导致丢失。务必装**抗腐蚀货架（Corrosion Resistant Cargo Rack）**（见 [[modules-optional#耐腐蚀货舱--抗腐蚀货架]]），并带腐蚀吸收器（Caustic Sink）+ 收集无人机（Collector Limpet）。
- **建议打法（用户口径）**：用**高速小船**带 **RG（Rail Gun）**定点击毁残骸区里不需要的材料/货物——清掉非 TDC 掉落物后更容易刷新出新的掉落（包括 TDC）。同时装 **Point Defence（点防）**拦截海盗的**破舱无人机（Hatch Breaker Limpet）**，避免货舱被撬、TDC 被偷。相关模块见 [[modules-weapons]]、[[modules-utility]]。
- **用途**：除兑换预改造 SCO FSD 外没有其他工程用途；商品条目见 [[commodities]]。

## 超巡过充（SCO）

> SCO（Supercruise Overcharge）由 **Achilles Aerospace** 基于 Titan Taranis 残骸的驱动组件开发，3310年5月正式上市。

- **激活**：超巡中按 SCO 助推键
- **效果**：速度爆发式提升——系内航行缩短至数十秒
- **代价**：⚠️ 非优化船极端油耗（1,800–3,700 t/h）、极端发热、船体失控晃动
- **安装限制（不激活过充时相对普通 FSD 的唯一劣势）**：SCO FSD 必须匹配飞船 FSD 槽位的**满级尺寸**，**不能装低一级来减重**——低级别会报 Incompatible Slot；普通 FSD 则可以降级安装省质量（见 [[ship-operations]]）。来源：Fandom `Frame Shift Drive (SCO)` / Outfitting。**但降级使用通常不必要**：小一级 FSD 省下的质量远不抵最优质量的损失，多数船反而更短腿；只有追求极致减重的特化配装才会考虑，且须以 EDSY 实算确认。
- **SCO 优化船**：共 **12 艘**（Anaconda Mk II、Caspian Explorer、Cobra Mk V、Copperhead、Corsair、Kestrel Mk II、Lynx Highliner、Mandalay、Panther Clipper Mk II、Python Mk II、Type-8 Transporter、Type-11 Prospector），完整列表见 [[ships#完整飞船属性参考]]；Nomad 无 FSD 不适用。「SCO 优化」指超巡过充（Supercruise Overcharge）性能调校，与子船船坞 / Vessel Hangar 无关

### SCO 快捷进站法（"螺旋逼近"）

1. 超巡辅助（SCA）正常航行至目标
2. 接近时**解锁目标**——防止 SCA 自动减速
3. 暂时解除 SCA → SCO 加速冲过目标
4. 重新对准目标 → SCA 重新启动
5. 速度降至蓝色区域 → 激活 SCO 再助推
6. SCA 在超速状态下持续校正航向至 1Mm 范围

> **不要在过远距离（>5光秒）开始超速制动**，否则速度过快无法纠正。

## FSD 安全操作

### 恒星禁区逃生

若在超巡中不慎飞入恒星的 Exclusion Zone（禁区），被强制脱离至普通空间：

1. 保持冷静，不要慌乱充能
2. **立即发射散热片** — 在温度被压下的瞬间开始充能 FSD 至超巡（Supercruise）
3. 恒星辐射会继续加热——散热片只能暂时压住温度，须在冷却窗口内完成充能
4. 超巡充能时间短（5秒 vs 超空间15秒），禁区里每秒都关键——**不要尝试超空间**
5. 成功逃入超巡后立即飞离恒星

> **预防胜于逃生**：超巡中保持油门在蓝色区域（75%）。"IMPACT"警告闪烁时立即减速至零并转向远离恒星。

## 相关页面

- [[engineering]] — FSD工程改造详解
- [[unlockables]] — 解锁装备总表（预改造 SCO FSD 与其他科技经纪商装备）
- [[ship-operations]] — FSD操作、超巡/超空间跳跃
- [[ships]] — 各船型的FSD数据与SCO优化状态
- [[security]] — High Wake/Low Wake 在PvP逃生中的应用
- `raw/game_lore.md` — 完整超光速引擎技术演进史

## 来源

- `raw/game_lore.md` — 第十三章：超光速引擎技术演进史
- [[source-ed-steam-beginner-guide]] — 超巡/超空间跳跃教程
- GalNet 3310年5-6月 — SCO FSD 开发与发布

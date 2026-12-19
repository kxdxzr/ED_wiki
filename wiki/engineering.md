---
tags: [entity, engineering, upgrades, ships, suits, weapons]
type: entity
---

# 工程改造 (Engineering)

## 概述

工程改造是精英：危险中增强飞船模块、地面套装和武器的核心系统。通过解锁分布在银河系中的工程师，使用材料对装备进行等级1-5的改造，并附加特殊实验效果。

本 wiki 的 [[ships]] 页面所有飞船配置数据均基于"完全改造"(Engineered)状态，但改造本身此前无专属解释页面。本页面填补这一空白。

## 核心概念

### 改造等级 (Grade 1-5)
- 每个模块可从 G1逐步升级至G5
- 每个等级消耗不同类型的材料（原始/制造/编码）
- G5比G1的效果提升可达数倍
- 改造效果有随机范围——同等级不同次改造结果不同

### 实验效果 (Experimental Effects)
- 在改造达到一定等级后，可附加一个特殊实验效果
- 每个模块只能有一个实验效果
- 提供独特的超出数值范围的加成（如FSD的"Mass Manager（质量管理器）"等效增加跳跃距离、热扩散等）

## 常见改造目标

### FSD（Frame Shift Drive，时空系切换引擎）— 最重要的改造
- **增加跳跃距离 (Increased Range)**: 最高优先级。G5改造 + 实验效果，二选一：
  - **Mass Manager（质量管理器）**：FSD 最优质量 +4%，等效增加跳跃距离且不增加单跳燃料；Class 5 及以上 FSD 的标准选择，探索/旅行标配。
  - **Deep Charge（深度充能）**：单跳最大燃料 +10%、功耗 +5%，换取小幅单跳距离提升（Class 2–4 上约 <1%）；代价是油耗更高，追求燃油效率仍选 Mass Manager。
  - 选择口径：Class 5+ 用 **Mass Manager**；Class 2–4 可用 **Deep Charge** 换极限单跳距离，但 Mass Manager 更通用。两者材料相同（5× Atypical Disrupted Wake Echoes、3× Galvanising Alloys、1× Eccentric Hyperspace Trajectories），见 [[engineering-experimental]]。
- FSD改造是新手最先应追求的改造
- FSD 世代演进史（世代飞船→早期超空间引擎→Faraway/Quirium→Type 2b→FSD→SCO FSD）详见 [[fsd-technology]]

### 推进器 (Thrusters)
- **肮脏驱动 (Dirty Drives)**: 大幅提高速度与机动性（轻微增加热负荷）
- 实验效果: "拖动驱动"(Drag Drives)进一步提高速度

### 护盾生成器 (Shield Generator)

#### 三种护盾类型对比

| 特性 | Bi-Weave (C级) | Standard (A级) | Prismatic (PP获取) |
|------|---------------|---------------|-------------------|
| **基础强度** | ~比A级弱20% (约D级强度) | 基准值 | ~比A级强20-30% |
| **充能速度** | ~1.5×标准（活跃恢复快得多） | 中等 | 极慢（大型船上一旦破裂几乎不可能在战斗中恢复） |
| **破裂恢复** | 最快 | 中等 | 最慢 |
| **功耗** | 较低 | 中等 | **最高** |
| **重量** | 最轻 | 中等 | **最重** |
| **获取** | 任意空间站 | 任意空间站 | PowerPlay 2.0 模块奖励：宣誓任一势力后按 Rank 解锁**购买权**；各势力解锁等级不同，完整对照见 [[powerplay#势力模块解锁顺序]] |

| 场景 | 推荐护盾 | 改造 |
|------|---------|------|
| **PvE CZ/RES 持久战（中小船）** | **Bi-Weave** | Thermal Resistant + Fast Charge |
| **PvE CZ/RES 持久战（大船）** | **Prismatic** | Reinforced + Hi-Cap |
| **PvP / Wing Assassination** | **Prismatic** + SCB | Reinforced + Hi-Cap |
| **贸易/运输** | **Prismatic** (降1级尺寸) | Reinforced + Hi-Cap |
| **采矿** | **Bi-Weave（双编盾）** | Reinforced + Fast Charge |
| **探索/走私** | **D级 Standard** | Enhanced Low Power + Lo-Draw |
| **Hull-tank中小船** | **Bi-Weave** | Thermal Resistant + Fast Charge |

> **大船补充（用户口径，2026-11-10）**：PvE CZ/RES 持久战如果是大船，推荐 **Prismatic（公主盾）+ Reinforced + Hi-Cap**，已并入上表。

> **Bi-Weave 的数学优势**: Prismatic 比 Bi-Weave 多 ~1,500 MJ（Cutter例），但 Bi-Weave 的更快恢复在大约**6分钟**战斗后会超过 Prismatic 的有效耐久。PvE 持久战用 Bi-Weave，PvP 短爆用 Prismatic。

- **热能抗性 (Thermal Resistant)** 或 **增强低功率 (Reinforced)**
- 实验效果: "快速充能"(Fast Charge)或"高容量"(Hi-Cap)
- ⚠️ 抗性硬上限 **75%** (Patch 4.3.0.1)。护盾增强器只增加容量不加速充能——充能时间不变但要充的总量增加了

#### 护盾电池与护盾增强器（用户口径，2026-11-10）

> 来源：**用户提供**，不是 EDSY 数值。

| 模块 | 场景/类型 | 蓝图 | 实验效果 | 理由 |
|------|-----------|------|----------|------|
| 护盾电池 (SCB) | PvE | Specialised | Boss Cells | 提升回盾量 |
| 护盾电池 (SCB) | PvP | Rapid Charge | Recycling Cell | 缩短启动时间，降低被 Feedback Cascade 命中的概率 |
| 护盾增强器 (Shield Booster) | 通用容量 | Heavy Duty | Super Capacitors | — |
| 护盾增强器 (Shield Booster) | 全抗 | Resistance Augmented | Super Capacitors | — |
| 护盾增强器 (Shield Booster) | 热抗 | Thermal Resistant | Thermo Block | — |

### 能量分配器 (Power Distributor)
- **充能增强 (Charge Enhanced)**: 全面提升SYS/ENG/WEP充能速度
- 实验效果: "超级导管"(Super Conduits；亦称超导线圈/超充能)：WEP/ENG/SYS 容量 -4%、充能 +4%

### 其他核心与装甲推荐（用户口径，2026-11-10）

> 来源：**用户提供**，不是 EDSY 数值；与 EDSY 冲突时以游戏内为准。

| 模块 | 常用选择 | 特殊场景 | 实验效果 |
|------|----------|----------|----------|
| 发电机 (Power Plant) | Overcharged | 需要压热：Armoured；低温船：Low Emissions | 一般 Thermal Spread（散热）或 Stripped Down（降重）；缺电：Monstered |
| 传感器 (Sensors) | 战斗船：D 级 + Long Range | 探索船：D 级 + Lightweight | — |
| 生命维持 (Life Support) | Lightweight（或干脆不改） | 大级别 D 级压质量收益更明显；Reinforced / Shielded 无意义。详见 [[modules-core]] 的 Life Support 段 | — |
| 装甲 (Armour) | Heavy Duty | — | Deep Plating |

### 其他 Optional 内部模块（用户口径，2026-11-10）

> 来源：**用户提供**，不是 EDSY 数值；DSS 一行的工程/预改数值于 2026-11-12 按 Inara 蓝图 177/205 与 Fandom 核对。

| 模块 | 推荐 | 说明 |
|------|------|------|
| 详细表面扫描仪 (DSS) | 预改版本（Engineered Detailed Surface Scanner V1，人类科技商） | 常规蓝图只有一条，直接用预改 V1；**Merc 的 Long Range 版不要买**（升满效果相同但更贵）。数值、材料与对比见 [[modules-optional]] 的 DSS 段 |
| 燃料勺 / 油勺 (Fuel Scoop) | 不必改 | 常规只有 Shielded（只加完整性、功耗翻倍，无意义）；只有 Merc 的 Scoop Rate Enhanced 能 +50% 加油速度，按需。详见 [[modules-optional]] 的 Fuel Scoop 段 |
| 船体增强包 (HRP) | Heavy Duty + Deep Plating | 也可按特定抗性配 Deep Plating；特定抗性通常用**最小的 HRP**，用来平衡装甲抗性 |
| 无人机控制器 (Limpet Controllers) | Lightweight（仅基础四类） | 只有 Collector / Prospector / Fuel Transfer / Hatch Breaker 有工程改造，可选、不完全必要；**Repair / Decontamination / Recon / Research / Multi（含 Universal、Mk II Mining）不能魔改**。 |
| FSD 拦截器 / AFMU / 精炼厂 / MRP | 不必魔改 | AFMU、精炼厂只有 Shielded（只加完整性、功耗翻倍，无意义）；详见 [[modules-optional]] 对应模块段 |

> 燃料勺的 Scoop Rate Enhanced（`ifs_sre`）可直接用于普通燃料勺，消耗红币；不存在需要另购的 Merc 燃料勺模块（用户更正）。本地 EDSY 数据中，MRP 的 Heavy Duty（`imrp_hd`）标注为仅 Merc 模块；DSS 的 Long Range（`iss_lrd`）标注为仅预改造变体，且只适用于 MercGear 的 Long Range DSS。人类科技商的 V1 是另一条固定双 G5 预改，不在 `iss_lrd` 蓝图内。

### 功能模块 (Utility)（用户口径，2026-11-10）

> 来源：**用户提供**，不是 EDSY 数值。

| 模块 | 常用改造 |
|------|----------|
| 箔条发射器 (Chaff) | Ammo Capacity（弹药容量） |
| 散热片发射器 (Heat Sink) | Ammo Capacity（弹药容量）；也可用预改版本 |
| 点防御炮塔 (Point Defence) | Ammo Capacity（弹药容量） |
| 其他 Utility（ECM、Manifest、Wake Scanner；KWS 已于 4.5.0.0 移除） | 暂无推荐口径 |

> **散热片预改版本（用户口径，2026-11-10；2026-12-18 补充：按次兑换而非永久解锁，数值按 Fandom/EDSY 核对）**：Heat Sink 也有预改版本可选（天狼星科技商 Sirius Tech Broker **按次兑换**，每次交材料只给 1 个模块进本地舾装存储，不是一次性解锁），弹药量比自行改造多一发（总弹药 5 vs 自行 G3 Ammo Capacity 4、stock 3）；代价是装填 17.5 s（自行 15 s、stock 10 s），但质量与 stock 相同（自行改造 +100% 质量）。

### 武器

武器改造按武器类型有不同蓝图；所有武器共享一组通用蓝图名称，但具体数值和可用蓝图因武器而异。各武器 stock 数值见 [[modules-weapons]]，完整逐级清单见 [[engineering-blueprints]]（EDSY 2026-10-21）。

> **PP 与 PD 消耗不可混称**：**Power Draw（MW）** 是武器对发电机（PP）的持续功率负载；**Distributor Draw** 是武器从配电器（PD）WEP 电容取用的能量，EDSY 按“每发”记录（光束武器按“每秒”）。两者不是同一项属性：前者影响 PP 供电，后者影响 WEP 电容续航。[[modules-weapons]] 的“功耗 (MW)”与“PD 消耗 (MW)”两列分别给出这两项；PD 改造通常改变电容容量/恢复，武器蓝图则可单独改变 Distributor Draw。

| 通用蓝图 | 效果方向 | 适用场景 |
|----------|----------|----------|
| Overcharged（过充） | 大幅提高伤害；提高 Distributor Draw（PD/WEP 电容消耗）和热负荷 | PvE 战斗、速杀 |
| Efficient（高效） | 适用蓝图可降低 Power Draw（PP/MW）、Distributor Draw（PD/WEP 电容）和热负荷，并小幅提高伤害 | 持续战斗、热敏感配置；主要用于能量武器 |
| Long Range（长距离） | 消除伤害衰减（最高达 6 km），增加弹速 | PvP、远距离交火 |
| Short Range（短距离） | 近距离极大伤害提升，但射程锐减 | 贴身格斗 |
| Sturdy（坚固） | 大幅增加 integrity 和 armour piercing | 需要高穿透力的场景 |
| Focused（聚焦） | 增加射程和 armour piercing，轻微增加热负荷 | 混合型 |
| Lightweight（轻型化） | 减少质量，并降低功耗/电容消耗 | — |

#### 各武器魔改推荐（用户口径，2026-11-10）

> 来源：**用户提供**，不是 EDSY 数值；与 EDSY 冲突时以游戏内为准。SRB = Short Range（短距离）。

| 武器 | 主改造 | 实验效果 | 说明 |
|------|--------|----------|------|
| Beam Laser | Long Range / Efficient | Oversized、Flow Control；治疗类（Concordant Sequence / Regeneration Sequence）视用途 | 激光伤害衰减从 600 m 开始，Long Range 移除衰减；Efficient 降产热与 PD 消耗，适合近身缠斗 |
| Burst Laser | Long Range / Efficient | Oversized；PvE 可 Thermal Shock（CZ 迫使 NPC 停机）；另有 SRB + Inertial Impact 近身爆发（邪道玩法） | 同上 |
| Pulse Laser | Long Range / Efficient | Oversized；PvE 可 Thermal Shock（CZ 迫使 NPC 停机） | 同上 |
| Cannon | Short Range（SRB） | Oversized / Auto Loader | — |
| Fragment Cannon | Overcharged（OC）；或 Merc 预改造 **Double Screaming**（双啸，社区称“尖叫喷”，红币） | 装填（Screening Shell） | 用户口径：OC 配装填；Double Screaming 爆发输出非常高，适合近距离一轮爆发，代价是射程与持续射速 |
| Multi-Cannon | Overcharged 或 Short Range（SRB），按缠斗距离二选一 | H 级：Auto Loader；其他：Incendiary Rounds；小型：一个 Corrosive Shell + 一个 Emissive Munitions | 两者相对原装都加伤，但不能笼统说谁更高：同等级 MC 蓝图 G1-G5 的 OC 伤害加成为 +30/+40/+50/+60/+70%，SRB 为 +27/+39/+51/+63/+75%（OC 仅 G1-G2 略高，SRB 在 G3-G5 略高）。SRB 射程更短（有效射程约 1.5 km、伤害衰减起点比 OC 近约 500 m）；实际输出还取决于交战距离。MC 是实弹（动能）武器，对发电机（PP）和配电（PD，WEP 电容）的需求本来就低——即使 OC/SRB 抬高了功耗与电容消耗，绝对值仍远低于激光，因此适合功率/配电紧张的配装或长时间持续开火（用户口径 2026-11-11）。 |
| Plasma Accelerator | Efficient | Thermal Conduit（TC）；可另带一个 Target Lock Breaker / Dazzle Shell / Dispersal Field；PvE 可用 Plasma Slug | 若热量不足以触发 TC，可带少量 SRB（Short Range）武器补热 |
| Rail Gun | Long Range 或 Short Range（SRB） | Feedback Cascade / Super Penetrator / Plasma Slug | — |
| Missile Rack（Pack-Hound） | High Capacity | Drag Munitions；另可选 Overload Munitions（转热伤）、Thermal Cascade（提升热量）、Oversized（加伤害） | Pack-Hound 不能对地 |
| Missile Rack（对地/直射） | High Capacity | Oversized | 对地/直射用途，非 Pack-Hound |
| Torpedo Pylon | 无所谓（G5 可选 Sturdy 降产热 / Lightweight 减重） | 按用途：Reverberating Cascade（破盾）/ 反 FSD（Mass Lock Munition）/ Penetrator Payload（模组破坏） | 通常 G1 即可；点 G5 时选 Sturdy 或 Lightweight |
| Mine Launcher | Rapid Fire（点满） | 按用途选破盾/反 FSD 等（同鱼雷） | — |

> **Plasma Slug（油弹）**：Plasma Accelerator / Railgun 的燃料弹药实验效果，每发 **0.022 t**、约 **45 发/吨**，伤害 -10%（电磁炮版另 -40% 热负荷）。油勺补油等于免费补弹，但它与跳跃、SCO 共用油箱；小油箱船慎用。完整油耗表见 [[engineering-experimental]]。

#### Multi-Cannon（多管机炮）— G5: Tod "The Blaster" McQuinn

Tod McQuinn（Wolf 397 / Trophy Camp）是 Multi-Cannon 与 Rail Gun 的 G5 专精工程师。EDSY（2026-10-21）中 MC 共有 8 条常规蓝图；另有 **红币（Merc Coins）预改造变体 Rapid Phase（`wpn_rp`）**。Merc 蓝图 Plasma Conversion 仅适用于光束/爆裂/脉冲激光的 Merc 模块，不适用于 MC：

| 蓝图 | 效果方向 |
|------|----------|
| Efficient（高效） | 降低功耗/电容消耗/热负荷，小幅提高伤害 |
| High Capacity（高容量） | 增加弹匣与总弹药，代价是质量与功耗 |
| Lightweight（轻型化） | 大幅降低质量与功耗/电容消耗，代价是完整度 |
| Long Range（长距离） | 增加射程与弹速，消除伤害衰减 |
| Overcharged（过充） | 大幅提高伤害，代价是功耗/热负荷/弹匣容量 |
| Rapid Fire（速射） | 提高射速、缩短装填，代价是伤害与散射 |
| Short Range（短距离） | 大幅提高近距离伤害，射程锐减 |
| Sturdy（坚固） | 提高完整度与穿透力，代价是质量 |

**红币预改造：Rapid Phase（快速相位）**

Rapid Phase 是 Operations 4.4 的预改造 Multi-Cannon 变体，不能用普通工程师蓝图改造；其 G1-G5 升级消耗 **红币** 与工程材料。

| 项目 | 内容 |
|------|------|
| 蓝图 ID | `wpn_rp` |
| 适用 | 仅 Rapid Phase Multi-Cannon 预改造变体 |
| 效果 | +每轮投射量、弹匣容量、射速；−最大射程、+抖动 |
| 完整数值 | [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]] |

**Overcharged（过充）G1-G5**

| 等级 | 伤害 | 电容消耗 | 热负荷 | 弹匣容量 | 材料（每次 roll） |
|------|------|----------|--------|----------|------------------|
| G1 | +30% | +15% | +3% | -3% | 1× Nickel |
| G2 | +40% | +20% | +6% | -6% | 1× Nickel、1× Conductive Components |
| G3 | +50% | +25% | +9% | -9% | 1× Nickel、1× Conductive Components、1× Electrochemical Arrays |
| G4 | +60% | +30% | +12% | -12% | 1× Zinc、1× Conductive Ceramics、1× Polymer Capacitors |
| G5 | +70% | +35% | +15% | -15% | 1× Zirconium、1× Conductive Polymers、1× Modified Embedded Firmware |

> ⚠️ 旧 `raw/engineering-manifest-3-weapons.md` 的 MC 段（伤害 +15%→+55%，Mechanical Scrap 系材料）与 EDSY/Inara 当前数据不符，已按 EDSY 更正。材料为每次 roll 消耗，G1→G5 需要多次 roll。完整 90 条蓝图见 [[engineering-blueprints]]，86 条实验效果见 [[engineering-experimental]]。

**实验效果**

| 实验效果 | 说明 | 推荐度 |
|----------|------|--------|
| Auto Loader | 射击中持续装填，无需手动装弹 | ⭐⭐⭐ |
| Corrosive Shell | 降低目标船体硬度，使其受到的全伤害提高；弹药上限 -20%，同类效果不叠加 | ⭐⭐⭐ |
| Incendiary Rounds | 约 90% 伤害转为热能，用于打击护盾；连发间隔 +5.3%、热负荷 +200% | ⭐⭐ |
| Oversized | 伤害 +3%、功耗 +5%，通用基础选择 | ⭐⭐ |

MC 还可用 Double Braced、Emissive Munitions、Flow Control、Multi-Servos、Smart Rounds、Stripped Down、Thermal Shock 等实验效果；完整 86 条见 [[engineering-experimental]]。

### 地面套装与武器 (Odyssey)
- Odyssey 中可对套装和手持武器进行工程改造
- 使用**独立的材料池**（Goods / Chemical / Circuit / Tech / Data）
- G1→G5每级解锁一个改装槽位，最多4个改装
- 详情参见 [[odyssey#个人装备]] 和下方 [[#地面套装与武器-Odyssey]]
- 预改造 G2-G3 装备可在高人口军事经济空间站的 Pioneer Supplies 购买（每周四刷新）

## 材料系统

### 飞船改造材料（三类）

| 类型 | 获取方式 | 用途 |
|:---|:---|:---|
| **原始 (Raw)** | 行星表面SRV采集、采矿（见 [[mining]]） | 基础改造材料 |
| **制造 (Manufactured)** | 击毁飞船残骸、信号源 | 中级改造材料 |
| **编码 (Encoded)** | 扫描飞船/信标/定居点数据点 | 高级改造材料 |

> 完整 146 种材料的目录（含等级、工程用途、合成用途和来源）见 [[materials]] 与 `raw/materials/_index.json`；商品侧见 [[commodities]]、[[rare-commodities]]，总览见 [[commodities-and-materials]]。本页后续的采集点/工程师信息为本地整理，材料条目以该目录为索引。

### Odyssey 地面材料（五类）

| 类型 | 获取方式 | 用途 |
|:---|:---|:---|
| **Goods** | 任务奖励、定居点储物柜、Impact Site卫星 | 升级和改装基础材料 |
| **Assets - Chemical** | 定居点储物柜、Bartender交换 | 套装升级、化学改装 |
| **Assets - Circuit** | 同上 | 武器升级、电子改装 |
| **Assets - Tech** | 同上 | 套装/武器升级、技术改装 |
| **Data** | 数据端口下载、任务奖励 | Engineer解锁、高端改装 |

### 材料交易商 (Material Trader)
- 飞船材料：三种类型各有独立的交易商（原始/制造/编码），按比例跨级交换
- Odyssey 材料：通过站点大厅的 **Bartender（酒保）** 在同类别内交换
- 使用 Inara 搜索最近的交易商

> 玩家殖民地目前**无法**拥有飞船材料商人。

### 飞船材料最佳获取点 (Material Farming)

社区把飞船材料刷取总结成三条循环：**原始 → 脑树（Brain Trees）点位**、**编码 → Jameson 坠机点**、**制造 → HGE 信号源**。思路都是先刷最丰产的一种 G4/G5，再找材料交易商向下或跨类兑换。

> **现行版本**：**脑树 / 水晶碎片等原始材料点按坐标直飞**——**Biological Signals 是旧版本机制**，DSS 生物信号已不再用于定位这些点。**Jameson 坠机点与坠毁 Anaconda 不受影响，仍可按旧步骤用 DSS 扫描定位**；HGE 等超巡信号源也照旧按信号找。

| 类型 | 社区点位 | 核心产出 |
|------|----------|----------|
| 原始 Raw | **脑树新点位**：Synuefe、HR 3230、35 G. Carinae | G4 Polonium、Tellurium、Selenium、Technetium、Antimony、Ruthenium、Yttrium；有的点可同时刷两种 |
| 编码 Encoded | **Jameson 坠机点**（HIP 12099 1 B） | G5 Adaptive Encryptors Capture、G4 Atypical Encryption Archives |
| 制造 Manufactured | HGE 高等级信号源 | G5 Imperial Shielding、Core Dynamics Composites 等 |

#### 制造材料 (Manufactured) → HGE 信号源

**核心策略**: 收集 G5 材料，通过材料交易商向下兑换 G1-G4。单个 HGE 可几乎填满一种 G5 材料。

| 星系 | 掉落 (100%保证) |
|------|----------------|
| **EZ Aquarii** | Core Dynamics Composites, Proto Heat Alloys, Proto Radiolic Alloys (2-3个HGE) |
| **21 Eridani** | Imperial Shielding |
| **Laguz** | Imperial Shielding |
| **LTT 3010** | Proprietary Composites, Core Dynamics Composites |
| **LP 413-18** | Proprietary Composites, Core Dynamics Composites |

**HGE 状态-材料速查表**:

| 星系状态 | 掉落 G5 材料 |
|----------|-------------|
| Boom (帝国) | Proto Heat Radiators, Proto Radiolic Alloys |
| Boom (独立) | Proto Light Alloys, Proto Radiolic Alloys |
| War / Civil War | Military Grade Alloys, Military Supercapacitors |
| Civil Unrest | Improvised Components |
| Outbreak | Pharmaceutical Isolators（极稀有——推荐用 Imperial Shielding 6:1向下兑换代替） |
| 帝国星系 | Imperial Shielding（最丰富G5——大量收集后跨类兑换） |
| 联邦星系 | Core Dynamics Composites, Proprietary Composites |

**HGE 操作流程**:
1. 装配收集无人机控制器(≥3主动无人机)+货舱+大量无人机
2. 用 Inara 查找高人口+目标状态的星系
3. 进入剩余时间 ≥15分钟的 HGE → 部署无人机收集
4. **重登刷新**: 退出到主菜单（Solo 最快）→ 重新登录 → HGE 重生在船后（可反复刷至满仓）
5. 在材料交易商处向下兑换 (如 Patterson Enterprise, Sirius 星系)

**高效全材料循环路线**:
- 脑树新点位 (Raw) → Jameson Crash Site (Encoded) → EZ Aquarii HGE (Manufactured) → Magnus/EZ Aquarii (数据交易商) → Patterson Enterprise/Sirius (制造交易商) → Solo Orbiter/Altair (原始交易商)
- 旧果子园 HIP 36601 / Outotz LS-K D8-3 距离较远；离 Bubble 近的替代点位见下方脑树表。

> **Dav's Hope** (Hyades Sector DR-V c2-23, A 5, 44.8/-31.3): 已被大幅削弱——主要掉落 G1-G4。仅推荐用于 SRV 练习或补足低级材料。HGE 效率远超 Dav's Hope。

#### 编码材料 (Encoded) → Jameson 坠机点（前代主角）

**地点**: **HIP 12099 1 B**，地表坐标约 **-54.38, -50.36**（社区常用 -54.3803, -50.3575；Fandom 记录 -54.3735, -50.3516）。

这里是初代《Elite》（1984）玩家角色 **CMDR John Jameson** 的坠机点，社区称“前代主角坠机点”。残骸是一艘 Cobra Mk III（舷号 JJ-386），周围一圈通信控制点可扫描。

**装备**: SRV + 行星车库、DSS（首次定位用）、SRV 自带的**数据链接扫描仪（Data Link Scanner）**。无需武器、货舱或无人机。

**产出**: 2024 年 18.08 更新后由 4 个扫描点增加到 **9 个**，每个点约 30+ 单位：

| 材料 | 等级 | 类别 | 扫描点 |
|------|------|------|--------|
| **Adaptive Encryptors Capture** | G5 | Encryption Files | 5 个 |
| **Atypical Encryption Archives** | G4 | Encryption Files | 4 个 |
| Cracked Industrial Firmware | G3 | Encoded Firmware | 少量 |
| Modified Consumer Firmware | G2 | Encoded Firmware | 少量 |

**流程**:
1. 进入 HIP 12099，DSS 扫描 1 B，导航面板会出现 **Jameson Crash Site**；也可直接按坐标 **-54.38, -50.36** 飞到残骸。
2. 降落后把 SRV 停在船骸后方，炮塔模式基本能覆盖主集群；最远的几个点需要往前挪一点。
3. 扫完 9 个点，出现“储物已满”后退出到主菜单再进（不必退桌面），重复扫描。
4. 在 **Diaguandri 的 Ray Gateway**（约 2 跳）找 Encoded 材料交易商，把多余的 Adaptive Encryptors Capture / Atypical Encryption Archives 换成缺的 G5。通常 1–2 轮即可把 G5/G4 刷满。

**Datamined Wake Exceptions** (SCO FSD 需要): 装配**尾流扫描仪（Frame Shift Wake Scanner）**在繁忙空间站外扫描高能量尾流。**Famine 状态**星系产出更高。或通过任务面板获取——任务奖励的编码材料数量已被大幅提升。

**被动基础扫描**：在超巡或常规空间**锁定 NPC 船并持续把它保持在传感器扫描角内**，飞船会**自动完成基础扫描**——**锁定与对准需要玩家操作，但扫描动作本身不需要额外的扫描按键或扫描模块**；偶尔获得编码数据（以护盾/排放类数据为主）。但这**不是「装上广角传感器飞过去就自动扫全部 NPC」**——玩家仍需主动锁定并对准目标。广角传感器工程（Wide Angle Sensors）只是**扩大可扫描角度**、减轻对准负担，并不改变掉落本身。掉落种类/等级随机，随目标类型（运输船 / 战斗船 / 军舰）而异；「每 3–5 个 NPC 掉一次」没有权威来源，不要按固定掉率硬算。需要高速刷数据仍优先用 Jameson 坠机点（见上文）或尾流扫描仪。来源：Fandom《Encoded Materials》、ED-DSN《Materials and data》。

#### 原始材料 (Raw) → 脑树新点位（社区坐标图）

> 这张社区整理的点位图给出的是 **Brain Tree 脑树农场**，也就是社区说的 **「新果子园」**（对应 HIP 36601 / Outotz LS-K D8-3 水晶碎片路线的「旧果子园」）。**Biological Signals 是旧版本机制**，现行版本不再通过 DSS 生物信号定位树群；按坐标直接飞到树群，再按方位角在 patch 之间移动。图中 8 个点位距 Sol 约 **418–461 ly**，可作为 HIP 36601 水晶碎片路线的近距离替代。
>
> **同一实体**：这里的脑树与 [[exobiology]] / [[alien-species]] 中可采样的 **Brain Tree 属**（Aureum、Roseum 等 8 种）是同一类地表生物；同一批树既能打出材料，也能用月神套装的基因采样器采样（采样流程见 [[exobiology]]，物种条件见 [[alien-species]]）。区别只在目标：刷 G4 材料不用做生物学采样，做外星生物学职业则按采样流程走。
>
> **「果子」口语歧义**：社区「果子」既可指**水晶碎片**，也可指**脑树树冠上打下来出 Phloem Excretion 的「果子」**；本页用「脑树」与「旧果子园（水晶碎片）」区分两者，查简称时按上下文判断。

| 材料 | 点位 | 星系 / 行星 | 起点坐标 | Patch 顺序（纬度, 经度） | 方位角 | 整片产量（约） |
|------|------|--------------|----------|--------------------------|--------|----------------|
| Polonium | **Cape Horn** | Synuefe AA-P c22-7 / 5 c | 28.97, 133.48 | 28.97, 133.48 → 28.86, 133.51 → 28.84, 133.63 → 28.76, 133.74 | 165° → 100° → 130° | 201 |
| Tellurium | **Snake Wizard** | Synuefe SE-V b49-4 / B 3 a | -50.97, 63.98 | -50.97, 63.98 → -51.10, 64.25 → -51.26, 64.61 → -50.93, 65.13 | 125° → 125° → 45° | 204 |
| Selenium | **Snake Wizard** | Synuefe SE-V b49-4 / B 3 a | -51.48, 63.90 | -51.48, 63.90 → -51.47, 63.77 → -51.50, 63.64 | 280° → 255° | 237 |
| Technetium + Selenium | **Block Valley** | HR 3230 / 3 a a | 17.89, 173.34 | 17.89, 173.34 → 18.11, 173.39 → 18.11, 173.25 → 18.22, 173.12 | 10° → 270° → 310° | Tc 237 / Se 180 |
| Antimony | **Goose** | 35 G. Carinae / 1 e | -45.40, -136.00 | -45.40, -136.00 → -45.35, -135.75 → -45.51, -135.70 → -45.58, -135.81 → -45.63, -135.83 | 80° → 160° → 220° | 198 |
| Technetium | **Beaver** | 35 G. Carinae / 2 a | 42.95, -155.74 | 42.95, -155.74 → 43.00, -155.55 → 43.05, -155.55 → 43.08, -155.32 → 42.95, -155.27 | 60° → 75° → 160° | 180 |
| Ruthenium | **Twin Peaks** | 35 G. Carinae / 2 c | -48.82, 2.72 | -48.82, 2.71 → -48.84, 3.10 → -48.86, 3.36 | 95° → 95° | 192 |
| Yttrium | **Ostrich** | 35 G. Carinae / 2 d | 37.92, -136.93 | 37.92, -136.93 → 38.08, -136.90 → 38.17, -136.82 | 10° → 30° | 237 |

**地形提示**（按地表 void 的形状找）:
- **Cape Horn（Polonium）**：void 形状像南美洲；起点在小丘台地上，4 个 patch。旁边的坑还会掉 Tin、Molybdenum、Chromium、Zinc、Germanium。
- **Snake Wizard（Tellurium / Selenium）**：void 像“蛇巫师”；Tellurium 从头部附近的重叠小坑起步，沿直线走到小丘后左转；Selenium 在靠 Tellurium 起点的小丘/小坑起步，3 个 patch。
- **Block Valley（Selenium + Technetium）**：大型山地陨石坑的对面，方形山谷旁；4 个 patch，可一次拿两种 G4。
- **Goose（Antimony）**：星球上最大的“鹅形” void；起点在右翼下方的小坑边缘，5 个 patch。
- **Beaver（Technetium）**：海狸形 void，起点在尾部下方、两个中等山丘旁；5 个 patch。
- **Twin Peaks（Ruthenium）**：双峰 void，起点在三条陨石坑之间的狭窄山脉旁；3 个 patch 直线排列。
- **Ostrich（Yttrium）**：鸵鸟形 void 覆盖极点，起点在头和眼上方；3 个 patch，近乎直线。

**装备**: Flak Launcher（破片发射器）、**收集型无人机控制器（Collector Limpet Controller）**（建议 4–8 架）、货舱与足量 limpets；SRV 可选。**不需要 DSS**；旧版的生物信号定位已失效，按坐标直飞即可。

**流程**:
1. 直接按起点坐标飞到树群上方/旁边；脑树是地表实体，靠近就能看到。**Biological Signals 只存在于旧版本，现行版本只能顺着坐标找。**
2. 用 Flak 打树冠释放 Phloem Excretion；随后**垂直爬升到约 1,000 m**（社区实测 900–1,250 m 都能刷，700–800 m 也有人成功），把船摆平（俯仰、横滚都归 0°）再放 Collector 无人机，让它们垂直下落到地面材料上。
   - **不能太低**：低于约 **600 m** 时脑树不会卸载（不 de-render），无人机容易挂在树冠/地形上直接报废。
   - **不能太高**：收集无人机的作用距离由控制器等级与评级决定（C1C 1,000 m、C1A 1,200 m、C1B 1,400 m、C3B 1,540 m、C5B 1,820 m，EDSY 数据），超出就够不到地面上的材料。
   - 旧攻略（4.x 早期社区点位图）写「拉高到 500 m 以上」，偏低且容易卡无人机；现行社区通行口径是 **~1 km**。俯仰不水平时无人机是斜着飞出去的，同样会撞树。
3. 按表中的方位角飞向下一个 patch（船或 SRV 对准角度，按坐标修正）；每个点位 3–5 个 patch。
4. 拾完退出到主菜单重进刷新；G4 每种上限 **150**，表中“整片产量”是 patch 总量，不是必刷值。
5. 回 Bubble 后在原始材料交易商（如 Altair 的 **Solo Orbiter**）向下或跨类兑换。

#### 旧果子园（HIP 36601 / Outotz LS-K D8-3，水晶碎片历史路线）

> 这是 2020–2024 年流行的水晶碎片路线，距 Sol 约 1,500–1,800 ly。旧版靠 DSS 生物信号编号定位，**现行版本已不显示这些信号，只能按坐标**；部分版本有点位缺失报告。本页另列的脑树坐标图是不同类型的材料点，不能把两者混为一谈。

| 材料 | 星系 | 行星 | 参考坐标 | 备注 |
|------|------|------|----------|------|
| Polonium | HIP 36601 | C 1 A | -57.4599, 126.9543；或 -28.25, -2.54 | 全行星都有；旧资料标 bio 1 |
| Ruthenium | HIP 36601 | C 1 D | -24.6, 105.35；或 -51.2639, 14.7291 | 山谷内，低飞寻找 |
| Tellurium | HIP 36601 | C 3 B | 67.00, 131.75；或 -17.6769, -55.1800 | 旧资料标 bio 4 |
| Technetium | HIP 36601 | C 5 A | 3.746, 78.68；或 3.55, 111.5415 | 旧资料标 bio 1 |
| Yttrium | Outotz LS-K D8-3 | B 5 A | -1.9216, -145.7013 | — |
| Antimony | Outotz LS-K D8-3 | B 5 C | -62.4905, 80.2426；或 -66.0147, 83.6553 | — |
| Selenium | HR 3230 | 3 A A | 45.66, -30.49；或 52.6, -165.8786 | 也可直接用上面的 Block Valley 新点 |

> 坐标是社区确认的其中一处；该表属于旧版水晶碎片资料，其中的 bio 编号也只是旧版 DSS 生物信号标注。**现行版本不再显示这些信号，导航只能按坐标。**

#### 备选：坠毁 Anaconda（离 Bubble 近）

**坠毁 Anaconda**（15-16 个货架）:

| 星系 | 行星 | 备注 |
|------|------|------|
| **Koli Discii** | C 6 A | ~28.56, 7.16；平坦地形（推荐） |
| **Orrere** | 2 B | ~43.81, -173.97；斜坡——材料会滚动 |
| **HIP 16613** | 1 A | ~-11.02, -95.69（Live 4.0）；另一个坠毁点 |

**流程**: DSS 扫描行星 → 锁定"Crashed Ship"信号（也可按上表坐标直飞）→ 用 SRV 射击货架并收集材料。适合不想跑 400 ly、或需要补低级材料时使用。

**交易商**: Solo Orbiter, Altair 星系（原始材料交易商）。

## 常见工程师解锁

> 完整工程师数据库参见 `raw/engineers-database.md`。以下为按地域分组的全工程师列表。

### 一、Bubble 飞船工程师 (按解锁阶段)

#### 入门级（公开信息即可解锁，无需推荐人）

| 工程师 | 位置 | 专长 (最高等级) | 解锁条件 |
|--------|------|---------------|---------|
| **Felicity Farseer** | Deciat / Farseer Inc. | FSD (G5), Thruster (G3), DSS (G3) | 探索 Scout + 1 Meta-Alloy |
| **Elvira Martuuk** | Khun / Long Sight Base | FSD (G5), Shield Gen (G3), Thruster (G2) | 距起始区 300ly+ 旅行 |
| **The Dweller** | Wyrd / Black Hide | Power Distributor (G5), Pulse Laser (G4) | 黑市卖出 5 件货物 |
| **Liz Ryder** | Eurybia / Demolition Unlimited | Missile (G5), Torpedo (G5) | Eurybia Blue Mafia Cordial |
| **Tod McQuinn** | Wolf 397 / Trophy Camp | Multi-Cannon (G5), Rail Gun (G5) | 上交 10万Cr 赏金 |

#### 中级（需要推荐人 + 额外条件）

| 工程师 | 位置 | 专长 (最高等级) | 推荐人 | 额外条件 |
|--------|------|---------------|--------|---------|
| **Zacariah Nemo** | Yoru / Nemo Cyber Party Base | Fragment Cannon (G5) | Elvira Martuuk | Party of Yoru Friendly |
| **Lei Cheung** | Laksak / Trader's Rest | Shield Gen (G5), DSS (G5) | The Dweller | 50+ 市场交易 |
| **Hera Tani** | Kuwemaki / The Jet's Hole | Power Plant (G5), DSS (G5) | Liz Ryder | 帝国 Outsider |
| **Juri Ishmaak** | Giryak / Pater's Memorial | Mine (G5), Sensors (G5) | Felicity Farseer | 战斗 Expert |
| **Selene Jean** | Kuk / Prospector's Rest | Armour (G5), HRP (G5) | Tod McQuinn | 采矿 500t |
| **Marco Qwent** | Sirius / Qwent Research Base | Power Plant (G4) | Elvira Martuuk | Sirius Corp Allied |
| **Ram Tah** | Meene / Phoenix Base | Utilities (G5) | Lei Cheung | 探索 Surveyor |
| **Broo Tarquin** | Muang / Broo's Legacy | 全激光 (G5) | Hera Tani | 50 Fujin Tea |
| **Didi Vatermann** | Leesti / Vatermann LLC | Shield Booster (G5) | Selene Jean | 贸易 Merchant |

#### 高级（深层解锁链）

| 工程师 | 位置 | 专长 (最高等级) | 推荐人 | 额外条件 |
|--------|------|---------------|--------|---------|
| **Prof. Palin** | Maia / Palin Research Centre | **Thruster (G5)** | Marco Qwent | 25 Sensor Fragments |
| **Chloe Sedesi** | Witch Head Nebula / Cinder Dock | **Thruster (G5)** | Marco Qwent | — |
| **Col. Bris Dekker** | Sol / Dekker's Yard | FSD Interdictor (G4) | Juri Ishmaak | 联邦 Midshipman |
| **Lori Jameson** | Shinrarta Dezhra / Jameson Base | Sensors/DSS (G5), Life Support (G4) | Marco Qwent | 战斗 Dangerous |
| **Tiana Fortune** | Achenar / Fortune's Loss | Scanners (G5), Limpets (G5) | Hera Tani | 帝国 Earl |
| **The Sarge** | Beta-3 Tucani / The Beach | Cannon (G5), Limpets (G5) | Juri Ishmaak | 联邦 Midshipman |
| **Bill Turner** | Alioth / Turner Metallics Inc | Plasma Accel (G5), DSS (G5) | Selene Jean | Alioth Independents Allied |

### 二、Colonia 飞船工程师 (~22,000ly)

#### 如何前往 Colonia

| 方法 | 耗时 | 说明 |
|------|------|------|
| **中子星高速公路** | ~40分钟-2小时 | 用 Spansh 规划中子星跳跃链。需 AFMU 维修 FSD 耐久。装备油勺 |
| **Colonia Bridge** | 悠闲多日 | 56艘 Brewer Corp 巨型飞船每400-500光年间隔——可逐站停靠加油/维修 |
| **航母跳跃** | ~15小时 | 500ly/跳 × ~44跳。~1/4满油可完成全程。约需11,000吨 Tritium |
| **常规飞行** | 数天-数周 | 不推荐——除非配合探索目标 |

> Bubble G5 缺失的生命维持系统（Life Support）、油勺（Fuel Scoop）、精炼（Refinery）、AFMU、FSD Interdictor 的 **G5 改造在 Colonia 独占**。

| 工程师 | 位置 | 独占 G5 改造 | 推荐人 |
|--------|------|------------|--------|
| **Mel Brandon** | Luchtaine / The Brig | FSD Interdictor, Shield Cell Bank (G4) | Elvira Martuuk |
| **Marsha Hicks** | Tir / The Watchtower | **Fuel Scoop, Refinery** | The Dweller |
| **Petra Olmanova** | Asura / Sanctuary | **AFMU** | Tod McQuinn |
| **Etienne Dorn** | Los / Kraken's Retreat | **Life Support** | Liz Ryder |

### 三、Odyssey 地面工程师

#### 入门起点（3选1）

| 工程师 | 位置 |
|--------|------|
| **Domino Green** (推荐) | Orishis / The Jackrabbit |
| **Hero Ferrari** | Siris / Nevermore Terrace |
| **Jude Navarro** | Aurai / Marshall's Drift |

> 三人各引出两条解锁链，共 9 位 Bubble 地面工程师 + 4 位 Colonia 地面工程师（Baltanos、Eleanor Bresa、Rosa Dayette、Yi Shen）。

### 四、关键改造速查 (G5)

| 模块 | Bubble | Colonia 替代 |
|------|--------|-------------|
| FSD | Felicity Farseer, Elvira Martuuk | Mel Brandon |
| **Thrusters** | **Prof. Palin**, Chloe Sedesi | Mel Brandon |
| Power Plant | Hera Tani | — |
| Power Distributor | The Dweller | — |
| Shield Generator | Lei Cheung | Mel Brandon |
| Shield Booster | Didi Vatermann | Mel Brandon |
| Armour / HRP | Selene Jean | Petra Olmanova |
| Beam/Burst/Pulse | Broo Tarquin | Mel Brandon |
| Multi-Cannon / Rail | Tod McQuinn | — |
| Plasma Accel | Bill Turner | — |
| Cannon | The Sarge | Marsha Hicks |
| Life Support | **无** (最高 G4) | **Etienne Dorn** |
| Fuel Scoop | **无** (最高 G4) | **Marsha Hicks** |
| AFMU | **无** (最高 G4) | **Petra Olmanova** |
| Refinery | **无** (最高 G4) | **Marsha Hicks** |
| FSD Interdictor | **无** (最高 G4) | **Mel Brandon** |

> ⚠️ 根据 Patch 4.3.0.1 (2025-12-11)，工程改造的护盾/船体**抗性已硬上限为 75%**，且是**每种伤害类型分别封顶**（热能/动能/爆炸/腐蚀各自计算，不是把所有抗性加起来）（官方更新说明；4.3.0.0 为 2025-12-02，勿混淆）。

## Odyssey 地面工程改造

> **改装推荐图**：套装与武器的改装搭配见整张图 `关键词图片/地面装备.jpg`（图片关键词：地面装备）。

### 套装改装（14 种）

所有套装（Maverick/月神套装（Artemis）/Dominator）共用这 14 种改装。每件装备最多 **4 个改装槽**，随 G2→G5 解锁。逐项材料、信用点与可安装工程师见 [[odyssey-materials]]。

| 改装 | 效果 | 理念 |
|------|------|------|
| Added Melee Damage | +50% 近战伤害 | Force |
| Combat Movement Speed | +10% 持枪移动速度 | Dynamic |
| Damage Resistance | +5% 全抗性 | Force |
| Extra Ammo Capacity | +50% 弹药/手雷/电池 | Force |
| Extra Backpack Capacity | +50% 物品格数 | Strategic |
| Faster Shield Regen | +25% 护盾恢复 | Force |
| Improved Battery Capacity | +15% 电池上限 | Strategic |
| Improved Jump Assist | +300% 喷气助推时间 | Dynamic |
| Increased Air Reserves | +300% 氧气储备 | Dynamic |
| Increased Sprint Duration | +50% 冲刺时间 | Dynamic |
| Night Vision | 目镜夜视 | Hybrid |
| Quieter Footsteps | 缩小脚步声范围 | Hybrid |
| Reduced Tool Battery Consumption | -20% 工具电池消耗 | Strategic |
| Enhanced Tracking | +50% 扫描范围与速度 | Strategic |

### 武器改装（11 种）

武器改装分两类：所有武器通用（8 种），以及按制造商（Karma / TK / Manticore）分别取值的 Greater Range、Headshot Damage、Improved Hip Fire Accuracy。逐项材料见 [[odyssey-materials]]。

| 改装 | 效果 | 理念 |
|------|------|------|
| Audio Masking | 室内开火不惊动室外敌人 | Strategic |
| Faster Handling | +30% ADS/换弹/切换速度 | Dynamic |
| Greater Range | +25% 有效射程 | Strategic |
| Headshot Damage | +50% 爆头倍率 | Force |
| Improved Hip Fire Accuracy | +30% 腰射精确度 | Dynamic |
| Magazine Size | +20% 弹匣容量 | Force |
| Noise Suppressor | 消音器（射程128m, Patch 4.3.3.0） | Strategic |
| Reload Speed | +15% 换弹速度 | Force |
| Scope | +50% 瞄准距离 | Dynamic |
| Stability | +15% 稳定性 | Strategic |
| Stowed Reloading | 武器收起时自动换弹 | Force |

### Odyssey 工程师理念体系

| 理念 | 专精改装类型 | Bubble 工程师 | Colonia 工程师 |
|------|-------------|---------------|----------------|
| **Strategic** | 背包容量、追踪、稳定性、射程、消音器 | Domino Green、Wellington Beck、Oden Geiger | Rosa Dayette |
| **Force** | 伤害抗性、护盾、近战伤害、弹药、弹匣、换弹 | Kit Fowler、Uma Laszlo、Jude Navarro | Eleanor Bresa |
| **Dynamic** | 移动速度、跳跃辅助、冲刺、氧气、操作速度 | Yarden Bond、Hero Ferrari、Terra Velasquez | Baltanos |
| **Hybrid** | 爆头伤害、夜视、更轻脚步、掩蔽型消音器 | — | Yi Shen（需完成前三位推荐） |

> 理念是**工程师个人专精**，不按解锁链划分：三条 Bubble 链都是三种理念混合（Domino Green 战略 → Kit Fowler 力量 → Yarden Bond 动态；Hero Ferrari 动态 → Wellington Beck 战略 → Uma Laszlo 力量；Jude Navarro 力量 → Terra Velasquez 动态 → Oden Geiger 战略）。解锁链与每位工程师的具体可装改装见 [[odyssey-materials]]；`raw/engineering-manifest-5-odyssey.md` 为旧版清单，升级数量与理念分配已过时。

## 飞船改造蓝图详细参考

完整的 G1-G5 逐级材料清单、属性变化和实验效果参见以下清单文件。各模块的 stock 基础数值（价格、质量、功耗、容量等）见 [[modules]]。

| 卷 | 文件 | 内容 |
|------|------|------|
| EDSY | [[engineering-blueprints]] | **当前权威**：90 条蓝图 G1-G5 数值与材料 |
| EDSY | [[engineering-experimental]] | **当前权威**：86 条实验效果与材料 |
| I | `raw/engineering-manifest-1-core-internal.md` | Power Plant / Thrusters / FSD / Life Support / Power Distributor / Sensors |
| II | `raw/engineering-manifest-2-optional-internal.md` | Shield Gen / SCB / Shield Booster / Armour / HRP / MRP / AFMU / Fuel Scoop / Refinery / DSS / Limpets |
| III | `raw/engineering-manifest-3-weapons.md` | 全11类飞船武器 + 实验效果速查（旧存档，MC 段数值已被 EDSY 更正） |
| IV | `raw/engineering-manifest-4-utilities.md` | 功能模块 (旧版含 KWS，4.5.0.0 已移除 / Chaff / ECM 等) + Odyssey基础 |
| V | `raw/engineering-manifest-5-odyssey.md` | Odyssey 地面工程完整（13位工程师+材料+升级） |

## 守护者模块解锁 (Guardian Technology)

守护者模块是一次性解锁——解锁后可在任意守护者科技经纪人（Guardian Technology Broker）处用 Cr 购买任意等级和数量。

### 守护者FSD增强器（Guardian FSD Booster）⭐ 最重要

提供 **+4.0 ~ +10.5 ly** 固定跳跃距离加成（按 Class 1-5）。与工程改造、中子超充和 FSD 注入**叠加**。

#### 解锁总需材料

| 材料 | 数量 | 来源 |
|------|------|------|
| Guardian Module Blueprint Fragment | 1 | 守护者建筑数据终端 |
| Guardian Power Cell | 21 | 守护者建筑的可破坏面板 |
| Guardian Technology Component（守护者科技组件） | 21 | 同上 |
| Focus Crystals | 24 | Dav's Hope / 任务奖励 / 材料交易商向下兑换 |
| HN Shock Mounts | 8 | 空间站商品市场购买 |

#### 解锁流程

**1. 前往 Module Blueprint 站点**: **Synuefe NL-N c23-4, Planet B 3**。用 DSS 扫描行星定位 Guardian Structure（守护者建筑）。降落贴近建筑边缘（确保船顶点防御炮塔覆盖 SRV 范围）。

**2. 收集 Ancient Relic**: 射击建筑中升起的塔顶蓝色发光棱柱，用 SRV 收集。

**3. 激活六根 Pylons**: SRV 靠近 Pylon（接近时从地面升起），射击约炮塔高度的蓝色发光球。每激活一根延长计时器。从最远的 Pylon 开始，在 Machine（位于建筑"顶部"）处结束。

**4. 战斗 Sentinels**: 每次 Pylon 激活会生成 Guardian Sentinels。SRV PIPS 设为 2/0/4 用于战斗（手刹防止被导弹击飞），1/4/1 用于在 Pylon 之间行驶。船的 Point Defense 将帮助拦截导弹。

**5. 在 Machine 投放 Ancient Relic**: 所有 Sentinels 被消灭后，驶过 Machine 前方的三角孔，从 SRV 货舱中**丢弃(abandon)** Ancient Relic。

**6. 扫描数据终端**: Machine 打开露出发光球体。用**数据链接扫描仪（Data Link Scanner）**扫描——获得 **1 Guardian Module Blueprint Fragment**。击败最后一批 Sentinels。

**7. 收集 Guardian 材料**: 切换到 Solo 模式。留在建筑南半部（远离 Machine 以避免生成 Sentinels）。射击周边倾斜塔和悬垂结构上的**可破坏面板**获取 Power Cells 和 Technology Components（每次拾取 3 单位）。

> 队伍中每位玩家可重新激活 Pylons（不会再生成新 Sentinels）来循环 Machine 获取自己的蓝图。单人需要多个蓝图的，退出至主菜单重登即可重置实例。

**8. 获取 Focus Crystals**: 从任务奖励的 Exquisite Focus Crystals 在制造材料交易商按 3→24 向下兑换。或前往 Dav's Hope 刷取。

**9. 购买 HN Shock Mounts**: 用 Inara 搜索附近出售此商品的空间站。注意：它们占用货舱空间，飞船被毁会丢失。

**10. 解锁**: 前往守护者科技经纪人——推荐 **LHS 28, Flade Enterprise**（Li Yong-Rui 势力范围，享 15% 折扣）。在 Contacts → Technology Broker 中解锁。解锁后所有 Class 1-5 均可在任何守护者科技经纪人处以 Cr 购买。

> 每个飞船只能装**一个守护者FSD增强器（Guardian FSD Booster）**。解锁是一次性的——不需要为每个尺寸或飞船单独解锁。

### 其他守护者模块速查

| 模块 | 额外需要 |
|------|---------|
| Guardian Shield Reinforcement | Pattern Epsilon Obelisk Data |
| Guardian Hull Reinforcement | Pattern Epsilon Obelisk Data |
| Guardian Module Reinforcement | Pattern Epsilon Obelisk Data |
| Guardian Fighter (SLF) | Guardian Ship Blueprint Fragment + Ancient Key (从 Guardian Beacon 获得) + Pattern Epsilon & Beta Obelisk Data |

> Obelisk Data 在 Ancient Ruins（同星球的 Ancient Ruins 1 POI）或专门的 Ancient Ruins 站点获取——这些站点没有 Sentinels，可在 SRV 中安全地重登刷取。

> ⚠️ **Titan 反守护者场（历史提示，现役已不需要）**: 3310 年战争期间，活体 Titan 的 anti-Guardian field 会**摧毁** Guardian 模块（Gauss/Shard/Plasma/Guardian HRP/MRP），当时只能用人类 AX 武器 + 纳米鱼雷发射器（Nanite Torpedo Launcher，例外——不受该场影响）。**3312 年现状：8 艘 Titan 已于 3310-12 全部被毁，Titan 墓地已无该场，守护者装备可正常使用**；唯一残留情形是遭遇 **Thargoid Hunter** 时其场仍可能出现（可被 AGZR 抵抗）。详见 [[guardian-technology]]、[[anti-xeno]]。

## MercGear — Merc Coins 改造项目

> Operations 系统 (Patch 4.4.0.0, 2026-06-30) 引入。红币（Merc Coins）为 Operations 专属货币——通过完成 Operations 获取，在 **Outfitting** 和 **Engineers** 处消费。初始版本为 8 种武器、2 种核心模块、3 种可选内部模块和 2 条蓝图；当前游戏内另可购买 High-Yield Enzyme Missile Rack、Overloaded Beam Laser、Regenerative Burst Laser、Force Impact Cannon、Exposing Missiles。**4.5.0.0（2026-12-09，Law & Disorder）新增 2 件 Merc Gear**：**Rapid Plasma Accelerator**（3B 大型武器槽等离子加速器预改造）与 **Super Low Emissions Powerplant**（EDSY 名 **Heat Efficient**，5A/6A 发电机预改造）。EDSY 2026-12-10 快照已收录其蓝图（`wpn_rpl`、`cpp_he5`/`cpp_he6`）与预改预设（`833200`、`415102`、`416102`），但 Almanac-Core 尚未收录商店价，且 Rapid Plasma 的 G2+ 红币单价在 EDSY 仍为 `?`，相关价格标「待核实」。按名称计当前共 22 件 MercGear（2 条蓝图 + 14 种预改造武器 + 3 种预改造核心模块 + 3 种预改造可选内部模块）。行动机制与 Merc Coins 上限见 [[operations]]。
>
> **价格口径**：`模组价格` 为 Outfitting 购买 MercGear 变体的红币价；`魔改总消耗` 为 G1 → G5 的红币总额（G2–G5，每级需要 g 次 roll，每次按该级单价计：Σ g × 单价）。`合计` = 模组价格 + 魔改总消耗。MercGear 买入即为 G1，因此不计 G1；工程师关系不足时可能需要更多 roll。按此口径，一件顶端武器通常要 **1,000–1,400 红币** 才能买齐并升满。

### 蓝图 (Blueprints) — 从 Engineers 购买

> Merc 蓝图只能用于对应的 **MercGear 模块**，不会把普通模块变成 Merc 变体（官方 Operations 说明）。

| 蓝图 | 适用 | 效果 |
|------|------|------|
| **Thermal Plasma Conversion** | Beam/Pulse/Burst Laser 的 Merc 变体 | 增加功耗→将部分伤害转为**Plasma**（穿透抗性）。适合对抗高抗性目标 |
| **Scoop Rate Enhanced** | Fuel Scoop 的 Merc 变体 | 增加功耗→**提高油勺速率**。深空探索时大幅减少加油时间 |

### 预改造武器槽（Pre-Engineered Hardpoints）

| 武器 | 规格 | 模组价格 | 魔改总消耗 (G2–G5) | 合计 | 关键特性 |
|------|------|---------:|-------------------:|-----:|---------|
| **Enduring Feedback Rail Gun** | 2B 固定 | 950 | 415 | **1365** | +装弹速度/热管理/射程/弹量。内置 **Feedback Cascade**（反SCB）。−伤害/质量/功耗 |
| **Far-Reaching Abrasion Blaster** | 1D 固定 | 400 | 165 | **565** | −功耗/热负荷。+弹速/+最大射程。核心爆破后收集碎片的顶级工具 |
| **Double Screaming Fragment Cannon** | 1E 万向 | 800 | 415 | **1215** | +弹量/弹匣/连发/装弹速度。−射程/射速。近距离爆发输出 |
| **Double Screaming Fragment Cannon** | 3C 万向 | 950 | 415 | **1365** | 同上，大型版本；单发爆发更高，价格也更贵 |
| **Long Range Mining Laser** | 1D 固定 | 450 | 190 | **640** | +射程/−功耗/热负荷。−完整性/伤害。矿工福音——更远距离开采 |
| **Rapid Phase Multi-Cannon** | 2E 固定 | 850 | 370 | **1220** | +每轮投射量/弹匣/射速。−射程/+抖动。完整蓝图见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]] |
| **Drag Seeker Missile Rack** | 2B 固定 | 800 | 330 | **1130** | +弹量/弹匣/射速。+质量/功耗。高效导弹平台 |
| **Lightweight Thermal Seeker Missile Rack** | 2B 固定 | 800 | 330 | **1130** | +弹量/弹匣/射速。−质量/功耗。探索/轻量化配置 |
| **Lockdown Seeker Missile Rack** | 2B 固定 | 800 | 330 | **1130** | +弹量/完整性/−热负荷。−射速/伤害。持久战导弹平台 |
| **Lockdown Seeker Missile Rack** | 3A 固定 | 900 | 390 | **1290** | 同上，大型版本；弹量/完整性更高 |
| **High-Yield Enzyme Missile Rack** | 2B 固定 | 850 | 370 | **1220** | +弹匣/备弹（G2 起弹匣 +100%），+质量/功耗；G1 伤害 +5% |
| **Exposing Missiles** | 3A 固定 | 800 | 330* | **1130*** | Exposing 导弹变体；EDSY 仅有 G1 数值，330 仅见 Almanac 2026-08 快照（Inara 现为占位值），逐级属性待核实 |
| **Overloaded Beam Laser** | 4A 固定 | 950 | 415 | **1365** | +伤害（G5 +100%），+功耗/电容/热负荷 |
| **Regenerative Burst Laser** | 2F 万向 | 750 | 330 | **1080** | +伤害（G5 +40%）/+射程（G5 +100%），+功耗/电容 |
| **Force Impact Cannon** | 4B 固定 | 850 | 370 | **1220** | 伤害 −35%，动能/爆炸各 50%，+弹匣/备弹与持续输出 |
| **Rapid Plasma Accelerator**（急速等离子加速器） | 3B 固定 | 待核实 | 待核实 | 待核实 | 4.5.0.0 新增。EDSY 预改 `833200` / 蓝图 `wpn_rpl`：G5 伤害 −20%、热负荷 +3%、弹速 +58.73%（EDSY 百分比口径，875→1,388.9 m/s）、连发间隔 −20%、装填 −20%；完整数值见 [[engineering-blueprints#4.5.0.0 新增 MercGear 预改造蓝图（EDSY 2026-12-10）]]、满级表见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]] |

> 上表前 10 行为 4.4.0.0 初始的 8 种武器（Double Screaming Fragment Cannon 与 Lockdown Seeker 各有 2 个规格）；High-Yield Enzyme、Exposing Missiles、Overloaded Beam、Regenerative Burst、Force Impact 为后续新增的 MercGear 武器；**第 16 行 Rapid Plasma Accelerator 为 4.5.0.0 新增**（模组价与 G2–G5 红币价在 EDSY 为 `TODO: merccoin 0,?`，Almanac-Core 尚未收录，待核实）。所有 `魔改总消耗` 按每级 g 次 roll 的基准计算；完整逐级数值见 [[engineering-blueprints]] 对应小节。带 `*` 的 Exposing Missiles 魔改值仅见 Almanac 2026-08 快照，Inara 现页为占位值，待游戏内核实。

### 红币装备满级属性

> 各红币/预改造装备的**满级实际属性**（stock → G5）统一见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]，本页不再重复列出百分比加成。价格见上方三张表。

> 口径提示：EDSY 的 G5 值是**相对 stock 的累计百分比**，满级实际值 = stock × (1 + G5%)，不要重复叠加 G1。`连发速率` / `连发弹数` / 占比类为固定值。以游戏内工程师界面为准。

**喷子（Fragment Cannon）：Double Screaming（双啸 / 尖叫喷，红币预改造）**

> 用户口径（2026-11-10）：Fragment Cannon 除 OC + Screening Shell 外，另一个推荐是红币预改造 **Double Screaming**，社区也称 **“尖叫喷”**，**爆发输出非常高**，适合近距离一轮爆发。G5 数据：连发速率 18 发/秒、连发弹数 2、弹匣 +166.6%、总弹量 +67.8%；代价是最大射程 −7.5%、质量 +60%。完整逐级数值见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]。

### 预改造核心模块（Pre-Engineered Core Modules）

| 模块 | 规格 | 模组价格 | 魔改总消耗 (G2–G5) | 合计 | 效果 |
|------|------|---------:|-------------------:|-----:|------|
| **Support Focused Power Distributor** | 3D | 300 | 140 | **440** | +ENG/SYS 容量与充能率。−WEP 容量与充能率。探索/货运专用——放弃武器换取引擎和系统性能 |
| **Support Focused Power Distributor** | 3A | 350 | 140 | **490** | 同上 |
| **Support Focused Power Distributor** | 4D | 400 | 140 | **540** | 同上 |
| **Support Focused Power Distributor** | 4A | 450 | 140 | **590** | 同上 |
| **Support Focused Power Distributor** | 6A | 550 | 140 | **690** | 同上 |
| **Balanced Power Distributor** | 5A | 500 | 225 | **725** | 中等全属性提升+降低功耗。+质量/−完整性。通用升级 |
| **Heat Efficient Powerplant**（Super Low Emissions / 超低排放发电装置） | 5A | 待核实 | 194 | 待核实 | 4.5.0.0 新增；EDSY 预改 `415102` / 蓝图 `cpp_he5`：G5 质量 10→8 t、完整度 106→86.07、功率 20.40→18.10 MW、废热系数 0.40→0.10 |
| **Heat Efficient Powerplant**（Super Low Emissions / 超低排放发电装置） | 6A | 待核实 | 194 | 待核实 | 4.5.0.0 新增；EDSY 预改 `416102` / 蓝图 `cpp_he6`：G5 质量 20→16 t、完整度 124→100.69、功率 25.20→22.36 MW、废热系数 0.40→0.10 |

> **4.5.0.0 新增 Heat Efficient 价格口径**：EDSY `eddb.js` 两个规格行尾均注 `TODO: merccoin 0,5,8,15,20`（G2 5、G3 8、G4 15、G5 20 红币/roll），故 G2–G5 魔改总消耗 = 2×5 + 3×8 + 4×15 + 5×20 = **194**；模组本身红币价 Almanac-Core 仍缺，待核实。两规格差异只在 stock 基础值，百分比修正相同。完整逐级数值与材料见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]。

### 预改造可选内部模块（Pre-Engineered Optional Modules）

> 下表为 **MercGear（红币模块）** 的预改造模块；人类科技商的 DSS V1 不是 Merc 模块，见上文「其他 Optional 内部模块」。

| 模块 | 规格 | 模组价格 | 魔改总消耗 | 合计 | 效果 |
|------|------|---------:|-----------:|-----:|------|
| **Extended Cargo Rack** | 5E / 6E | 550 | 250 (G2–G4) | **800** | +货舱容量。当前游戏内上限 **G4**（+34.4%，等同旧 G5）；Inara 2026-11 逐级 15/20/40；**EDSY 2026-11-21 则为 G4 +37.5%**，两源冲突，以游戏内为准 |
| **Long Range Detailed Surface Scanner**（MercGear） | 1I | 350 | 165 | **515** | 红币购买，基础级；`iss_lrd` 升满 G5 为 **+100% → 探针半径 40**，与人类科技商 V1 持平，但更贵且需红币逐级升级——**不推荐** |
| **Heavy Duty Module Reinforcement Package** | 5D | 450 | 190 | **640** | +模块保护/−质量惩罚。保护关键内部模块 |

> ⚠️ 所有 MercGear 装备为**基础级（G1）**——需拜访对应工程师进行进一步升级。表中 `魔改总消耗` 按每级 g 次 roll 的基准计算（G2 2 次、G3 3 次、G4 4 次、G5 5 次）；工程师关系不足时可能需要更多 roll。红币不可交易——仅通过完成 Operations 获取，每周软上限 1,000。Hard 难度奖励远高于 Easy。另见 [[operations]]。

## 工程改造对BGS的影响

- FSD改造使BGS特工能更高效地在星系间移动
- 武器/护盾改造直接影响冲突区域(CZ)的战斗效率
- 无直接BGS机制效应——改造仅通过提升玩家操作效率间接影响

## 相关页面

- [[ships]] — 飞船配置推荐（所有数据基于"完全改造"状态）
- [[modules]] — 958 个模块变体的 stock 基础数值（改造前）
- [[engineering-blueprints]] — 90 条工程蓝图 G1-G5 数值与材料（EDSY）
- [[engineering-experimental]] — 86 条实验效果与材料（EDSY）
- [[ship-operations]] — FSD改造对跳跃距离和操作效率的影响
- [[odyssey]] — 地面套装与武器的工程改造
- [[new-player-guide]] — 新手入门路径（含材料与工程入门）
- [[guardian-technology]] — 守护者模块/武器/舰载机解锁
- [[unlockables]] — 解锁装备总表（科技经纪商、Powerplay、CG 等材料与条件）
- [[tools-and-resources]] — 用于查询工程师需求和材料的工具

## 来源

- [[source-ed-steam-beginner-guide]] — Steam 新手教学 2026 版（第58章及后续）
- [[source-ed-bgs-guide]] — BGS 指南（建造BGS专用飞船章节）
- `raw/engineers-database.md` — 全工程师原始数据库（2026-07-23 从 Inara/Fandom Wiki 爬取归档）
- `raw/engineering-manifest-1-core-internal.md` — 核心内部模块完整材料清单
- `raw/engineering-manifest-2-optional-internal.md` — 可选内部模块完整材料清单
- `raw/engineering-manifest-3-weapons.md` — 武器改造完整材料清单
- `raw/engineering-manifest-4-utilities.md` — 功能模块 + Odyssey 装备清单
- `raw/engineering-manifest-5-odyssey.md` — Odyssey 地面工程完整清单
- EDSY `eddb.js` — https://edsy.org/eddb.js （蓝图/实验效果/材料数值；常规数据 2026-10-21 快照，2026-12-19 按 HTTP Last-Modified 2026-12-10 快照补录 `wpn_rpl`、`cpp_he5`、`cpp_he6`）
- `raw/engineering/edsy-engineering.json` — EDSY 工程数据的机器可读提取
- Almanac-Core `data/ships/pre-engineered.jsonc`、`blueprint-merc-coin-costs.jsonc` — https://github.com/Elite-Dangerous-Almanac/Almanac-Core （MercGear 商店价、逐级红币成本；2026-11 数据）
- Inara.cz Engineers — https://inara.cz/elite/engineers/ （实时数据源）
- 脑树刷取高度（社区口径）：r/EliteDangerous《Does the Brain Tree farming method with limpets and a Flak Cannon still work?》（2025-08，约 1.2 km，低于该高度树不卸载）、《Brain Tree Farming》（悬停约 1,000 m、船体水平）、《Brain Tree Farming Still Works》（900–1,250 m），以及 Steam《Brain Tree Farming》讨论（700–800 m）；「600 m 以下树不卸载、1 km 是收集无人机上限」见同系列讨论。收集无人机作用距离取自 `raw/module/_index.json`（EDSY Collector Limpet Controller `lpactrng`）。

---
tags: [entity, ships, mechanics, flight]
type: entity
---

# 飞船基本操作 (Ship Operations)

## 概述

本页面涵盖精英：危险中飞船的基础操作——起飞、导航、跃迁、停靠与燃料管理。飞船配置与型号推荐参见 [[ships]]。

## 起飞与停靠

### 起飞

1. 进入飞船 → 启动引擎
2. 释放停机坪夹具 → 垂直上升至脱离停机坪
3. 收回起落架 → 加速离开空间站

### 停靠

1. 在目标空间站/地面站 **7.5km** 内请求停靠许可
2. 大停机坪停靠时需对齐方向(朝向空间站内侧)
3. 降落后加油、维修、补充弹药（在停机坪选单操作）
4. **自动对接电脑** 和 **超巡航辅助** 是大批量重复运输中减少操作失误的必备模块

> 轨道建造工地在双星系统中可能存在极端轨道运动——自动对接电脑可能无法应对——**运输时不要移除护盾**。

## 超巡航 (Supercruise)

星系内的超光速航行方式。进入/退出需在无质量锁定(mass lock)状态下进行。

### 关键数字

- 正常抵达倒计时: **7秒**
- 超巡航辅助在1Mm范围内自动退出

### 超巡航辅助 (Supercruise Assist)

- 自动对准目标并保持最佳速度
- 可用于"超速制动"技巧（见下）

### SCO引擎 (Supercruise Overcharge)

- 新型引擎，相比旧FSD跳跃距离提升~8%，但**有显著代价**：
  - **超充能时极端油耗**: 非优化飞船1,800-3,700吨/小时，优化飞船93-703吨/小时
  - **超充能时极端发热**: 非优化飞船快速接近100%+，需散热片管理
  - **失控**: 非优化飞船在超充能时剧烈晃动/螺旋飞行
  - **无法降级安装**: SCO FSD不能装入更小的槽位
- **SCO 优化飞船共 11 艘**（完整列表见 [[ships#完整飞船属性参考]]）大幅减少上述缺点；Nomad 无 FSD 不适用
- 超充能提供极高加速能力，可快速穿越星系内长距离
- 所有现代飞船配置推荐均使用SCO引擎（但不使用超充能功能时优势为净正面）
- SCO FSD 是第六代超光速引擎（逆向工程自 Titan Taranis 残骸）——完整演进史参见 [[fsd-technology]]

## "超速制动"技巧

1. 超巡航辅助正常航行至目标
2. 在最后 **2.5-0.5光秒** 时
3. 暂时解除超巡航辅助 → 加速
4. 重新对准目标 → 重新启动超巡航辅助
5. 维持抵达倒计时在 **4-5秒**（正常为7秒）
6. 超巡航辅助在超速状态下持续校正航向

> **导航锁定(Nav-Lock)**提供自动尾随队友进入超巡航/超空间的功能——方便但不是更快。社区普遍认为Nav-Lock速度慢且容易出Bug（掉队30km、尾流追踪不一致），手动协调通常更快。Wing Beacon(队友信号标记)则是定位队友位置的视觉指示器——两者不是同一概念。不要在太远距离开始超速制动(>5光秒)否则速度过快无法纠正。

## 超级巡航拦截 (Interdiction)

当被NPC或玩家拦截时：

- 对准**逃脱矢量**(蓝色目标圈)以积累逃脱条
- 使用油门保持在蓝色区域（最佳机动性）
- 逃脱成功 → 留在超巡中；失败 → 进入常规空间 + 长冷却

## 超空间跃迁 (Hyperspace Jump)

星系间跳跃。要求目标星系在FSD跳跃距离内。

### 增加跳跃距离

- FSD工程改造（最重要，见 [[engineering]]）
- 守护者FSD增强器(Guardian FSD Booster)
- 轻型化配置（D级部件、减少负重）
- **FSD注入合成**: 使用材料临时增加25%/50%/100%跳跃距离

### FSD超级充能

- **中子星**: 飞入喷流锥 → FSD超充 → 跳跃距离×4（需油勺，每次消耗~1% FSD耐久）
- **白矮星**: 效果较弱 → 跳跃距离×1.5（不推荐——射流短、需贴引力圈很近，风险与 FSD 损伤高）
- KGBFOAM恒星类型本身不充能，仅油勺可采集燃料

## 油勺 (Fuel Scoop)

在 **KGBFOAM** 类型恒星附近使用油勺采集燃料：

- 可油勺类型：**K、G、B、F、O、A、M**（口诀 "KGB-FOAM"）
- 按表面温度从高到低：**O、B、A、F、G、K、M**

### 燃料表与消耗

- HUD 燃料表上的数字是**当前每小时消耗（吨）**
- **细条** = 燃料储备 (reserve)，为模块供电；耗尽后自动从油箱补充
- **粗条** = 油箱 (Fuel Tank) 剩余燃料；**FSD 跳跃直接抽油箱**，不经过储备
- 跳跃耗油由**飞船总质量、FSD 等级/型号、跳跃距离**共同决定
- 同样总距离下，**多次短跳比一次长跳更省油**——这是 Economical 路线省油的原理

### 燃料耗尽

燃料完全耗尽 → Power Plant 停机 → 飞船失去动力，只能依靠：

- **Fuel Transfer Limpet Controller**：其他玩家用无人机为你输油
- **Fuel Rats**：玩家救援组织，https://fuelrats.com/

> 燃料耗尽后**无法自救**。预防：长途前装油勺、路线用 KGBFOAM 过滤器、随时保留一次跳跃的余量，并记住最后一个可油勺恒星。

## 行星登陆

1. DSS扫描行星表面 → 显示兴趣点和着陆区域
2. 接近行星 → 进入轨道巡航(Orbital Cruise)
3. 保持合适的下降角度（HUD上的角度指示器）
4. 退出滑行(Glide) → 寻找平坦区域着陆
5. ⚠️ 高重力行星(>1.0G)需极为谨慎

> 哪些星球能降、0.1 atm 上限与大气类型见 [[celestial-bodies#大气与可着陆条件]]。

## 飞船面板速查

| 面板               | 位置  | 主要功能             |
|:---------------- |:--- |:---------------- |
| 左面板 (Navigation) | 左   | 导航、目标、星系图        |
| 右面板 (Status)     | 右   | 飞船状态、模块、货舱、声望、势力 |
| 下面板 (Role)       | 下   | SRV部署、驾驶舱模式切换    |
| 通讯面板             | 左上  | 聊天、NPC通讯         |

## 船体、完整度与维修

飞船的“耐久”常被混成同一个词，实际分为三项：

| 项目          | 英文                             | 是什么                                        | 归零/耗尽后                                | 查看与修复                                                            |
| ----------- | ------------------------------ | ------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------- |
| **船体结构完整度** | Ship Integrity                 | 日常飞行累积的隐藏磨损值，不是战斗血量；超巡航中下降更明显              | 船体耐久上限降至 **70%**（未受伤时 HUD 仍显示 100%）   | 只能在站点 **Advanced Maintenance** 单独修复；普通 Repair All 不处理，费用随缺口非线性上升 |
| **船体耐久度**   | Hull Strength / Hull Integrity | 战斗中的实际船体血量，即舰船属性表的“装甲”列（出厂值含默认轻质合金，不含 HRP） | 飞船被摧毁                                 | 站点维修、Repair Limpet；**AFMU 不能修船体**                                |
| **模块完整度**   | Module Integrity               | 每个内部/外部模块自身的耐久，被穿透命中时下降，不扣船体耐久             | 模块失效/离线；发电厂另有额外后果（见 [[modules-core]]） | 站点维修、AFMU、Reboot/Repair                                          |

> **术语提醒**：中文攻略常把 Ship Integrity 叫“船体完整度”，把 Hull Strength 叫“装甲/船体血量”；舰船属性表里的“装甲”列是后者。两者不是同一个数值。船体结构完整度目前只能在站点修复。

### 伤害与装甲

- 护盾优先吸收伤害，护盾破裂后船体直接受损。少数效果（如 Phasing Sequence）可让部分伤害绕过护盾；Thargoid 腐蚀伤害会附着并持续腐蚀船体。
- 武器有 **Armour Pierce Rating（穿透评级）**，船体有 **Armour Hardness（装甲硬度，由船型决定）**。穿透低于硬度时船体伤害会被削减——这是小型武器难伤大型舰的主要原因。
- 船体的动能/热能/爆炸抗性由 Bulkheads 材质与工程改造决定；具体数值见 [[modules-core]] 的 Bulkheads 表。
- 碰撞、过热、恒星辐射和 Thargoid 腐蚀也会直接损伤船体；船体耐久归零即爆炸。

### 维修手段

| 手段                       | 能修什么                                   | 限制                           |
| ------------------------ | -------------------------------------- | ---------------------------- |
| 站点维修                     | 船体、模块；结构完整度需在 Advanced Maintenance 单独修 | 收费；结构完整度费用非线性                |
| Repair Limpet Controller | 在太空修复船体                                | 需要无人机与货舱；不能修模块或结构完整度         |
| AFMU                     | 模块完整度                                  | 不能修船体、发电厂或自身；被修模块需先关闭，修完手动开启 |
| Reboot/Repair            | 用健康模块抢救 0% 模块                          | 不修复船体；会消耗其他模块                |
| Hull Seals               | 玩家救援组织，可远程协助修船体                        | 需联系并等待救援，见 [[player-groups]] |

## 电力分配 (PIPS)

将有限的电力分配到三个系统：

- **SYS** (系统): 护盾强度、消耗品
- **ENG** (引擎): 速度、机动性、助推频率
- **WEP** (武器): 武器冷却速度

使用方向键或快捷键调整。战斗时动态调整PIPS是核心技能。

## 热管理与紧急逃生

### 正常热管理

- 飞船正常运行时温度约25-35%（因船型、Power Plant 等级和模块负载而异）
- **静默飞行(Silent Running)**: 关闭散热口，热信号降到最低→适合走私，但内部温度持续上升且**护盾立即关闭**
- **散热片(Heat Sink)**: 将飞船热量快速转移至一次性散热块并弹出——瞬间降温至接近零。每架发射器备弹3发，可在空间站补充或通过合成重装

### 船体温度（热量）机制

> HUD 上的**热量百分比**就是船体温度（社区常称 hull temperature / internal temperature），是**全船共享的单一数值**，并非每个模块各有温度。来源：[Fandom Heat](https://elite-dangerous.fandom.com/wiki/Heat)、[HUD/Center](https://elite-dangerous.fandom.com/wiki/HUD/Center)（社区 Wiki，非官方）。

- **正常区间**：约 **25–35%**，随船型、发电厂等级与模块负载变化。
- **热量来源**：能量武器（光束激光 / 等离子加速器尤其高）、Shield Cell Bank、FSD 充能、静默飞行（散热口关闭）、引擎推力与恒星辐射（油勺贴近恒星时升温很快）。
- **散热途径**：默认经散热口辐射（同时产生热信号）；**散热片发射器**每座备弹 3 发，可在空间站补充或合成重装，瞬间把热量压到接近零；低排放发电厂（Low Emissions 工程）可降低产热。
- **阈值**：**超过 100%** 时模块开始持续受损（先模块、后船体），长时间高温最终导致船体损坏乃至爆炸；不同船的热容量差异很大（Dolphin 偏冷、Hauler 偏热）。
- **隐蔽性**：热量越高越容易被扫描与锁定；静默飞行把热信号降到最低，但**护盾立即关闭**且内部温度持续上升。
- **PvP 联动**：等离子加速器的 **Thermal Conduit（导热通道）** 实验效果——船体温度越高，伤害越高。
- **油勺 / 禁区**：见下方"恒星禁区紧急逃生"；巡航时保持油门在蓝色区（约 75%），出现 IMPACT 警告立即减速并转向远离恒星。

### 恒星禁区紧急逃生 (Emergency Star Escape)

> ⚠️ 如果你飞入恒星的 Exclusion Zone（禁区），在超巡航中被强制脱离至普通空间——以下是**唯一正确的生存流程**。

#### 原理

恒星的 Exclusion Zone 内存在**持续的被动辐射加热**——没有散热片的情况下温度只会上升，**绝不会自动降低**。你的每一次 FSD 充能尝试都会进一步发热。窗口期极其有限。

#### 逃生流程

1. **对准远离恒星方向** —— 垂直于恒星表面。油门拉满
2. **立即发射第一块散热片** —— 在温度被压下来的**瞬间**开始充能 FSD 至 Low Wake（超巡航）
3. **恒星辐射会继续加热** —— 散热片只能暂时压住温度。必须在第一个散热片的冷却窗口内完成 FSD 充能
4. **第一块不够就连续发射** —— 充能到一半温度突破危险线时发射第二块延缓。不要等温度到100%才射——提前发射
5. **散热片耗尽时立即合成** —— `右面板 → Inventory → Synthesis → Heat Sink`。探索和长途船应提前储备合成材料
6. **不要尝试 High Wake** —— 低Wake充能时间更短（5秒 vs 15秒），在禁区里每多一秒都可能致命

#### 无散热片 = 死亡

- KGBFOAM 恒星中：如果非常接近禁区边缘，可以尝试以最小角度飞出禁区，但需要足够的热容量支撑整个过程。希望渺茫
- 非 KGBFOAM 恒星中：没有油勺可采集燃料的恒星类型禁区=**立即死亡**——温度会持续突破 100%，模块开始损坏→Hull开始受损→船毁。唯一的例外是探索配置极高的散热船（低排放 Power Plant + 散热片）

> 💡 **预防胜于逃生**：超巡航中保持油门在蓝色区域（75%）。当"IMPACT"警告闪烁时立即减速至零并转向远离恒星。如果不确定能否安全离开恒星的引力，先停下来仔细规划角度再前进。

### 天篷破裂与氧气耗尽

- 天篷破裂后，**紧急氧气倒计时开始**——时间取决于 Life Support 模块的评级（D级=7分30秒，A级=25分钟）
- 立即通过 `右面板 → Inventory → Synthesis → Life Support` 合成补充氧气——一次 Premium 合成可完全重置倒计时
- 始终在深空探索前储备合成材料（**Iron + Nickel** 为 Basic 级）
- 氧气耗尽=立即死亡。不可逆

### 热信号与走私/战斗应用

- **高热量 = 更容易被发现**（旧版本此处理解反了）：热信号越高，其他船的传感器能在越远距离发现你，热追踪武器也更容易锁定；压低热信号才是隐蔽手段。
- **静默飞行（Silent Running）**：关闭散热口 → 热信号骤降、更难被扫描与锁定；但**护盾立即关闭且不再回充**，内部温度持续上升，须配合散热片并适时关闭。来源：[Fandom Silent Running](https://elite-dangerous.fandom.com/wiki/Silent_Running)。
- **低温 / 冷船思路**：用低排放发电厂（Low Emissions G5：热效率 **−65%**、质量 +20%、发电容量 −15%，见 [[engineering-blueprints#Low Emissions（低排放）]]）、少用高热武器（光束/PA）、关停无用模块来压低产热；代价通常是火力与发电余量下降。低热信号在走私（避开扫描）、AX（热信号 <20% 降低追踪）、PvP（隐蔽接近）都有价值；**Emissive Munitions（发光弹药）**可反制冷船——命中后大幅提高目标信号特征。
- 走私时结合 **Heat Sink + Silent Running** 可大幅降低被扫描概率，但**不是完全从雷达消失**——距离过近或热量回升仍会被发现。
- 反复 Boost 会显著增加热量——需要散热片管理。
- Thargoid 遭遇中保持热信号 **<20%** 可显著降低被追踪概率（Cold Orbit，见 [[anti-xeno]]）。

## 空间站服务速查

| 服务                          | 位置                       | 功能                                                    |
| --------------------------- | ------------------------ | ----------------------------------------------------- |
| **Mission Board**           | 停机坪菜单 + 大厅终端             | 接取任务——太空和步行两类                                         |
| **Commodity Market**        | 停机坪菜单                    | 买卖商品。高供应=低价买入；高需求=高价卖出                                |
| **Outfitting**              | 停机坪菜单                    | 购买/更换/存储飞船模块。预改造G2-G3装备在军事经济站随机刷出                     |
| **Shipyard**                | 停机坪菜单 + Inter Astra (大厅) | 购买/存储/转移飞船                                            |
| **Universal Cartographics** | 停机坪菜单                    | 出售探索扫描数据。25%手续费在航母上                                   |
| **Authority Contact**       | 停机坪菜单                    | 上交赏金券(Bounty Voucher)和战斗债券(Combat Bond)、领取PowerPlay薪资 |
| **Search & Rescue**         | 停机坪菜单                    | 上交逃生舱/黑匣子/打捞品——获取Cr报酬                                 |
| **Interstellar Factors**    | 停机坪菜单 (低治安星系)            | 异地支付罚款/赏金（**25%手续费**）。可兑现跨星系赏金券。**恶名度>0不可用**          |
| **Passenger Lounge**        | 停机坪菜单                    | 接取客运任务——需安装客舱模块                                       |
| **Crew Lounge**             | 停机坪菜单                    | 雇佣NPC飞行员（SLF驾驶员）。分成从2%到10%不等                          |
| **Livery**                  | 停机坪菜单                    | 自订飞船涂装/饰品/武器颜色——消耗ARX                                 |
| **Pioneer Supplies**        | 大厅                       | 购买/升级套装、手持武器和消耗品。预改造装备每周四刷新                           |
| **Vista Genomics**          | 大厅                       | 出售外星生物学基因样本数据                                         |
| **Apex Interstellar**       | 大厅                       | AI驾驶穿梭机前往其他星系/站点——无需自驾。不服务航母                          |
| **Frontline Solutions**     | 大厅                       | 预订前往地面冲突区域的穿梭机战斗                                      |
| **Bartender**               | 大厅 (含航母)                 | 买卖/交换Odyssey材料（化学/电路/技术类）                             |

> 被通缉时进入站点会强制**Anonymous Mode**——除Interstellar Factors、Security Contact、Black Market外所有服务封锁。

## 涂装与外观（Livery）

> 所有**不影响游戏功能**的外观都要用 **ARX** 购买（可直接充值，也可通过游戏内活动获取，**每周最多免费获取 400 ARX**）。已拥有物品显示橘色框，未拥有显示浅蓝框；多数是整包出售，通常不能只买其中一种颜色。详见 [[settings]] 与 [[new-player-guide]] 的 ARX 说明。

| 类别           | 内容                                                                                                             | 入口                                                                                  |
| ------------ | -------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **CMDR 外观**  | 体型、脸型、发型、发色、饰品；服装外观（飞行服/战斗服/搜刮服/探索服，部分配件通用且无实际效果）                                                              | 站点终端 **HOLO-ME**；飞船 4 号面板左侧；装备配置页 **SUIT COSMETICS**（见 [[new-player-guide]] 的改名与外观） |
| **载具外观**     | 涂装（Paint Job）、外部挂饰、名牌、激光武器颜色（Weapon Detailing）、推进器火焰（Engine Detailing）、驾驶舱摆设（Dashboard）、座舱 AI 语音（Vessel Voice） | 站点大厅终端或空间站服务界面右下角 **VEHICLE EXTRAS**                                                |
| **飞船名称与 ID** | 在载具外观界面右下角 **CHANGE NAME AND ID-PLATE** 自由更改；配合名牌贴纸在飞船不同位置显示                                                   | 同上                                                                                  |
| **其他外观**     | 母舰外观、殖民空间站外观、步行武器涂装                                                                                            | 相应商店/管理界面                                                                           |

> FMOD/EDHM 等外部 HUD 改色工具见 [[tools-and-resources]]。

## 功能部件 (Utility Modules)

所有功能部件安装在独立的 Utility 槽位，通常为 **Class 0**、质量约 0.5-1.3 吨；Shield Booster 有 E-A 评级并可叠加。完整数值见 [[modules-utility]]。

| 部件                                   | 类型    | 功能                                                      |
| ------------------------------------ | ----- | ------------------------------------------------------- |
| **Shield Booster**                   | 防御    | 增加护盾总容量。**不加速充能**——充能时间不变但要充的总量增加                       |
| **Chaff Launcher**                   | 防御    | 干扰Gimballed/Turret武器追踪(~5秒)。Fixed免疫。备弹3+合成              |
| **Point Defence**                    | 防御    | 自动射击来袭导弹/鱼雷/无人机。**顶置**最佳——上方的导弹都能拦截                     |
| **Heat Sink Launcher**               | 防御    | 瞬间降温至接近零——Cold Orbit+走私核心。备弹3+合成。Sirius预改造=+2备弹         |
| **ECM**                              | 防御    | **按住**充能干扰来袭导弹和无人机。                                     |
| **Shutdown Field Neutraliser (SFN)** | 防御/AX | 对抗Interceptor EMP停机脉冲。**按住**直到脉冲波过。有效范围Odyssey~3km      |
| **Thargoid Pulse Neutraliser**       | 防御/AX | 对抗Titan巨型脉冲波（非Interceptor SFN——两者不同）                    |
| **腐蚀吸收器（Caustic Sink）**          | 防御/AX | 吸收Thargoid腐蚀伤害。Maelstrom/Titan战必需。Ammo Capacity=7发/个    |
| **Kill Warrant Scanner (KWS)**       | 扫描    | 揭露目标跨星系赏金——让赏金翻倍。G5 Fast Scan=~2.5秒扫描。需Combat Mode+硬点展开 |
| **Frame Shift Wake Scanner**         | 扫描    | 扫描高/低能量尾流获取Datamined Wake Exceptions(编码数据)。Famine星系产出更高 |
| **Manifest Scanner**                 | 扫描    | 扫描目标货舱内容物——PvP/海盗活动用                                    |
| **Pulse Wave Analyser**              | 采矿    | 核心爆破标配——识别发光含核心小行星                                      |

## 模块评级系统 (Module Class & Rating)

模块有两个维度：**Class（数字=尺寸）** 和 **Rating（字母=品质）**。全部 965 个模块变体的具体数值见 [[modules]]。

### Rating 品质速查

| 评级    | 定位    | 重量     | 性能               | 最佳用途                              |
| ----- | ----- | ------ | ---------------- | --------------------------------- |
| **E** | 经济/基础 | 基准     | 最差               | 仅初始船自带——买船后**立即替换**               |
| **D** | 轻型    | **最轻** | 尚可               | 探索船标配(Life Support/Sensors)、非关键模块 |
| **C** | 标准    | ≈A级    | 中等               | 预算过渡（多数玩家跳过）                      |
| **B** | 装甲    | **最重** | 接近A级、最高integrity | 极少数PvP/hull-tank（重量惩罚大）           |
| **A** | 顶级    | ≈C级    | **最佳**、最冷        | 终局配置                              |

### A 级优先级（按重要性排列）

1. **FSD (Frame Shift Drive)** — 总是先 A 级。跳跃距离是最大的生活质量因素
2. **Power Plant** — 为后续 A 级模块供电
3. **Thrusters** — 速度和机动性的核心
4. **Power Distributor** — 助推频率、武器射击、护盾充能
5. **其余模块** — 按配置需求

> **D 级模块的最佳用途**: Life Support 和 Sensors 在大多数配置中保持 D 级（省重）。**绝不能降级 FSD**——将较小的 FSD 装入更大的槽位会彻底摧毁跳跃距离。

### 标准配置公式

- 探索船：全 D + FSD A + Power Plant A（最小尺寸）
- 战斗船：全 A + Life Support/Sensors D
- 运输船：FSD A + Thrusters A + Distributor A + 其余 D

## 武器瞄准方式 (Fixed / Gimballed / Turret)

| 特性            | Fixed (固定) | Gimballed (随动) | Turret (炮塔)            |
| ------------- | ---------- | -------------- | ---------------------- |
| **伤害**        | 最高         | 中等             | 最低                     |
| **追踪**        | 无（直射）      | 前方~45°锥形自动追踪   | 可达360°（视线）             |
| **受Chaff影响？** | **不受影响**   | **受影响**        | 受影响（Forward Fire 模式除外） |
| **价格**        | 最便宜        | 中等             | 2-4倍于 Gimballed        |
| **技能门槛**      | 专家         | 新手友好           | 被动/辅助                  |
| **图标**        | ✚ 十字准星     | 陀螺仪            | 炮塔图标                   |

### 新手推荐

1. **从 Gimballed 开始**——最宽容，容错率高。"打中目标的弱Gimballed武器比打不中的Fixed武器造成的伤害更多"
2. **混搭一支 Fixed 武器**（如 Rail Gun）练习瞄准——同时应对敌方 Chaff
3. **炮塔留给大型慢速船**（Type-9/Anaconda）或施加实验效果

### Chaff 应对

- **Fixed**: 完全免疫——Chaff 无效果
- **Gimballed**: 准星混乱——**解除目标锁定**后可当 Fixed 使用手动瞄准
- **Turret**: 设为 **Forward Fire** 模式绕过 Chaff

## 空间站规则与生存

### 核心规则

| 违规                        | 后果                                                           |
| ------------------------- | ------------------------------------------------------------ |
| **禁火区 (No-Fire Zone)** 开火 | 罚款；射击空间站 = 立即死刑                                              |
| **Loitering（滞留）**         | 挡在邮件槽或悬停他人停机坪 → 警告→罚款→死刑                                     |
| **Speeding（超速）**          | 空间站内**>100 m/s**——本身不违规，但若碰撞时超速则**自动归咎于你**。撞毁他人 = 赏金 + 空间站开火 |
| **Trespassing（侵入）**       | 无许可进入—立即离开否则被击毁。停错停机坪同理                                      |
| **被扫描查出非法货物/赏金**          | 罚款/通缉——被扫出赏金时空间站撤销停靠许可并开火                                    |

### 安全停靠流程

1. 请求停靠许可（**7.5km**内）→ 确认蓝色文字"Proceed to landing pad XX"
2. 进站速度 **<100 m/s**
3. 出站靠左行驶（邮件槽两侧通行分左右）
4. 空间站**逆时针旋转**（面朝气闸时）——此视觉线索帮助你定位入口

> ⚠️ **罚款逾期转赏金**机制已于2018年2月**移除**。当前罚款在发单派系站点支付。

## 驾驶舱模式与开火组

### Combat Mode vs Analysis Mode

飞船有两种驾驶舱模式，用 **`M`** 键切换：

| 模式               | HUD 颜色 | 可用工具                                             |
| ---------------- | ------ | ------------------------------------------------ |
| **Combat（战斗）**   | 橙/红色   | 武器、Kill Warrant Scanner、Data Link Scanner、硬点挂载工具 |
| **Analysis（分析）** | 蓝色     | Discovery Scanner、FSS、DSS、Composition Scanner    |

> ⚠️ Data Link Scanner 需要 **Combat Mode** + 硬点展开；DSS/FSS 需要 **Analysis Mode**。提示 "Wrong cockpit mode" 时按 `M` 切换。

### 开火组 (Fire Groups)

在**右面板(4) → Fire Groups 标签页**中配置。每列(A/B/C...)为一个火力组，每组有两个扳机位：**Primary(1)** 和 **Secondary(2)**。

- 按 `Space` 在 1/2/空 之间循环分配
- 飞行中按 **`N`** 切换下一组、**`B`** 返回上一组
- 当前火力组和主/副武器显示在 HUD 顶部左右

### 推荐火力组配置

**战斗配置**:

| 火力组 | Primary (1) | Secondary (2) | 用途                            |
| --- | ----------- | ------------- | ----------------------------- |
| A   | 激光(热能)      | 多管炮(动能)       | 先消盾后打船体                       |
| B   | 激光          | KWS           | 扫描同时开火（配合Fast Scan工程后扫描仅2.5秒） |
| C   | 全武器         | —             | 全力输出                          |

**采矿配置**:

| 火力组 | Primary                 | Secondary         | 用途     |
| --- | ----------------------- | ----------------- | ------ |
| A   | Pulse Wave Analyzer     | Prospector Limpet | 找核心小行星 |
| B   | Seismic Charge Launcher | —                 | 炸开     |
| C   | Abrasion Blaster        | Collector Limpet  | 收集碎片   |
| D   | DSS                     | Discovery Scanner | 找环带/热点 |

> 将扫描器和武器放在**不同的火力组**中——防止意外开火，避免错误提示。

## 锁定与扫描

### 目标锁定

| 按键            | 功能                              |
| ------------- | ------------------------------- |
| **T** (默认)    | 锁定前方目标                          |
| **H**         | 锁定最高威胁目标                        |
| **Y** / **U** | 循环上一个/下一个子系统（需先锁定目标）            |
| **G**         | 锁定下一个路径星系（探索/交易核心按键——扫描信号后恢复航线） |

### 五种扫描器

| 扫描器                            | 模式       | 硬点  | 用途                                                           |
| ------------------------------ | -------- | --- | ------------------------------------------------------------ |
| **Data Link Scanner**          | Combat   | 需展开 | 扫描数据点/信标/巨型飞船。**按住**扳机激活上下文命令                                |
| **Composition Scanner**        | Analysis | 需展开 | 扫描有机/无机物体。CODEX 百科更新                                         |
| **Kill Warrant Scanner (KWS)** | Combat   | 需展开 | 揭露目标的**跨星系赏金**。G5 Fast Scan 工程后仅需~2.5秒                       |
| **Frame Shift Wake Scanner**   | Combat   | 需展开 | 扫描高/低能量尾流获取**编码数据**(Datamined Wake Exceptions)。Famine 星系产出更高 |
| **Manifest Scanner**           | Combat   | 需展开 | 扫描目标货舱内容物（PvP/海盗活动）                                          |

> Discovery Scanner、FSS、DSS 是独立的探索工具——非"扫描器"类别。见 [[#FSS 与 DSS 探索工具]]。

### 子系统锁定

锁定目标后，按 `Y`/`U` 循环子系统——**Power Plant**（动力装置）是最常被锁定的 PvE/PvP 击杀加速目标。Gimballed 武器会自动瞄准被选中的子系统。专门把 Power Plant 作为首要目标、打爆模块以摧毁敌船的打法，社区称为“园艺”（planting）。

## 拾取与丢弃

### Cargo Scoop（货舱门）

- 默认键 `Home`——展开货舱门，同时**降低速度**
- 对准漂浮物品→减速驶过→物品自动收入货舱
- 使用左侧面板 Contacts 标签页**选中目标物品**可以追踪

### Jettison（丢弃）

- 右面板 → Inventory → 选择商品 → **Jettison**（丢弃）
- **Abandon**（放弃）= 物品所有权释放，任何人均可拾取且**不触发犯罪**
- **Jettison** = 物品标记为被盗——拾取者获得 Stolen Goods
- ⚠️ 在空间站附近丢弃货物触发**非法倾倒**罚款

> 合成 [[#合成系统-Synthesis]] 的 Limpets 需有空货舱空间。Limpets 无所有权——拾取或被拾取均不涉及犯罪。

## 组队、共乘与舰载机

| 系统                   | 人数                      | 关键限制                                      |
| -------------------- | ----------------------- | ----------------------------------------- |
| **Team / Wing（小队）**  | 最多 4 人                  | 同一游戏模式；Solo 不能组队；可肉身登船，但不能同时开远程 Multicrew |
| **Multicrew（远程共乘）**  | 船主 + 最多 3 名 Crew（受座位限制） | 需要额外座位；与 Team 互斥                          |
| **NPC Crew（NPC 船员）** | 最多雇 3 人，同时 1 人上岗        | 只驾驶 SLF，或在你开 SLF 时接管母船                    |

### Team / Wing（小队）— 最多 4 人

> Odyssey 后 UI 称 **Team**，社区仍常用 **Wing**；组队任务见 [[missions#队伍任务 (Team Missions)]]。

- **前提**：所有人在同一模式（Open 或同一个 Private Group）；Solo 不能组队。
- **邀请**：通讯面板（`2`）→ Social → 选择玩家 → **Invite to Team**。
- **队友 HUD**：屏幕上方显示队友名字、护盾、船体、所在位置或当前目标；目标旁会标出锁定它的队友。
- **快速锁定**：`7`/`8`/`9` 选队友，`0` 锁定该队友的目标（Ship Controls → Targeting 可改键）。
- **Nav-Lock（导航锁定）**：锁定队友后按 `-`，或通讯面板 → **Engage Teammate Nav-Lock**。队友启动超巡航/跃迁时你会自动跟随，也能直接脱离进入队友所在实例；社区反映容易出 Bug（反复进出超巡航），必要时手动关闭。
- **赏金凭证**：对目标**至少命中 1 下**的队员，在目标被击毁时**每人拿全额**（不是平分）。
- **战斗债券**：与赏金不同，CZ 债券按参与击毁的队员分摊；具体结算见 [[conflict-zones]]。
- **贸易分红**：队友卖货时，在站内或附近普通空间的队员获得**利润 5%** 的 Trade Dividend 兑换券，需在站点联系人处兑换成 Cr。
- **小队任务**：任务图标左下带蓝色漩涡的是 Team Mission；接取后可分享给队员，击杀/运货要求更高、奖励也更高。

### Multicrew（共乘）与肉身登船

- **座位决定人数**：只有带额外座位的船能共乘。Odyssey Update 8 后上限为 **船主 + 3 名 Crew（共 4 人）**；Krait Mk II 仍为 3 座（2 名 Crew）。

| 额外座位 | 代表飞船                                                                                                                                                                                             |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| +1   | Keelback、Vulture、Fer-de-Lance、Mamba、Python、Asp Explorer、Cobra Mk III/IV、Federal Gunship/Dropship/Assault Ship、Alliance Chieftain/Challenger、Imperial Clipper、Orca、Krait Phantom、Mandalay、Adder 等 |
| +2   | Cobra Mk V、Krait Mk II、Type-11 Prospector                                                                                                                                                        |
| +3   | Alliance Crusader、Anaconda、Beluga Liner、Caspian Explorer、Federal Corvette、Imperial Cutter、Panther Clipper Mk II、Type-9 Heavy、Type-10 Defender                                                    |

- **两种上船方式**（远程 Multicrew / 肉身 Team）：
  - **远程投影（Telepresence，Multicrew）**：通讯面板 → 队友 → **Invite to Crew**；或通讯面板顶部 **TELEPRESENCE** → Find Telepresence Crew / Join Another Ship，可按活动类型匹配陌生人。瞬间上船，忽略距离。
  - **肉身登船（Odyssey，Team 功能）**：先组成 Team，在空间站电梯选择对方飞船，或在行星表面直接登船。肉身船员可下船、开 SRV；远程投影不能离船。
- **互斥**：Team 与远程 Multicrew 不能同时开启；肉身登船本身就是 Team 功能，登船后不要再开远程共乘。
- **额外 PIP（远程 Multicrew）**：每名 Crew 获得 **1 个额外蓝色 PIP**，可自行分配到 SYS/ENG/WEP 的空余槽位（例如凑出 4-2-4）。Crew 自身飞船完全安全，不承担母船爆船风险。
- **犯罪中断**：远程共乘中，船主进行非法活动会立即中断共乘。
- **Helm 限制**：远程 Multicrew 期间 Helm 不能亲自换乘 SLF；肉身 Team 登船不受此限——Helm 和队友都可上 SLF，母船交给 NPC/自动驾驶。

远程 Multicrew 的三个职位：

| 职位                      | 控制                                                                             |
| ----------------------- | ------------------------------------------------------------------------------ |
| **Helm（船主）**            | 飞行、Fixed/Gimballed 武器、配电、导航、合成、模块开关、NPC 舰载机                                    |
| **Gunner（炮手）**          | 全部 Turret 武器（第三人称 360° 视角）、传感器、KWS/扫描仪、导弹任意方向发射、2 个自定义快捷火力槽；同一时间只能有 1 名 Gunner |
| **Fighter Con（舰载机驾驶员）** | 驾驶 1 架 SLF；即使 Helm 已放出 NPC 驾驶的 SLF，仍可再放 1 架——**最多 2 架 SLF 同时在外**               |

### NPC Crew（NPC 船员）

- 在站点 **Crew Lounge** 雇佣/管理；最多同时雇 **3 人**，但每次只能 **1 人 Active** 随船。
- 雇佣等级为 Harmless–Expert；等级越高，雇佣费与抽成越高：

| 雇佣等级            | 雇佣费 (Cr) | 抽成  |
| --------------- | --------:| ---:|
| Harmless        | 15,000   | 2%  |
| Mostly Harmless | 30,000   | 4%  |
| Novice          | 55,000   | 6%  |
| Competent       | 90,000   | 9%  |
| Expert          | 150,000  | 12% |

- **从 Harmless 自己练更省**：每升 1 级抽成 +1%，练到 Expert 只抽 6%、Elite 10%。直接雇 Expert 再练到 Elite 会到 **15%**。
- **不上岗也抽成**：所有已雇船员按各自比例从你的**全部收入**中抽成，无论是否 Active。雇 3 个 Expert 会长期损失 36%，通常只保留 1 人。
- **战斗经验**：NPC 参与击杀会分走部分 Combat 经验，但不影响贸易/探索经验。
- **母船被毁**：NPC 不会永久死亡；可在保险/重生界面支付 **2 万–225 万 Cr**（按等级）重新聘回，放弃则失去该船员。
- **角色面板**：按 `3` 查看船员与舰载机；NPC 不会出现在驾驶舱里。

### Ship-Launched Fighter（SLF，舰载战斗机）

- **机库**：需要 **Vessel Hangar**（旧称 Fighter Hangar，C5–C7，仅部分船能装），同时可装 SLF 与 SLV（Nomad）。详细规格见 [[modules-optional]]。

| 机库               | 机库位 | 总补充次数     | 备注               |
| ---------------- | ---:| ---------:| ---------------- |
| C5 Vessel Hangar | 1   | 6         | 最便宜；Keelback 即可用 |
| C6 Vessel Hangar | 2   | 16（每库 8）  | 一库炸了可立刻放另一库      |
| C7 Vessel Hangar | 2   | 30（每库 15） | 续航最长             |

- **补充**：战斗机被击毁后，机库用 **80 秒** 3D 打印一架；C6/C7 有 2 个机库位，可轮流部署。回站 **Restock** 按 **1,030 Cr/架** 补满次数（不是 Outfitting）。
- **部署限制**：
  - 通常只能放出 **1 架**；有共乘 Crew 时最多 **2 架**（第二架必须由玩家 Fighter Con 驾驶）。
  - 活动范围母船 **30 km**；超出后 10 秒倒计时，未回库即自爆。
  - SLF **不能超巡航**；母船启动 FSD 时，未回库的 SLF 直接自毁。
  - 离行星表面过近、站内/禁火区、母船正在着陆/停靠时不能部署；SLF 在外时母船不能着陆或停靠。
- **生存**：SLF 采用 Telepresence 远程临场，被击毁不会杀死玩家或 NPC；只有母船被毁才会触发船员救援/保险流程。
- **型号**：3 种常规 + 3 种 Guardian 混合型；常规型号各有 5–6 种预配置（武器/功能不同），在机库里选择。

| 型号          | 来源                 | 特点           |
| ----------- | ------------------ | ------------ |
| Taipan      | Lakon              | 防御/耐久最高      |
| F63 Condor  | Core Dynamics / 联邦 | 速度最快         |
| Gu-97       | Gutamaya / 帝国      | 机动性与火力最高     |
| XG7 Trident | Ram Tah / Guardian | 等离子炮，对单船强    |
| XG8 Javelin | Ram Tah / Guardian | Shard Cannon |
| XG9 Lance   | Ram Tah / Guardian | Gauss Cannon |

> Guardian 战斗机在 Technology Broker 用 Vessel 蓝图碎片等解锁，**装在普通 Vessel Hangar 即可**，不需要专门机库。解锁材料见 [[guardian-technology]]。

- **指令**：默认小键盘 `0`–`6`，可在 Options → Ship Controls → Fighter Orders 改键。

| 指令                 | 键   | 行为                |
| ------------------ | --- | ----------------- |
| Recall Fighter     | 0   | 召回入舱              |
| Defend             | 1   | 母船受攻击时反击          |
| Fire at Will       | 2   | 攻击任何敌对目标          |
| Attack Target      | 3   | 只攻击 Helm 锁定的目标    |
| Maintain Formation | 4   | 无视攻击保持队形          |
| Hold Position      | 5   | 原地待命              |
| Follow Me          | 6   | 跟随玩家              |
| Switch             | —   | 与 NPC 交换母船/SLF 控制 |

### Nomad（SLV，舰载小艇）

2026-06-30 随 Operations 推出、2026-11-05 起可用信用币购买的首艘 **SLV**，存在 **Vessel Bay / Vessel Hangar** 中。与战斗型 SLF 不同：它可着陆、有内部空间、带 Mk II Biological Scanner 用于地表生物采样；单座、仅船主可驾驶、无 FSD。**完整规格、可部署母船列表、机制与来源见 [[ships#Nomad（舰载探索小艇 / SLV）]]**；采样用法见 [[exobiology]]。

### 实战建议

- 最便宜的 SLF 平台是 **Keelback**；中型首选 **Krait Mk II**（2 个 Crew 座位 + C6 机库）；大型/反异形常用 **Anaconda、Type-10、Federal Corvette、Imperial Cutter**。
- NPC 船员从 **Harmless** 雇起自己练，长期最省；不要同时养 3 个。
- SLF 不要正面硬拼：利用速度和机动绕到目标盲区，母船负责拉仇恨。
- 共乘最实用的组合是 **Helm + Gunner + Fighter Con**；Gunner 的 360° 炮塔视角能覆盖 Helm 看不到的角度。

## 推荐按键绑定

> 默认按键方案被社区广泛评价为"近乎反人类"。以下为强烈建议的修改：

### 必改绑定

| 功能                              | 建议按键                | 原因                                                     |
| ------------------------------- | ------------------- | ------------------------------------------------------ |
| **75% 油门**                      | 推荐单独绑一个键            | Supercruise 最佳减速点。到达目标时计时器到 0:07→按 75%→自动保持蓝色区域——不会冲过头 |
| **Supercruise（单独）**             | 与 Hyperspace **分离** | 默认 `J` 同时管 SC 和 HJ。目标被行星挡住时 `J` 无效——必须先 SC 绕行。分离两个键可解决 |
| **Hyperspace Jump（单独）**         | 同上                  | 同上                                                     |
| **Target Next System in Route** | `º` (Esc下方) 或单独键    | **最重要的绑定之一**——扫描信号/目标后一键回到原规划航线。无需重新打开星系图              |
| **Flight Assist Toggle**        | `Z`                 | FA-OFF 飞行必修                                            |
| **0% 油门**                       | `X`                 | 紧急全停                                                   |

### 其他重要绑定

| 类别   | 功能                                            |
| ---- | --------------------------------------------- |
| PIPS | SYS/ENG/WEP 快速分配 (`1`/`2`/`3`)、平衡(`4`)        |
| 面板   | 左/中/右/通讯 (`1`/`2`/`3`/`4` 或 `F1`-`F4`)        |
| 扫描器  | 切换驾驶舱模式(`M`)、FSS、DSS                          |
| 战斗   | 展开/收起硬点(`U`)、Heatsink、Chaff、Shield Cell Bank  |
| 工具   | Landing Gear、Cargo Scoop(`Home`)、Night Vision |

### PvP / 逃生专用绑定

| 功能                                   | 建议               | 用途                                                                          |
| ------------------------------------ | ---------------- | --------------------------------------------------------------------------- |
| Target / Plot Next System in Route   | 单独顺手键（见上方必改绑定）   | 被拦截时一键锁定超空间跃迁目标，见 [[pvp]]                                                   |
| Hyperspace（与 Supercruise 分离）         | 单独键              | 超空间跃迁逃生；默认 `J` 混用两者会误事                                                      |
| 0% 油门 / Submit                       | `X`              | 投降，缩短 FSD 冷却                                                                |
| Boost                                | 单独键              | 逃生时持续 boost 规避；配合 4 PIP SYS / 2 PIP ENG                                     |
| 横向推进 / 侧推（Lateral Thrust）            | 单独顺手键（默认多在方向键区域） | **躲避攻击的核心手段**：boost + 侧推横向平移，让对方预瞄落空；见 [[pvp]]                              |
| FA Toggle                            | `Z`              | FA-OFF 漂移/规避                                                                |
| Chaff / Heat Sink / Shield Cell Bank | 各自独立顺手键          | Chaff 干扰**万向/炮塔武器锁定**（对导弹无效）；Heat Sink 降温，且在导弹**发射前**投放可打断热锁定（发射后无效）；SCB 回盾 |
| ECM                                  | 可选               | 玩家 PvP 中很少用；AX 对抗 Scythe 的 FSD 重启导弹时才常见（见 [[anti-xeno]]）                    |
| Silent Running                       | 单独键              | 降低热信号，但注意热量管理（约架中常被禁用，见 [[pvp]]）                                            |

> 完整逃生流程见 [[pvp]] 的“PvP 逃生基础”节；约架规则也见 [[pvp]]。

> ⚠️ 自定义绑定文件路径: `C:\Users\[用户]\AppData\Local\Frontier Developments\Elite Dangerous\Options\Bindings\`。**备份此文件夹**——游戏更新可能重置绑定。

## 合成系统 (Synthesis)

在**右面板(4) → Inventory → Synthesis**中消耗材料合成。所有合成有三级：Basic/Standard/Premium。

| 合成类型                        | Premium 加成             | 典型用途            |
| --------------------------- | ---------------------- | --------------- |
| **FSD Injection**           | +100% 跳跃距离             | 单次跳跃，探索/应急      |
| **SRV Ammo**                | 伤害 +30%                | Guardian站点战斗    |
| **SRV Refuel**              | 能效 +200%               | 深空探索逃生          |
| **SRV Repair**              | 耐久 +100%               | 紧急维修            |
| **AFMU Refill**             | 维修速度 +100%             | 长途探索必需          |
| **Heat Sink**               | 散热 +30%                | 重装散热片           |
| **Limpets**                 | 合成4架无人机(仅Basic)        | 采矿/收集应急         |
| **Small Calibre Munitions** | 伤害 +30% (Multi-Cannon) | 持久战斗            |
| **Explosives Munitions**    | 伤害 +30% (Missile/Mine) | —               |
| **Plasma Munitions**        | 伤害 +30% (PA)           | —               |
| **Life Support**            | 补充紧急氧气                 | **救命**——氧气耗尽前合成 |

> ⚠️ FSD Injection 不能与中子星超充叠加。单次跳跃有效。游戏无法规划连续注入路线。

## SRV 入门 (Surface Recon Vehicle)

### 装备 SRV

1. 在 Outfitting 购买 **Planetary Vehicle Hangar (PVH)**（可选内部模块，Class 2/4/6）
2. PVH 购买时**附带一辆 SRV**。被摧毁后需通过 Restock 购买替换
3. 拥有 *Odyssey* 的玩家可在军事经济空间站购买 **Scorpion**（战斗型 SRV）
4. **Rhino**（大型地表采矿 SRV，Vodel，60,387 Cr）需 **Large Planetary Vehicle Hangar**（大型版机库；普通 PVH 装不下）；**Mk II Large Planetary Vehicle Hangar** 是更轻的同容量变体（C2/4/6 为 9/15/25.5 t，普通版 12/20/34 t），EDS Y 数据显示仅 Anaconda Mk II、Caspian Explorer、PC2、T11 可装。兼容舰共 13 艘：Alliance Crusader、Anaconda、Beluga、Caspian Explorer、Corvette、Federal Gunship、Cutter、Keelback（仅 C2–4）、Krait Mk II、PC2、T9、T10、T11（其余多为 C2–6），详见 [[modules-optional]] 与 [[mining]]

### Scarab / Scorpion / Rhino

| 特性      | Scarab       | Scorpion   | Rhino                          |
| ------- | ------------ | ---------- | ------------------------------ |
| 用途      | 探索/材料收集      | 地面战斗       | 地表热点采矿                         |
| 扫描器     | Wave Scanner | —          | Planetary Mineral Scanner      |
| 价格      | 5,270 Cr     | 24,863 Cr  | 60,387 Cr                      |
| 尺寸 / 货舱 | 小型 / 4 t     | 小型 / 30 t  | 大型 / 72 t                      |
| 极速      | 38 m/s       | 32 m/s     | 45 m/s                         |
| 装甲 / 护盾 | —            | —          | 324 / 80 MJ                    |
| 多人共乘    | ❌            | ✅ (驾驶员+炮手) | ✅ (驾驶员 + 2 座)                  |
| 车库      | 普通 PVH       | 普通 PVH     | Large PVH（Mk II 为更轻变体，仅部分新船可装） |

> Rhino 车体 50 t、燃料 0.8 t，**不可工程改造**；自带精炼厂与最多 12 台 Mining Rig（同时部署 6 台）。完整采矿流程见 [[mining]] 的“地表热点采矿（Rhino）”小节。

### 部署与控制

1. 着陆行星 → 打开**下面板(Role)** → 选择 SRV → **Deploy**
2. 驾驶模式：**Drive Assist OFF** 可获得更好的抓地控制
3. 回到母舰：驶入船底全息框→ "Board Ship" 蓝色指示亮起 → 下面板选择 Board Ship
4. **撤离母舰**: 驶离母舰 >2km 后母舰自动入轨。需返回时用下面板 **Recall Ship**（勿在定居点附近使用）

> SRV 燃料可合成。燃料耗尽=~4分钟氧气→SRV自毁→回到母舰（轨道上）。回到母舰自动修复所有 SRV 损伤。

## Mass Lock 与 PvP 生存

### Low Wake vs High Wake

|                              | Low Wake (超巡航)  | High Wake (超空间跳跃)                 |
| ---------------------------- | --------------- | --------------------------------- |
| 充能时间（未干扰）                    | 5秒              | 15秒                               |
| **受船舰 Mass Lock Factor 影响？** | **是**           | **否——High Wake 免疫任何舰船的Mass Lock** |
| 强制脱离(Interdiction)后          | 可能（如有较大 MLF 优势） | **永远有效**                          |

### PvP 逃生：永远 High Wake

1. **Submit（接受拦截）** — 油门归零。冷却仅**5秒**（失败则45秒）
2. **立刻 BOOST** — 全油门+Boost远离攻击者。4 PIPS SYS / 2 ENG
3. **不要 Low Wake！** 除非你开 Cutter/T-10 (MLF 26) 而攻击者是 FDL (MLF 12)，否则 Mass Lock 会拉长充能至致死程度
4. **High Wake 至任意其他星系** — 15秒充能，不受攻击者 MLF 影响
5. 边充能边**Chaff + Heat Sink** + 不规则飞行

## 星系图与路线规划

星系图的标签页、书签、Economical/Fastest 路线模式、KGBFOAM 过滤器与中子星 Jet Cone Boost 设置，详见 [[galaxy-map]]。

## FSS 与 DSS 探索工具

### 三级扫描体系

| 层级    | 工具                | 操作                                   | 收益                                 |
| ----- | ----------------- | ------------------------------------ | ---------------------------------- |
| **1** | Discovery Scanner | "Honk"——在 Analysis Mode 下**长按扳机~5秒** | 基础Cr (恒星+轨道面)                      |
| **2** | FSS               | 调频→定位→放大分析每颗行星                       | 中级Cr + "First Discovered By" 标签    |
| **3** | DSS               | 发射探针覆盖行星表面                           | 高级Cr + "First Mapped By" 标签 + 效率奖励 |

### FSS 操作流程

1. **Honk** → 按 `'`（默认）进入 FSS 界面
2. **调谐底部频率滑块**——不同频率对应不同类型天体（图例显示在右下角）
3. **跟随箭头**寻找信号→放大→微调频率锁定→自动分析
4. 全部识别完毕收到音频提示——卖出时获得全星系奖励

**高价值天体频率**: Earth-like World > Water World > Ammonia World > HMC > Metal-Rich。可跳过冰天体（快速赚钱策略）。

### DSS 探针测绘

- DSS 为可选内部模块(Class 1)——成本250,000 Cr，**0吨**重量，0MW功耗
- 推荐**预改造 DSS V1**（Human Tech Broker 兑换）：探针半径 40，常规 G5 只有 30；数值与材料见 [[modules-optional]] 的 DSS 段
- 操作：锁定行星→超巡航接近(最低油门30km/s)→激活 DSS→发射探针覆盖表面
- 探针瞄准技巧：正中央=正面、地平线标记=两侧、过地平线=背面
- 覆盖达到 **90%** 自动完成至100%。命中探针数 ≤ **效率目标**（界面右下角显示，按天体质量约 2–22 枚）可获得效率奖励：测绘收益由 FSS 的 4 倍提高到 5 倍（**+25%**），见 [[exploration]] 的 DSS 效率扫描节
- 每个环带发射**1枚探针**即可揭示资源热点；环系有缝隙分成多段（B/C 环）时每段各需 1 枚

## Thargoid 超空间拦截 (Hyperdiction)

### 什么是 Hyperdiction

Thargoid Interceptor 在超空间跳跃中强行将你的飞船拉出。拉出后释放**停机脉冲(Shutdown Field)**——禁用所有系统→扫描你→(可能)离开。

> 第二次Thargoid战争期间（HIP 22460 之后），入侵区域的 Thargoids**无论你做什么都会攻击**。

### 生存装备

| 装备                             | 用途                                                       |
| ------------------------------ | -------------------------------------------------------- |
| **Shutdown Field Neutraliser** | 对抗停机脉冲。可在 Rescue Ship 免费获取                               |
| **ECM ×2**                     | 按住充能对抗 FSD 重启导弹。两块交替使用                                   |
| **Heatsink ×2**                | 热信号<20%时Thargoid难以追踪。反复Boost增加热量——需散热片管理                 |
| **速度≥450 m/s**                 | G5 Dirty Drives+Drag Drives。最快Thargoid(Basilisk)~530 m/s |

### 生存流程

1. **立即 Boost** 远离Thargoids。释放散热片，保持温度<20%
2. **FA OFF**——如果被停机脉冲命中，FA OFF 状态下你会继续漂移远离
3. **按住 ECM** 检测到导弹/无人机时
4. **High Wake 至另一个星系**——不受 Mass Lock。不要 Low Wake
5. 如需携带Thargoid物品——**立即丢弃**，否则Interceptor转为敌对

> 不战斗也能生存。核心=速度+2 ECM+2 Heatsink+FA OFF 漂移+High Wake。完整反异形战斗指南参见 [[anti-xeno]]。

- [[ships]] — 飞船型号与配置推荐
- [[galaxy-map]] — 星系图标签页、书签与路线规划
- [[squadrons]] — 中队、共享银行与中队航母
- [[new-player-guide]] — 新玩家完整入门路径
- [[trade-optimization]] — 运输效率与航母优化
- [[engineering]] — FSD与其它部件的工程改造
- [[security]] — 走私与犯罪中的热管理应用
- [[source-ed-steam-beginner-guide]] — 原始资料来源

## 小队行动 (Operations)

> Odyssey 必需。Patch 4.4.0.0 (2026-06-30) 推出。完整机制、8 种行动与各行动装备要求见 [[operations]]。

Operations 是**最多 4 人**（可单人，但更难）的多阶段 PvE 副本，混合步行与太空战斗。停靠时从飞船右面板 **Operations** 进入，可选 **Mercenary** 或 **Powerplay** 模式；匹配系统会补满队伍。

- **Operation Runner（行动母舰）**：不可驾驶的资本舰——小队的部署点、重生点与撤离点；免费维修/补弹/加油，死亡无惩罚
- **奖励**：Cr + 飞船/地面工程材料 + **Merc Coins**（红币）；可兑换 MercGear 预改造装备、蓝图与地面装备改装
- **八种行动**：生物危害清除、火场救援、漂泊寻获、快速反应、收复地点、战术肃清、最终清剿、围城解困
- **MercGear**：共 15 件，详见 [[engineering#MercGear — Merc Coins 改造项目]]

## 来源

- [[source-ed-steam-beginner-guide]] — Steam 新手教学 2026 版（第19-39章）

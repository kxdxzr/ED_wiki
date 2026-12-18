---
tags: [entity, combat, thargoid, ax]
type: entity
---

# 反异形战斗 (Anti-Xeno Combat)

## 概述

Anti-Xeno (AX) 战斗是精英：危险中对抗 Thargoid（中文社区简称“八角”）的专属高难度玩法。需要专门的飞船配置、守护者武器、和对**冷环（Cold Orbiting，低温轨道）**等核心技术的掌握。

> 关键社区资源: **Anti-Xeno Initiative (AXI)** — wiki.antixenoinitiative.com / Discord — 全银河 AX 飞行员的核心组织。

---

## Thargoid 威胁等级

### 拦截机（Interceptor）变体（从易到难）

| 变体 | 威胁 | 心数 | 虫群规模 | 护盾衰减 | 最高速度 | 难度 |
|------|------|------|---------|---------|---------|------|
| **Cyclops** | 低 | 4 | 32 Thargons | ~1:38 | ~450 m/s | 🟢 入门 |
| **Basilisk** | 中 | 5 | 64 Thargons | ~2:51 | ~530 m/s | 🟡 |
| **Medusa** | 高 | 6 | 96 Thargons | ~4:05 | ~450 m/s | 🟠 |
| **Hydra** | 致命 | 8 | 128 Thargons | ~5:19 | ~450 m/s（最难但非最快） | 🔴 |

> **速度口径**：Basilisk 才是速度最快（~530 m/s）；Medusa 与 Hydra 约 450 m/s。Hydra 难在 8 心、128 虫群与护盾衰减，不在速度。AX 船 boost 速度至少 **450 m/s**，>500 m/s 可减轻对 Basilisk 的压力（AX 手册社区口径）。护盾衰减精确秒数来自 AXI 实测（统一 25 MJ/s），详见 [[thargoid-combat-mechanics]]。

> **从 Cyclops 开始**——它几乎是"教练机"。不要在没有大量经验的情况下 solo Hydra。

### 特殊 Thargoid 类型

| 类型 | 角色 | 要点 |
|------|------|------|
| **侦察者（Scout）** | 基础战斗单位 | AXCZ 开场10-20艘。击杀特殊变体优先（Regenerator再生者/ Berserker狂战士/ Inciter激励者） |
| **Glaive（长刃）** | 精英猎人 | 可击穿护盾。极难摆脱。存在时务必优先处理 |
| **Scythe（镰刀）** | 绑架船 | 发射 FSD 重启导弹和货舱破坏无人机。ECM 必需 |
| **Orthrus** | 非战斗货运 | 见人即逃。不主动攻击 |

---

## 飞船推荐

### 中型 Meta（所有技能等级推荐）

| 飞船 | 机动性 | 火力 | 生存力 | 定位 |
|------|--------|------|--------|------|
| **Alliance Chieftain** ⭐首选 | 极高 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 最佳 AX 入门——灵活、极佳武器集中度、易上手 |
| **Krait Mk II** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 更高火力(3L+2M)。最佳心跳狙击船 |
| **Python Mk II** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 紧凑火力平台。优质预改造船（需自改模块） |
| **Krait Phantom** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | 最快中型——可超越任何 拦截机(6A Dirty Drag) |

### 大型船（进阶——不推荐新手）

| 飞船 | 说明 |
|------|------|
| **Imperial Cutter** (有盾) | **唯一**可超越 Basilisks 以下的大型船。大型 AX 首选 |
| **Federal Corvette** (无盾) | 最高装甲。速度慢——冷环 难度远高于中型 |

> ⚠️ **新手绝对不要用大型船**——太慢、太笨重、冷环 几乎不可能学会。

---

## 核心装备

### 必须模块

| 模块 | 用途 | 工程改造 |
|------|------|---------|
| **Hull Reinforcement ×N** | 尽可能多装。Thargoid 武器**忽略抗性** | Heavy Duty + Deep Plating |
| **Module Reinforcement ×2-3** | 保护内部模块。最大 MRP 放在**非军用槽** | — |
| **停机力场中和器（Shutdown Field Neutraliser，SFN）** | 对抗拦截机 EMP 停机脉冲。倒数第二个心被摧毁后触发 | Ammo Capacity |
| **腐蚀吸收器（Caustic Sink）×2** | Maelstrom/Titan 战中吸收腐蚀伤害。AXCZ 非必需但强烈推荐 | Ammo Capacity |
| **Heatsink ×2-3** | 冷环 必需——保持 <20% 热信号 | Ammo Capacity（Sirius 预改造 5 发，较 stock +2、较自改 +1；装填 17.5 s） |
| **Enhanced Xeno Scanner (2km)** | 扫描后允许子目标锁定心跳。Gimballed AXMC 必需 | — |

### 武器推荐

| 武器 | 评级 | 用途 |
|------|------|------|
| **守护者高斯炮（Guardian Gauss Cannon）**(Size 2固定) | ⭐⭐⭐ Meta | 最高穿甲——全变体高效心跳狙击。高发热需持续散热片 |
| **Modified Guardian Shard Cannon** | ⭐⭐⭐ 极好 | 预改造（三种 Modified 武器均需 Mbooni 许可、仅 Mbooni 的 Prospect's Deep 出售）。低配电消耗——可同时装 6 门。Cyclops 杀手 |
| **Modified Guardian Plasma Charger** | ⭐⭐ 很好 | 预改造（同样需 Mbooni 许可）。巨大伤害。心跳狙击难度更高 |
| **强化AX多管机炮（Enhanced AX Multi-Cannon，Gimballed）** | ⭐⭐ 入门 | 从**救援巨舰（Rescue Megaship）**用 Cr 购买。无需守护者解锁。Cyclops+侦察者足够 |
| **Azimuth 强化AX多管机炮** | ⭐⭐ 进阶 | 预改造升级版。Basilisk+ 心跳狙击可用 |
| **Remote Release Flak Launcher** | ⭐⭐⭐ 必备 | **2 级武器槽**（Class 2 hardpoint，B 级，固定 / 炮塔；见 [[modules-weapons]]）：按住扳机延迟引信、松手引爆；**唯一有效**对抗 Thargon Swarm，对普通舰船基本无效；也可用于炸落小行星表面露头（outcrop）刷原材料 |
| **热排放光束激光（Thermal Vent Beam Laser）** | ⭐⭐ 推荐 | Long Range + Thermal Vent。管理热量 + 削弱 拦截机 护盾 |

### 工程最低要求

| 模块 | 改造 | 实验效果 |
|------|------|---------|
| Thrusters | Dirty Tuning G5 | Drag Drives |
| Power Distributor | Charge Enhanced G5 | Super Conduits |
| Hull Reinforcement | Heavy Duty G5 | Deep Plating |
| **发电机（Power Plant）** | Armored G5 (或 Low Emissions) | Thermal Spread |
| Heatsink | Ammo Capacity | — |

---

## 冷环（Cold Orbiting）— 核心生存技术

**冷环** 是 AX 战斗的基本功：保持 <20% 热信号 + FA-OFF 侧向绕飞，使拦截机的主炮无法有效追踪。

### 操作

1. **进入 FA-OFF**（交战前）
2. **发射 Heatsink** 降温至 <20%
3. 用**垂直/横向推进器**绕飞——与 拦截机 保持 1-1.5km 距离
4. 听到 Heatsink 弹出音 → 发射新一枚（连续保持低温）
5. **高角动量**——侧向移动，不要直线前后飞
6. **分离 Guardian 武器至主/副火力组**交替射击——防止同时开火导致热量飙升超过20%

### 原理

<20% 热信号时，Thargoid 主炮 **无法有效追踪**——它射击的是你*刚才*的位置，而非当前位置。没有 冷环，solo Cyclops 以上几乎不可能。

---

## 完整战斗循环

### Phase 1 — 开场

> **去哪找 NHSS**：不是全银河随机——昴星团（Merope 约 175 ly，推荐 Asterope / Sterope II / Merope，Asterope 稳定大量刷新）、煤袋（Musca Dark Region PJ-P B6-1 约 60 ly）、女巫头（约 75 ly）、加州星云（HIP 18390 约 100 ly）。带 Salvage 图标的是保证单体拦截机实例；HR 1185 永久遇险呼叫等属静态 POI，不是 NHSS。详见 [[signal-sources]]。

> **AXCZ**：当前**唯一已知区域是加州星云**（HIP 18390 约 100 ly），可用星系 BA-A e6（天体 4，1 High + 1 Medium）、HR-W d1-28（天体 3，2 High + 1 Medium，另一侧 1.38 Mm 的 High 不刷怪）、JH-V c2-12（天体 6，1 Medium）。旧「Incursion 星系」说法已过时，详见 [[conflict-zones]]。

1. 进入**非人类信号源（Non-Human Signal Source，NHSS）**
2. 拦截机靠近至 ~1.5km → 发射 Heatsink → 开始冷环
3. Gauss 开火直至**第一枚心跳 exert**（花瓣发光变红/Hydra冒烟）→ 射击发光花瓣 = 心跳
4. 心跳摧毁阈值: Cyclops 3发 Gauss / Basilisk 4发 / Medusa 5发 / Hydra 12.5发（AXI 手册取整为 13 发）

### Phase 2 — 逃脱闪电
1. 心跳被摧毁 → **立即切换 2-4-0 PIPS (SYS-ENG-WEP)**
2. **Boost 远离**——闪电攻击范围 ~700-800m。造成巨大的绝对护盾伤害并使推进器失灵
3. 保持低温 + 跑出 >3km 避免触发特殊攻击
4. 同样袭来: **腐蚀导弹**（除第一枚心跳外每枚心跳后）——350+m/s Boost甩开或击落

### Phase 3 — 护盾衰减期
1. 拦截机 展开保护盾（最后一枚心跳除外）
2. **等待护盾自然衰减**——不要浪费弹药射击它。衰减时间因变体而异
3. 此期间三件事：**消灭虫群**(Remote Flak 4-6km风筝)、**补充弹药**、**维修**(AFMU/Repair Limpet——控制器级别越高单架维修量越大：1/3/5/7 级 = 60/180/310/450)
4. **~7分钟总时限**——超时 = 拦截机 **暴怒(Enrage)** → 虫群秒变神风导弹 → 几乎必死

### Phase 4 — 后续心跳
护盾衰减后→重新接近→重建 冷环→重复 exert→摧毁循环

### Phase 5 — 击杀
最后一枚心跳被摧毁后→ Gauss 直接射击船体→ 拦截机 在**腐蚀性云**中爆炸（Odyssey 中尤其致命）。**Boost 远离！**

---

## 停机力场中和器（Shutdown Field Neutraliser）

- 拦截机 在**倒数第二枚心跳**被摧毁后释放停机脉冲
- 范围: ~10km (Horizons/Legacy), ~3km (Odyssey)
- **"Energy Surge Detected"** 出现时：立即 **4 PIPS SYS** → **按住 SFN 扳机** → 保持直到脉冲波过。⚠️ 已知 Bug：EMP 可能**无预警**放出（见 [[ax-known-bugs]]）。
- 错过时机：**切换 FA-OFF**——停机的瞬间你会继续漂移而非成为静止靶

---

## 虫群管理

- 每艘 拦截机 首次交战和每次心跳摧毁后释放虫群
- 存活的虫群 = 新虫群被"暂存"(最多暂存1批)
- **风筝技术**：FA-OFF 倒飞，面对虫群 4-6km，Remote Flak 在准星变红时发射
- 虫群每 25 秒进攻一轮，然后后退 5 秒（后退期间别浪费 Flak）；规模 Cyclops/Basilisk/Medusa/Hydra = 32/64/96/128，队形与常态/激发态机制见 [[thargoid-combat-mechanics]]
- **Medusa/Hydra 虫群形成环形**——瞄准偏离中心的位置

> 💡 **地面站练习法**：在受攻击的行星港口作战——Thargoids 在低空**不释放虫群**。最适合练习 Cyclops 基本功。⚠️ 这实为官方 acknowledged 的 Bug（issue 237），不是设计机制，见 [[ax-known-bugs]]。

---

## Titan 轰炸

> 找点：前 Maelstrom 星系（Titan 墓地）在银河星图上以**红黑色圆圈／圆锯状 Titan 图标**标出。**所有墓地都刷海盗（会抢货）**；**除 Sol 的 Cocijo 外，其余墓地还刷 Scout / Cyclops / Basilisk / Medusa**——Sol 只是唯一无八角的墓地，并非无敌人。以下战法为历史参考——8 艘 Titan 已于 3310-12 全部摧毁。详见 [[alien-sites]]。

### 核心循环

1. **穿越 Maelstrom**——全程 Boost + 腐蚀吸收器吸收腐蚀 + 八角脉冲中和器（Thargoid Pulse Neutraliser）对抗脉冲波
2. **轰炸热排放口**——守护者纳米鱼雷（Guardian Nanite Torpedo）锁定 Titan 背面的 8 个排气口。2-3枚即可，全部8枚 = 核心暴露最久
3. **攻击热能核心**——降至 Titan 腹面中央，核心升起发光（形似"凤梨/太空香蕉"）。用 AX 导弹挂架（AX Missile Rack）+ AX 多管机炮（AX Multi-Cannon）全力输出
4. **撤退**——Boost 直线远离→返回小行星带→Xeno Limpet 维修+去污→重复

### Titan 专有装备

| 装备 | 说明 |
|------|------|
| **八角脉冲中和器** | 对抗 Titan 巨型脉冲波（非 SFN——Titan 脉冲与拦截机脉冲不同）。救援巨舰 Cr 购买 |
| **腐蚀吸收器 ×2** | Maelstrom 云持续腐蚀伤害。Ammo Capacity 工程=7发/个 |
| **Guardian Nanite Torpedo Pylon** | **仅**用于轰炸排气口——对任何其他目标无效 |
| **Enhanced AX 导弹挂架** | Titan 核心的主要伤害来源 |
| **Experimental Weapon Stabiliser** (Size 5) | 允许同时安装**6门 AX 武器** |
| **Low Emissions G5 发电机** | 非协商——<20% 热信号是 Titan 区生存的前提 |

> ⚠️ **现状（3312）**：8 艘 Titan 已于 3310-12 全部被毁，**墓地不再有反守护者场**，守护者装备（瓜装备）在墓地可正常使用，不再需要 AGZR 工程。只有遭遇 **Thargoid Hunter** 时其反守护者场仍可能生效。**战时机制（历史参考）**：活体 Titan 的反守护者场会摧毁守护者模块（纳米鱼雷发射器除外），因此当时改用人类 AX 武器；Titan 轰炸战法目前为历史参考。

---

## 关键 PIPS 管理

| 场景 | PIPS (SYS-ENG-WEP) |
|------|---------------------|
| 进攻 / 冷环 | 0-2-4 或 3-0-3 |
| 逃脱闪电 | 2-4-0 |
| 恢复护盾 | 4-2-0 |
| 停机脉冲来袭 | 4-0-2 (按住 SFN!) |
| 发射 Modified Plasma Charger | 0-2-4 |

---

## 新手入门路径

1. **从 Chieftain 或 Krait Mk II 开始**——无盾、重甲
2. **先用强化AX多管机炮**（救援巨舰 Cr 购买、无需守护者解锁）入门
3. **在地面站练 Cyclops**——无虫群，专心练 冷环 和心跳循环
4. **解锁 守护者高斯炮**——仍然是全变体最高效武器
5. **工程改造不是可选的**——Dirty Drag Drives / Armored 发电机 / Heavy Duty Hull 是最低要求
6. **加入 AXI Discord**——组队作战让你快10倍上手
7. **永远不要驾驶支付不起 Rebuy 的飞船出击**——学习过程中一定会死很多次

## 相关页面

- [[engineering]] — 工程改造与守护者模块解锁
- [[alien-species]] — Thargoid 全变体、无人机与生物结构图鉴
- [[alien-sites]] — 地表遗迹、尖塔、泰坦墓地坐标与历史状态
- [[lore]] — 守护者/Thargoid 远古史与两次 Thargoid 战争
- [[signal-sources]] — NHSS 类型与威胁等级
- [[conflict-zones]] — AX 冲突区机制与 Thargoid 债券数值
- [[modules]] — Guardian/AX 武器与功能模块的 stock 数值
- [[ship-operations]] — 热管理、FA-OFF 与紧急逃生
- [[player-groups]] — AXI 等玩家组织与 AX 社区
- [[ships]] — 飞船配置推荐
- [[fleet-carriers]] — 航母在前线部署中的角色
- [[thargoid-combat-mechanics]] — 心脏 / 护盾 / 虫群 / 特殊攻击精确机制与 AXI 数值
- [[hyperdiction]] — 超空间拦截触发与统计
- [[ax-known-bugs]] — 已知 AX Bug 清单
- [[ax-advanced-tactics]] — Wing / 复数八角 / 大型船 / 无盾进阶战术
- [[source-ax-manual]] — AX 手册资料摘要与版本警示

## 来源

- AXI Wiki — https://wiki.antixenoinitiative.com
- AXI Discord — 全银河 AX 社区
- 救援巨舰 — 所有 AX 模块现可用 Cr 购买

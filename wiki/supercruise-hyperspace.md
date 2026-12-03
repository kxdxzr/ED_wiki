---
tags: [entity, exploration, combat, technology]
type: entity
---

# 超巡航与超空间跳跃 (Supercruise & Hyperspace)

## 概述

Frame Shift Drive（FSD，见 [[fsd-technology]]）提供两种超光速航行模式，社区常用行话：

- **Low Wake（超巡 / 超巡航 Supercruise）**：星系内超光速航行，进入与退出都留在本星系
- **High Wake（超空间 / 超空间跳跃 Hyperspace Jump）**：撕裂空间进入 Witchspace 维度，跨星系跳跃

两者最关键的机制差异：**Mass Lock 只拖慢超巡充能，完全不影响超空间**——这是 PvP 逃生与货运逃命的核心规则。

[[fsd-technology]] · [[ship-operations]] · [[galaxy-map]] · [[ships]] · [[modules-core]] · [[anti-xeno]] · [[security]] · [[exploration]]

## 超巡航 (Supercruise)

### 基本机制

- 油门在 **蓝色区域（75%）** 时转向机动性最佳；目标对准时保持蓝区是标准进站/接近流程
- 速度没有固定上限：与**最近的大质量天体/设施的距离**呈指数关系——贴近行星或空间站时只有数百 km/s，远离后可飙升至数百倍光速以上。这也是"超速逼近目标再猛拉油门"（over/undershoot）问题的根源，操作流程见 [[ship-operations]]
- 充能约 5 秒（受 Mass Lock 影响，见下文）；在 Orbis/Ocellus 星港的**远端**也可以充能进入超巡航
- 超巡航中**不能**使用普通空间武器；舀取燃料、扫描、传输等仍可进行
- 掉线/紧急退出：撞入行星大气或恒星禁区（Exclusion Zone）会被**强制紧急脱离**，伴随热量损伤与 FSD 长冷却；恒星禁区生存流程见 [[ship-operations]]

### SCO 过充

超巡航中按过充键可临时大幅加速，代价是高热量与额外燃料消耗；SCO FSD 的机制、代价与优化船型详见 [[fsd-technology]]。

## Mass Lock（质量锁定）

### 范围锁定

靠近大型物体时 FSD 无法充能（HUD 右下燃料表下方有独立指示灯）；进入/离开锁定范围的启停有约 **2 秒延迟**。

| 距离 | 对象 |
|------|------|
| 2 km | 行星地表上空 |
| 2.5 km | Outpost、地面港口（Surface Ports）、定居点（Settlements） |
| 5 km | Starport、小行星基地、巨型舰（Megaships） |

低于行星上空某一高度后，Mass Lock 只对超空间生效（超巡航 / Glide 中不受限）。

### Mass Lock Factor (MLF)

MLF 是**每款船型的固定数值**，与实际船重无关，只影响从普通空间充能进入超巡（Supercruise）的时间：两船 MLF 差距越大，超巡充能从标准 **5 秒**拉长到 **30–80+ 秒**。船间距离对充能时间没有显著影响。**超空间完全免疫 MLF**——战斗中被咬住时，直接充能超空间走人通常比挣扎超巡更快。

> 来源：Fandom Mass Lock 页（2026-11-11 抓取）。

| 舰船 | MLF | 舰船 | MLF |
|------|-----|------|-----|
| Farragut / Majestic（主力舰） | 100 | Asp Explorer | 11 |
| Thargoid Interceptor | 40 | Mandalay | 11 |
| Type-10 / Imperial Cutter | 26 | Type-7 / Diamondback Explorer / Vulture | 10 |
| Panther Clipper Mk II | 25 | Thargoid Scout / Dolphin | 9 |
| Federal Corvette | 24 | Cobra Mk III/IV/V、Keelback、DBS、T-6、Asp Scout | 8 |
| Anaconda | 23 | Viper Mk III/IV、Adder、Imperial Courier | 7 |
| Beluga / Type-8 | 18 | Eagle / Imperial Eagle / Sidewinder / Hauler | 6 |
| Python / Python Mk II / Krait 双子 / Corsair | 17 | — | — |
| Type-9 | 16 | — | — |
| Federal Gunship/Dropship/Assault | 14 | — | — |
| Alliance Chieftain/Challenger/Crusader、Orca | 13 | — | — |
| Imperial Clipper / Mamba / Fer-de-Lance | 12 | — | — |

（Fleet Carrier 的 MLF 未知； Drake-Class Carrier 未见收录。）

实战含义：

- 小船（MLF 6–8）被大船（MLF 23+）锁定时超巡可能要等 1 分多钟——**优先超空间或直接争取距离后进站**
- 大船间互咬（如 Cutter 26 vs Corvette 24）差距小，超巡惩罚轻微
- 拦截成功后对受害者的 FSD 冷却可配合 MLF 把人钉死在原地（见下文拦截）

## 超空间跳跃 (Hyperspace Jump)

- 超空间充能同样约 5 秒起，充能完成进入 Witchspace 隧道，抵达后有一段**无法立刻再次充能**的 FSD 冷却
- 超空间期间完全免疫 MLF；被拦截时若 FSD 已在充能，跳跃不会中断，逃生航向恰好对准跳跃目标点即可直接走人（见下文拦截）
- 超空间燃料消耗公式（社区从实测逆推，非官方）：

  **f = r × ( d × mShip / mOpt )^p × 10⁻³**

  - f = 单次跳跃燃料（吨）；d = 跳跃距离（ly）；mShip = 跳跃前全船质量（含货，不含本次跳跃燃料）；mOpt = FSD 最优质量；r、p 为评级/等级常数：

| 评级 | A | B | C | D | E |
|------|---|---|---|---|---|
| 线性常数 r | 12 | 10 | 8 | 10 | 11 |

| Class | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|--------|---|---|---|---|---|---|---|
| 功率常数 p | 2.00 | 2.15 | 2.30 | 2.45 | 2.60 | 2.75 | 2.90 |

> 来源：Fandom Frame Shift Drive 页（2026-11-11 抓取），标注为推测性公式。

### 单跳增程手段

- **工程师改造**：Increased Range 蓝图最多 +60% 以上最优质量（见 [[engineering-blueprints]]）；配合 FSD Booster 绝对加成（Guardian FSD Booster C5 +10.5 ly，见 [[guardian-technology]]）
- **FSD Injection 合成**：单次跳跃 +25% / +50% / +100% 按合成品级（Premium 最好，见 [[materials]]）
- **喷射锥助推（Jet Cone Boost）**：贴中子星极区喷流 +4×，白矮星 +1.5×（+50%）；每次都会损伤 FSD 少量完整度，白矮星因需贴近引力圈、射流有效距离短而风险与损伤更高，且**不能与 FSD Injection 叠加**。中子星航线（Neutron Highway）规划见 [[galaxy-map]] 与 [[exploration]]

## 超巡航拦截 (Interdiction)

使用 FSD Interdictor 模块在超巡航中拖拽目标进入普通空间；执法舰、赏金猎人、海盗与玩家都会拦截。拦截的完整应对操作见 [[ship-operations]]。

### 判定机制

- 拦截是一场**拔河**：双方 HUD 各出现蓝/红两条进度条。拦截方对准目标充能蓝条，被拦截方对准**逃生向量（Escape Vector）**充能蓝条；跟不上则红条涨
- **逃过**：被拦截方蓝条先满 → 拦截方被强制弹出超巡航（吃热量损伤 + 长 FSD 冷却），被拦截方留在超巡航
- **被拖下来**：被拦截方被弹入普通空间，附带少量热量损伤 + 长 FSD 冷却
- **主动投降（Submit）**：油门归零立刻脱离拔河——**双方都不吃热量损伤，且冷却短得多**；打不过时的标准动作是投降 → 立刻锁定另一星系充能超空间（免疫对方 MLF）
- 拦截途中飞入恒星/行星禁区 → 双方一起紧急脱离
- 通过菜单退出并等 15 秒危险计时器是允许的合规退出；直接 Alt+F4 属于官方认定的利用漏洞

### 拦截者意图

| 拦截者 | 行为 |
|--------|------|
| 系统执法舰 | 只为扫描通缉状态与违禁品；扫描阳性即开火（见 [[security]]） |
| 赏金猎人 | 扫描赏金，阳性开火 |
| 海盗 | 索取货物：可能立即开火吓你抛弃货物 / 喊话限期抛货 / 先扫货再勒索；空载或只有 Limpet 时会放行 |

## Hyperdiction（泰坦拦截）

Thargoid 舰船在**超空间跳跃过程中**将人拖出 Witchspace 的拦截形态（Hyperdiction），多发生在 Maelstrom 泰坦周边星系的跳跃路径上；应对与奖励（Unique Materials / Glacial 之类）见 [[anti-xeno]]。Guardian HRP/MRP 是减少 Hyperdiction 损失的标准配装（见 [[guardian-technology]]）。

## 与其他系统的关系

- 舰船 MLF 与跳跃范围数据汇总见 [[ships]]；FSD 模块本身的规格与改造见 [[fsd-technology]]、[[modules-core]]
- 超巡航内的信号源、巡航操作与紧急脱离生存见 [[ship-operations]]
- 长距离跳跃路线、中子星航线与星系图过滤见 [[galaxy-map]]
- Fleet Carrier 跳跃是独立于玩家 FSD 的星系迁移动作（见 [[fleet-carriers]]）

## 版本历史

- 2014（本体 Beta 3 起）：超巡航、超空间跳跃与 FSD Interdictor 拦截实装
- Beyond 3.0 时代：Mass Lock 机制维持基础口径（MLF 只影响超巡）
- 2024（SCO 时代）：SCO FSD 实装，超巡航获得过充能力（见 [[fsd-technology]]）；泰坦战争带来 Hyperdiction（见 [[anti-xeno]]）

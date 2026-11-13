---
tags: [entity, mining, trade, bgs]
type: entity
---

# 采矿 (Mining)

## 概述

采矿是精英：危险中获取矿物和金属的核心活动，同时也是BGS贸易桶的重要组成部分。采矿分为两大流派：**激光采矿**（表面矿物）和**核心爆破采矿**（深层矿物）。采矿是一种稳定的信用币来源，也用于获取工程改造材料（原始类）。

BGS中，采矿活动属于贸易桶，可在当地产生影响力效应。参见 [[bgs-manipulation]]。

商品价格与矿物类型速查见 [[commodities]]（261 种标准商品）与 [[rare-commodities]]（143 种稀有商品），总览见 [[commodities-and-materials]]；`raw/commodities/_index.json` 收录全部 404 种商品。

## 采矿方式

### 激光采矿 (Laser Mining)
- **适用矿物**: 铂金(Platinum)、锇(Osmium)、溴榄石(Bromellite)、钐(Samarium)等
- **必需装备**: 采矿激光(Mining Laser)、精炼厂(Refinery)、收集无人机(Collector Limpet)
- **最佳地点**: 铂金重叠热点(Platinum Hotspot Overlap)
- **效率**: 约5000万Cr/小时（Python 配置；Type-11 Prospector 可进一步提高）

### 核心爆破采矿 (Core Mining)
- **适用矿物**: 虚空蛋白石(Void Opals)、低温钻石(LTDs)、铝榴石(Alexandrite)等
- **必需装备**: 脉冲波分析仪(Pulse Wave Analyser)、地震炸药(Seismic Charge Launcher)、磨料爆破器(Abrasion Blaster)
- **流程**:
  1. 使用脉冲波分析仪扫描小行星带 → 寻找发亮目标
  2. 探测无人机附着小行星 → 确认核心裂隙
  3. 在裂隙中放置地震炸药 → 引爆
  4. 用磨料爆破器收集裸露的矿物碎片
- **最佳飞船**: **Type-11 Prospector**（激光/核心/次表层不换装，机动性足以穿梭碎块堆）；预算有限或偏好小型船时用 Python

### 托瓦尔型改造采矿激光 (Torval Modified Mining Laser)
- 无需工程改造即可使用的强力采矿激光
- 能耗更低、射程更长
- 解锁方式: 在EGM 559星系与Torval Mining Ltd派系达成同盟 → 获取LTT 198许可 → 收集材料 → 在Zetian's Recall巨型飞船的Human Tech Broker兑换

## 采矿船推荐

> 当前版本的默认答案是 **Type-11 Prospector**。它是唯一为采矿专门设计的飞船，专属武器与无人机控制器通常让它的吨/小时效率高于通用船。需要大型船时选 **Anaconda Mk II**——它是唯一能装 Mining Volley Repeater 的大型船，750 t 货舱 + C8 配电 + SCO 优化；Cutter / Panther Clipper Mk II 仅在特定货量需求下考虑。

### Type-11 Prospector（首选）

| 项目 | 数据 |
|:---|:---|
| 价格 / 停机坪 | 67,861,850 Cr（含默认配置）/ **中型** |
| 采矿硬点 | 1×C3 + 2×C2 + 1×C1；另有 1×C2、3×C1 普通硬点 |
| 配电 | **C7**——同级最大，采矿激光可长时间连续输出 |
| 可选内部 | 12 个（6/6/6/5/5/5/5/4/3/2/1/1），含 1 个 C5 专用无人机控制器槽、1 个 C5 舰载机库槽 |
| 最大货舱 | 288 t（默认 64 t） |
| 其他 | SCO 优化、4 个功能挂载、3 人船员 |

**专属优势**：

- **Mining Volley Repeater**（C3 大型采矿硬点；Anaconda Mk II 也可装）：发射激光弹丸，提高碎片数量与高密度碎片概率；单靠它就能高效采完一颗小行星，不需要再堆普通采矿激光。
- **Mk II Mining Multi-Limpet Controller（5A）**：14 架无人机，采集/勘探二合一，一台顶多台普通控制器，省下槽位给货架。
- 12 个可选内部 + C7 配电 + 中型停机坪：容量、持续输出与出售点选择三者兼顾，且不换装即可切换激光/核心/次表层采矿。
- 机动性足以钻进核心爆破后的碎块堆，不像传统大型矿船那样笨重。

**注意**：

- 货舱上限约 288 t，单趟货量不如 Anaconda Mk II（750 t）/ Cutter / Panther Clipper Mk II；大型船减少回站次数，长时段批量刷同一种矿时仍有价值。
- Odyssey 玩家可用信用币购买；非 Odyssey 玩家需用 ARX 解锁。

### Anaconda Mk II（大型首选）

| 项目 | 数据 |
|:---|:---|
| 价格 / 停机坪 | 384,958,850 Cr（含默认配置）/ 大型（需 Odyssey） |
| 采矿硬点 | 1×C4 + 4×C3 + 2×C1（均可装采矿工具；Volley Repeater 用 C4/C3） |
| 配电 | **C8**——可同时驱动多门采矿激光 |
| 可选内部 | 12 个（8/7/7/6/5/5/5/4/4/3/2/1），含 1 个 C6 专用货舱 |
| 最大货舱 | **750 t**（默认 208 t） |
| 其他 | SCO 优化、8 个功能挂载、4 人船员、可载舰载机 |

- 与 T11 同样能装 **Mining Volley Repeater**，但货舱约为 T11 的 2.6 倍，适合长时间单点开采、减少回站。
- 没有 T11 的 5A Mk II 采矿多用途无人机控制器（14 架），需用多台 3C 采矿多用途控制器（每台 4 架）补足。
- 船体大、转向慢，Haz RES 中不如中型船灵活；纯核心爆破仍优先 T11 / Python。

### 按需求选择

| 飞船 | 定位 | 说明 |
|:---|:---|:---|
| **Type-11 Prospector** | **默认首选 / 全能** | 吨/小时通常最高；专属采矿模块；中型停机坪 |
| **Anaconda Mk II** | **大型首选** | 750 t 货舱、C8 配电、同样能装 Mining Volley Repeater；需 Odyssey |
| Imperial Cutter | 传统大型激光 | 4 门采矿激光 + 512 t 货舱，需帝国军衔；无 Volley Repeater |
| Panther Clipper Mk II | 最大货舱 | 1,238 t 货舱，回站次数最少；无 Volley Repeater，转向笨重 |
| Anaconda（旧型） | 武装激光 / Haz RES | 跳跃好、无需军衔，可带武器自卫 |
| Python | 预算 / 纯核心 | 中型、灵活、便宜；核心爆破穿梭碎片方便 |
| Type-8 | 核心爆破 | SCO 优化、灵活；C4 配电弱，不适合激光 |
| Krait Mk II | 激光替代 | 与 Python 同级的中型平台 |
| Asp Explorer | 入门 | 最低推荐采矿船，激光/核心均可 |
| Type-9 | 预算大型 | 货舱大但慢、怕海盗 |
| Type-10 | 重装防御 | 可在 Haz RES 长时间生存边打边挖 |

> 配置模板见 [[source-ed-bgs-guide]] 的采矿船配置表。Corsair 等中型新船在 Type-11 面前已无效率优势。

## 采矿与BGS

- 采矿出售矿物属于**贸易桶** → 可提升控制派系影响力
- 团队采矿任务(50M Cr)是极高效的影响力与信用币双收手段
- 在扩张状态的星系中，团队采矿任务刷新频率高
- 铂金开采出售配合经济繁荣状态效果翻倍
- 将采矿获得的锇/溴榄石等任务矿物储存到航母，用于后续补交任务

### 在BGS-殖民中的应用
- 精炼厂星系的采矿产出（钢、钛、铝等建材）极大便利殖民建设
- 建设新一批星系时，**最先建设精炼厂星系**
- 本地精炼厂大幅减少殖民建材的运输距离

## 资源点类型

| 类型 | 海盗 | 产出 | 安保 | 说明 |
|:---|:---|:---|:---|:---|
| 常规小行星带 | 低 | 低 | 低 | 适合练习 |
| Low RES | 低 | 正常 | 有 | 新手推荐 |
| Medium RES | 中 | 略高 | 有 | 有安保巡逻 |
| High RES | 高 | 高 | 有 | 产出更好 |
| **Haz RES** | 极高 | 很高 | **无** | 无安保——20km内产出翻倍。出港后让海盗扫描你（空仓=安全）再开始采矿 |
| **热点重叠区** | 不定 | **最高** | 不定 | 2-3个 Platinum 热点重叠=最佳收益 |

### 激光采矿最佳地点

使用 DSS（详细表面扫描仪）扫描行星环寻找 **Platinum 热点**。推荐重叠 2-3 个 Platinum 热点。

| 星系 | 位置 | 特点 |
|------|------|------|
| **Omicron Capricorni B** | B1 Ring A | 稳定推荐 (~130ly from Sol) |
| **Algol** | Metallic ring | 壮丽景观 |
| **Macua** | Metallic ring + Haz RES | RES 20km 内碎片产出翻倍 |
| **LHS 3388** | Haz RES/hotspot 组合 | 同上 |

> 出售: 用 **Inara.cz** 找购买 Platinum 250k-300k+ Cr/吨的空间站。不要一次供应超过站需求量的 10%（避免价格暴跌）。**Osmium** 常在 Platinum 旁边一起挖到——保留供给派系任务（~360k Cr/吨）。**Gold/Silver/Palladium/Painite** 同样有价值。

### Mapped Mining（映射采矿）

最高效率——提前记忆高产小行星的精确位置形成开采序列，跳过找矿探测时间。检查社区 YouTube 获取 Haz RES/hotspot 重叠区的当前映射路线。

## 相关页面

- [[ships]] — 飞船全属性表与采矿船摘要
- [[modules]] — 采矿激光、勘探/收集无人机控制器与精炼机数值
- [[bgs-manipulation]] — 采矿在BGS贸易桶中的作用
- [[economy-types]] — 提取/精炼/工业经济链
- [[trade-optimization]] — 矿物贸易与运输
- [[colonization-planning]] — 精炼厂选址（含建材自给策略）
- [[engineering]] — 采矿获取工程材料
- [[source-ed-steam-beginner-guide]] — 原始资料来源

## 来源

- [[source-ed-steam-beginner-guide]] — Steam 新手教学 2026 版（第53-55章）
- [[source-ed-bgs-guide]] — BGS 指南（采矿船配置、采矿与贸易桶）

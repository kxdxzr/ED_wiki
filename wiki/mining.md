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
- **效率**: 约5000万Cr/小时（Python配置）

### 核心爆破采矿 (Core Mining)
- **适用矿物**: 虚空蛋白石(Void Opals)、低温钻石(LTDs)、铝榴石(Alexandrite)等
- **必需装备**: 脉冲波分析仪(Pulse Wave Analyser)、地震炸药(Seismic Charge Launcher)、磨料爆破器(Abrasion Blaster)
- **流程**:
  1. 使用脉冲波分析仪扫描小行星带 → 寻找发亮目标
  2. 探测无人机附着小行星 → 确认核心裂隙
  3. 在裂隙中放置地震炸药 → 引爆
  4. 用磨料爆破器收集裸露的矿物碎片
- **最佳飞船**: Python（灵活穿梭于炸碎的小行星碎片间）

### 托瓦尔型改造采矿激光 (Torval Modified Mining Laser)
- 无需工程改造即可使用的强力采矿激光
- 能耗更低、射程更长
- 解锁方式: 在EGM 559星系与Torval Mining Ltd派系达成同盟 → 获取LTT 198许可 → 收集材料 → 在Zetian's Recall巨型飞船的Human Tech Broker兑换

## 采矿船配置

| 飞船 | 角色 | 优势 |
|:---|:---|:---|
| Python | 全能矿工/核心采矿 | 灵活、中型停机坪、均衡 |
| Type 8 | 激光矿工 | 可装备托瓦尔型采矿激光 |
| Cutter | 大容量激光矿工 | 最快的大宗激光采矿船 |
| Anaconda | 危险资源点矿工 | 可武装采矿 |
| Type 10 | 重装防御矿工 | 可在危险资源点生存 |

> 详细配置链接参见 [[source-ed-bgs-guide]] 的采矿船配置表。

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

### 采矿船详细推荐

| 飞船 | 用途 | 关键特性 |
|------|------|---------|
| **Asp Explorer** | 入门 | 最低推荐采矿船——核心+激光均可，Solid starting point |
| **Python** | 全能 | 中型停机坪→更多出售选择。200t+货舱+4-6台无人机。核心+激光一体 |
| **Type-8** | 核心爆破 | SCO优化。极灵活——小行星区穿梭流畅。可装配大型 Universal Limpet Controller。**不适合激光**（配电弱） |
| **Krait Mk II** | 激光 | Python 的可靠替代——中型停机坪 |
| **Corsair** | 两者 | SCO优化。Gutamaya 中型多功能——激光和核心皆可 |
| **Anaconda** | 激光 | 跳跃距离更好、无需军衔、比 Cutter 灵活 |
| **Imperial Cutter** | **激光之王** | **4×Size2 采矿激光 + 12-13台无人机 + 512t货舱**——无其他船可比。工程配电可无限连续发射激光。可坦克或超越海盗。需帝国军衔 |
| **Type-9** | 激光(预算) | 大容量，慢，怕海盗。Cutter 的预算替代 |
| **Type-11 Prospector** | 专属采矿 | 独特采矿产出模块。中型停机坪。SLF舱可用 |

## 相关页面

- [[ships]] — 采矿船配置推荐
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

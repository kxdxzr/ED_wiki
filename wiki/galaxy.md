---
tags: [entity, galaxy, navigation, lore, regions]
type: entity
---

# 银河系与著名星系 (The Galaxy)

## 概述

Elite Dangerous 的银河系是**1:1 比例的银河系模型**，包含约 **4000 亿个恒星系**。玩家不需要走遍全部——人类文明、任务、贸易与冲突几乎都集中在几个明确的区域里。

- 坐标系以 **Sol 为原点 (0, 0, 0)**，单位是光年（ly）。
- 3304 年 12 月，Universal Cartographics 把银河划分为 **42 个 Galactic Regions**，用于导航、探索与 Codex 归档。
- 对人类最重要的两个区域是 **Inner Orion Spur**（Sol 与 Bubble 所在）和 **Inner Scutum-Centaurus Arm**（Colonia 所在）。

> 本页讲“银河里有什么、哪些星系值得知道”；星系图操作与路线规划见 [[galaxy-map]]。

## 银河结构

### 银心

| 项目 | 内容 |
|------|------|
| 区域 | Galactic Centre |
| 代表天体 | **Sagittarius A\***（Sgr A\*），银河系中心超大质量黑洞 |
| 距 Sol | 25,899.99 ly |
| 附近站点 | **Explorer's Anchorage**（Stuemeae FG-Y d7561，距 Sgr A\* 仅 3.66 ly） |

Sgr A\* 是探索者的“成年礼”：3300 年 12 月 1 日由 CMDR Zulu Romeo 首次抵达并扫描。Explorer's Anchorage 是距 Sol 最远的大型站点，也是前往 Beagle Point 途中最重要的补给点。

### 主要区域

| 区域 | 说明 |
|------|------|
| **Inner Orion Spur** | 人类核心区。Sol、Bubble、旧世界、Pleiades 都在这里 |
| **Inner Scutum-Centaurus Arm** | Colonia 所在，距 Bubble 约 22,000 ly |
| **Galactic Centre** | 银心，Sgr A\* 所在地 |
| **The Abyss** | 银河边缘的稀疏区域，Beagle Point 位于此处 |
| Norma Arm / Perseus Arm / Outer Arm 等 | 更远的旋臂，主要是深度探索区域 |

### 人类空间：Bubble

**Core Systems**（通称 **The Bubble**，中文社区也叫**核心区 / 泡泡 / 文明区**）是以 Sol 为中心、半径约 **200 光年**的椭球区域：

- 体积约 **1,380 万立方光年**
- 超过 **20,000 个有人星系**
- 超过 **470,000 个空间站、前哨站、小行星基地、地表港与定居点**
- 联邦、帝国、联盟与各势力在此通过 Powerplay 争夺影响力

Bubble 之外的人类聚居点很少，主要是星云中的几十个孤立小行星基地，以及两个大型飞地：**Colonia** 和 **Pleiades**。

### 文明区内的近距离星系对

Bubble 内**确实存在**间距小于 **1 ly** 的星系对。用 EDSM 以 Sol 为中心、半径 50 ly 的球查询取坐标并计算最近邻（2026-11-29），再用 Spansh 逐对核对坐标，得到以下例子：

| 星系 A | 星系 B | 直线距离 (ly) | Spansh 核对 |
|--------|--------|---------------|-------------|
| Benoit | Zeta Doradus | **0.0884** | ✅ |
| IL Aquarii | Ross 780 | 0.2296 | ✅ |
| 26 Draconis | LFT 1361 | 0.3278 | — |
| FK Aquarii | GL 867 B | 0.3617 | — |
| Luyten 143-23 | Luyten 145-141 | 0.4050 | ✅ |
| Wolf 635 | Wolf 636 | 0.4646 | ✅ |
| Core Sys Sector VD-T a3-0 | Core Sys Sector VD-T a3-1 | 0.6019 | — |
| Corbin | LFT 6 | 0.6219 | — |
| LFT 424 | V538 Aurigae | 0.6600 | — |
| Anlave | Lorana | 0.7030 | ✅ |
| Eta Leporis | Tascheter Sector GW-W c1-19 | 0.7591 | — |
| QY Aurigae | Ross 986 | 0.7667 | — |

最小的一对是 **Benoit ↔ Zeta Doradus，约 0.088 ly**。

> ⚠️ EDSM 球查询中少数星系返回 `(0,0,0)` 坐标、与 Sol 重合（如 `Byae Phlue BW-T d4-2`、`Somewhere Else`），这是**坐标缺失/未确认**造成的假象，不是真的 0 ly——Spansh 核对显示前者实际距 Sol 约 29,474 ly，后者查无坐标。分析时必须剔除这类记录。距离按星系坐标的直线距离计算，**不是跃迁距离或飞行时间**，也不代表两者一定可直接互跳。

> 来源：EDSM `/api-v1/sphere-systems`（Sol 中心 50 ly、`showCoordinates=1`）与 Spansh `/api/systems/search` 逐对坐标核对，查询于 2026-11-29。

### 文明区内的中子星星系

Bubble（距 Sol **200 ly** 内）**有中子星**，但不多。用 Spansh `/api/systems/search` 按天体子类 `Neutron Star` 过滤、按距 Sol 距离升序排列（2026-11-29），得到以下 5 个：

| 星系 | 距 Sol (ly) | 主星 | 中子星天体 | 人口 | 坐标 (x, y, z) |
|------|-------------|------|------------|------|----------------|
| **18 Camelopardalis** | 139.29 | F (White) | 18 Camelopardalis C | 0 | (-57.94, 31.97, -122.56) |
| **Jackson's Lighthouse** | 174.01 | **中子星** | 本体即中子星 | 0 | (157, -27, -70) |
| **Beta Sculptoris** | 174.05 | B (Blue-White) | Beta Sculptoris B | 14,182,335 | (4.88, -164.53, 56.56) |
| **Rukbat** | 181.80 | B (Blue-White) | Rukbat B | 66,618,937 | (5.75, -73.06, 166.38) |
| **Lalande 25224** | 195.65 | F (White) | PSR J2144-3933 | 66,020,343 | (22.28, 183.31, 64.66) |

- **Jackson's Lighthouse** 是其中唯一以中子星为**主星**的星系，也是著名的中子星观光点；喷流锥超充操作见 [[galaxy-map]] 与 [[fsd-technology]]。
- 人口为 Spansh 记录值；18 Camelopardalis 与 Jackson's Lighthouse 为 0。
- 五者坐标已用 EDSM `/api-v1/system?showCoordinates=1` 独立核对，与 Spansh 一致。
- 这是 Spansh 索引内距 Sol 200 ly 的全部命中，**可能不完整**；中子星在银河中约占 4%（社区样本统计，见 [[celestial-bodies]]），但文明区核心内已确认的只有这几处。第 6 近的 `c2 Centauri` 已在 214 ly、超出 Bubble 边界。

> 来源：Spansh `/api/systems/search`（filter `bodies[].subtype = Neutron Star`，按 `distance` 升序）与 EDSM 坐标核对，查询于 2026-11-29。距离与人口均为第三方索引值，非实时游戏数据。

### 旧世界（Old Worlds）

旧世界是 25 世纪初（约 2412–2422 年）最早殖民的一批星系，靠氢燃料生产起家，后来成为 **Galactic Cooperative（GalCop）** 的核心。GalCop 于 3174 年崩溃后，旧世界衰落，但为 3230 年**联盟**的崛起铺了路。

- 代表星系：**Lave**（GalCop 前首都）、**Diso**、**Leesti**、**Zaonce**、**Reorte**、**Tionisla**
- 今天旧世界名义上是联盟的历史核心，但不少星系已独立或加入联邦
- 常见特产：Lavian Brandy（Lave）、Leestian Evil Juice 与 Azure Milk（Leesti）

## 著名星系

| 星系 | 位置 | 为什么著名 | 进入条件 |
|------|------|------|------|
| **Sol** | Bubble 中心 (0,0,0) | 人类起源地、**联邦首都**；Mars 的 Olympus Village 是政治与金融中心；Earth 是旅游圣地 | 联邦海军军衔 **Petty Officer** 许可 |
| **Achenar** | Core Systems | **帝国首都**；Capitol 有皇宫与元老院 | 帝国海军军衔 **Squire** 许可 |
| **Alioth** | Core Systems | **联盟首都**；Turner's World 的 Garden City 是联盟议会所在地；Lakon Spaceways 总部在此，全系飞船 5% 折扣 | 与 Alioth Independents 结盟后接邀请任务 |
| **Shinrarta Dezhra** | Core Systems | **Pilots Federation 总部**；Jameson Memorial 出售全部飞船与模块并打 9 折；The Dark Wheel 在此活动 | **Founders World Permit**：任一领域达到 Elite（见 [[ranks]]） |
| **Lave** | Old Worlds | 旧世界代表、前 GalCop 首都、Lavian Brandy 产地；独立星系中人口最多 | 无 |
| **Leesti** | Old Worlds | George Lucas 站；Leestian Evil Juice、Azure Milk | 无 |
| **Maia** | Pleiades，距 Sol 384 ly | Obsidian Orbital；反 Thargoid 前线；Palin 教授原驻地（3305 年遭袭后迁往 Arque） | 无 |
| **Merope** | Pleiades | 3302 年发现**第一个 Thargoid Barnacle**（Merope 5 c），Thargoid 回归的起点 | 无 |
| **HIP 22460** | Pleiades 附近 | 3308 年 **Proteus Wave 失败**地；第二次 Thargoid 战争中最危险的空域之一 | 默认持有许可 |
| **Colonia** | Inner Scutum-Centaurus Arm，距 Sol 约 22,000 ly | 第二个大型人类聚居地；Jaques Station 因误跳在此搁浅后建立。**Colonia 是专有地名**（可指星系、星云或整个区域），**不是**英文 colonization（殖民）的缩写或同义词；殖民机制见 [[colonization]] | 无 |
| **Sagittarius A\*** | Galactic Centre，距 Sol 25,900 ly | 银河中心超大质量黑洞；探索里程碑 | 无 |
| **Beagle Point** | The Abyss，距 Sol 65,279 ly | 最著名的远航终点之一；单跳至少 **34 ly** 才能抵达 | 无 |
| **HIP 58832**（银河之巅） | Inner Orion Spur，距 Sol **5,436 ly**，银道面上方 **5,319 ly** | 玩家爱称“银河之巅”，银河盘面上方最高的人类据点；**Rackham's Peak** 旅游前哨站（3306 年 12 月建成）可停靠、补给、卖探索数据；站外可俯瞰银河盘面 | 无许可；但周边约 **390 ly** 内无其他恒星系，常规飞船单跳无法抵达，需搭乘航母（例如经 **HD 102000** 中转）；Outpost 仅有中小型停机坪 |
| **Hutton Orbital** | Alpha Centauri | 距跃入点 **0.22 ly**（约 1.5 小时全速超巡航）；Centauri Mega Gin、The Hutton Mug | 无 |
| **Deciat** | Bubble | 工程师 **Felicity Farseer** 的工坊所在地，最常被访问的工程星系 | 无 |
| **Dav's Hope** | Hyades Sector DR-V c2-23 A 5 | 废弃矿业定居点，**制造材料**打捞圣地 | 无 |

> 许可星系（Sol、Achenar、Alioth、Shinrarta Dezhra 等）在未取得许可前无法跃迁进入；具体等级、军衔与许可条件见 [[permits]]、[[factions]]、[[engineering]]。

### 自然地标

除人类据点外，银河里还有一批以天体本身闻名的打卡点。它们大多没有站点，出发前要备足燃料与维修。

| 地标 | 位置 | 看点 | 备注 |
|------|------|------|------|
| **Mitterand Hollow**（Epsilon Indi） | 距 Sol **11.8 ly**，距跃入点约 **260 ls** | 绕类地行星 **New Africa** 公转的卫星，轨道周期仅约 **86 秒**；能肉眼看到它飞驰而过，是著名的“追月”与着陆挑战 | Bubble 内，无许可；着陆要预判轨道 |
| **Betelgeuse** | 距 Sol 约 **498 ly** | 半径约 **640 倍太阳半径**的红超巨星，猎户座方向的醒目地标 | 无站点；燃料勺注意热控 |
| **VY Canis Majoris** | 距 Sol 约 **1,832 ly** | 半径约 **1,420 倍太阳半径**的红超巨星，游戏内已知最大的恒星之一 | 无站点；恒星体积大，燃料勺时留出安全距离 |
| **Collection of Wonders**（Skaude AA-A h294） | Inner Scutum-Centaurus Arm，距 Sol 约 **11,569 ly** | 一个系统里集齐双黑洞、带环红矮星、带环白矮星、带环中子星与多颗带环气态巨行星，被称为“奇观合集” | 位于 Sol–Colonia 走廊附近，常有航母经过；无站点，适合长航拍照 |
| **Great Annihilator** | Empyrean Straits，距 Sol 约 **23,000 ly** | 双黑洞系统（A、B 均为黑洞），前往银心途中的经典打卡点 | 无站点；注意引力透镜效应与燃料规划 |

> 银河之巅（HIP 58832）虽已建有 **Rackham's Peak**，但常规飞船仍无法自行跃迁抵达，详见上方“著名星系”表。

## 著名星云

| 星云 | 距 Sol | 看点 |
|------|------|------|
| **Pleiades Nebula**（昴星团） | 384 ly | Maia、Merope；Thargoid 活动核心区；Obsidian Orbital |
| **Coalsack Nebula**（煤袋星云） | 约 500 ly | 3111 年 Azimuth 首次接触 Thargoid 的地点；3306 年联盟在此扩张 |
| **Witch Head Nebula**（女巫头星云，IC 2118） | 约 890 ly | 3305 年 Aegis 建立飞地，开采 Meta-Alloy；Thargoid 争夺激烈 |

## 探索基础

- **发现与测绘**：扫描天体后回站卖给 Universal Cartographics；首次发现（First Discovered）与首次测绘（First Mapped）有额外署名与奖励。
- **Codex**：记录发现、星区、生物与工程条目，也是查看银河区域划分的入口。
- **跳跃范围**：远航前优先解决 FSD 工程与 Guardian FSD Booster，见 [[fsd-technology]]、[[engineering]]。
- **补给**：Bubble 外站点稀少，燃料管理与自救见 [[ship-operations]]；长距离移动可用 [[fleet-carriers]]。
- **殖民**：3310 年后玩家可在 Bubble 外建立新定居点，见 [[colonization]]。

## 数据说明

- Bubble 半径、人口与站点数量、各星系首都/许可/距离来自 Fandom ED Wiki 对应条目（Core Systems、Sol、Achenar、Alioth、Shinrarta Dezhra、Colonia、Beagle Point、Sagittarius A\*、Pleiades Nebula、Coalsack Nebula、Witch Head Nebula、Hutton Orbital、Dav's Hope、Deciat，抓取于 2026-11-10）。
- 地标坐标、距 Sol 距离、天体类型、恒星半径与 Mitterand Hollow 轨道周期来自 Spansh / EDSM API（查询于 2026-11-15）；Rackham's Peak 的建成时间、站点类型与服务来自 EDSM / Fandom / GEC，站点数据更新于 2026-11-13。
- “银河之巅”距最近恒星系约 390 ly、需航母抵达的说法来自玩家社区报道（游研社 2025-02-02），不是 API 实测；Rackham's Peak 为距银道面最远的空间站。
- 游戏版本更新可能改变站点、许可与星系状态；以游戏内星系图与百科为准。

---
tags: [entity, galaxy, navigation, lore, regions]
type: entity
---

# 银河系与著名星系 (The Galaxy)

## 概述

Elite Dangerous 的银河系是**1:1 比例的银河系模型**，包含约 **4000 亿个恒星系**。玩家不需要走遍全部——人类文明、任务、贸易与冲突几乎都集中在几个明确的区域里。

- 坐标系以 **Sol 为原点 (0, 0, 0)**，单位是光年（ly）。
- 3304 年 12 月，寰宇制图（Universal Cartographics） 把银河划分为 **42 个 Galactic Regions**，用于导航、探索与 Codex 归档。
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

> 上述 200 ly 是传统资料口径。随殖民扩张，中文社区口语中的“文明区”已泛指更大范围；本页中子星清单采用**距 Sol 500 ly 且有人口**的操作口径（见下）。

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

> **口径**（用户 2026-11-29）：传统 Bubble 约 200 ly，但随殖民扩张，中文社区口语中的“文明区”已泛指更大范围。本清单按 **距 Sol ≤500 ly**，且满足“**本系有人口** 或 **最近有人星系 ≤15 ly**”（后者用于涵盖本身无人、但紧邻聚居区的星系，部分星系可能不可殖民）。数据来源为 Spansh 索引，非实时、可能不完整。

按 Spansh `/api/systems/search` 过滤 `bodies[].subtype = Neutron Star`、按距 Sol 距离升序（2026-11-29），500 ly 内共 76 个中子星天体，其中 **75 个落在上述口径的 66 个星系**：

| 星系 | 距 Sol (ly) | 主星 | 中子星天体 | 中子星距主星 (ls) | 距主星 (AU) | 本系人口 | 最近有人星系 (ly) |
|------|-------------|------|------------|-------------------|-------------|----------|-------------------|
| 18 Camelopardalis | 139.29 | F (White) Star | 18 Camelopardalis C | 90,134 | 15,606,295 | 0 | 5.70 |
| Jackson's Lighthouse | 174.01 | Neutron Star | Jackson's Lighthouse | 0 | 0 | 0 | 2.68 |
| Beta Sculptoris | 174.05 | B (Blue-White) Star | Beta Sculptoris B | 1,403 | 242,917 | 14,182,335 | —（本系有人） |
| Rukbat | 181.80 | B (Blue-White) Star | Rukbat B | 270,149 | 46,774,850 | 66,618,937 | —（本系有人） |
| Lalande 25224 | 195.65 | Neutron Star | PSR J2144-3933 | 0 | 0 | 66,020,343 | —（本系有人） |
| c2 Centauri | 214.26 | A (Blue-White) Star | c2 Centauri B | 100,571 | 17,413,253 | 398,805 | —（本系有人） |
| HIP 57814 | 233.96 | F (White) Star | HIP 57814 B | 17,719 | 3,068,036 | 409,151 | —（本系有人） |
| HIP 69328 | 245.04 | F (White) Star | HIP 69328 B | 4 | 771 | 198,811 | —（本系有人） |
| HIP 69328 | 245.04 | F (White) Star | HIP 69328 D | 184,309 | 31,912,109 | 198,811 | —（本系有人） |
| HIP 27933 | 267.35 | B (Blue-White) Star | HIP 27933 B | 21,774 | 3,770,106 | 1,998,161 | —（本系有人） |
| HR 490 | 274.81 | B (Blue-White) Star | HR 490 D | 83,651 | 14,483,724 | 199,170 | —（本系有人） |
| 31 Cassiopeiae | 276.90 | A (Blue-White) Star | 31 Cassiopeiae B | 19,302 | 3,341,980 | 220,411 | —（本系有人） |
| 98 k Tauri | 284.38 | A (Blue-White) Star | 98 k Tauri B | 17 | 2,988 | 68,535,891 | —（本系有人） |
| 13 Andromedae | 300.10 | B (Blue-White) Star | 13 Andromedae C | 10,305 | 1,784,190 | 60,282,570 | —（本系有人） |
| HIP 49623 | 305.09 | G (White-Yellow) Star | HIP 49623 B | 50,127 | 8,679,141 | 396,309 | —（本系有人） |
| Beta Hydrae | 309.74 | B (Blue-White) Star | Beta Hydrae C | 185,073 | 32,044,394 | 437,781 | —（本系有人） |
| Gorgonea Secunda | 309.76 | A (Blue-White) Star | Gorgonea Secunda C | 7,250 | 1,255,280 | 1,992,812 | —（本系有人） |
| 40 Upsilon-2 Hydrae | 313.61 | B (Blue-White) Star | 40 Upsilon-2 Hydrae C | 44,259 | 7,663,291 | 429,248,211 | —（本系有人） |
| 53 Sagittarii | 321.99 | A (Blue-White) Star | 53 Sagittarii C | 41,704 | 7,220,869 | 218,610 | —（本系有人） |
| HIP 109278 | 329.47 | B (Blue-White) Star | HIP 109278 C | 11,829 | 2,048,048 | 216,759 | —（本系有人） |
| Mu Lupi | 335.53 | B (Blue-White) Star | Mu Lupi B | 40,739 | 7,053,804 | 217,840 | —（本系有人） |
| Beta Muscae | 341.51 | B (Blue-White) Star | Beta Muscae C | 7,475 | 1,294,244 | 66,260,957 | —（本系有人） |
| Omega Carinae | 341.89 | B (Blue-White) Star | Omega Carinae B | 17 | 2,932 | 264,394,665 | —（本系有人） |
| Omega Carinae | 341.89 | B (Blue-White) Star | Omega Carinae C | 24,806 | 4,295,071 | 264,394,665 | —（本系有人） |
| HIP 41817 | 345.14 | B (Blue-White) Star | HIP 41817 B | 59 | 10,195 | 200,395 | —（本系有人） |
| i Eridani | 346.26 | B (Blue-White) Star | i Eridani B | 23,566 | 4,080,402 | 204,794 | —（本系有人） |
| HR 4832 | 353.75 | B (Blue-White) Star | HR 4832 B | 21,815 | 3,777,139 | 218,476 | —（本系有人） |
| HIP 3001 | 355.30 | G (White-Yellow) Star | HIP 3001 B | 813 | 140,789 | 201,548 | —（本系有人） |
| HIP 1924 | 359.24 | G (White-Yellow) Star | HIP 1924 B | 175,069 | 30,312,216 | 54,926,150 | —（本系有人） |
| 7 Camelopardalis B | 371.92 | B (Blue-White) Star | 7 Camelopardalis B B | 317,188 | 54,919,418 | 413,615 | —（本系有人） |
| 33 Tau-8 Eridani | 377.08 | B (Blue-White) Star | 33 Tau-8 Eridani B | 32,927 | 5,701,169 | 215,281 | —（本系有人） |
| HIP 105465 | 382.38 | G (White-Yellow) Star | HIP 105465 C | 109,372 | 18,937,244 | 2,426,813 | —（本系有人） |
| HIP 80462 | 385.05 | B (Blue-White) Star | HIP 80462 B | 89,336 | 15,468,057 | 198,019 | —（本系有人） |
| 28 n Herculis | 385.99 | B (Blue-White) Star | 28 n Herculis B | 127,309 | 22,042,955 | 151,171,897 | —（本系有人） |
| BD+56 477 | 386.70 | B (Blue-White) Star | BD+56 477 B | 113 | 19,634 | 237,184 | —（本系有人） |
| BD+56 477 | 386.70 | B (Blue-White) Star | BD+56 477 C | 420,028 | 72,725,525 | 237,184 | —（本系有人） |
| HIP 86547 | 387.82 | B (Blue-White super giant) Star | HIP 86547 C | 92 | 15,878 | 2,195,459 | —（本系有人） |
| HR 6520 | 390.12 | B (Blue-White) Star | HR 6520 B | 22,780 | 3,944,294 | 219,645 | —（本系有人） |
| HIP 108127 | 391.57 | B (Blue-White) Star | HIP 108127 B | 5,049 | 874,146 | 254,132,524 | —（本系有人） |
| HIP 110119 | 392.04 | B (Blue-White) Star | HIP 110119 B | 9,732 | 1,685,020 | 471,147 | —（本系有人） |
| 45 l Herculis | 393.41 | A (Blue-White) Star | 45 l Herculis B | 461,232 | 79,859,821 | 142,951,280 | —（本系有人） |
| Tarazed | 394.88 | K (Yellow-Orange giant) Star | Tarazed B | 34,003 | 5,887,420 | 211,685 | —（本系有人） |
| 17 v Eridani | 404.19 | B (Blue-White) Star | 17 v Eridani B | 35,330 | 6,117,251 | 180,868,293 | —（本系有人） |
| 30 Beta Sextantis | 404.64 | B (Blue-White) Star | 30 Beta Sextantis B | 14,921 | 2,583,504 | 1,982,954 | —（本系有人） |
| HIP 10277 | 406.69 | G (White-Yellow) Star | HIP 10277 B | 2,698 | 467,108 | 65,871,782 | —（本系有人） |
| HIP 21813 | 406.70 | B (Blue-White) Star | HIP 21813 C | 85,423 | 14,790,537 | 218,666 | —（本系有人） |
| PSR J1752-2806 | 407.49 | Neutron Star | PSR J1752-2806 | 0 | 0 | 2,187,480 | —（本系有人） |
| Theta Lupi | 414.42 | B (Blue-White) Star | Theta Lupi B | 77,840 | 13,477,523 | 197,719 | —（本系有人） |
| HIP 66220 | 418.12 | B (Blue-White) Star | HIP 66220 D | 310,620 | 53,782,175 | 217,955 | —（本系有人） |
| Gamma Lupi | 420.83 | B (Blue-White) Star | Gamma Lupi B | 163,953 | 28,387,615 | 591,022,584 | —（本系有人） |
| Upsilon-1 Centauri | 427.47 | B (Blue-White) Star | Upsilon-1 Centauri C | 12,092 | 2,093,608 | 194,698 | —（本系有人） |
| I Velorum | 429.16 | B (Blue-White) Star | I Velorum B | 4,028 | 697,497 | 215,365 | —（本系有人） |
| 69 Sigma Piscium | 433.76 | B (Blue-White) Star | 69 Sigma Piscium B | 241,845 | 41,874,239 | 201,491 | —（本系有人） |
| HIP 80063 | 437.78 | B (Blue-White) Star | HIP 80063 B | 14,299 | 2,475,860 | 2,009,402 | —（本系有人） |
| Nu Pavonis | 438.96 | B (Blue-White) Star | Nu Pavonis C | 11,919 | 2,063,710 | 431,598 | —（本系有人） |
| HIP 19478 | 441.97 | B (Blue-White) Star | HIP 19478 B | 18 | 3,112 | 198,850 | —（本系有人） |
| HIP 19478 | 441.97 | B (Blue-White) Star | HIP 19478 C | 8,256 | 1,429,558 | 198,850 | —（本系有人） |
| 3 Capricorni | 443.15 | B (Blue-White) Star | 3 Capricorni B | 16 | 2,836 | 205,020 | —（本系有人） |
| 3 Capricorni | 443.15 | B (Blue-White) Star | 3 Capricorni C | 10,226 | 1,770,625 | 205,020 | —（本系有人） |
| HIP 96115 | 449.89 | B (Blue-White) Star | HIP 96115 B | 5,546 | 960,178 | 198,238 | —（本系有人） |
| Chi Carinae | 454.90 | B (Blue-White) Star | Chi Carinae B | 3,005 | 520,261 | 2,450,055 | —（本系有人） |
| HIP 35804 | 462.64 | B (Blue-White) Star | HIP 35804 B | 608 | 105,281 | 4,195,963 | —（本系有人） |
| HIP 35804 | 462.64 | B (Blue-White) Star | HIP 35804 C | 2,718 | 470,595 | 4,195,963 | —（本系有人） |
| HR 7029 | 466.62 | B (Blue-White) Star | HR 7029 C | 31,101 | 5,384,955 | 212,881 | —（本系有人） |
| HIP 18768 | 467.97 | G (White-Yellow) Star | HIP 18768 B | 11,888 | 2,058,286 | 111,574,767 | —（本系有人） |
| HIP 39453 | 474.76 | B (Blue-White) Star | HIP 39453 B | 8,182 | 1,416,607 | 39,556 | —（本系有人） |
| 236 G. Carinae | 476.14 | B (Blue-White) Star | 236 G. Carinae B | 265,319 | 45,938,499 | 2,114,039 | —（本系有人） |
| Kappa Scorpii | 483.20 | B (Blue-White) Star | Kappa Scorpii B | 1,433 | 248,197 | 210,105 | —（本系有人） |
| 5 Kappa Draconis | 490.47 | B (Blue-White) Star | 5 Kappa Draconis B | 3,956 | 684,954 | 136,156,122 | —（本系有人） |
| Mu Mensae | 491.19 | B (Blue-White) Star | Mu Mensae B | 2,901 | 502,234 | 197,721 | —（本系有人） |
| Mu Mensae | 491.19 | B (Blue-White) Star | Mu Mensae C | 35,250 | 6,103,408 | 197,721 | —（本系有人） |
| Mu Mensae | 491.19 | B (Blue-White) Star | Mu Mensae D | 36,122 | 6,254,277 | 197,721 | —（本系有人） |
| Mu Mensae | 491.19 | B (Blue-White) Star | Mu Mensae E | 141,884 | 24,566,501 | 197,721 | —（本系有人） |
| 20 Tau Orionis | 494.19 | B (Blue-White) Star | 20 Tau Orionis B | 66,433 | 11,502,575 | 422,344 | —（本系有人） |
| 1 b Scorpii | 494.90 | B (Blue-White) Star | 1 b Scorpii B | 6,255 | 1,082,970 | 367,056 | —（本系有人） |

**说明**：

- **距主星距离**取自 Spansh 天体字段 `distance_to_arrival`（相对到达点/主星），单位**光秒 ls**；1 ls ≈ 173.14 AU。数值 **0** 表示该中子星本身就是主星（Lalande 25224、PSR J1752-2806、Jackson's Lighthouse）。
- 同一星系有多颗中子星时逐行列出（如 Mu Mensae 的 B/C/D/E）。Spansh 对本系已有人口的星系不返回 `nearest_populated_distance`，表中记“—（本系有人）”。
- **18 Camelopardalis**（139.29 ly，最近有人星系 5.70 ly）与 **Jackson's Lighthouse**（174.01 ly，最近 2.68 ly）本身人口为 0，但按“15 ly 内有有人口星系”纳入；后者是唯一以中子星为主星的近邻，也是著名观光点。
- 距离、人口与最近有人星系距离均为第三方索引值；前 5 近星系的坐标已用 EDSM `/api-v1/system?showCoordinates=1` 独立核对一致。超充操作见 [[galaxy-map]]、[[fsd-technology]]。

> 来源：Spansh `/api/systems/search`（filter `bodies[].subtype = Neutron Star`，按 `distance` 升序）与 EDSM 坐标核对，查询于 2026-11-29。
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
| **Shinrarta Dezhra** | Core Systems | **飞行员联合会（Pilots Federation）总部**；Jameson Memorial 出售全部飞船与模块并打 9 折；The Dark Wheel 在此活动 | **Founders World Permit**：任一领域达到 Elite（见 [[ranks]]） |
| **Lave** | Old Worlds | 旧世界代表、前 GalCop 首都、Lavian Brandy 产地；独立星系中人口最多 | 无 |
| **Leesti** | Old Worlds | George Lucas 站；Leestian Evil Juice、Azure Milk | 无 |
| **Maia** | Pleiades，距 Sol 384 ly | Obsidian Orbital；反 Thargoid 前线；Palin 教授原驻地（3305 年遭袭后迁往 Arque） | 无 |
| **Merope** | Pleiades | 3302 年发现**第一个 Thargoid Barnacle**（Merope 5 c），Thargoid 回归的起点 | 无 |
| **HIP 22460** | Pleiades 附近 | 3308 年 **Proteus Wave 失败**地，第二次 Thargoid 战争中最危险的空域之一（**3311-01-16 已由 AXI/XSF 清除，现为历史遗址**，见 [[alien-sites]]） | 默认持有许可 |
| **Colonia** | Inner Scutum-Centaurus Arm，距 Sol 约 22,000 ly | 第二个大型人类聚居地；Jaques Station 因误跳在此搁浅后建立。**Colonia 是专有地名**（可指星系、星云或整个区域），**不是**英文 colonization（殖民）的缩写或同义词；殖民机制见 [[colonization]] | 无 |
| **Sagittarius A\*** | Galactic Centre，距 Sol 25,900 ly | 银河中心超大质量黑洞；探索里程碑 | 无 |
| **Beagle Point** | The Abyss，距 Sol 65,279 ly | 最著名的远航终点之一；单跳至少 **34 ly** 才能抵达 | 无 |
| **HIP 58832**（银河之巅） | Inner Orion Spur，距 Sol **5,436 ly**，银道面上方 **5,319 ly** | 玩家爱称“银河之巅”，银河盘面上方最高的人类据点；**Rackham's Peak** 旅游前哨站（3306 年 12 月建成）可停靠、补给、卖探索数据；站外可俯瞰银河盘面 | 无许可；但周边约 **390 ly** 内无其他恒星系，常规飞船单跳无法抵达，需搭乘航母（例如经 **HD 102000** 中转）；Outpost 仅有中小型停机坪 |
| **Hutton Orbital** | Alpha Centauri | 距跃入点 **0.22 ly**（约 1.5 小时全速超巡）；Centauri Mega Gin、The Hutton Mug | 无 |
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

### 社区活动：Booze Cruise（酒水巡游）

> 来源：[PTN Booze Cruise 指南](https://pilotstradenetwork.com/guides/booze-cruise)（社区指南，需加入 PTN Discord 参与）、[官方 Galnet：Rackham's Peak Outpost Marks Galactic Zenith](https://www.elitedangerous.com/news/galnet/rackhams-peak-outpost-marks-galactic-zenith)、[Frontier 论坛讨论](https://forums.frontier.co.uk/threads/exploration-elite.563997)。社区/玩家活动，非 Frontier 官方固定日程。

**Booze Cruise（酒水巡游）** 是围绕银河之巅 **Rackham's Peak**（HIP 58832）的周期性社区贸易活动：当空间站所属派系 **Rackham Capital Investments** 宣布 **Public Holiday（公共假日）** 时，站点会以远高于银河均价的价格收购酒类，持续约 **48 小时**。这是 BGS 驱动的事件，**没有固定时间表**，由 **PTN（Pilots Trade Network）** 的 Sommelier 团队协调，通常每月一次左右（曾因 BGS 状态或假期中断）。活动本质是"押注"——假日不一定如期出现。

**价格与利润**（公共假日期间）：

| 项 | 数值 |
|----|------|
| 平时酒类收购价 | 约 **33,000 Cr/吨**（已是非典型高价） |
| 公共假日收购价 | **>270,000 Cr/吨**（PTN 指南按 256,000 Cr/吨算利润） |
| 280 t 货舱 Python 单趟利润 | 约 **+7,200 万 Cr**（280 × 256k） |
| 400 t 货舱 Type-8 单趟利润 | 约 **+1.02 亿 Cr**（400 × 256k） |
| 航母运 20,000 吨酒 | 总收益 **>55 亿 Cr** |
| 装满一台航母（22,000 t 酒 + 3,784 t 氚）的前期成本 | 约 **4.84 亿 Cr**（酒 2.2 亿 + 氚 2.66 亿）；酒航母运营者**收支平衡、不赚不亏**，靠社区回馈参与 |

**关键机制与限制**：
- **只有 Rackham's Peak**（N-0）收高价酒；站点**只有 M/S 停机坪、没有 L 坪**，所以运货船用 **Python（280 t）或 Type-8（384–400 t）**最合适，大型货船无法停靠站点（只能在航母间转运）。
- 站点离 Sol 约 5,000 ly、位于银道面上方，多数航段超出常规 FSD 航程，**只能靠舰队航母抵达**；航母上下单程约 6 小时（至少 12 小时跳跃、每跳间隔 ≥21 分钟）。
- **梯子航线（Ladder）**：从 Bubble 到 Rackham's Peak 依次经过 N-15 → … → N-0；常用节点 **N-0 HIP 58832（Peak）**、**N-1 HD 105341**（航母瓶颈）、**N-2 HD 104495**（集结）、**N-3 HIP 57784**（停车）、**N-8 HD 102000**。被卡在 N-1/N-2/N-3 时可申请 `@Hitchhiker` 角色等便车。
- **返回方式**：坐航母下去；或"手铐法"——在站点悬停着陆坪被击落 → 付 rebuy + 小额罚款 → 在 Col 285 Sector YG-Y b16-1（距 Sol 140 ly）重生；或攻击清白船只后自首（无 rebuy，在监狱船重生，但武器会在 Rackham's Peak 被卖掉）；或自毁不付 rebuy 换 Sidewinder（永久失去原船）。
- 站点只有 **1 个 M 停机坪且被 NPC 占用**，停靠需反复请求，最好在 Solo 模式交易。

> ⚠️ 本表为社区指南数据（PTN，2026 年口径），价格随 BGS 与游戏版本波动；活动是否发生、何时发生以 **PTN Discord** 与游戏内 BGS 状态为准。参与需加入 PTN Discord（`#booze-cruise-status` 看状态、`#booze-cruise-departures` 找便车）。详见 [[tools-and-resources]] 的 PTN 条目。

### 官方年度节日与活动

> 来源：[Frontier 万圣节活动公告（2022）](https://www.elitedangerous.com/en-US/news/elite-dangerous-halloween-event-2022)、[年末 Holiday Event（3309，社区记录）](https://www.reddit.com/r/EliteDangerous/comments/18iys79/3309_holiday_event_15th_dec_to_4th_jan_festive/)、[Holiday（Fandom ED Wiki 镜像，CC BY-SA）](https://elite.mistflux.co.uk/wiki/Holiday)。以下分"现实中的年度官方活动"与"世界观中的年度节日"两类；每年具体内容不同，以当年 Galnet / 官方公告为准。

**现实中的年度官方活动**（Frontier 举办，游戏内参与）：

| 活动 | 时间 | 形式 |
|------|------|------|
| **万圣节事件（Halloween Event）** | 每年 10 月 | 通过 Galnet 放线索、解谜揭露"Bubble 公民悲剧"剧情，解开可得 **4 件独特外观**；历年主题不同（2022 年 10 月 20 日起每周四给线索） |
| **年末假日活动（Holiday Event）** | 约 12 月中至次年 1 月初 | Frontier 年末直播、节日主题涂装、**Twitch Drops**、**免费 ARX** 倒计时、社区送礼任务（如 Sandra's Workshop 快递节日礼物）、慈善单曲等；具体内容每年变化 |

**世界观中的年度节日**（Galnet / 本地新闻固定条目，部分触发 CG 或商店活动）：

| 节日 | 日期 | 频率 | 庆祝范围 |
|------|------|------|----------|
| 新年（New Year's Day） | 1 月 1 日 | 每年 | 全银河 |
| 帝国日（Empire Day） | 1 月 2 日 | 每年 | 帝国 |
| 林肯诞辰 | 2 月 12 日 | 每年 | Sol（Abraham Lincoln 空间站） |
| 情人节（Valentine's Day） | 2 月 14 日 | 每年 | 全银河（曾触发慈善 CG） |
| Kumo 致敬日 | 7 月 2 日 | 每年 | Kumo Crew 领地（向海盗王 Archon Delaine 献礼） |
| Walden Day | 8 月 10 日 | 每年 | Lave（3265 年 Walden 遇刺后已不再庆祝） |
| Planetfall | 12 月 21 日 | 每年 | Eotienses（首个地表定居点周年） |
| 圣诞节（Christmas） | 12 月 25 日 | 每年 | 联邦、联盟及部分独立星系 |

> 另有一次性的大活动不在此列（如 Colonia 十周年、Distant Worlds 远征系列已见 [[player-groups]]、Galactic Summit 等）；它们不是"每年固定"的活动。

## 著名星云

| 星云 | 距 Sol | 看点 |
|------|------|------|
| **Pleiades Nebula**（昴星团） | 384 ly | Maia、Merope；Thargoid 活动核心区；Obsidian Orbital |
| **Coalsack Nebula**（煤袋星云） | 约 500 ly | 3111 年 Azimuth 首次接触 Thargoid 的地点；3306 年联盟在此扩张 |
| **Witch Head Nebula**（女巫头星云，IC 2118） | 约 890 ly | 3305 年 Aegis 建立飞地，开采 Meta-Alloy；Thargoid 争夺激烈 |

## 探索基础

- **发现与测绘**：扫描天体后回站卖给 寰宇制图；首次发现（First Discovered）与首次测绘（First Mapped）有额外署名与奖励。
- **Codex**：记录发现、星区、生物与工程条目，也是查看银河区域划分的入口。
- **跳跃范围**：远航前优先解决 FSD 工程与 守护者FSD增强器（Guardian FSD Booster），见 [[fsd-technology]]、[[engineering]]。
- **补给**：Bubble 外站点稀少，燃料管理与自救见 [[ship-operations]]；长距离移动可用 [[fleet-carriers]]。
- **殖民**：3310 年后玩家可在 Bubble 外建立新定居点，见 [[colonization]]。

## 数据说明

- Bubble 半径、人口与站点数量、各星系首都/许可/距离来自 Fandom ED Wiki 对应条目（Core Systems、Sol、Achenar、Alioth、Shinrarta Dezhra、Colonia、Beagle Point、Sagittarius A\*、Pleiades Nebula、Coalsack Nebula、Witch Head Nebula、Hutton Orbital、Dav's Hope、Deciat，抓取于 2026-11-10）。
- 地标坐标、距 Sol 距离、天体类型、恒星半径与 Mitterand Hollow 轨道周期来自 Spansh / EDSM API（查询于 2026-11-15）；Rackham's Peak 的建成时间、站点类型与服务来自 EDSM / Fandom / GEC，站点数据更新于 2026-11-13。
- “银河之巅”距最近恒星系约 390 ly、需航母抵达的说法来自玩家社区报道（游研社 2025-02-02），不是 API 实测；Rackham's Peak 为距银道面最远的空间站。
- 游戏版本更新可能改变站点、许可与星系状态；以游戏内星系图与百科为准。

---
tags: [entity, navigation, galaxy-map, exploration]
type: entity
---

# 星系图 (Galaxy Map)

## 概述

星系图是银河系导航的核心界面。图中的星系资料由 **寰宇制图（Universal Cartographics，UC）** 提供——玩家在空间站向 UC 出售探索数据后，对应星系的信息才会出现在星系图上。

将鼠标悬停在恒星上会弹出快捷菜单，可执行以下操作：

| 操作 | 说明 |
|------|------|
| **Select（选中）** | 将星系设为当前目标 |
| **Plot Route（规划路线）** | 从当前位置规划航线 |
| **View System Map（查看星系图）** | 打开该星系的 System Map |
| **Purchase Exploration Data（购买探索数据）** | 购买该星系的探索资料 |
| **Purchase Trade Data（购买贸易数据）** | 购买该星系的贸易资料 |

> 购买探索/贸易数据有距离限制：目标星系需在当前位置约 **20 光年**以内。

---

## 基础操作

| 操作 | 默认键鼠 |
|------|----------|
| 水平平移 | A / D / W / S |
| 垂直平移 | R / F（或按住鼠标右键上下移动） |
| 缩放 | Z / X（或滚轮） |
| 俯仰 | T / G（或按住鼠标左键上下移动） |
| 偏转 | Q / E（或按住鼠标左键左右移动） |
| 选中星系 | 鼠标左键 |
| 快捷菜单 | 鼠标悬停恒星 |

> 默认绑定可在游戏控制设置中修改；主机手柄布局不同。

---

## 五个标签页 (Tabs)

### Info（信息）

显示鼠标所指星系的情报：**恒星类型、效忠势力、经济类型、政府类型、人口、Gliese / HIPP / HD 编号**及星系描述。只有已获得（购买或自行扫描）该星系数据时才会显示完整内容。

### Navigation（导航）

- 搜索**星系、天体或空间站**；重复按确认键可在搜索结果间循环
- 对选中星系**规划路线**，下一跳目标会显示在飞船的 Navigation 面板中
- 在此设置 **Economical（经济）/ Fastest（最快）** 路线模式
- 可按**货舱质量 (cargo mass)** 规划——满载会缩短跳跃距离，路线需按实际载重计算

> 远距离路线计算可能需要数分钟，星系离当前位置越远越慢。

### View（视图）

- **Map mode**：按效忠势力、人口、经济类型等给星系着色。`Map View Configuration` 下拉菜单可选：**Allegiance、Commodity、Service、Civilisation、Government、Economy、State、Security、Star Class、Visited Stars、Cartographic Data、Trade Data、Trending Trade Route**。
- **Trade routes**：显示贸易路线，并按运输的商品类型着色。
- **Realistic mode**：写实银河视图；此模式不能使用筛选，需要筛选时切回 MAP。
- **Powerplay view**：选择势力后，可用 **Overview / Expansion / Control** 查看领空、扩张优先级与控制范围。
- **Colonisation view**：殖民视图，显示殖民地相关图标。

> **Apply Filter To Route** 只影响路线规划；不勾选时筛选仅改变显示。Commodity 模式还可只看大型停机坪、隐藏地面站、切换超巡距离。

### Bookmarks（书签）

保存星系、天体、空间站、地面港或巨型飞船；数量、命名与中队书签详见下文「书签」。

### Options（设置）

**Display Options / Options** 标签控制星图上的图标与标记显示，不影响路线和数据：

| 开关 | 作用 |
|------|------|
| Show navigation markers | 显示规划路线的下一跳 |
| Show previous jumps | 显示已经跳过的路径 |
| Show friend markers | 好友位置 |
| Show wing markers | 小队成员位置 |
| Show mission markers | 任务目标位置 |
| Show community goals | 社区任务位置 |
| Show Engineers | 工程师基地 |
| Show ship markers | 机库中飞船的位置 |
| Show grid | 显示银河平面网格 |
| Bookmarks | 个人书签 |
| Squadron Bookmarks | 中队书签 |
| Show damaged starports | 损坏的空间站 |
| Show repairing starports | 维修中的空间站 |

> 具体开关随版本增删；以游戏内 Display Options 为准。

> **Thargoid 标记**：第二次 Thargoid 战争期间，星图左侧另有 **Thargoid War** 叠加层，用于高亮受影响星系；Maelstrom / Titan 星系以**红黑色圆圈（圆锯状 Titan 图标）**标出（4.0.15.02 起由旧 Maelstrom 图标改为 Titan 图标）。战后这些标记主要用于定位前 Maelstrom 星系（Titan 墓地）；各墓地的八角刷新情况见 [[alien-sites]]。

---

## 路线规划 (Route Plotting)

### Economical vs Fastest

| 模式 | 跳跃方式 | 燃料 | 用途 |
|------|----------|------|------|
| **Fastest（最快）** | 每次使用**最大跳跃距离**——最少跳数 | 耗油更多/跳 | 长途旅行 + 油勺（**长途默认用这个**） |
| **Economical（经济）** | 最短跳——最多跳数 | 极度省油 | 燃料不足、密集探索、穿越非油勺恒星区 |

> 直观理解：Fastest = 少跳多耗油；Economical = 多跳少耗油。

> **推荐**：把默认的 **Economical** 改为 **Fastest**。游戏初始默认是经济航线，同样距离下跳数会明显增多；只要船上有油勺，Fastest 通常更省时间。Economical 只在燃料不足、穿越无可油勺星区或刻意密集探索时使用。
>
> 设置位置：星系图 → **Navigation** → 路线模式选 **Fastest**；设置一次后会沿用，之后规划路线默认按 Fastest 计算。

### KGBFOAM 恒星过滤器

只显示**可油勺恒星**（K-G-B-F-O-A-M），确保路线不断油：

1. 星系图 → **View** 标签页 → 选择 **"MAP"** 视图
2. **"Map View Configuration"**（旧版写作 "Show By Colour"）→ **"Star Class"**
3. **只勾选前七项**（O、B、A、F、G、K、M——即 KGBFOAM）
4. 勾选 **"Apply Filter To Route"**——路线只经过可油勺恒星

> 勾选后若路线仍经过非油勺星，回到 Route Settings 重新 **Plot Route**；同时开启 Jet Cone Boost 时偶尔需要先关闭再重算。

> 快速旅行 = Fastest + Jet Cone Boost + KGBFOAM + Non Sequence Stars；探索 = 关闭过滤器 + Economical。

### Jet Cone Boost（中子星跳跃）

在路线设置中勾选 **"Use Jet Cone Boost"**，路线规划器会自动加入中子星/白矮星超充：

- **中子星**：+300% 范围（约 ×4）。以浅角度飞入喷流锥 → 充能 → 跳出
- **白矮星**：+50%。射流有效距离短、需贴到引力圈很近，禁区/SOI 大、风险极高且 FSD 损伤更明显——大多数玩家排除
- 每次消耗 **约 1% FSD 耐久**——长途携带 AFMU 维修，并定期绕行主序星加油

> ⚠️ Odyssey 更新后即使有过滤器，路线偶尔仍会混入非油勺恒星。**虚线**段 = 燃料不足。

### FSD Boost（FSD 注射）

- 在 **Route Settings → FSD Boost** 滑块选择合成等级：**Basic +25% / Standard +50% / Premium +100%**，只作用于一次跳跃。
- 路线规划器会按该等级计算跃迁；适合跳距边缘、跨越难达星系或探索应急。
- FSD注入（FSD Injection）需要先在 Synthesis 中合成，且**不能与中子星/白矮星超充叠加**，规划时不要重复计算。

---

## 书签 (Bookmarks)

书签可保存**星系、天体、空间站、地面港或巨型飞船**的位置，便于快速导航。

| 项目 | 个人书签 | 中队书签 |
|------|----------|----------|
| 数量上限 | **200**（Odyssey Update 7 从 100 提升） | **100**（不占个人额度） |
| 图标颜色 | 橙色 | **绿色** |
| 设置者 | 本人 | 中队高级成员设置，全员可见 |
| 自定义名称 | ✅ 按字母排序 | ✅ |

- 书签会显示在星系图上；若书签指向星系内的具体地点，System Map 中该地点上方也会出现书签旗标
- **从书签规划路线**：直接选中书签 → Plot Route，可规划到空间站、天体、舰队航母甚至定居点
- 排序技巧：用数字前缀命名（`00 Macdonald Station`、`01 ...`）可把重要书签排在列表顶部；可收藏 (favorite) 让常用书签更醒目
- 使用超巡辅助（Supercruise Assist）时，只能在到达星系后通过 Navigation 面板激活——可在调整菜单时先手动朝向目标

### 任务路线

- 星系图左上角的**蓝色图标**可一键规划到所有当前有效任务的目标
- 也可在 **Transactions（交易）面板**选中任务 → 高亮右侧旋涡按钮 → 直接打开以任务目标星系为中心的星系图

---

## 数据购买与地图信息

- 星系图只显示已获得的数据；未探索星系的信息需要**自行扫描**或向 UC **购买**
- 购买探索/贸易数据要求目标在约 **20 光年**内
- 出售探索数据可提升 UC 对星系的记录完整度，也会更新星系图上的行星、恒星、贸易路线与空间站信息

---

## 相关页面

- [[ship-operations]] — 超空间跃迁、油勺、FSS/DSS 探索操作
- [[galaxy]] — 银河结构、Bubble/Colonia 与著名星系
- [[fsd-technology]] — FSD 跳跃距离与 SCO 过充
- [[tools-and-resources]] — Spansh 路线规划、Road to Riches
- [[squadrons]] — 中队书签与中队航母
- [[colonization]] — 殖民视图与殖民地选址
- [[powerplay]] — Powerplay 视图

## 来源

- Elite Dangerous Wiki (Fandom): Galaxy Map — https://elite-dangerous.fandom.com/wiki/Galaxy_Map
- Elite Dangerous Wiki (Fandom): Maps（中文，标签页、Map View Configuration 与 Options）— https://elite-dangerous.fandom.com/zh/wiki/Maps
- Elite Dangerous Wiki (Fandom): Squadrons（中队书签部分）— https://elite-dangerous.fandom.com/wiki/Squadrons

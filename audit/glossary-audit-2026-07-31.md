---
title: "术语表全量审核报告 (Glossary Audit)"
date: 2026-07-31
type: audit
scope: "raw/glossary-zh-en.md 全33章 ~515条术语"
status: "审核完成——按用户指示暂不执行术语表修改，修正文本/新增草案/修改意见全部记录于本报告"
---

# 术语表全量审核报告

## 一、概述

### 审核范围与方法

- **对象**: `raw/glossary-zh-en.md`（33 章、约 515 条术语、879 行）
- **方式**: 9 个并行审核 agent 分章逐条审核（A1–A9），全部只读
- **英文释义审核基准**: 以 Elite Dangerous 语境下英文名词的权威介绍为准，信源优先级：本地 raw 英文资料（EDSY 模块库 785 变体 / EDSY 52 艘飞船 JSON / 官方英文补丁说明 / 殖民手册 / BGS 指南 / game_lore / engineers-database / steam-guide）→ ED Fandom Wiki → 官方 elitedangerous.com → Inara → EDSY/Coriolis
- **判定**: ✅ 准确 / 🟡 部分不准确（细节错误或重要遗漏）/ 🔴 错误（核心描述错误）
- **中文释义**: 仅给修改意见，未改动原文
- ⚠️ 技术说明：多个 agent 报告 WebFetch 对 elite-dangerous.fandom.com 被网络策略拦截，外部核验改用 WebSearch 完成

### 统计汇总

| 章节组 | 审核数 | ✅ | 🟡 | 🔴 |
|--------|-------|-----|-----|-----|
| §1-3 游戏基础/BGS/星系状态 | 66 | 48 | 18 | 0 |
| §4-5 派系政府/殖民 | 44 | 37 | 7 | 0 |
| §6-8,12-13 经济/天体/核心模块/SLF/飞船 | 81 | 65 | 13 | 1 |
| §9-10 可选模块/功能模块 | 54 | 51 | 2 | 1 |
| §11,26 武器采矿/损伤 | 49 | 33 | 10 | 6 |
| §14-15,17-18 工程/奥德赛/治安/采矿 | 41 | 34 | 6 | 1 |
| §16,19 势力玩法/探索 | 56 | 42 | 11 | 3 |
| §20-23 航母/AX/FTL/守护者 | 46 | 37 | 8 | 1 |
| §24-25,27-33 军衔/工具/任务/信号源/空间站/制造商/材料/合成/飞行员 | 78 | 61 | 15 | 2 |
| **合计** | **515** | **408** | **90** | **15** |

**结论**: 整体准确率 ✅79%。🔴 15 处集中在：§16 PP 旧机制残留（3 处）、§11 重复条目（5 处）、材料交易比率、Jameson 站名、航母退役退款、Volcanism 分类、守护者混合动力装置、脉冲激光归属等。重复条目跨章节共 7 组、表内 5 处。

---

## 二、🔴 严重错误清单（15 项）

| # | 行号 | 术语 | 问题 | 修正要点 |
|---|------|------|------|---------|
| 1 | 300 | 守护者混合动力装置 | 三项性能对比方向全部颠倒（功率、重量、散热） | GPP 功率比同级 A 级高约 32%、质量重约 17%、散热更差；不可工程改造 |
| 2 | 422 | 能量鱼雷/Shock Cannon | 与行 398 完全重复，且中文名"能量鱼雷"与冲击炮不符 | 删除行 422 |
| 3 | 423 | 飞镖发射器 | 与行 397 重复（非 AX 武器，误置反异形节） | 删除行 423，全名并入行 397 |
| 4 | 424 | 酶化导弹 | 与行 399 重复；"Powerplay unlock"错误（应为人类科技代理商） | 删除行 424 |
| 5 | 430 | Pulse Disruptor | 势力归属错误：Yuri Grom → **Felicia Winters** | 修正归属 |
| 6 | 434 | 采矿长矛 | 与行 409 重复 | 删除行 434，Torval 归属并入行 409 |
| 7 | 435 | 采矿连发器 | 与行 410 重复 | 删除行 435 |
| 8 | 526 | 材料交易商 | "5:1"比率错误——正确：同级 1:1、向上 6:1/级、向下 1:3/级 | 修正比率（行 845 同错） |
| 9 | 566 | 指令资本 CC | **PP 2.0 已移除机制**（Command Capital 随 Ascendancy 废除） | 标注历史机制或改写 |
| 10 | 578 | 动乱 Turmoil | **PP 2.0 已移除**（CC 赤字链条废除） | 同上 |
| 11 | 579 | 叛乱 Revolt | **PP 2.0 已移除** | 同上 |
| 12 | 663 | 航母退役 | "已安装服务不退款"与官方相反——退役退还船体+全部服务费，扣除欠费；自愿退役另收 1.25 亿 | 修正退款描述 |
| 13 | 845 | 材料交易商（§31） | 同 526，"5低换1高"错误 | 修正比率 |
| 14 | 878 | Shinrarta Dezhra | 站名错误："Jameson Base"应为 **Jameson Memorial**（Founders World 轨道 Orbis 星港） | 修正站名（engineers-database.md 同错） |
| 15 | 251 | 火山活动 Volcanism | 分类错误：非地质兴趣点子类型；效果应为自动附加**工业+提取强链**（手册 634/636 行），非"+0.40 提取" | 修正分类与效果 |

---

## 三、分章审核详情

### §1-3 游戏基础 / BGS / 星系状态（A1，66 条：48✅ 18🟡）

**英文释义修正建议（🟡）**：

| 行号 | 术语 | 问题 | 修正后英文释义（要点） |
|------|------|------|------------------------|
| 39 | PMF | "as of Update 15 (2023)"时间不准；"permanently"未获官方证实 | New applications closed since March 2023 (announced in the Update 15 news post; existing applications were still processed). Status remains indefinitely suspended, not officially permanent |
| 52 | 状态桶 | "(Famine/Outbreak halved)"本地指南与外部均未提及 | 保留清零机制；Famine/Outbreak 减半细节标注 unverified |
| 54 | 撤退 | "连续多日低于阈值"不准确；关键日判定时机有误 | 触发需低于 2.5% 并维持过至少一次 Tick；关键日=活跃第 5 天末结算，最后一天活动不影响结果 |
| 60 | 敌对 | "&lt;0%"与行 61 不友好=负面声望矛盾 | 最低档（深度负值，分界未公开）；Unfriendly 才是首个负值档 |
| 64 | 友好 | "reduced service costs"未能核实 | 删去或标注 unverified |
| 73 | 探索影响池 | 英文列漏公式；"murder can offset"与指南矛盾（探索数据无法被任何负面行动直接抵消） | 补 formula: 0.5 × log₂(value/1,000,000)；改"无直接反制行动" |
| 82 | 控制利润率 | "&gt;10%"与本地指南"15–20%"不一致 | 改为 15–20% |
| 96/97 | 繁荣/衰退 | "Active 3–28d"上限错误——POST 3.3 时长表为 min 3、**无上限**（可无限延长） | 改 "3d minimum, extendable indefinitely" |
| 98 | 投资 | "可与冲突并行"未能核实且与 Remlok 优先级模型相悖 | 删去或标注 unverified；定性为"繁荣 2.0" |
| 110 | 安居乐业 | "mission rewards boosted"未能核实 | 改为已证实项（犯罪率降低、赏金券治安效果翻倍） |
| 111 | 内乱 | "combat actions doubled"未能核实 | 改为已证实项（海盗信号源增加、武器/毒品需求畸增） |
| 114 | 海盗袭击 | "low-security environments"与指南不符（繁荣高贸易期） | 改为繁荣高贸易期相关 |
| 115 | 公众假期 | "(3.6)"仅社区来源，官方补丁说明未核实 | 标注社区来源 |
| 121/122/123 | 战争/内战/选举 | "胜差 5%/3%"为 3.3 前旧机制——现行以每日 CZ 胜负+债券判定，先赢 4 天者胜 | 删除胜差表述，改"First to 4 daily wins of 7, influence locked during conflict" |
| 128 | 状态优先级 | 顺序与 Remlok 不符：撤退并非在扩张之下，投资属第二层 | Conflicts > Expansion/Investment/Retreat > other Economic/Security states |

**中文释义修改意见**：行 38"入侵"注明指派系扩张式入侵非 Thargoid；行 39 删"永久"；行 52/64/110/111/114/115 按上述未能核实项标注或修改；行 54 撤退改"关键日（活跃第 5 天末结算）"口径；行 60 敌对与不友好负值档统一；行 73 探索数据"无法直接抵消"；行 82 改 15–20%；行 96/97 删 28 天上限；行 98"扩张"避免与 Expansion 状态混淆；行 121-123 删胜差；行 128 优先级顺序修正。

**建议新增**：扩张 Expansion（75% 触发、15% 税、pending 5/active 5-7）、无状态 None、入侵 Invasion（第 8 派系+强制战争）、冲突区域 Conflict Zone (CZ)、战斗债券 Combat Bond、黑市 Black Market、已失效状态 Defunct States（Cold War/Revolution/Trade War 等）。

**结构问题**：行 101-104（干旱/枯萎病/基础设施瘫痪/自然灾害）与行 113-115（恐怖袭击/海盗袭击/公众假期）为**事件状态**却分置于经济/治安小节——建议新增"事件状态"独立小节；行 129 AX States 非冲突状态；行 54 撤退属状态却收于 §2；行 60/61 负值档矛盾；行 82 与指南口径不一；全表 7 组重复条目（详见第五章）。

---

### §4-5 派系与政府 / 殖民系统（A2，44 条：37✅ 7🟡）

**英文释义修正建议（🟡）**：

| 行号 | 术语 | 问题 | 修正后英文释义（要点） |
|------|------|------|------------------------|
| 148 | 无政府主义 | "fullest ship inventory"缺限定条件 | 补"full shipyard inventory possible only at Independent or Anarchy-controlled stations with sufficient Tech Level"；治安滑块"锁定中心点" |
| 157 | 神权制 | NPC=Social/PMF=Autocrat 方向性未能核实 | Theocracy appears in both Social and Autocrat ethos lists; exact classification depends on NPC-native vs PMF (direction unverified) |
| 158 | 公司制 | 理念名应统一为 "Corporations ethos" | Corporations ethos. Black market closed (except during Civil Unrest)... |
| 183 | 基础设施税 | 数值矛盾：手册为 117–125%，术语表 15–35%（115–135%）与 CLAUDE.md 120–134% 三处不一；"Infrastructure Tax"术语在官方/手册中无依据 | Primary port material requirements inflated — handbook states 117–125%; term and 15–35% figure unverified |
| 190 | 前哨站 | 变体 "Criminal" 系误写——官方为 **Pirate Outpost** | 6 variants: Civilian/Commercial/Industrial/Pirate/Scientific/Military |
| 209 | 安全值 | 后续设施 -10% 过时——官方补丁 4.2.2.0 改为 **-20%** | subsequent facilities -20% (per Patch 4.2.2.0 rebalance) |
| 217 | 经济体翻转 | "+0.8 每个强链接叠加"与手册"翻转经济顺序"（调整优先级）不符，未能核实 | 改写为手册版本（reordering economy priority order），+0.8 叠加标注 unverified |

**中文释义修改意见**：行 148 补限定条件；行 154"联邦制"与 Federation 混淆建议统一"邦联"；行 157 弱化方向性表述；行 180 中文有 CP 颜色（Yellow/Green）英文无——建议英文补 "T2 CP = Yellow, T3 CP = Green"；行 183 改 117–125% 并标注术语来源待核；行 190"犯罪"→"海盗"；行 209 -10%→-20%（注明补丁依据）；行 217 按手册改写。

**建议新增**：政府理念 Government Ethos、搭桥/桥梁 Bridge/Bridging、殖民宣称费 Claim Fee（2500 万 Cr）、星系殖民巨舰 Colonisation Ship、支援设施 Support Facility、本地天体 Local Body、专用港口 Specialized Port、前置条件 Prerequisite。

**结构问题**：行 190 vs 815 Outpost 重复（保留 §5 详版，§29 改交叉引用）；行 177 Colonization 拼写不统一（官方英式 **Colonisation**）；行 135/581 Ethos 同词双义（BGS 政府理念 vs PP 势力理念）建议显式区分；行 209 vs 600 Security 概念重叠建议互链；行 158 vs 141 Corporation/Corporations 统一。

---

### §6-8, 12-13 经济/天体/核心模块/SLF/飞船（A3，81 条：65✅ 13🟡 1🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 228 | 精炼 | 🟡 | "~60% 建材"与手册 413 行"50%~80%"不符 | 改 ~50-80%（手册口径） |
| 231 | 军事 | 🟡 | 产消清单与手册表 B 不符；"thorium"非 ED 商品名录（疑为 Tritium 之误） | 按手册表 B 修正产消项（生产战斗武器/反应装甲/非致命武器/生物废料等） |
| 234 | 服务 | 🟡 | 与手册表 B 矛盾（表 B：服务**生产**酒类/生物废料、几乎不消费）；wiki 称纯消费型——两本地源互相矛盾 | 标注冲突，需游戏数据核实 |
| 235 | 殖民地经济 | 🟡 | "produces only hydrogen fuel and biowaste"未能核实 | 标注 unverified |
| 248 | 星环 | 🟡 | "需港口直接环绕星环"未见于任何本地信源 | 删去或标注 unverified |
| 251 | 火山活动 | 🔴 | 分类错误+效果错误（详见 🔴#15） | 自动附加工业+提取强链，非地质 POI 子类型 |
| 253/254/255 | 可地球化/主要原始/低枯竭资源 | 🟡 | 方向经手册确认，但 ±0.40 数值本地源未给出 | 标注数值来源待核 |
| 445 | 帝国战机 GU-97 | 🟡 | "MC variants"错误——GU-97 无多管炮变体 | 改 Beam/Plasma (and Pulse)；无多管炮 |
| 446 | 无段式金牛座 Taipan | 🟡 | ①无普通多管炮（仅 AX 变体专属）②"略低速度"低估——三者中速度最低 | 改 Beam/Plasma/AX variants；速度最低者 |
| 471/495/496 | Kestrel Mk II/Type-11/Lynx Highliner | 🟡 | "MLF:0"为推断（EDSY JSON masslock=None） | 标注"—"或核实 |
| 506/508/512 | Type-9/Type-10/Cutter | 🟡 | "MNV:?"——本地 JSON 为 MNV:**0** | 填 0 |
| 456-512 | §13 全节英文释义列 | 🟡 | 英文释义列实为**中文文本**（如"小型 多用途 — 220/320…"），未翻译为英文 | 统一改为英文（Small multipurpose — 220/320 m/s, MNV:5, ...） |

> 其余 40 艘飞船参数与 EDSY JSON **逐项一致**（速度/机动/护盾/装甲/质量/MLF/Crew/硬点/挂点/槽位/价格全部核对通过）。

**中文释义修改意见**：行 228 改 50-80%；行 231 修正产消清单并核实"钍"；行 234 标注两源冲突；行 235/248 删未核实断言；行 251 改"自动附加工业+提取强链"；行 253-255 标注数值来源；行 445 删多管炮变体；行 446 改"光束/等离子/AX 变体，速度三者最低"，译名"无段式金牛座"建议改"大班"或保留 Taipan；行 506/508/512 MNV 填 0。

**建议新增**：§13 **Panther Clipper Mk II**（本地 EDSY 数据存在，表格缺此行，标题"11 艘"应对应 11 行）；§8 **Fuel Tank 燃料罐**（表头称 8 个核心模块但仅列 7 项）；§8 SCO FSD（cfsdo.json）；§12 Fighter Hangar；§7 富金属世界/岩石天体/岩冰天体/冰天体/褐矮星/黑洞中子星白矮星（手册 609-621 行天体表）。

**结构问题**：§13 标题"大型 11 艘"正文仅 10 行（缺 Panther Clipper Mk II）；§8 表头"8 个核心槽位"正文仅 7 项（缺 Fuel Tank）；§13 英文释义列未英文化（全 47 行）；术语表行 268 FSD 世代计数与 wiki/fsd-technology.md 矛盾（后者称 FSD=第五代、SCO=第六代，口径不同——建议修正 fsd-technology.md 与 game_lore 统一）。

---

### §9-10 可选模块 / 功能模块（A4，54 条：51✅ 2🟡 1🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 285 | Bi-Weave 护盾 | 🟡 | "1.5× 充能"过时——权威数据约 1.8–2.46 倍（约 2 倍）且破盾恢复更快是核心优势 | 改 "roughly double the recharge rate and much faster recovery after the shield collapses" |
| 300 | 守护者混合动力装置 | 🔴 | 三项对比全部颠倒（详见 🔴#1） | 功率高约 32%、重约 17%、散热更差（0.50 vs 0.40）、不可工程改造 |
| 301 | 守护者混合动力分配器 | 🟡 | "更轻"错误（EDSY：1A 1.4t vs 标准 1A 1.3t）；遗漏电容充能更快、104% 功率上限、发热更高 | 略重、电容更小但充能更快、可 104% 运行、发热更高、不可工程改造 |

**中文释义修改意见**：行 285"1.5 倍"→"约 2 倍+破盾恢复更快"；行 300/301 三项对比方向修正；行 340 通用多用途控制器可注明 C 级 125t/A 级 140t 两变体；行 360 异种扫描仪"心跳(Hear)"→"核心(Heart)"（同 §21 行 679）；行 362 Thargoid 脉冲中和器补"2024 年 2 月起取消材料解锁，救援巨舰处 Cr 购买"。

**建议新增**：探索扫描仪 Basic/Intermediate/Advanced Discovery Scanner（EDSY isbs.json）、实验武器稳定器 Experimental Weapon Stabiliser（Class 3/5，iex.json）、增强型异种扫描仪 Enhanced Xeno Scanner（uex.json）、脉冲波异种扫描仪 Pulse Wave Xeno Scanner（uex.json）。

**结构问题**：行 300/301 分类错误——Guardian Hybrid PP/PD 属于**核心内部模块**（EDSY mtype cpp/cpd）却被置于 §9 可选模块，建议移入 §8；行 360 中文"心跳(Hear)"错译；无人机控制器英文名连字符不统一（Mining Multi Limpet vs EDSY Mining Multi-Limpet）；行 330"ignores shields"与"unshielded targets"并存建议括注无人机可穿盾。

---

### §11, 26 武器与采矿 / 损伤与抗性（A5，49 条：33✅ 10🟡 6🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 386 | 等离子加速器 | 🟡 | "Absolute damage"未给构成 | 60% 绝对 + 20% 热能 + 20% 动能 |
| 393 | 导弹挂架 | 🟡 | 把 Dumbfire 与 Seeker 两独立模块混为一谈 | 标准 Missile Rack=无制导；Seeker Missile Rack 为独立模块 |
| 397 | 箭弹发射器 | 🟡 | 英文名应含官方全名 Remote Release | 官方全名 Remote Release Flechette Launcher |
| 399 | 酶化导弹挂架 | 🟡 | "Powerplay unlock"错误——**人类科技代理商**解锁的实验性武器；缺"仅船体生效、对 Thargoid 无效" | Human Tech Broker unlock; corrosion applies only on hull damage; no effect vs Thargoid hulls |
| 417 | AX 导弹挂架 | 🟡 | "Guided missiles"错误——EDSY fdname 为 ATDumbfireMissile（无制导） | Dumbfire missiles with Anti-Xeno damage; reduced vs human ships |
| 418 | 守护者高斯炮 | 🟡 | "Class 2 fixed"不全——有 C1 与 C2 | Class 1 & 2 fixed |
| 425 | Pacifier 碎片炮 | 🟡 | "Zachary Hudson"过时——PP 2.0 由 **Jerome Archer** 最先解锁 | first available via Jerome Archer, formerly Zachary Hudson's exclusive |
| 431 | Enforcer 多管炮 | 🟡 | "high damage per shot"不准确——特点是更高 DPS+更远射程 | higher DPS and longer range/falloff |
| 764 | 绝对损伤 | 🟡 | 自相矛盾："Unique to PAs"与"AX weapons also absolute"冲突；标准 AX 武器为独立 **Anti-Xeno** 伤害类型 | PA=60% absolute；AX 武器为独立 AX 伤害类型（对人类大减） |
| 765 | 腐蚀性损伤 | 🟡 | 可补充酶化导弹、过热清除 | Thargoid + Enzyme Missile Rack 来源；Caustic Sink/Decontamination Limpet/过热清除 |
| 422/423/424/434/435 | 能量鱼雷/飞镖/酶化/采矿长矛/采矿连发器 | 🔴 | 均与前文重复（详见 🔴#2-7） | 整行删除 |
| 430 | Pulse Disruptor | 🔴 | 归属错误 Yuri Grom→**Felicia Winters**（Grom 的模块是 Containment Missile） | Felicia Winters PowerPlay unlock |

**中文释义修改意见**：行 386 补伤害构成；行 393 拆分两模块；行 399"Powerplay 解锁"→"人类科技代理商（实验性武器）"；行 409 采矿长矛补"Zemina Torval PP 解锁"；行 417"制导导弹"→"无制导直射"；行 418 补 Class 1；行 425 归属改 Jerome Archer（原 Hudson）；行 430 改 Felicia Winters；行 431 改"更高 DPS、更远射程"；行 433/592 中文列统一"协和炮"（官方繁中译名）；行 764 改"PA 60% 绝对；标准 AX 武器为独立 AX 伤害类型"；行 765 补过热清除。

**建议新增**：Seeker Missile Rack 制导导弹挂架、Sub-Surface Extraction Missile 浅层提取导弹（Titan 救援武器）、Modified Mining Laser 改良型采矿激光（预改版 2500m）、Advanced Multi-Cannon/Missile Rack（可装合成 AX 弹药）、Shock Mine Launcher、Enhanced AX Multi-Cannon/Missile Rack、Modified Gauss Cannon、Mk II Plasma Shock Accelerator（Patch 4.3.1.0）、Containment Missile Rack（Yuri Grom 武器，官方名存疑待核实）、AX Damage 反异形损伤（独立伤害类型）。

**结构问题**：行 422-435 整块位于"反异形武器"节下但内容为重复行+PP 武器+采矿工具——分类错误，建议删除重复后建"PowerPlay 武器变体"小节；行 433 vs 592 Concord/Cordial 拼写核实：官方为 **Concord Cannon**（EDSY hc.json + 官方繁中"協和砲"双证）。

---

### §14-15, 17-18 工程/奥德赛/治安/采矿（A6，41 条：34✅ 6🟡 1🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 523 | 拉力驱动 Drag Drives | 🟡 | 暗示仅叠加于 Dirty Drives；实际为任何推进器蓝图可附加的实验效果 | Applicable to any thruster blueprint; Dirty+Drag yields highest top speed; heat cost |
| 526 | 材料交易商 | 🔴 | "5:1"错误（本地审计 audit20260723 已判 CONTRADICTED）——正确 6:1/1:3 | 同级 1:1、向上升级 6:1、向下 1:3（同类别）；跨类别同级 6:1 |
| 546 | 独行侠套装 | 🟡 | "40/60/20"携带量与另一信源 15/30/10 冲突，未能核实 | Largest backpack capacity（具体数值标注争议） |
| 549 | 地面冲突区域 | 🟡 | "HI 最高效地面 BGS 行动"未能核实 | 改为"获胜贡献战争/内战胜负判定" |
| 602 | 赏金 | 🟡 | "interstellar warrant"非 ED 标准术语 | System/faction-specific warrant；IF 25% 手续费 |
| 605 | 星际代理人 | 🟡 | "anarchy settlements"不完整——无政府与低治安星系的**站点和定居点** | Found at stations and settlements in Anarchy and Low Security systems |
| 608 | 违规停船 | 🟡 | "hovering over another's pad"实为独立违法 **Trespassing** | 区分 Loitering（堵邮件槽）与 Trespassing（侵入停机坪） |

**中文释义修改意见**：行 526 改 6:1/1:3 比率；行 536 补官方全名 Long Range Detailed Surface Scanner；行 545/546 套装译名与 engineers-database（阿耳忒弥斯/马弗里克）不一致——建议全库统一并标注别名；行 546 数值核实或删；行 549 降级表述；行 550 补官方蓝图名"消音器 Noise Suppressor"；行 604 "无敌"建议注明口语化（指南口径"无法对抗的 ATR 舰队"）；行 608 拆出 Trespassing 独立条目。

**建议新增**：工程实验效果 Deep Charge 深度充能、Super Conduits 超导线圈、Thermal Spread 热扩散、Stripped Down 轻量化；Tech Broker 科技经纪商；Noise Suppressor 消音器、Audio Masking 音频掩蔽、Vista Genomics 维斯塔基因组学、Arc Cutter 电弧切割器、Energy Link 能量连接工具；Trespassing 侵入停机坪、Omnipol 全能警探、System Authority Ship 系统安保飞船、Detention Centre 拘留中心；采矿工具 Pulse Wave Analyser/Seismic Charge Launcher/Sub-surface Displacement Missile/Abrasion Blaster（已有术语但 §18 未单列）、Overlapping Hotspot 重叠热区。

**结构问题**：行 845 vs 526 材料交易商重复（两处同含 5:1 错误）；行 550 术语列"Suppressed Weapons"官方蓝图名为 Noise Suppressor；行 608 Loitering/Trespassing 合并为一；行 537 "Class 5"与 wiki "Size 5"表述不一建议统一 Class 5；行 519 工程师数 25+13 核实**正确**。

---

### §16, 19 势力玩法 / 探索与扫描（A7，56 条：42✅ 11🟡 3🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 566 | 指令资本 CC | 🔴 | PP 2.0 已移除（详见 🔴#9） | 改写为历史机制说明，指向 Acquisition/Control Score 新机制 |
| 568 | 每周任务 | 🟡 | "Optional"误导——最初 5 个是解锁 Rank 进度的强制前置，完成后一次性追平 | 初始 5 个必须完成才计 Rank；之后可选+额外 Merits |
| 570 | 控制等级 | 🟡 | "Five-tier"不准确——PP 2.0 为**六状态两类**；"Uncontrolled"非官方术语（官方 **Unoccupied**） | Unoccupied/Expansion/Contested（获取类）+ Exploited/Fortified/Stronghold（控制类） |
| 571 | 开发星系 | 🟡 | "reverts to Uncontrolled"术语错误；15ly 与个别指南 20ly 存异 | reverts to Unoccupied；范围标注 ~15ly（部分指南 20ly） |
| 576 | 争夺 | 🟡 | "Uncontrolled"术语错误 | Unoccupied；补充冲突阈值机制 |
| 578/579 | 动乱/叛乱 | 🔴 | PP 2.0 已移除（详见 🔴#10-11） | 改写为历史机制 |
| 581 | 势力理念 | 🟡 | "三种理念类型"却列四种——应为**四类型**（Combat/Social/Finance/Covert）、每势力**三槽位**（Preparation/Expansion/Control） | 修正计数与机制 |
| 583 | 前线星系 | 🟡 | 未能核实为官方术语 | 标注社区用语 |
| 585 | 势力安保 | 🟡 | "攻击未宣誓者"不精确——攻击**宣誓敌对势力**的指挥官 | attack commanders pledged to rival Powers |
| 592 | Concord Cannon | 🟡 | 英文列拼写正确（官方名 Concord Cannon 已核实），但英文释义过于笼统、与行 433 重复 | 补充武器特性（高射速低单发、模块瞄准优化）；Nakato Kaine 最早解锁 |
| 638 | 模块评级 | 🟡 | "A(heaviest—partial)"混乱——最重的是 **B 级** | A(最佳性能，重量居中)/B(最重)/C(中等)/D(最轻)/E(基础最便宜) |

**中文释义修改意见**：行 566/578/579 标注"PP 2.0 已移除的历史机制"；行 568 改"完成最初 5 个后解锁 Rank 进度"；行 570/571/576 "Uncontrolled"→"Unoccupied（无主）"，控制等级补全六状态；行 581 改"四类型、三槽位"；行 583 加"社区用语"注；行 592 中文列"Cordial Cannon"拼写错误→"协和炮"；行 630"按'进入"→"按'（单引号）键进入"；行 637 可改"中子星高速公路"；行 638 按 A/B/C/D/E 修正。

**建议新增**：Loyalty Rank 忠诚等级（Rank 0-100）、Unoccupied System 无主星系、Expansion System 扩张中星系、Power-Specific Modules 势力专属模块、Control Radius 控制半径（15/20/30ly）；探索类 First Discovery 首次发现、Fuel Scoop 燃料收集器、FSD Injection、Unidentified Signal Source (USS)、Honk 鸣叫扫描。

**结构问题**：行 592 vs 433 Concord Cannon 重复——建议删除 592（433 位于武器章节更合适）或合并；行 566/578/579 三行为 PP 1.0 旧机制残留需优先处理；行 570/571/576 自造术语 "Uncontrolled"；行 581 计数自相矛盾；§19 整体质量良好。

---

### §20-23 航母 / AX / FTL / 守护者（A8，46 条：37✅ 8🟡 1🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 662 | 航母关税 | 🟡 | "UC 和 Vista 固定 25%"为 Update 11 前旧制——官方：UC/Vista **不适用关税系统** | Owner-set rate per service; UC & Vista Genomics are tariff-free (since Update 11) |
| 663 | 航母退役 | 🔴 | "已安装服务不退款"与官方相反（详见 🔴#12） | 退还船体+全部已购服务费-欠费；自愿退役另扣 1.25 亿 |
| 664 | 安全仓库 | 🟡 | "25% fee"未能核实 | 标注 community-documented ~25%（未官方确认） |
| 665 | 兑换办公室 | 🟡 | "25%"实为船主可调关税（默认 25%） | commission is the owner-set service tariff (default 25%) |
| 666 | 氚 | 🟡 | "~0.25t/ly"仅轻载值——油耗随质量变化 | 轻载 ~0.25 t/ly，满载 ~0.5 t/ly（500ly 跳 ~125-265t） |
| 677 | AX 战斗 | 🟡 | "requires Guardian weapons"过时——U15/16 后标配人族 Enhanced AX（救援巨舰 Cr 购买） | human Enhanced AX or Guardian variants |
| 686 | 救援巨型飞船 | 🟡 | "All AX modules"夸大——仅人族 AX 武器/模块（限 4 个实验模块），守护者武器不在此列 | 修正范围与数量限制 |
| 688 | 超空间拦截 | 🟡 | "post-war invasion zones"自相矛盾（战后无入侵区域） | 残余 Thargoid 对一切飞船始终敌对 |
| 709 | SCO 优化飞船 | 🟡 | 列表不完整——Python Mk II 起所有新船均 SCO 优化 | 补 Kestrel Mk II/Lynx Highliner/Caspian Explorer/Nomad（共 11 型） |

**中文释义修改意见**：行 662"固定 25%"→"不适用关税系统（Update 11 起）"；行 663 改退款规则；行 664/665 标注费率为船主可调关税；行 666 补满载油耗；行 677 补人族 AX 武器；行 679"心跳(Hear)"→"心跳(Heart)"（同 §10 行 360）；行 686 改"人族 AX 武器及模块…守护者武器不在此列"；行 687 命名统一"Thargoid Maelstrom（泰坦漩涡）"；行 688 改战后表述；行 709 补 4 艘新船；行 682/683/684 可补充触发细节（SFN 锁定触发/暴怒分变体计时 6-8 分钟/AX CZ 战后废止）。

**建议新增**：Fleet Carrier Upkeep 航母维护费（基础 5M/全服务 ~26.7M/周）、Fleet Carrier Jump 航母跳跃（500ly/载重下限 480ly）、Thargoid Scout 侦察机（四变体）、Thargoid Titan 泰坦级母舰（8 艘入侵史）、Orthrus、Galactic Cooperative (GalCop) 银河合作社、Misjump 误跳、Guardian Fighters 守护者战机（XG7/8/9）、Guardian Materials 守护者材料、Obelisk 方尖碑、Monolith Network 守护者巨石网络。

**结构问题**：跨章节重复 7 组（详见第五章）；行 725/726 分类错误——HGE/Jameson 坠毁点属材料采集点非守护者科技，建议移入 §19/§31 或改小节标题；行 679/360 中文"Hear"错拼；行 687 中英命名不一致；行 684 未标注战后废止（与行 129 Defunct 呼应不足）；§22 全部 14 行与 game_lore 第十三章**完全一致**（✅）。

---

### §24-25, 27-33 军衔/工具/任务/信号源/空间站/制造商/材料/合成/飞行员（A9，78 条：61✅ 15🟡 2🔴）

**英文释义修正建议**：

| 行号 | 术语 | 判定 | 问题 | 修正要点 |
|------|------|------|------|---------|
| 738 | Ochosi–Chakpa | 🟡 | "four-system loop"未能核实——经典为双星系快递循环 | 改双星系循环（四星系版未独立核实） |
| 739 | 社区事件 CG | 🟡 | "Weekly"不准确——官方**不定期**发布 | irregular schedule (when active, typically Thursday → following Thursday) |
| 750 | Spansh | 🟡 | "looter locator"非官方工具名——官方为 **Loot Finder** | Neutron Router, Road to Riches, Loot Finder, Nearest |
| 752 | 燃料鼠 | 🟡 | 157,000 次/96% 为实时变动统计 | 标注 live counters on fuelrats.com |
| 769 | 抗性硬上限 | 🟡 | "all types combined"歧义——75% 按**各伤害类型分别**上限 | per damage type (thermal/kinetic/explosive/caustic separately) |
| 811 | 科里奥利星港 | 🟡 | 旋转方向描述未能核实 | 改"绕中轴持续旋转（人工重力），出口随站体转动" |
| 829 | Lakon Spaceways | 🟡 | 清单遗漏 **Mandalay** | 补 Mandalay |
| 830 | Zorgon Peterson | 🟡 | 清单遗漏 **Corsair**（2025 年上市） | 补 Corsair |
| 845 | 材料交易商 | 🔴 | "5:1"错误（详见 🔴#13） | 同级 1:1、向上 6:1（36:1/216:1 两级/三级）、向下 1:3 |
| 858 | 弹药合成 | 🟡 | "+30%"未能核实；遗漏 **High Capacity** 类型 | 补 High Capacity (+50% ammo)；数值按游戏面板 |
| 872 | 飞行员联合会 | 🟡 | "five disciplines"——实际六项（含 CQC 竞技场军衔） | five main disciplines + sixth arena discipline (CQC) |
| 876 | 佣兵军衔 | 🟡 | 序列省略 | 补全 Defenceless→Mostly Defenceless→Rookie→Soldier→Gunslinger→Warrior→Gladiator→Deadeye→Elite |
| 877 | 外星生物学军衔 | 🟡 | 序列省略 | 补全 Directionless→Mostly Directionless→Compiler→Collector→Cataloguer→Taxonomist→Ecologist→Geneticist→Elite |
| 878 | Shinrarta Dezhra | 🔴 | "Jameson Base"应为 **Jameson Memorial**（详见 🔴#14） | Jameson Memorial (Orbis starport orbiting Founders World) |

> 行 873-875 战斗/贸易/探索军衔序列逐级全名与顺序**全部正确**。

**中文释义修改意见**：行 738 核实四星系循环；行 739 改"不定期举办"；行 750 改"战利品定位器（Loot Finder）"；行 764 补"其余 40% 为热能"；行 769 改"各伤害类型分别计算"；行 811 简化旋转描述；行 829/830 补曼达莱/Corsair；行 845 改比率；行 858 补扩容弹药类型；行 872 注明"五大领域（另设 CQC 竞技场军衔）"；行 876/877 补全中文军衔序列；行 878 改"Jameson 纪念站（Jameson Memorial）"。

**建议新增**：任务类 Wing Mission 联合作战任务、Smuggling Mission 走私任务、Piracy Mission 掠夺任务、Settlement Raid 定居点袭击、Megaship Heist 巨型飞船劫案、Wetwork 湿活；信号源类 Combat Aftermath 战斗余波、Convoy Dispersal Pattern 护航队、Weapon Fire Detected 炮火信号、Distress Beacon 遇险信标、Mission Target 任务目标；空间站类 Planetary Port/Surface Settlement/Installation/Capital Ship；材料类 Guardian Materials、Crystalline Shards 晶体碎屑、Bark Mounds 树皮堆；合成类 High Capacity Ammo Synthesis、On-Foot Synthesis 地面合成；军衔类 CQC Rank；制造商类 Mandalay/Corsair 并入相应制造商条目。

**结构问题**：行 878 与 engineers-database.md:165 同错（Jameson Base→Jameson Memorial，两处同步）；行 845 与 526 材料交易商重复且同错；行 739 与 steam-guide"不定期"矛盾；行 829/830 与自身舰船条目（行 482/709）矛盾；行 876/877 序列省略；行 731 §24 标题"军衔与声望"含 CG 活动类内容——分类不符；行 872 六项领域；行 873-875 三序列核实正确无需修改。

---

## 四、跨章节重复条目汇总（7 组 + 表内 5 处）

| # | 重复对 | 建议处理 |
|---|--------|---------|
| 1 | 行 422 vs 398 Shock Cannon（表内，中文名"能量鱼雷"误配） | 删 422 |
| 2 | 行 423 vs 397 Flechette Launcher（表内，全名并入 397） | 删 423 |
| 3 | 行 424 vs 399 Enzyme Missile Rack（表内） | 删 424 |
| 4 | 行 434 vs 409 Mining Lance（表内，Torval 归属并入 409） | 删 434 |
| 5 | 行 435 vs 410 Mining Volley Repeater（表内） | 删 435 |
| 6 | 行 24 vs 660 舰队航母/Fleet Carrier（§1 概述 vs §20 详表） | §1 保留概述并链向 §20 |
| 7 | 行 268 vs 701 空间折叠引擎 FSD（§8 vs §22 完全重复） | 保留 §22 技术史版，§8 改交叉引用 |
| 8 | 行 296 vs 724 守护者 FSD 助推器（§9 vs §23 完全重复） | 保留 §23，§9 简化 |
| 9 | 行 361 vs 682 停机力场中和器（§10 vs §21 完全重复） | 保留 §21，§10 简化 |
| 10 | 行 832 vs 703 Achilles Aerospace（§30 vs §22 完全重复） | 保留 §22，§30 简化 |
| 11 | 行 803 vs 684 AX 冲突区域信号/AX CZ（§28 vs §21 同义） | 合并或互链，统一英文名 |
| 12 | 行 857 vs 708 FSD 注入合成（§32 vs §22，英文名不一致） | 统一英文名，保留一处详述 |
| 13 | 行 651 vs 856 合成/Synthesis（§19 vs §32） | 顺带合并 |
| 14 | 行 845 vs 526 材料交易商（§31 vs §14，同含 5:1 错误） | 删其一，保留处修正比率 |
| 15 | 行 433 vs 592 Concord Cannon（§11 vs §16，中文列 Cordial 拼写错误） | 删 592 或合并，统一"协和炮" |

## 五、未能核实项汇总

- 行 157 Theocracy 分类方向性（NPC=Social / PMF=Autocrat）
- 行 183 "Infrastructure Tax"术语来源及 15–35% 数值（与手册 117–125% 矛盾，CLAUDE.md 120–134% 亦不同——**三处数值需统一**）
- 行 217 经济体翻转 "+0.8 每个"叠加机制
- 行 52 状态桶 Famine/Outbreak 减半
- 行 64 Friendly 降服务费
- 行 110/111 安居乐业内乱战斗加倍/任务奖励
- 行 114 海盗袭击低治安归因
- 行 115 Public Holiday 3.6 版本号（仅社区来源）
- 行 248 星环"需港口直接环绕"条件
- 行 253-255 ±0.40 数值（方向已确认）
- 行 471/495/496 MLF 推断值（EDSY masslock=None）
- 行 546 套装携带量 40/60/20 vs 15/30/10 冲突
- 行 549 HI 最高效地面 BGS 行动
- 行 583 前线星系为社区用语
- 行 664 Fence 25% 费率
- 行 738 四星系循环
- 行 752 燃料鼠实时统计
- 行 811 科里奥利旋转方向
- 行 858-862 合成数值（fandom 被拦截，未能抓取面板原文）
- 行 571 Exploited 15ly vs 个别指南 20ly

## 六、信源清单（agent 核验所用）

**本地**: `raw/module/`（EDSY 785 模块）、`raw/ship/`（EDSY 52 飞船）、`raw/update logs/`（Patch 4.2.2.0-4.4.0.3）、`raw/ED-BGS指南.md`、`raw/精英：危险殖民手册V1.0.md`、`raw/game_lore.md`、`raw/engineers-database.md`、`raw/engineering-manifest-{1-5}.md`、`raw/steam-guide-2026/steam-guide-text.md`、`raw/audit20260723/`

**外部（WebSearch 核验）**: ED Fandom（Bi-Weave/Guardian Hybrid PP-PD/Pulse Neutraliser/Pulse Disruptor/Mining Lance/Enzyme Missile Rack/AX Multi-cannon/Thargoid Interceptor/FSD Supercharging/Enhanced AX/Thargoid Titan/Fleet Carriers/Jameson Memorial/Pilots Federation/Reputation/Influence/Background Simulation）、Alioth Wiki（Material Trader）、Frontier Forums（PMF 关闭公告、BGS 机制、SCO 油耗、FC 燃油公式、4.0.11 补丁）、官方 elitedangerous.com（Trailblazers/Galnet/Type-11 Prospector）、Remlok BGS 指南、novaforce POST 3.3 时长表、sinc.science、AXI wiki、SteamDB（Ascendancy 补丁）、eve.ks.ua PP 2.0 分类指南、flcsheets PP 2.0 回归指南、fuelrats.com、justabout.com、cheats.co、herzbube.ch（EDOnFoot）、IGN Factions

## 七、后续处理建议（待用户决策，本次未执行）

1. **🔴 15 项**与 **🟡 90 项**的英文释义修正（修正文本已在本报告各章给出）
2. **表内 5 处 + 跨章节 10 组**重复条目合并去重
3. **约 60 条建议新增术语**按分类增添（含：Panther Clipper Mk II、Fuel Tank、Expansion/Invasion/CZ/Combat Bond、Loyalty Rank/Unoccupied System、Thargoid Scout/Titan、Trespassing、Vista Genomics、Wing Mission 等）
4. **中文释义修改意见**已全量记录（约 70 条），建议在术语表修改阶段同步决策
5. 联动修正：`wiki/fsd-technology.md` 世代计数（FSD=第五代/SCO=第六代 vs game_lore 第四/五代）；`engineers-database.md:165` Jameson Base→Jameson Memorial；CLAUDE.md 核心数据速查"建材 120-134%"与手册 117–125% 统一
6. `raw/glossary-zh-en.md` frontmatter 章节数描述（log 记载"廿五章"但实际 33 章）待更新



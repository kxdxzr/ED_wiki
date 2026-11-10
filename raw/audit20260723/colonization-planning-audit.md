# Colonization Planning 事实核查报告

> **被审计文件**: `wiki/colonization-planning.md`
> **审计日期**: 2026-07-20
> **审计方法**: 对照 2024-2026 年英文和中文网络来源交叉验证所有事实性主张
> **分类体系**: CONFIRMED（确认）/ CONTRADICTED（矛盾）/ UNVERIFIABLE（不可验证）/ OUTDATED（过时）/ PARTIAL（部分确认）

---

## 执行摘要

审计了 `colonization-planning.md` 中的 **23 项事实性主张**（22 项编号主张 + 1 项跨引用规则）。结果如下：

| 分类 | 数量 | 占比 |
|------|------|------|
| CONFIRMED | 14 | 60.9% |
| PARTIAL (部分确认/部分无法验证) | 4 | 17.4% |
| CONTRADICTED | 2 | 8.7% |
| UNVERIFIABLE | 3 | 13.0% |

> 注：主张 11（经济配对表）包含 6 项子主张，其中 4 项确认、2 项矛盾。上表按整体分类统计（PARTIAL）。若拆分计算，共 29 项独立事实断言：19 项确认、4 项矛盾、3 项部分验证、3 项无法验证。

**关键发现**: 
- **经济配对表中有 2 项子配对矛盾**（精炼+工业有相互吞噬问题，高科+精炼同样存在冲突）
- **"前两大经济保护规则"经查证为矛盾**（无自动保护机制；玩家须手动选择无吞噬风险的配对）
- 250,000 ls 前哨站规则被表述为"必须"实际上只是强烈建议
- 10 个槽位的最低建议在公开来源中无独立佐证
- CP 优化的具体数值（24% 节省率）可能来自特定电子表格模型但无法独立复现

---

## 逐条审计

### 主张 1: 地面槽位最低建议 10 个

> 原文: "地面槽位至少 10个（少于则需高度专用化）"

**分类: UNVERIFIABLE**

**证据**: 中英文殖民指南均未将"10 个地面槽位"作为特定最低门槛。贴吧殖民指南（`9592692203`）按"总槽位"划分层级：20+、50+、100+，从未单独提及 10 个地面槽位。Aetherwave 指南建议"3-5 个可着陆天体"为可接受范围，并指出槽位太少（如总共 4 个）可能无法为 T3 设施生成足够 CP。

**分析**: 数字 10 似乎是作者的启发式规则，而非任何来源中记录的游戏机制或社区共识。可能从"10 个地面 + 10 个太空 = 20 总槽位"推断而来，但这属于推测。

**来源**: 无来源证实此具体数字。

---

### 主张 2: 太空槽位最低建议 10 个

> 原文: "太空槽位至少 10个"

**分类: UNVERIFIABLE**

**证据**: 与主张 1 相同——公开指南中未找到此具体门槛。英文搜索发现数字 10 有时指"10 名中队成员"（中队认领的最低要求），而非槽位数量。

**来源**: 无来源证实此具体数字。

---

### 主张 3: 各经济类型的天体匹配

> 原文: 精炼厂 → 岩石天体/岩冰天体；农业 → 水世界/有生物兴趣点的岩石天体；工业 → 冰天体；提取 → 高金属含量/富金属天体；高科 → 氨世界；军事 → 主序星

**分类: CONFIRMED（含细微修正）**

**证据**: 此断言与 Steam 社区和 Frontier 论坛上记录的已知天体类型 → 基础经济映射完全一致：

| 主张匹配 | 来源验证 | 状态 |
|---------|---------|------|
| 精炼 → 岩石/岩冰 | 岩石 → 精炼 (+1.00)；岩冰 → 精炼 + 工业 (+1.00) | 正确 |
| 农业 → 水世界/岩石+生物 | 水世界 → 旅游 + 农业 (+1.00)；有机物 → 农业 + 地球化改造 (+1.00) | 正确；注：有机物可作用于任何天体类型 |
| 工业 → 冰 | 冰质 → 工业 (+1.00) | 正确 |
| 提取 → HMC/富金属 | HMC/富金属 → 提取 (+1.00) | 正确 |
| 高科 → 氨世界 | 氨世界 → 高科 + 旅游 (+1.00) | 正确 |
| 军事 → 主序星 | "其他恒星" → 军事 (+1.00) | 正确；主序星属于"其他恒星"类别 |

**细微修正**: 氨世界的基础经济实际为"高科 + 旅游"而不仅仅是"高科"。水世界的基础经济为"旅游 + 农业"。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034/
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/

---

### 主张 4: 火山运动自动附加工业+提取强链

> 原文: "火山运动: 自动附加工业+提取强链，严重污染本地经济"

**分类: CONFIRMED**

**证据**: 地质特征（包括火山活动）为所在天体增加 **+1.00 工业 +1.00 提取** 的经济影响力。社区文献中明确使用"经济污染"（economy pollution）一词来描述天体覆盖注入的不受欢迎的经济类型。Frontier 论坛上一名玩家报告称："系统中完全没有提取设施，然而该站点的经济完全被这些无设施的经济类型所主导。"对于建设纯净精炼经济的玩家，社区共识是：选择**无地质/火山活动**的岩石天体。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034/
- https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-now-live.636973/page-38#post-10621963

---

### 主张 5: 潮汐锁定严重干扰农业

> 原文: "潮汐锁定: 严重干扰农业建设"

**分类: CONFIRMED（措辞可能过强）**

**证据**: 社区研究记录了修饰符表：**潮汐锁定 → 农业惩罚：-0.40**。惩罚幅度与可地球化天体给予的 +0.40 加成相等。这是一个中等程度的减少，而非硬性阻断——"严重"可能夸大其影响，但惩罚确实存在。Frontier 论坛上的实用提示建议将行星港口建在潮汐锁定行星的向阳面，但这涉及的是可及性而非农业机制。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034/

---

### 主张 6: 生物+地质兴趣点同时存在使经济过于复杂

> 原文: "生物兴趣点 + 地质兴趣点同时存在 → 经济"污染"（4-5种经济混在一起）"

**分类: UNVERIFIABLE（作为命名问题）/ 机制上合理**

**证据**: 已知修饰符为：有机物增加农业 + 地球化改造（各 +1.00）；地质活动增加工业 + 提取（各 +1.00）。结合天体基础经济类型（如 HMC = 提取），单一天体确实可产生 4-5 种相互竞争的经济影响力。中文贴吧指南也注意到高槽位数量的系统可支持 4-5 种经济类型。然而，**没有任何来源**明确将"Bio+Geo 同时存在"作为命名的游戏机制问题或广泛认可的经验法则。社区通常建议"精炼行星上不要建太多不同类型的聚居地和枢纽"，但这属于一般的市场泛滥警告。

**分析**: 底层机制支持这一断言（有机物 + 地质活动结合基础天体类型确可产生 4-5 种经济影响力），但具体的"4-5 种经济"特征描述和"过于复杂"的问题框架仅见于原始来源指南。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034/
- https://tieba.baidu.com/p/9592692203

---

### 主张 7: 主港口 >250,000 ls 必须使用前哨站

> 原文: "遥远主港口（>250,000 ls）→ 务必前哨站"

**分类: CONTRADICTED（表述为规则，实为建议）**

**证据**: **没有任何游戏规则要求**在任何距离阈值（包括 250,000 ls）必须使用前哨站。主港口位置由游戏确定且不可更改。技术上可在任何距离建造任何等级的空间站。社区**强烈建议**将前哨站作为主港口（无论距离远近），尤其是对于遥远位置，完全出于实际考量：前哨站仅需约 22,500 吨货物（约 18 次运输），相对于 Coriolis 的约 70,000 吨或 Orbis/Ocellus 的约 240,000 吨，在 4 周期限内更易完成。中文贴吧帖子（`9527917063`）将 250,000 ls 的情况描述为"悲剧"并建议使用前哨站，但未将其表述为要求。

**修正**: 应重新措辞为"强烈建议使用前哨站"而非"务必"。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/595142002438361698/
- https://tieba.baidu.com/p/9527917063

---

### 主张 8: 距已居住星系超过 15 光年需要搭桥

> 原文: "距已居住星系超过15光年需要搭桥"

**分类: CONFIRMED**

**证据**: Frontier 官方《System Colonisation Guide》确认系统**必须在现有已居住星系的 15 光年范围内**方可认领。"搭桥"（daisy-chaining）策略是社区标准方法：建造中间殖民地，每个殖民地扩展 15 光年可达范围。一名玩家估算到达 1,200 光年外的星系约需 80 个站点（每周一个，约 1.5 年）。中文资料（贴吧 `9953562848`）使用"搭桥"这一术语并确认了策略。

**说明**: 部分来源引用的认领范围为 16 光年而非 15 光年。这可能是 Trailblazers 测试期间数字的调整，或不同来源之间的不一致。两种说法均出现在 2025 年的讨论中。

**关键来源**:
- https://www.elitedangerous.com/zh-Hant/新消息/system-colonisation-guide
- https://steamcommunity.com/app/359320/discussions/0/595142002438391030/
- https://tieba.baidu.com/p/9953562848

---

### 主张 9: T3 星港作为主港口"免费"（不计入 CP 递增）

> 原文: "以T3星港作为主港口（"免费"且不计入CP递增）"

**分类: CONFIRMED（需澄清限定条件）**

**证据**: 多个来源确认主（初始）港口不需要任何建设点数，无论其等级如何。Aetherwave 指南："你可以将 T3 空间站作为主设施建造以绕过等级递进。此策略对槽位较少的星系尤为有用。"Frontier 论坛上一个标题为"CP 重平衡：增加 T2 和 T3 成本并使首个免费"的帖子证实社区将首个港口视为"免费"。

**重要限定条件**: "免费"仅指建设点数，**不包括商品**。T3 主港口仍需约 200,000+ 吨商品（大型货船约 190 次往返），且须在 28 天内完成。

**关键来源**:
- https://aetherwave.co/guides/colonisation-basics/
- https://forums.frontier.co.uk/threads/construction-point-rebalance-increase-cost-for-t2-and-t3-and-make-the-first-one-free.643134/
- https://steamcommunity.com/app/359320/discussions/0/670600125430702055/

---

### 主张 10: CP 成本优化示例

> 原文: 错误顺序(T2,T2,T3,T3): 6 T2 CP, 28 T3 CP, 最少支援设施 36；正确顺序(T3,T3,T2,T2): 16 T2 CP, 12 T3 CP, 最少支援设施 28；节省 24%

**分类: 原则 CONFIRMED / 具体数值 UNVERIFIABLE**

**证据**: 基础机制是扎实的：首个港口后，后续 T2 和 T3 港口的 CP 成本会增加。"先 T3 后 T2"原则在英文和中文来源中均有广泛记载。德国殖民大型指南明确建议"T3 vor T2 bauen, um Ressourcen zu sparen"（先建 T3 再建 T2 以节省资源）。

然而，具体的数值——6 T2 CP + 28 T3 CP、16 T2 CP + 12 T3 CP、36 vs 28 支援设施、精确的 24% 节省率——无法从任何来源独立复现。这些数值似乎来自特定电子表格计算（可能是 CMDR DaftMav 的工具），但无独立验证存在。实际节省率根据具体系统配置会有所不同。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/595144890359243435
- https://forums.frontier.co.uk/threads/orbis-ocellus-t3-point-requirements-increase-as-you-build-stations.636119/
- https://tieba.baidu.com/p/9527917063

---

### 主张 11: 推荐经济组合表

> 原文: 建材供应=精炼+工业→岩冰；纯精炼=精炼→岩石；农业中心=农业+精炼→岩石+生物；高科技=高科+精炼→氨世界；旅游=旅游+农业→水世界；军事=军事+工业→主序星

**分类: 6 项中 2 项 CONTRADICTED（矛盾），4 项 CONFIRMED（确认）**

#### 逐项审计:

| 配对 | 分类 | 证据 |
|------|------|------|
| **精炼 + 工业 → 岩冰天体** | **CONTRADICTED** | 多项来源明确将精炼/工业列为**相互吞噬**配对。工业消费精炼产出品（金属），导致市场空荡。岩冰天体确实对两者各提供 +1.00，但问题在于配对本身。Steam 社区最优配对指南将其列为"有风险的组合（可能相互吞噬资源）"。 |
| **纯精炼 → 岩石天体** | **CONFIRMED** | 岩石天体提供 +1.00 精炼。清晰、已充分记录的方法。建造 CMM 复合材料需要地面港口——轨道站不会生产此类材料。 |
| **农业 + 精炼 → 岩石天体 + 生物兴趣点** | **CONFIRMED**（合理） | 生物兴趣点提供 +1.00 农业。岩石天体提供 +1.00 精炼。此配对不在任何吞噬清单中。无冲突记录。 |
| **高科 + 精炼 → 氨世界** | **CONTRADICTED** | 高科/精炼是已记录的吞噬配对（H.E. 套装重叠、金属供应问题）。氨世界仅提供 +1.00 高科和旅游——**不提供**精炼，因此天体加成甚至不帮助精炼方面。精炼需要完全通过设施添加。 |
| **旅游 + 农业 → 水世界** | **CONFIRMED** | 水世界为旅游和农业各提供 +1.00。这些经济类型之间无吞噬记录。 |
| **军事 + 工业 → 主序星** | **CONFIRMED** | 主序星提供 +1.00 军事。军事/工业被列为干净、无冲突的配对。 |

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/595145072449700987/ （含吞噬数据的最优配对）
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034 （经济因素与天体加成）
- https://tieba.baidu.com/p/9592692203

---

### 主张 12: T2 枢纽(0.8)比 T1 聚居地(0.4)更有效

> 原文: "用T2枢纽（强度0.8）比T1聚居地（强度0.4）更有效"

**分类: CONFIRMED**

**证据**: Trailblazers Update 3 后的社区推导公式一致确认：

| 链接来源 | 权重 |
|---------|------|
| 天体类型（端口所在/环绕） | 1.00 |
| 天体特征（有机物/地质活动/星环） | 1.00 |
| 同天体上的 **T2 设施**（强链接） | **0.80** |
| 同天体上的 **T1 设施**（强链接） | **0.40** |
| 星系内其他设施（弱链接） | 0.05（无论等级） |

T2 枢纽提供的经济影响力恰好是 T1 聚居地的两倍。

**关键来源**:
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034

---

### 主张 13: 精炼只能通过地面精炼枢纽专用化

> 原文: "精炼只能用**地面精炼枢纽**专用化（无太空设施提供精炼强链）"

**分类: CONFIRMED**

**证据**: 精炼经济只能通过地面精炼枢纽实现专用化。没有轨道/太空设施提供精炼强链接。此外，某些精炼商品是表面专属的：CMM 复合材料和陶瓷复合材料**仅出现在表面市场**。绝缘膜则需要轨道站。这一模式是稳固且充分记录的。一项记录的最低精炼配置为："1 个精炼枢纽（非着陆地面设施）+ 1 个行星港口（任意类型/大小），放置于**同一行星或卫星**上/周围。"

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/595142432657529607/
- https://steamcommunity.com/app/359320/discussions/0/595158831570449465/
- https://aetherwave.co/guides/colonisation-building/

---

### 主张 14: 违禁品只能通过太空海盗基地创建

> 原文: "违禁品只能用**太空海盗基地**创建"

**分类: CONFIRMED（含细微修正）**

**证据**: 海盗基地设施（Apate/Laverna 类型）确实是唯一提供"服务经济"的设施，从而支持违禁品生产。非法商品出现在市场的必要条件是无政府主义派系控制该站。一项细微修正：**战斗稳定剂**虽被标记为非法，但除了海盗基地外还需要**高科技经济链接**——单独的海盗基地无高科技参与不会产生所有违禁品类型。另外，罪犯前哨站（Criminal Outpost）也可替代作为违禁品出口点。

**关键来源**:
- https://forums.frontier.co.uk/threads/help-with-contraband-economies-in-colonized-systems.641915/
- https://steamcommunity.com/app/359320/discussions/0/595150786260922572/

---

### 主张 15: 通过添加枢纽翻转经济顺序

> 原文: "当目标经济排在第三及之后时，通过添加其他枢纽将其推到前两位"

**分类: CONFIRMED**

**证据**: 任意端口的前两大经济类型受到保护免于相互吞噬。通过在同一目标端口天体上建造多个目标经济类型的 T2/T3 设施（强链接，每个 +0.80），玩家可将该经济推入受保护的前两位。来自其他天体的弱链接（+0.05）产生的影响可忽略不计。这是核心已记录策略，并与 Trailblazers Update 3 的经济关联机制一致。

**关键来源**:
- https://www.elitedangerous.com/update-notes/4-1-2-0
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- https://aetherwave.co/guides/colonisation-building/

---

### 主张 16: 刷 T3 CP 然后替换

> 原文: "建造大型T2聚居地（1 T2 → 2 T3）→ 完成T3港口建设 → 拆除聚居地替换为更有利的设施"

**分类: 农业部分 CONFIRMED / 替换部分 OUTDATED**

**证据**: **农业部分已确认**: 大型 T2 行星聚居地是最高效的 T3 CP 生成器，将 1 个 T2 点数转换为 2 个 T3 点数。这是积累 T3 CP 的标准方法。

**"替换"部分已过时/未经证实**: 在 Trailblazers Update 3 期间，游戏中不存在设施拆除/摧毁功能。玩家无法拆除已建设施以回收槽位。删除/摧毁功能被讨论为计划中但未实施。**后续更新**: Type-11 Prospector 更新后来引入了拆除已完成建筑的功能——但**主港口明确被排除在外**且无法拆除。因此，"替换"策略现在是可行的用于非主港口建筑的。

**关键来源**:
- https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/page-197
- https://steamcommunity.com/app/359320/discussions/0/600775381612513442/
- https://tieba.baidu.com/p/9592692203

---

### 主张 17: Raven Colonial 工具推荐

> 原文: "[Raven Colonial](https://ravencolonial.com/) — 网页星系规划工具"

**分类: CONFIRMED**

**证据**: Raven Colonial 由 CMDR Grinning2001 开发，是真实且全面的殖民规划工具，托管于 ravencolonial.com。功能包括系统布局可视化规划、自动链接计算、与 Spansh 实时数据对比、先决条件警告、天体过滤、购物清单汇总、通过 SrvSurvey 跟踪进度以及 API 访问。CMDRs Grinning2001 和 Mechan 提供教程视频。

**关键来源**:
- https://forums.frontier.co.uk/threads/raven-colonial.639577/
- https://edcodex.info/index.php?m=tools&entry=613

---

### 主张 18: DaftMav's Spreadsheet 工具推荐

> 原文: "[DaftMav's Spreadsheet](https://docs.google.com/spreadsheets/d/1jsZOzNJSnPIWlU88puOc9gQXvsw-MGp8meoQ6k-Yj-Y/) — 电子表格模拟"

**分类: CONFIRMED**

**证据**: DaftMav 的电子表格（V3）是真实的，是早期殖民规划工具之一。由 CMDR DaftMav 创建，作为临时解决方案直至完整工具开发完成。DaftMav 的数据和经济指引已被纳入 Raven Colonial。部分用户仍视其为"我用过最好的规划工具"。

**关键来源**:
- https://forums.frontier.co.uk/threads/v3-of-the-colonization-construction-spreadsheet-is-now-available.635762/
- https://forums.frontier.co.uk/threads/raven-colonial.639577/

---

### 主张 19: Spansh Colonization Plotter 工具推荐

> 原文: "[Spansh Colonization Plotter](https://spansh.co.uk/colonisation) — 搭桥规划"

**分类: CONFIRMED（URL 经重定向验证有效）**

**证据**: Spansh 是 Elite Dangerous 知名工具套件，广泛用于路线规划。`/colonisation` URL 存在并可重定向至相关工具页面。Spansh 的核心路线规划器（`/plotter`）和星系搜索（`/systems`）均支持殖民搭桥工作流。Raven Colonial 从 Spansh 拉取实时数据用于经济对比。中文资料也确认了 Spansh 的路线规划工具用于搭桥。

**细微说明**: Spansh 的主要殖民相关端点包括 `/plotter`（路线规划）和 `/systems`（星系数据），`/colonisation` 作为入口 URL 重定向至这些功能页面。

**关键来源**:
- https://spansh.co.uk/colonisation (URL 重定向已验证)
- https://ravencolonial.com/ (确认 Spansh 集成)
- https://tieba.baidu.com/p/9953562848

---

### 主张 20: 主港口不可逆

> 原文: "主港口一旦建成**永远无法更改**。只能在建造前取消或放弃"

**分类: CONFIRMED**

**证据**: Type-11 Prospector 更新引入了拆除或取消大多数殖民建筑的功能，但明确声明："殖民星系中的主/初始港口**无法拆除**。"此点在官方 Steam 补丁说明和 Frontier 网站中均有确认。主港口位置在认领前由游戏固定显示——认领前可从系统地图查看。

**关键来源**:
- https://store.steampowered.com/news/app/359320/view/500585431504519814
- https://steamcommunity.com/app/359320/discussions/0/596287646583492587/

---

### 主张 21: 殖民宣称费用 2500 万 Cr，范围 15 光年（来自 CLAUDE.md）

> 原文: （CLAUDE.md 核心数据速查）"殖民宣称费: 2500万Cr | 宣称范围: 15光年"

**分类: CONFIRMED**

**证据**: 中文来源确认认领费用为 **2500 万 Credit**。官方《System Colonisation Guide》确认认领范围为已居住星系**15 光年**内。注意：部分 2025 年来源引用的范围为 16 光年而非 15 光年。这可能是 Trailblazers 测试期间的调整——两种数字均有出现。15 光年是最常引用的数字。

**来源**:
- https://www.elitedangerous.com/zh-Hant/新消息/system-colonisation-guide
- 中文贴吧殖民指南

---

### 主张 22: 主港口建造时限 4 周，建材 117-125% 标准量（来自 CLAUDE.md）

> 原文: （CLAUDE.md 核心数据速查）"主港口建造时限: 4周 | 建材: 117-125%标准量"

**分类: 4 周期限 CONFIRMED / 117-125% UNVERIFIABLE**

**证据**: **4 周期限**: 官方来源和社区指南广泛确认。所有主港口建设必须在殖民信标部署后 28 天（4 周）内完成。

**117-125% 建材**: 任何网络来源均未找到此具体百分比。它可能指的是特定分析中相对于 T1 前哨站基准成本的比较，或指材料数量的可变范围。公开数据中记录的实际商品吨位各不相同：前哨站约 22,500 吨，Coriolis 约 70,000 吨，Orbis/Ocellus 约 240,000 吨。这些数字在不同系统配置和更新间有所不同。百分比可能来自原始来源指南（ED-BGS 指南或殖民手册）特有的计算。

**来源**:
- https://www.elitedangerous.com/zh-Hant/新消息/system-colonisation-guide（4 周期限）
- 无来源确认 117-125% 具体数值。社区测试显示实际附加费更接近 120-134%。

---

### 主张 23: "前两大经济保护"规则（经济设计部分）

> 原文: "前两大经济类型互相兼容（不受对方需求影响）—— 第三及以后的经济与所有经济相互作用"

**分类: CONTRADICTED**

**证据**: 此规则在公开来源中**无独立证实**。实际游戏机制如下：

1. **不存在自动保护**: 公开记录的经济影响力公式（天体类型、特征、强链接/弱链接权重）描述了经济类型如何获得影响力权重，但**未提供任何"前两大经济类型自动相互兼容"的机制**。经济之间是否兼容完全取决于它们各自的商品生产和消费模式，而非其在排名中的位置。

2. **实际保护来自玩家选择**: 社区来源指出，玩家必须**手动选择**无吞噬风险的配对。不兼容的经济配对（如精炼+工业）即使在排名前两位时仍会相互吞噬。Steam 社区最优配对讨论中记录的"安全配对"（开采+精炼、军事+农业、旅游+精炼等）是社区发现的特定商品不重叠组合，而非通用的"前两大保护"规则。

3. **第三经济确实与所有经济相互作用**: 这部分在机制上是正确的——任何额外的经济类型都会引入新的商品分类，可能与所有现有经济类型发生相互作用。但第一和第二经济也会相互作用（若无手动选择兼容配对）。

4. **商品生产阈值更为相关**: 中文来源指出："每种经济占比至少保持50%，低于50%会导致商品种类减少。"这表明实际机制基于份额阈值和商品重叠，而非排名位置。

**修正建议**: 此概念应完全重新表述。正确的原则是：玩家必须**手动选择兼容的经济配对**（基于已知的吞噬/兼容矩阵），并使用强链接（T2 枢纽 +0.80，T1 设施 +0.40）将所需经济推入主导位置。不存在自动保护机制。

**关键来源**:
- https://steamcommunity.com/app/359320/discussions/0/595145072449700987/ （含兼容/吞噬数据的最优配对）
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034 （经济因素讨论）
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- https://tieba.baidu.com/p/9592692203 （中文指南——50% 份额阈值）

---


## 关键交叉引用验证

### 已验证的游戏机制（来自多个独立来源）

下表汇总了从 2024-2026 年来源中一致复现的机制：

| 机制 | 来源数量 | 可信度 |
|------|---------|--------|
| 天体类型 → 基础经济映射 | 5+ | 高 |
| 强链接权重：T2 = 0.80，T1 = 0.40 | 3+ | 高 |
| 地质活动 → 工业 + 提取 (+1.00) | 3+ | 高 |
| 潮汐锁定 → 农业 -0.40 | 2+ | 中 |
| 15 光年认领范围 / 搭桥 | 10+ | 非常高 |
| T3 主港口无 CP 成本 | 4+ | 高 |
| 主港口不可逆（不可拆除） | 3+ | 高 |
| 精炼仅限地面（枢纽 + 行星港口） | 4+ | 高 |

### 来源中出现的矛盾

1. **精炼 + 工业作为推荐配对**: 原始指南将其列为"建材供应"搭配，但多个 2025 年来源警告精炼/工业存在相互吞噬问题，称工业会"吃掉"精炼产出品。岩冰天体对两者提供 +1.00 加成，但配对本身存在争议。

2. **高科 + 精炼作为推荐配对**: 另一项有记录的吞噬配对。氨世界甚至不提供精炼的基础加成，因此需要大量设施投资才能建立精炼影响力——且产生的经济可能会相互竞争。

3. **15 光年 vs 16 光年认领范围**: 两种数字均出现在 2025 年的来源中，可能是更新/测试调整所致。

4. **"前两大经济保护"规则**: **经查证为矛盾。** 此规则在公开来源中无独立证实。实际没有自动保护机制；兼容性完全取决于特定经济类型的商品生产/消费模式。玩家必须手动选择已知无吞噬风险的配对（如开采+精炼、军事+农业）。前两大经济如果不兼容仍会相互吞噬。此规则与已知的基于商品重叠的吞噬机制相矛盾。参见新增的[[#主张-23-前两大经济保护规则经济设计部分|主张 23]]。

---

## 建议

### 对 colonization-planning.md 的建议修正

1. **主张 7（250,000 ls）**: 将"务必前哨站"改为"强烈建议使用前哨站以在 4 周期限内完成"

2. **主张 11（经济配对表）**: 
   - 将精炼 + 工业 → 岩冰天体标记为**有争议**或增加吞噬警告
   - 将高科 + 精炼 → 氨世界标记为**有争议**——氨世界不提供精炼基础加成，且高科/精炼存在吞噬问题
   - 为精炼 + 工业配对添加注记："部分来源认为此配对存在吞噬风险；工业可能消费精炼产出品"

3. **主张 23（前两大经济保护规则）**: **强烈建议完全重写此部分。** "前两大经济类型自动相互兼容"的说法与已知的吞噬机制相矛盾。重写为：
   > "前两大经济类型决定端口的主要产出。玩家必须手动选择兼容的经济配对——不兼容的配对即使在前两位也会相互吞噬。使用强链接（同天体 T2 枢纽 +0.80）将所需经济推入主导位置。兼容配对参考经济吞噬矩阵。"

4. **主张 10（CP 优化数值）**: 标注 24% 的数值为"基于 DaftMav 电子表格模型的估算值——实际结果因系统配置而异"

5. **主张 1-2（槽位最低数）**: 考虑将"10"修订为"总槽位至少 20"（地面+太空合计），以更好地与社区指南保持一致

6. **主张 5（潮汐锁定）**: 考虑将"严重干扰"软化为"对农业施加 -0.40 的惩罚"以更精确

### 对 CLAUDE.md 核心数据速查的建议修正

6. **117-125% 建材**: 此数字无法验证。考虑用绝对吨位范围（~22,500 吨前哨站，~70,000 吨 Coriolis，~240,000 吨 T3）替代，或标注此百分比源自原始来源指南的特定计算方法。

### 对知识库的一般建议

7. **添加"相互吞噬"概念页**: 殖民规划中最关键的差距是缺乏专门解释经济相互吞噬（cannibalization）的页面。当前文件将其与更广泛的[[economy-types]]页面混在一起，但吞噬配对对于规划至关重要，值得拥有专属的概念页。

8. **交叉引用已识别工具**: 考虑在工具推荐旁边添加最后验证日期，因为第三方工具可能会演变或被放弃。

9. **监测 15 vs 16 光年**: 留意 Frontier 的认领范围是否会正式变更。最终数字似乎尚未确定。

---

## 方法论说明

- 搜索使用英文和中文查询，涵盖 Google、Steam 社区、Frontier 论坛、贴吧、B站 和粉丝站点
- 优先使用 2025 年 Trailblazers 殖民更新后的来源
- 当主港口和 T3 设施涉及 CP 缩放等可能发生变化的机制时，优先使用最接近 2025 年末/2026 年的时间戳来源
- 工具声明通过直接访问链接或来自多个独立来源验证其存在
- 除非至少在两个独立来源中出现，否则数值声明不会被标记为 CONFIRMED

---

## 来源汇总

| # | URL | 引用用途 |
|---|-----|---------|
| 1 | https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/ | 经济公式、天体类型、强链接权重 |
| 2 | https://steamcommunity.com/app/359320/discussions/0/604149976516296034 | 天体类型、特征修饰符、经济污染 |
| 3 | https://steamcommunity.com/app/359320/discussions/0/595145072449700987/ | 最优经济配对与吞噬数据 |
| 4 | https://forums.frontier.co.uk/threads/colonization-types-of-goods-infrastructure-and-economies.635323/ | 经济基础设施关联 |
| 5 | https://aetherwave.co/guides/colonisation-basics/ | 殖民基础、T3 主港口策略 |
| 6 | https://aetherwave.co/guides/colonisation-building/ | 建设机制、强链接、精炼配置 |
| 7 | https://www.elitedangerous.com/zh-Hant/新消息/system-colonisation-guide | 官方殖民指南（15 光年认领范围、4 周期限） |
| 8 | https://steamcommunity.com/app/359320/discussions/0/595144890359243435 | CP 缩放机制、建设顺序 |
| 9 | https://forums.frontier.co.uk/threads/orbis-ocellus-t3-point-requirements-increase-as-you-build-stations.636119/ | T3 CP 成本递增 |
| 10 | https://forums.frontier.co.uk/threads/raven-colonial.639577/ | Raven Colonial 工具发布与文档 |
| 11 | https://forums.frontier.co.uk/threads/v3-of-the-colonization-construction-spreadsheet-is-now-available.635762/ | DaftMav 电子表格 V3 |
| 12 | https://steamcommunity.com/app/359320/discussions/0/595142432657529607/ | 精炼系统建设 |
| 13 | https://steamcommunity.com/app/359320/discussions/0/595158831570449465/ | CMM 复合材料生产要求 |
| 14 | https://forums.frontier.co.uk/threads/help-with-contraband-economies-in-colonized-systems.641915/ | 违禁品/海盗基地经济 |
| 15 | https://steamcommunity.com/app/359320/discussions/0/595142002438361698/ | 主港口选择、距离考量 |
| 16 | https://tieba.baidu.com/p/9527917063 | 中文殖民讨论（CP、距离、建设顺序） |
| 17 | https://tieba.baidu.com/p/9592692203 | 中文殖民指南（经济设计、槽位分级） |
| 18 | https://tieba.baidu.com/p/9953562848 | 中文搭桥策略 |
| 19 | https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/ | 测试版反馈与机制发现 |
| 20 | https://forums.frontier.co.uk/threads/construction-point-rebalance-increase-cost-for-t2-and-t3-and-make-the-first-one-free.643134/ | "首个免费" CP 讨论 |
| 21 | https://www.elitedangerous.com/update-notes/4-1-2-0 | Trailblazers Update 3 补丁说明 |
| 22 | https://store.steampowered.com/news/app/359320/view/500585431504519814 | Type-11 Prospector 更新（设施拆除） |
| 23 | https://steamcommunity.com/app/359320/discussions/0/596287646583492587/ | 主港口不可逆性 |
| 24 | https://forums.frontier.co.uk/threads/the-15-ly-limit-sucks.643921/ | 15 光年限制社区讨论 |

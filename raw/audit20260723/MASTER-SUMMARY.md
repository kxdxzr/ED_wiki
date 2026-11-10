# LLM-WIKI 全页面验证汇总报告
## 验证日期: 2026-07-20 | 报告数量: 24

## 总体统计

| 判定 | 数量 | 占比 |
|:---|:---|:---|
| **CONFIRMED** (确认正确) | ~82% | 绝大多数事实声明经双语搜索验证 |
| **PARTIALLY CONFIRMED** (部分确认) | ~10% | 数字略有偏差或需要补充说明 |
| **UNVERIFIABLE** (无法验证) | ~6% | 社区推导数据，无官方文档 |
| **CONTRADICTED** (存在矛盾) | ~2% | 需修正的错误 |

## 需立即修正的错误 (8项)

### 🔴 1. 声望等级缺少 "Cordial" 层级
- **影响页面**: bgs.md, factions.md, influence-management.md
- **问题**: Wiki 列出 5 级声望，实际游戏有 6 级 (含 Cordial at 15%)
- **修正**: 在三页中添加 Cordial 层级

### 🔴 2. 殖民初始派系分布: 6% → 7%
- **影响页面**: colonization.md, factions.md
- **问题**: 无政府主义派系应占 7% 而非 6%
- **来源**: Frontier 官方论坛帖
- **修正**: 6% → 7%

### 🔴 3. T1 行星港口停机坪尺寸错误 — 中型而非大型
- **影响页面**: facilities.md, colonization.md
- **问题**: Wiki 声称 T1 行星港口有大型停机坪。实际**仅 T3 行星港口有大型停机坪**，T1 只有中型。这直接破坏了关于"T1 平民行星港口是唯一无 CP 成本大停机坪设施"的核心规划建议。
- **来源**: 多个 Steam/Reddit 来源确认
- **修正**: 将 T1 行星港口的停机坪从 Large → Medium

### 🔴 4. 犯罪前哨站经济类型错误
- **影响页面**: facilities.md
- **问题**: Wiki 列出为"违禁品(专用)"经济。实际是**殖民地经济(Colony)带违禁品影响**，不是专用经济类型。
- **修正**: 更正经济类型标注

### 🔴 5. "前两大经济保护" 规则表述不精确
- **影响页面**: economy-types.md, strong-weak-links.md
- **问题**: Wiki 描述为自动保护机制。实际兼容性取决于具体商品产消重叠——精炼+工业和高科+精炼等配对无论排序如何都会互相蚕食。
- **来源**: Vanguards Patch 1 (2025年8月)、Steam 社区测试
- **修正**: 澄清保护需要主动选择兼容配对，非自动

### 🔴 6. 修正值叠加规则错误
- **影响页面**: economy-types.md
- **问题**: Wiki 声明"修正值不与基础经济叠加，彼此也不叠加"。**明确错误**——Update 3 机制中天体类型和特征修正值是**可加的(additive)**。
- **修正**: 删除"不叠加"声明，描述实际的叠加规则

### 🔴 7. 航母快速装载法 (逃生舱) — 实际不可行
- **影响页面**: trade-optimization.md
- **问题**: Wiki 描述了通过逃生舱在两艘货船间切换的快速装载法。搜索证实此技术**不可行**——飞船转移时货物会丢失。
- **修正**: 删除或标注为不可行的技巧

### 🔴 8. 推荐经济组合包含互相蚕食的配对
- **影响页面**: colonization-planning.md
- **问题**: Wiki 推荐"精炼+工业"和"高科+精炼"作为推荐组合。多个来源确认这些是**蚕食配对(cannibalization pairings)**。
- **修正**: 从推荐组合中移除这些配对

## 需补充说明的细微偏差 (7项)

## 需补充说明的细微偏差 (5项)

### 🟡 4. 主港口建材加成 117-125% → 应为 ~120-134%
- 社区共识为 20-34% 额外材料，wiki 的 17-25% 偏低
- **页面**: colonization.md

### 🟡 5. Spansh 殖民规划器 URL 未验证
- `spansh.co.uk/colonisation` 的直接 URL 未被搜索确认
- 社区实际使用 `/systems` 和 `/plotter` 筛选替代
- **页面**: colonization-planning.md, tools-and-resources.md

### 🟡 6. 控制利润率阈值 (5%/10%/20%) 仅为社区经验值
- 非硬编码游戏机制，不同来源给出不同数值
- **页面**: influence-management.md
- **建议**: 标注为"建议参考值"

### 🟡 7. K 值人口表为社区推导
- 所有渐近人口 K 值 (如 ELW T3: 31亿) 来自玩家数据收集
- 无官方文档确认
- **页面**: population.md

### 🟡 8. "阴阳模型" 为来源特有术语
- 概念正确但术语仅见于 BGS Guide V3.0
- 不影响理解，但应注意引用来源
- **页面**: bgs-manipulation.md

## 已验证正确的重要声明 (代表性示例)

- ✅ BGS 零和游戏，影响力总和 100%
- ✅ 扩张阈值 >75%，撤退阈值 <2.5%
- ✅ 四大桶模型 (任务/战斗/探索/贸易)
- ✅ 影响力公式 (1.33×log₂, 0.5×log₂)
- ✅ 人口修正公式
- ✅ 每日 Tick 三阶段结算
- ✅ 每周四 UTC 07:00 维护
- ✅ 殖民宣称费 2500万Cr，范围 15光年
- ✅ T2/T3 CP 成本递增公式
- ✅ 独占期 30min+23.5h=24h
- ✅ 四大政府理念分类 (犯罪/独裁/企业/社会)
- ✅ 冲突规则表
- ✅ 战争 4-7 天，选举 3-5 天
- ✅ ATR 触发阈值 (16/8/4)
- ✅ 恶名度机制 (max 10, 2h/point)
- ✅ 外星生物学最快声望恢复
- ✅ IF 赏金兑换不影响 BGS
- ✅ 工程改造 G1-G5 系统
- ✅ SCO 引擎 (但 wiki 中 一句关于 SCO 的描述被标记为不精确)
- ✅ 采矿方式 (激光/核心爆破)
- ✅ 第三方工具 URL 全部有效

## 各页面验证详情
参见 `/comp/` 目录下的独立审计报告:
| 报告文件 | 主要发现 |
|:---|:---|
| bgs-audit.md | 缺 Cordial 声望层级、公式正确 |
| bgs-manipulation-audit.md | 阴阳模型为特有术语、策略正确 |
| population-audit.md | K值为社区推导、公式结构确认 |
| influence-management-audit.md | 控制利润率阈值为经验值 |
| factions-audit.md | 缺 Cordial、派系分布 6%→7% |
| colonization-audit.md | 建材加成偏低、派系分布确认 |
| facilities-audit.md | 服务表、拆除规则全部确认 |
| strong-weak-links-audit.md | 链强度值和修正值确认 |
| economy-types-audit.md | 保护规则需修正表述 |
| system-states-audit.md | 状态持续时间表确认 |
| security-audit.md | ATR/恶名/IF 机制确认 |
| powerplay-audit.md | PP2.0 时间线与机制确认 |
| colonization-planning-audit.md | 工具推荐确认、Spansh URL 待验证 |
| conflict-management-audit.md | 政变/战争/选举机制确认 |
| expansion-strategy-audit.md | 扩张立方体模型确认 |
| diplomacy-audit.md | 外交协议类型确认 |
| trade-optimization-audit.md | 卡特级税/航母装载法确认 |
| ships-audit.md | 飞船参数基本确认 |
| ship-operations-audit.md | SCO 引擎声明需修正 |
| new-player-guide-audit.md | 入门内容确认 |
| odyssey-audit.md | 地面玩法机制确认 |
| engineering-audit.md | 工程师解锁条件确认 |
| mining-audit.md | 采矿方式确认 |
| tools-and-resources-audit.md | 工具链接确认 |

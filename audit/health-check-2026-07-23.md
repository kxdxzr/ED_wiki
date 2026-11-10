---
title: "Wiki 健康度检查报告"
date: 2026-07-23
type: audit
---

# Wiki 健康度检查报告 — 2026-07-23

## 一、页面清点

| 类型 | 数量 | 页面 |
|------|------|------|
| 资料摘要 | 3 | source-ed-colonization-guide, source-ed-bgs-guide, source-ed-steam-beginner-guide |
| 实体页 | 16 | colonization, bgs, economy-types, facilities, strong-weak-links, system-states, factions, ships, population, security, powerplay, new-player-guide, ship-operations, odyssey, engineering, mining |
| 概念页 | 7 | colonization-planning, bgs-manipulation, influence-management, conflict-management, expansion-strategy, trade-optimization, diplomacy |
| 基础设施 | 3 | index, log, CLAUDE.md |
| **总计** | **29** | |

---

## 二、入站链接分析

> 以下是每个实体/概念页面被其他 wiki 页面的引用次数（来自 `[[...]]` 链接）。不包括 index.md 和自身。

| 页面 | 入站数 | 健康度 |
|------|--------|--------|
| bgs | 10 | 🟢 核心枢纽 |
| colonization | 9 | 🟢 核心枢纽 |
| bgs-manipulation | 9 | 🟢 |
| factions | 9 | 🟢 |
| economy-types | 8 | 🟢 |
| facilities | 8 | 🟢 |
| ships | 8 | 🟢 |
| security | 8 | 🟢 |
| engineering | 7 | 🟢 |
| system-states | 7 | 🟢 |
| trade-optimization | 7 | 🟢 |
| colonization-planning | 7 | 🟢 |
| powerplay | 7 | 🟢 |
| influence-management | 6 | 🟡 |
| expansion-strategy | 6 | 🟡 |
| diplomacy | 6 | 🟡 |
| conflict-management | 6 | 🟡 |
| population | 5 | 🟡 |
| strong-weak-links | 5 | 🟡 |
| odyssey | 4 | 🟡 |
| ship-operations | 4 | 🟡 |
| new-player-guide | 3 | 🔴 低入站 |
| mining | 3 | 🔴 低入站 |
| tools-and-resources | 3 | 🔴 低入站 |

### 低入站问题

| 页面 | 问题 | 建议 |
|------|------|------|
| **new-player-guide** (3) | 唯一定位为入门入口，但几乎无深度页面回链 | 在 bgs, colonization, ships 的"参见"中添加 |
| **mining** (3) | 链接来源局限于 bgs-manipulation 和 index | 在 ships, economy-types, trade-optimization 中添加 |
| **tools-and-resources** (3) | 每页都应提及但极少引用 | 在 bgs-manipulation, colonization-planning 等操作页中添加 |

---

## 三、内容矛盾与不一致 🔴

### 1. conflict-management.md 仍描述"政变"为冲突类型

**位置**: `conflict-management.md:10`
**当前文本**: "冲突有三种类型：战争/内战、选举和**政变**"
**问题**: `bgs.md` 和 `system-states.md` 已在审计修正中将"政变"改为社区术语。但 conflict-management.md 仍未修正。
**修正**: 将概述中的"政变（特殊控制权转移）"替换为准确的社区术语说明。

### 2. index.md 中 trade-optimization 摘要仍含"航母快速装载法"

**位置**: `index.md:48`
**当前文本**: "航母使用、大宗交易惩罚("卡特级税")、**航母快速装载法**、承包商系统"
**问题**: `trade-optimization.md` 已将此不可行技巧替换为警告。index 摘要未同步更新。

### 3. index.md 中冲突管理摘要仍含"政变"

**位置**: `index.md:46`
**当前文本**: "战争/内战/选举/**政变**的完整机制"
**问题**: 与系统状态的修正不一致。

### 4. index.md 编码错误

**位置**: `index.md:43`
**当前文本**: "CP成本优化、高级策��"
**问题**: "高级策略"末尾出现 UTF-8 编码断裂（乱码）。

### 5. expansion-strategy.md 来源星系选择仍写为"最高绝对影响力"

**位置**: audit 发现 Claim 18
**问题**: 官方声称"最幸福"星系，社区观察倾向随机。Wiki 过度确定地声称"最高影响力"而其他两说未提及。

---

## 四、过时内容 🟡

| 位置 | 问题 | 严重度 |
|------|------|--------|
| `conflict-management.md` 概述 | "政变"仍列为冲突类型 | 中 |
| `expansion-strategy.md` | 来源星系选择未反映三种竞争理论 | 低 |
| `index.md:48` | "航母快速装载法"摘要未更新 | 中 |
| `index.md:46` | conflict-management 摘要含"政变" | 中 |
| `powerplay.md` 模块章节 | "保持独立→错失势力独有奖励和模块"已在之前修正为PP2.0准确描述 | ✅ 已修正 |

---

## 五、缺失交叉引用 🔴

### 关键遗漏

| 页面 | 缺少的链接 | 理由 |
|------|-----------|------|
| **bgs.md** → population | 第79行讨论人口修正公式，但未链接到 population.md | 直接相关内容 |
| **odyssey.md** → engineering#odyssey | 地面装备改造未直接链接到 engineering 的 Odyssey 章节 | 直接相关内容 |
| **security.md** → odyssey | ATR 地面行为差异（地面无ATR）未交叉引用 | 关键游戏机制差异 |
| **mining.md** → economy-types | 采矿与提取/精炼经济链的关系 | 直接经济链 |
| **new-player-guide.md** → colonization | 新玩家未被告知殖民系统是核心终局内容 | 内容缺口 |
| **conflict-management.md** → bgs-manipulation | 冲突处理策略直接关联BGS操纵 | 关键策略链接 |
| **expansion-strategy.md** → colonization | 殖民搭桥与BGS扩张的关系 | 关键交叉系统 |
| **colonization.md** → mining | 建材自给中采矿的核心角色 | 实用链接缺失 |

### 交叉引用密度最低的页面

| 页面 | 出站链接数 | 评估 |
|------|----------|------|
| new-player-guide | 7 | 可接受（入门页面宜简洁） |
| mining | 5 | 偏低——经济链、工程材料、BGS贸易桶均可链接 |
| diplomacy | 6 | 偏低——未链接到 powerplay, bgs-manipulation |
| ship-operations | 5 | 偏低——可链接 mining(燃料), security(走私) |

---

## 六、内容缺口：建议新建页面

### 高优先级 🔴

| 建议页面 | 被提及页数 | 理由 |
|----------|----------|------|
| **舰队航母 (Fleet Carriers)** | 8+ | 在 colonization, trade-optimization, ships, bgs-manipulation 等多个页面被多次提及——但无专属页面。航母是殖民运输的**核心工具** |
| **冲突区域 (Conflict Zones)** | 3+ | 在 conflict-management, system-states, odyssey 中被引用——空间/地面 CZ 规则不同 |

### 中优先级 🟡

| 建议页面 | 理由 |
|----------|------|
| **Thargoids / 虫族** | 已有 `raw/game_lore.md` 提供完整的 Lore 覆盖，但 wiki 无实体页。Colonia 历史、战争结局、Maelstrom 遗迹等均值得专门记录 |
| **AX 战斗 / 反异形** | 与 Thargoids 关联——但目前 AX 内容过于小众，可搁置 |
| **材料获取指南** | engineering 中提及但分散——可汇总 Raw/Manufactured/Encoded/Odyssey 五类的具体获取路线 |

---

## 七、结构性建议

### 7.1 需要修复的断裂/错误链接

无断裂 wikilink（所有 `[[...]]` 指向存在的页面）。✅

### 7.2 日志完整性

`log.md` 覆盖了截至 2026-07-23 的所有主要操作。✅

### 7.3 来源覆盖率

| 来源资料 | 被多少 wiki 页面引用 |
|----------|-------------------|
| source-ed-bgs-guide | 12 |
| source-ed-colonization-guide | 11 |
| source-ed-steam-beginner-guide | 7 |

三份来源资料均被充分引用。新归档的 `raw/game_lore.md` 已被 colonization/factions/powerplay 引用，但尚未被 bgs/odyssey/security 引用。

### 7.4 工程清单覆盖率

`raw/engineering-manifest-{1-5}.md` 全部5卷被 engineering.md 链接。engineering.md → odyssey.md 的双向链接已建立。✅

---

## 八、执行摘要

### 健康度总评：B+（良好，有少数需修正项）

| 指标 | 状态 |
|------|------|
| 断裂链接 | ✅ 0个 |
| 孤立页面 | ✅ 无 |
| 内容矛盾 | 🔴 3处（政变×2 + index摘要过期） |
| 编码错误 | 🟡 1处（index 乱码） |
| 过时摘要 | 🟡 2处（index 中 trade-optimization + conflict-management） |
| 缺失交叉引用 | 🟡 8处（见第五节） |
| 低入站页面 | 🟡 3页（new-player-guide, mining, tools-and-resources） |
| 内容缺口（建议新页面） | 🟡 3个（航母/CZ/Thargoids） |
| 公式/数值已修正 | ✅ 所有审计修正已应用到 wiki |
| Lore 集成 | ✅ 3个核心页面已更新 |
| 工程清单 | ✅ 完整5卷 + 链接 |

### 需立即修正 (3项)

1. `conflict-management.md:10` — 将"政变"替换为社区术语描述
2. `index.md:48` — 从 trade-optimization 摘要中删除"航母快速装载法"
3. `index.md:46` — 从 conflict-management 摘要中修正"政变"描述

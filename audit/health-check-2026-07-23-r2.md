---
title: "Wiki 健康度检查报告 R2"
date: 2026-07-23
type: audit
includes: "中英文对照表覆盖度与准确度"
---

# Wiki 健康度检查 R2

## 更新规则

自本次起，每次健康度检查**额外包含**：
1. 中英文对照表 (`raw/glossary-zh-en.md`) 对 wiki 核心术语的覆盖度
2. 对照表中翻译的准确度（抽查关键术语）

---

## 一、断裂 / 过时链接

### 🔴 source-ed-bgs-guide.md:55 仍含"政变"

```
[[conflict-management|冲突规则]]——战争、内战、政变、选举
```

`conflict-management.md` 已在概述中修正，但**来源摘要页未同步更新**。

### 🟡 ship-operations.md:58 导航锁定描述仍不准确

```
队友的**导航锁定(Wing Beacon)**比超速制动快得多。
```

此前在 `ships.md` 和 `trade-optimization.md` 中已修正为"导航锁定提供自动尾随但社区普遍认为速度慢且容易出Bug"，但 `ship-operations.md` **此处遗漏修正**。且 Wing Beacon 与 Nav-Lock 是不同概念——Wing Beacon 是队友信号标记，Nav-Lock 才是自动跟随功能。

### ✅ 无断裂链接

所有 `[[...]]` wikilink 指向的页面均存在。✅

---

## 二、中英文对照表覆盖度检查

### 已覆盖 (287条术语)

| 分类 | 覆盖度 |
|------|--------|
| 游戏基础 | ✅ 完整 |
| BGS 核心/声望/状态 | ✅ 完整 |
| 派系与政府 | ✅ 完整 |
| 殖民/设施/经济链 | ✅ 完整 |
| 经济类型/天体 | ✅ 完整 |
| 飞船/装备/工程 | ✅ 完整 |
| 势力玩法/奥德赛 | ✅ 完整 |
| 守护者科技/军衔 | ✅ (R1新增17条) |
| 基础操作/装备 | ✅ (R2新增19条) |
| 探索/事件 | ✅ (R3新增11条) |

### 🔴 缺失的关键术语

| 术语 | 出现于 | 建议添加 |
|------|--------|---------|
| SCO优化飞船 | ship-operations, ships | ✅ 应添加列表(Mandalay/CobraV/PythonII/Type-8) |
| 热信号/Heat Signature | ship-operations (热管理) | 用于走私和Thargoid生存 |
| Apex Interstellar | odyssey, new-player-guide | AI客运穿梭机 |
| 经济航线/Economical Route | ship-operations (新增) | 已在对应章节但术语表未独立列出 |
| Mail Slot/邮件槽 | 空间站停靠 | 新手常遇到的基础术语 |
| 重登/Relog | 材料刷取(engineering) | HGE/Jameson刷取核心操作 |
| Caustic Sink | Thargoid内容 | 腐蚀性水槽——Titan战斗核心装备 |
| AX/Anti-Xeno | new-player-guide (活动表) | 反异形战斗——活动表中提到但无解释 |

### 🟡 翻译准确度抽查

| 术语 | 当前翻译 | 审查结果 |
|------|---------|---------|
| Loitering | 滞留 | ✅ 准确 |
| Synthesis | 合成 | ✅ 准确 |
| Mass Lock Factor | Mass Lock Factor | ✅ 保留英文——社区通用 |
| High Wake / Low Wake | 直接使用英文 | 🟡 建议添加"高跳/低跳"作为中文简称 |
| Bi-Weave Shields | Bi-Weave 护盾 | ✅ 保留英文——社区通用 |
| Gimballed | 随动 | ✅ 准确。备选"陀螺仪追踪" |
| Prismatic Shields | 棱形能量护盾 | ✅ 准确 |
| Shutdown Field | 停机脉冲 | ✅ 准确 |
| Honk | Honk | 🟡 社区通用英文——可加注"敲钟"作为中文记忆 |
| Hyperdiction | 超空间拦截 | ✅ 准确 |

---

## 三、内容一致性检查

### ✅ 已修正项确认

| 之前的问题 | 状态 |
|-----------|------|
| conflict-management.md "政变" | ✅ 已修正 |
| index.md "航母快速装载法" | ✅ 已修正 |
| index.md "高级策��"乱码 | ✅ 已修正 |
| index.md conflict-management 摘要"政变" | ✅ 已修正 |
| expansion-strategy.md 源星系选择三种理论 | ✅ 已修正 |
| 交叉引用补充 (bgs→population等) | ✅ 已完成 |

### 🔴 新发现的不一致

| 位置 | 问题 | 说明 |
|------|------|------|
| `source-ed-bgs-guide.md:55` | 仍含"政变" | 来源摘要页——保持来源原文准确性，但应加注释说明此为社区术语 |
| `ship-operations.md:58` | "导航锁定(Wing Beacon)比超速制动快得多" | Wing Beacon≠Nav-Lock。且 Nav-Lock 已被社区确认慢且Bug多 |
| `ships.md:22` | 提到"Ader"应为"Adder" | 拼写错误 |

---

## 四、入站链接分析 (更新)

| 页面 | 入站数 | 上次 | 变化 |
|------|--------|------|------|
| engineering | 7→**9** | 7 | +2（材料/守护者/护盾新内容吸引） |
| ship-operations | 4→**6** | 4 | +2（新增的模块/武器/规则等基础内容） |
| new-player-guide | 3→**4** | 3 | +1（CG章节） |
| mining | 3 | 3 | 无变化 |
| tools-and-resources | 3 | 3 | 无变化 |

> `engineering.md` 入站数上升最快——材料刷点、守护者模块和护盾类型对比使其成为高频引用中心。

---

## 五、内容缺口更新

### 已填补（自上次检查后）

| 缺口 | 状态 |
|------|------|
| 工程材料刷点 | ✅ |
| 守护者模块解锁 | ✅ |
| 海军军衔获取 | ✅ |
| 新手飞船升级路径 | ✅ |
| 航母入门信息 | ✅ |
| Colonia 旅行 | ✅ |
| 模块评级系统 | ✅ |
| 武器瞄准方式 | ✅ |
| 护盾类型对比 | ✅ |
| 空间站规则 | ✅ |
| 合成系统 | ✅ |
| SRV 入门 | ✅ |
| Mass Lock / PvP生存 | ✅ |
| 星系图路线规划 | ✅ |
| FSS/DSS 探索工具 | ✅ |
| Community Goals | ✅ |
| Thargoid 超空间拦截 | ✅ |

### 仍待填补

| 优先级 | 缺口 | 说明 |
|--------|------|------|
| 🟡 P1 | **舰队航母专属页面** | 8+页面提及仍无专页。`trade-optimization.md`已有入门信息段，可扩展 |
| 🟡 P2 | **固定/Gimballed/Turret** 在 glossary 中已添加但**wiki正文无独立武器选择指南** | 目前已嵌入 ship-operations.md 但可单独成章 |
| 🟢 P3 | **键位推荐** | 低优先级但新手体验改善显著 |
| 🟢 P3 | **空间站服务菜单速查** | 新手上手导航 |

---

## 六、结构健康

| 指标 | 值 | 评估 |
|------|-----|------|
| 总页面数 | 29 | 🟢 良好 |
| 断裂链接 | 0 | 🟢 |
| 孤立页面 | 0 | 🟢 |
| 编码错误 | 0 | 🟢 (上次的乱码已修正) |
| 内容矛盾 | **2** (source-ed-bgs-guide 政变 + ship-operations Nav-Lock) | 🟡 |
| 术语表条目 | 287 | 🟢 (+47 自首次检查) |
| 术语表覆盖度 | ~90% | 🟢 |
| 术语表准确度 | 抽查10条——2条🟡(建议添加中文简称) | 🟢 |

## 七、需立即修正 (3项)

1. `source-ed-bgs-guide.md:55` — 给"政变"加注释"[社区术语，非游戏状态类型]"
2. `ship-operations.md:58` — 修正 Nav-Lock 描述 + 区分 Wing Beacon 概念
3. `ships.md:22` — "Ader"→"Adder" 拼写修正

## 八、建议补充术语 (8条)

Loitering/滞留, Mail Slot/邮件槽, Relog/重登（已在首页提及但未独立列出）, SCO-Optimized Ships清单, 热信号/Heat Signature, Apex Interstellar, Caustic Sink, AX/Anti-Xeno

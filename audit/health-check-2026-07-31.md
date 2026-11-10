---
title: "Wiki 健康度检查报告 R3"
date: 2026-07-31
type: audit
includes: "中英文对照表覆盖度与准确度"
---

# Wiki 健康度检查 R3

## 一、基础检查：断裂链接 / 锚点 / 孤立页面 / 编码

### 🔴 已修正：4 个不精确锚点（含 2 个指向不存在章节）

| 位置 | 原锚点 | 问题 | 修正后 |
|------|--------|------|--------|
| `engineering.md:77` | `[[#odyssey-地面工程改造]]`（页内） | engineering.md 无此标题——实际章节为"地面套装与武器 (Odyssey)" | `[[#地面套装与武器-Odyssey]]` |
| `odyssey.md:44` | `[[engineering#odyssey-地面工程改造]]` | 同上，跨页锚点 | `[[engineering#地面套装与武器-Odyssey]]` |
| `ship-operations.md:363` | `[[#合成系统]]`（页内） | 标题为"合成系统 (Synthesis)"，锚点需为精确形式 | `[[#合成系统-Synthesis]]` |
| `ship-operations.md:615` | `[[engineering#mercgear--merc-coins-改造项目]]` | engineering.md 无 MercGear 章节——MercGear 内容位于"地面套装与武器"章节 | `[[engineering#地面套装与武器-Odyssey]]` |
| `ships.md:22` | `[[factions#海军军衔]]` | 标题为"海军军衔 (Naval Rank)" | `[[factions#海军军衔-Naval-Rank]]` |
| `powerplay.md:224` | `[[colonization#殖民地与-powerplay-整合]]` | 标题为"殖民地与 PowerPlay 整合"，大小写不匹配 | `[[colonization#殖民地与-PowerPlay-整合]]` |

### 🔴 已修正：1 个编码错误

- `log.md:113` — "扩张立方体√3公��" 乱码 → 已修正为"公式"

### 🔴 已修正：fsd-technology 孤立页面

- `fsd-technology.md`（07-24 创建）此前**仅有 index 一个入口**，无内容页引用
- 已添加 3 处交叉引用：`ship-operations.md` SCO引擎章节、`engineering.md` FSD改造章节、`ships.md` 探索船推荐段
- 入站：0 → **3**

### ✅ 无指向不存在页面的断裂链接

所有 `[[...]]` wikilink 指向的页面均存在。✅

## 二、内容检查

### ✅ R2 遗留 3 项均已修正（验证通过，无需处理）

| R2 问题 | 状态 |
|---------|------|
| source-ed-bgs-guide.md:55 "政变" | ✅ 已含社区术语注（"60%触发机制(社区称"政变")"） |
| ship-operations.md:58 Nav-Lock/Wing Beacon 混淆 | ✅ 已区分两概念并注明社区负面评价 |
| ships.md "Ader" 拼写 | ✅ 已修正为 "Adder" |

### ✅ 关键数据跨页面一致性抽查（4 组全部一致）

| 数据点 | 抽查页面 | 结果 |
|--------|---------|------|
| 殖民派系分布 60% | colonization / factions | ✅ 一致 |
| T1 行星港口仅中型停机坪 | facilities / colonization | ✅ 一致 |
| 声望层级 Cordial 15% | factions / bgs | ✅ 一致 |
| 工程抗性硬上限 75% (4.3.0.1) | engineering | ✅ 一致 |
| 航母 500ly / 25,000t | fleet-carriers | ✅ 与 index/CLAUDE.md 一致 |

### ✅ 摘要一致性抽查

- `fsd-technology`、`fleet-carriers` 的 index 摘要与页面实际内容一致
- 未发现过时摘要

## 三、术语表检查（raw/glossary-zh-en.md）

### ✅ R2 建议的 8 条术语已全部补充（R2→R3 期间）

Loitering/违规停船、Mail Slot/邮件槽、Relog/重登录、SCO优化飞船（含 7 型清单）、Heat Signature/热信号、Apex Interstellar、Caustic Sink、AX/反异形战斗 — 全部在表中（§六、§二十等章节）。

### ✅ 翻译准确度抽查 10 条

| 术语 | 对照表翻译 | 审查 |
|------|-----------|------|
| Supercruise | 超巡航 | ✅ |
| Thargoid Hyperdiction | Thargoid 超空间拦截 | ✅ |
| Fuel Scoop | 油勺 | ✅ |
| Shutdown Field Neutraliser | 停机力场中和器 | ✅ |
| Prismatic Shield Generator | 棱形能量护盾 | ✅（含 PP 2.0 解锁注） |
| Cold Orbiting | 冷环绕 | ✅ |
| Mass Lock Factor | 质量锁定系数 | ✅ |
| Silent Running | 静默飞行 | ✅ |
| Overcharged | 过度充能 | ✅ |
| High/Low Wake | 高跳/低跳（中文简称） | ✅（R2 建议已落地） |

### 术语表规模

621 行条目（重构后）。覆盖度评估：🟢 良好。

## 四、入站链接分析

| 页面 | 入站数 | 状态 |
|------|--------|------|
| fsd-technology | 0 → **3** | 🔴 已修正（孤立→达标） |
| mining | 2 → **4** | 🔴 已修正（<3 警告→达标） |
| anti-xeno | 3 | ✅ 边界 |
| fleet-carriers | 3 | ✅ 边界 |
| tools-and-resources | 3 | ✅ 边界 |

入站补充位置：`trade-optimization.md` 经济链（Extraction 采矿→矿物）、`engineering.md` 材料系统表（Raw 获取方式）。

## 五、来源覆盖率

30/31 页含"## 来源"章节。例外：
- `log.md` — 操作日志，无需来源 ✅
- `new-player-guide.md` — 🟡 无独立来源章节（已在相关页面引用 `[[source-ed-steam-beginner-guide]] — 本页面的原始资料来源`）。建议 R4 添加独立来源章节

## 六、结构健康指标

| 指标 | 值 | 评估 |
|------|-----|------|
| 总页面数 | 31（29 内容页 + index + log） | 🟢 |
| 断裂链接（页面级） | 0 | 🟢 |
| 断裂锚点 | 0（本次修正 6 处） | 🟢 |
| 孤立页面 | 0（fsd-technology 已修复） | 🟢 |
| 入站 <3 | 0（mining 已修复） | 🟢 |
| 编码错误 | 0（log.md 乱码已修复） | 🟢 |
| 内容矛盾 | 0 | 🟢 |
| 术语表条目 | 621 行 | 🟢 |
| 术语表覆盖度 | R2 建议 8 条全部覆盖 | 🟢 |
| 术语表准确度 | 抽查 10 条全部准确 | 🟢 |
| 摘要一致性 | 抽查通过 | 🟢 |

## 七、本次修正清单（10 项）

1. `log.md:113` — 乱码"公��"→"公式"
2. `engineering.md:77` — 页内锚点 `#odyssey-地面工程改造` → `#地面套装与武器-Odyssey`
3. `odyssey.md:44` — 锚点 `engineering#odyssey-地面工程改造` → `engineering#地面套装与武器-Odyssey`
4. `ship-operations.md:363` — 页内锚点 `#合成系统` → `#合成系统-Synthesis`
5. `ship-operations.md:615` — 锚点 `engineering#mercgear--merc-coins-改造项目` → `engineering#地面套装与武器-Odyssey`
6. `ships.md:22` — 锚点 `factions#海军军衔` → `factions#海军军衔-Naval-Rank`
7. `powerplay.md:224` — 锚点 `colonization#殖民地与-powerplay-整合` → `colonization#殖民地与-PowerPlay-整合`
8. `fsd-technology.md` 孤立修复：+`ship-operations`(SCO章节)、+`engineering`(FSD章节)、+`ships`(探索推荐)
9. `mining.md` 低入站修复：+`trade-optimization`(经济链)、+`engineering`(Raw材料表)
10. `new-player-guide.md` — 🟡 待改进项（未改）：独立来源章节

## 八、待改进项（R4 候选）

| 优先级 | 项目 | 说明 |
|--------|------|------|
| 🟡 P2 | new-player-guide.md 独立来源章节 | 当前经 source 摘要页间接引用，建议正文尾部独立列出 |
| 🟢 P3 | 入站边界页面观察 | anti-xeno / fleet-carriers / tools-and-resources 均为 3 入站，R4 复查时优先补充 |

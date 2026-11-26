---
tags: [meta, audit]
type: meta
---

# 数据时效与口径 (Data Freshness)

## 原则

- **没有日期的数值/推荐断言，视为待核验**。攻略类内容尤其容易在没有日期的情况下悄悄过时：船型强度、赚钱效率、路线、价格、版本机制都会变。
- 每条关键断言应带**来源 + 抓取/核验日期**；无法给出日期的，标注“社区口径，需实时核对”。
- `log.md` 是历史记录，`source-*.md` 是原始资料快照，二者**不改写**；从它们复制进实体页的内容要单独核验。

## 数据源时效表（截至 2026-11-26）

| 数据源 | 快照/口径日期 | 状态 | 用途 |
|--------|---------------|------|------|
| EDSY `eddb.js` + `raw/ship/`、`raw/module/` | 2026-10-21 | 较新（约 5 周） | 模块/飞船 stock 数值、蓝图（仍以游戏内为准） |
| Fandom ED Wiki 抓取（permits / commodities / materials / odyssey-materials 等） | 2026-11-11～19 | 新 | 分类、描述、许可、材料来源 |
| INARA Technology Broker / Powerplay 指南 | 2026-11-26 / 2024-12 | 混合 | 解锁材料（新）；PP 福利数值（旧，需复核） |
| Spansh / EDSM API 抽样 | 2026-11-26 | 新 | 天体/大气/坐标 |
| BGS 指南 V3.0 | 2025（约 1 年） | 需复核 | BGS 常数、阴阳模型、状态持续时间 |
| 社区赚钱指南（快速信用币、采矿收益） | 2024 | **已过时** | 仅作历史量级参考，现行推荐见 [[new-player-guide]]、[[mining]] |
| 官方补丁 / 更新说明 | 截至 4.4.2.1（2026-10-23） | 权威 | 版本机制变更 |

## 已知过时 / 已修正清单

| 旧口径 | 现行口径 | 所在页 |
|--------|----------|--------|
| Python 是采矿首选、铂金激光约 5,000 万 Cr/h | **Type-11 Prospector** 首选，约 1亿–1.5亿 Cr/h（社区口径） | [[mining]]、[[new-player-guide]]、[[ships]] |
| 承包商 10万–20万 Cr/吨 | 常见 2万–10万，**上限最多 10万** | [[trade-optimization]]、[[tools-and-resources]] |
| Ngalinn ↔ Mainani 无限快递 | 被殖民系统破坏，已失效 | [[factions]] |
| DSS Biological Signals 定位材料点 | 旧机制，现按坐标直飞 | [[engineering]]、[[materials]] |
| T1 平民行星港口有大停机坪 | 仅中型；T3 才有大型 | [[facilities]] |
| `coriolis.edcd.io` | 已失效，改用 `coriolis.io` | [[tools-and-resources]] |
| EliteBGS Web 版 | 核心仓库 2023 年后停更，改用 BGS-Tally | [[tools-and-resources]] |
| 旧 Powerplay 1.0“宣誓满 4 周 + Rank 3” | PP 2.0 按 Rank 34–97 解锁购买权 | [[powerplay]] |

## 筛查方法

1. **排除历史页**：`log.md`、`version-history.md`、`index.md`、`source-*.md` 不参与“过时”判定。
2. **宽筛**：找旧年份（2023–2025）、hedge 词（可能/预计/待验证/旧版/非官方）、“仅 ARX”等 → 命中很多，但多为正常的不确定性描述。
3. **严筛**：**旧年份 + 明确数值/推荐/门槛断言 + 不含“已过时/历史/估算/待验证/⚠️”自注** → 剩余少量，再人工对照当前版本。
4. **无日期断言**：用“强断言词”筛（最佳/首选/唯一/必须/无法/只能/推荐），逐条对照 [[version-history]]、[[ships]]、[[modules]]、[[powerplay]] 等当前锚点页；与锚点冲突的判为过时。
5. **实时复核**：价格、需求、材料、许可等数值用 INARA / EDSY / Spansh 现查；复核后补“（口径日期：YYYY-MM-DD）”。

> 建议每次批量更新 wiki 后跑一遍严筛，并在每次大版本更新后复查本页清单。

## 相关页面

- [[index]] — 全站索引
- [[version-history]] — 版本与补丁时间线
- [[log]] — 历史操作记录（不改写）
- [[source-ed-bgs-guide]] — BGS 指南原始快照
- [[source-ed-colonization-guide]] — 殖民手册原始快照

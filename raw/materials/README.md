# /raw/materials/ — Elite Dangerous 材料目录（Fandom 补充）

**来源**: Fandom ED Wiki（elite-dangerous.fandom.com）
**快照日期**: 2026-11-08
**规模**: 146 种材料 = 28 原始（Raw）+ 71 制造（Manufactured）+ 47 编码（Encoded）
**定位**: 补充目录。工程改造数值、配方和工程师解锁条件仍以本地 `raw/engineering-manifest-*.md`、`raw/engineers-database.md` 为准。

## 文件结构

| 文件 | 内容 |
|------|------|
| `_index.json` | 全部 146 种材料，按类别、等级和名称排序 |
| `_by_category.json` | 按 Raw / Manufactured / Encoded 分组 |
| `_by_grade.json` | 按 Very Common / Common / Standard / Rare / Very Rare 分组 |
| `_summary.json` | 总数、类别/等级计数、用途与来源覆盖统计 |

## 字段说明

| 字段 | 说明 |
|------|------|
| `name` | 英文材料名 |
| `category` | `Raw`、`Manufactured` 或 `Encoded` |
| `type` | 原始材料类型代码：`R` / `M` / `E`；个别 Thargoid 材料为 `Data` |
| `grade` | 材料等级（Fandom 记录） |
| `gradeRank` | 等级数值：1=Very Common，2=Common，3=Standard，4=Rare，5=Very Rare |
| `engineeringUses` | 使用该材料的工程师改造蓝图 |
| `synthesisUses` | 使用该材料的飞船合成配方 |
| `srvUses` | 使用该材料的 SRV 相关用途 |
| `knownUses` | 以上三类用途的并集 |
| `sources` | 来源分组数组，元素为 `{ "group": "...", "items": [...] }` |
| `description` | 游戏内描述（英文） |
| `wikiUrl` | 对应 Fandom 页面 |
| `source` | 固定为 `Fandom ED Wiki` |

## 等级分布

| 等级 | 数量 |
|------|-----:|
| Very Common | 27 |
| Common | 29 |
| Standard | 37 |
| Rare | 30 |
| Very Rare | 23 |

## 用途与来源覆盖

- 136 种材料至少有一个已知用途；10 种没有已知用途（多为 Thargoid/Guardian 材料）。
- 104 种材料出现在工程改造蓝图中；64 种出现在飞船合成配方中。
- 128 种材料有来源记录；18 种没有来源章节或来源为空。

## 使用示例

```js
const materials = require('./_index.json');
const antimony = materials.find((m) => m.name === 'Antimony');
// antimony.grade === 'Rare'
// antimony.engineeringUses 包含 'Heavy Duty Shield Booster'
```

```js
const byCategory = require('./_by_category.json');
const encoded = byCategory['Encoded'];
```

```js
const byGrade = require('./_by_grade.json');
const veryRare = byGrade['Very Rare'];
```

## 注意事项

- `sources` 采用分组结构；没有冒号分组的来源会归入 `group: null` 的条目。
- `knownUses` 是工程改造、飞船合成和 SRV 用途的并集；做工程规划时应优先看 `engineeringUses`。
- 部分 Thargoid/Guardian 材料没有已知工程用途，属正常情况；不要据此认为数据缺失。
- Fandom 的材料来源和等级可能随版本变化。与本地工程资料冲突时，以本地当前资料为准。

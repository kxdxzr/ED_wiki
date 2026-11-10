# /raw/commodities/ — Elite Dangerous 商品目录（Fandom 补充）

**来源**: Fandom ED Wiki（elite-dangerous.fandom.com）
**快照日期**: 2026-11-08
**规模**: 404 种商品 = 261 种标准商品 + 143 种稀有商品（Rare Commodity）
**定位**: 补充目录。商品价格、库存和站点数据仍以本地当前数据库、EDSY、游戏内市场或 Inara/Spansh 等实时来源为准。

## 文件结构

| 文件 | 内容 |
|------|------|
| `_index.json` | 全部 404 种商品，按商品类型和名称排序 |
| `_by_type.json` | 按 15 种商品类型分组 |
| `_rare.json` | 143 种稀有商品，含已知销售站点 |
| `_summary.json` | 总数、类型计数、缺失字段统计和数据注意事项 |

## 字段说明

| 字段 | 说明 |
|------|------|
| `name` | 英文商品名（游戏内名称） |
| `classification` | `Commodity`（标准）或 `Rare Commodity`（稀有） |
| `type` | 商品类型，已统一为 15 个标准分类 |
| `galacticAveragePrice` | 银河平均价（GAP，Cr）；`null` 表示 Fandom 未给出数值 |
| `producer` | 生产经济类型/来源，原文清洗后的字符串 |
| `consumer` | 消费经济类型，原文清洗后的字符串 |
| `location` | 稀有商品的已知销售站点，格式通常为“站点, 星系” |
| `description` | 游戏内描述（英文） |
| `wikiUrl` | 对应 Fandom 页面 |
| `source` | 固定为 `Fandom ED Wiki` |

## 商品类型分布

| 类型 | 数量 |
|------|-----:|
| Salvage（打捞/残骸） | 92 |
| Foods（食品） | 51 |
| Minerals（矿物） | 40 |
| Legal Drugs（合法药物） | 36 |
| Consumer Items（消费品） | 34 |
| Metals（金属） | 28 |
| Machinery（机械） | 28 |
| Technology（科技） | 21 |
| Chemicals（化学品） | 19 |
| Medicines（药品） | 16 |
| Textiles（纺织品） | 13 |
| Weapons（武器） | 10 |
| Industrial Materials（工业材料） | 9 |
| Waste（废物） | 4 |
| Slavery（奴隶） | 3 |

## 使用示例

```js
const commodities = require('./_index.json');
const gold = commodities.find((c) => c.name === 'Gold');
// gold.galacticAveragePrice === 47610
```

```js
const byType = require('./_by_type.json');
const metals = byType['Metals'];
```

```js
const rare = require('./_rare.json');
const withLocation = rare.filter((c) => c.location);
```

## 注意事项

- `galacticAveragePrice` 是 Fandom 记录的银河平均价，不是实时市场价，不能用来判断某站当前库存或买卖价差。
- 稀有商品只在特定站点出售；`location` 可能随版本变化，购买前应再次核对。
- Fandom 的价格和描述可能滞后。与本地 EDSY、游戏内数据或当前 wiki 冲突时，以本地/当前数据为准。
- 3 种商品没有 GAP 数值：`Galactic Travel Guides`、`Nvidia Geforce GTX Titan Black`、`Thargoid Heart`。
- 2 种商品缺少游戏内描述：`HN Shock Mount`、`Titan Deep Tissue Sample`。
- 部分商品（尤其 Salvage 和稀有商品）Fandom 未给出 `producer` / `consumer`，字段为 `null`；这不代表游戏内不存在对应的经济关系。

# /raw/ship/ — Fandom 描述性资料补充

**来源**: Fandom ED Wiki（elite-dangerous.fandom.com）
**快照日期**: 2026-11-08
**规模**: 49 艘可驾驶飞船（与 `raw/ship/_index.json` 的 EDSY 船表一致）

## 定位

本补充只收录 EDSY 船表没有、或不易从 EDSY 获得的**描述性字段**：

- 制造商（manufacturer）
- 生产年份（yearsProduced）
- 船型标签（shipType）
- 外形尺寸（dimensions）
- 座位数（seats，与 EDSY `crew` 对照）
- 多乘员支持（multicrew）
- 舰载机机库（fighterHangar）
- 资料片要求（expansionRequirement）
- 着陆坪等级（landingPad，与 EDSY `class` 对照）
- SCO FSD 优化（scoOptimised）
- 游戏内描述（description）
- Fandom 页面链接

**不收录** Fandom 的速度、护盾、装甲、质量、跳跃距离、货舱容量等数值。这些字段以 `raw/ship/_index.json` 和单船 JSON 的 EDSY 数据为唯一权威，避免把 Fandom 的过期数值混入当前数据库。

## 文件

| 文件 | 内容 |
|------|------|
| `_fandom_supplement.json` | 49 艘船的描述性补充、覆盖统计和权威性说明 |
| `FANDOM-SUPPLEMENT.md` | 本说明 |

## 字段（每艘船）

| 字段 | 说明 |
|------|------|
| `edsyName` | EDSY 显示名，与 `_index.json` 的 `name` 对应 |
| `fdname` | FDEV 内部名，与单船 JSON 的 `fdname` 对应（推荐 join key） |
| `fandomTitle` | Fandom 页面标题 |
| `manufacturer` | 制造商 |
| `yearsProduced` | 生产年份，例如 `3312-Present` |
| `shipType` | Fandom 船型标签（Multirole / Combat / Explorer / Freighter / Passenger Liner 等） |
| `dimensions` | 长 x 宽 x 高（米） |
| `seats` | Fandom 记录座位数；可能为 `null` |
| `edsyCrew` | EDSY `crew` 字段，用于对照 |
| `multicrew` | 是否支持多乘员（multicrew） |
| `fighterHangar` | 是否支持舰载机 |
| `expansionRequirement` | 需要的资料片；`null` 表示基础游戏可用 |
| `landingPad` | Small / Medium / Large |
| `scoOptimised` | 是否支持 SCO 优化 FSD |
| `description` | Fandom 的游戏内描述/引言 |
| `wikiUrl` | Fandom 页面 |
| `missingDescriptiveFields` | 该船缺失的描述性字段列表 |

## 覆盖情况

- 49 艘船全部在 Fandom 找到对应页面。
- 制造商覆盖 49/49；生产年份覆盖 49/49；船型标签覆盖 49/49；描述覆盖 49/49。
- 2 艘缺尺寸：`Alliance Challenger`、`Caspian Explorer`。
- 7 艘缺 Fandom 座位数：`Alliance Crusader`、`Type-9 Heavy`、`Beluga Liner`、`Type-10 Defender`、`Anaconda`、`Federal Corvette`、`Imperial Cutter`。这些船的 EDSY `crew` 仍可用于座位数判断。
- 本次 49 艘的 `seats` 与 EDSY `crew`、`landingPad` 与 EDSY `class` 均无冲突。

## 权威性规则

1. **数值冲突**: 以 `raw/ship/_index.json` / 单船 JSON 的 EDSY 数据为准。
2. **描述冲突**: 以本地当前 wiki/数据库的描述为准；Fandom 文本仅作补充。
3. **缺失字段**: Fandom 缺失时不反推、不猜测；保留 `null` 并在 `missingDescriptiveFields` 中标记。
4. **Type-7 案例**: EDSY 的内部槽位和由此计算的最大货舱是正确的；Fandom 和官方商店页面仍显示部分旧补丁数值（质量、护盾、跳跃距离）。本补充不以 Fandom 数值覆盖 EDSY。

## 使用示例

```js
const supp = require('./_fandom_supplement.json');
const ship = supp.ships.find((s) => s.fdname === 'AnacondaMkII');
console.log(ship.manufacturer, ship.dimensions, ship.description);
```

```js
const edsy = require('./_index.json');
const byFd = new Map(edsy.map((s) => [s.fdname, s]));
const merged = supp.ships.map((s) => ({ ...byFd.get(s.fdname), fandom: s }));
```

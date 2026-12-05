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
| EDSY `eddb.js` + `raw/ship/`、`raw/module/` | 本地快照 2026-10-21（抓取 11-07）；线上 `eddb.js` 已更新至 **2026-11-21** | 本地快照落后约 1 个月 | 模块/飞船 stock 数值、蓝图；精确数值以 EDSY 现值/游戏内为准 |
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

## Fandom 来源佐证审查（2026-11-28）

对 49 个引用 Fandom ED Wiki 的实体页做了独立信源交叉核对，替代信源包括：Canonn、Inara、EDSM、Spansh、EDSY、Frontier 官方更新说明/开发日志/商店页、Deep Space Network、ED PvE Combat Wiki、EDEXO、Elite Wiki。**Fandom 仍是社区编辑资料，错误与滞后并不罕见；凡能被独立数据库或官方资料覆盖的，一律优先采用后者。**

### 已被独立佐证（可放心使用）

- **材料**：146 种 = Raw 28 / Manufactured 71 / Encoded 47、等级映射与存储上限（Inara、E:D Black Box）；材料交易 1:3 / 6:1 / 跨类 ×6 全矩阵（E:D Black Box、Elite Wiki、Frontier 论坛）；Odyssey 33 种 Assets 与全部酒保值（Inara 逐项一致）。
- **外星生物学**：高价值种与首录 ×5、各属 CCR、Brain Tree 物种表、Electricae/Anemone 环境（Canonn、DSN、SrvSurvey、EDEXO 玩家日志价）。
- **飞船与模块**：制造商/SCO 优化/尺寸（Frontier 商店页）、75% 工程抗性上限（官方 4.3.0.1）、武器衰减起点（EDSY/Coriolis）、Limpet 工程资格（Inara 蓝图）、Plasma Slug 0.022 t/发（ED PvE Combat Wiki）、Rhino 规格与 9→12 钻机热修（官方 4.4.1.1）、Haz RES 20 km 翻倍、精炼厂 10 仓、Type-11 规格。
- **玩法与剧情**：军衔解锁舰船/许可与邀请任务地点（Inara）、Law & Disorder 2026-12 全部机制（Frontier 10/11 月开发日志）、Powerplay 2.0 解锁矩阵与 Rank 100 福利（Inara + 官方 Q&A）、CG 档位与站点交任务规则（Inara/官方 CG 页）、Titan/Guardian 遗址数量与发现史（Canonn）、Interceptor 心数（AXI Wiki）、超级大国首都与领导人。
- **版本日期**：官方更新说明可核的条目（1.0、Horizons、Beyond、Odyssey、Ascendancy 2024-10-31、Trailblazers 2025-02-26、4.3.0.1、4.4.0.0、4.4.0.2 等）。

### Fandom-only（社区口径，保留但需实时核对）

- 精确商品计数（261 标准 / 143 稀有 / 404 总）与 GAP 静态价——与 EDCD FDevIDs/游戏内注册表不一致；稀有商品**现行可购买为 140 种**，143 含 3 种绝版活动品。
- Odyssey 200/44/123 分类数、套装/武器升级数量与信用点、背包容量、消耗品价格——FDevIDs 仅 196 条微资源记录，目录可能不完整。
- 赏金券与战斗债券数值表、地面 CZ 收益区间、威胁等级表、客运撤离约 1 万 Cr/人估价。
- 恶名度 0–10 与衰减时长、IF 25% 手续费、热模块 5% rebuy、HGE 按派系/状态的材料表。
- FSD 燃料公式、质量锁半径与 2 s 延迟、NSP 10–1,000 ly 生成半径、星系图 UI 细节、中队创建费/成员上限/特长数值、大量中文简称与黑话。
- 人物/组织精确人数（如 Canonn 3,800）与 PMF 数量统计——高度随时间变化。

### 本次修正

11 处外星生物学过时价、Oya/Thor 摧毁日期、4.3.0.1 与 4.4.0.2 日期、CG 时长、联邦-帝国和约年份分歧、发电机 0% + 故障 20% 案例、Prospector 倍率等；逐项见 [[log]] 的 `fandom-source-audit` 条目。其余 Fandom-only 数据已就地加注口径来源，不作为官方事实。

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
- [[source-ed-colonization-guide]] — 殖民手册摘要与来源链接（译本全文已从 `raw/` 移除）

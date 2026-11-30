# ED 中文 Wiki / 知识库

一个由社区整理、面向中文玩家的《精英：危险》(Elite Dangerous) **LLM-WIKI 格式知识库**。内容以殖民系统（Colonization）与背景模拟（BGS）为起点，现已覆盖飞船、装备、工程改造、探索、外生物学、采矿、战斗、PvP、舰队航母等主要玩法。

本项目**非官方**，与 Frontier Developments 无关联。游戏内容版权归原权利方所有；本站只是玩家整理与核对用的资料库。

## 从哪开始看

- **`wiki/index.md`** — 全站索引与每页摘要，先读这里
- **`wiki/abbreviations.md`** — 中英文简写、黑话、术语对照（遇到缩写先查这页）
- **`wiki/log.md`** — 每次改动的记录，便于追溯数据出处与修订时间
- **`wiki/data-freshness.md`** — 数据时点、版本与失效风险说明

## 目录结构

| 目录 | 说明 |
|------|------|
| `wiki/` | 整理后的知识库正文（实体页、概念页、资料摘要页） |
| `raw/` | 原始资料归档：官方更新日志、术语表、工程清单、游戏数据快照等（只读，供核对）。来源与权利逐项说明见 `raw/README.md` |
| `input/` | 待导入的暂存材料 |
| `assets/` | 图片资源（SMTF 队徽 WebP 静态图） |
| `audit/` | 链接/表格/数据一致性检查报告 |
| `skill/`、`CLAUDE.md`、`system_prompt.md` | 知识库维护流程与 Agent 提示词 |

`source-*.md` 是从外部资料导入时留下的资料摘要页；实体页中的结论尽量回写进对应主题页，而不是只留在来源页。

## LLM-WIKI 格式说明

这不是普通的人类阅读型 wiki，而是**供 LLM 检索、核对与持续维护**的知识库格式：

- **页面类型**：`wiki/` 下分实体页（`# 实体名`）、概念页、资料摘要页（`source-*.md`）；页面用 YAML frontmatter 标注 `tags` / `type` / `source` 等元数据。
- **索引与日志**：`wiki/index.md` 是查询入口（每页摘要 + 来源列表）；`wiki/log.md` 记录每次导入/修订，便于追溯数据与结论的出处。
- **交叉引用**：页面间用 Obsidian 风格的 `[[双向链接]]` 连成概念网络；每页底部有“相关页面”“来源”章节。
- **原始归档只读**：`raw/` 存原文与数据快照，供核对；结论要回写到 `wiki/` 实体页，不能只留在资料摘要页。
- **维护流程**：Ingest（归档→分析→摘要→建页→更新索引日志）、Query（先查索引再深读，缺内容就明确说缺口、不编造）、Lint（链接/表格/矛盾/过时/术语覆盖检查）。详见 `CLAUDE.md` 与 `skill/wiki-manager.md`。
- **术语与写作**：全站简体中文，专业术语用 `中文（English）` 对照；翻译优先级为官方中文 > 社区通用 > 直译。

人类读者建议从 `wiki/index.md` 进入；LLM 查询也应先读索引定位页面，再深入具体页。

## 使用约定

- 中文术语以官方中文译名为先，其次社区通用叫法，无公认译名则保留英文并附释义。
- 数据尽量标注来源与核对日期；社区实测数据与官方数据分开表述，不混为一谈。
- 发现错误欢迎对照 `raw/` 归档与 `wiki/log.md` 核对后提出修正。

## 鸣谢

感谢 **CMDR leonora**、**CMDR AVE-Dorolis**、**CMDR SAMAR!TAN**、**CMDR Kaelzen** 等玩家分享经验；**helium mixture optimal** 完成了本知识库的搭建，当前的修改与维护是在其基础上进行的。本知识库建立在社区玩家的整理、讨论与实测之上。

感谢 **Skyline Monopoly Task Force (SMTF)** 中队在查错过程中帮助发现知识库中的潜在错误、过时与缺失信息。

<img src="assets/smtf-logo.webp" width="160" alt="Skyline Monopoly Task Force 队徽">

本库由 **[CMDR kxdxzr](https://inara.cz/elite/cmdr/476457/)** 维护。

## 许可

本仓库中由本项目整理、编写的内容采用 **Creative Commons 署名-非商业性使用-相同方式共享 4.0 国际（CC BY-NC-SA 4.0）**，完整法律条款见根目录 [`LICENSE`](LICENSE)。非商业性转载、改编需保留署名，并以相同方式共享；商业性使用需另行取得授权。

本库于 2026-11-29 从 CC BY-SA 4.0 变更为 CC BY-NC-SA 4.0（与社区 BGS 指南及 GEC 的 NC 许可体系一致）。此前按旧许可发布的副本仍按旧条款有效，本次变更不追溯。

注意：`raw/` 中包含大量第三方来源的归档或转录（如 Fandom、Canonn、Deep Space Network、官方更新说明等）。这些材料的权利归各自作者/权利方，本项目不对它们重新授权；逐项来源与许可见 `raw/README.md`。游戏名称、图标、设定与素材归 Frontier Developments 所有。

本项目按“现状”提供，不保证数据随游戏版本实时更新；涉及版本号与日期的内容请以 `wiki/data-freshness.md` 和游戏内实际表现为准。

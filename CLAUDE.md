# LLM-WIKI: 精英：危险 知识库

## 项目概述

这是一个关于《精英：危险》(Elite Dangerous) 游戏的 LLM-WIKI 知识库，聚焦于游戏的**殖民系统 (Colonization)** 和**背景模拟系统 (BGS)** 两大核心机制，并已扩展覆盖游戏所有主要领域。

## 目录结构

```
input/                              # 待导入暂存区
assets/                             # 图片资源（SMTF 队徽 WebP 静态图）
raw/                                # 原始资料永久存档（LLM只读）
  game_lore.md                      # 完整世界观与历史背景（545行，12章）
  engineers-database.md             # 全工程师原始数据库（25飞船+13地面）
  glossary-zh-en.md                 # 中英文术语对照表（312+条，含释义与翻译审核）
  engineering-manifest-{1-5}.md    # 工程改造完整清单（5卷，1053行）
  ED-BGS指南.md                     # BGS指南 V3.0（Cmdr Purrfect，179章）
  精英：危险殖民手册V1.0.md          # 殖民手册中文译本存根（全文已移除，仅留来源与入库索引）
  steam-guide-2026/                 # Steam新手教学（全文与图片已移除，仅留原链接与摘要）
  audit20260723/                    # 全页面验证审计报告（24份）
  update logs/                      # 官方更新补丁归档（2025.11→2026.07，7个补丁）
wiki/                               # LLM生成维护的知识库（31页，5742行）
  index.md                          # 内容索引（含所有页面摘要+参考资料列表）
  log.md                            # 操作日志
  source-*.md                       # 资料摘要页（3）
  实体名.md                          # 实体页（18）— 游戏系统/机制
  策略名.md                          # 概念页（7）— 策略/方法论
skill/                              # 技能文件
  wiki-manager.md                   # Wiki管理技能（152行，5大工作流）
system_prompt.md                    # Agent系统提示词（69行）
audit/                              # 审计与健康度报告
comp/                               # 待处理对比文件
```

## 页面命名规范

| 页面类型 | 命名格式             | 示例                                              |
| -------- | -------------------- | ------------------------------------------------- |
| 资料摘要 | `source-{关键词}.md` | `source-ed-colonization-guide.md`                 |
| 实体页   | `{中文实体名}.md`    | `colonization.md`、`bgs.md`、`anti-xeno.md`       |
| 概念页   | `{中文策略名}.md`    | `colonization-planning.md`、`bgs-manipulation.md` |

## Frontmatter 模板

```yaml
# 资料摘要页
---
tags: [source-summary, 领域标签]
source: "原文标题"
author: 作者名
date: YYYY-MM-DD
url: "原始链接"
---

# 实体页
---
tags: [entity, 子领域]
type: entity
---

# 概念页
---
tags: [concept, 子领域]
type: concept
---
```

## 三大操作

### Ingest（导入新资料）— 五阶段流程

1. **归档**: 复制到 `raw/{资料名}/`。HTML→提取纯文本。图片→IMAGE-MAP
2. **分析**: 对照 `index.md` 识别 A(补充)/B(新建)/C(矛盾) 三类内容
3. **摘要**: 创建 `source-{关键词}.md`（frontmatter+概述+数据点+双向链接）
4. **创建/更新**: B类→新页面。A类→补充。交叉引用 `[[wikilink]]`
5. **索引日志**: 更新 `index.md`、`log.md`、清空 `input/`

### Query（查询）

1. 先读 `wiki/index.md` 定位相关页面
2. 深入阅读→综合回答，附带 `[[wikilink]]` 引用
3. 有价值分析可回写新Wiki页面
4. 如果 wiki 无内容→**明确告知用户缺口**，不编造

### Lint（维护检查）— 健康度检查 R2 标准

每次检查以下项目：

**基础检查**: 断裂链接/孤立页面/编码错误/入站链接数（<3红色警告）
**内容检查**: 页面间矛盾/过时内容/过时摘要/来源覆盖率
**术语表检查（R2新增）**: 对照表覆盖度+翻译准确度抽查10条+缺失术语立即补充+机翻/含义错误翻译检查
**新手覆盖度**: 15问测试→评分→报告

## 交叉引用原则

- 每个页面底部都有"相关页面"和"来源"两个章节
- 新资料导入时主动检查已有页面是否需要更新
- 摘要页末尾列出相关概念，形成概念网络
- 跨资料关联要明确标注来源

## 翻译与术语规范

- 所有 wiki 内容使用**简体中文**
- 专业术语保留中英对照：`中文（English）`
- 翻译原则：官方中文>社区通用>直译。无公认译名→保留英文+详细释义
- **禁止**过度直译：如"August Exodus"→"八月大迁徙"（非"八月大出埃及"）、"Mass Manager"→保留英文
- 术语表位于 `raw/glossary-zh-en.md`（312+条）——任何新增中文术语必须同步更新

## 当前知识库范围（31页）

**实体页（18）**: colonization, bgs, economy-types, facilities, strong-weak-links, system-states, factions, ships, population, security, powerplay, new-player-guide, ship-operations, odyssey, engineering, mining, tools-and-resources, anti-xeno, fleet-carriers

**概念页（7）**: colonization-planning, bgs-manipulation, influence-management, conflict-management, expansion-strategy, trade-optimization, diplomacy

**资料来源**: 精英：危险殖民手册 V1.0 / 全面BGS指南 V3.0 (sinc.science/guide.pdf) / Steam 新手教学 2026版

**核心信源**: 官方补丁说明 > Inara.cz > AXI Wiki > ED Fandom Wiki > Frontier Forums > Steam社区


---
name: wiki-manager
description: "精英：危险 LLM-WIKI 知识库管理——导入、审计、查漏补缺、健康度检查的完整工作流"
tags: [wiki, management, ingest, audit, glossary]
---

# Wiki Manager Skill — 精英：危险 LLM-WIKI 管理

## 触发条件

用户说以下任何指令时加载本 skill：

- "导入" / "ingest" — 新资料放入 `input/` 后
- "审计" / "audit" — 验证 wiki 内容准确性
- "检查健康度" / "health check" — 全库健康度检查
- "查漏补缺" / "提高覆盖率" — 对照外部信源扩充 wiki
- "更新对照表" / "glossary" — 中英文术语表维护

## 知识库结构

```
input/                              # 待导入暂存区（用户放入新资料）
raw/                                # 原始资料永久存档（不可变，LLM只读）
  game_lore.md                      # 完整世界观与历史背景
  engineers-database.md             # 全工程师原始数据库
  glossary-zh-en.md                 # 中英文术语对照表 (~330条)
  engineering-manifest-{1-5}.md    # 工程改造完整清单 (5卷)
  audit20260723/                    # 全页面验证审计报告 (24份)
  update logs/                      # 官方更新补丁归档
wiki/                               # LLM生成维护的知识库 (~31页)
  index.md                          # 内容索引目录（必读入口）
  log.md                            # 操作日志
  source-*.md                       # 资料摘要页 (3)
  实体名.md                          # 实体页 (17) — 游戏系统/机制
  策略名.md                          # 概念页 (7) — 策略/方法论
audit/                              # 审计与健康度报告
skill/                              # 技能文件
comp/                               # 待处理对比文件
```

## 核心工作流

### 1. Ingest（导入新资料）— 五阶段

用户将资料放入 `input/` 后说"导入"时执行。每阶段结束后与用户确认。

**阶段1 — 归档**: 复制到 `raw/{资料名}/`。HTML→提取纯文本生成 `source-text.md`。含图片→生成 `IMAGE-MAP.md`。

**阶段2 — 分析**: 精读源文件→提取内容结构→对照 `wiki/index.md` 识别三类内容：A(补充已有)/B(新建页面)/C(矛盾)。

**阶段3 — 生成摘要页**: 在 `wiki/` 创建 `source-{关键词}.md`。frontmatter + 来源信息 + 核心内容概述 + 关键数据点 + 双向链接。

**阶段4 — 创建/更新页面**: B类→新页面。A类→补充。标注矛盾来源。含 `[[双向链接]]`。

**阶段5 — 索引与日志**: 更新 `wiki/index.md`、`wiki/log.md`、清空 `input/`。

### 2. Audit（审计）

对照英文权威信源（ED Fandom Wiki、Inara、AXI Wiki、Frontier Forums、Steam社区）验证 wiki 内容。

**信源可信度排序**: 官方补丁说明 > Inara.cz > AXI Wiki > ED Fandom Wiki > Frontier Forums > Steam 社区 > Reddit

**审计流程**:
1. 逐页提取事实声明（数字/公式/机制描述）
2. 英文+中文双语独立搜索验证
3. 分类：CONFIRMED / PARTIALLY CONFIRMED / UNVERIFIABLE / CONTRADICTED / OUTDATED
4. 产出审计报告→归档至 `audit/`
5. 基于报告修正 wiki

### 3. Health Check（健康度检查）

每次必须检查以下项目：

**基础检查**:
- 断裂链接/锚点：运行 `python audit/check_wiki.py`（从仓库任意目录均可），检查页面存在、锚点匹配与表格列数一致
- 孤立页面：是否每个页面都被至少一个其他页面引用
- 编码错误：UTF-8 断裂乱码
- 入站链接数：<3 为红色警告

**内容检查**:
- 页面间矛盾（同一概念在多个页面中描述不一致）
- 过时内容（已被新补丁取代的数据/机制）
- 过时摘要（`index.md` 中的页面摘要是否与页面实际内容一致）
- 来源覆盖率（每页是否至少引用了一个来源）

**术语表检查（自 R2 起新增）**:
- 对照表覆盖度：wiki 中使用的核心中文术语是否在 `raw/glossary-zh-en.md` 中有对应条目
- 翻译准确度：抽查 10 条关键术语的中英对照是否准确
- 缺失术语：发现 wiki 中出现但对照表中不存在的术语→立即补充

**产出**: 健康度报告→归档至 `audit/health-check-{date}.md`。立即修正发现的 🔴 项。

### 4. Gap Analysis（新手覆盖度检测）

1. 列出 15 个典型新手问题
2. 仅基于 wiki 现有内容尝试回答
3. 标注可回答程度（🟢良好/🟡部分/🔴缺失）
4. 产出缺口报告→归档至 `audit/new-player-gap-analysis-{n}.md`
5. 搜索高采信度信源→填充 wiki→更新对照表

## 中英文对照表维护规则

`raw/glossary-zh-en.md` 是强制性交叉参考。任何涉及新中文术语的操作必须遵守：

1. **添加新术语**：在对应领域章节中追加；若无对应章节→新增"第N章"并更新目录
2. **格式**：`| 中文 | English | 游戏内释义 | 审核标记 |`（审核标记：✅/⚠️/🔧/📝）
3. **健康度检查**：每次执行时检查对照表覆盖度+翻译准确度抽查
4. **翻译原则**：
   - 官方中文译名优先使用
   - 社区通用译名其次
   - 无公认译名的术语保留英文（如"Cold Orbiting"），在释义栏详细说明
   - 中文简称可在释义中标注（如"High Wake / 超空间"）

## Patch 更新追踪

当 Frontier 发布新补丁时：
1. 从 `elitedangerous.com/update-notes` 抓取补丁说明
2. 归档至 `raw/update logs/Patch{版本号}.md`
3. 逐补丁对比 wiki→产出 `audit/patch-audit.md`
4. 基于 patch-audit 修正 wiki 内容和 CLAUDE.md 核心数据速查

## 页面命名规范

| 页面类型 | 命名格式 | 示例 |
|----------|---------|------|
| 资料摘要 | `source-{关键词}.md` | `source-ed-colonization-guide.md` |
| 实体页 | `{中文主题}.md` | `colonization.md`、`bgs.md` |
| 概念页 | `{中文策略}.md` | `colonization-planning.md` |

## Frontmatter 模板

```yaml
# 资料摘要页
---
tags: [source-summary, 领域标签]
source: "原文标题"
author: 作者名
date: YYYY-MM-DD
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

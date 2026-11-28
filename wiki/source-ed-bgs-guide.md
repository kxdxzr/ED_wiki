---
tags: [source-summary, bgs, elite-dangerous]
source: "《精英：危险》全面背景模拟指南（2025版 V3.0）"
author: Andrew Vanderstock (Cmdr Purrfect)
date: 2025
url: "https://sinc.science/bgsguide.pdf"
---

# 精英：危险 全面背景模拟指南（BGS）

## 来源信息

- **作者**: Andrew Vanderstock (Cmdr Purrfect)
- **版本**: V3.0 (2025版)
- **授权**: CC BY-NC-SA 4.0
- **获取地址**: https://sinc.science/bgsguide.pdf（旧 `guide.pdf` 已 404）

## 核心内容概述

本指南是目前精英：危险社区中最全面、最新的背景模拟（BGS）指南，覆盖了现代犯罪与惩罚系统、舰队航母、奥德赛扩展和势力玩法 2.0。

### 关键章节

**第一部分：BGS 基础概念**
- 什么是BGS——总和为100%的零和游戏，驱动已开发星系的所有动态
- [[factions|派系]]——PMF、NPC派系、母星系、声望与影响力
- [[system-states|星系状态]]——经济繁荣、战争、扩张、戒严、饥荒等
- 状态滑块——经济滑块与治安滑块
- 资产所有权——空间站、地面基地、设施和巨型飞船

**第二部分：入门实践**
- 加入中队——NEWP（新手）、中队招募中心（中级）、势力（高级）
- Inara配置——隐私设置与API密钥
- 工具配置——ED Market Connector、活动追踪
- 信用币速刷——AX战斗、外星生物学、团队采矿、贸易路线

**第三部分：BGS 操纵**
- [[bgs-manipulation|四大桶模型]]——任务、战斗、探索、贸易
- [[bgs-manipulation|十大杠杆]]——5个正面 + 5个负面行动
- [[bgs-manipulation|收益递减]]——对数函数控制的软上限
- [[influence-management|影响力分配]]——总和100%，人口基数效应

**第四部分：行动详解**
- 任务——太空任务（最高5点影响力）和地面任务（最高4点）
- 战斗——赏金狩猎、KWS扫描仪、便携式赏金
- 探索——财富之路、外星生物学声望恢复
- 贸易——高度需求/供给系统、航母贸易

**第五部分：负面行动**
- 谋杀（清白击杀）、无盈利贸易循环、走私
- 任务失败、屠戮地面定居点
- 大宗赃物降低影响力技巧

**第六部分：冲突与扩张**
- [[conflict-management|冲突规则]]——战争、内战、选举、60%触发机制(社区称"政变")
- [[expansion-strategy|扩张机制]]——扩张立方体、目的地选择、入侵规则
- 撤退——关键日概念、2.5%阈值

**第七部分：高级主题**
- 犯罪与惩罚——罚款、赏金、恶名度、星际代理人
- [[powerplay|势力玩法 2.0]]——12大势力、强化与削弱
- [[colonization|星系殖民]]与BGS——通过宣称建立领地、传播派系

**参考附录**
- 活动状态详解（25+种状态的触发条件、持续时间和影响）→ [[system-states]]
- 冲突规则表 → [[system-states]]
- 行动影响效果总览 / 用特定商品缩短事件状态 → [[system-states#状态与行动效率]]
- 解读空间站新闻（赏金/犯罪报告、交通报告、Top 5 势力赏金）→ [[bgs#解读空间站新闻]]
- 理念与黑市/非法任务概率 → [[factions]]
- 参考书目与工具资源 → [[tools-and-resources]]

## 关键数据点

**影响力计算公式**:
- 赏金点数 = 1.33 × log₂(bounty/450,000)
- 探索点数 = 0.5 × log₂(exploration_value/1,000,000)
- 贸易点数 = 0.5 × log₂(trade_value/100,000)
- 任务点数 = 0.5 × log₂(mission_influence)

**人口效应公式**:
- Effect = max(0.025, (1 - log(Population)/10.875)) × Effort
- 10亿人口星系需要1000人口星系的6倍努力

**关键阈值**:
- 影响力 > 75% → 扩张
- 影响力 < 2.5% → 撤退（非本土派系）
- 控制利润率低 → 冲突风险

**每日推荐贡献**（中型星系）:
- 战斗赏金: 2000万Cr
- 探索数据: 1000万Cr
- 贸易利润: 2000万Cr
- 任务影响力: 25点

## 相关页面

- [[source-ed-colonization-guide]] — 殖民手册（另一份核心资料）
- [[bgs]] — BGS系统概述
- [[bgs-manipulation]] — BGS操纵策略
- [[influence-management]] — 影响力管理
- [[conflict-management]] — 冲突管理
- [[expansion-strategy]] — 扩张策略
- [[diplomacy]] — 外交策略
- [[factions]] — 派系系统
- [[system-states]] — 星系状态
- [[security]] — 治安系统

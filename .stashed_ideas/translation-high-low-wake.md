---
title: "High Wake / Low Wake 翻译方案"
date: 2026-07-24
status: proposed
category: translation
---

# High Wake / Low Wake 翻译方案

## 概念辨析

High Wake / Low Wake 在游戏中有两层含义：

| 层面 | High Wake | Low Wake |
|------|-----------|----------|
| **动作** | 超空间跳跃至其他星系（Hyperspace Jump） | 进入/退出超巡航（Supercruise entry/exit） |
| **遗留信号** | 跃迁后留下的可扫描能量痕迹 | 超巡航进入/退出时留下的能量痕迹 |
| **关键机制** | 不受 Mass Lock 影响（PvP核心逃生） | 受 Mass Lock 影响 |
| **充能时间** | ~15秒 | ~5秒 |

## 现状：Wiki 内用法不一致

| 来源 | High Wake 译法 | Low Wake 译法 |
|------|---------------|---------------|
| `security.md:85` | 大跳 | 低跳 |
| `ship-operations.md` | 保留英文 High Wake | 保留英文 Low Wake |
| `glossary-zh-en.md` | 超空间星系间跳跃（定义） | 超巡航进入/退出（定义） |

## 推荐方案

### 动作层面

**推荐：高跳（High Wake）/ 低跳（Low Wake）**

理由：
1. "高跳/低跳"在中国 ED 社区已有一定流通度
2. 与原文 high/low 对应，方便中英对照
3. 比"大跳"更准确——核心区别不是规模大小，而是跳跃的能量层级（超空间 vs 超巡航）

### 信号层面

**推荐：高跳尾流信号 / 低跳尾流信号**（High Wake Signature / Low Wake Signature）

理由：
1. "尾流"准确传达 wake 的本义——飞船跃迁后在空间中留下的可扫描能量痕迹，如同船驶过水面的尾波
2. 保留"高跳/低跳"前缀，与动作译法一致
3. 在上下文中可简称为"高跳尾流"（省略"信号"）
4. Wake Scanner → **尾流扫描仪**，自然贯通

## 统一方案汇总

| 英文 | 推荐翻译 | 备注 |
|------|---------|------|
| High Wake（动作） | 高跳 | 社区通用，首次出现标注英文 |
| Low Wake（动作） | 低跳 | 同上 |
| High Wake Signature | 高跳尾流（信号） | 可省略"信号" |
| Low Wake Signature | 低跳尾流（信号） | 同上 |
| Frame Shift Wake Scanner | 时空系切换尾流扫描仪 | 或简称"尾流扫描仪" |

## 实施要点

- 首次出现时遵循术语规范格式：**高跳（High Wake）**、**低跳尾流（Low Wake Signature）**
- 需统一更新：`security.md`、`ship-operations.md`、`glossary-zh-en.md`
- 需全局替换"大跳"→"高跳"、"低跳"保留不变

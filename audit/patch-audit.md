# Patch Audit Report — Wiki vs. Update Patches (Nov 2025 – Jul 2026)

**审计日期**: 2026-07-23
**审计范围**: `/raw/update logs/` 中的7个更新补丁（4.2.2.0 → 4.4.0.3） vs. wiki 当前内容
**方法**: 从新到旧逐补丁比对 wiki 页面，识别遗漏、过时或矛盾内容

---

## 补丁归档清单

| 补丁版本 | 日期 | 归档文件 |
|----------|------|---------|
| 4.4.0.3 (Operations Update 3) | 2026-07-02 | `Patch4.4.0.3.md` |
| 4.4.0.2 (Operations Hotfix) | 2026-07-01 | `Patch4.4.0.2.md` |
| 4.4.0.0 (Operations Update) | 2026-06-30 | `Patch4.4.0.0.md` |
| 4.3.3.0 (Lynx Highliner) | 2026-04-28 | `Patch4.3.3.0.md` |
| 4.3.1.0 (Kestrel MK II) | 2026-02-24 | `Patch4.3.1.0.md` |
| 4.3.0.1 (Caspian Explorer) | 2025-12-02 | `Patch4.3.0.1.md` |
| 4.2.2.0 (Dodec Update) | 2025-11-11 | `Patch4.2.2.0.md` |

---

## 🔴 需修正的差异 (按补丁从新到旧)

### Patch 4.4.0.0 — Operations Update (2026-06-30)

#### 1. 新飞船: Nomad — wiki 无记录
- **影响页面**: [[ships]]
- **问题**: Wiki 的飞船列表不含 Nomad（舰载部署的探索辅助船）。此船具有 Mk II Biological Scanner、固定脉冲激光、可在行星表面着陆。
- **修正**: 在 ships.md 添加 Nomad 条目，列为"舰载探索辅助船"

#### 2. Operations（行动系统）— wiki 无记录
- **影响页面**: 无对应页面
- **问题**: Operations 是全新的4人小队PvE副本系统（6个场景、Mercenary/Powerplay模式、Merc Coins货币），wiki 完全没有覆盖。
- **建议**: 考虑创建新实体页 `operations.md`（但当前内容可能过于新鲜，社区数据有限）

#### 3. Merc Coins 与 MercGear — wiki 无记录
- **影响页面**: [[engineering]]、[[tools-and-resources]]
- **问题**: 新货币 Merc Coins + 新蓝图（Thermal Plasma Conversion、Scoop Rate Enhanced）+ 预改造模块。Wiki 无此信息。
- **修正**: 在 engineering.md 添加 MercGear 获取途径说明

#### 4. Stellar Lighting 视觉调整 — wiki 无需修改
- 仅为图形调整，不影响游戏机制。

---

### Patch 4.3.3.0 — Lynx Highliner Update (2026-04-28)

#### 5. 新飞船: Lynx Highliner — wiki 无记录
- **影响页面**: [[ships]]
- **问题**: Wiki 未列出 Lynx Highliner（中型客运船，225名乘客，1大4中武器点，可在游戏内用Cr购买无需ARX）。
- **修正**: 在 ships.md 添加 Lynx Highliner 条目

#### 6. Mk II 商务/经济客舱 (1.5x容量) — wiki 无记录
- **影响页面**: [[ships]]、[[trade-optimization]]
- **问题**: 新增的 Mk II 客舱变体提供1.5倍乘客容量，wiki 完全未提及。影响客运任务效率和紧急疏散玩法。
- **修正**: 在 ships.md 或 trade-optimization.md 提及

#### 7. 大规模乘客疏散任务 — wiki 无记录
- **影响页面**: [[trade-optimization]]、[[new-player-guide]]
- **问题**: 新增 bulk passenger evacuation missions（包括燃烧空间站救援变体）、中型停机坪客运任务、殖民星系客运任务刷新率提升。Wiki 未更新。
- **修正**: 在相关页面提及新任务类型

#### 8. 消音武器射程 40m → 128m — wiki 无记录
- **影响页面**: [[odyssey]]
- **问题**: 消音武器有效射程从40m大幅提升至128m（仍短于非消音武器），显著影响 Odyssey 地面战斗 meta。Wiki 的 Odyssey 页面未提此变更。
- **修正**: 在 odyssey.md 武器章节注明此数值变更

---

### Patch 4.3.1.0 — Kestrel MK II Update (2026-02-24)

#### 9. 新飞船: Kestrel Mk II — wiki 无记录
- **影响页面**: [[ships]]
- **问题**: Core Dynamics Kestrel Mk II（小型战斗船，Mk II Agile Boost Thrusters、Mk II Plasma Shock Accelerator）未被收录。
- **修正**: 在 ships.md 添加 Kestrel Mk II 条目

#### 10. Mk II Agile Boost Thrusters / Mk II Plasma Shock Accelerator — wiki 无记录
- **影响页面**: [[engineering]]、[[ships]]
- **问题**: 这两种新型 Mk II 专属模块（增加助推时横向/垂直推力；等离子伤害连发震动炮）未在任何 wiki 页面提及。
- **修正**: 考虑在 ships 或 engineering 页面提及

#### 11. Powerplay 修正: 商品不能存入中队银行 — wiki 可能需要更新
- **影响页面**: [[powerplay]]
- **问题**: Powerplay Commodities 现在不能存入 Squadron Bank。这是一个机制变更，当前 powerplay.md 未提及。
- **修正**: 如果 powerplay 页面涉及中队银行相关机制，需要更新

---

### Patch 4.3.0.1 — Caspian Explorer Update 1 (2025-12-02)

#### 12. 新飞船: Caspian Explorer — wiki 无记录
- **影响页面**: [[ships]]
- **问题**: Zorgon Peterson Caspian Explorer（大型探索船，Mk II Ablative Armour、Mk II Gravity Optimised Thrusters、Mk II Supercharge Optimised FSD）未被收录。
- **修正**: 在 ships.md 添加 Caspian Explorer 条目

#### 13. 🔴 工程改造抗性上限 75% — wiki 无记录
- **影响页面**: [[engineering]]
- **问题**: Patch 4.3.0.1 将工程改造的护盾/船体抗性明确**上限为75%**。Wiki 的 engineering.md 完全没有提及此硬上限，是重要的机制缺失。
- **修正**: 在 engineering.md 添加"抗性硬上限75%"的说明

#### 14. Mk II Ablative Mirrored Surface Composite 装甲 — wiki 无记录
- **影响页面**: [[engineering]]、[[ships]]
- **问题**: 新型装甲模块可加快/加大角度行星进入，wiki 未提及。与 engineering 的装甲改造部分相关。
- **修正**: 考虑在相关页面添加

#### 15. 🔴 空间站武器造成 plasma 伤害 — wiki 无记录
- **影响页面**: [[security]]
- **问题**: Patch 4.3.0.1 变更了空间站防御武器的伤害类型为 plasma（等离子）。此变更影响 security.md 中关于空间站安保和犯罪惩罚的讨论——等离子伤害穿透抗性，使空间站更加致命。
- **修正**: 在 security.md 添加空间站武器伤害类型说明

#### 16. Power Play 银河地图标记与冲突区域 — wiki 无记录
- **影响页面**: [[powerplay]]
- **问题**: Patch 4.3.0.1 新增:
  - 削弱/强化标记系统（地图上标记前3最受攻击/削弱的星系，每日更新）
  - Power Conflict Zones（在标记星系生成，使战斗成为可行的削弱方式）
  - +25% 功勋加成（标记星系中所有削弱行动）
  - +35% 功勋加成（强化标记星系中所有强化行动）
  - 分级功勋奖励系统（贡献越高→奖励越高）
  - 星系必须被削弱至未占领并在**1个周期内**获取才能获得奖励
  Wiki 的 powerplay.md 完全未记录这些 PP 2.0 后续重要更新。
- **修正**: 在 powerplay.md 添加"银河地图标记与冲突区域"章节

#### 17. NPC 战斗 AI 大幅改进 — wiki 部分覆盖
- **影响页面**: [[odyssey]]
- **问题**: Patch 4.3.0.1 大幅改进 NPC AI（Haste系统、掩体优先、更快反应、更好地使用手雷、团队感知、EMP逻辑修正）。Wiki 的 Odyssey 页面仅简单提及地面战斗但未反映 AI 改进。
- **修正**: 在 odyssey.md 地面战斗章节提及 AI 改进

---

### Patch 4.2.2.0 — Dodec Update (2025-11-11)

#### 18. ✅ 大部分已通过之前审计修正
- Dodec 空间站 ARX→免费 (2026年5月) — 已在 colonization.md 修正 ✅
- 星系统计平衡(40/40/40/20/40) — 已在 colonization.md ✅
- 精炼厂联系人重新启用 — 已在 colonization.md 隐含 ✅
- Emergency Power Cells 行星工业经济生产 — 已在 colonization.md ✅
- 殖民 Beta 结束 — 已在 colonization.md ✅

#### 19. 中队货物保险重做 (50%货物恢复) — wiki 无记录
- **影响页面**: [[ships]] 或新页面
- **问题**: Squadron Cargo Insurance 被重做为"rebuy时恢复50%丢失货物"。此功能可能影响运输策略，wiki 未提及。
- **修正**: 考虑在 trade-optimization.md 提及

#### 20. 势力关怀包 30天过期 / 材料→Cr转换 — wiki 无记录
- **影响页面**: [[powerplay]]
- **问题**: Powerplay Care Packages 现在30天后过期（自动开启→材料溢出转Cr）。等级化转换率(G1-G5: 2,000-32,000 Cr)。Wiki 未提及此变更。
- **修正**: 在 powerplay.md 势力奖励章节更新

---

## 🟡 仍在 wiki 中但之前未修正的遗留错误

#### 21. ships.md 仍含"重力摆锤（最多12个！）"和"SCO无缺点"
- **影响页面**: [[ships]]
- **问题**: ships.md 第24行仍说"重力摆锤（最多12个！）极其危险"（已在 trade-optimization 和 ship-operations 修正但 ships.md 遗留）；第68行仍说"SCO引擎...相比旧FSD无任何缺点"（已在 ship-operations 修正）。
- **修正**: 同步修正 ships.md

#### 22. ships.md 仍含"导航锁定比超速制动快得多"
- **影响页面**: [[ships]]
- **问题**: ships.md 第79行仍保留了 Nav-Lock 的错误描述。
- **修正**: 修正为更准确的描述

---

## 汇总: 需修正条目

| # | 优先级 | 补丁 | 影响页面 | 问题 |
|---|--------|------|---------|------|
| 13 | 🔴 HIGH | 4.3.0.1 | engineering.md | 工程抗性硬上限75%未记录 |
| 15 | 🔴 HIGH | 4.3.0.1 | security.md | 空间站武器plasma伤害未记录 |
| 16 | 🔴 HIGH | 4.3.0.1 | powerplay.md | PP地图标记/冲突区域/功勋加成未记录 |
| 5 | 🟡 MED | 4.3.3.0 | ships.md | 缺Lynx Highliner |
| 12 | 🟡 MED | 4.3.0.1 | ships.md | 缺Caspian Explorer |
| 9 | 🟡 MED | 4.3.1.0 | ships.md | 缺Kestrel Mk II |
| 1 | 🟡 MED | 4.4.0.0 | ships.md | 缺Nomad |
| 8 | 🟡 MED | 4.3.3.0 | odyssey.md | 消音武器射程40→128m |
| 7 | 🟡 MED | 4.3.3.0 | trade-optimization.md | 大规模客运疏散任务 |
| 6 | 🟡 MED | 4.3.3.0 | ships.md | Mk II客舱1.5x容量 |
| 3 | 🟡 MED | 4.4.0.0 | engineering.md | Merc Coins/MercGear系统 |
| 21 | 🟡 MED | 遗留 | ships.md | "重力摆锤"和"SCO无缺点"遗留 |
| 22 | 🟡 MED | 遗留 | ships.md | "导航锁定更快"遗留 |
| 20 | 🟢 LOW | 4.2.2.0 | powerplay.md | 关怀包30天过期 |
| 19 | 🟢 LOW | 4.2.2.0 | trade-optimization.md | 中队货物保险50% |
| 10 | 🟢 LOW | 4.3.1.0 | engineering.md | Mk II专属模块 |
| 11 | 🟢 LOW | 4.3.1.0 | powerplay.md | PP商品禁存中队银行 |
| 2 | 📝 NOTE | 4.4.0.0 | (新页面) | Operations系统，建议未来创建 |

---

## 统计

| 类别 | 数量 |
|------|------|
| 🔴 高优先级 | 3 |
| 🟡 中优先级 | 10 |
| 🟢 低优先级 | 3 |
| 📝 建议新建页面 | 1 |
| ✅ 已在之前审计中修正 | — |
| **总计需关注条目** | **17** |

---

## 来源

- `/raw/update logs/Patch4.2.2.0.md` — Dodec Update (2025-11-11)
- `/raw/update logs/Patch4.3.0.1.md` — Caspian Explorer Update 1 (2025-12-02)
- `/raw/update logs/Patch4.3.1.0.md` — Kestrel MK II Update (2026-02-24)
- `/raw/update logs/Patch4.3.3.0.md` — Lynx Highliner Update (2026-04-28)
- `/raw/update logs/Patch4.4.0.0.md` — Operations Update (2026-06-30)
- `/raw/update logs/Patch4.4.0.2.md` — Operations Hotfix (2026-07-01)
- `/raw/update logs/Patch4.4.0.3.md` — Operations Update 3 (2026-07-02)

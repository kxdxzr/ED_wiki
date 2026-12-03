---
tags: [entity, pvp, combat]
type: entity
---

# PvP 与约架 (PvP & Duels)

## 概述

 Elite Dangerous 没有独立的“决斗模式”。玩家之间的战斗分两类：

- **Open 随机遭遇**：在开放模式里遇到其他指挥官，可能是 PvP、护航、拦截或单纯路过；没有预设规则，胜负与追责都由游戏机制决定。
- **约架 / 切磋（consensual duel）**：双方（或两队）事先约好时间、地点和配装限制再进行对战，目的是练习技术而不是刷杀。这类规则是**社区约定**，不是游戏强制机制。

## 约架的常见社区规则（参考）

不同组织/中队的具体规则不同；**下面列出的都只是参考规则**，实际约架由双方**自行商议遵守哪些**，没有统一强制标准。约架前先问清对方用的规则集，别默认对方认同。

### 开场流程（用户口径）

- 双方起始**间隔约 10 km**，相向**对冲**，交错后正式开始交战。不要在交错前开火或做规避动作。
- 开战前确认**关闭犯罪/通缉报警**：双方不处于通缉状态，约架地点选在无安保/无 NPC 警察区域，不攻击旁观者或平民，避免安保舰介入打断切磋。

### 本地/用户口径（2026-11-26）

| 约定 | 说明 |
|------|------|
| **禁用 Drag** | 通常指推进器的 **Dirty / Drag Drives** 实验效果（提升机动、代价是高热量）；部分规则也把 **Drag Munitions**（让目标 ENG 额外推力失效的导弹实验效果）列入禁用 |
| **禁用“奶光”** | 社区俗称，指带 **Regeneration Sequence / Concordant Sequence** 等友军护盾恢复效果的光束（只对 Wing 友军生效，不能治疗自己；2v2/编队切磋常见禁用） |
| **不能倒车** | 禁止用**反向推进**贴脸/绕后打（即所谓“倒车”或 reverse joust）；这是社区常见约定，用户口径明确提到 |
| **禁用追踪导弹** | 约架常见禁用 **Seeker / Pack-Hound** 等追踪/寻的导弹（用户口径；Cerberus/PVP Hub 指南也列为推荐禁用） |
| **关闭犯罪/通缉报警** | 约架不应触发通缉或犯罪报警，避免 NPC 安保/警察介入；开战前确认无通缉状态、选无安保区域、不攻击旁观者或平民（与 PVP Hub “禁犯罪”一致） |

### PVP Hub / Cerberus 指南列出的规则

以下为 New Pirate Initiative / Cerberus Syndicate 指南引用的 **PVP Hub Discord 多数人遵循的规则**（不是官方规则）：

| 规则 | 说明 |
|------|------|
| 禁 Premium / Standard Munitions | 高级/标准弹药不使用（文中注明有例外情况） |
| 不违反游戏 TOS | 不用外挂、脚本、机器人；VoiceAttack 等简化操作的宏在官方允许范围内 |
| 禁止 Combat Log | 不在战斗中退出/强关客户端；宁可付 rebuy |
| 禁治疗 / Concordant | 与“奶光”一致，禁用 Regeneration / Concordant Sequence |
| 禁 SLF | 不放舰载战斗机 |
| 不能超空间跃迁走了又回来 | “No waking and coming back”——超空间跃迁逃离后不再返回继续打 |
| 禁犯罪 | 约架地点与方式不触发犯罪/通缉干扰（如不攻击旁观者、不利用 NPC 安保） |
| 断线/崩溃后不 rejoining | 战斗已经开始后，掉线或崩溃不再回来继续 |
| 默认中型船 | 除全体同意改规则外，只用中型船 |

**让切磋更有趣的推荐约定**：

- 编队战不要直线逃离（don't straight-line away）
- 不用 Seeker / Pack-Hound 导弹
- 尽量不用基础合成弹药（Basic Synth），练瞄准与弹药管理
- 不开启静默飞行（Silent Running，当前热量机制下过于强势）
- **Fight to the death**（打到一方击毁，不中途脱离）
- 按时到场、尽量公平配对

**通用礼仪**：开打前讨论好地面规则（禁哪些武器/船型、是否设时间限制）、遵守约定；不 Block 对方（会破坏 instancing），打赢打输都发 **GG/GF**；不要 Combat Log；带足 rebuy（指南建议至少 3 次）。

> 以上规则**只在双方同意的约架中成立**；Open 里随机遭遇不受此约束。

## PvP 逃生基础

> **进入 Open 就要做好随时被人拦截的准备**：不要假设自己是安全的；把逃生键位、rebuy 和超空间目标提前准备好。

> 摘自 Cerberus Syndicate《NEW PIRATE INITIATIVE GUIDE TO PVP & PVE》：被拦截且处于劣势时的标准逃生流程。机制见 [[supercruise-hyperspace]]、[[ship-operations]]。

**事前准备**：

- **配置与船况**：一切逃脱的基础是**船还能扛住几轮火力**。进入 Open 前先看当前船的护盾、船体完整度（Ship Integrity）和模块损伤——残血、模块损坏就先停靠维修/补给，别硬出门；按要去的区域风险配盾/盾扩、装甲与维修手段（AFMU / 维修无人机），见 [[ship-operations]] 的“船体、完整度与维修”。
- 进入高风险星系（Deciat、活跃 CG、Shinrarta Dezhra 等）后，**立刻在星系图规划下一个星系**。
- 把 **Target / Plot Next System in Route** 绑到顺手键；Hyperspace 与 Supercruise 分开绑定。
- **永不驾驶付不起 rebuy 的船**；练习期建议留至少 3 次 rebuy。

**被拦截且要输了**：

1. **投降**：油门归零（Submit），缩短 FSD 冷却时间。
2. **配电**：4 PIP 给 SYS、2 PIP 给 ENG——护盾强度约 ×2.5，同时保留推进器 boost。
3. **规避（核心手段：boost + 侧推）**：持续 boost 并做 180° 转向或不规则机动；同时用**横向推进（侧推）**横向平移躲开部分火力，尤其是会让你进冷却、无法重启 FSD 的 FSD Reboot 导弹。
4. **锁目标**：按 Plot Next System in Route 锁定超空间跃迁目的地。
5. **超空间跃迁**：FSD 就绪后对准目标星系按 Hyperspace 超空间跃迁离开；若对方可能追尾流，**落地后立刻再超空间跃迁一次**。
6. **修复**：到最近的星系或舰队航母修船。

> 不要 Combat Log（战斗中强退/退出）；见上方“通用礼仪”。

## 阻止逃脱的手段与应对（PvP 视角）

> 这些机制的详细数值已在其它页，本节只写 PvP 中的应对要点：**质量锁**见 [[supercruise-hyperspace]]，**FSD 中断类实验效果**见 [[engineering-experimental]]，**FSD Disrupter 导弹**见 [[modules-weapons]]，**ECM 用法**见 [[ship-operations]]。

| 手段 | 对 PvP 的影响 | 应对 |
|------|---------------|------|
| 质量锁（Mass Lock） | 由**同级或更重船体**造成（MLF 相当或更高），拖慢超巡（Supercruise）充能；超空间跃迁免疫 | 直接超空间跃迁（Submit 缩冷却）或 boost 脱离范围 |
| Mass Lock Munition（鱼雷挂架实验效果） | 命中后延缓 FSD 充能，**不是**靠船体质量产生的质量锁 | 超空间跃迁或拉开距离，不在超巡里硬充 |
| FSD Interrupt / FSDI 导弹 | 强制 FSD 重启，短时间无法跃迁 | **实战中 ECM 很少有人用**；主要靠 **boost + 侧推** 躲弹，重启期间 4 PIP SYS 保盾，恢复后立即超空间跃迁（ECM 理论上可对抗 FSD 重启导弹，但不是主流做法） |
| Shift-Lock Canister / Ion Disruption | **地雷**实验效果：Shift-Lock 让爆炸范围内所有 FSD 重启；Ion Disruption 让目标推进器重启（期间也无法启动 FSD） | 避开雷区、别穿过地雷；被命中后扛过重启，推进器恢复即 boost + 超空间跃迁 |
| FSD Interdictor | 把目标从超巡拉出 | 超空间跃迁免疫；被拉出后 Submit + 超空间跃迁 |

> 约架中是否允许这些手段应按上方“参考规则”事先商议。

## 相关页面

- [[new-player-guide]] — 游戏模式（Open / PG / Solo）与社区规范
- [[ship-operations]] — 战斗操作、热管理、低/超空间跃迁逃生
- [[engineering-experimental]] — 拉力驱动（Drag Drives）、Drag Munitions、Regeneration Sequence 等实验效果
- [[bounty-hunting]] — 赏金狩猎与 PvE 战斗
- [[conflict-zones]] — CZ 与战斗债券

## 来源

- 用户口径（2026-11-26）：社区约架常禁用 Drag、“奶光”，且不能倒车；具体规则因组织而异。
- Cerberus Syndicate《NEW PIRATE INITIATIVE GUIDE TO PVP & PVE》（INARA 文档，2026-11-26 抓取）的 “PVP GUIDELINES” 节，引用 PVP Hub Discord 的 Fight Rules 与推荐约定。

---
tags: [log]
type: log
---

# 操作日志

## [2026-12-19] mercgear-450-crossrefs | 版本记录与 raw 引用同步 4.5.0.0 Merc Gear

**操作类型**：补全 4.5.0.0 版本记录中遗漏的两件 Merc Gear，并在 `index.md` 的 raw 引用处注明 2026-12-10 新增 3 条蓝图尚未回写 raw。

**修改**：
- `wiki/version-history.md`：4.5.0.0 版本表行与「当前状态」补 `Copperhead、4 个新模块与 2 件 Merc Gear（Rapid Plasma Accelerator、Super Low Emissions Powerplant）`。
- `wiki/index.md`：`raw/engineering/edsy-engineering.json` 参考行注明「2026-12-10 新增 3 条 MercGear 蓝图已补入 wiki，raw 尚未重抓」。

**备注**：`python audit/check_wiki.py` 0 errors。本地提交不推送。

## [2026-12-19] mercgear-450-new-modules | 补录 4.5.0.0 两件新 Merc Gear 的 EDSY 蓝图与满级数值

**操作类型**：用户指出 EDSY 已更新 4.5.0.0 两件新 Merc Gear 模块（Rapid Plasma Accelerator、Super Low Emissions Powerplant / Heat Efficient），要求更新 wiki。

**核实（2026-12-19）**：
- EDSY `eddb.js`（线上 HTTP `Last-Modified: 2026-12-10`，`version 425009902`）蓝图块由 87 条增至 **90 条**，新增 3 条 MercGear 预改造蓝图：`wpn_rpl`（Rapid Plasma，`fdname:'PlasmaAccelerator_Rapid'`）、`cpp_he5`（Heat Efficient (C5)，`PowerPlant_HeatEfficientS5C5`）、`cpp_he6`（Heat Efficient (C6)，`PowerPlant_HeatEfficientS6C5`）；预改模块预设 `833200`（3B 固定 Plasma Accelerator）、`415102`（5A Power Plant）、`416102`（6A Power Plant）。
- `wpn_rpl` G1–G5 高 roll：伤害 −5/−6.67/−10/−15/−20%；热负荷 +1/+1/+1.34/+2/+3%；弹速 +10.2/+14.07/+22.7/+38.54/+58.73%；连发间隔与装填 −5/−6.67/−10/−15/−20%。材料 G2：Mechanical Scrap / Vanadium / Conductive Components；G3：Mechanical Scrap / Vanadium / Electrochemical Arrays；G4：Mechanical Equipment / High Density Composites / Tin / Polymer Capacitors；G5：Mechanical Components / Proprietary Composites / Modified Embedded Firmware / Military Supercapacitors（各 1）。EDSY 行尾 `TODO: merccoin 0,?`。
- `cpp_he5` / `cpp_he6` G1–G5：质量 −5/−6.67/−10/−15.04/−20%；完整度 −6.25/−6.25/−8.33/−12.5/−18.8%；功率 −3.75/−3.75/−5/−7.5/−11.28%；废热系数 −18.75/−25/−37.5/−56.39/−75%。材料 G2：Sulphur / Iron / Conductive Components；G3：Iron / Conductive Components / Heat Exchangers；G4：Conductive Components / Heat Exchangers / Conductive Ceramics / Heat Vanes；G5：Decoded Emission Data / Chemical Manipulators / Proto Heat Radiators / Exquisite Focus Crystals（各 1）。EDSY 行尾 `TODO: merccoin 0,5,8,15,20` → G2–G5 每级 2/3/4/5 次 roll，总消耗 2×5+3×8+4×15+5×20 = **194 红币**。
- Stock（`raw/module/`）：3B PA `83320` 质量 8 t、完整度 64、功耗 1.97 MW、伤害 83.4、电容消耗 13.6、热负荷 21.75、弹速 875 m/s、连发间隔 3.45 s、射速 0.29/s、装填 6 s、弹匣 5、备弹 100、DPS 24.174；5A PP `41510` 质量 10 t、完整度 106、功率 20.40 MW、废热系数 0.40；6A PP `41610` 质量 20 t、完整度 124、功率 25.20 MW、废热系数 0.40。
- 满级实际值（stock × (1+G5%)）：Rapid Plasma 伤害 66.72、热负荷 22.40、弹速 1,388.9 m/s（`shotspd` 无 `modset`/`modadd`/`modmod` 标记，EDSY `getBlueprintGradeRollAttrModifier` 按 ÷100 百分比处理 → 875×1.5873；若游戏内为固定值以游戏内为准）、连发间隔 2.76 s（射速 0.362/s）、装填 4.8 s，DPS 24.17 不变。Heat Efficient 5A：质量 8.00、完整度 86.07、功率 18.10 MW、废热系数 0.10；6A：质量 16.00、完整度 100.69、功率 22.36 MW、废热系数 0.10。
- Almanac-Core（2026-12-19 核对）：`data/ships/pre-engineered.jsonc`（69,084 字节）与 `blueprint-merc-coin-costs.jsonc`（3,362 字节）均未收录这两件；最近提交 `219e8325`（2026-12-13）仅依赖升级。**两件模组购买价与 Rapid Plasma 的 G2–G5 红币单价仍未知**，wiki 标「待核实」，不估算。

**修改**：
- `wiki/engineering-blueprints.md`：蓝图计数 87→90（预改造 14→17；合计 90）；Merc 满级实际属性表补 Rapid Plasma 与 Heat Efficient 5A/6A 三行；新增「4.5.0.0 新增 MercGear 预改造蓝图（EDSY 2026-12-10）」G1–G5 数值/材料/merccoin 表及 `shotspd` 口径注；数据缺口与来源补 2026-12-10 快照与 Almanac-Core 缺口（`raw/engineering/edsy-engineering.json` 仍为 2026-11-21 的 87 条快照）。
- `wiki/engineering.md`：MercGear 段补 4.5.0.0 两件与 22 件总数；预改造武器槽表补 Rapid Plasma 行（模组价/魔改总消耗/合计待核实）；预改造核心模块表补 Heat Efficient 5A/6A 两行（魔改总消耗 194、模组价待核实）与价格口径注；87→90 引用与来源日期同步。
- `wiki/modules.md`：4.5.0.0 段两处「EDSY 尚未收录」改为「EDSY 2026-12-10 快照已收录」，并在 Merc Gear 两件表下补 EDSY 蓝图/预设/G5 数值与待核实说明。
- `wiki/modules-weapons.md` 第 294 行、`wiki/modules-core.md`「4.5.0.0 新增核心模块」：补对应 EDSY 蓝图 ID、预设与 G5 满级数值。
- `wiki/unlockables.md`：红币渠道行补 4.5.0.0 两件模块；`wiki/operations.md`、`wiki/ship-operations.md`：MercGear 数量由「共 15 件」改为首发 15 件、当前 22 件（按名称计）。
- `wiki/engineering-experimental.md`：90 条蓝图引用与来源注；`wiki/index.md`：modules / engineering / engineering-blueprints 摘要同步。
- `wiki/log.md`：本条；`2026-12-10 raw-module-unify`、`edsy-new-modules`、`copperhead-edsy`、`copperhead-release` 条目中「Merc Gear 两件 EDSY 未收录/尚未收录」原句后行内追加取代标记（不改原文）。

**备注**：`python audit/check_wiki.py` 0 errors。本地提交不推送。

## [2026-12-18] scan-remaining-unlockables | 复核其余【解锁】项是否实为兑换；修正 Caustic Sink 为 Cr 直接购买

**操作类型**：回答用户「还有什么其他的可能也是兑换的吗」——逐项复核 `wiki/unlockables.md` 中仍标【解锁】的条目与其余科技经纪商装备。

**线上核对（2026-12-18，Fandom `Technology_Broker` + 各模块页 + 官方公告）**：
- **人类科技经纪商 Unlocks（永久解锁）**：Corrosion Resistant Cargo Rack、Enzyme Missile Rack、Meta Alloy HRP、Remote Release Flechette（固定/炮塔）——均为交一次材料后永久可用 Cr 购买，与表内【解锁】一致。
- **人类科技经纪商 Purchases（按次兑换）**：Engineered DSS V1、Engineered FSD V1（5A 非 SCO）、Engineered Seeker Missile Rack V1、Modified Mining Laser——均与表内【兑换】一致。
- **Cosmetics**：Thargoid Bobblehead 为一次解锁后 Livery 永久免费使用，属永久解锁（非兑换）。
- **守护者 Unlocks（永久解锁）**：Guardian FSD Booster、Gauss / Plasma / Shard Cannon、HRP / MRP / SRP、Hybrid Power Plant / Distributor、XG7 / XG8 / XG9。
- **守护者 Purchases（按次兑换）**：Modified Gauss / Plasma / Shard Cannon（C1/C2），`guardian-technology.md` 已标按次兑换。
- **救援巨舰**：Azimuth Enhanced AX Multi-cannon（C2/C3）为按次兑换；**Caustic Sink Launcher** 与 **Thargoid Pulse Neutraliser** 自 2024-02-29 起已取消科技经纪商材料要求，改为救援巨舰用 Cr 直接购买（官方公告《Titan Combat Rewards & Changes》；Fandom 两模块页均注明）。Fandom `Technology_Broker` 的 Rescue Megaship 表仍列旧材料，属未同步的旧数据。
- **结论**：无其他【解锁】项应改为【兑换】；唯一需改的是把 Caustic Sink 从「永久解锁」清单移出。

**修改**：
- `wiki/unlockables.md`：「永久解锁」清单删去「救援巨舰的 Caustic Sink」；第三条改为「已取消材料要求（Cr 直接购买，既非解锁也非兑换）」，同时列 Caustic Sink Launcher 与 Thargoid Pulse Neutraliser；来源补 Fandom 模块页与官方公告。
- `wiki/log.md`：上条 `online-verify-exchange-and-heatsink` 的「未核对 Caustic Sink」备注行内追加取代标记。
- `python audit/check_wiki.py` 0 errors。

## [2026-12-18] online-verify-exchange-and-heatsink | 线上核对兑换分类，修正 Sirius 散热片数值与 AX 导弹架分类

**操作类型**：用户要求「线上检索核对一下这些」——核对 `exchange-sirius-heat-sink`、`exchange-all-preengineered-fsds` 的兑换结论，并顺带核对相关数值。

**线上核对结果（2026-12-18）**：
- **Sirius Heat Sink Launcher = 按次兑换**：Fandom `Heatsink_Launcher` 的 Sirius 段写明「unlocking it ... immediately adds one module to local Outfitting storage ... can be unlocked repeatedly to obtain multiple copies」；Reddit 亦称 per item from broker，非蓝图解锁。
- **所有预改造 FSD = 按次兑换**：Fandom `Frame_Shift_Drive` 的 Pre-Engineered FSD V1 段「Unlike unlocking most other Technology Broker items ... immediately places one module in local storage ... must also be unlocked repeatedly」；`Frame_Shift_Drive_(SCO)` 段「As it is not an unlock, subsequent drives will need to be purchased again」。
- **Engineered DSS V1 亦为按次兑换**：Fandom `Detailed_Surface_Scanner` 段「must also be unlocked repeatedly in order to obtain multiple copies」。
- **Sirius AX Missile Rack 实为按次兑换**：Fandom `AX_Missile_Rack` 写「cost to unlock a single module」；ED Field Manual 写「per-module Technology Broker material exchange」；Reddit 亦称「per item from broker, sadly not just a blueprint unlock」。上一轮把它列为【解锁】有误，本次改为【兑换】。
- **Sirius 散热片数值修正**：总弹药 stock 3 → Sirius 5（+2；自行 G3 Ammo Capacity 为 4，+1）；装填 17.5 s（自行 15 s、stock 10 s）；质量与 stock 相同（自行改造 +100% 质量）；Ammo Capacity 蓝图最高 G3（不是 G5）；模块为 0I 功能挂载（此前写的 3C 来自 Inara，与 Fandom/EDSY/Coriolis 的 class 0 / rating I 不符）。

**修改**：
- `wiki/unlockables.md`：按次兑换清单加入 **Sirius AX Missile Rack**；该行由【解锁】改为【兑换】；Sirius Heat Sink 行改为 0I、5 发、17.5 s、质量不变。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：天狼星 AX 导弹架改为按次兑换；天狼星散热片发射器改为 0I、5 发、G3、17.5 s、质量不变。
- `wiki/engineering.md:124`：散热片预改注补装填/质量对比。
- `wiki/anti-xeno.md:74`：Sirius 预改造 4 发 → 5 发。
- `wiki/modules-utility.md`：散热片总弹药 2 → 3；机制补充补 Sirius 预改数值。
- `wiki/index.md:85`：unlockables 摘要重写，把 Sirius AX 导弹架移入按次兑换。
- `python audit/check_wiki.py` 0 errors。

**备注**：`wiki/unlockables.md` 的「永久解锁」清单仍保留「救援巨舰的 Caustic Sink」；本次未核对 Caustic Sink 的兑换方式，如确认也属按次兑换再改。（已被 `scan-remaining-unlockables` 取代：Caustic Sink 自 2024-02-29 起取消材料要求，改为救援巨舰 Cr 直接购买，既非永久解锁也非按次兑换。）

## [2026-12-18] exchange-all-preengineered-fsds | 明确所有预改造 FSD 均为按次兑换

**操作类型**：用户修正——「所有的预改fsd也是」（承接 Sirius Heat Sink Launcher 为兑换的修正，确认所有预改造 FSD 均为按次兑换而非永久解锁）。

**核实与修改**：全库扫描所有 FSD / Frame Shift Drive / 预改 FSD 词条，未见仍写成「永久解锁」的预改 FSD；进一步把两型预改 FSD（Engineered FSD V1 非 SCO 与 Pre-Engineered SCO FSD V1）的兑换表述在全部相关页面写全：
- `wiki/fsd-technology.md:76`：非 SCO 的 Engineered Frame Shift Drive 5A 补「同样是人类科技经纪商按次兑换，不是一次性解锁——每交一次材料只得到 1 个模块；所有预改 FSD（SCO 与非 SCO）均为按次兑换」。
- `wiki/unlockables.md:23,36`：按次兑换分类改为「**所有预改造 FSD**（Engineered FSD V1 非 SCO、预改造 SCO FSD V1）」；5A 非 SCO 行备注补「与 SCO 版同为按次兑换（不是永久解锁）」（37 行 SCO 版本已为【兑换】）。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：「科技经纪人 / Human Tech Broker」词条按次兑换示例补「所有预改造 FSD，含 Engineered FSD V1 非 SCO 与预改造 SCO FSD V1」。
- `wiki/index.md:85`：`unlockables` 摘要改为「**所有预改造 FSD（SCO 与非 SCO）**、预改 DSS、Modified Mining Laser 等是兑换」。

**备注**：`wiki/abbreviations.md` 的「预改造 SCO FSD (V1)」「预改造 SCO FSD」「预改 FSD（非 SCO）」及 `raw/glossary-zh-en.md` 对应词条本已写「按次兑换」；`python audit/check_wiki.py` 0 errors。

## [2026-12-18] exchange-sirius-heat-sink | Sirius Heat Sink Launcher 实为按次兑换而非永久解锁

**操作类型**：用户修正——「Sirius Heat Sink Launcher也是兑换的」，更正上一提交把它标为【解锁】的分类。

**修改**：
- `wiki/unlockables.md`：Sirius Heat Sink Launcher 行由【解锁】改为【兑换】，备注补「按次兑换的预改 3C 散热片发射器（每次交材料得 1 个模块进本地舾装存储，不是永久解锁）」；「按次兑换」分类清单加入 **Sirius Heat Sink Launcher**。（已被 `online-verify-exchange-and-heatsink` 取代：模块为 0I，总弹药 5 发，装填 17.5 s。）
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：「天狼星散热片发射器 / Sirius Heat Sink Launcher」由「永久解锁 / Permanently unlocked」改为「按次兑换（每次只给 1 个模块，非永久解锁）/ exchanged one at a time (not a permanent unlock)」。
- `wiki/engineering.md:124`：散热片预改版本注补「按次兑换，每次交材料只给 1 个模块进本地舾装存储，不是一次性解锁」。
- `wiki/log.md`：上条 `exchange-vs-unlock-wording` 中 Heat Sink Launcher 的【解锁】表述行内追加取代标记（不改原句）。

**备注**：Sirius AX Missile Rack 仍按永久解锁保留（本次用户未提出其亦为兑换）。（已被 `online-verify-exchange-and-heatsink` 取代：Sirius AX Missile Rack 实为按次兑换。）`python audit/check_wiki.py` 0 errors。

## [2026-12-18] exchange-vs-unlock-wording | 兑换制模组从「解锁」改为「兑换」并清理残余误写

**操作类型**：用户指示——「那些说是解锁实际上只是兑换的模组应该把解锁换成兑换」；全库扫描仍写成「解锁」的按次兑换装备，统一改为「兑换」。

**修改**：
- `wiki/modules-optional.md:348`：DSS 预改 V1 原写「人类 Technology Broker 解锁 / 解锁材料 / 解锁直接获得 1 个模块，可重复解锁」→ 改为「**按次兑换**（不是一次性解锁） / 兑换材料 / 每交一次材料得 1 个模块进本地舾装存储，可重复兑换」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：「技术经纪人 / Technology Broker」词条原写「用材料解锁守护者模块、Human Tech Broker模块和预改造装备」→ 改为「用材料**永久解锁**普通模块（守护者模块、Human Tech Broker 模块等），或**按次兑换**预改造装备（每次只给 1 个模块进本地存储）」。
- `wiki/unlockables.md`：按次兑换分类中误列已取消材料要求的 Thargoid Pulse Neutraliser → 从该列移除并新增「非材料兑换」行（自 2024-02-29 起取消材料，救援巨舰 Cr 直接购买）；Sirius AX Missile Rack、Sirius Heat Sink Launcher 两行补【解锁】标签，与表内分类一致。（已被 `exchange-sirius-heat-sink` 取代：Sirius Heat Sink Launcher 实为按次兑换，非永久解锁。）
- 顺带同步：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 的「酶化导弹挂架 / Enzyme Missile Rack」中文列原误写「Powerplay解锁」（英文列已写 Human Tech Broker unlock; not a PowerPlay module）→ 改为「人类科技经纪商（Human Tech Broker）永久解锁（非 Powerplay 模块），占用实验武器槽位」。

**备注**：其余按次兑换模组（预改造 SCO FSD、Engineered FSD V1 非 SCO、Engineered Seeker Missile Rack V1、Modified Mining Laser、Modified Guardian 武器、Azimuth 强化 AX 多管机炮）在 `fsd-technology.md`、`guardian-technology.md`、`abbreviations.md`、`raw/glossary-zh-en.md` 已统一为「兑换/按次兑换」，本次扫描未见其它残留。`python audit/check_wiki.py` 0 errors。

## [2026-12-18] trailblazer-megaship-surface-station-materials | 修正开拓者巨舰建材来源为「只能从地面站获取的材料」

**操作类型**：用户修正——殖民建材运输中开拓者巨舰备有殖民所需大部分材料，应表述为「包括只能从地面站获取的材料」，不是原写的「仅限行星」。

**修改**：
- `wiki/trade-optimization.md`「建材采购 → 开拓者巨舰（最佳）」第 1 条：`含通常仅限行星的材料` → `包括通常只能从地面站获取的材料`（其余「到达和停靠极快」「缺点：附近航母泊位几乎永远被占」不变）。
- `wiki/index.md` trade-optimization 摘要补建材采购要点（开拓者巨舰含地面站限定材料、航母泊位常被占、精炼厂先建）。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-18] guardian-pd-vs-g4-super-conduits | 守护者分配器对比补 G4 充能增强 + 超级导管 列

**操作类型**：用户要求给 Guardian PD 增加与「A 级 G4 Charge Enhanced + Super Conduits」的对比。

**依据**：EDSY `raw/engineering/edsy-engineering.json`（2026-10-21）——`cpd_ce` G4：WEP/ENG/SYS 充能 +36%、容量 −4%；`cpdx_sc`（Super Conduits）：充能 +4%、容量 −4%（乘算）。人类 5A stock 41.0 MJ / 4.30 MJ/s / 29.0 / 2.50 / 0.74 MW / 20 t / 106（`raw/module/cpd.json`）。

**计算**（基础值 × 蓝图 × 实验效果，中间不取整）：
- G4 充能增强：WEP 39.36 → 39.4 MJ、4.30 × 1.36 = 5.85 MJ/s；ENG/SYS 27.84 → 27.8 MJ、2.50 × 1.36 = 3.40 MJ/s；WEP 空→满 6.73 s。
- **G4 充能增强 + 超级导管**：WEP 41 × 0.96 × 0.96 = 37.8 MJ、4.30 × 1.36 × 1.04 = 6.08 MJ/s；ENG/SYS 29 × 0.96 × 0.96 = 26.7 MJ、2.50 × 1.36 × 1.04 = 3.54 MJ/s；WEP 空→满 37.7856 / 6.08192 = 6.21 s；功耗 0.74 MW；质量/完整度 20 / 106。
- G5 + 超级导管对照：WEP 37.4 MJ / 6.48 MJ/s；ENG/SYS 26.4 MJ / 3.77 MJ/s；WEP 空→满 5.77 s；G5 + 集群电容：WEP 42.1 MJ / 6.11 MJ/s。
- 对比 Guardian 5A（WEP 29.0 MJ / 6.00 MJ/s、ENG/SYS 22.0 MJ / 3.30 MJ/s、WEP 空→满 4.83 s、功耗 0.96 MW、质量/完整度 21 / 99、全船功率 +4%）：G4 + 超级导管 WEP 容量 +30%（37.8 vs 29.0）、WEP 充能略高（6.08 vs 6.00）、ENG/SYS 容量 +21%（26.7 vs 22.0）、ENG/SYS 充能 +7%（3.54 vs 3.30）、功耗低 0.22 MW、完整度 106 vs 99；Guardian 只剩 +4% 全船功率、WEP 空→满更快（4.83 vs 6.21 s）和免工程。

**修改**：
- `wiki/modules-core.md`「Guardian 与工程模块对比（5A）」能量分配器表新增 **G4 充能增强 + 超级导管** 列；基准说明补「超级导管」列含实验效果；要点补 G4 + 超级导管 数据、与 Guardian 的逐项差异及结论。
- 修正 `wiki/abbreviations.md` / `raw/glossary-zh-en.md` 的 Super Conduits 条目：原「超导线圈：提升电容与充能率」效果写反且名称与工程页不统一；主名统一为「超级导管（超导线圈 / 超充能）」，效果改为 WEP/ENG/SYS 容量 −4%、充能 +4%。能量分配器行「超充能(Super Conduits)」改「超级导管(Super Conduits)」；`wiki/engineering.md` 实验效果行同步。
- `wiki/index.md` modules 摘要行补能量分配器对比要点。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-18] guardian-pp-vs-g4-thermal-spread | 守护者发电机对比补 G4 过充 + 热扩散 列

**操作类型**：用户要求给 Guardian PP 增加与「A 级 G4 过充 + 热扩散」的对比。

**依据**：EDSY `raw/engineering/edsy-engineering.json`（2026-10-21）——`cpp_oc` G4：发电容量 +33%、热效率 +20%、完整度 −20%；`cppx_ts`（Thermal Spread）：热效率 −10%（乘 0.9）。人类 5A stock 20.40 MW / 0.40 / 10.0 t / 106（`raw/module/cpp.json`）。

**计算**：
- G4 过充：20.40 × 1.33 = 27.13 MW；0.40 × 1.20 = 0.48；质量 10.0 t；完整度 106 × 0.80 = 85。
- **G4 过充 + 热扩散**：27.13 MW；0.48 × 0.90 = **0.43**；质量 10.0 t；完整度 85。
- G5 过充 + 热扩散：28.56 MW；0.50 × 0.90 = 0.45；质量 10.0 t；完整度 80。
- 对比 Guardian 5A（26.90 MW / 0.50 / 11.7 t / 106）：G4 + 热扩散 功率 +0.9%、废热低 14%、轻 1.7 t；Guardian 仅剩完整度 106 vs 85 与免工程。

**修改**：
- `wiki/modules-core.md`「Guardian 与工程模块对比（5A）」发电机表新增 **G4 过充 + 热扩散** 列；基准说明改为「无实验效果为基准（+ 热扩散列含实验效果）」；要点补 G4+热扩散 / G5+热扩散 数值与结论（G4+热扩散已在功率/废热/质量三项压过 Guardian）。
- 顺带修正 `wiki/abbreviations.md` 与 `raw/glossary-zh-en.md` 的「热扩散 Thermal Spread」释义：原写「将热量从船体热信号转移为模块热输出，降低被扫描概率」有误；按 EDSY 改为发电机热效率 −10%（发热更低）、推进器引擎热负荷 −10%、FSD 热负荷 −10%。
- `wiki/index.md` modules 摘要行补发电机对比要点。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-18] guardian-layouts | 守护者建筑布局与蓝图对应（Turtle=Module，Bear/Hammerbot/Bowl=Weapon）

**操作类型**：用户问「模组和武器坟存在不同变体吗」。核实后补入布局分型。

**核实**（Canonn Research「Guardian Structure」页面 + Elite Cheat Sheet + ED Utilities 站点表，均为社区资料，布局名是 Canonn 命名而非游戏内名称）：
- **Tiny**（Fistbump / Lacrosse / Crossroads）：无数据终端，别去。
- **Small，Turtle**：Module 蓝图。
- **Small，Bear / Hammerbot / Bowl**：Weapon 蓝图（三型都产武器）。
- **Medium，Squid / Robolobster / Stickyhand**：Vessel 蓝图（需 Ancient Key）。
- 蓝图类型由**布局**决定而不是地点；同一布局换星系产出不变。
- 已核实各站点布局：Synuefe EU-Q c21-10 A 3 = Bear、Vela Dark Region EG-X B1-1 A 1 = Bear、Col 173 Sector HR-M B23-3 B 7 = Hammerbot、Synuefe ZL-J d10-109 E 3 = Hammerbot、Synuefe GV-T b50-4 B 1 = Bear、Synuefe BH-J d10-68 C 1 = Bowl；大型建筑 EU-Q c21-15 A 1 = Squid、FL-X b1-7 A 3 = Squid、EN-H d11-96 7 A = Stickyhand、AH-J d10-20 A 3 = Stickyhand、IL-N c23-19 B 2 = Squid。

**修改**：`alien-sites.md`「小型守护者建筑」新增布局-蓝图对照表；模块蓝图表注「17 处均为 Turtle 布局」；武器蓝图常用站点的备注列改为**布局**列（Bear / Hammerbot，并按用户「武器坟应有 3 种」补 **Bowl** 样例 Synuefe BH-J d10-68 C 1，坐标 -15.3128 / 53.2152，来源 ED Utilities + Inara 日志）；大型建筑一节补「中型站点，Squid/Robolobster/Stickyhand，已核实 5 处」；来源行补 Canonn 布局命名。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-18] guafen-shorthand | 新增社区黑话「瓜坟」= 可刷蓝图的守护者遗迹

**操作类型**：用户口径「瓜坟一般指可以刷蓝图的守护者遗迹」。

**修改**：
- `abbreviations.md`「社区黑话与工程缩写」表在瓜族科技/挖坟旁新增 `瓜坟` 行：瓜 = Guardian、坟 = 遗迹，一般指能刷蓝图碎片的守护者遗迹/建筑（Guardian Structure——Module / Weapon / Vessel Blueprint Fragment），也泛指守护者地面站点；对应动作「挖坟」。
- `挖坟` 行改为「去守护者遗迹（瓜坟）刷蓝图碎片与材料的解锁流程」，并加 [[alien-sites]] 链接。
- `index.md` 检索摘要的通用术语列表补「瓜坟=可刷蓝图的守护者遗迹」。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] weapon-abbrev-gauss-axmc-kestrel | 武器简称补录：高斯、AXMC / EAXMC、隼专武

**操作类型**：用户指出三处简称缺口并给出社区口径——Guardian Gauss Cannon → **高斯**；AXMC 补录，且口语 AXMC **通常指 Enhanced AX Multi-Cannon**，基础版 AX Multi-Cannon 是它的下位替代；Enhanced AX Multi-Cannon → **EAXMC**；Mk II Plasma Shock Accelerator → **隼专武**。

**核实**：
1. **隼 = Kestrel Mk II**（`abbreviations.md` 飞船表，2026-11-11 用户口径，非 Eagle）；Mk II Plasma Shock Accelerator 为 Kestrel Mk II 专属（`modules-weapons.md` 机制段、`modules.md` Mk II 索引）。
2. **Enhanced 确实强于基础版**：C2 固定 27.90 vs 23.64 DPS、C3 固定 42.90 vs 35.97 DPS（`modules-weapons.md` AX 多管机炮表），约 +18–19%；**万向节版本只有 Enhanced 有**，基础版只有固定/炮塔。
3. **Guardian Gauss Cannon 有 C1/C2 两种**，原词条写「Class 2固定」不准确；穿甲 140 为全变体 AX 武器最高。

**修改**：
- `abbreviations.md` 武器简称表新增 4 行：`高斯 / Gauss`、`隼专武`、`AXMC`、`EAXMC`。AXMC 行写明「口语通常指增强版、基础版是下位替代、精确写 EAXMC」；EAXMC 行写明**固定 / 万向 / 炮塔三种挂载齐全**（基础版只有固定和炮塔），并列出三种挂载的 C2/C3 DPS（C2 27.90 / 26.40 / 12.50，C3 42.90 / 41.80 / 24.40）。
- `abbreviations.md` 全量表与 `raw/glossary-zh-en.md` 同步四处：Gauss 改「Class 1/2」并加「高斯 / Gauss」；AX Multi-Cannon 加 AXMC 口径；Enhanced AX Multi-Cannon 加「缩写 EAXMC」；Mk II 等离子冲击加速器加「Kestrel Mk II（隼）专属、社区称隼专武」。
- `thargoid-combat-mechanics.md` 刷侦察机推荐由「L 级炮塔 AXMC」改为「L 级炮塔 Enhanced AX Multi-Cannon（EAXMC）」，与新口径一致。
- `index.md` 检索摘要的武器简称列表补入 高斯 / AXMC / EAXMC / 隼专武。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] log-superseded-markers | 给已推翻的两条日志结论加「勿引用」标记

**操作类型**：检索层自检。`revision-batch-1217` 条目里有两句话已被同日后续提交推翻，但日志原文仍会命中检索：①「T8 约 +15 秒/台」；②「OP = Open（开放模式）」。日志按规范不重写，只在原句后追加更正指向。

**修改**：`log.md` 的 `revision-batch-1217` 第 1 条追加「该句无可靠出处，已在同日 `scanner-scrambler-15s-removed` 条目删除，勿再引用」；第 7 条追加「此判断已被推翻，见同日 `op-operation` 条目：OP = Operation，不是 Open」。正文条目（`modules-utility.md`、`abbreviations.md`、`glossary-zh-en.md`）保持已修正状态，未改动。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] op-operation | 更正 OP 含义：OP = Operation，不是 Open

**操作类型**：用户明确「OP = Operation」。上一批把 OP 当作 Open 的别名，方向错了。

**修改**：`abbreviations.md` 通用术语行改为 `OP / Ops / 行动`，注明 **OP = Operation（行动）**、Ops 为复数/口语写法；游戏模式行恢复为 `Open / PG / Solo`，并写明 Open 通常不缩写为 OP。`raw/glossary-zh-en.md` 同步：模式词条去掉 OP=Open，另增 `OP / Ops / 行动` 词条；`index.md` 缩写摘要改为 `OP/Ops=Operations`。上一批日志按 append-only 规则保留，不改写。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] flak-abbrev | 武器简称表新增 Flak = Remote Release Flak Launcher

**操作类型**：用户要求「Remote Release Flak 需要在简称表里加 Flak 代表这个」。

**修改**：`abbreviations.md` 的「武器（Weapon）」简写表新增 `Flak` 行，指向 `Remote Release Flak Launcher`（远程释放高射炮 / 远程高射炮），并保留 2 级武器槽（固定 / 炮塔）、按住扳机松手引爆、反 Thargon 虫群与炸落小行星露头等要点；全量术语表的对应行与 `raw/glossary-zh-en.md` 词条中文列同步补 `Flak /` 别名。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] scanner-scrambler-15s-removed | 删除未复核的 T8 +15 秒/台 说法

**操作类型**：用户追问上一批中「另有 T8 约 +15 秒/台」是什么。复核后发现该说法没有可定位的测试原文，且与主流实测不一致。

**核实**：可复核的社区测试是 Kzak 在 Frontier Forums「Law & Disorder Update」帖给出的 Panther Clipper 对照：0 台 10 秒、1 台 20 秒、……、6 台 70 秒，即每台 +10 秒、无递减；同帖多位玩家（basenji、Tbear7、Screemonster）也报「约 10 秒/台」。搜索到的 Type-8 相关内容只是玩家询问「冷舰 T8 会被哪些扫描影响」，不是 15 秒/台的测量。原句很可能是把不同讨论混在一起，不能作为实测数据保留。

**修改**：`modules-utility.md` 表注与 4.5.0.0 小节、`abbreviations.md` Scanner Scrambler 行、`glossary-zh-en.md` 同词条均删除「T8 约 +15 秒/台」，只保留「每台约 +10 秒、线性叠加、6 台约 70 秒（社区实测，官方未公布倍率）」。上一批日志按 append-only 规则保留，不改写。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-17] revision-batch-1217 | 2026-12-16～17 修订批：扫描扰频器、关怀包、高射炮槽位、废热系数、G4 语义、主力舰译名、OP 别名

**操作类型**：处理 `修订建议记事本-ec7bc5a4d1410ca2.md` 2026-12-16 12:56 至 2026-12-17 02:17 的建议，并纠正上轮回答中几处错误。

**核实与修改**：
1. **Scanner Scrambler（12-16 12:56）**：EDSY 未给被动扫描耗时倍率，Frontier 4.5.0.0 更新说明只写「Increases scan times」。社区实测（Reddit r/EliteDangerous 2026-12-15/16 多帖，非官方）每台约 +10 秒、线性叠加，6 台时 NPC 扫描约 70 秒；另有冷舰配置 T8 玩家报告约 +15 秒/台（**该句无可靠出处，已在同日「scanner-scrambler-15s-removed」条目删除，勿再引用**）。`modules-utility.md`（表注 + 4.5.0.0 小节）、`abbreviations.md`（4.5.0.0 补充表）、`glossary-zh-en.md` 第 49 节均补「社区实测 / 官方未公布倍率」。
2. **关怀包 Care Package（12-17 02:17）**：据 `raw/update logs/Patch4.2.2.0.md` 官方「Powerplay Care Packages」节：未领取 30 天过期，到期在下一次维护自动开启（开启前收件箱提醒）；溢出材料按等级转 Cr：G1 2,000 / G2 4,000 / G3 8,000 / G4 16,000 / G5 32,000；非 Odyssey 玩家不再获得 Odyssey 专属材料（同样转 Cr）；补丁前获得的包自 2025-11-20 起自动开启。`powerplay.md` 等级表后新增「关怀包」说明块，`abbreviations.md` 与 `glossary-zh-en.md` 词条补全转换表。
3. **Remote Release Flak Launcher（12-16 13:22）**：上轮回答误称其为「远程武器挂架、不占固定武器槽」。据 Fandom 与 EDSY `hex.json`：它是 **2 级武器槽（Class 2 hardpoint，B 级）**，有固定（261,800 Cr）与炮塔（1,259,200 Cr）两种；按住扳机延迟引信、松手引爆；专打 Thargon Swarm，对普通舰船基本无效；也可炸落小行星表面 outcrop 刷原材料。修正 `anti-xeno.md` 反异形武器表、`abbreviations.md` 爆炸类武器表、`glossary-zh-en.md`。
4. **散热效率 = 废热系数（12-16 15:49）**：`modules-core.md` 表头及 EDSY 的 Heat Efficiency 实际是发电机产生的**废热系数**，越低越好（A 0.40 最好，E 1.00 最差），不是效率百分比。`modules-core.md` 表头改「散热效率（废热系数，越低越好）」并在表后加说明块，机制补充、`abbreviations.md` / `glossary-zh-en.md` 发电机词条同步；顺带修正守护者混合发电机中文词条（原文写「更轻、散热更优但功率略低」，实际是功率高约 32%、质量高约 17%、废热系数更高 0.50 vs 0.40）。超低排放发电装置相关表述由「提升热效率」改为「降低废热系数」。
5. **G4 语义（12-16 15:53）**：G4 = Grade 4 工程改造等级，不是 Class 4 模块尺寸；`modules-core.md` 5A 对比表注、`abbreviations.md` G1–G5 行、`glossary-zh-en.md` G1–G5 行均加醒目说明。
6. **Capital Ship 译名（12-17）**：统一由「资本舰」改为「主力舰」，旧译保留说明。改 `operations.md` 两处、`ship-operations.md`、`abbreviations.md` 与 `glossary-zh-en.md` 词条。
7. **OP 别名（12-17 01:40）**：`abbreviations.md` 模式行改为 `OP / Open / PG / Solo`，明确 OP = Open（开放模式），并注明 OP 也常指 Operations / Powerplay Operations；`Ops / 行动` 行与 `glossary-zh-en.md` 游戏基础章新增的模式词条同步消歧。（**此判断已被推翻，见同日「op-operation」条目：OP = Operation，不是 Open**。）

**未改项说明**：HGE 是信号源、掉落的 G5 制造材料不是商品，没有银河平均价（GAP 仅适用于商品）——上轮「HGE 价格无法直接给出」的答复正确，不改 wiki。Spansh 工具清单现条目已含 8 项，未写「Loot Finder」（Spansh 没有此工具），保持现状。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-16] cats-risk | 补 CATS 的封号与误操作风险（用户要求明确风险）

**操作类型**：用户指出「使用 CATS 这种脚本是有风险的，包括误操作和封号」。上一版 `cats-tool` 只写了「违反 TOS、作者不担责」，没有把**误操作**这类更常见的实际损失写清，也没有说明风险的具体触发方式。

**修改**：
1. `tools-and-resources.md` 的 CATS 小节把原来的单段「合规风险」扩为三级 **「风险（用之前必须先知道）」**：
   - **封号**：自动跳靠**模拟键鼠**驱动界面，属 Frontier 条款禁止的自动化；截至 2026 年无公开的航母自动跳封号案例，但**不能据此认为安全**（条款有效、执法频率不固定、作者不担责）；**只有 Admin 面板纯读 API 无风险**。
   - **误操作**：① 窗口焦点被弹窗 / Steam / Discord 通知抢走时，脚本仍以为在航母菜单，**对着错误界面继续按键**——可能误卖模块、误转货物、误卸载服务、plot 到错误星系；② 键位非默认会按错功能；③ `Tritium slot` 填错会操作到别的商品条目（搬掉几百吨才发现）；④ **跳错很难回头**：15 分钟倒计时里只有前约 5 分钟能取消（**T-10:00 起跳跃锁定**，取消入口为航母导航面板 `Cancel Carrier Jump`），自动化会紧接着跑下一跳，发现错时往往已过窗口；⑤ **AFK 跑长途最危险**；⑥ 第三方工具造成的损失 Frontier 客服不兜底。
   - 补一条**最低降险做法**：先跑 3–5 跳短航线验证键位与补给，长途时人在旁边、关通知，不长期无人值守。
2. `fleet-carriers.md` 小结的「风险」一条同步改写为封号 + 误操作两类。
3. `abbreviations.md`（通用表 + 全量表）、`raw/glossary-zh-en.md` 第 51 节词条均补「封号与误操作双重风险」及具体触发点。
4. `index.md` 两条摘要由「违反 TOS」改为「**有封号与误操作风险**」。

**备注**：`python audit/check_wiki.py` 0 errors。误操作部分是按 CATS「模拟键鼠 + 按 slot 序号选条目」的工作方式推出的直接后果，未夸大为「一定会卖船」；封号部分保留「无公开案例但不等于安全」的措辞。

**追加核实**：初稿把跳跃写成「启动后无法取消」，查证后是错的——**15 分钟倒计时中只有前约 5 分钟能取消，T-10:00 起锁定**（PTN Owner's Guide、Fandom Drake-Class Carrier、r/EliteDangerous 多帖一致），取消入口是航母导航面板的 `Cancel Carrier Jump`。已改 `tools-and-resources.md`、`fleet-carriers.md`（风险条 + 概述表「跳跃机制」行补取消窗口）、`abbreviations.md` 两处、`raw/glossary-zh-en.md` 第 51 节（中英双语）与本节日志。

## [2026-12-16] cats-tool | 入库航母自动驾驶工具 CATS

**操作类型**：用户要求「CATS这个软件也入库一下」。wiki 原本没有任何 CATS 条目（全页 grep 无命中），只在航母计算器里出现过 Spansh Carrier Router。

**核实**：**CATS = Carrier Administration and Traversal System**（作者 mck-9061，MIT）。直接读 GitHub README（https://github.com/mck-9061/CATS ，2026-12-16）取得一手说明，未依赖搜索摘要：
- 两块功能：**Admin**（经 Frontier 官方 API 只读拉多账号航母名称/呼号/信用点/燃料/当前位置、货舱与市场数据）与 **Traversal**（自动规划跳跃、自动跳、氚补给、到达时间估算、按实际跳跃耗时长跳校正、Discord 通知、导入 Spansh FC 路线或用 Spansh API 生成路线、检查氚量仅限个人航母）。
- 限制与前提：**仅 Windows**（Linux 走 Proton/Wine，macOS 未测试）；**PC 账号 + Odyssey**（管理面板在 Live Horizons 可用，自动跳仅 Odyssey）；**主显示器全屏**、官方支持 1920×1080；**必须默认键位**（自定义键位/手柄/HOTAS 要先备份 binds 再重置）；手动选起点后点 Run CATS 再切回游戏。
- 氚补给必须按 README 配 `Refuelling mode`（个人 First 8 / After 8、中队 Squadron）+ `Tritium slot`，否则补油不工作；个人航母建议 ≥200 t 货舱船、油箱加满 1,000 t。
- README 明确：自动跳**技术上违反 Frontier TOS**，开发者不承担账号风险；纯用管理面板读 API 无风险。

**修改**：
1. `tools-and-resources.md` 新增 **「航母自动驾驶：CATS」** 小节（功能表、使用前提踩坑点、TOS 风险、与计算器的分工），并补 **CTS** 说明——EDCodex 上的 **Carrier Traversal System (CTS)**（congenial-acorn）是 CATS 的重构分支，无 GUI、直接驱动界面、支持 Linux/Proton。
2. `fleet-carriers.md` 在「航母计算工具」后加 **「航母自动驾驶（CATS）」** 小结，说明计算器只算、CATS 才真的跳，链接到工具页锚点。
3. `abbreviations.md` 通用术语表 + 全量术语表、`raw/glossary-zh-en.md` 新增第 51 节：CATS 词条（含 Windows/Odyssey/键位限制与 TOS 说明）。
4. `index.md` 的 `[[fleet-carriers]]` 与 `[[tools-and-resources]]` 摘要补 CATS 检索词。

**备注**：`python audit/check_wiki.py` 0 errors。未把 CATS 写成「官方工具」或「不封号」——README 只说不担责，社区也无公开封号案例。

## [2026-12-16] revision-batch-1216 | 补 KT2 / 脑树 1 km / GSRP 措辞 / PPOP 四条修订

**操作类型**：`修订建议记事本-ec7bc5a4d1410ca2.md` 新增 4 条（12-15 14:49 / 15:25 / 17:58 / 23:35，均 +08:00）。其中 15:25 条引用的是一条**渲染图片**消息，记事本只存「【图片，未保存内容】」，图片在 `core/data/temp/media_image_20261215152511952_0f0f.png` 找到，内容是「炸果子」长回复，可据此定位被指的内容。

**核实与修改**：
1. **KT2**（14:49，原答「资料里没有对应内容」）：同一提问者 1 分钟后补发「Krait Mk II」，据此确认 **KT2 = Krait Mk II**（社区把 Mk II 读作 "two"，也写 Krait2），Krait Phantom 不用这个缩写。`abbreviations.md` 飞船表与全量术语表、`raw/glossary-zh-en.md` 的 Krait 行、`ships.md` 点评、`index.md` 缩写摘要均补 KT2。
2. **脑树刷取高度 500 m → ~1 km**（15:25「现在好像是需要1km」）：图片第 3 步原文为「拉高到 500 m 以上再放 Collector」。社区现行口径（r/EliteDangerous 2025-04/08 多帖、Steam 讨论）是悬停 **900–1,250 m**（也有人 700–800 m 成功），并要**船体摆平、俯仰 0°**；低于约 **600 m** 脑树不卸载、无人机容易挂树，太高则超出收集无人机作用距离（EDSY：C1C 1,000 / C1A 1,200 / C1B 1,400 / C3B 1,540 / C5B 1,820 m）。`engineering.md` 流程第 2 步重写并补来源，`index.md` 工程摘要补检索词。
3. **GSRP/SRP 措辞**（17:58「守护者相关词条的措辞需要调整」）：原词条把 SRP 写成「Shield Reinforcement Package / Guardian Shield Reinforcement，普通 SRP 增加护盾强度」，等于暗示存在人类版 SRP。实际（EDSY `isrp.json` 只有 Guardian 条目）**没有人类版 SRP**——人类侧是功能挂载 Shield Booster 与 SCB；GSRP 是**可选内部**、只有 1–5 级（1E 44 → 5D 215 MJ）、舾装归 **Hull Reinforcements** 分类（常见找不到的原因），科技经纪商**解锁一次**（Module 蓝图×1、Power Cell×17、Technology Component×20、Pattern Delta 24、Hardware Diagnostic Sensor×8）后用信用点购买。`abbreviations.md` 两处、`raw/glossary-zh-en.md`、`guardian-technology.md` 小节标题与正文、`modules-optional.md` 机制补充统一改写。
4. **PPOP**（23:35「powerplay operation」）：用户口径 PPOP = **Powerplay Operations（势力行动）**，游戏大厅原文即 `Powerplay Operations`，社区另写 PP Op；不是官方缩写。`abbreviations.md` 通用术语表与全量术语表、`raw/glossary-zh-en.md` 势力玩法章、`operations.md` 模式表后均补，并写明 Join a squad 不是第三种模式。

**备注**：`python audit/check_wiki.py` 0 errors。上一轮 AX 表一致性排查另提交为 `e311aef`。

## [2026-12-16] ax-table-consistency | 修 Hydra 波次计数，标注 NHSS 抽样表与威胁表的两处冲突

**操作类型**：AX 手册 OCR 入库后的交叉核对（图片表 vs 正文表、抽样表 vs 威胁等级表）。

**核实与修改**：
1. **Hydra 主炮逐波衰减**（`thargoid-combat-mechanics.md`，AX 手册 4 册 4 号文）：原表头写「连续 8 波命中」，但表内只有 Volley 0–7 共 8 行，其中 Volley 0 是未受伤基准，实际伤害增量只有 **7 波**；表尾「8 波总计」同步改为「7 波累计」。数值不动（755.76 / 627.12 是 7 个增量的和）。
2. **NHSS 抽样表 vs 威胁等级表**（`signal-sources.md`）：抽样表（Pleiades T3–T9，1,000+ 次 relog）与威胁表有两处对不上，原页照录未说明，容易被答成硬规则——
   - **T3**：威胁表是「2× Scout」，抽样表行标签却写「Scouts（4–7）」且 T3 列 100%。独立口径（Fandom / PvE 社区表）仍是 T3 = 2 只 Scout，故该行在 T3 列只表示「有 Scout」，不表示真有 4–7 只。
   - **T5**：威胁表是「4–8× Scout」，抽样里却有 **5% 的 12+ 虫群**（另有 14.2% 空实例）。两种解释都无法从原表确认，按原文保留并标注。
3. **`index.md`** 的 `[[mining]]` 摘要补 Rhino 投放条件（必须悬停、`Altitude too high`），避免检索层只答「30 m 投放」而漏掉「不能落地」。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-15] rhino-deploy-height-fix | 更正上一版措辞：`Altitude too high` 是硬门槛，不是警告

**操作类型**：用户指出 `rhino-deploy-height` 条目把两件互斥的事并列——「高于阈值提示 Altitude too high」与「Rhino 垂直投放落地」，读起来像「高了也能投，只是有提示」。

**更正**：
- `Altitude too high` 表示**部署项本身不可用**（HUD 状态，不是弹窗、也不能强投）；必须继续下降，进入阈值后 Deploy 才出现。投放动作只发生在压进阈值之后。
- 删除「自身推进器缓冲」——该细节无来源。实际是 Rhino 从悬停母舰**垂直自由下落**到地面；推进器抬升只发生在**回收**入舱时（INARA 日志：「the Rhino then uses its thrusters to board your ship」）。
- `mining.md`、`ship-operations.md`、`abbreviations.md`、`glossary-zh-en.md` 四处措辞统一为「部署项不可用 / HUD 显示 Altitude too high」。

**备注**：`python audit/check_wiki.py` 0 errors。上一版条目按 append-only 规则保留，不改写。

## [2026-12-15] rhino-deploy-height | 核实 Rhino 投放高度：须悬停 ≤30 m，不能落地部署

**操作类型**：回答「有没有人测试过犀牛的投放高度」，并把结论落到页面（此前 `mining.md` 只有一句「降到离地约 30 m 内投放」，未说明必须悬停）。

**核实**（多来源一致，均为社区口径，Frontier 未公布数值）：
- INARA 日志《4. The New Rhino and Surface Mining》（Skorpion61，2026-09-08）：「You cannot land on a planet and deploy it. You have to hover 30 meters or less above it.」
- ED Field Manual《Surface Mining with the Rhino》（2026-09-14）：投放靠母舰垂直落车，不用落地后的货舱滑出；「hover no more than about 30 metres」。
- 演示视频：Mile 13《The Rhino Is Here!》「only deploy when you're 30 m or less」；Dynobot《Intro To Surface Mining》在过高时提示 **Altitude too high**，压到位后才可投放；Buur Pit 实际在约 **24 m** 投放（口述「anything between 40 and 24」）。
- Reddit：组队投放时母舰悬停 20–30 m 可行；有回复明确指出「不能绕过」悬停要求。
- **没有**找到「31 m 失败 / 30 m 成功」这类精确阈值测试——30 m 是观测上限，不是被逐米测出来的常量。
- 已知问题：Frontier Issue Tracker **#87752** 记 Panther Clipper Mk II 悬停时停在 0 km、船体贴地而非约 30 m，导致 Rhino 对位投放不可靠。

**修改**：
- `mining.md` 部署条改写：**不能落地**、须悬停 ≤30 m、过高提示 `Altitude too high`、Rhino 垂直落体落地；补「约 30 m 是社区实测、无精确阈值测试」与 Panther 已知问题；回收/装卸不需悬停（母舰着陆或悬停，黄色框内 Board / 面板 4 Transfer）；来源补 INARA / EDFM / 演示视频 / issue #87752。
- `ship-operations.md` §部署与控制：原「着陆行星 → Deploy」只对 Scarab / Scorpion 成立，补 **Rhino 例外**（悬停 ≤30 m）。
- `abbreviations.md` / `glossary-zh-en.md` Rhino 词条补投放条件。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-15] ax-manual-ocr | 装 OCR 提取 AX 手册图片表，补齐 4 张统计表

**操作类型**：部署本地 OCR 流程，把 AX 手册里只以截图存在的统计表转成可核对的数字，并按页入库。

**工具**：`pip install winocr`（Windows 自带 OCR 引擎，无需外部二进制与模型下载）+ 新增 `audit/ocr_docx.py`。批量跑 32 个 docx 内 73 张图片（约 37 MPx），78 个 txt 落在 `raw/AX/_ocr/`，首行记录来源 docx 与图片名。

```
python audit/ocr_docx.py raw/AX --batch --mode table --scale 2 --out raw/AX/_ocr
```

**OCR 的两个坑（脚本已内置处理 / 已写入 `source-ax-manual`）**：
- **小数点丢失**：小字号下 `19.0%` 被读成 `190`。放大 2× 能找回小数点（94 个），但会引入幻觉列，所以数字**一律回看原图**核对。
- **表头用图标**：13 种拦截组合表的 C/B/M/H 是八角飞船图标，OCR 只得到孤立数字行，配对关系必须看图。

**入库内容（4 张表，全部逐格对图核对）**：
- `hyperdiction.md`：13 种拦截队组合完整频率表（Maligno，539 例；Cyclops×1 24.9% → Medusa×2+Hydra×1 1.3%），替换原「频率表在图片中，待 OCR」的占位提示。
- `signal-sources.md`：① 昴宿 NHSS 内容物频数表（T3–T9，样本 30/100/120/202/100/30/30；T8/T9 100% 出「Scouts + Interceptor」、T4 73% 是「Scouts + NPC」）；② 新增「遇险呼叫抽样：HR 1185」小节（Avasa Siuu / Maligno，约 800 次重登）：单只八角三点位分布（Cyclops 82/10/0、Basilisk 49/14/0、Medusa 25/13/4、Hydra 1/0/12）+ 10 种双八角组合概率（Medusa+Cyclops 2.38% 最高，Hydra+Medusa 0.00% 是样本没抽到）。
- `thargoid-combat-mechanics.md`：Hydra 主炮逐波衰减（Courier，0% vs 22.6% 腐蚀抗性，8 波 755.76 vs 627.12 伤害，反推抗性 20.51%）。
- `source-ax-manual.md`：「文本缺口」改写为「图片表格提取状态」，列出 4 张表的可读性与去向，配装截图仍不可用。

**术语同步**：`abbreviations.md` / `glossary-zh-en.md` 新增 **遇险呼叫（Distress Call）**、**腐蚀抗性（Caustic Resistance）** 两条；遇险呼叫行特别注明与「遇险信标 Distress Beacon」不是同一类信号。

**口径提示**：4 张表都是**社区抽样快照**，不是生成规则；抽样期在 Incursion/Infestation 尚存的时代，页面内已逐处加⚠️说明，不作为当前版本的概率推算依据。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-15] stale-emphasis-sweep | 修正过时的「绝对化」断言：Omnipol 地面出动、Titan 场、恶名衰减

**操作类型**：全库扫描 **关键 / ⚠️ / 唯一 / 绝对 / 永远 / 务必** 等强调性断言，核对是否与 4.5.0.0（2026-12-09）和 3312 现状矛盾。

**核实与修改**：
- **Omnipol 会进入定居点**：4.5.0.0 起高恶名度时 Omnipol 会在定居点实例出动（`security.md:91`、`odyssey.md:141` 已按此写）。仍写旧口径的 4 处已改：`security.md` 相关页面描述、`anarchy-factions.md`、`crime-and-punishment.md`、`influence-management.md`，以及 `abbreviations.md` / `glossary-zh-en.md` 的 ATR 词条；旧说法保留为「旧版」。
- **Titan 反守护者场**：`engineering.md` 仍以 ⚠️ 强调「守护者模块在 Titan 附近会被摧毁」，与 `guardian-technology.md`、`anti-xeno.md` 的 3312 现状矛盾。改为「历史提示 + 3312 现状（8 艘 Titan 已毁、墓地无场；仅 Thargoid Hunter 仍可能带场）」，`guardian-technology.md` 该节开头补「战时机制（历史）」。
- **恶名度**：`abbreviations.md` / `glossary-zh-en.md` 的 Notoriety 词条仍写「每 2 小时自动衰减」，与 4.5.0.0（记在飞船、Crime Decay / Record Cleaner）矛盾；`crime-and-punishment.md` 实务清单的「挂机 20 小时」「逐个清洗热模块」同为旧口径，均已改。
- **Thargon 低空不释放**：`abbreviations.md` / `glossary-zh-en.md` 把它写成设计机制；`anti-xeno.md` 与 `ax-known-bugs.md` 已注明是官方确认 Bug（issue 237），补注。

**未改（低置信 / 待确认口径）**：
- `modules.md:101` Mk II 型号计数「28 型号 / 34 条记录 → 29 / 35」：本地 `raw/module/_index.json` 为 29 条记录 / 18 个基础名，无法复现 34/35 口径（未发现零价重复记录），可能混入其他快照或按变体计数；数字暂不改。
- `colonization.md:53` 「先建 T3 再建 T2 大幅节省 CP」：`raw/audit20260723/colonization-planning-audit.md` 判定原则 CONFIRMED、具体数值 UNVERIFIABLE；保留原则，未改。

**备注**：`python audit/check_wiki.py` 0 errors。

## [2026-12-15] rare-goods-instance-reset | 补稀有商品补货机制，更正「relog 刷定居点/数据端口」

**操作类型**：处理修订记事本两条新建议（2026-12-14 19:53「稀有商品刷新相关信息缺失」、2026-12-14 20:58「relog 能刷的只有任务 Impact Site 卫星」）。

**核实**：
- 稀有商品（Fandom《List of Rare Commodities》+ Frontier Forums《Rare Commodities Refresh》《For rare commodities, how often do stations get restocked?》+ Akiyama Rare Commodity Info）：库存**按指挥官单独计算**，每 **10 分钟**补一批直到该商品**配给上限**；Boom 上浮（常见约 +50%），War / Bust / Lockdown 等下降或停售；售价随距离上升、**200 ly 达峰**。Fandom 分配表列 Soontill Relics 上限 **80 t**。
- Odyssey 实例重置（Frontier Forums《Resetting Instances》2026-04、《Manufacturing Instructions》2022-12 / 2025-04、《data ports at impact sites no longer reset after changing instances》2022-08）：在定居点内 relog 会清空当前实例（2021 年起反刷），要**超巡离开再降回**才重生；只有**任务目标** Impact Site 可在 relog 后重生（且不能拾取任务物品）；非任务 POI 是限时实例。

**修改**：
- `wiki/rare-commodities.md`：新增「补货与配给（现行机制）」节；Powerplay 节把「Boom 单次 400–600 t」改注为与 Fandom 80 t 配给不符、以游戏内当时库存为准。
- `wiki/odyssey-materials.md`：规则摘要与获取路线（定居点储物柜 / 数据端口 / Impact Site）改为「实例重置 ≠ relog」，任务奖励仍列最稳来源；来源补 Frontier Forums。
- `wiki/abbreviations.md`：「重登录」词条补定居点例外；新增 §50（稀有商品配给量 / 稀有商品补货 / 实例重置）。
- `raw/glossary-zh-en.md`：同步新增 §50 三条术语。
- `wiki/index.md`：`rare-commodities`、`odyssey-materials` 摘要同步。

**备注**：`python audit/check_wiki.py` 0 errors。历史日志条目不改写。

## [2026-12-14] rhino-reverse | 更正「能装 SLF 机库不代表能装 Rhino 机库」

**操作类型**：用户指出 wiki 的反向断言错误。原口径（2026-12-04 `rhino-slfcable` 引入）写「反过来，能装 SLF 机库不等于能装 Rhino 机库：只有 Frontier 列出的兼容舰与槽位等级可以」，并在 `ship-operations.md` 同一句里同时写了「EDSY 的 Large PVH 与 Vessel Hangar 的 reserved 船表完全一致、印证此限制」，自相矛盾。

**核实**：逐项比对 `raw/module/ipvh.json` 与 `raw/module/ifh.json` 的全部 Hangar 变体——`Large Planetary Vehicle Hangar`（C2/C4/C6）与 `Vessel Hangar`（C5/C6/C7）的 `reserved` 船表**完全相同**，均为 14 个船 ID（6/10/14/18/27/34/35/36/38/47/52/61/62/63）；`Mk II Large PVH` 与 `Mk II Vessel Hangar` 也同为 4 个（18/38/47/63）。因此**反向成立：能装 Vessel Hangar 的船也能装 Large PVH**。真实差异只是槽位等级（C5–C7 vs C2/C4/C6），槽位不足时二者不能同时装。

**修改**：`wiki/abbreviations.md`（速查节与全表中英释义）、`raw/glossary-zh-en.md`、`wiki/mining.md`、`wiki/ship-operations.md` 共 5 处改为反向成立的口径，并注明槽位差异。历史日志条目（2026-12-04/05）按「日志不改写」规则保留，本条为更正记录。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] ax-manual-ingest | 入库 AX 手册：4 分册 37 文件，建 5 页并修订 8 页

**操作类型**：用户提供 `raw/AX/`（AX 手册，4 分册 37 个 docx/xlsx），确认执行 Ingest。

**步骤与结果**：
1. **归档**：先提交 `raw/AX/` 原始文件（b154788），未改源文件。
2. **提取**：用 python-docx / openpyxl 提取纯文本到临时目录，共 37 文件约 2.5 万词；部分 docx 主体为截图，已标注不可核实。无 OCR 工具，图片内表格未提取。
3. **分析**：三个只读子代理分头核对「装配+战斗」「Thargoid 机制」「AXI 测试数据」，各出 A/B/C 清单。
4. **新建 5 页**：`source-ax-manual.md`（摘要与版本警示）、`thargoid-combat-mechanics.md`（心脏/护盾/虫群/特殊攻击机制 + AXI 数值 + 高斯弹药）、`hyperdiction.md`（标记触发 20% + 13 组合统计）、`ax-known-bugs.md`（仍待处理 bug + 历史状态）、`ax-advanced-tactics.md`（Wing/复数/大型船/无盾/阻滞/避坑）。
5. **修订 8 页**：`signal-sources.md`（NHSS 威胁→内容物表、更多静态 POI、Meta-Alloys）、`ship-operations.md`（Hyperdiction 现行口径，删「泰坦周边/始终敌对」旧说）、`anti-xeno.md`（护盾衰减精确值、Hydra 13 发注记、虫群规模、地面站 Bug 提示、新页交叉链接）、`conflict-zones.md`（AXCZ 战争券与飞碟变种、旧 Incursion 警示）、`modules-optional.md`（MRP 余率 93.6%、清洗无人机强度）、`guardian-technology.md`（GHRP/GSRP 实战定位 + 75% 上限提醒）、`raw/glossary-zh-en.md` 与 `wiki/abbreviations.md`（Hyperdiction / Scout 释义更新）。
6. **索引**：`index.md` 补 5 条新页摘要。

**版本口径把关**：手册中「AXCZ 出现时进入 Incursion 状态」「Merope 100 ly」「飞碟经验等同 Elite NPC」「两套冲突赏金」一律标过时或只作历史注记；现行以 wiki 加州星云 AXCZ、昴宿 175 ly、[[conflict-zones]] 债券表为准。所有 AXI 数据标「社区实测非官方」，并补 Patch 4.3.0.1 每类伤害 75% 上限与 4.5.0.0 KWS/IF 移除的说明。

**缺口**：NHSS 频数表、13 种拦截组合频率表、Distress Call 频率表、腐蚀抗性对比表、配装截图均在图片中，当前未入库；已在摘要页登记。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] pending-revisions | 补修两条遗留修订：守护者科技组件中文名与 High Yield 消歧义

**操作类型**：用户复查修订记事本状态后要求「修一下没有修的」。两份记事本共 13 条，11 条已有处理记录，剩两条只有修订建议、无对应日志。

**核实与修改**：
1. **「守护者科技组件」缺失对应中文**（`修订建议记事本-7d73dad5223c15cc.md`，2026-12-11 01:34）：`guardian-technology.md`、`materials.md`、`engineering.md` 正文只用英文 Guardian Technology Component，术语表只有上位词「守护者材料」，无独立中文条。`raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 的守护者节新增「守护者科技组件 / Guardian Technology Component」——Standard 级制造材料、守护者建筑可破坏面板产出、科技经纪人解锁用、未绝版；三页首次出现处补「（守护者科技组件）」中文标注；`index.md` materials 摘要补中文检索词。
2. **high yield「内容缺失」**（`修订建议记事本-ec7bc5a4d1410ca2.md`，2026-12-11 01:29）：原答复把 high yield 解释为震波装药发射器弹头，但术语表无该词、易被当成星系或 HGE 检索词。两个术语表在「震波装药发射器」后新增「高威力装药 / High Yield」消歧义条：① 震波装药 high-yield warhead；② 武器实验效果 High Yield Shell（高爆弹）；③ Merc 模块 High-Yield Enzyme Missile Rack；并明确**不是星系名、不是 HGE 检索词**。`engineering-experimental.md` 的 High Yield Shell 详解段末补同一口径注记，指向 [[abbreviations]]、[[mining]]。

**结果**：修订记事本 13 条现已全部有对应处理（含 1 条核实后判定「资料库本就正确、无需改」）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] boardflip-autoloader | 修任务板切模式刷新与 Auto Loader 补弹间隔

**操作类型**：承接本轮「类似错误」排查留下的两条高优先级候选，用户确认「修」。

**核实与修改**：
1. **任务板刷新**（`factions.md` 通用提示）：原文「任务面板约每10分钟刷新（:10, :20, :30...），Open↔Solo 切换可强制刷新」。NEWP《Missions》（2026-11）与 Frontier Forums 多帖确认：现在任务板约每 10 分钟**部分替换**（不整板全刷），起始分钟每天会变，不一定卡在 :10/:20/:30；**切 Open↔Solo 强制刷新（board flipping）已失效**，唯一例外是海军晋升任务每次开板都会变。已改为现行口径，并把旧机制标注「已过时，不再有效」。
2. **Auto Loader**（`engineering-experimental.md` 表与详解两处）：原文「约每 2 个射击间隔补 1 发」。Frontier Forums taleden《[Research] Auto Loader Mechanics》（2022）实测 AutoLoadInterval ≈ 射击间隔 ×1.5（加农炮）/ ×1.6（多管机炮），且随武器类型变化；Fandom 只说「补弹速度几乎跟上射速」，没有「每 2 个」固定值。已改为实测近似值，旧说法按过时规则保留标注、不删。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] station-services-uc-vista | 按官方 3.3 修寰宇制图/Vista/船员休息室启用条件

**操作类型**：用户反问机器人答复「寰宇制图：T2 需强链，T3 始终激活；Vista、船员休息室在 T2/T3 均始终激活」——「我记得寰宇制图是需要特定设施吧」。该答复出自 `facilities.md` 表 B，经官方 Update 3.3 核对：UC 部分基本对（但条件写窄了），**Vista 部分错**（T2 并非始终激活）。

**核实**：官方 https://elitedangerous.com/en-US/news/updates/4-1-2-102 的 Station Services 完整列表——
- **寰宇制图**：Tier 3 Port、Scientific Outpost、Research Bio Settlement 始终激活；Tier 1/2 Port 需 ① 与 Satellite / Comms / Relay Installation 强链，**或** ② 星系内有 Scientific Installation / Exploration Hub（**不需强链**）。
- **Vista 基因学**：Tier 3 Port 始终激活；Tier 1 Planet Port / Tier 2 Port 需 ① 与 Satellite / Comms / Relay 强链，**或** ② 星系内有 Medical Installation / Scientific Hub（不需强链）。
- **船员休息室**：T2/T3 Port、Criminal/Civilian Outpost、T1 Civilian Planet Port 始终激活；其他 T1 Port 需星系内有 Bar Installation。

**修改**：`facilities.md` 表 B 重写 T2 港口、T1 行星港口与前哨站三列；原表把 T2/T1 行星港口的 Vista 写成「始终激活」是错的，改为二选一条件；UC 原写「与科学设施/探索枢纽强链」不准确（官方只要Built in system，不需强链），改为分列两种条件；T1 平民行星港口船员休息室由「需酒吧」改「始终激活」；科研聚居地补英文 Research Bio Settlement。表后新增三段「寰宇制图到底要不要特定设施 / Vista 条件 / 船员休息室」检索摘要，直接给出「T3 不需要、T1/T2 需要」的口径。

**修改**：`index.md` 的 `[[facilities]]` 摘要补「寰宇制图/Vista 是否需要特定设施」检索词。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] station-stat-bonuses | 修殖民属性加成过时值，补港口类型差异与检索词

**操作类型**：用户问「不同空间站的属性加成有么，bot 找不到」。查证发现两层问题：内容层有一张**整列过时**的表，检索层 `index.md` 没有对应关键词。

**核实**：官方 `raw/update logs/Patch4.2.2.0.md` §Colonisation 明确 2025-11-11 重平衡并**追溯适用**——初始主港口 Development **+20%** / Security **+40%** / Standard of Living **+40%** / Tech **+20%** / Wealth **+40%**；后续设施 Development **−60%** / Security **−20%** / Standard of Living **−52%** / Tech **−66%** / Wealth **−70%**。而 `colonization.md` 旧表写的是主港口发展 +40%、后续 −10%/−10%/−20%/−25%/−25%，是 4.2.2.0 前的 beta 值（`glossary-zh-en.md` 与 `abbreviations.md` 只改对了安全值 −20%，其余仍停在旧值）。关于**不同主港口类型**：Steam 社区帖《Colonization: Primary Port Choices & Costs》（spam，2025-02 开服首日样本）称前哨站变体（Commercial/Industrial/Criminal/Civilian/Scientific/Military）各给不同加成、星港不专精但 Orbis/Ocellus 强于 Coriolis；原作者与跟帖都说明数值因星系而异、样本不准，不能当固定值。

**修改**：
1. `colonization.md` 章节标题改为「星系统计数据与空间站属性加成（主港口 / 后续设施）」（无入站锚点依赖，已查）。
2. 表改为 4.2.2.0 官方现行值，并保留一栏「旧值（已过时，4.2.2.0 前 beta）」供机器人回答「旧攻略是 X，现行是 Y」；注明这是星系级「主港口 vs 后续设施」加成、幸福度不在表内。
3. 六项属性表后新增「不同主港口类型的属性加成差异（社区观察，无固定值）」：前哨站变体专精、星港不专精但 Orbis/Ocellus 更强、社区具体数值仅作参考不可引用、稳定差异在成本/停机坪/人口/CP 链，并交叉链接 [[facilities]]、[[population]]、[[strong-weak-links]]。
4. `index.md` 的 `[[colonization]]` 摘要补「星系统计数据 / 空间站属性加成 / V 形标记 / 4.2.2.0 现行值与旧 beta 值 / 不同主港口类型属性差异」检索词，解决 bot 定位不到的问题。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] auto-scan-wording | 澄清「自动扫描」的准确含义

**操作类型**：用户依次指出「锁定后居中不太算自动」「需要锁定怎么是无需按键」——上一条 `revision-batch` 把 Fandom 的 "Your ship will scan it automatically" 写成「自动扫描属实、无需按键」，两处措辞都不准。

**核实**：Fandom《Encoded Materials》原话前提是 "Target any ship ... and centre it in your field of view"，然后才是 "Your ship will scan it automatically"。准确说法是：**锁定和对准需要玩家操作（按键）**，而**扫描动作本身在锁定后自动完成、不需要额外的扫描按键或扫描模块**。广角传感器工程只扩大扫描角度、减轻对准负担，不会自动扫描周围所有 NPC；「每 3–5 个 NPC 掉一次」也无权威来源。

**修改**：`engineering.md` 被动获取句改为「**被动基础扫描**：……锁定与对准需要玩家操作，但扫描动作本身不需要额外的扫描按键或扫描模块」，并明确「不是装上广角传感器飞过去就自动扫全部 NPC」；保留掉率随机的说明。上一批 Mbooni 许可与 REP/INF 两项不受影响。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] revision-batch | 处理三条新修订：自动扫描 / Mbooni 许可 / REP vs INF

**操作类型**：`修订建议记事本-ec7bc5a4d1410ca2.md` 新增三条（12-13 13:51 / 14:43 / 16:21）。

**核实与修改**：
1. **自动扫描**（13:51「需要检查这个自动扫描是否属实」）：Fandom《Encoded Materials》明确「Target any ship (either in Supercruise or sub-light) and centre it in your field of view. Your ship will scan it automatically, and sometimes you will receive data」——**自动扫描属实，不需要按键或额外模块**；广角传感器只是扩大可扫描角度（G5 +200% 扫描角、-20% 距离/+50% 功耗），不改变掉落。但「每 3–5 个 NPC 掉一次」无权威来源，掉落随机且随目标类型（运输/战斗/军舰）而异。`engineering.md` 改为先确认自动属实、再说明广角作用与掉率随机，快速刷数据仍优先 Jameson 坠机点/尾流扫描。
2. **Mbooni 许可**（14:43「需要查证以及修改」）：wiki `permits.md` 原只写「LHS 1163 Hunziker Terminal；或参与 Salvation 行动」，漏了**与 Azimuth Biotech（原 Taurus）达到 Allied**这个前置。AXI Wiki / Fandom Mbooni 页要求 Allied 后从 LHS 1163 的 **Glorious Prospect 巨舰**接许可任务，Fandom Permits/Independent 与社区列表则指向同星系的 **Hunziker Terminal**；Salvation 行动是早期历史途径。已补全 Allied 前置与两处地点说明，并指向 [[guardian-technology]]（三种 Modified 武器都要此许可）。
3. **REP vs INF**（16:21「需要补充」）：`factions.md` 原有声望/影响力两节，但没有明确「刷派系声望看 REP、不是 INF」。补一段：REP 属指挥官个人、决定任务/奖励与同盟许可；INF 属派系在某星系的权势、用于 BGS 操控；任务结算选 REP++ 涨个人声望、INF++ 涨该派系该星系影响力，并交叉链接 [[permits]]、[[influence-management]]、[[bgs-manipulation]]。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-14] database-links | 新增「数据库链接」小节，区分工具仓库

**操作类型**：`修订建议记事本-7d73dad5223c15cc.md` 新增 12-13 13:38 条目——用户问「数据库的链接」，机器人答成 Elite Dangerous Filter 的 GitHub 仓库链接，评注「问的是数据库的链接」。

**核实**：`tools-and-resources.md` 中 EDFilter 的 GitHub 链接在第 54 行（本库维护者开发的筛选工具源码仓库），检索时被当成「资料库说明里的链接」返回；而真正的数据库链接散在第 305–311 行的「常用网页与参考站点」表（EDSM / Inara / Spansh / EDAstro / Canonn 等）与 EliteBGS、EDCD FDevIDs 条目，没有以「数据库链接」为名的集中入口，检索难以命中。

**修改**：`tools-and-resources.md` 在「常用网页与参考站点」前新增「数据库链接（问「数据库链接」时看这里）」表——EDSM / Inara / Spansh / EDAstro / Canonn / EliteBGS / EDCD FDevIDs 的网址与用途，并明确 EDFilter GitHub 是工具源码仓库、不是数据库；`index.md` 的 tools-and-resources 摘要补「数据库链接……与工具 GitHub 仓库区分」检索词。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] coalsack-carrier-wording | 澄清煤袋「需航母」不是进入门槛

**操作类型**：用户问「需航母是什么意思」。原 `signal-sources.md` 煤袋行写「附近无站，需航母」，「需」字易被检索层答成硬门槛。

**核实**：AXI Wiki《Finding Thargoids》原话为 "No station in-system or nearby, but contains high spawn density of higher-threat NHSSes if you have a Fleet Carrier to operate out of"，并且 "and also has material traders within approximately ~30 LY's"。即附近没有空间站，航母是**便利的前进基地**（维修、补给弹药与 limpet、重整装备、存货），不是进入限制；普通船也能去，只是补给不便。

**修改**：煤袋行改为「附近星系内/邻近没有空间站，实际做法是把舰队航母开过去当前进基地……这不是进入门槛，普通船也能去，只是补给不便；材料商人在约 30 ly 内」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] axcz-current-status | 修 AXCZ 现行区域，移除 Incursion 旧说法

**操作类型**：用户接着 NHSS 问「axcz 呢」。核查发现全库两处 AXCZ 刷新口径仍是战时旧说法。

**核实**：`signal-sources.md:84` 与 `conflict-zones.md:154` 均写「仅出现在 Incursion（入侵）状态星系」，但 `abbreviations.md:517` 与 `system-states.md:163` 已明确入侵是**从未实装 / 已弃用**的状态；第二次八角战争 3310-12 结束后战争状态与 Maelstrom 均已消失。AXI Wiki《Finding Thargoids》（2025-02）与 NEWP AX Combat（2026-11）一致：**当前唯一已知有 AXCZ 的区域是加州星云**（HIP 18390 周围约 100 ly），并列出可用星系与具体波次位置：BA-A e6 天体 4 附近 1 High + 1 Medium（Medium 约 450 km 高度）、HR-W d1-28 天体 3 附近（约 260 ls）2 High + 1 Medium（另一侧约 1.38 Mm 的第二个 High 无场景不刷怪）、JH-V c2-12 天体 6 附近（约 45 ls）1 Medium。

**修改**：`signal-sources.md` AXCZ 行改为「加州星云，旧 Incursion 说法已过时」；`conflict-zones.md` AX 冲突区节重写——加 3312 现状横幅、三个可用星系表（含不可用 High 的提示）、保留连续波次与 [[anti-xeno]] 链接并补 [[signal-sources]]；`anti-xeno.md` 在 NHSS 找点提示后加 AXCZ 找点提示。旧版 Incursion 说法作为「已过时」保留在横幅中，不删除。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] nhss-spawn-regions | 补 NHSS 固定刷新星系/区域与静态信号源区分

**操作类型**：用户指出「nhss 我记得有一些星系会固定有」。

**核实**：原 `signal-sources.md` 只写 USS 按人口/交通随机刷新，把 NHSS 列为普通 USS 子类，没写其**区域性固定刷新点**。Fandom《Non-Human Signal Source》：NHSS 主要集中在 Pleiades / Witch Head / Coalsack，其次 California，以及有 Thargoid Surface Sites 或历史八角事件的星系（如 Deciat）；AXI Wiki《Finding Thargoids》《NHSS》：Merope 约 175 ly、Coalsack 约 60 ly、Witch Head 约 75 ly、California 约 100 ly，**Asterope 始终有大量 NHSS**，Sterope II 适合 Hydra，The Zoo 因殖民几乎无 NHSS（旧攻略过时）；单个 NHSS 动态存在约 30 分钟，不是永久坐标。AXI《Static Signal Sources》：HR 1185 永久遇险呼叫、Deciat / Gree 受损巨舰是真正静态 POI，可反复刷拦截机、重登刷新——与 NHSS 不同。带 Salvage 图标的 NHSS 是保证单体拦截机实例。

**修改**：`signal-sources.md`「刷新规则」后新增「NHSS 的刷新区域」表（四个星云范围与推荐星系、Deciat、The Zoo 过时说明），并明确「稳定高概率刷新点 ≠ 永久坐标」以及静态遇险呼叫/巨舰的区别；`anti-xeno.md` 战斗循环 Phase 1 前加「去哪找 NHSS」提示，链接 [[signal-sources]]。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] modified-guardian-weapons | 修「预改造守护者武器」获取描述不准确

**操作类型**：`修订建议记事本-ec7bc5a4d1410ca2.md` 新增 12-13 13:20 条目，机器人回答「预改造守护者武器在有 Guardian 类型科技经纪商的空间站获取……其中 Modified Shard Cannon 需要 Mbooni 许可」被评「这个描述不太准确」。

**核实**：机器人照抄 `guardian-technology.md:52`，但该行本身有两处不准。Fandom《Technology Broker》《Guardian Shard Cannon》、INARA 科技经纪商表与 AXI Wiki 一致：**三种 Modified 武器（Gauss / Plasma / Shard，各 C1/C2）只在 Mbooni 的 Prospect's Deep（Mbooni 3 a）那一个 Guardian 经纪人处出售，全部需要 Mbooni 许可**（与 Azimuth Biotech Allied 后在 LHS 1163 的 Glorious Prospect 接许可任务）；不是任意有 Guardian 经纪人的空间站都能换。普通 Guardian 模块/武器才是永久解锁、可 Cr 续买；Modified 按次兑换、每次只给一件。wiki 的 `permits.md:67` 本已写对（Mbooni 提供三种），但 `guardian-technology.md:52` 写成「只有 Shard Cannon 需要许可」。

**修改**：`guardian-technology.md` 第 10 行加例外提示、第 52 行改为「唯一出售点 Mbooni Prospect's Deep + 三种全部需许可 + 按次兑换 + 非任意 Guardian 经纪人」并列出 Fandom/INARA/AXI 来源；`anti-xeno.md` 两种 Modified 武器行补 Mbooni 许可（含 Plasma Charger）；两个术语文件的 MGPC / MGSC / Modified Gauss Cannon 词条同步（中文与英文列）。按次兑换、C1/C2 范围、社区评价等原有口径不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] remove-typo-notes | 笔误直接纠正，不留「笔误」说明

**操作类型**：用户指出「不要写笔误了，笔误就纠正」「type6 一直都是中型」。

**修改**：Type-6 停机坪三处（`trade-optimization.md:19`、`ships.md:37,70`）只保留「中型停机坪」正确值，删去本轮加的「本库笔误 / 旧资料误写」说明；`engineering.md` 删去「旧词条曾写所有类型合计 75%，系误写」注；`materials.md` 删去「Corrosive Mechanisms 曾被误列」注（事实已在 `corrosive-mechanisms-revert` 条目记录）。全库其余 `笔误 / 误列` 均为**外部来源**（EDSY `iss_lrd` +1、Fandom 物种型数）或 `log.md` 历史条目与社区原文存档，不属本轮添加，保留。注意：本次删除的是「我们自己写错」的说明，与「过时信息保留并标注」原则不冲突——后者针对游戏机制的旧口径。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] corrosive-mechanisms-revert | 更正 Corrosive Mechanisms 墓地可得性

**操作类型**：用户指出「Corrosive Mechanisms 我怎么记得泰坦尸体有」——撤回上一条 `materials-economy-audit` 中依据 `alien-sites.md:120,132` 把它列为「墓地不产出 / 绝版」的修改。

**核实**：用户记忆正确，旧 wiki 依据本身是错的。Fandom《Thargoid Titan》墓地材料节明确「**G3 Corrosive Mechanisms come from destroying the Caustic Generators**」，且「The caustic clouds at old Titan graveyards have dissipated」——腐蚀云散去不等于发生器消失；INARA 组件页来源同列 **Thargoid Caustic Generator** 与 **Thargoid Titan debris field**，并把 Corrosive Mechanisms 列在 Titan debris field 掉落表；XSF《Scavenging at Titan Graveyards》把它与 Caustic Shard 并列为「found only at graveyards and (formerly) in the caustic cloud of live Titans」，是 Caustic Sink 弹药主要来源；Frontier 论坛墓地拾荒清单一致。同理 Caustic Shard / Crystal 在墓地仍可拾取（掉率下降）。真正只出自活体 Titan 的是 Hardened Surface Fragments / Phasing Membrane Residue / Heat Exposure Specimen 三种表面磨料。

**修改**：`alien-sites.md` 材料清单恢复 Caustic Shard / Crystal / Corrosive Mechanisms，明确墓地 Caustic Generator 仍产出；「墓地不产出」只保留给三种表面磨料；收集表把 Caustic 类拆成两行（漂浮拾取 / 打发生器）；方法说明改为「旧攻略中必须潜入活体 Maelstrom 云那套才不适用」。`materials.md` 主表去掉错误 † 绝版注、绝版表移除 Corrosive Mechanisms 并留「曾被误列，已更正」说明，Caustic Crystal / Shard 的绝版表行与主表行都补「墓地仍可拾取但稀少」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] materials-economy-audit | 处理材料/经济审计组 7 条发现

**操作类型**：材料/经济审计组回报后逐条核实修改；过时说法保留并标注。

**核实与修改**：
- `trade-optimization.md:19`、`ships.md:37` Type-6 Transporter 停机坪由「小型」改**中型**（`raw/ship/_by_class.json` class=2、`ships.md:261` 属性表、官方商店页 MED 三证一致），旧写法标为误写保留。
- `economy-types.md:54` 地球化「主要商品：土地改良系统」写反——Land Enrichment Systems 由 **High Tech 生产、Terraforming / Agricultural 消费**（`raw/commodities/_index.json`、`commodities.md:369`）；改为氢燃料/生物废料，土地改良系统移入消耗，并把旧说法标「已过时」。
- `materials.md` 绝版表补 **Corrosive Mechanisms**（`alien-sites.md:120,132` 明确墓地不产出），主表来源列加 † 绝版注；「每类总上限 1000」的处置改为「Encoded/Data 上限 500，Raw/Manufactured 总量 1000 之说待核实」，不再笼统判为 2.4 旧说。
- `commodities.md` 三处硬错字：Osmium 中文「钱」→**锇**；Painite 化学式 `CaZrAl₉O₉` → `CaZrAl₉O₁₅`；Mollusc Fluid 中文误抄「脑组织样本」→**流体样本**。全库复查这三处无残留。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] outdated-notes | 补高概率旧说法的「已过时」标记

**操作类型**：延续「过时信息保留」原则，把更广泛的 BGS / 犯罪旧说法也补成可被检索到的「旧说法已过时」。

**核实与修改**：`crime-and-punishment.md` 现行六档犯罪补「旧版为五档，4.5.0.0 起六档，旧说法已过时」；`conflict-management.md` 战争与选举持续 4–7 天两处补「旧说法 3–5 天已过时」，内战条件补「同政府类型旧说法已过时」，选举胜负特点补「无资产损失旧说法已过时」。均为保留正确值 + 就地加旧口径注，不删除正文。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] audit-round2 | 处理探索/模块审计组发现 + 过时信息保留原则

**操作类型**：用户要求「过时信息也不要完全移除，至少在被询问时可以说是已经过时」。探索/剧情组与模块/工程组审计回报后，按此原则批量处理。

**核实**：
- 探索/剧情组 5 条：`lore.md:267/312` 写 HIP 22460「永久占领」（实际 3311-01-16 AXI/XSF 已清除）；`alien-sites.md:119` 墓地材料清单含 Caustic Shard 与同页 `:132`「墓地不再产出」矛盾；`odyssey.md:125` 把战时 Spire/Matrix 巡逻写成现状；`odyssey.md:141` ATR 旧称 +「地面屠杀安全」过时结论，且与本页 `:102/:137` Omnipol 会在定居点出动矛盾；`galaxy.md:191` HIP 22460 未标光复。
- 模块/工程组：`modules.md` 类型索引 iex=2/uex=5/hm=3 与 raw JSON（3/7/6）及同页合计冲突；三个分类页表头称 3/7/6 个变体但数值表缺 Emissions Sink Stabiliser / Manifest Scan Neutraliser / Scanner Scrambler / 3 条 FSD Destabiliser，检索取不到新模块 stock 数值；`modules-utility.md:16,118` KWS 描述未标移除；`engineering-blueprints.md` 6 处「适用」列 KWS 未标已移除；Cargo Rack 18 vs 17（Cap:4 隐藏未发售）。
- 旧 BGS 数值 4.2× / 每日 3.2% 在正文页已被替换但无「已过时」标记，被问到时无法回答「这是旧说法」。

**修改**：
- 过时信息一律**保留并标注**而非删除：HIP 22460 写「一度被占领，'永久'是旧说法、3311-01-16 光复」；Caustic Shard 标「旧版战时清单，非墓地稳定产出」；Spire 标「战时巡逻、3310 后休眠」；ATR/Omnipol 段保留旧说法并标「已过时」，同时纠正 Omnipol 会在定居点出动；BGS 4.2× / 3.2% 标「早期社区口径已过时」；抗性上限旧误写「所有类型合计」保留为「误写、已过时」。
- 数值表按 raw EDSY 快照补齐：iex→3、uex→7、hm→6；`modules-optional.md` iex 表补 Emissions Sink Stabiliser 行、Cargo Rack 改 17 并给 Cap:4 加隐藏变体注；`modules-utility.md` uex 表补 Manifest Scan Neutraliser / Scanner Scrambler 两行；`modules-weapons.md` hm 表补 3 条 FSD Destabiliser；KWS 相关描述与 6 处蓝图「适用」加「4.5.0.0 已移除，历史 EDSY 数据」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] resistance-cap-wording | 修术语表「抗性硬上限」中英矛盾

**操作类型**：继续纠错。BGS 公式残留复查时顺带发现术语表自相矛盾。

**核实**：`raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 各有两条重复的「抗性硬上限 / Resistance Cap」词条；其中一条中文写「最大值锁定为 75%（所有类型合计）」，同一行英文却写 "hard-capped at 75% per damage type (thermal/kinetic/explosive/caustic capped separately, **not as a combined total**)"，中英直接冲突；另一条中文只有笼统 75%。`raw/update logs/Patch4.3.0.1.md` 官方原文为 "Engineering resistance capped at 75%"（未展开是否合计）。按 Damage Resistance 的游戏机制与词条英文的明确限定，统一为**每种伤害类型分别封顶 75%、不是合计**。

**修改**：两个术语文件的两条中文释义统一改为「每种伤害类型分别硬上限 75%（热能/动能/爆炸/腐蚀各自计算，不是合计）」，笼统的英文行补上同样的 per-damage-type 限定；`engineering.md` 4.3.0.1 提示同步补「每种伤害类型分别封顶、不是把抗性加起来」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-13] security-if-atr-residual | 修正治安页星际代理人 / ATR 现在时残留

**操作类型**：继续纠错；在 KWS 残留清理后扫 `Interstellar Factors|Anonymous Access|ATR`，发现 `security.md` 整页无版本标记、仍把已移除机制当现行讲，比 KWS 更易被检索答错。

**核实**：4.5.0.0 移除星际代理人与 Anonymous Access，罚款/赏金可在任意 Administrative Contact 处理（Tier 4/5 与船体恶名度需 Record Cleaner）；常规太空执法 ATR 改名 Omnipol，ATR 仅指 Pilots' Federation 对 PFB 的响应；恶名度记在飞船上、可用中队 Crime Decay 或 Record Cleaner 清除，不再是「每 2 小时 -1」自然衰减。另 `security.md` 安全值表写后续设施 **-10%**，与术语表及 4.2.2.0 重平衡口径 **-20%** 冲突（raw/ED-BGS指南.md 旧值已过时）。`colonization.md` 仍有「如何让星际代理人出现在我的空间站」问答。

**修改**：`security.md` 概述加 4.5.0.0 现行修正横幅，逐处把低治安特点、安全值影响、罚款支付、恶名度 / ATR 段、BGS 策略、殖民考量中的星际代理人/ATR/自然衰减改为「已移除 / 旧版存档」并补现行替代方式；安全值表后续设施改 -20%；ATR 节标题补「/ 现行 Omnipol」。`colonization.md` 安全值影响与问答同步标注已移除。两个术语文件同步改「安全值」「ATR」词条；`abbreviations.md` 速查表 ATR 补改名说明；`index.md` 两条摘要标明现行/存档分界。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] kws-residual-cleanup | 清理正文页 KWS / 星际代理人现在时残留

**操作类型**：用户要求「继续纠错」。全库检索 `Kill Warrant Scanner|KWS` 共 77 处，逐处判断后清理未标注版本、仍在教玩家用已移除模块的条目。

**核实**：4.5.0.0 已移除 KWS 与 Interstellar Factors，被动扫描即显示 UCB 与赏金总额、击毁即发放，赏金可在任意 Administrative Contact 上交、无签发地加成。原 `trade-optimization.md` 无任何版本标记，「跟隨警察」第 4 步、装备表与赏金兑现段仍写「用 KWS 扫描让赏金翻倍」「在 IF 以 25% 手续费异地兑现」——是最容易被检索答错的页面；`bgs-manipulation.md` 战斗桶策略、`engineering.md` Utility 推荐表与资料索引行同样把 KWS 当现行模块。已标注版本的 `modules*.md`、`bounty-hunting.md`、`ship-operations.md`、`upcoming.md`、`version-history.md`、`index.md`、`anarchy-factions.md` 与 `abbreviations.md:69` 不动；`source-*.md` 为原始资料摘要、保留原文。`crime-and-punishment.md` 虽有整节旧版存档横幅，仍在三处 KWS 行就地补「已移除/旧版」以免被单独检索引用。

**修改**：`trade-optimization.md` 加 4.5.0.0 现行修正提示并就地改写三步（删除 KWS 扫描、装备表 KWS 划掉、兑现改任意 Administrative Contact + IF 已移除）；`bgs-manipulation.md` 战斗桶策略改为现行口径 + 旧版 BGS 上交地点影响存档；`engineering.md` 两处 KWS 标注已移除；`crime-and-punishment.md` 三处补旧版标记；两个术语文件的「赏金扫描仪」「武器槽」词条同步补移除说明。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] cg-tier-exponential | 修正 5 档 CG 为逐档翻倍（非均匀）

**操作类型**：用户指出「我记得 5 档的难度不是均匀的」。

**核实**：Frontier 论坛《Regarding CG Tiers》玩家总结传统 5 档 CG「Tier 1→2 是 X，2→3 是 2X，以此类推」=逐档翻倍；另一帖明确「Relatively evenly-spaced when they're fairly confident about the participation levels; exponentially spaced for the more novel ones」。Colonia Bridge 三期（Alcor 贸易）实测 T1≈935 万 / T2≈1875 万 / T3≈3750 万 / T4≈7500 万 / T5≈1.5 亿，即 T1:T2:T3:T4:T5≈1:2:4:8:16（占末档 6.25/12.5/25/50/100%），末档仅占最终目标 10 亿的 15%。均匀间隔是例外（建站 CG、Witch Head AX CG 等参与量可预估时）。上一条 `cg-progress-tier` 把「均匀 20/40/60/80/100%」列为常见排法之一，权重写反了。

**修改**：`community-goals.md` 节奏表重写——以「指数式/逐档翻倍」为 5 档常见排法并补 Colonia Bridge 实测数值与论坛口径；「均匀间隔」降为例外并注明适用条件；新增「刻意不对称」行；强调表中比例是占末档目标、与 INARA 显示的占最终目标百分比不可直接换算。Tier 1 达标、档位表查询等既有口径保留。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] cg-progress-tier | 补「进度百分比 → 第几档」的大致节奏，纠正上一条答偏

**操作类型**：用户澄清「我说的是进度对应多少 tier 不是 top」——上一条 `cg-tier-clarify` 答成了个人百分位档，答偏了。

**核实**：全服 Tier 门槛由 Frontier 逐 CG 设定，**面板进度百分比与 Tier 序号不是同一把尺**：百分比 = 总贡献 ÷ 最终目标（常是远超末档的 stretch goal），Tier 看是否跨过各档自身数值门槛。INARA 实测 Core Dynamics Combat Initiative 到 Tier 5/7 时仅 16.78%（目标 10 万亿），Lhou Mans 紧急撤离 Tier 6/7 时 96.64%。Frontier 论坛 Ian Doncaster 记录档位间隔有的「evenly spaced」（建站类，每档难度相同）、有的「increasingly far apart」（小奖励易、大奖励难）、竞争型「asymmetrically spaced」。社区粗节奏：5 档均匀 ≈ 20/40/60/80/100%，5 档前松后紧 ≈ 5–10/15–25/30–60/50–90/100%，7–10 档约 10% 起逐档拉大；Tier 1 通常算达标，未到 Tier 1 全员无奖。

**修改**：`community-goals.md`「① 全服完成档位」扩写：明确百分比与 Tier 不同尺、加 INARA 极端实例、补「均匀 / 前松后紧」节奏表与 Tier 1 达标说明，注明以 INARA 各档实际数值与游戏内档位表为准、勿用总进度÷档数硬算；顺手修「（ participation bracket）」多余空格为「（Participation Bracket）」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] cg-tier-clarify | 区分 CG 全服 Tier 与个人百分位档，补门槛参考

**操作类型**：用户问「CG 一般各个 tier 是多少百分比进度」。

**核实**：CG 有两条独立轴——① 全服完成档位 Tier 1–N，目标由 Frontier 逐 CG 单独设定，**不是固定百分比**（E:D Black Box：通常 T1–T10；INARA 实例有 T3/5、T5/7、T10/10，进度百分比 = 总贡献 ÷ 最终目标）；② 个人贡献百分位档 Top 100/75/50/25/10% + Top 10 CMDRs，按参与者排名划分且会滑档。Frontier 论坛社区经验：约人均贡献的 30% → Top 75%、75% → Top 50%、150% → Top 25%、300% → Top 10%。原 `community-goals.md` 只列档位名，未解释两条轴与门槛，易被读成「Tier 对应固定百分比」。

**修改**：`community-goals.md`「贡献档位与奖励」拆成「① 全服完成档位」与「② 个人贡献百分位档」两段，后者加门槛表（含社区经验的相对人均贡献倍数）、注明档位相对且会滑档、指向 INARA 实时估算；个人/全球奖励与战争 CG 提示保留。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] titan-collection-guide | 补泰坦墓地材料与物品收集方法

**操作类型**：用户指出「泰坦附近的材料和物品收集方法好像没有」。

**核实**：原 `alien-sites.md` 只列出墓地能出什么，没有怎么收；方法散在 `fsd-technology.md`（TDC 打捞 + 抗腐蚀货架）、`modules-utility.md`（脉冲波异形扫描仪定位 Titan limpet 采样点）、AXI Wiki `Maelstrom`（表面 blemish 用 Abrasion Blaster、研究吸附点约 5 分钟重生）与社区实测（沿残骸 6–8 km 巡逻看白点、TDC 掉落率初期高后回落）。战时「潜入腐蚀云打 Caustic Generator」在 3312 墓地（云已散）不适用，需标明。

**修改**：`alien-sites.md` 泰坦墓地节新增「材料与物品怎么收（3312 墓地口径）」表——TDC（Collector Limpet + 抗腐蚀货架）、Titan 组织样本（Research Limpet + 脉冲波异形扫描仪定位、5 分钟重生）、表面材料（磨蚀激光打黑/绿/橙 blemish）、其它打捞品（Collector Limpet / 打碎片）、Caustic 类（战时、墓地不再产出），并附配置建议与海盗/八角威胁提示；链接指向 [[fsd-technology]]、[[modules-utility]]、[[modules-weapons]]、[[materials]]。商品/材料清单、Titan 表与既有口径不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] agf-current-status | 泰坦墓地已无反守护者场，瓜装备可正常使用

**操作类型**：用户问「泰坦现在对瓜装备还有没有影响」（瓜装备 = Guardian 装备，见缩写表「瓜族科技」）。

**核实**：社区实测（r/EliteDangerous「It's scavenging time!」等）——dead Titan 墓地「The Anti Guardian Field is no longer active. All guardian weapons are viable here」、AGZR 工程不再需要；另一条指出「Anti-guardian fields may still exist if you happen upon a Hunter」，即 **Thargoid Hunter** 仍可能带 AGF。8 艘 Titan 已于 3310-12 全部摧毁、腐蚀云已散。原 wiki 虽在 `guardian-technology.md` 有 3312 状态注，但 `anti-xeno.md` 与术语表三处 Guardian 装备条目仍以现在时写「Titan 反守护者场会摧毁守护者模块」，检索时会被答成「现在仍有影响」。

**修改**：`guardian-technology.md` 的 3312 状态注改为明确「墓地无 AGF、瓜装备可正常使用、AGZR 属历史配置，唯一残留情形是 Thargoid Hunter」；`anti-xeno.md` 警告拆成「现状（3312）」与「战时机制（历史参考）」；`alien-sites.md` 泰坦墓地节补「反守护者场不再生效」；两个术语文件的三条 Guardian 装备行加「战时」限定，并新增「反守护者场 (Anti-Guardian Field, AGF)」词条，注明现状与 Hunter 例外。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] titan-pirates | 所有 Titan 墓地都刷海盗，Sol 只是无八角

**操作类型**：用户指出「所有的泰坦都会刷海盗吧」。

**核实**：社区实测（r/EliteDangerous 多处）一致——「there are pirates in all the dead Titan sites, and worse in all the sites but Sol」「**all** titans also have pirates which will try to steal your cargo」；Cocijo/Sol「does not get any thargoid spawns but does get the Pirates」。上一条我写「Sol 是唯一可安静打捞的墓地」是错的：Sol 只是没有八角，海盗仍在。

**修改**：`alien-sites.md` Titan Graveyard 总表防御列改为「海盗（8 处全部）；八角仅除 Sol 的 Cocijo 外的 7 处」，墓地节「并非都安全」改为「威胁口径」，明确所有墓地都刷海盗且会抢货，Sol 只是唯一无八角处、并非无敌人；`anti-xeno.md` Titan 找点提示同步补海盗口径。星图标记、Titan 摧毁日期与产出材料不改。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] titan-graveyard-spawns | 补泰坦星图标记，修正墓地八角刷新（Sol 例外）

**操作类型**：用户先后指出「八角泰坦，星图上有一个红黑圆圈标识」「除了 sol 以外的泰坦都会刷八角」。

**核实**：官方更新说明 4.0.15.02：「The galaxy map icon for the Maelstrom systems has been updated to that of a 'Titan' icon」；AXI Wiki 称进入星系后 Titan 以 *sawblade-like icon* 出现在导航面板；社区以星图红黑标记定位前 Maelstrom 星系。刷新方面：社区实测「All Titan graveyards, except Cocijo in Sol, will spawn Scouts, Cyclops, Basilisk and Medusa」；官方 GalNet《Titan Cocijo Destroyed, Sol Liberated》写明「No Thargoid ships remain in Sol」。原 `alien-sites.md` 把 Titan Graveyard 的防御写成「无（战后）」「可以安全接近」，是错的——除 Sol 外其余 7 处仍会刷八角。

**修改**：`alien-sites.md` 站点总表 Titan Graveyard 行的防御改为「Sol 的 Cocijo 除外，其余 7 处仍刷八角」，并注明星图标记；泰坦墓地节加「星图识别」（红黑圆圈／圆锯状 Titan 图标、4.0.15.02 改图标、Thargoid War 叠加层）与「并非都安全」说明（7 处刷八角、Sol 唯一例外需联邦许可）；`galaxy-map.md` 的 Display Options 后补 Thargoid 标记说明；`anti-xeno.md` Titan 轰炸节加找点与刷新提示。8 艘 Titan 的摧毁日期、产出材料与历史战法内容不改。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] guardian-same-source | 明确 5 种 Pattern 来源相同、随机刷新

**操作类型**：用户指出「应该是需要明确说来源相同随机刷新」。

**核实**：5 种 Pattern Obelisk Data 都来自同一类来源（Ancient Ruins / Guardian Structure 的发光柱碑，SRV 扫描一次随机产出其中一种），重登后柱碑重置并重新随机；不存在每种 Pattern 各自的独立来源。概率偏倚只是同一来源的随机结果。

**修改**：`wiki/materials.md` Guardian 表前加「来源相同、随机刷新」说明，显式声明 5 种 Pattern 共用来源、不是各有独立来源、relog 后重新随机，概率差异不代表来源不同；`wiki/guardian-technology.md` 柱碑数据条目改为「5 种 Pattern 共用同一来源……重登后柱碑刷新并重新随机；不存在各 Pattern 的独立来源」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] guardian-drop-rates | 记录 Pattern 编码材料的掉落概率差异

**操作类型**：用户问「这个不同材料的概率差别有吗」（承接上一条 Guardian 材料来源合并）。

**核实**：社区资料一致指出 5 种 Pattern 不是等概率——Dallicort《Gathering Obelisk Pattern Data》写「前三种 common，后两种 super rare」，需要 20 Alpha / 34 Beta / 16 Gamma / 24 Delta / **114 Epsilon**；r/eliteoutfitters 一份 63 次扫描记录给出 Beta 34.4% / Alpha 24.0% / Gamma 20.8% / Epsilon 11.5% / Delta 9.4%，约 52% 单次扫描给 2 份；Frontier 论坛另有玩家认为同一柱碑接近纯 RNG，且个别柱碑/站点几乎只出某种 Pattern。Frontier 未公布官方权重。

**修改**：`wiki/materials.md` Guardian 表后新增「Pattern 掉落概率差异（社区实测，非官方权重）」说明；`wiki/guardian-technology.md`「材料获取」的柱碑数据条目补同一口径（原只写「Alpha/Beta/Gamma 较常见、Delta/Epsilon 稀有（纯 RNG）」，现补样本数据与站点偏向，去掉绝对化的「纯 RNG」）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] guardian-source-dedupe | 合并守护者材料重复来源表述

**操作类型**：用户指出「守护者编码材料的来源是相同的，看起来有点重复」。

**核实**：`wiki/materials.md` 主 Encoded 表中 5 行 Pattern Alpha–Epsilon 的来源都是同一句「Ancient Ruins、Guardian Structure」，2 行 Module/Weapon Blueprint Fragment 来源也是同一句；下方「Guardian（仍可刷）」节又把这两类来源原样重述一遍，形成三层重复。

**修改**：主表 5 行 Pattern 来源改为「Guardian 方尖碑（来源见下方 Guardian 表）」，Module/Weapon 蓝图改为「Guardian Data Terminal（来源见下方 Guardian 表）」，Vessel 蓝图注明需 Ancient Key；「Guardian（仍可刷）」节改为按**获取方式**分组的 4 行表——方尖碑（5 种 Pattern）、Ancient Data Terminal（3 种蓝图碎片）、可破坏面板（Power Cell / Conduit / Technology Component）、击毁 Sentinel（Weapon Parts / Wreckage Components），同一种来源的材料列在一起，不再逐条重复，并指向 [[guardian-technology]] 的流程与 [[alien-sites]] 的坐标。材料类别、用途、3312 年状态与绝版说明均未改动；`raw/materials/` 不改。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] ops-labels-order | Operations 模式补游戏内英文原文，行动按上线顺序排列

**操作类型**：用户指出 Operations「缺了新模式」，进一步说明是模式的英文原文缺失、且顺序不按游戏原顺序。

**核实**：官方 4.4.0.0 与 Fandom/mistflux `Operations` 页（2026-11-29 修订）确认：模式只有 **Mercenary Operations** 与 **Powerplay Operations** 两种，大厅第三个选项 **Join a squad** 是匹配入口而非模式；行动共 8 种，按上线顺序为首发 6 种（Tactical Takedown、Firestorm Rescue、Reclamation Point、Biohazard Takedown、Rapid Response、Terminal Prosecution）+ Under Siege（4.4.1.0，2026-09-02）+ Found Adrift（4.4.2.0，2026-10-20）。原 wiki 表格按英文字母序排（BT/FR/FA/RR/RP/TT/TP/US），与上线顺序不符；模式表只写简称 Mercenary / Powerplay，缺游戏内完整选项名。

**修改**：`wiki/operations.md`——模式表改为 `Mercenary Operations（雇佣兵行动）` / `Powerplay Operations（势力行动）`，并注明大厅三选项顺序与 Join a squad 非模式；8 行行动表按上线顺序 TT→FR→RP→BT→RR→TP→US→FA 重排，表前说明写明上线日期与顺序；下方「各行动流程与装备」8 个小节同步按同一顺序重排。行动数量、名称、缩写、数值与流程内容均未改动。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] bgs-guide-priority | BGS 内容统一以 ED-BGS 指南为准

**操作类型**：用户明确「BGS 的内容以 BGS 指南为准」。这推翻了 2026-07-23 审计对扩张税与人口公式的两次改写决策。

**核实**：`raw/ED-BGS指南.md` 逐行核对——:880「大约需要六倍」；:471/:1393/:1407「扩张结算瞬间一次性扣 15%」；:343 敌对声望只写「极其少量」无百分比；:380 全局状态仅扩张（:1800 撤退属事件类）；:771 标题为「每日扫描」；:779 Inara「快速变动者（Fast Movers）」确有此列表；:847 FDev 2016 直播确认**软性上限**、4.0 改为收益递减（非「无单兵每日上限」）。

**修改**：
- `bgs.md`：人口 4.2×→指南口径约 6×；扩张税「每日约 3.2%、总计 15–16%」→**结算瞬间一次性扣 15%**。
- `system-states.md`：扩张行改一次性 15%；「全局状态」节标题改为「全局状态与撤退」并注明指南口径仅扩张为全局状态、撤退属事件类；删去与表格相反的冷却天数断言（上一批已改）。
- `wiki/abbreviations.md` + `raw/glossary-zh-en.md` 的 Expansion 行：同步一次性 15%。
- `bgs-manipulation.md`：Inara「快速变动者」注改为肯定（指南确有此功能）；「每月扫描流程」→**每日扫描流程**；软上限口径改为指南确认的软性上限 + 4.0 收益递减。
- `factions.md`：敌对声望恢复删去无来源的「约2%/天」，改为指南原文「极其少量」。

**未改**：`bgs-manipulation.md` 两套重复作战计划、PP 数据端口跨版本说法，仍待进一步核实；`wiki/log.md` 历史条目不改写（2026-07-23 那条保留，本条记录口径变更）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] npc-wage-range | NPC 船员分成改为 2%–16%，明确取决于雇佣起点与升级

**操作类型**：用户指出 NPC 分成应为 2%–16%，并确认「从 Harmless 训练到 Elite 是 10%」。

**核实**：Fandom `Pilot` 页的雇佣表为 Harmless 2% / Mostly Harmless 4% / Novice 6% / Competent 9% / Expert 12%；每升 1 级抽成 +1%，战斗等级共 9 级（Harmless→Elite）。因此 Harmless 起步练到 Elite 是 2%+8=**10%**，Expert 起步（12%）练到 Elite 是 12%+4=**16%**——上轮审计脚本写的「2%–12%，Expert→Elite 15%」是错的。Fandom 另注明同一等级第 1 名船员抽成低于第 2 名。

**修改**：`wiki/ship-operations.md` 服务表的 Crew Lounge 行改为「分成约 **2%–16%**（取决于雇佣起点等级与后续升级：Harmless 起步练到 Elite 10%；直接雇 Expert 练到 Elite 16%）」；NPC Crew 节补 10% / 16% 的算法与「抽成取决于雇佣时等级与是否随你升级、同级第 1 名低于第 2 名」的条件说明。雇佣费表（15,000–150,000 Cr / 2%–12%）与 3 个 Expert 共 36% 的说法本就正确，未改动。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-12] wiki-audit-full | 全库潜在错误检查（第一批修复）

**操作类型**：用户要求「开始检查整个 wiki 的潜在错误」。

**方法**：`audit/check_wiki.py` 只查链接/锚点/表格列数，不查事实，因此另做两层检查——(1) 计算层：脚本对账全库数字与 `raw/` 权威总数（模块 958/68、飞船 50、材料 146、商品 404=261+143、Mk II 29、Spire 45、Titan 8），并扫描 965/951/49 艘等过期标记；(2) 阅读层：6 位只读审查员按模块工程、材料经济、飞船战斗、BGS 势力、探索剧情、检索元数据六组并行审查，其中 3 位因用量上限中断，已完成 3 位的报告全部逐条核实后再改。

**核实后修复（按来源）**：

- **4.5.0.0 官方更新说明**（本地 `ED官网更新/2026-12.md`）：六档犯罪 Tier 0–5（非「五档」）、UCB = Unconfirmed Bounties（非 Universal Crime Bounties，且需与「未注册通讯信标」UCB 消歧）、KWS 与 Interstellar Factors 已移除、Anonymous Access 已移除、热模块不存在且恶名度归飞船、ATR 改名 Omnipol（仅 Pilots Federation 对 PFB 的响应仍称 ATR）、赏金可在任意 Administrative Contact 上交且无签发地加成、不再收 impound fee、船体恶名度仅靠中队 Crime Decay 或 Record Cleaner。落点：`upcoming.md`、`version-history.md`、两个术语文件、`abbreviations.md` 社区节、`crime-and-punishment.md`（概述改为现行口径，旧章节整体标为 4.5.0.0 前存档）、`ship-operations.md`、`anarchy-factions.md`、`bounty-hunting.md`。
- **版本状态**：`version-history.md` 概述与分支表仍写当前 4.4.2.1，改 4.5.0.0；`upcoming.md` 正文「下一次更新」改过去时；`squadrons.md` 正文称 8 个排行榜但表缺 Operations（4.4.2.0 已修复该分类显示），补行。
- **过期计数**：Copperhead 入库后 `modules-core.md` 装甲价格表仍 49 行且无 Copperhead（raw `_bulkheads.json` 已有 50），补 Copperhead 行（29,299,890 / 65,924,760 / 155,802,170 / 172,649,610）并注明 49 艘 2026-11-11 + Copperhead 2026-12-06；`index.md`、`modules.md`、`ships.md` 的「49 艘属性表」改 50。保留 `_fandom_supplement.json` 相关 49 艘（该文件确实 49 条）。
- **BGS 自相矛盾**（对照 raw `ED-BGS指南.md` 与 `raw/audit20260723/`）：内战 = 同母星系且理念不同（非同政府类型）、选举 4–7 天（非 3–5）、选举胜者取得押注资产且 ±1.5%（非无损失）、冲突触发无 5% 硬阈值、CZ 胜场为每日首要指标而债券仅平局决胜、关键日 = 第 6 天（由第 8 天宣判往前 2 天）、扩张待定 3 天/活跃 5–10 天（术语文件原写 5/5–7）、系统状态持续时间注删除与表格相反的「应为 3 天」断言、Inara「快速变动者」注改为「指南有此名，若界面不同用趋势图替代」。
- **数值**：`ships.md` Python 理论最大货舱 272T→294T（内部槽 6,6,6,5,5,4,3,3,2,1 求和，与同页属性表一致）；`ship-operations.md` NPC 分成 2–10%→约 2–12%/最高 15%；`anti-xeno.md` Basilisk 才是最快（~530 m/s），Medusa/Hydra 约 450；`mining.md` Alexandrite Rocky 环注「核+激」→「核」（与表一致）；`ships.md` 属性表新增行标明表内为 EDSY stock 计算值而非商店标称。

**未改（有历史决策或版本冲突，待用户定夺）**：`bgs.md` 的扩张税 3.2%/日与人口 4.2×是 2026-07-23 审计后的显式修正（见本日志该条），不按旧指南回退；PP「战争锁定数据端口」跨版本说法冲突，暂不改写；`bgs-manipulation.md` 两套重复扫描流程、Sirius 预改造扫描器 4/5 发分歧、Inara 功能名现行界面差异，均待进一步核实。

**验证**：`python audit/check_wiki.py` 四批后各为 0 errors。本地提交不推送。

## [2026-12-11] obelisk-data-fix | 修正方尖碑编码材料获取方式：扫描发光柱碑，无需 Ancient 文物

**操作类型**：用户问「方尖碑编码材料的获取方式」，并提到记得有一篇相关攻略。

**核实**：Fandom `Ancient Ruins`、Frontier 论坛《A guide: Guardian Pattern Obelisk Data》《Fastest way to get Guardian "Pattern" data?》、社区《Gathering Obelisk Pattern Data》一致确认——Pattern Obelisk Data 只需在 **Ancient Ruins** 扫描**发光的活跃柱碑**（Data Link Scanner），**不需要 Ancient 文物**；Urn/Totem/Orb/Tablet/Casket/Relic 只用于 Ram Tah「解读远古遗迹」的 101 条剧情数据解密。掉落为 RNG（Alpha/Beta/Gamma 常见，Delta/Epsilon 稀有），柱碑扫描后失效但**重登（relog）即重置**，可原地反复刷；远古遗迹无 Sentinel。`alien-sites.md`、`engineering.md`、`materials.md` 的对应说法均正确。

**发现的检索层错误**：`guardian-technology.md`「材料获取」原写「**消耗对应的 Ancient 物品**激活后下载对应 Pattern 数据；同一柱碑组同一 Pattern 只能领一次，需在多个柱碑组间轮换」——把 Ram Tah 剧情解密机制误套到 Pattern 材料掉落，且「需轮换柱碑组」与可原地 relog 刷取冲突，正好会误导本次这类提问。

**修改**：将该条目改写为「扫描发光活跃柱碑 + Data Link Scanner、无需 Ancient 文物（文物只用于 Ram Tah 任务）、Alpha/Beta/Gamma 常见 Delta/Epsilon 稀有、Solo 下紧贴柱碑扫一次即 relog 原地反复刷、遗迹无 Sentinel」。其它页面与数据不动。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-11] ept-purchase-scope | 修正 EPT 获取口径：仅特定工程师工坊出售，非工程师飞船限定

**操作类型**：用户指出一条 EPT 描述里的「且仅限工程师飞船使用」不对，正确是「只有在特定工程师的工坊可以购买」。

**核实**：Fandom `Enhanced Performance Thrusters` 页写明 EPT 是 `*offered exclusively at Engineer Workshops*`，并列出 **5 处购买点**（Farseer Inc./Deciat、Abel Laboratory/Maia、Long Sight Base/Khun、Cinder Dock/Shenve、The Brig/Luchtaine，各有访问条件）；同时说明只有 2A/3A 两个等级，受益的是低总质量的小型船（2025-04-29 起槽位上限匹配的船为 Viper Mk III、Sidewinder Mk I、Imperial Courier、Imperial Eagle、Eagle）——即「买得到」的前提是**槽位尺寸匹配**，不是「工程师专用船」。EDSM/EDSY 数值（2A 1,610,080 Cr / 3A 5,103,950 Cr、最优质量 60/90 t、功耗 4/5 MW）与本地 `modules-core.md` 表一致。用户口径与 Fandom 一致。

**根因**：`modules-core.md` 原本已写「只在工程师工坊出售」，但 `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 的「推进器」及「竞速推」行写作「工程师专属变体 / engineer-exclusive variant」，被误读为「仅限工程师飞船使用」。

**修改**：两个术语文件的两行均改为「仅在特定工程师工坊出售，不是仅限工程师飞船使用，凡能装 2/3 级推进器的船都可购买安装」（中英对照同步）；`modules-core.md` 的 EPT 说明补 5 处工程师工坊名并显式否定「仅限工程师飞船」；`ships.md` 的 EPT 定义处加同口径备注。**未改动** `raw/module/ct.json` 的数值/英文名、`modules-core.md` 推进器属性表与 `ships.md` 竞速表。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-11] guardian-materials-scope | 澄清 3312 绝版清单不含 Guardian 材料

**操作类型**：用户指出一条答复的第 2 点「3312 年后 Titan/Maelstrom 版本中守护者材料已绝版，需靠旧存或活动获取」不对。

**核实**：`wiki/materials.md` 原本已正确把两类分开——「Guardian（仍可刷）」节明确 Guardian Technology Component 来源为 Guardian Structures 的 Destructible Panel、用途为技术经纪人解锁 Guardian FSD Booster；「3312 年后已绝版或极难获取」表**只列 Thargoid Titan/Maelstrom 专属材料**（Heat Exposure Specimen、Phasing Membrane Residue、Hardened Surface Fragments、Massive Energy Surge Analytics、Caustic Crystal、Caustic Shard），不含任何 Guardian 材料。`alien-sites.md` 也写明守护者遗迹不受 Thargoid 战争影响、Sentinel 仍在巡逻。错误来自检索层摘要把「Guardian/Thargoid 材料专节」与「Titan/Maelstrom 绝版说明」并列，易被误读为 Guardian 也绝版。

**修改**：在 `materials.md` 绝版小节的标题与表前加「范围澄清」，显式声明该表只含 Thargoid Titan/Maelstrom 专属材料、Guardian 材料（含 Technology Component）仍可稳定刷取；`index.md` 的 `materials` 摘要改为「Guardian（仍可刷）/Thargoid 材料专节；3312 年绝版仅限 Titan/Maelstrom 专属材料，不含 Guardian 材料」；`guardian-technology.md` 的「材料获取」节开头加 3312 年口径说明，点明网传「守护者材料绝版」是误套 Thargoid 绝版清单。**未改动**任何材料数据、来源或用途——wiki 事实本就正确，本次只加强检索口径。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-11] ept-alias | Enhanced Performance Thrusters 中文别称「竞速推」

**操作类型**：用户口述「Enhanced Performance Thrusters 也可以叫竞速推」，属术语别称补充。

**核实**：`wiki/ships.md`、`modules-core.md` 已用简称 EPT 描述该工程师专属推进器变体（仅 2A/3A，更高最优质量、更高功耗与价格）；术语表只在「推进器 / Thrusters」行释义里提到该变体，没有「竞速推」独立词条，检索不到该中文别称。

**修改**：按 CLAUDE.md「新增中文术语必须同步术语表」要求，在 `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 的「推进器」行后各新增独立词条「竞速推 | Enhanced Performance Thrusters (EPT)」，标明为别称（用户口径）、工程师专属、仅 2/3 级 A 级；并在 `modules-core.md` 与 `ships.md` 的 EPT 说明处补「中文俗称竞速推」。`raw/module/` 英文原名不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] destab-engineering | 记录 FSD 失稳器魔改的社区测试与 EDSY 冲突

**操作类型**：用户指出 EDSY 里 FSD Destabiliser Mine Launcher 看似可享地雷魔改，但「社区测试是不行」。

**核实**：EDSY 2026-12-06 的 3 个 FSD 失稳器条目（80192/80292/80392）确实**没有** `noblueprints` / `noexpeffects` 字段，数据层面会按普通水雷发射器认为可套用 Mine Launcher 蓝图与地雷实验效果；但这是 EDSY 缺失限制字段带来的推断，不是官方声明。官方 4.5.0.0 更新说明只写「布设后在周围制造质量锁」，未提魔改支持。公开搜索未找到明确写「不能魔改」的可引用实测来源；找到的一条社区实测（YouTube《Law & Disorder: How it Works》）讨论的是**效果本身不稳定**——有时按宣传生效，有时只约 16× 质量锁（尤其空间站附近）——与魔改无关，未混用。因此本条按**用户/社区口径**记录，并显式标注「EDSY 数据如此、实际以游戏内为准、官方未确认、待可引用来源核实」。

**修改**：`wiki/modules.md` 的 EDSY 数值表下新增「魔改口径（社区测试 vs EDSY）」说明；`wiki/modules-weapons.md` 的 FSD 失稳器机制条注明社区实测不能魔改；`wiki/index.md` 的 `modules` 摘要加该检索词。

**未改动**：`raw/module/hm.json` 的 EDSY 原始记录（无限制字段即如实保留）；工程蓝图/实验效果表中普通水雷发射器的可魔改清单；官方前瞻归档。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] aoe-unit-fix | FSD 失稳器 AoE 口径修正为 25 km 半径

**操作类型**：用户问「area of effect 是直径还是半径」。

**核实**：EDSY `eddb.js` 属性表对 `aoerng` 的定义为 `abbr:'AOE', name:'Area of Effect', unit:'KM', desc:'Range of the effect'`——单位是 **KM**，且字段按「距离布设点的效果范围」解释，即**半径**而非直径。官方 4.5.0.0 说明只写「在布设水雷周围制造质量锁」，未给直径口径，因此没有把 25 当直径的依据。前次提交把 `aoerng: 25` 写成「25 m 范围」属单位错误。

**修改**：`wiki/modules.md` 的 EDSY 数值表改为「25（EDSY 单位 KM，Range of the effect，距布设点 25 km 半径，非直径；官方未给直径口径）」，并在表下加 AoE 口径说明。`raw/module/hm.json` 的 `aoerng: 25` 为 EDSY 原始数值，不含单位，未改动。

**未改动**：`wiki/log.md` 历史条目中的旧写法（历史不改写）；Merc Gear 与模块计数。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] raw-module-unify | 新模块正式入库并统一计数

**操作类型**：用户要求把 EDSY 新模块数据「统一」进原始库（此前只写在 wiki 层，`raw/module/` 仍为 2026-10-21 快照，与已更新 Copperhead 的 `raw/ship/` 口径不一致）。

**核实**：从 EDSY 2026-12-06 `eddb.js` 提取 **7 个新变体**的完整字段（按 `(mtype,id)` 定位、只取非 null 字段）：`hm` 80192 / 80292 / 80392（FSD Destabiliser Mine Launcher，1/2/3 级，`ammomax` 1/2/4、`aoerng` 25）、`icr` 540（Mk II Cargo Rack Cap: 48，190,000 Cr，`reserved` 63/18/19）、`iex` 13261（Emissions Sink Stabiliser，`srshield` 50 / `srspeed` 75，电容与回充 50，`reserved` 19）、`uex` 58053（Manifest Scan Neutraliser，`ecmdur` 3，`reserved` 19）、58064（Scanner Scrambler）。`reserved` 按本地库惯例存为字符串键。排除项沿用上次口径：3 个 Discovery Scanner 在 `/* removed */` 块内、Cap: 4 防腐货舱 `hidden:1 never released`、`Limpet Control` `hidden:1 // bug?`。

**修改**：
- `raw/module/`：`hm.json` 3→6、`icr.json` 16→17、`iex.json` 2→3、`uex.json` 5→7；`_index.json` / `_by_type.json` 951→**958**（按原分类顺序插入，不重排既有条目）；README 来源行标注 12-06 快照、总数 958、四类/各类型计数同步。
- `wiki/modules.md` 及四个分类页：计数同步为 **958 变体 / 68 类型**（核心 294 / 可选 465 / 功能 37 / 武器 162）——顺带修正历史遗留的 965（2025-12-02 隐藏模块清理后 raw 实为 951，wiki 一直未同步）；各页小节标题补新模块名；4.5.0.0 段改为「已并入 raw/module 与分类表」。
- `wiki/index.md`、`engineering.md`、`ship-operations.md`、`ships.md`：所有 965 引用改为 958，并注明新增 7 变体来源。

**未改动**：`raw/module/isbs.json` 的 3 个 legacy 扫描仪仍不计入总数；Merc Gear 两件 EDSY 未收录（此说法已被 `2026-12-19 mercgear-450-new-modules` 取代：EDSY 2026-12-10 快照已收录 `wpn_rpl`、`cpp_he5`/`cpp_he6` 蓝图与预改预设）；`wiki/log.md` 历史条目中的 965 保留。

**验证**：`_index.json` == `_by_type.json`，7 个新 ID 在单类文件与两个聚合文件中均存在，无 `hidden` 标记；`python audit/check_wiki.py` 0 errors。本地提交不推送。

## [2026-12-10] edsy-new-modules | 核对 EDSY 更新后的新增模组

**操作类型**：用户问「edsy 更新以后，有没有新模组」。

**核实**：逐项比对 EDSY 线上 `eddb.js`（2026-12-06）与本地 `raw/module/_index.json`（2026-10-21）。按 `(mtype, name, class, rating)` 对比，**真正新增 5 项**：4.5.0.0 的 4 个新模块（Manifest Scan Neutraliser 58053、Emissions Sink Stabiliser 13261、Scanner Scrambler 58064、FSD Destabiliser Mine Launcher 80192/80292/80392——前次提交已入 `modules.md`），以及 **5D Mk II Cargo Rack (Cap: 48)（id 540，190,000 Cr，`reserved:{63:1,18:1,19:1}` = Panther Clipper Mk II / Anaconda Mk II / Copperhead）**。排除项：3 个 Discovery Scanner 在 `/* removed, now built-in */` 注释块内；Anti-Corrosion Cargo Rack (Cap: 4) 标 `hidden:1 / never released`；`Limpet Control`（26191）标 `hidden:1 // bug?`。**Merc Gear 两件（Rapid Plasma Accelerator、Super Low Emissions Powerplant）EDSY 尚未收录**（已被 `2026-12-19 mercgear-450-new-modules` 取代：EDSY 2026-12-10 快照已收录两件蓝图 `wpn_rpl`、`cpp_he5`/`cpp_he6` 与预改预设 `833200`、`415102`/`416102`），仍按官方更新说明口径。

**修改**：
- `wiki/modules-optional.md`：货架表新增 5D Mk II Cargo Rack（Cap: 48，190,000 Cr），变体数 17→18。
- `wiki/modules.md`：Mk II 索引补 5D 货架、容量序列改为 48/96/192/384 t、兼容船补 Copperhead、型号数 28→29（35 条记录）；4.5.0.0 新增模块段补一句说明该货架同属 12-06 快照但不是 Law & Disorder 四新模块之一。
- `wiki/index.md`：`modules` 摘要同步 29 个 Mk II 型号。

**未改动**：`raw/module/` 本地快照（2026-10-21）保持原样，5D 货架以 12-06 快照补注在 wiki；Merc Gear 两件模块。（Merc Gear 两件 EDSY 未收录已过时，见 `2026-12-19 mercgear-450-new-modules`：EDSY 2026-12-10 快照已收录。）

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] sco-disambiguation | 修正「SCO 优化 = 子船船坞优化」错译

**操作类型**：bot 回答 Copperhead 时写「支持 SCO（子船船坞优化）」，用户追问「这个船坞优化是什么意思」。全库检索确认**从未出现「子船船坞」一词，也未把 SCO 与机库关联**，属 bot 侧生成错误；同时发现检索层本身也有缺口。

**核实**：SCO = Supercruise Overcharge（超巡过充），「SCO 优化船」指船体为 SCO 调校，降低油耗 / 发热、改善操控与加减速；Vessel Hangar / Vessel Bay（子船船坞 / 舰载机库）用于搭载 Nomad 等 SLV，两者无关。Copperhead 商店页 `Fighter Bay? No`、EDSY 槽位无机库。另查 `abbreviations.md` / `glossary-zh-en.md` 的「SCO优化飞船」词条严重过期：中文侧仅列 7 艘（漏 Kestrel / Lynx / Caspian / Copperhead），英文侧仍列**无 FSD 的 Nomad**（日志曾明确移除），`fsd-technology.md` / `ship-operations.md` / `ships.md` 也还写 11 艘。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：SCO 优化飞船词条改为 **12 艘**完整名单（不含 Nomad，含 Copperhead），并补排除说明——**「SCO 优化」= 超巡过充性能调校，与子船船坞 / Vessel Hangar 完全无关，Copperhead 无机库**。
- `wiki/ships.md`：SCO 优化船段落补 Copperhead 并加同样的排除说明；Copperhead 小节改写「不兼容舰载机库 / SRV（即没有子船船坞）」并明确 SCO 含义。
- `wiki/fsd-technology.md`、`wiki/ship-operations.md`：11 艘 → 12 艘（含 Copperhead），补 SCO ≠ 子船船坞说明。
- `wiki/index.md`：`ships` 摘要检索词补「SCO=超巡过充优化，与子船船坞 / Vessel Hangar 无关」。

**未改动**：Vessel Hangar / 舰载机库词条与 Nomad 部署机制；Copperhead 规格数值。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] copperhead-edsy | 把 EDSY 的 Copperhead 数值并入属性表与原始库

**操作类型**：用户指出「edsy 应该更新了 copperhead」。

**核实**：下载 EDSY `eddb.js`（线上 `Last-Modified: 2026-12-06`）确认已收录 Copperhead：`id:19`、`fdname:'MediumSmuggler01'`、`retail:73,249,729`、`slots.hardpoint:[3,3,2,2,2,2]`、`utility:4`、核心 C6/C6/C5/C4/C7/C6/C5、可选内部 10 槽，并安装 SCO FSD。EDSY 同时也已收录 4 个新模块（Merc Gear 两件尚未收录）。（已被 `2026-12-19 mercgear-450-new-modules` 取代：EDSY 2026-12-10 快照已收录两件蓝图与预改预设。）按 `taleden/EDSY` 的 `getMassCurveMultiplier` / `getJumpDistance` / 护盾与装甲公式逐项重算，并用 Krait Mk II、Python Mk II、Anaconda Mk II 三艘对照验证：速度、助推、护盾、装甲、默认货舱、最远跳跃与现有表**逐项一致**（机动评分因新旧快照 raw 值微差有 ±1 浮动；Krait 的 FSD 数值在 12-06 快照略有变化）。

**修改**：
- `raw/ship/`：新增 `Copperhead.json`，`_index.json` / `_by_class.json` / `_by_size.json` / `_bulkheads.json` 同步补 19 号船（保持原缩进与排序）；README 从 49 艘改为 50 艘并标明 Copperhead 取 2026-12-06 快照。
- `wiki/ships.md`：属性表在 Lynx Highliner 与 Corsair 之间插入 Copperhead 行——价格 73,249,729、+2 多人、中停机坪、277/410 m/s、机动 68、护盾 281、装甲 387、质量 280 t、货舱 88/342、跳跃 14.7/12.1、SCO；SCO 优化船清单 11→12 艘；数据来源注说明 49 艘为 2026-10-21 快照、Copperhead 为 2026-12-06 快照；Copperhead 官方规格表补「商店 Boost 420 为标称值、EDSY stock 计算 410」的差异说明与最大货舱 342 t 口径（标准货架 294 t + 5 级 / 6 级 Mk II 兼容位 48 / 96 t）。
- `wiki/modules.md`：4 个新模块补 EDSY 2026-12-06 数值表——Manifest Scan Neutraliser（58053，1,041,480 Cr，0/E，3 t，0.40 MW，`ecmdur` 3 s）、Emissions Sink Stabiliser（13261，1,345,300 Cr，2/F，0.90 MW，`srshield` 50 / `srspeed` 75、电容与回充 50）、Scanner Scrambler（58064，824,070 Cr，0/F，0.50 t，0.20 MW）、FSD Destabiliser Mine Launcher（80192/80292/80392，1/2/3 级，1.85M/3.77M/6.26M Cr，固定水雷，1+1 弹药，6.6 s 重装，25 m 范围）；`reserved:{19:1}` 佐证两模块 Copperhead 专属。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：Copperhead 词条补 EDSY stock 数值与 342 t 最大货舱。
- `wiki/index.md`：ships / modules 摘要改为 50 艘、12 艘 SCO、含 EDSY 新模块数值。

**未改动**：其余 49 艘数值仍取 2026-10-21 快照；Merc Gear 两模块 EDSY 未收录，保留官方更新说明口径；`upcoming.md` 历史记录。（Merc Gear 两模块 EDSY 未收录已被 `2026-12-19 mercgear-450-new-modules` 取代：EDSY 2026-12-10 快照已收录。）

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-10] copperhead-release | 入库 Copperhead 实装数据与 4.5.0.0 新模块

**操作类型**：用户说明「铜头蛇已经出了，看看有没有数据可以入库的」。

**核实**：本地资料库此前只有前瞻（`upcoming.md:74` 写「两个专属货物保护模块，细节待官方公布」）与术语速记（`abbreviations.md` / `glossary-zh-en.md` 的一行新船条目），**没有任何实装规格**。外部核对 Frontier 官方来源：[4.5.0.0 更新说明](https://www.elitedangerous.com/news/updates/4-5-0-0)（槽位、模块效果、预构版本）、[商店页](https://www.elitedangerous.com/store/ships/copperhead)（极速/Boost/机动/护盾/装甲/质量/货舱/跳跃/尺寸/多乘员）、[Copperhead ARX 抢先公告](https://www.elitedangerous.com/news/copperhead-available-now-arx-early-access)、[官方设计访谈](https://www.elitedangerous.com/news/sneak-first-look-faulcon-delacys-copperhead)（核心/可选槽位、模块机制）。武器槽 2 大 + 4 中、功能挂点 4 个来自官方前瞻与媒体试驾，更新说明未逐项列出，已在正文标注口径。

**修改**：
- `wiki/ships.md`：新飞船表加 Copperhead 行；新增「Copperhead（铜头蛇，走私 / 高风险货运）」小节——官方规格表、核心/可选槽位、武器槽与功能挂点、专属与配套模块表、ARX 三档预构包与外观包、来源链接。
- `wiki/version-history.md`：时间线把「2026-12（计划）」替换为 **2026-12-09 / 4.5.0.0** 实装行；新船表加 Copperhead；ARX 抢先说明补一句；「当前状态」更新到 4.5.0.0（2026-12-10），含 KWS / Interstellar Factors 移除与 ATR 更名 Omnipol。
- `wiki/upcoming.md`：标注 Law & Disorder 前瞻**已实装**并保留为历史记录；新模块表按实装口径改写（Scanner Scrambler、FSD 失稳器改为水雷发射器、补两个专属模块、Copperhead 规格）；来源补 4.5.0.0 与官方公告。
- `wiki/modules.md`：新增「4.5.0.0 新增模块」表——官方口径 **4 个新模块**（货舱清单扫描中和器 / 热排放稳定器 / 扫描扰频器 / FSD 失稳器），另单列 **2 个 Merc Gear 模块**（急速等离子加速器 / 超低排放发电装置），含中文译名、分类、归属、效果；并有 KWS 移除、Experimental Weapon Stabiliser 分类变更说明；`modules-utility.md` / `modules-optional.md` / `modules-weapons.md` / `modules-core.md` 各加一小节指向总表。
- `wiki/modules-utility.md`：KWS 小节标题标注「4.5.0.0 已移除」并加说明；`wiki/bounty-hunting.md` 目标识别表后加 KWS 移除提示（下文段落保留为旧版记录）。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：升级 Copperhead 词条为实装规格；新增 §49 双向词条（Copperhead、货舱清单扫描中和器、热排放稳定器、扫描扰频器、FSD 失稳器、急速等离子加速器、超低排放发电装置）。
- `wiki/index.md`：`ships`、`modules`、`version-history`、`upcoming`、`bounty-hunting` 摘要补 4.5.0.0 / Copperhead / 新模块 / KWS 移除检索词；页面 date 更新为 2026-12-10。

**未改动**：`raw/module/` 与 EDSY 2026-10-21 快照（无 Copperhead 与新模块），因此 49 艘属性表与各模块数值表未混入非 EDSY 数据；`wiki/log.md` 历史条目；正文其余 KWS 引用逐处改写留待后续。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] government-proper-nouns | 政体名称标注英文原文

**操作类型**：用户指定「政体应该都属于专有名词所以需要标注原文」。

**核实**：术语表 `abbreviations.md` / `glossary-zh-en.md` 的「政府类型」表本就有中文 / 英文两列，但正文多处枚举政体时只写中文：`factions.md` 的政体行与理念表、`system-states.md` 的政府类型分类表、`facilities.md` 黑市表、`colonization.md` 制造条件、`lore.md` 政体行，均无英文原文。

**修改**：
- `wiki/factions.md`、`wiki/lore.md`：三大超级大国「政体」行补英文（Corporate Democracy / Hereditary Autocratic Monarchy / Decentralised Cooperative / Consensus Democracy）。
- `wiki/factions.md`、`wiki/system-states.md`、`wiki/facilities.md`、`wiki/colonization.md`：政府类型枚举逐项标注英文原文（Anarchy / Dictatorship / Feudal / Patronage / Prison Colony / Communism / Confederacy / Cooperative / Democracy / Theocracy / Corporate）。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：政府类型表后补「译名口径」提示——政体属专有名词，正文引用须标注英文原文。
- 顺带把 `facilities.md` 专制类表里的「世袭制」标注为 Patronage（本库作「赞助制」），避免与游戏内政府类型对不上。

**未改动**：各页 incidental 的「无政府星系 / 无政府主义派系」等日常表述（未逐处加注）、术语表既有中英对照表本身、`index.md` 摘要。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] hardpoint-term | hardpoint 译名统一为「武器槽」

**操作类型**：用户指定「hardpoint 应该翻译成武器槽」。

**核实**：`raw/lexicon-winfxk.md/.json` 无 hardpoint 词条，按用户逐条口径定案。全库此前混用「武器挂点 / 武器挂载 / 武器挂架 / 硬点 / 挂点」五种译法；`modules-weapons.md`、`modules.md` 表格标题与分类标签、`bounty` 外的 `mining.md` / `ship-operations.md` / `engineering.md` 等正文均有。需与 **Utility Slot / Utility Mount（功能挂点）** 区分，后者不是武器槽。

**修改**：
- `wiki/modules-weapons.md`、`wiki/modules.md`：标题、分类标签、21 张表的「挂点」列统一改为「武器槽」。
- `wiki/mining.md`、`wiki/ship-operations.md`、`wiki/modules-utility.md`、`wiki/engineering.md`、`wiki/upcoming.md`、`wiki/version-history.md`、`wiki/operations.md`、`wiki/source-ed-steam-beginner-guide.md`：正文旧译统一替换为「武器槽」；`engineering.md` 一处「SRB 硬点补热」按语义改为「SRB 武器补热」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：既有「武器挂点」处同步改为「武器槽」（保留「功能挂点（Utility Slots）」表述）；新增 §48「武器槽 / Hardpoint」双向词条，写明旧译同义、Class 1–4、Fixed/Gimballed/Turret、与功能挂点区别、按 `U` 展开收起。
- `wiki/index.md`：`modules` 摘要补「武器槽（Hardpoint）」。

**未改动**：`wiki/log.md` 历史条目中的旧译、`audit/` 与 `raw/audit*` 归档记录、ed.winfxk 词库原文。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] cnb-spawn-systems | 补 CNB 生成星系条件与找法

**操作类型**：用户问「一般来说是什么星系会出现这个受损信标」，澄清后确认指 **CNB（受干扰导航信标 / Compromised Nav Beacon）**。

**核实**：`bounty-hunting.md:51` 原仅写「部分星系出现、海盗密度高」，`abbreviations.md` / `glossary-zh-en.md` 的 CNB 词条也未写生成星系，bot 无法回答「什么星系会有」。外部核对：Fandom `Nav Beacon`——CNB 是导航信标被入侵/攻击的变体，进场 HUD 显示 `System Link Error: Security response unavailable`、安保不响应；PMC CNB 列表（2015 实测）显示低治安星系占多数，但也有中治安、带战争/内战或不带冲突的星系；Frontier 论坛多条实测指出 **CNB 并非无政府星系专属**，治安低、海盗/犯罪派系影响力高（未掌权）时更易出现，玩家可通过 BGS 促成（社区推断、非官方机制）。CNB 属固定信号源，需离站后靠近约 1,000 ls 才在导航面板显示；Bounty Hunting Systems 工具（Elite Dangerous Utilities / hozbase）有 `Has CNB` 列可筛选。

**修改**：
- `wiki/bounty-hunting.md`：CNB 条目补 HUD 提示、生成星系（低治安为主 / 中治安与战争内战亦可、**非仅无政府**、社区 BGS 推断标注非官方）与找法（1,000 ls、Bounty Hunting Systems 工具）。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：CNB 双向条目同步生成条件与找法；缩写速查条目补「非仅无政府」。
- `wiki/index.md`：`bounty-hunting` 摘要补「CNB 生成星系」检索词。

**未改动**：NAV/RES/HazRES 规则、赏金数值表、`security.md` 治安表。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] maintenance-exclusion | 「每周维护」词条补排除说明

**操作类型**：bot 曾回答「服务器每周维护周四、六 UTC 18:00–21:00」，用户追问「周六是哪来的」。核查确认资料库无「周六 / UTC 18:00」任何命中，官方口径为每周四 07:00 UTC；属 bot 侧生成错误。

**修改**：`wiki/abbreviations.md:429`、`raw/glossary-zh-en.md:54` 的「每周维护 / Weekly Maintenance」双向词条补排除说明——**只有周四 07:00 UTC（北京时间 15:00）这一次例行维护，无周六维护、不是 18:00**；大版本更新可能临时改期、以 Frontier 官方公告为准。中英文同步。

**未改动**：`new-player-guide.md` 维护表、`bgs.md`、日志中既有维护记录。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] carrier-calculators | 补「航母计算器」检索层并移除已关停工具

**操作类型**：群内 @bot 问「航母计算器」，bot 答「当前 Bot 没有提供该功能」，用户指出「应该是有不少航母维护费之类的计算工具」。

**核实**：`fleet-carriers.md:107` 仅有一行「规划工具：Spansh 舰队航母 Router、CMDRs Toolbox FCC」，全库无「计算器 / calculator」词条，`index.md` 摘要也无检索词，bot 无从召回。外部核对：**CMDRs Toolbox 官网已发布关停公告**（「has now officially been shut down」，多数工具早已失效），该推荐已过期；现行可用的航母计算器有 NEWP（newp.io/fc-calculator，服务三态+跳跃+氚耗、纯前端可分享，服务数值 2026-10-21 核对）、Wanderer's Toolbox（含月/年/3 年/5 年预算）、PTN Carrier Calculator、cmdralexxxa（GitHub Pages），航线氚耗用 Spansh Fleet Carrier Router；真实周账单以游戏内 Codex（Commander → Stats → Fleet Carriers）为准。NEWP 氚耗公式 `5 + 距离 × (25,000 + 货物 + 油箱氚) ÷ 200,000` 向上取整、暂停服务仍计入质量。

**修改**：
- `wiki/fleet-carriers.md`：替换已关停的 CMDRs Toolbox 推荐；新增「航母计算工具（维护费 / 氚耗 / 购买成本）」节，列出 4 个计算器 + Spansh Router + 游戏内 Codex，附公式、关停提示与「以游戏内账单为准」。
- `wiki/tools-and-resources.md`：新增「舰队航母计算工具」节与同样 5 个链接，标注 CMDRs Toolbox 关停。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §47「航母计算器 / 航母维护费计算器」双向词条，含工具清单、网址、公式与交叉引用。
- `wiki/index.md`：`fleet-carriers`、`tools-and-resources` 摘要补「航母计算器」检索词。

**未改动**：服务安装费/维护费数值表、计算公式数值本身。

**备注**：bot 回复中「没有该功能」指其自身指令（航母状态/HGE/全配件），不是资料库缺内容；本批补的是知识层。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] carrier-service-refund | 补航母服务卸载退款口径并修正术语表矛盾

**操作类型**：用户问「航母服务拆除以后退钱吗」。

**核实**：`fleet-carriers.md`「服务管理」此前只有安装/卸载/暂停须在航母 Administration 星系进行、暂停与卸载区别，没有退款说明。外部核对：Fandom Fleet Carrier Outfitting / Shipyard 服务页（2026-07-29 更新）明确 `Refund amount if service is removed: FULL refund (Does not include already paid maintenance fees)`；Frontier 论坛实测帖（JonSatriani 2021-09）称在 carrier admin 星系卸载可选服务得 100% 退款；PTN 与 camenecium 指南同样说明卸载可退全额安装费、暂停只降维护。另发现术语表「航母退役」中文写「已安装服务不退款」而英文写「plus all installed services」，自相矛盾；退役时已装服务是否退款各来源说法不一（NEWP 说含已装服务、论坛/PTN 说需手动卸载才拿回），按存疑处理。

**修改**：
- `wiki/fleet-carriers.md`：服务管理段补「卸载退款」条——全额退安装费（100%）、不含已付维护费、暂停不退款、退役前先卸载服务。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §46「航母服务卸载 / 航母服务拆除」双向词条；修正「航母退役」中英文矛盾，改为「各来源说法不一，建议先手动卸载服务」。
- `wiki/index.md`：`fleet-carriers` 摘要补「服务卸载全额退安装费（不含已付维护费）/暂停不退款」。

**未改动**：服务安装费/维护费数值表、退役扣费数值（1.25 亿手续费、2.5 亿欠费阈值）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] heatmap-retrieval | 补「探索热力图」检索层（bot 曾找不到）

**操作类型**：用户反馈「之前问 bot 热力图他找不到这个」，其中「这个」即上条补的 EDAstro 词条。

**核实**：全库（含术语表、`index.md` 摘要、正文）此前均无「热力图 / heat map」任何命中，bot 无内容可召回；但 EDAstro 官网 `mapcharts/galaxy.html` 明确提供 Visited Systems 的 Indexed / Logarithmic Heat Map、Region/Sector 叠加、10+/20+ per 10 ly 筛选与 Exploration Saturation 图，`mapcharts/descriptions.html` 说明按玩家上报星系数为像素着色，`mapcharts/video.html` 提供每周更新的延时热力图视频（带衰减 / 衰减+累计）。该类图非游戏内功能、非 Frontier 官方。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §45「探索热力图」双向词条，写明 EDAstro 来源、Indexed/Logarithmic 两种、叠加/筛选/探索饱和度、延时视频、三个官网链接，以及「只反映上报密度、不等于真实探索度」。
- `wiki/tools-and-resources.md`：EDAstro 工具表与详解补热力图关键词；新增「探索热力图」独立详解条（含三个链接与口径说明）。
- `wiki/exploration.md`：「日志与景点」补第三方探索热力图提示与交叉引用。
- `wiki/index.md`：`tools-and-resources` 与 `exploration` 摘要补「探索热力图 / visited-systems heat map」检索词。

**未改动**：游戏内星系图（[[galaxy-map]]）与其他第三方工具条目。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-09] edastro-glossary | 补 EDAstro 术语表词条

**操作类型**：用户提出「edastro」。

**核实**：EDAstro 此前只在 `tools-and-resources.md:297/312/315`（工具表 + 参考站点详解）与 `index.md:81`（tools-and-resources 摘要）出现，`abbreviations.md` / `raw/glossary-zh-en.md` 均无词条，bot 查询 EDAstro 只能命中工具表、查不到定义。外部核对官网 About / Data Sources / API Details 页：站名 Elite Dangerous Astrometrics 由 CMDR Orvidius 维护，Astrometrics 取《星际迷航：航海家号》「星图测绘」之意而非天文学 Astrometry；约 2.08 亿星系、公开 API（限速 100 次/15 分钟）、数据来自 EDDN / EDSM 玩家上报、可能不完全准确；同时托管 GEC 社区 POI 目录。

**修改**：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 新增 §44「第三方工具」双向词条 **EDAstro / 精英危险天体测量 (Elite Dangerous Astrometrics)**，写明交互式银河图/图表、Galactic Records、旅行史视频生成器、2.08 亿星系数据库与 API、EDMC / EDDiscovery 上报、非官方与数据准确性提示，并带出 GEC 身份与 `tools-and-resources.md` 交叉引用。

**未改动**：`tools-and-resources.md` 正文、`index.md` 摘要（已含 EDAstro/GEC 关键词）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] new-fruit-orchard | 确认「新果子园」= 脑树农场并补词条

**操作类型**：用户问「新果子园有没有」，经确认社区口径为**脑树农场**。

**核实**：此前资料库只在 `engineering.md:326` 以否定句出现一次（「不是『新果子园』或水晶碎片点」），外部公开资料（巴哈姆特《果子園指南》等）未使用「新果子园」一词、只分别称「果子園」（水晶碎片）与「腦樹農場」；用户确认后按社区口径定案：新果子园 = Brain Tree 脑树农场（近 Bubble 坐标点位），旧果子园 = HIP 36601 / Outotz LS-K D8-3 水晶碎片路线。

**修改**：
- `wiki/engineering.md:326`：否定句改为「这张脑树点位图就是社区说的『新果子园』（与旧果子园水晶碎片路线相对）」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§43「果子园」条目改为分旧/新两种；新增「新果子园 / New Fruit Orchard (Brain Tree farm)」独立双向词条，写明 Synuefe / HR 3230 / 35 G. Carinae 等距 Sol 约 418–461 ly 点位、按坐标直飞、Flak 打树冠释放 Phloem Excretion、Biological Signals 为旧机制。
- `wiki/index.md`：`engineering` 摘要补「旧果子园水晶碎片 / 新果子园脑树农场」检索词。

**未改动**：坐标表、刷取流程、材料数据。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] fruit-terms-two-meanings | 「果子」补充脑树果实含义

**操作类型**：用户纠正「果子不只是水晶碎片还有脑树的果子」。

**核实**：上一批 §43 词条把「果子」单一映射为水晶碎片，漏了社区也用「果子」指 Brain Tree 树冠上打下来出 Phloem Excretion（G4 原始材料）的果实；`engineering.md:354` 已写明 Flak 打树冠释放 Phloem Excretion、按坐标直飞刷取，但没点明这也是「果子」所指。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§43「果子」改为两种所指——① 水晶碎片（Crystal Shards）；② 脑树的果实（Flak 打树冠释放 Phloem Excretion），需按上下文区分；「果子园」改为可指两类点位，本库「旧果子园」仍专指水晶碎片历史路线，脑树点统一称「脑树 / Brain Tree 农场」。
- `wiki/engineering.md`：脑树节加「果子口语歧义」提示块。
- `wiki/index.md`：`engineering` 摘要补「社区『果子』也可指脑树果实」检索词。

**未改动**：坐标表、刷取流程、材料数据。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] fruit-terms | 补「果子 / 果子园」社区简称词条

**操作类型**：用户问「果子/果子园这些简称有加入么」。

**核实**：`engineering.md:293/359`、`index.md:68`、`materials-trading.md:154`、`materials.md:18`、`signal-sources.md:115` 已在正文使用「旧果子园」指 HIP 36601 / Outotz LS-K D8-3 的水晶碎片历史路线；`ed.winfxk` 词库 ID 45「元素起步」也提到「老东西一般习惯去果子园刷」。但 `abbreviations.md` / `raw/glossary-zh-en.md` 均无「果子」「果子园」词条，bot 查询这些简称时检索不到定义。社区（巴哈姆特 2024 攻略）也以「果子园」指 Raw Material Farming。

**修改**：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 新增 §43「社区刷材料简称」双向词条两条：
- **果子** = 水晶碎片（Crystal Shards）社区俗称，可射击掉落 G4/G5 原始材料，也泛指其刷取点；正式名 Crystal Shard。
- **果子园** = 水晶碎片刷材料点位，尤其「旧果子园」HIP 36601 / Outotz LS-K D8-3；旧版 DSS 生物信号已失效、现行按坐标直飞；与 Brain Tree 脑树农场是不同类型材料点，勿混为一谈。「新果子园」社区指向不一，不采用。

**未改动**：正文页面、坐标表、水晶碎片材料数据。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] high-value-ore-max-range | 补高价值矿最高价值范围

**操作类型**：用户问「除了提供银河均价能不能提供最高价值范围」。

**核实**：`mining.md` 地表热点表本就有「表内均价 / 最高 (Cr)」列（社区统计成交价，来源 Frontier 论坛 Rhino Surface Hotspot list，经 Fandom `Miner` 转载），只是检索层未把最高值显式列出；环带核心矿表只有 GAP，没有可靠的最高成交样本。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§42「高价值矿」词条补「最高价值范围」——Iridium / Periclase Dunite / Thortveitite → 1,038,104、Monazite 268,661 → 865,908、Rhodplumsite 187,921 → 826,249、Alexandrite 229,207 → 714,088、Grandidierite 213,547 → 571,800、Serendibite 188,438 → 570,948 Cr/t；并注明约 **57 万–104 万 Cr/t**、来自需求叠加或偏远高价站、非保底价，环带核心矿无可靠最高样本。
- `wiki/mining.md`：价格观察段补同口径的「最高价值范围」条目，保留需求叠加（Investment / Civil Liberty / Pirate Attack）说明。
- `wiki/index.md`：`mining` 摘要补最高价检索词。

**未改动**：GAP 数值、地表「表内均价/最高」原表、HGE 材料表。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] high-value-ore-by-method | 高价值矿按采矿方式区分并说明效率差异

**操作类型**：用户指出「高价值矿物应该区分采矿方式，因为不同采矿方式的获取效率不一样」。

**核实**：`mining.md` 环带表已用「核 / 激」标出每种矿可用的采矿方式与环类型（Platinum 为 Metallic 核+激、LTD 为 Icy 核+激、8 种核心矿为核-only 等），地表表与「采矿船推荐」也有 Rhino 钻机 / Type-11 的效率说明，但 §42「高价值矿」词条与「价格与收益观察」此前把高价值矿列成一张平铺清单，只看单价、不体现采矿方式与吨/小时差异，容易误导（高单价核心矿单位时间吨数低，稳定激光采矿长期刷钱常更优）。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§42「高价值矿」词条改写为按三种采矿方式分组——① 核心爆破（Seismic Charge，单价最高但单位时间吨数低）；② 激光/次表层（Platinum、LTD，单价较低但吨/小时稳定）；③ 地表钻机（Rhino + Mining Rig，多钻机并行但部署繁琐、未必优于成型环带矿船）；并注明同一矿可多种方式获取、价格口径不可直接比较。
- `wiki/mining.md`：价格观察段按上述三类重组，保留具体 GAP / 社区均价，并补「同一矿不同方式效率与价格口径不同」。
- `wiki/index.md`：`mining` 摘要加入「高价值矿按采矿方式区分效率」检索关键词。

**未改动**：GAP / 社区均价数值、环带与地表矿物表、HGE 材料表。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] high-value-ore-gap | 补「高价值矿」价格检索层并纠正与 HGE 混淆

**操作类型**：用户提供新修订建议（记事本 2026-12-08 18:02:38）——bot 回答「高价值矿（HGE）的价格这次资料没有直接给出可确认数值」被判为内容错误，「可能需要添加商品银河均价」。

**核实**：
- **数值本来就在库**：`mining.md:85–119` 环带矿物表、`mining.md:124–159` 地表热点表逐项列出银河均价（GAP），`mining.md:165–166` 直接给出高价值矿 GAP（Alexandrite 217,277 / Monazite 200,975 / Musgravite 198,613 / Grandidierite 197,292 / Void Opals 135,214）与地表社区均价（Monazite 268,661 等）；`commodities.md` 261 种标准商品含 GAP；`raw/commodities/_index.json` 404 种商品含 GAP。属 **bot 检索未命中**，不是资料缺失。
- **bot 把两个概念混为一谈**：HGE = High Grade Emissions（高等级排放信号）是 **G5 制造材料**信号源，没有商品价格；`ed.winfxk` 词库把「高价值矿」（ID 96）与「hge」（ID 93）分列两条，前者是矿产品清单。bot 写成「高价值矿（HGE）」是错误等同。
- 术语表原来没有「高价值矿」独立词条，只有 Deep Core 里顺带提到「高价值矿物沉积」。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §42「高价值矿 / High-value minerals」双向词条，按 ed.winfxk 词库列出核心矿 8 / 地表矿 9 / 其他 2 种，明确**不是 HGE**，给出 GAP 示例并指向 commodities.md 与 mining.md。
- `wiki/mining.md`：价格观察段补一条「高价值矿不是 HGE」及 GAP 数据源说明。
- `wiki/index.md`：`mining`、`commodities` 两条摘要补入高价值矿名称与具体 GAP 数值作为检索关键词。

**未改动**：现有 GAP 数值、HGE 材料表、商品目录数据。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] torval-slave-discount | 厘清托瓦尔「奴隶折扣」的 PP1/PP2 口径

**操作类型**：用户追问「Zemina Torval好像有某种奴隶折扣？」，复核上一批写的「无公共效果」是否过绝对。

**核实**：确实存在三种易混说法，须分开：
1. **PP 1.0 公共效果（真实但已旧）**：领地内 Imperial Slaves 与矿石 **−10% 购买折扣，无需宣誓**。2015 年 Frontier 论坛与 Reddit 均有玩家实测（「Imperial Slaves in her control systems are the cheapest… 10% discount… no pledge needed」）。
2. **PP 2.0 现行**：官方 4.0.19.01、Fandom `Discounts` 生效列表、Fandom `Powerplay`、INARA 指南均**无**托瓦尔的购买折扣条目。社区 2025-11 Reddit 仅报告「Torval territories produce higher quantities of Imperial Slaves」——产量/供应提升，不是购买折扣，未经官方证实。
3. **宣誓福利（已在库）**：+45%（INARA 口径）/+50%（Fandom 口径）帝国奴隶利润，Rank 100 满级、需宣誓，不是折扣。

另核实 Frontier 论坛 Pask 的 PP2 非宣誓效果清单把 Nakato Kaine 写成 +20% 兑赏金，但同论坛 Ian Doncaster 明确说 Kaine 是「+20% for followers, +0% for everyone else」，故 Kaine「无公共效果」维持不变。

**修改**：`wiki/powerplay.md` — 说明区总览把 Torval 从「三个没有」改为「无已确认现行公共效果，但有 PP1 旧折扣与社区产量报告」；Torval 行改为区分上述三点。`wiki/index.md` 检索关键词同步。

**未改动**：宣誓福利数值、其他势力、装备与经济页面。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] powerplay-public-effects | 补领地公共效果缺口并明确三个势力无公共效果

**操作类型**：用户提供 12 势力领地公共效果清单并指出「这里有不少没有记载的」。

**核实**：
- 官方 4.0.19.01 更新说明只列 3 项公共效果（Aisling 帝国奴隶/毒品违禁、Archon 黑市强制开放、Antal Fortified/Stronghold 关闭黑市）；Fandom `Powerplay` 的 Power Benefits 表只列宣誓福利；INARA Powerplay 2.0 指南同样只列宣誓福利。
- Fandom `Discounts`（Active Discounts，Powerplay-related）另列两项生效中的公共折扣，此前资料库漏记：**Denton Patreus** 领地内 Imperial Eagle/Courier/Clipper/Cutter **−10%**（所有空间站）；**Edmund Mahon** Fortified/Stronghold 星系 Cargo Rack / Hull Reinforcement Package **−20%**（守护者 HRP/护盾强化包显示但不适用）。
- **Zemina Torval、Felicia Winters、Nakato Kaine** 在官方更新说明、Fandom `Powerplay`/`Discounts`、INARA 指南均无公共效果记录，其福利全部需宣誓，属实「无公共效果」，不是资料库遗漏。NamuWiki 的相关「Faction Buff」是 PP 1.0 旧数据，不采信。
- 结论：12 势力中 9 个有已记录公共效果，3 个没有。

**修改**：`wiki/powerplay.md` 在说明区新增「哪些势力有公共效果」总览；为 Patreus、Mahon 补齐此前漏记的公共折扣行；为 Torval、Winters、Kaine 补「无」行并注明不是遗漏。`wiki/index.md` 摘要补入公共效果检索关键词（赏金凭证 +20%/+40%、Imperial 船只 −10%、Cargo Rack/HRP −20%、飞船模块 −15%、黑市开/关、毒品违禁；三势力无）以便 bot 检索命中。

**未改动**：宣誓福利数值、模块解锁顺序、活动列表、其他页面。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-08] special-gear-terms | 补齐特殊命名装备的术语表词条

**操作类型**：用户追问「Sirius Heat Sink 有入库吗」后扩展（「应该是还有其他的东西也是这种有特殊名字的」）。

**核实**：`Sirius Heat Sink Launcher` 以英文名记录在 `unlockables.md:37`，`engineering.md:124` 有中文说明，`index.md:80` 有检索关键词，但术语表无独立词条。系统扫描 `unlockables.md:29–42` 特殊装备表与守护者/Powerplay 装备后，确认以下 8 个带特殊名字的装备在 `abbreviations.md` / `raw/glossary-zh-en.md` 均无独立词条：Sirius AX Missile Rack、Azimuth Enhanced AX Multi-cannon、Sirius Heat Sink Launcher、Engineered Detailed Surface Scanner V1、Engineered Frame Shift Drive（非 SCO）、Engineered Seeker Missile Rack、Modified Guardian Gauss Cannon、Bobblehead。Modified Mining Laser、Remote Release Flechette、Shock Cannon、抗腐蚀货架、Meta Alloy HRP、Enzyme 导弹架、改良守护者等离子/破片炮、Prismatic/Pacifier 等已有词条，未重复添加。

**修改**：
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §41「2026-12-08 补充（特殊命名装备）」，双向同步 8 个词条（中英释义对应），中文译名沿用正文已有用法（天狼星 AX 导弹架、Azimuth 强化 AX 多管机炮、天狼星散热片发射器、预改详细表面扫描仪 V1、预改 FSD（非 SCO）、预改制导导弹挂架、改良守护者高斯炮、摇头娃娃）。
- `wiki/unlockables.md`、`wiki/anti-xeno.md`：Sirius 散热片数字加基准说明——stock 2 发 → 预改 4 发，较 stock +2、较自行 G5 改造（约 3 发）+1，消除「多一发 / +2 发」的表面矛盾。（已被 `online-verify-exchange-and-heatsink` 取代：实际 stock 3 发 → Sirius 5 发，自行 G3 Ammo Capacity 4 发。）

**未改动**：其他装备数值、机制与解锁条件。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] traditional-to-simplified | 清理正文繁体字残留

**操作类型**：用户追问 bot 回答为何是繁体（「繁体字是bot的问题还是什么地方有繁体字」）。

**核实**：严格繁体字形扫描全库后确认——用户所贴回答中的「散熱片発射器、預改版本、優於、彈藥量、數據、導彈、鎖定、發射、無效、來源」等词，资料库正文均为简体，且「発」是日文汉字，资料库无此写法：属 **bot 输出环节**转繁体，不是资料库内容。但扫描同时发现资料库正文确有 7 行繁体残留：`trade-optimization.md` 6 行（本節/類型/無/入門/導航信標/鎖定攻擊）、`source-ed-steam-beginner-guide.md` 1 行（重傷爆船）。

**修改**：上述 7 行改为简体。保留的繁体均为原文性质：`commodities.md` 4 行游戏内商品中文描述原文、Steam 教程原文标题《精英危機四伏：奧德賽新手CMDR圖文教學2026版》（5 处引用/来源字段）、`colonization-audit.md` 的 Fandom 中文 URL。

**未改动**：数值、机制、原文标题与商品描述。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] spansh-loot-finder-remove | 移除 Spansh「掠夺品定位器 / Loot Finder」不实条目

**操作类型**：事实纠错（用户追问「掠夺品定位器这个是什么」）。

**核实**：查证 Spansh 官网 `https://spansh.co.uk/` 当前工具列表——Route Planners 为 Neutron Plotter、Galaxy Plotter、Road to Riches、Fleet Carrier Router、Expressway to Exomastery、Colonisation Plotter、Engineer Plotter、Trade Planner；Search 为 Systems / Bodies / Stations。**没有 Loot Finder**。「掠夺品定位器（Loot Finder）」是旧词条遗留的错误信息；上一批按修订建议补全 Spansh 功能时未逐项核实就保留，属操作失误。

**修改**：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 的 Spansh 词条与 `wiki/new-player-guide.md` 的 Spansh 工具行，删去「掠夺品定位器 / Loot Finder」，按官网重写为 Neutron Plotter（社区常称 Neutron Router）、Galaxy Plotter、Trade Planner、Road to Riches、Expressway to Exomastery、Colonisation Plotter、Engineer Plotter、Fleet Carrier Router、Systems/Bodies/Stations 搜索。全库已无「掠夺品定位器」「Loot Finder」残留。

**未改动**：其他工具描述、数值与机制。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] revision-notes-4 | 按修订建议记事本补激光 PD 消耗与 Spansh 功能

**操作类型**：用户提供的修订建议记事本（`修订建议记事本-ec7bc5a4d1410ca2.md`，4 条）。

**逐条核实与处理**：
1. 「缺失采矿机间隔」——资料库**已有**：`mining.md:65` 写了钻机需约 75 m 间距，`index.md:71` 摘要、`abbreviations.md:62/743`、`raw/glossary-zh-en.md:368` 也都有。属 bot 回答未引用到，资料库无需改。
2. 「pesco是什么鬼简写」——全库扫描 **0 处** PESCO，是 bot 回答里自造的简写，资料库无需改。正式名为预改造 SCO FSD（Pre-Engineered SCO FSD），无 PESCO 简写。
3. 「除了热负荷还有pd消耗」——术语表三种激光词条只写了热负荷/功耗，未写 PD 消耗；`modules-weapons.md` 表格有 PD 消耗列但 bot 引用的是术语表。已按 1 级固定规格补入：光束激光 1.94 MW（三类最高）、爆发激光 0.25 MW、脉冲激光 0.30 MW。
4. 「Spansh 功能描述写少了」——术语表只写中子星路线/财富之路/掠夺品定位器三项。已补全为中子星路线、贸易路线、财富之路、殖民搭桥、舰队航母路线、掠夺品定位器、星系/天体搜索。

**修改**：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 的三种激光与 Spansh 词条（中英释义同步）；`wiki/new-player-guide.md` 的 Spansh 工具行同步补全功能列表。

**未改动**：数值表格、机制、其他页面。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] mass-manager-cn-name | Mass Manager 译名改为「质量管理器」

**操作类型**：用户指定译名（「Mass Manager（质量优化）改为质量管理器」）。

**核实**：全库正文与术语表共 10 行、13 处「质量优化」（术语表独立词条、Deep Charge 词条内引用、实验效果表、engineering / fsd-technology 正文、index 摘要）。`engineering-audit.md` 仅含英文 Mass Manager，无中文旧译，未动。

**修改**：上述 10 行全部改为「质量管理器」，含 `wiki/abbreviations.md`、`raw/glossary-zh-en.md` 的术语表镜像。全库已无「质量优化」残留（历史日志按规则不重写）。

**未改动**：英文原名 Mass Manager、缩写、数值、材料、机制。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] fsd-experimental-retrieval | 修复 FSD 魔改推荐漏提 Deep Charge 的检索缺口

**操作类型**：bot 查询暴露的检索层修复（群内问「FSD魔改推荐」，回答只提 Mass Manager 未提 Deep Charge）。

**核实**：资料库并非没有 Deep Charge——`engineering.md:31` 写了「G4 及以上 Mass Manager、G3 及以下 Deep Charge」，`abbreviations.md:954` / `raw/glossary-zh-en.md:579` 有词条，`engineering-experimental.md:170` 有属性表。但正文把它标为「旧 manifest 原文」、`index.md` 的 engineering / fsd-technology 摘要均无该关键词，检索时容易被降权或漏召回。按「bot 查询暴露缺口→修检索层」的约定处理。

**修改**：
- `wiki/engineering.md`：FSD 段改为明确的实验效果二选一——Mass Manager（质量优化，最优质量 +4%、不增单跳燃料，Class 5+ 标准）与 Deep Charge（深度充能，单跳最大燃料 +10%、功耗 +5%，Class 2–4 换 <1% 极限单跳、油耗更高）；列出两者相同材料并指向 [[engineering-experimental]]。
- `wiki/index.md`：engineering 摘要补「FSD 二选一：Mass Manager 质量优化 / Deep Charge 深度充能」，fsd-technology 摘要补两个实验效果关键词。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：Deep Charge 词条口径由按工程等级（G4/G5）统一为按模块尺寸（Class 2–4 / Class 5+），并保留旧资料说法作注。

**未改动**：工程数值、材料需求、机制与 SCO FSD 相关说明。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] odyssey-mission-first | 补记「任务常是腿子材料最快来源」口径

**操作类型**：事实补充（用户提出「很多材料的最快获取方式实际上是做任务」）。

**核实**：全库扫描后确认原「获取路线」只把任务写成「稳定途径」（`odyssey-materials.md:567`），未强调速度。独立查证 Frontier 论坛《Everything We Know about Engineers and Materials in Odyssey》：Power Regulator 任务奖励「likely faster and more reliable」、Schematic「fairly common as mission rewards」；社区指南亦称做两个地面任务可拿齐升级材料本体，仅少数配方/派系数据不在奖励池内。

**修改**：
- `wiki/odyssey-materials.md`：「4. 任务奖励」新增引用块，明确任务常比反复 relog 刷容器/端口更快，典型材料为 Power Regulator、Suit/Weapon Schematic、Biochemical Agent / Lazarus 等高价值违禁品及部分 Data，并提示接任务前先看奖励；「刷取优先级」推荐顺序改为任务板优先（原 5 条顺延为 6 条），「来源」补论坛信源。
- `wiki/index.md`：`odyssey-materials` 摘要补检索关键词「任务奖励常为最快途径」。

**未改动**：材料表、工程师解锁条件、数值与 relog/Impact Site 等既有机制；`wiki/log.md` 历史条目。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch27 | 工程/采矿/任务页补译与两处译名统一

**操作类型**：中文化（用户「继续汉化吧」）。

**核实**：术语表已有译名的通用词在正文仍写英文；另发现两处译名不一致——`mining.md` 写「地震炸药 / 磨料爆破器」，术语表为「震波装药发射器 / 磨蚀激光」。行星矿物扫描仪无独立词条。

**修改**：
- `wiki/engineering.md`：Frame Shift Wake Scanner → 尾流扫描仪；Collector Limpet Controller → 收集型无人机控制器；Guardian FSD Booster → 守护者FSD增强器（含半角括号统一为全角）；Nanite Torpedo Launcher → 纳米鱼雷发射器；2 个标题半角括号统一为全角。
- `wiki/exploration.md`：Expanded Probe Scanning Radius → 扩大探针扫描半径。
- `wiki/mining.md`：地震炸药 → 震波装药发射器、磨料爆破器 → 磨蚀激光；Planetary Mineral Scanner → 行星矿物扫描仪；Multi Limpet Controller → 多用途无人机控制器。
- `wiki/missions.md`：Hatch Breaker Limpet → 破舱无人机。
- `wiki/fsd-technology.md`：Corrosion Resistant Cargo Rack → 抗腐蚀货架；Collector Limpet → 收集无人机。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§40 新增「行星矿物扫描仪 / Planetary Mineral Scanner」词条，双向同步。

**未改动**：专有名词、材料/商品名、UI 字段、数据表格、数值与机制；UI 按钮（Prepare for mineral collection）保留英文。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] nsp-original-mark | 显著星体现象所有出现处补标英文原文

**操作类型**：用户要求「标注原文」（「Notable Stellar Phenomena 要标注原文」）。

**核实**：正文 3 处（`alien-species.md`、`celestial-bodies.md` 标题、`signal-sources.md`）已在中文译名后括注 Notable Stellar Phenomena；术语表/缩写表的中文列仍有 5 处只写中文（NSP 条目 1 处 + Research Limpet 控制器/无人机各 2 处，含镜像）。

**修改**：`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 共 5 处中文释义补为「显著星体现象（Notable Stellar Phenomena）」/「显著星体现象（Notable Stellar Phenomena，可扫 Codex 的持久信号源）」。终检确认全库每一处「显著星体现象」都紧邻英文原文。

**未改动**：中文译名本身、缩写 NSP、英文原名、数值与机制。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch26 | 正文补译与「中文在前」写法收尾

**操作类型**：中文化（用户「提交一下，然后继续」中的「继续」）。本批不新增术语词条——所用译名均已在标题、正文或术语表中出现。

**修改**：
- `wiki/alien-species.md`：Notable Stellar Phenomena（NSP）补中文「显著星体现象」（用户上一轮确认的译名）。
- `wiki/alien-sites.md`：2 处 Thargoid Surface Site → 「地表遗迹（Thargoid Surface Site）」（标题已译，正文补齐）。
- `wiki/anti-xeno.md`：相关页面摘要里的 Thargoid Surface Site、Spire、Titan 墓地 → 「地表遗迹、尖塔、泰坦墓地」。
- `wiki/bounty-hunting.md`：Compromised Nav Beacon（CNB）→ 「受干扰导航信标（Compromised Nav Beacon，CNB）」。
- `wiki/celestial-bodies.md`：Ringed star、Water giant 改为「中文（英文）」顺序（带环恒星、水巨）。
- `wiki/engineering-experimental.md`：Target Lock Breaker（锁定破坏者）改为「锁定破坏者（Target Lock Breaker）」。

**未改动**：专有名词、材料/商品名、UI 字段、数据表、数值与机制；`wiki/log.md` 历史条目。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] nsp-cn-name-revert | NSP 译名回退为「显著星体现象」并统一 Research Limpet 词条

**操作类型**：用户指定译名（「我觉得是显著星体现象更好」），回退上一批的间接依据改动。

**核实**：上一批把 NSP 从资料库原有的「显著星体现象」改为「显著恒星现象」，依据是 Research Limpet 词条释义里的顺带用法；但 ed.winfxk lexicon 三份文件均无 NSP 条目，该依据并非更高优先级口径。用户判定「显著星体现象」更好，故回退。

**修改**：`wiki/celestial-bodies.md`（NSP 标题）、`wiki/signal-sources.md:120`、`wiki/abbreviations.md`（NSP 条目 + Research Limpet 控制器/无人机 2 条）、`raw/glossary-zh-en.md`（Research Limpet 2 条），共 7 处「显著恒星现象」→「显著星体现象」。全库已无「显著恒星现象」残留。

**未改动**：`wiki/log.md` 历史条目（含上一批的改动记录）按规则不重写，只追加本条；英文原名 Notable Stellar Phenomena 与缩写 NSP 不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] fuel-limpet-cn-name | Fuel Transfer Limpet Controller 统一为「燃料传输无人机控制器」

**操作类型**：用户指定译名（「燃料传输无人机控制器」）。

**核实**：资料库原有两种译名并存——`abbreviations.md`、`raw/glossary-zh-en.md`、`modules-optional.md` 标题、`ship-operations.md` 写「燃料传输**型**无人机控制器」；`modules.md`、`engineering-blueprints.md` 写「燃料传输无人机控制器」。按用户指定统一为后者。锚点扫描确认无链接指向该标题，改标题安全。

**修改**：上述 4 处「燃料传输型无人机控制器」→「燃料传输无人机控制器」。`Fuel Transfer Limpet`（无人机本体）的「燃料传输无人机」译名不变。

**未改动**：数据表内模块名、EDSY 缩写、数值与机制；`wiki/log.md` 历史条目。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch25 | 信号源/操作类通用术语中文化与标题格式统一

**操作类型**：中文化（用户「继续中文化吧」）。沿用既有口径：通用英文首次出现补中文并保留英文括注，专有名词 / UI 按钮 / 数据表 / 缩写保留英文；术语表已有译名优先。

**核实**：全库扫描后，剩余可中文化的通用英文集中在信号源类型、飞船操作模块名与少量「英文在前、中文括注在后」的标题。术语表已有译名：非人类信号源、尖塔、质量锁定系数、显著恒星现象（Research Limpet 词条）、守护者纳米鱼雷、燃料传输型无人机控制器、护盾电池库、守护者FSD增强器。弱信号源、强信号源、纳米鱼雷发射器无独立词条。

**修改**：
- `wiki/signal-sources.md`：Strong Signal Source → 强信号源（2 处）、Weak Signal Source → 弱信号源、Non-Human Signal Source → 非人类信号源（NHSS）、Notable Stellar Phenomena → 显著恒星现象（NSP，与术语表口径一致）。
- `wiki/ship-operations.md`：Fuel Transfer Limpet Controller → 燃料传输型无人机控制器、Shield Cell Bank → 护盾电池库、Armour Pierce Rating / Armour Hardness → 穿透评级 / 装甲硬度；4 个标题统一为「中文（英文）」：货舱门、丢弃、舰载战斗机、质量锁定相关。
- `wiki/anti-xeno.md`：Guardian Nanite Torpedo → 守护者纳米鱼雷、Nanite Torpedo Launcher → 纳米鱼雷发射器（并去掉嵌套括号）。
- `wiki/trade-optimization.md`：Guardian FSD Booster → 守护者FSD增强器。
- `wiki/celestial-bodies.md`：Helium gas giant → 氦气巨（中文在前）；NSP 标题改为「显著恒星现象（Notable Stellar Phenomena，NSP）」。
- `wiki/alien-sites.md`、`wiki/mining.md`、`wiki/supercruise-hyperspace.md`：地表遗迹、尖塔、泰坦墓地、映射采矿、泰坦拦截等标题统一为「中文（英文）」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§40 新增弱信号源、强信号源、纳米鱼雷发射器 3 个词条，双向同步。

**未改动**：专有名词（Thargoid、Titan、Odyssey）、蓝图名、UI 字段、材料/商品名、数据表与数值。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] dss-cn-name | 统一「详细地表扫描器」变体并扩写 DSS 完整释义

**操作类型**：用户追问 DSS 完整中文翻译后继续完善（「继续」）。

**核实**：全库扫描发现 4 处变体译名「详细地表扫描器」（`exploration.md:10/47`、`exobiology.md:10/19`），与术语表「详细表面扫描仪」不一致。术语表两个镜像各有 2 条 DSS 词条，释义均偏简略（仅提探针与 POI），未覆盖使用条件、效率奖励、数据层级与工程数值。

**修改**：
- `wiki/exploration.md`、`wiki/exobiology.md`：4 处「详细地表扫描器」→「详细表面扫描仪」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：两处 DSS 词条统一扩写为完整释义——探针测绘行星表面与环带、永久显示 POI/生物信号/资源热点；仅超巡分析模式、减速到低/最低超巡速度发射、90% 覆盖自动补全、效率奖励；数据价值层级；Class 1 可选模块需自装；常规蓝图 Expanded Probe Scanning Radius 与预改 V1 探针半径 40（stock 20 / G5 30）。英文释义同步对应。

**未改动**：缩写表 DSS 简写索引、数据表字段、数值与机制；`wiki/log.md` 历史条目。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] honk-cn-name | Honk 统一译名为「发现扫描」

**操作类型**：用户指定译名（「把 honk 改为发现扫描吧」）。

**核实**：全库 Honk 出现在 7 个正文文件 + 2 个术语表镜像。此前 `wiki/exploration.md:45` 写作「Honk（发现扫描）」，`wiki/abbreviations.md` 与 `raw/glossary-zh-en.md` 的发现扫描仪/全光谱星系扫描器释义用 Honk，且无独立词条。另有审计报告与历史日志提及 Honk，按规则不改。

**修改**：
- `wiki/exploration.md`：5 处 Honk → 发现扫描；首句改为「发现扫描（Honk）」并删去重复的英文词源句。
- `wiki/ship-operations.md`：流程表与步骤里的 Honk →「发现扫描（Honk）」/「发现扫描」。
- `wiki/celestial-bodies.md`、`wiki/exobiology.md`、`wiki/index.md`：工具链写法 Honk/FSS/DSS → 发现扫描/FSS/DSS。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：发现扫描仪与全光谱星系扫描器中文释义里的 Honk → 发现扫描（英文释义列保留 Honk）；§40 新增「发现扫描 / Honk」词条，双向同步。

**未改动**：英文释义列与首次出现括注中的 Honk（保留英文原文）；`wiki/log.md` 历史条目、audit 报告；数值与机制。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch24 | 收尾：缩写表与蓝图页遗留译名统一

**操作类型**：中文化收尾（用户「继续」）。

**核实**：全库终检发现两处遗留不一致——`abbreviations.md` 缩写表 KWS 释义仍为旧译「击杀授权扫描仪」（全库其余为「赏金扫描仪」）；`engineering-blueprints.md` 有 3 处简写「表面扫描仪」（术语表全称为「详细表面扫描仪」）。

**修改**：
- `wiki/abbreviations.md`：KWS 释义「击杀授权扫描仪」→「赏金扫描仪」。
- `wiki/engineering-blueprints.md`：3 处「表面扫描仪」→「详细表面扫描仪」（精确匹配，避免命中已含该词的「详细表面扫描仪」）。

**未改动**：剩余英文均为专有名词、游戏内模块/材料/蓝图名、UI 字段、来源文档名，或已是「英文 + 中文括注」格式，按规则保留。全库已无旧译名「击杀授权扫描仪 / 赏金券扫描仪 / 高能排放 / 绿色气巨」残留。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch23 | 模块三页标题全面中文化（中文在前、英文括注）

**操作类型**：中文化（用户「继续」）。沿用既有口径：章节标题统一为「中文（英文全称，EDSY 缩写）— N 个变体」；表格内游戏内模块名、缩写与数值保持英文不改。

**核实**：三个模块页的二级标题仍有 44 个纯英文标题；术语表逐项已有对应译名（护盾生成器、护盾电池库、自动现场维修单元、船体增强套件、模块加固套件、元合金船体增强、FSD拦截器、各型无人机控制器、客舱、行星车辆机库、舰载机库、护盾增强器、货舱扫描仪、箔条发射器、点防御炮塔、各激光/机炮/加农炮/轨道炮等）。「多用途无人机控制器」无独立词条，按采矿版/行动版功能定译。锚点链接扫描发现 `ships.md:184` 指向 Vessel Hangar 标题，需同步。

**修改**：
- `wiki/modules-optional.md`：25 个标题中文化（护盾生成器、护盾电池库、自动现场维修单元、守护者护盾增强、船体增强套件、模块加固套件、元合金船体增强、守护者FSD增强器、货架、精炼厂、FSD拦截器、实验武器稳定器、收集/探矿/维修/燃料传输/破舱/去污/侦察/研究/多用途无人机控制器、客舱、行星车辆机库、舰载机库、停靠电脑/超巡辅助）。Fuel Scoop（ifs，油勺）已有中文，未动。
- `wiki/modules-utility.md`：10 个标题中文化（护盾增强器、赏金扫描仪、尾流扫描仪、货舱扫描仪、脉冲波分析仪、箔条发射器、电子对抗、点防御炮塔、散热片发射器、异形扫描仪/中和器）。
- `wiki/modules-weapons.md`：8 个标题中文化（脉冲激光、爆发激光、光束激光、多管机炮、加农炮、轨道炮、浅层导弹/震波装药、远程释放/酶化导弹）。
- `wiki/ships.md`：`modules-optional#Vessel Hangar（ifh）— 12 个变体` 锚点同步改为 `#舰载机库（Vessel Hangar，ifh）— 12 个变体`。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§40 新增「多用途无人机控制器 / Multi Limpet Controller」词条，双向同步。

**未改动**：表格内模块名、EDSY 缩写、材料/武器名、数值与机制；`wiki/log.md` 历史条目不重写。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch22 | 统一三处译名口径并补译模块/武器页通用英文

**操作类型**：中文化（用户「继续」）。沿用既有口径：通用英文首次出现补中文，专有名词 / UI 字段 / 数据表 / 缩写保留英文；术语表已有译名优先。

**核实**：扫描发现三处正文与术语表口径不一致——`signal-sources.md` 用「高能排放」而术语表为「高规格排放」；`modules-utility.md` 用「赏金券扫描仪」而术语表为「赏金扫描仪」；`engineering.md` 用「表面扫描仪 (DSS)」而术语表为「详细表面扫描仪」。另有一批模块/武器标题与正文首次出现仍写英文，术语表已有对应译名（守护者高斯炮、守护者纳米鱼雷、详细表面扫描仪、时空系切换引擎、质量锁定系数、赏金扫描仪、浅层开采导弹）。「次表层萃取导弹」无词条，按 Titan 救援导弹用途定译。

**修改**：
- `wiki/signal-sources.md`：3 处「高能排放」→「高规格排放」（含标题与来源引用）。
- `wiki/modules-utility.md`：2 处「赏金券扫描仪」→「赏金扫描仪」。
- `wiki/engineering.md`：「表面扫描仪 (DSS)」→「详细表面扫描仪 (DSS)」。
- `wiki/modules-optional.md`：DSS 标题补「详细表面扫描仪（Detailed Surface Scanner，iss）」。
- `wiki/modules-weapons.md`：Guardian Gauss Cannon / Guardian Nanite Torpedo 标题与正文补中文；Sub-surface Displacement Missile → 浅层开采导弹；Sub-surface Extraction Missile → 次表层萃取导弹。
- `wiki/ship-operations.md`：FSD 补「时空系切换引擎」。
- `wiki/supercruise-hyperspace.md`：Mass Lock Factor 标题统一为「质量锁定系数（Mass Lock Factor，MLF）」中英顺序。
- `wiki/trade-optimization.md`、`wiki/upcoming.md`：Kill Warrant Scanner / KWS 补「赏金扫描仪」。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§40 新增「次表层萃取导弹 / Sub-surface Extraction Missile」词条，双向同步。

**未改动**：EDSY 模块数据表、材料/蓝图名、UI 字段、缩写本身保持英文；数值与机制不变。`wiki/log.md` 历史条目中的旧译名按规则不重写。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-07] localize-batch21 | 补译采矿/任务/探索/守护者/工程通用英文，统一 GGG 译名

**操作类型**：中文化（用户「继续」）。沿用既有口径：通用英文首次出现补中文，专有名词 / UI 字段 / 数据表 / 缩写保留英文；术语表已有译名优先。

**修改**：
- `wiki/mining.md`：DSS → 详细表面扫描仪（Detailed Surface Scanner，DSS）；Sub-surface Displacement Missile → 浅层开采导弹；「约 130 ly from Sol」→「距 Sol 约 130 ly」。
- `wiki/missions.md`：Data Link Scanner → 数据链接扫描仪；Source and Return → 取物返回；High Grade Emissions → 高规格排放（HGE）；Fuel Transfer Limpet → 燃料传输无人机。
- `wiki/exploration.md`：High Metal Content → 高金属含量天体。
- `wiki/guardian-technology.md`：3 个 HRP/MRP/SRP 标题中文化，统一为「中文（英文全称，缩写）」顺序。
- `wiki/fsd-technology.md`：Mass Lock Factor 统一为「质量锁定系数（Mass Lock Factor，MLF）」中英顺序。
- `wiki/celestial-bodies.md`：GGG 译名由「绿色气巨」改为「绿色气态巨行星」，与 `wiki/exploration.md`、`raw/glossary-zh-en.md` 第 716 行口径一致。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§40 新增「取物返回 / Source and Return」词条，双向同步。

**未改动**：矿物/材料名、UI 按钮与字段、数据表中的游戏内英文名称、缩写本身保持英文；数值与机制不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] localize-batch20 | 补译正文首次出现的通用英文并同步 5 个新术语

**操作类型**：中文化（用户「继续中文化吧」）。沿用既有口径：通用英文首次出现补中文，专有名词 / UI 字段 / 数据表 / 缩写保留英文。

**核实**：全库扫描后，剩余未译的高价值通用英文多为「术语表已有译名、正文首次出现仍写英文」或「完全无词条」。已确认译名：FSD = 时空系切换引擎、KWS = 赏金扫描仪、ATR = 先进战术反应部队（均见 `raw/glossary-zh-en.md`）；「系统执法舰」在 `wiki/supercruise-hyperspace.md:119` 已有用法；「数据链接扫描仪」在 `wiki/missions.md:51` 已有用法；「超大质量黑洞」在 `wiki/celestial-bodies.md:103` 已有用法。新词无词条：Data Link Scanner、System Authority Vessel、Supermassive Black Hole、Nav Beacon、Compromised Nav Beacon。

**修改**：
- `wiki/engineering.md`：FSD 标题补「时空系切换引擎」；2 处 Data Link Scanner 补「数据链接扫描仪」。
- `wiki/crime-and-punishment.md`：KWS 补「赏金扫描仪」、ATR 补「先进战术反应部队」、System Authority Vessel 补「系统执法舰」。
- `wiki/anarchy-factions.md`：System Authority Vessel 补「系统执法舰」。
- `wiki/celestial-bodies.md`：Supermassive Black Hole 补「超大质量黑洞」。
- `wiki/alien-sites.md`：Data Link Scanner 补「数据链接扫描仪」。
- `wiki/bounty-hunting.md`：Nav Beacon / Compromised Nav Beacon 标题补中文与 CNB 缩写。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：新增 §40「2026-12-06 补充（通用英文中文化）」，双向同步 5 个新术语（数据链接扫描仪、系统执法舰、超大质量黑洞、导航信标、受干扰导航信标）。

**未改动**：蓝图名、模块名、商品/材料名、UI 状态（Wanted）、High/Low Wake 等惯用术语保持英文；数值与机制不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] remove-squadron-wording | 正文材料去掉「中队口径」来源标注

**操作类型**：口径清理（用户要求「材料里不要写中队口径」）。

**核实**：全库扫描后，正文材料中「中队口径」仅出现在 `wiki/engineering.md` 共 6 处——5 处来源标注 `用户提供（中队口径）`，1 处 SRB 射程说明 `中队口径有效射程约 1.5 km`。

**修改**：
- `wiki/engineering.md`：5 处 `用户提供（中队口径）` 改为 `用户提供`（仍注明「不是 EDSY 数值」、与 EDSY 冲突以游戏内为准）；1 处 `（中队口径有效射程约 1.5 km）` 改为 `（有效射程约 1.5 km）`。正文材料现在不含「中队口径」字样。

**未改动**：
- `wiki/log.md` 历史日志条目中原有的「中队口径」记录按规则**不重写**，只在顶部追加本条。
- 其余来源口径标注（「用户口径」「社区口径」「群内及部分中文社区用法」等）本次未动；数值内容一律不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] srv-dps | 补上 SRV 数值表缺失的 DPS 一行

**操作类型**：事实补全（用户指出「SRV 的数值好像缺失 dps」）。

**核实**：Fandom `Scarab` — 等离子重复炮塔 498 rpm（8.3 发/s）、每发 **1.2 动能伤害**、射程 800 m（200 m 起衰减）、备弹 2,000 发 → 推算约 **9.96 ≈ 10 DPS**（社区推算，非官方标称）。Fandom `Rhino` — 顶置双联防御 / 等离子炮塔，明确沿用 Scarab 同款双联重复炮（"keeps the powerful twin repeater from the Scarab"）→ 同口径推算约 10 DPS；炮塔无法瞄准过近目标。Fandom `Surge Repeater` — Scorpion 浪涌重复炮最高 10 发/s、越射越准，但**未公布单发伤害**；Fandom `Scorpion` — Aculeus 发射器为无制导/锁定导弹，有装填与锁定时间，**不适用持续 DPS 口径**。**三款 SRV 的官方规格表均未列 DPS，游戏内也不显示**，因此只能给推算值或注明无标称。

**修改**：
- `wiki/ship-operations.md`：SRV 三车对比表新增「武器 DPS（推算，非官方标称）」一行（Scarab 约 10 / Scorpion 无标称 / Rhino 约 10）；原武器细节引用块改写为分车型 DPS 说明，含来源与「非官方标称」提醒。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md` §38「SRV 武器」：浪涌重复炮词条补「最高 10 发/s、单发伤害未公开、无可靠 DPS」；Aculeus 补「导弹不适用持续 DPS 口径」；新增「双联等离子重复炮 / SRV Dual Repeater」词条（新术语已双向同步）。
- `wiki/index.md`：`ship-operations` 摘要补检索关键词。

**未改动**：三款 SRV 其余数值、PVH / Large PVH 规则、采矿流程不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] stronghold-carrier-transfer | 补入要塞航母大型船转移限制与停靠差异

**操作类型**：事实补全（用户问「不同站点的区别有添加么，比如要塞航母不能往上运大船」，明确指 PP 要塞航母 Stronghold Carrier）。

**核实**：
- 官方 Ascendancy（PP 2.0）更新说明 + Fandom `Powerplay`：要塞航母仅对**本势力宣誓**的指挥官开放，敌对势力航母会开火；船坞/配船库存优于多数港口。
- Steam 讨论 600775381612549703（2025-04-10，Polevnik 的 Pranav Antal 要塞航母，多人复现）：用 Shipyard「转移飞船」运**大型船**（T9 / Anaconda / Cutter）报 **"exceeds dock size"**，中小船可转移；同一航母能买 Anaconda，手动飞抵大型船也能停靠存船。Fandom `Landing Pad` 记 Megaship 仅 1 个大坪、NPC 占住可能触发判定失败。属**玩家实测/疑似 bug，未官方确认**，是否修复未验证。
- INARA 要塞航母站点页（GCRV 2743 / CD-54 9671 / Sirius / LP 932-12 / Daibo）：Landing pad = Large，含 Shipyard / Outfitting 服务。

**修改**：
- `wiki/powerplay.md` 要塞航母表新增「停靠权限」「船坞/配船」「大型船转移限制（玩家实测）」三行，并在表后加来源与保守口径说明（手动飞抵可靠，不依赖转移）。
- `wiki/fleet-carriers.md` 航母 vs 空间站对比表后补一条：要塞航母不是玩家航母、仅宣誓者停靠、大型船转移实测失败，指向 [[powerplay]]。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md` §39 要塞航母行同步限制说明。
- `wiki/index.md` `powerplay` 摘要补检索关键词。

**未改动**：玩家拥有的 Drake-Class 航母仍可存/转移大型船（8 大坪）的既有口径不变；其他站点类型差异（前哨站无大坪、T1 行星港只有中坪等）维持原表。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] ucb-puzzle | 补上未注册通讯信标的解谜属性与接收机制

**操作类型**：事实补全（用户提问「未注册信标是什么，我印象里这些可能都是和解谜相关」）。

**核实**：Fandom `Unregistered Comms Beacon`——自动通讯卫星，**广播通常加密、需要飞行员破解**；1000 ls 内出现在导航面板，脱离超巡后靠近 500 m 内锁定接收，不可扫描；多在整点广播，部分在 15/30/45 分。Canonn Research Group Codex 将其列为一系列社区谜题的载体：Formidine Rift / Conflux 的 Dynasty 信标（Keyed Caesar，密钥 `EXODUS`）、Sol/Achenar/Gateway 数字信标谜题、Nommai（`SCANTHEM`）、Pirate Trader（`JACKPOT`）等。 wiki 原只写「未注册通讯卫星；定时播放音频」「提供背景文本/音频」，漏了解谜属性。

**修改**：
- `wiki/signal-sources.md`：信号源表条目补全加密广播、接收流程（1000 ls / 500 m / 不可扫描）与解谜关联；探索用途说明改为明确区分 Tourist Beacon / Listening Post / UCB。
- `wiki/exploration.md`：日志与景点段新增 UCB 条目（加密音频、解谜关联，指向 [[signal-sources]]）。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：§28 信号源新增「未注册通讯信标 / Unregistered Comms Beacon (UCB)」中英词条（新术语已双向同步）。
- `wiki/index.md`：`signal-sources` 摘要补检索关键词。

**未改动**：其余信号源类型与用途不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] pp-rank-universal | 宣誓福利「Rank 100 满级值」改为全 12 势力通用口径

**操作类型**：口径修正（用户指出：上一条补注的「需满级 PP」并非 LYR/Grom 特有，**所有势力都一样**）。

**核实**：INARA 玩家指南写明 *"The permanent perks differ from one Power to another, and are progressively unlocked and strengthened as you rank up (e.g. perk unlocked at rank 5, increased every 10 to 15 ranks, and maximised at rank 100)"*；Fandom `Li Yong-Rui` 对 LYR 也写了同样的 Rank 5 → 每 10–15 级 → Rank 100 满值流程。所以各势力表中的百分比一律是 **Rank 100 满级值**，不是宣誓即享。

**修改**：
- `wiki/powerplay.md`：两处总说明改为「**全 12 势力通用**」并附来源；除已单独注明 Rank 100 的 LYR/Grom 外，其余 **10 个势力的福利摘要行逐行补**「表中数值为 Rank 100 满级值，Rank 5 起逐级增强」，确保机器人按任一势力检索都能拿到该前提。
- `wiki/index.md`：`powerplay` 摘要关键词由 LYR 特例改为全 12 势力通用规则（仍保留 LYR 约 Rank 86 才满值的社区实测例）。

**未改动**：各势力的具体数值、领地公共效果、模块解锁顺序不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] pp-explore-rank | 补注 LYR 探索 +100% 是 Rank 100 上限，需高 PP 等级

**操作类型**：事实补全（群内修订建议：机器人答探索收益加成时直接说 LYR「+100% 探索数据收益」，用户指出缺少「需要满级 PP」）。

**核实**：Fandom `Li Yong-Rui`：宣誓福利「from Powerplay rank 5, with the quality of the benefits increasing every 10–15 Powerplay ranks until rank 100」，探索加成是 *"up to 100% over the original earnings"*——即 Rank 100 才到 +100%，不是宣誓即有。Frontier 论坛玩家实测统计 +100% 约在 **Rank 86（约 663,000 Merits）**；社区亦称需「max powerplay rank」才翻倍。Grom 的 +15% 探索数据同为 Rank 100 上限、低 Rank 更少。

**修改**：
- `wiki/powerplay.md`：LYR 福利摘要明确「+100% 为 Rank 100 上限、Rank 5 起解锁、每 10–15 级增强、社区实测约 Rank 86」；最佳活动、速选指南同步；Grom 的 +15% 探索数据标注同为 Rank 100 上限。
- `wiki/abbreviations.md`：速查节 LYR 行同步（+100% 需高 PP 等级，非宣誓即有；15% 折扣无需宣誓）。
- `wiki/index.md`：`powerplay` 摘要补检索关键词。

**未改动**：15% 折扣属领地公共效果、无需宣誓、可叠加 Elite 2.5% 的既有口径不变；探索数据 Merits 在 Reinforcement 星系上交的规则不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] pp-leaders-bios | 补入 12 位势力领袖背景故事与加成/等级经验口径

**操作类型**：事实补全（用户要求「pp 各个势力领袖的背景故事入库」，并追问「pp 的加成对获取等级经验有用么」）。

**核实**：
- 逐页抓取 Fandom 12 位领袖人物页（MediaWiki `action=parse` API），据 GalNet 与游戏内简介整理背景；Kaine 的「独立平台」属政治立场、阵营仍是联盟，Grom 的全称「Euryale Gaia Pilots Union」在 Fandom 人物页未明示，故正文只用 EG Pilots / EG Union。
- 加成与等级经验：Fandom `Combat` 与 INARA 冲级指南——战斗等级按击杀时双方**相对等级**给 XP，与赏金额无关；Fandom `Trader`——贸易等级按市场交易利润计算；Frontier 论坛《PowerPlay 2.0 Trade Merits》Ian Doncaster——PP 的贸易加成以**独立凭证（Team Trade 类）**发放、不并入市场成交金额，且不改变功勋基数。探索等级按同一凭证机制推断（标注未直接验证）。只有 Ethos 偏好活动的功勋加成（约 +50%）加速 PP 自身 Loyalty Rank。

**修改**：
- `wiki/powerplay.md`：在「十二大势力速查」后新增「势力领袖背景故事（12 位）」表（每势力 1–3 句，含身份、阵营理念、关键年份事件），并附「势力加成与等级经验别混」说明块。
- `wiki/index.md`：`powerplay` 摘要补「十二位势力领袖背景故事」与「PP 信用币加成不计入飞行员等级经验」检索关键词。

**未改动**：势力奖励数值、模块解锁顺序、活动规则、功勋机制等既有内容不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] fsd-downgrade-note | 补注 FSD 降级通常不必要、仅极致减重才需要

**操作类型**：措辞与口径修正（用户指示：降级使用通常不必要，只有需要极致减重的情况才需要）。

**核实**：社区普遍口径是 FSD 降级装小一级虽省质量，但最优质量下降更多，多数船反而更短腿（Fandom `Jump range` 把「安装更高等级/级别的 FSD」列为提升航程手段，社区亦称 downsizing FSD 通常不划算）。因此原 `ship-operations.md` 的「**绝不能降级 FSD**——会彻底摧毁跳跃距离」过于绝对，改为「通常不必要，仅极致减重的特化配装才考虑，须 EDSY 实算」。

**修改**（5 个文件）：
- `wiki/fsd-technology.md`：SCO 安装限制条目末尾补降级通常不必要、仅极致减重配装才考虑。
- `wiki/ship-operations.md`：D 级模块说明里的「绝不能降级 FSD」改为上述口径。
- `wiki/index.md`：`fsd-technology` 摘要的 SCO 关键词同步补注。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：SCO FSD 速查节与全表英中释义补同句。

**未改动**：SCO 不能降级安装的事实与 Incompatible Slot 口径不变；过充油耗/发热等代价不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] sco-downgrade | 补上 SCO FSD 不能降级安装（机器人漏答的唯一劣势）

**操作类型**：事实补全 + 检索修复（群内提问：SCO FSD 的劣势；机器人据 `fsd-technology` 答「没有额外劣势」，用户指出「唯一的劣势是不能降级」）。

**核实**：Fandom `Frame Shift Drive (SCO)` / Outfitting：*\"Unlike standard Frame Shift Drives, only a full size Frame Shift Drive (SCO) is compatible with a ship's given FSD component slot. Using a lower class Frame Shift Drive (SCO) than the highest the ship can equip is not possible, producing an Incompatible Slot error.\"* 即不激活过充时，SCO FSD 相对普通 FSD 的结构性劣势就是**不能装低一级来减重**（普通 FSD 可以），激活过充的油耗/发热代价另算。

**根因**：本库 `ship-operations.md` 已有这条，但措辞写成「不能装入更小的槽位」（意思反了）；机器人引用的 `fsd-technology.md` 完全没有，`index.md` 与术语表也没有，故检索不到。

**修改**（5 个文件）：
- `wiki/fsd-technology.md`：机器人所引的 SCO FSD 总表行补「唯一结构性劣势是不能降级安装」；SCO 章节新增「安装限制」条目，注明满级槽位 / Incompatible Slot / 普通 FSD 可降级，附 Fandom 来源。
- `wiki/ship-operations.md`：原「不能装入更小的槽位」改为正确表述「必须匹配满级尺寸、不能装低一级减重，低级别报 Incompatible Slot」。
- `wiki/index.md`：`fsd-technology` 摘要补检索关键词。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：SCO FSD 速查节与全表英中释义同步补此限制。

**未改动**：过充油耗/发热、SCO 优化船清单、~8% 航程与预改 FSD 相关口径不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] fsd-mod-wording | 预改 FSD 的「两条/双 G5 蓝图」改称「两种 G5 改造」

**操作类型**：术语措辞修正（用户指示：不该用「蓝图」称呼预改 FSD 自带的两项工程改造，改用「两种 G5 改造」）。

**修改**：全库 5 处 FSD 相关表述统一改称——`wiki/fsd-technology.md` 总表「两种 G5 改造叠加」与正文「到手只有两种 G5 改造」、`wiki/abbreviations.md` 速查节「两种 G5 改造叠加是优势」、`wiki/index.md` 与 `wiki/unlockables.md` 摘要/备注同步；通用词条 `Pre-Engineered Module` 的「拥有固定蓝图改造」也改为「拥有固定改造组合」（英文 `fixed blueprints` → `fixed engineering modifications`），避免把自带的改造称作蓝图。

**未改动**：`engineering-blueprints.md` 等页面里作为 EDSY 数据结构/升级路径的「蓝图」一词是正确用法，保留不动；蓝图数值、材料、兑换/解锁分类均不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] fsd-no-experimental | 写明预改 FSD 不自带实验效果

**操作类型**：事实补全（用户指示：预改 FSD 需提一下不自带实验性、要自己添加）。

**核实**：Fandom `Frame Shift Drive (SCO)`：*\"An experimental effect can be applied to these drives at an FSD engineer, as with normal engineering.\"* 预改造驱动自带的是两条 G5 蓝图（Increased Range + Faster Boot Sequence），**实验效果不在其中**；多位玩家指南也把「找工程师加 Mass Manager」作为独立步骤。此前本库只写「仍可再加 Mass Manager」，容易被读成自带。

**修改**（5 个文件）：
- `wiki/fsd-technology.md`：总表与正文显式写「**不自带任何实验效果**，到手只有两条 G5 蓝图，需自己找 FSD 工程师附加（探索常用 Mass Manager）」，并附 Fandom 原文。
- `wiki/unlockables.md`：兑换条目备注补「不自带实验效果（Mass Manager 需自找工程师加）」。
- `wiki/index.md`：`fsd-technology` 摘要补「自带双 G5 蓝图但不自带实验效果，需自找工程师加 Mass Manager」关键词。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：预改造 SCO FSD 速查节与全表英中释义同步；顺带修正通用词条 `Pre-Engineered Module` 原写「拥有固定改造**和实验效果**组合」的过度概括——改为固定蓝图、通常不自带实验效果，不要默认自带。

**未改动**：蓝图数值、材料表、兑换/解锁分类、航程口径不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] exchange-vs-unlock | 写明科技商是材料兑换而非解锁（含其他兑换模组）

**操作类型**：事实纠错（用户指示：写明白预改造 SCO FSD 是**兑换而非解锁**，其他兑换模组也一样）。

**核实**：Fandom `Technology Broker` 明确两类——**Unlocks**（交一次材料后永久可用 Cr 在任意同类经纪人处购买）与 **Purchases**（*\"One purchase using the required resources will add one of the corresponding item to local Outfitting storage. Additional items can be purchased with more resources.\"*）。`Frame Shift Drive (SCO)` 页对预改造驱动直写 *\"As it is not an unlock, subsequent drives will need to be purchased again. Each purchase requires materials and a Titan Drive Component.\"*

- **永久解锁**：耐腐蚀货舱架、Enzyme 导弹架、Meta Alloy HRP、Remote Release Flechette、Shock Cannon 各变体；Bobblehead（Livery 免费）；守护者绝大多数模块/武器与 XG7/8/9；救援巨舰 Caustic Sink。
- **按次兑换**：预改造 SCO FSD V1、Engineered FSD V1（非 SCO）、预改 DSS V1、Engineered Seeker Missile Rack V1、Modified Mining Laser；守护者 Modified Gauss/Plasma/Shard Cannon；救援巨舰 Azimuth 强化 AX 多管机炮与 Thargoid Pulse Neutraliser。

本库 `unlockables.md` 原概述写「人类科技经纪商交一次材料即可永久解锁（仅 Guardian Modified 例外）」属错误。

**修改**（5 个文件）：
- `wiki/fsd-technology.md`：明确预改造 SCO FSD 是材料兑换（每次只给 1 个模块进本地存储、再要需再交材料 + TDC），并列举人类/守护者/救援巨舰的其他按次兑换模组作对照。
- `wiki/unlockables.md`：概述改为区分解锁与兑换；新增来源与完整分类清单；小节标题改「装备（解锁 / 兑换）」，表头改「解锁 / 兑换材料」，15 行逐行标【解锁】/【兑换】。
- `wiki/index.md`：`unlockables` 摘要补「区分永久解锁与按次兑换」关键词，便于机器人检索。
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`：`Technology Broker` / `Human Tech Broker` 词条与速查节、`预改造 SCO FSD` 词条中英文释义同步写明「按次兑换、非一次性解锁、每次只给 1 个模块」。

**未改动**：材料数量表、蓝图数值、航程口径等既有事实不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] fsd-range | 纠正预改造 SCO FSD 的航程收益口径（15% 与 5–10 ly）

**操作类型**：事实纠错（群内提问：wiki 写「比自行 G5 的 SCO FSD 多约 5–10 ly」，用户记得「一般是 15% 的提升」）。

**核实**：
- 用户的 15% 指的是 **G5 Faster Boot Sequence 的最优质量 +15%**，不是跃迁距离直接 +15%。本库 `raw/engineering/edsy-engineering.json`：`cfsd_fb`（Faster Boot）G5 为最优质量 +15%、启动时间 −80%、热负荷 +20%、完整度 −15%；`cfsd_ir`（Increased Range）G5 为最优质量 +55%。预改造模块同时带这两条蓝图（玩家自己改造只能选一条），这才是它的核心优势。
- Fandom `Frame Shift Drive (SCO)`：双蓝图 *\"results in an approximate 10% jump range increase (actual increase varies by ship mass and drive size)\"*；同页另写 A 级 SCO 的最优质量比老 Sirius 驱动高约 12%、单次燃料 +4%，**满工程的普通 5A SCO FSD 跃迁距离甚至超过 Engineered FSD V1**。社区实测（Reddit r/EliteDangerous、Frontier 论坛）也显示相对满改普通 SCO FSD 常只有 0–4 ly 差距，个别船/级别普通 SCO 略胜。
- 因此 wiki 原「通常多约 5–10 ly」和「同级跳跃最远」均属夸大/无明确出处，予以更正。

**修改**：
- `wiki/fsd-technology.md`：正文补全两条蓝图的实际数值与出处，明确 15% 是最优质量加成、不是距离提升；改为 Fandom 约 10%（随船与驱动级别变化）、相对满改普通 SCO FSD 差距常仅 0–4 ly、以 EDSY 实算为准；总表「同级最远」改为「双 G5 蓝图叠加」。
- `wiki/abbreviations.md` 速查节与 `wiki/unlockables.md`：同步去掉「同级跳跃最远」，改为双蓝图叠加且航程优势常有限。

**未改动**：Class 2A–7A 材料表、0 Cr / 不计 rebuy、TDC 获取与腐蚀性货物说明不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] pesco-term | 彻底移除 PESCO 简写，统一用完整名 Pre-Engineered SCO FSD

**操作类型**：术语口径修正（群内修订建议：机器人答复以「PESCO」为主术语，用户质疑「pesco 是什么鬼简写」，并明确要求「移除这个简写」）。

**核实**：Fandom 确有 *"sometimes referred to as the PESCO drive"* 的说法，但这是社区口头简称、非官方缩写，用户不接受把它当简写使用。按指示全文移除，不再保留俗称注记。

**修改**（8 个文件，全库 0 处 PESCO 残留）：
- `wiki/fsd-technology.md`：章节标题与总表改为「V1 预改造 SCO FSD（Pre-Engineered SCO FSD）」；正文只保留游戏内名 **Engineered Frame Shift Drive (SCO)** 与完整名 **Pre-Engineered SCO FSD (V1)**，删掉整句 PESCO 俗称说明。
- `wiki/abbreviations.md`：速查节主术语由 `PESCO` 改为「预改造 SCO FSD (V1) / Pre-Engineered SCO Frame Shift Drive (SCO) V1」，§ 全表英中释义同步；TDC 两处「兑换 PESCO FSD」改为「兑换预改造 SCO FSD」。
- `raw/glossary-zh-en.md`：全表对应两行同步移除。
- `wiki/index.md`、`wiki/unlockables.md`、`wiki/materials.md`、`wiki/commodities.md`：所有 PESCO 表述改为完整名「预改造 SCO FSD / Pre-Engineered SCO FSD」。

**未改动**：模块效果、Class 2A–7A 材料表、5–10 ly 社区实测、TDC 获取与腐蚀性货物说明等事实内容不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-06] mining-rig-spacing | 补上 Mining Rig 之间的部署间距

**操作类型**：事实补全（群内修订建议：机器人复述地表热点采矿流程时「缺失采矿机间隔」）。

**核实**：
- Fandom `Mining Rig`：*\"Several rigs can be installed in one deposit zone, but the rigs are installed at a certain distance from each other which limits the simultaneous number per zone.\"* —— 确认存在间距规则，但未给数值。
- 数值来自社区实测、非官方数据：Frontier 论坛玩家反馈钻机需相隔约 **75 m** 才能部署（并建议下调至 50 m）、Arstechnica 论坛称需间隔 75–100 m 才难放满 6 台、Reddit r/EliteDangerous 实测「about 75 meters or so」。本库按社区口径标注「约 75 m，部分报告 75–100 m」，不作官方定值。

**修改**：
- `wiki/mining.md`：部署步骤补「钻机之间需约 75 m 间距才能放下，是单点放不满 6 台的原因」；数据表「同时部署上限 6 台」补硬上限与间距的关系；优劣势说明与来源列表同步。
- `wiki/index.md`：`mining` 摘要补「钻机需相隔约 75 m 才能部署，单点常放不满 6 台」关键词，便于机器人检索。
- `raw/glossary-zh-en.md`、`wiki/abbreviations.md`：Rhino 词条中英文释义及速查节同步补间距说明；顺手修正英文释义里遗留的「all 13 compatible ships」为 14（中文此前已改，英文漏改）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] silent-running-no-dss | 撤下静默飞行条目里的 DSS/FSS 说明

**操作类型**：按用户指示回退上一条改动中的 DSS/FSS 对照说明——不希望在静默飞行语境里保留 DSS/FSS 字样，避免机器人继续把它们与「被发现」关联。

**修改**：从 `wiki/ship-operations.md` 的「不是隐身」条目、`wiki/abbreviations.md` 速查节与 §19 全表、`raw/glossary-zh-en.md` §19、`wiki/index.md` 摘要中移除「DSS/FSS 是玩家自己的探索扫描器，与是否被发现无关」及相关尾流扫描仪对照句。**保留**「不是隐身、近距约 200–300 m 仍被解析、开火产热会暴露」以及检索入口（速查节 + index 关键词）。SRV Wave Scanner 与飞船尾流扫描仪的术语区别注记保留（与静默飞行无关，属独立译名歧义）。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] silent-running | 纠正静默飞行描述中的 DSS/FSS 说法并补检索入口

**操作类型**：事实纠错 + 检索修复（群内修订建议：机器人答静默飞行时称「仍可能被 DSS/FSS、尾流扫描仪等发现」，并提示 bot 似乎不知道「静默」是什么，怀疑索引或缩写表缺入口）。

**核实**（Fandom `Silent Running`，Lead Designer Sandro Sammarco 说明）：
- 静默飞行关闭散热口 → 热信号骤降，传感器上呈「幽灵/模糊接触」，别船知道有东西但难以锁定；**不是隐身**，近距离约 200–300 m（好传感器 500 m 以上）仍会解析为明确接触，开火等产热行为会立即暴露。护盾立即关闭且关闭期间不回充，内部热量累积。
- **DSS / FSS 是玩家自己的探索扫描器**（Detailed Surface Scanner / Full Spectrum System Scanner），不用于发现其他飞船，与静默飞行无关；尾流扫描仪（Frame Shift Wake Scanner）扫的是跳跃尾流，也不是热信号探测。原答复把这三者列为「仍可能发现你」的手段，属错误。

**修改**：
- `wiki/ship-operations.md`：静默飞行条目下新增「不是隐身」说明，明确 DSS/FSS 与尾流扫描仪的无关性。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` §19 的「静默飞行 / 热信号」词条中英文释义扩写为完整口径；并给 SRV 的 Wave Scanner（译名「尾迹扫描仪」）加注与飞船尾流扫描仪的区别。
- `wiki/abbreviations.md` **速查节**新增「静默 / 静默飞行」「热信号」两条（此前只在 §19 全表，速查节没有）。
- `wiki/index.md` 的 `ship-operations` 摘要补「静默飞行 Silent Running / 不是隐身 / DSS-FSS 无关 / <20% 热信号」关键词。

**未改动**：`<20% 热信号` 的 AX 冷环口径、护盾关闭与 80 秒打印等既有内容不变。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] slf-purchase | 补上 SLF 与机库分开购买（同 SRV 情况）

**操作类型**：预防性纠错（承接 SRV 购买流程修正，排查 SLF 描述是否有同类问题）。

**核实**：Fandom `Vessel Hangar` / `Fighter Hangar` 明确写 *"Ship-Launched Fighters and vessels are selected separately after the hangar is installed; buying the module does not include a craft"*，并直接类比 *"SLFs must be purchased separately, just as vehicles must be purchased separately from Planetary Vehicle Hangars"*。本库 SLF 描述**没有**「买机库附带一架 SLF」的错误说法，但一直没写「须单独购买」，与 SRV 那次属同类信息缺口。

**修改**：
- `wiki/ship-operations.md` SLF 小节、`wiki/modules-optional.md` Vessel Hangar 机制补充：写明机库不含 SLF/SLV，装好机库后须在 Outfitting 单独选择购买；被击落后 80 秒打印、回站 Restock 1,030 Cr/架的既有口径不变。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 的 `Vessel Hangar` 词条中英文释义、速查节同步补该说明。
- `wiki/index.md` 的 `ship-operations` 摘要补关键词，便于机器人检索。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] srv-purchase | 修正 SRV 购买流程与 Rhino 兼容舰数

**操作类型**：事实纠错（群内机器人问「如何购买 SRV」，答成「买 PVH 时附带一辆 SRV」）。根因是 wiki 自身写错：`ship-operations.md` 与两张术语表都写了「PVH 购买时附带一辆 SRV」。

**核实**：
- Fandom `Planetary Vehicle Hangar` 明确：*"The module does not include any vehicles, which must be purchased separately"*；ED Field Manual 亦写 *"Buying a hangar does not include a vehicle. Each bay must be stocked separately"*。Scarab 5,270 Cr、Scorpion 24,863 Cr 均为单独购买的载具价格，不是 PVH 的赠品。
- 正确流程：Outfitting 买 PVH → 同一机库的 **Vehicle Bay** 子标签单独买 SRV；Scorpion 需 *Odyssey* + 军事经济地面港/站；被摧毁后在船坞 **Restock** 补购或 Outfitting 空槽重买。
- EDSY `raw/module/ipvh.json` 的 `reserved` 船表与 `ifh.json`（Vessel Hangar）**完全一致**，印证「Large PVH 只能装在 SLF-capable 船上」；同时显示兼容舰已有 **14 艘**（Frontier 首发名单 13 艘，后加入 Anaconda Mk II）。

**修改**：
- `wiki/ship-operations.md`：改写 SRV 购买步骤；兼容舰 13→14 艘并补 Anaconda Mk II，加首发名单来源差异说明与 EDSY 佐证。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md`：PVH 词条中英文释义改为「不含 SRV，需单独购买」；Rhino 词条兼容舰数 13→14（速查节与全表同步）。
- `wiki/mining.md`：前置说明兼容舰数 13→14（含 Ana2）。
- `wiki/index.md`：`ship-operations` 摘要补「PVH 不含 SRV」「Vehicle Bay 单独购买」「兼容舰 14 艘」，便于机器人检索。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] operations-terms | Operations 行动物件中文化并同步术语表

**操作类型**：通用英文中文化（延续 5 页零头扫描）。`operations.md` 的 Firestorm Rescue / Found Adrift 流程里还留着裸英文物件名，按「首次中英标注、后续只用中文」处理；`incinerator（焚烧炉）` 早已按此口径写好，本次照齐。

**修改**：
- `wiki/operations.md` 8 处：`clamp→夹具`、`environmental jammer→环境干扰器`、`scavenger→拾荒者`、`vault→保险库`、`classified material→机密材料`、`Recon Limpet→侦察无人机`、`limpets→无人机`（首次均保留英文括注，后续中文）。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 同步新增 §39「2026-12-05 补充（Operations 物件）」共 6 条新词（夹具/环境干扰器/拾荒者/保险库/机密材料/侦察无人机），四列格式与前文一致。
- `wiki/index.md` 的 `operations` 摘要补上述物件关键词，便于机器人检索。

**保留英文**：`Maverick` / `Dominator` 套装名、`Operation Runner`、UI 面板名（Contacts 等）、`Economy` 舱等游戏内专名。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] pd-disambiguation | Pulse Disruptor 不再缩写为 PD

**操作类型**：缩写歧义修正。用户指出 `Pulse Disruptor` 不应缩写成 `PD`——本库 `PD` 早已固定为 **Power Distributor（配电器）**。`powerplay.md` 的「势力模块解锁顺序」表沿用了 INARA 攻略的 "Pulse Disruptor (PD)"，与全局口径冲突。

**核实**：INARA《A comprehensive Odyssey guide about Powerplay 2.0》确实用 PD 指 Pulse Disruptor；Fandom 与官方资料未给缩写。按本库口径处理，来源差异就地注明。

**修改**：
- `wiki/powerplay.md`：12 个势力 × 解锁矩阵中的 `PD` 单元格全部改为全称 `Pulse Disruptor`；「模块缩写对照」删除 `PD` 行，表下加缩写说明（PD 专指配电器，本库不用于 Pulse Disruptor，来源 INARA 用法的差异已注明）。
- `wiki/abbreviations.md`：`PD` 速查词条补歧义说明，指向 [[powerplay]]。
- `wiki/modules-weapons.md`：Pulse Disruptor 备注补「本库不缩写为 PD（PD = 配电器）」。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-05] exo-terms-cleanup | 统一 Exobiology 译名并清理两处旧译

**操作类型**：术语一致性。用户问「exobiology 翻译成什么」——术语表与 `exobiology.md` 标题为**外星生物学 (Exobiology)**，上一轮 Pilots Federation 批次并未改动该词本身，只改了该页第 10 行的组织名。但排查发现旧译散落：

- `abbreviations.md` 速查节 `First Footfall` 仍写「首足」（日志 2026-12-01 已统一为**首踩**）
- `abbreviations.md` 速查节 `Vista Genomics` 仍写「维斯塔基因组」（日志 2026-12-01 已统一为 **Vista 基因学**，lexicon 亦用此译名）
- 6 个页面 + 术语表共 12 处用「外生物学」简称，与术语表正式译名「外星生物学」不一致

**修改**：`Vista 基因学`、`首踩` 两处旧译归位；`外生物学 → 外星生物学` 共 12 处（`abbreviations`、`data-freshness`、`engineering`、`modules-optional`、`powerplay`、`tools-and-resources`、`raw/glossary-zh-en.md`）。`wiki/log.md` 历史条目不改写，保留当时的「外生物学」写法。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] pilots-federation | 统一 Pilots Federation 中译为「飞行员联合会」

**操作类型**：通用英文中文化 + 译名统一。此前全库三套口径并存：术语表 §33 用「飞行员联合会/Pilot Federation」，`ranks.md` 用「飞行员联邦」，其余十余页直接留英文 `Pilots Federation`。本次按术语表既有译名统一为**飞行员联合会（Pilots Federation）**，并避免使用「飞行员联邦」以防与超级大国「联邦（Federation）」混淆。

**修改**（15 个文件）：
- 正文首次提及补中文并保留英文括注：[[exobiology]]、[[exploration]]、[[factions]]、[[galaxy]]、[[lore]]、[[conflict-zones]]、[[upcoming]]、[[permits]]、[[new-player-guide]]、[[ranks]]。
- [[crime-and-punishment]] 赏金类型表为游戏内原名，保留 `Pilots Federation Bounty` 英文，表下补一句中文对照说明。
- [[squadrons]] 的 `PF Rank`  perk 描述「飞行员联邦等级」改为「飞行员联合会等级」（perk 英文名保留）。
- [[index]] 的 `factions`/`ranks` 摘要补中文译名与英文原名，便于检索。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 同步：§33 词条英文列改为 `Pilots Federation / Pilot Federation`，加统一译名说明；`abbreviations.md` 速查节新增「飞行员联合会 / PF」词条。

**保留英文**：`Pilots' Federation District`（游戏内区域专名）、`Rescue Rangers`、Fandom 来源页名列表、数据表内游戏原名。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] rhino-slfcable | 修正 Rhino 与 SLF 的关系：船需具备 SLF 机库能力

**操作类型**：事实纠错（群内机器人答「Rhino 与 SLF 舰载战斗机无关」，但提问者所指是「船是否需要有 SLF 能力」；后者其实成立）。

**核实**：Rhino 太大装不进普通 SRV 机库，改用 **Mk II Large Planetary Vehicle Hangar**；该机库**只能装在可装载 Ship-Launched Fighter Bay（SLF bay / Vessel Hangar）的船上**——Frontier 公布的 13 艘兼容舰全部为 SLF-capable，且与 `ships.md` EDSY 表「战斗舱」列完全对应。来源：Frontier 新闻《Rhino – Available Now Via ARX Early Access》（13 艘兼容舰与槽位等级）、Fandom `Rhino`（`hangar = Mk II Large Planetary Vehicle Hangar`，兼容舰表含 Vessel Hangar type/class 列）、评测预览（明确写 *"can only be equipped in ships that can carry a Ship Launched Fighter Bay"*）。注意反向不成立：能装 SLF 机库不代表能装 Rhino 机库（ED Field Manual 亦提醒）。

**修改**：
- `wiki/abbreviations.md` 速查 Rhino 词条、与 `raw/glossary-zh-en.md` 同步的全表中英文释义：补「Large PVH 只能装在具备 SLF 机库搭载能力的船上，但不需要实际装备 SLF / NPC 船员；反向不成立」。
- `wiki/mining.md` 地表热点采矿「前置」、`wiki/ship-operations.md` SRV 小节：同步同一口径。
- `wiki/index.md` 的 `ship-operations` 与 `mining` 摘要补关键词，便于机器人检索。

**备注**：校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] ana1-shield | 补上 Ana1 护盾数值与 ana1/ana2 检索入口

**操作类型**: 检索修复（群内机器人问「ana1和ana2护盾值大小比较」，答成「Ana2 403、Ana1 未提供」）。实际上 `ships.md` 的 EDSY 表早已记有 Anaconda 护盾 362，但机器人没取到；根因是（1）wiki 无 `ana1`/`安娜1` 别名，（2）`index.md` 的 `ships.md` 摘要只列了「价格/默认配置/货舱/跳跃/速度与机动评分」，没列护盾/装甲，（3）`abbreviations.md` 第 13 节另有一套口径不同的旧船体表（Anaconda 记 350/525，与 `ships.md` 的 362/945 冲突），容易误导。

**修改**:
- `wiki/ships.md`：EDSY 大表下方加显式对比注：Ana1（Anaconda）护盾 **362 MJ** / 装甲 945；Ana2（Anaconda Mk II）护盾 **403 MJ** / 装甲 1341；Ana2 护盾高 41 MJ（约 11%）。
- `wiki/index.md`：`ships.md` 摘要补「护盾/装甲」字段与 Ana1/Ana2 对比关键词。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md`：新增 `Ana1 / 安娜1` 词条（速查节与第 13 节全表同步），并在第 13 节加口径警示：本节数值与 `ships.md` 的 EDSY stock 表口径不同，具体数值比较以 `ships.md` 为准。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] guardian-slf-vs-humans | 澄清 Guardian 舰载机对人类的伤害口径

**操作类型**: 事实澄清（用户提出「那三个守护者舰载机也是这个情况」，即 AX1 F 那种高 DPS 含 AX 伤害、对人类差）。核对 Fandom 后发现**情况不同**，用户在选项中确认按精确口径写。

**核对结论（Fandom，2026-12-04）**:
- Guardian 舰载机武器是 Guardian 科技武器，伤害类型为**绝对伤害**（Trident 等离子自动炮）或**热能伤害**（Javelin 碎片 / Lance 高斯），**不是 AX 伤害**，对人类没有「伤害减半」惩罚。
- 《Guardian Gauss Cannon》原话："Unlike AX weaponry it is still highly effective against human ships."
- 各型号差异：XG7 Trident 绝对伤害无视抗性，Fandom 称其为打强人类船最有效的 Guardian SLF（平均抗性 >35% 时优于人类 SLF）；XG8 Javelin 标称 73 DPS 全 SLF 最高但弹丸慢、难命中，适合大型/慢速目标；XG9 Lance 高斯过度穿甲，对人类低护甲硬度目标效率三型最低。三型均为护盾 30 / 装甲 10。

**修改**: `wiki/ship-operations.md`
- SLF「实战建议」新增 Guardian 三型口径条目（含型号差异与来源）。
- 规格表下方注记补充：Guardian 三型高 DPS 围绕反 Thargoid 优化，但不是 AX 伤害、对人类并非都打折。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] slf-taipan-recommendation | Taipan 通用推荐与 AX1 F  caveat

**操作类型**: 实战口径补充（用户："舰载机通常推荐taipan，AXMC版本的舰载机虽然DPS高但是有一半伤害是ax伤害对人类效果很差"）。

**修改**: `wiki/ship-operations.md`
- SLF「实战建议」新增：通用首选 **Taipan**（30 MJ / 45 装甲，容错最好）；**AX1 F 不能当通用型**——标称 DPS 55 虽为 SLF 最高，但 2× AX 多管机炮约一半伤害是 AX 伤害，对人类飞船效果很差；打人类目标用 Aegis F（固定脉冲激光 44）或 Gelid F（固定光束 45）。注明来自用户实战经验（2026-12-04）。
- 规格表下方注记补一句：表中 DPS 为标称总 DPS，不等于对所有目标的实际伤害，AX1 F 的 55 对人类目标显著打折。

**佐证**: Fandom《AX Multi-cannon》明确写该武器"designed primarily for combat against Thargoid ships, and consequently deals less damage against conventional human ships than a standard Multi-cannon"；「约一半为 AX 伤害」的具体拆分为用户实战口径，非官方数值。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] srv-stats | 补全 SRV 数值表

**操作类型**: 内容补全（用户："SRV呢"，承接上一条 SLF 数值表）。

**来源**: Fandom ED Wiki 的 Scarab / Scorpion / Rhino 页（MediaWiki API 抓取 infobox，2026-12-04 核对）。

**修改**:
- `wiki/ship-operations.md` 的 SRV 对照表扩为 15 行完整规格：制造商/价格、定位、尺寸、车体质量、极速、装甲、护盾、货舱、燃料、座位/多人、武器、扫描器、专用装备、车库、可否工程改造。补上原先缺失的 Scarab 装甲/护盾 108/25 MJ、Scorpion 162/130 MJ。
- **修正错误**：原表 Scorpion「货舱 30 t」实为车体质量误填，实际货舱 **2 t**（其车体质量 30 t）。
- 新增武器细节注：Scarab 等离子重复炮 498 rpm / 1.2 动能伤害 / 800 m 射程 / 200 m 衰减 / 2,000 发（理论约 10 DPS，推算）；Scorpion 浪涌重复炮与 Aculeus 发射器用途；Rhino 炮塔盲区；三款均不可工程改造。
- `wiki/version-history.md`：Rhino 信用币日期由「截至 2026-12-04」改为 **2026-12-03**（Fandom 记载 + 玩家实测，注明官方 Galnet 待核）。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 新增第 38 节：浪涌重复炮、Aculeus 发射器。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] slf-stats | 补全舰载机（SLF）数值表

**操作类型**: 内容补全（用户："舰载机的数值"）。原 wiki 只有「Taipan 最硬 / F63 最快 / Gu-97 最灵活」的定性描述，缺全部数字。

**来源**: Fandom ED Wiki《Ship-Launched Fighters》规格表（经 MediaWiki API 抓取 wikitext，2026-12-04 核对）；与本地术语表已有数字一致（Taipan 30 MJ/45、Gu-97 15/15、F63 25/25）。

**修改**:
- `wiki/ship-operations.md` 的 SLF 节新增 **19 行完整规格表**：型号/变体、速度（推进）与加速、俯仰/偏航/滚转、护盾 MJ、装甲、功能挂载、武器、DPS；全部 15,270 Cr。覆盖 F63 Condor 5 变体、Gu-97 5 变体、Taipan 6 变体（含 AX1 F）、Guardian XG7/8/9。
- 补注：变体固定不可换、**不能工程改造**、有限弹药回母船补弹；定位量化（F63 327/554 最快、Gu-97 78/144/36 最灵活、Taipan 30 MJ/45 最硬）；修正原表 Taipan 制造商 Lakon→**Faulcon DeLacy**；部署距离补「26 km 警告 / 30 km 自爆倒计时」。
- `wiki/index.md` 摘要加关键词「SLF 全型号数值表」。
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 新增第 37 节，收录 5 个 SLF 专属武器词条（等离子重复炮、碎片/高斯投射器、等离子充能器、AX 多管机炮的舰载机版本）。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] colonization-stale-pass | 殖民信息过时项清理

**操作类型**: 事实核查（用户："看看殖民信息还有什么过时的"）。对照 `raw/audit20260723/colonization-audit.md`、官方 System Colonisation Guide / Dodec Update、NEWP 2026-11 指南逐项复核。

**已修（5 处）**:
- `wiki/colonization.md`：T3 设施列表的「Dodec空间站（ARX付费）」→「自2026-05-07可用游戏内材料建造；50,000 ARX 仅提供一次性即时完成」（与同页技术经纪人段、`facilities.md:47` 一致）。ARX 独占是 2025-11 发布时的旧状态。
- `wiki/colonization.md`：概述补「初为 Beta；2025-11-11 Dodec 更新结束 Beta 正式上线」；宣称费改「约2500万信用点（随主港口类型浮动）」（官方指南与 NEWP 都写明按港口类型变化）。
- `wiki/source-ed-colonization-guide.md`：主港口建材「117%-125%」→「约115%-135%（原手册记 117%-125%，已过时）」；初始派系「6%」→「7%（原手册记 6%，已按官方更正）」。

**已核对无需改**: 10 ly（上一条已删）、4 周时限、15 ly、24h 独占期与单人注意、7% 派系、CP 递增、星系统计、Dodec 技术经纪人、发展值软上限（已改为未确认）、建材溢价约 20%、Battle Weapon 服务经济、名称即时更新、拆除规则等，均与 2026-07 审计后的现行口径一致。

**仍标注为未验证（未改）**: 架构师折扣「约3%」已标注社区估算、与 PowerPlay 叠加已标注未验证；自定义涂装「需停靠目标空间站并以架构师操作」（`colonization.md`、`facilities.md`）审计判 UNVERIFIABLE，仍按社区口径陈述，待有官方依据再改。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] alias-bajiao-jidi | 补上「八角基地」检索入口

**操作类型**: 检索缺口修复（机器人群里被问“八角基地”时答“信息似乎缺失”）。

**问题**: 内容其实在 `alien-sites.md`（Thargoid Surface Site / Barnacle / Spire / Titan 墓地），但社区口语“八角基地”没有任何词条或索引关键词，机器人检索不到。

**修改**:
- `wiki/abbreviations.md` 速查表新增 `八角基地 | Thargoid Sites | … | [[alien-sites]]`
- `wiki/index.md` 的 `[[alien-sites]]` 摘要前置关键词“（社区口语“八角基地”）”
- `wiki/alien-sites.md` 概述加注：社区口语“八角基地”指本页 Thargoid 站点，不含战斗（见 [[anti-xeno]]）
- `raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 新增第 36 节词条 `八角基地 | Thargoid Sites`

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] remove-stale-10ly | 移除过时的 10 光年宣称范围

**操作类型**: 事实更正（用户："完全移除10ly，这个已经是旧版本了"）。

**出处核对**: `wiki/colonization.md` 的「从玩家殖民地进一步扩张（daisy-chain）范围 10 光年」注记自初始提交即存在，源头是 `raw/audit20260723/colonization-audit.md:31-32` 与 `trade-optimization-audit.md:331` 的断言——两份审计列出的来源（官方 System Colonisation Guide、Steam、贴吧、Bilibili）都只支持 15 光年，10 光年实为 2024 年发布前 Frontier Unlocked 直播的旧数字（beta 期讨论后已改为 15 ly）。

**修改**: 删除 `wiki/colonization.md` 该条独立注记。首次宣称的「距殖民联系人 15 光年」保留于同页第 26 行，也是现行官方口径（Fandom/NEWP 均记新殖民地联系人同样 15 ly）。

**保留**: `wiki/log.md` 历史条目、`raw/audit20260723/` 审计报告作为历史存档不改写；`fsd-technology.md` 的「多约 5–10 ly」是跃迁距离差，与此无关，未动。全库再无殖民相关的 10 ly 表述。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] rhino-credit-availability | Rhino 已开放信用币购买

**操作类型**: 事实更正（用户："犀牛已经开放CR购买了"）。

**修改**: `wiki/version-history.md`
- “2024–2026 新船与载具”表 Rhino 行：`2026-09-02（ARX）` → `2026-09-02（ARX）/ 信用币已开放（截至 2026-12-04）`，备注改为“60,387 Cr”，删除“截至 2026-11-28 仍 ARX 独占”
- 表下说明：改为“Rhino 已开放信用币购买（2026-12-04 玩家实测，官方开售日期待核）”，Anaconda Mk II 仍保留“截至 2026-11-28 仍只有 ARX”

**佐证**: 用户游戏内实测。线上检索（Frontier 官方新闻/商店页、Fandom、Field Manual、第三方媒体）截至本次仍未索引到 Rhino 的“enters full production”公告或信用币开售日期，故只记“已开放（截至 2026-12-04）”，具体日期待官方公告再补。`mining.md`/`ship-operations.md`/术语表原已写 60,387 Cr，与本次更正一致，未改。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] translate-batch-19 | wake 与 raw 裸用

**操作类型**: 中文化批次 19（用户："继续中文化"）。

**修改**（8 处）:
- `wake`→尾流：`modules-utility.md` 2 处（扫描尾流 / 高能-低能尾流）、`signal-sources.md` 1 处（低能尾流信号）、`bounty-hunting.md` 1 处（Wake Scanner→尾流扫描仪）
- 一致性修正：`materials.md`「高尾迹扫描」→「高能量尾流扫描」，与其余页面的「高能量尾流扫描」统一
- `raw 材料`→原始材料：`celestial-bodies.md` 2 处、`modules-weapons.md` 1 处

**备注**: 「尾流」沿用已有译法（尾流扫描仪 / 高能量尾流），术语表有「原始材料 | Raw Materials」。保留 `raw/` 文件路径、`Raw/Manufactured/Encoded` 材料类别字段、`Wake Data`/`Datamined Wake Exceptions` 等材料名，以及 `High Wake`/`Low Wake` 已有中文在前注记的写法；`尾迹扫描仪 | Wave Scanner`（SRV 扫描器）是另一模块，不动。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] incinerator-term | 译名由「焚化炉」改为「焚烧炉」

**操作类型**: 术语口径调整（用户："译作焚烧炉吧先"）。

**来源核对**: Frontier 官方 2026-05 开发日志明确写出袭击者在 inner dock 周围安装 incinerators，骇入可临时降温——英文原词 incinerator 无误；中文为直译，无官方中文译名。

**修改**: `wiki/operations.md` 5 处「焚化炉」→「焚烧炉」（含首处 `incinerator（焚烧炉）` 注记）；`raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 新增词条 `焚烧炉 | Incinerator`（第 35 节，注明来源与直译性质）。

**保留**: `wiki/log.md` 历史记录中的「焚化炉」旧表述不改写。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] limpet-term | Limpet 译名改为「吸附式无人机」

**操作类型**: 术语口径修正（用户指出："limpet 好像被翻译成吸附式无人机"；经确认范围为「术语表 + 裸 limpet」，不动已有的控制器名）。

**修改**:
- `raw/glossary-zh-en.md`、`wiki/abbreviations.md` 全量表词条 `无人机 | Limpet (Drone)` → `吸附式无人机 | Limpet (Drone)`
- `wiki/modules-optional.md` 3 处、`wiki/modules-utility.md` 2 处（Hatch Breaker 吸附式无人机）、`wiki/alien-species.md`（研究型吸附式无人机（Research Limpet））

**保留**: 全库已有控制器名（收集型/探矿型/维修型无人机控制器等）与 Sentinel 等非 Limpet 的「无人机」用法不动；历史日志中的旧表述不改写。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] translate-batch-18 | 站内设施与 UI 提示裸英文

**操作类型**: 中文化批次 18（用户："继续"）。

**修改**（6 处）:
- `wiki/operations.md`：incinerator 后续裸用→焚化炉（2 处，首处已有「incinerator（焚化炉）」注记）；command deck→指挥甲板（Command Deck）、engineering deck→工程甲板（Engineering Deck）（后续一处仅用中文）、circuit breaker→断路器（circuit breaker）
- `wiki/engineering.md`：UI 提示“storage full”→“储物已满”

**备注**: 指挥甲板译法沿用 `fleet-carriers.md`。保留 `stock`/`roll`/`patch`/`relog`/`pips`/`waypoint`/`barter` 等社区惯例术语与工具/字段名。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] translate-batch-17 | credits / limpet / caustic 裸用

**操作类型**: 中文化批次 17（用户："可以上传然后继续"；推送 13 个提交后继续）。从全库小写英文复扫中筛出有术语表依据的通用词。

**修改**（11 处）:
- `credits`→信用点：`squadrons.md` 2 处（Squadron Bank / Treasury）
- `limpet`→无人机：`modules-optional.md` 3 处、`modules-utility.md` 2 处、`alien-species.md` 1 处（研究 limpet→研究型无人机（Research Limpet））
- `caustic`→腐蚀：`modules-optional.md` 2 处（残留腐蚀、腐蚀抗性）、`modules-utility.md` 2 处（腐蚀导弹、腐蚀伤害）

**备注**: 均为术语表已有条目（信用点 (Cr) / Limpet (Drone) / 腐蚀性损伤）。保留 `stock`、`roll`、`patch`、`relog`、`pips` 等社区惯例术语与 UI 字段名，未改。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] defunct-states-zh | 冷战/贸易战去掉英文括注

**操作类型**: 措辞调整（用户："Cold War -> 冷战，Trade War -> 贸易战"）。承接 translate-batch-16 的保留项说明。

**修改**: `wiki/system-states.md:161` 已失效状态列表中 `冷战 (Cold War)` → `冷战`、`贸易战 (Trade War)` → `贸易战`（该行本已是中文在前、英文括注在后的格式，按用户口径去掉这两个英文括注）。同行其余六个状态（殖民、历史事件、入侵、虫群寄生、大革命、技术跃迁）的英文括注未提及，保留不动。

**备注**: `abbreviations.md` 术语表英文列的 `Defunct States (Cold War, ...)` 属英文原文字段，保留。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] translate-batch-16 | BGS 状态名与 Hyperspace 裸用

**操作类型**: 中文化批次 16（用户："继续中文化吧"）。从全库裸英文复扫中筛出最后一批有术语表依据的通用词。

**修改**（10 处）:
- `Boom`→经济繁荣（首次标注英文）：`anarchy-factions.md`、`guide-links.md`、`powerplay.md`、`rare-commodities.md`、`signal-sources.md`
- `War`→战争（conflict-zones.md 4 处；该页首处已有「战争（War）」注记，后续仅用中文）
- `Hyperspace`→超空间（pvp.md 2 处，首次标注英文）

**保留**: Fandom 页名中的 `War`、`Second Thargoid War` 等专名；`fsd-technology.md`/`supercruise-hyperspace.md` 的 `Hyperspace Jump` 复合英文；`Cold War`/`Trade War` 等历史状态专名；已中文优先注记的 `战争(War)` 等。

**备注**: 均为术语表已有条目（经济繁荣/战争/超空间）。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] verify-ody-philosophies-and-mods | 重排理念表并逐位核对改装选项

**操作类型**: 结构纠错 + 数据核验（用户："理念和改装方向应该不是完全对应的吧"、"也核查一下每一个工程师的实际改造选项"）。

**问题**: 原「Odyssey 工程师理念体系」表把整条解锁链归给一个理念，与事实不符。Fandom 工程师页逐位确认：三条 Bubble 链都是三种理念混合——Domino Green 战略 → Kit Fowler 力量 → Yarden Bond 动态；Hero Ferrari 动态 → Wellington Beck 战略 → Uma Laszlo 力量；Jude Navarro 力量 → Terra Velasquez 动态 → Oden Geiger 战略。Colonia：Baltanos 动态、Eleanor Bresa 力量、Rosa Dayette 战略、Yi Shen 混合。

**修改**:
- `wiki/engineering.md:529-536`：表头改为「理念 | 专精改装类型 | Bubble 工程师 | Colonia 工程师」，按理念列工程师而非按链；下方说明补上三条链的理念混合关系。`raw/engineering-manifest-5-odyssey.md` 标注为旧版清单，理念分配已过时。
- `wiki/odyssey-materials.md`：改装反查表说明补上"13 位工程师已按 ED Field Manual 与 Fandom 逐位核对"与正反索引关系。

**核验**: 按 ED Field Manual（2026-09-10 复审）、Fandom 各工程师页、NEWP 对照 13 位工程师的套装/武器改装集合；脚本比对 `odyssey-materials.md` 的「工程师 → 提供改装」表与工程师位置表「提供改装」列，**13/13 全部一致，0 差异**。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-04] full-philosophy-labels | 地面工程理念表改装方向改为完整名称

**操作类型**: 措辞完整化（用户："目前的腿子魔改名字都改的太简了，往完整的改"）。承接 fix-philosophy-label / fix-philosophy-label-2。

**修改**: `wiki/engineering.md:531-534` 四个理念的「改装方向」列按 `raw/engineering-manifest-5-odyssey.md:166-169` 原始措辞改为完整名称，分隔符由 `/` 改为 `、`：
- Strategic：背包容量、追踪、稳定性、射程、消音器
- Force：伤害抗性、护盾、近战伤害、弹药、弹匣、换弹（原「爆头」为误写，已在本次修正）
- Dynamic：移动速度、跳跃辅助、冲刺、氧气、操作速度
- Hybrid：爆头伤害、夜视、更轻脚步、掩蔽型消音器

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] fix-philosophy-label-2 | Strategic 改装方向「扫描」改为「追踪」

**操作类型**: 措辞对齐（用户："扫描->追踪"）。承接 fix-philosophy-label。

**修改**: `wiki/engineering.md:531` Strategic 行 `背包容量/扫描/稳定性/射程/消音` → `背包容量/追踪/稳定性/射程/消音`，与原始清单「背包容量、追踪、稳定性、射程、消音器」第二项一致（Enhanced Tracking）。

**未改**: Force 行的「爆头」（原始清单为「换弹」/Reload Speed）未要求，本次不动。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] fix-philosophy-label | Strategic 改装方向「背包」改为「背包容量」

**操作类型**: 措辞对齐（用户："背包->背包容量"）。承接上一条关于理念表缩写的核对。

**修改**: `wiki/engineering.md:531` Strategic 行改装方向 `背包/扫描/稳定性/射程/消音` → `背包容量/扫描/稳定性/射程/消音`，与 `raw/engineering-manifest-5-odyssey.md:166` 的「背包容量、追踪、稳定性、射程、消音器」首项一致。

**未改**: 同表其它缩写与两处语义差异（扫描/追踪、爆头/换弹）用户未要求，本次不动。正文其它「背包」（喷气背包、背包空间、背包管理）为正常用法，不动。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] fix-ody-engineers-locations-mods | 13 位地面工程师位置统一星系名并补改装列

**操作类型**: 数据核对与补全（用户："看看其他腿子工程师是不是也是这种情况，以及在合适的地方补充他们能魔改什么"）。承接 fix-kit-fowler-location。

**核对来源**: ED Field Manual《Engineers》（2026-09-10 复审，Inara 工程师目录为主要依据），逐位确认 13 位 Odyssey 工程师的星系与定居点。

**结论**: 其余 12 位全是同一种情况——位置列把**天体编号**当成了星系名（Orishis 4、Bayan 7 B、Siris 5 C、Jolapa 6 A、Xuane A 3、Aurai 1 A、Shou Xing 1、Candiaei 9 C、Deriso 3 A、Desy 7 A、Kojeara 4 B、Einheriar 1 A）。已全部改为星系名（Orishis / Bayan / Siris / Jolapa / Xuane / Aurai / Shou Xing / Candiaei / Deriso / Desy / Kojeara / Einheriar），定居点名保留在后。

**补全改装**: `wiki/odyssey-materials.md` 的 Bubble（9 位）与 Colonia（4 位）工程师表新增「提供改装（套装 / 武器）」列，逐位列出该工程师可装的改装；与原有「工程师 → 提供改装」反查表一致并互相补充（正向查找 / 按改装反查）。两张表下各加口径说明。

**备注**: 未改 `raw/` 原始存档；`log.md` 历史记录不改写。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] fix-kit-fowler-location | Kit Fowler 位置写星系名而非星球编号

**操作类型**: 数据修正（用户指出："Capoya 2是星球，这里还是写星系吧"）。

**核对**: Inara / Fandom / EDSM / ED Field Manual 均确认 Kit Fowler 位于 Capoya 星系的 The Last Call；Fandom 表中 `Capoya` 为星系、`2` 为天体（星球）编号，解锁条件「向酒保出售 Opinion Polls」本身无误。

**修改**: `wiki/odyssey-materials.md:482` 位置列 `Capoya 2 / The Last Call` → `Capoya / The Last Call`。

**备注**: 表中其他工程师行仍带天体编号（如 Orishis 4、Bayan 7 B），本次只按用户指出的这一行修正；如需整列统一为星系名可再处理。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] translate-batch-15 | 收尾剩余未改页的少量裸英文/反向注记

**操作类型**: 中文化批次 15（用户："继续修改"；扫描剩余 11 个未改内容页，仅 4 处为可译项）。

**修改文件**:
- `wiki/permits.md`：`Permit（许可）`→许可（Permit）（修正反向注记）、`当前 presence`→当前活跃情况
- `wiki/system-states.md`：BGS 状态名 Boom/Bust/Famine/Outbreak → 经济繁荣（Boom）/经济衰退（Bust）/饥荒（Famine）/瘟疫爆发（Outbreak）
- `wiki/population.md`：`TBD（待定）`→待定（TBD）（修正反向注记）

**保留**: 其余未改页的英文均为 Fandom/Inara/Discord 等来源与工具名、星系/船型/商品专名、数据表分类名、`Coup` 社区术语说明、`Bug` 通用借词、缩写与 LaTeX 公式，无需中文化。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] unify-supercruise-and-glossary | 全局统一「超巡」并补齐术语表

**操作类型**: 术语口径全局统一（用户："supercruise→超巡"，经确认范围为全局：英文 Supercruise/supercruise 与中文 超巡航 全部改为 超巡，含复合词、标题、术语表）+ 术语表补漏（用户问："你新增的汉化内容有没有加入中英对照表"）。

**全局统一**:
- `wiki/` 22 个文件 + `raw/glossary-zh-en.md`：中文「超巡航」100 处 → **超巡**（含 超巡航辅助→超巡辅助、超巡航过充FSD→超巡过充FSD、标题与索引摘要）
- 正文裸英文 `supercruise`/`Supercruise` → 超巡（ship-operations / fsd-technology / supercruise-hyperspace / pvp / modules-core / modules-optional 共 10 处）；修正合并后重复的「超巡 / 超巡」「Low Wake（超巡 / 超巡 Supercruise）」注记
- 保留：英文模块名 `Supercruise Assist`、`Supercruise Overcharge`（表格与标题中的原文）、文件名与 wikilink `supercruise-hyperspace`、缩写 SCO/SCA

**术语表补漏**: 审计 51 个本会话新增/启用译名，发现 12 个在 `raw/glossary-zh-en.md` 或 `wiki/abbreviations.md` 全量表中缺失。两表均追加「34. 本次新增译名与别名 (2026-12-03)」共 12 行：油勺、NPC船员、共乘玩家、箔条、散热片、物品、数据、FSD注入、超巡过充、研究型无人机、守护者充能柱、未受控。复审 51/51 全覆盖。

**说明**: 其余新增译名此前已在两表（超空间/超巡、发电机、多管机炮、电磁炮、寰宇制图、Vista 基因学、拦截机、护盾电池库、热能管道、巩固/争取/稳固星系/附庸星系/治外星系/开拓中星系/争夺星系 等）；派生短语（非法回收、内战回收等）不单列。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] translate-batch-14 | 首次触及 3 个未改页（星系图/天体/站点）

**操作类型**: 中文化批次 14（用户："继续吧"，承接"还有多少个文件没有修改"统计；从 14 个未改内容页中先处理裸英文较集中的 3 页）。

**修改文件**（9 处）:
- `wiki/galaxy-map.md`：Universal Cartographics→寰宇制图、FSD Injection→FSD注入、Supercruise Assist→超巡航辅助
- `wiki/celestial-bodies.md`：gas giant→气态巨行星、Research Limpet→研究型无人机
- `wiki/alien-sites.md`：Interceptor→拦截机、supercruise→超巡航、Guardian Energy Pylon→守护者充能柱、Pylon→充能柱

**保留**: UI 标签与下拉项（Map View Configuration、Overview/Expansion/Control、Route Settings、Basic/Standard/Premium）、路线/工具名（Road to Riches、Jet Cone Boost）、天体专名与数据表字段保持英文；`Supermassive Black Hole` 等专名未改（避免新增无表依据译名）。

**备注**: 均为术语表已有条目（寰宇制图/FSD注入合成/超巡航辅助/气态巨行星/研究型无人机控制器/拦截机/充能柱/超巡航）。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] refine-crew-term | Crew 按语境区分 NPC船员 / 共乘玩家

**操作类型**: 用户口径修正（"Crew→NPC船员"；经确认仅用于 NPC 雇佣语境，多船员共乘语境改用"共乘玩家"以免与真人玩家混淆）。承接 translate-batch-13。

**修改文件**:
- `wiki/ship-operations.md`（15 处）：雇佣/席位语境→**NPC船员**（3 名 NPC船员、2 个 NPC船员座位、已雇 NPC船员、NPC船员救援与保险、NPC船员从 Harmless 雇起、角色面板/舰载机操控/标题等）；多船员共乘语境→**共乘玩家**（肉身共乘玩家、每名共乘玩家获得额外 PIP、共乘玩家自身飞船、有共乘玩家时最多 2 架、Multicrew 表行）；规范"NPC 船员"写法为 NPC船员
- `wiki/ships.md`（1 处）：共乘 Crew 不能开 → 共乘玩家不能开

**保留**: UI 按钮/服务名 `Invite to Crew`、`Find Telepresence Crew`、`Crew Lounge` 保持英文；`NPC Crew（NPC船员）` 标题保留英文术语；`raw/glossary-zh-en.md` 飞船属性表 `Crew:N` 为原文字段，保留。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] translate-batch-13 | Odyssey 材料分类/船员/箔条/任务类型

**操作类型**: 中文化批次 13（用户："继续中文化"，在推送 10 个本地提交后继续）。

**修改文件**:
- `wiki/odyssey-materials.md`（17 处）：`Assets`→资产（首次 `资产（Assets，组件）`）、`Goods`→物品、`Data`→数据；正文裸分类名改为中文，表格与小节标题的英文分类名保留
- `wiki/ship-operations.md`（10 处）：`Crew`→船员（首次标注 `船员（Crew）`）、`Chaff`→箔条、`Heat Sink`→散热片；UI 按钮（Invite to Crew / Crew Lounge / Telepresence Crew）与表格单元格保留英文
- `wiki/missions.md`（9 处）：`Massacre`→屠杀任务、`Recovery`→回收任务、`Illegal Recovery`→非法回收、`Civil War Recovery`→内战回收、`Data Recovery/Theft`→数据回收/盗窃；任务类型列表补中文对照

**备注**: 所用译名均已有术语表依据（屠杀任务/回收任务/箔条发射器/资产/船员；Assets-Goods-Data 见"步战材料"条目）。未改数据表、Fandom 来源页名列表、属种名与缩写。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] rename-high-low-wake | 高跳/低跳改为超空间/超巡

**操作类型**: 术语口径修正（用户："高跳/低跳 应该改为超空间和超巡"）。此前 `log.md` 已记录该口径但正文未落地，本次全库执行。

**映射**: 高跳 → **超空间**（High Wake / Hyperspace Jump）；低跳 → **超巡**（Low Wake / Supercruise）。派生词同步：高跳尾流→超空间尾流、低跳尾流→超巡尾流、低Wake→超巡。

**修改文件**:
- `wiki/supercruise-hyperspace.md`（10+8）、`wiki/ship-operations.md`（8+5）、`wiki/fsd-technology.md`（4+3）、`wiki/security.md`、`wiki/pvp.md`、`wiki/index.md`、`wiki/new-player-guide.md`、`wiki/guide-links.md`、`wiki/source-community-posts.md`
- `wiki/abbreviations.md`（4+5）与 `raw/glossary-zh-en.md`（3+4）术语表同步：词条改为 超空间 (High Wake) / 超巡 (Low Wake)，释义"超空间星系间跳跃"→"跨星系超空间跃迁"、"超巡航进入/退出"→"超巡（Supercruise）进入/退出"
- `skill/wiki-manager.md` 示例 "High Wake / 高跳"→"High Wake / 超空间"

**保留**: 历史日志（`log.md`）、`raw/` 原始资料存档、`audit/` 历史报告、`.stashed_ideas/` 旧提案中的旧词不改写；`security.md` 的社区俗称"大跳"保留。属种名、缩写与英文页名不动。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] translate-batch-12 | 补齐正文裸英文术语与 PP 旧译名残留

**操作类型**: 中文化批次 12（承接前 11 批；用户："继续中文化"）

**修正 PP 旧译名残留**（上一批 align-remaining-terms 遗漏）:
- `guide-links.md`、`powerplay.md`、`rare-commodities.md`：**Acquisition（获取）→ 争取**、**Reinforcement（强化）→ 巩固**
- `new-player-guide.md`：裸 Acquisition 星系 → 争取（Acquisition）星系
- `colonization.md`：Expansion（扩展中）→（开拓）、Contested（多方争夺）→（争夺）、"逐级强化至 Fortified"→巩固
- `index.md`：势力玩法摘要"强化与削弱"→巩固与削弱

**正文裸英文术语翻译**（首次出现 中文（English），后续用中文）:
- 核心模块/服务：`ship-operations.md` Sensors→传感器、Thrusters→推进器、Distributor→能量分配器、Bulkheads→船体装甲；`crime-and-punishment.md` Sensors/Fuel Scoop→油勺；`engineering.md` Life Support→生命维持系统、Fuel Scoop、Refinery→精炼；`mining.md` Fuel Scoop；`fleet-carriers.md` Bartender→酒保
- NPC 服务：`Tech Broker`→科技经纪商（`guardian-technology.md`、`alien-species.md`、`lore.md`）；`Technology Broker`→技术经纪人（`materials.md`，按术语表）；`Interstellar Factors`→星际代理人（`bounty-hunting.md`、`crime-and-punishment.md`、`trade-optimization.md`、`upcoming.md`）
- 机制：`Lockdown`→戒严（`materials-trading.md`）、`Control Score`→控制分数（`colonization.md`、`powerplay.md`）、`Strategic view`→战略视图（`powerplay.md`）、`capital ship`→资本舰（`operations.md`）

**重复注记清理**: `fleet-carriers.md`、`ship-operations.md` 三处重复英文括注（Fleet Carrier / mass lock / Silent Running）删除。

**备注**: 仅改正文，数据表与 Fandom 来源页名列表保留英文；属种名、缩写不动。术语均为 `raw/glossary-zh-en.md` 已有条目，无需新增。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] align-remaining-terms | 对齐站点其余用语（PP 状态与模块）

**操作类型**: 术语口径补漏（承接 ingest-winfxk-lexicon；用户："然后更新一下wiki里的用语"）

**修改文件**:
- `raw/glossary-zh-en.md`、`wiki/abbreviations.md` 全量对照表：Reinforcement 强化→**巩固**、Acquisition 争夺→**争取**、Contested 竞争星系→**争夺星系**、Exploited 开发星系→**附庸星系**、Fortified 巩固星系→**稳固星系**、Unoccupied 无主星系→**治外星系**、Expansion（PP）扩张中星系→**开拓中星系**、Shield Cell Bank 护盾能量电池→**护盾电池库**、Thermal Conduit 导热通道→**热能管道**；控制等级说明改为 未受控/附庸/稳固/要塞
- `wiki/abbreviations.md` 速查表：Expansion 扩张→开拓（注明 BGS 状态仍作扩张）、Uncontrolled 未控制→未受控、Exploited 被开发→附庸、Fortified 被强化→稳固、Acquisition 获取→争取、Reinforcement 强化→巩固
- `wiki/powerplay.md`（11 处）、`wiki/guide-links.md`、`wiki/ship-operations.md` 同步上述口径

**备注**: BGS 的 Expansion 状态仍用"扩张"；"强化AX多管机炮"等非 PP 语境的"强化"未改。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] ingest-winfxk-lexicon | 导入 ed.winfxk 社区词库并以站内用词为准

**操作类型**: 新资料导入（Ingest，五阶段）+ 术语口径迁移（用户："以他们为准"，经确认范围为全部按站点用词）

**数据来源**: `https://ed.winfxk.com/list` →「词库清单」；公开接口 `/api/lexicon/public?page=N&keyword=`（0 起、共 6 页、89 条）。贡献者 CMDR leonora、Samar!tan、Winf、LBV 2012-26、chrookee 等。社区内容非官方公告。

**归档**: 新增 `raw/lexicon-winfxk.json`（完整 content/contributor/createDate）与 `raw/lexicon-winfxk.md`（词条索引）；新增摘要页 `wiki/source-lexicon-winfxk.md`；`wiki/index.md` 资料摘要表登记。

**全库术语迁移**（覆盖用户此前定的译名）:
- 发电厂 / 动力装置 → **发电机**（50+8 处）
- 动力分配器 → **能量分配器**（12）
- 多管炮 → **多管机炮**（62）
- 磁轨炮 → **电磁炮**（21）
- 脉冲串激光 → **爆发激光**（2）
- 宇宙测绘学 → **寰宇制图**（16）
- 维斯塔基因组学 → **Vista 基因学**（26）
- 等离子弹头 → **油弹**（2）

**其他更新**:
- `wiki/abbreviations.md` 新增「社区黑话与工程缩写（ed.winfxk 词库）」25 行：oc/rf/srb/hd/hc/tc/drag/tlb/revb/反馈、抱抱、狗蛋、土炮、原力、站炮、电池、双编盾、油星、瓜族科技、挖坟、atr、reverski 等；MC 释义改为多管机炮
- `wiki/bgs.md`、`wiki/new-player-guide.md` 维护时长由 30–60 分钟改为**约 90 分钟**（站点口径）
- `wiki/source-community-posts.md` 原文摘要用词同步

**备注**: `log.md` 历史记录与 `source-lexicon-winfxk.md` 的「旧用词对照表」保留旧词不改写。校验 `python audit/check_wiki.py` 为 0 errors。本地提交不推送。

## [2026-12-03] translate-batch-11 | 第十一批：信号源/材料交易/治安/PvP/赏金页

**操作类型**: 术语翻译（继续本地提交不推送）

**修改文件**: `wiki/signal-sources.md`（高能排放、内乱、瘟疫爆发、安居乐业、脑树、资源提取点）、`wiki/materials-trading.md`（编码排放、战斗余波）、`wiki/security.md`（高跳/低跳，修正"大跳/低跳"写法）、`wiki/pvp.md`（静默飞行、拉力驱动）、`wiki/bounty-hunting.md`（资源提取点、赏金券）。

**备注**: 修正重复标注与双括号标题。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-03] translate-batch-10 | 第十批：采矿/战区/势力/武器页

**操作类型**: 术语翻译（继续本地提交不推送）

**修改文件**:
- `wiki/mining.md` — 采矿连发器、Mk II 采矿多用途无人机控制器、守护者等离子充能器、脉冲波分析仪、震波装药发射器、磨料爆破器、收集无人机、采矿激光、精炼厂、海盗袭击、安居乐业、投资
- `wiki/conflict-zones.md` — 内战（Civil War）、前线解决方案、战斗债券、反异形战区、电弧切割器、导弹挂架、要塞航母、屠杀（Massacre）
- `wiki/powerplay.md` — 势力联系人（Power Contact）、要塞航母（Stronghold Carrier）×4
- `wiki/modules-weapons.md` — 机制散文中的武器名中文化（碎片炮、等离子加速器、导弹挂架、鱼雷发射器、水雷发射器、采矿激光、守护者碎片炮、AX 多管炮、冲击炮、科技经纪商等）；10 个章节标题统一为「中文（English，代号）」

**备注**: 表格内英文原名保留；修正了重复标注（如"内战（Civil War）（内战）"）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-9 | 第九批：探索与核心模块术语

**操作类型**: 术语翻译（继续本地提交不推送）

**修改文件**: `wiki/exploration.md`（宇宙测绘学、发现扫描器、水世界、燃油鼠、行星进近套件）、`wiki/modules-core.md`（发电厂、动力分配器、生命维持系统、燃料罐、科技经纪人）。仅处理散文，数据表保留游戏原名。

**备注**: 清理了首轮标注错位（发现扫描器重复标注）、混合写法（Advanced 行星进近套件、Guardian Hybrid 发电厂）与多余空格。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-8 | 第八批：飞船操作页术语

**操作类型**: 术语翻译（继续本地提交不推送）

**修改文件**: `wiki/ship-operations.md` — 发电厂（Power Plant）×7、高跳（High Wake）×8、低跳（Low Wake）×5、静默飞行（Silent Running）×3、生命维持系统（Life Support）×5、舰载机库（Vessel Hangar）×6、水世界（Water World）×1、质量锁定（Mass Lock）/质量锁定系数（Mass Lock Factor）；修正旧译"动力装置"为发电厂，清理重复英文标注与多余空格。

**备注**: 正则替换跳过已有中英标注；校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-7 | 第七批：社区组织与服务（含燃油鼠译名）

**操作类型**: 术语翻译（用户："燃料鼠->燃油鼠"；继续本地提交不推送）

**修改文件**（8 页 + raw 对照表）:
- `wiki/squadrons.md`、`wiki/fleet-carriers.md`、`wiki/galaxy.md`、`wiki/tools-and-resources.md`、`wiki/player-groups.md` — 舰队航母（Fleet Carrier）、兑换办公室、安全仓库、要塞航母、财富之路（Road to Riches）、燃油鼠（Fuel Rats）、船体海豹（Hull Seals）、宇宙测绘学、维修型无人机控制器
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md`、`wiki/source-ed-steam-beginner-guide.md` — 燃料鼠全库改为燃油鼠
- 修正 `wiki/player-groups.md` 首次标注产生的重复括号（The 燃油鼠（Fuel Rats）（燃油鼠）→ 燃油鼠（Fuel Rats）；船体海豹同理）

**备注**: 正则替换跳过已存在的中英标注，避免重复；Fandom 来源页名列表保留英文。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-6 | 第六批：BGS/犯罪与行动任务术语

**操作类型**: 术语翻译（用户关闭 VPN，本批本地提交不推送；沿用"首次标注中英、后续中文"）

**修改文件**（7 页）:
- `wiki/upcoming.md`、`wiki/version-history.md` — 执法与秩序（Law & Disorder）、记录清理（Record Cleaner）
- `wiki/anarchy-factions.md` — 执法与秩序、材料交易商、安居乐业（Civil Liberty）、内乱（Civil Unrest）、戒严（Lockdown）、黑市（Black Market）、监狱殖民地
- `wiki/crime-and-punishment.md` — 执法与秩序、拘留中心（Detention Centre）、战斗债券（Combat Bond）、恶名度衰减（Notoriety decay）
- `wiki/factions.md` — 内乱（Civil Unrest）
- `wiki/operations.md`、`wiki/missions.md` — 舰队航母、前线解决方案、导弹挂架、侦察型无人机控制器、客舱、热排放、联合作战任务、燃料采集器、编码排放

**备注**: 修正了首轮脚本产生的重复标注（如"拘留中心（Detention Centre）（拘留中心）""客舱（客舱）"）；Fandom 来源页名列表保留英文。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] mrp-heat-note | MRP 不阻抗过热模块伤害

**操作类型**: 机制澄清补充（用户："加上注释，不能阻抗过热模组伤害"）

**修改文件**: `wiki/modules-optional.md` MRP 机制澄清段与 `wiki/abbreviations.md` MRP 速查条目，均补注「不能阻抗过热造成的模块伤害——热量导致的模块损坏不进入 MRP 的伤害重定向，只能靠降温和散热管理预防」。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] mrp-clarify | 澄清 MRP 的"模块保护"不是护盾

**操作类型**: 机制澄清（用户问："MRP 为所在槽的护盾提供额外模块保护，这个护盾是哪里来的？"）

**修改文件**:
- `wiki/modules-optional.md` — MRP 段补「机制澄清」：内部模块没有护盾；「模块保护 %」是伤害重定向比例，导入 MRP 自身完整度池（普通 5D 为 350），耗尽即烧毁、可用 AFMU/站点维修，不自动回充；多个 MRP 叠加递减 60%/84%/93%；守护者 MRP 额外抵御 HUD 干扰与强制重启；指出"所在槽护盾"的说法是把 MRP 与守护者护盾增强包（GSRP）混淆或比喻
- `wiki/abbreviations.md` — MRP 速查条目改为"把伤害重定向到自身完整度池（不是护盾）"，相关页补 [[modules-optional]]

**数据来源**: NEWP Shipyard & Outfitting 指南、Fandom 游戏内描述（2026-12-02 核对）。

## [2026-12-02] exo-conditions-fill | 补齐外生物学表格的出现条件

**操作类型**: 内容补全（用户："看起来有部分生物没有具体的出现条件？"）

**修改文件**:
- `wiki/exobiology.md` — 高价值物种表 12 行的「环境」由"见 [[alien-species]]"改为具体条件（Ice/Oxygen 143–199 K、HMC/Ammonia 等 61–450 K、SO₂ 大气、火山/地热区、材料决定型标注等）；「各属价值范围」表新增第 4 列「典型环境（属级摘要）」，21 属条件取自 [[alien-species]] 属总览；两处说明同步
- `wiki/alien-species.md` — 「全物种明细」表上方补指引：本表为价值速查，完整条件见属总览/高价值物种具体环境/物种级专属条件/脑树各物种环境

**备注**: 条件均来自 wiki 已有记录（Canonn 物种页、DSN、Fandom Brain Tree/Electricae，已在 [[alien-species]] 标注来源），未引入新外部数据。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] rename-interceptor | 拦截者 → 拦截机

**操作类型**: 译名修正（用户："拦截者->拦截机"）

**修改文件**: `wiki/anti-xeno.md`（13）、`wiki/abbreviations.md`（2）、`wiki/commodities.md`（5，商品描述中的 Thargoid Interceptor-class）、`wiki/index.md`（1，Thargoid 专名汉化列表）、`raw/glossary-zh-en.md`（1）

**备注**: `wiki/supercruise-hyperspace.md` 的"拦截者"指执行拦截的飞船（执法舰/赏金猎人/海盗），不是 Thargoid Interceptor 舰种，故保留；`log.md` 历史记录不改写。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] rename-final-terms | 冷环 / 强化AX多管炮 / 救援巨舰

**操作类型**: 译名修正（用户："低温轨道是冷环"、"Enhanced AX 多管炮译作强化AX多管炮吧"、"救援巨型飞船=救援巨舰"）

**修改文件**:
- `wiki/anti-xeno.md` — 冷环绕 ×11 → 冷环（含首次标注）；增强型 AX 多管炮 / Enhanced AX 多管炮 ×3 → 强化AX多管炮；救援巨型飞船 ×4 → 救援巨舰
- `wiki/abbreviations.md`、`raw/glossary-zh-en.md` — Cold Orbiting 词条中文改为冷环；Enhanced AX Multi-Cannon 词条由「改良版AX多管炮」改为强化AX多管炮；Rescue Megaship 词条由「救援巨型飞船」改为救援巨舰（两处）
- `wiki/index.md`、`wiki/ship-operations.md` — Cold Orbiting / Cold Orbit 散文中文化为冷环并首次标注英文

**备注**: `modules-weapons.md` 数据表内的 `Enhanced AX Multi-Cannon` 为游戏原名，保留英文。本条之前的日志为历史记录，不改写。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-5 | 第五批：外星站点与反异形页

**操作类型**: 术语翻译（沿用"首次标注中英、后续中文"；专名与数据表英文保留）

**修改文件**:
- `wiki/alien-sites.md`（28 处）— 远古遗迹（Ancient Ruins）、守护者建筑（Small/Large Guardian Structure）、守护者航标（Guardian Beacon）、守护者防卫无人机（Guardian Sentinel）、防卫无人机（Sentinel）、远古遗物/远古数据终端/远古钥匙、守护者舰载机蓝图片段、点防御炮塔（Point Defence）、科技经纪商（Tech Broker）；章节标题同步中文化（无外链锚点）
- `wiki/anti-xeno.md`（14 组全局替换 + 14 处首次标注 + 6 处空格/措辞清理）— 冷环绕（Cold Orbiting）、救援巨型飞船（Rescue Megaship）、AX 多管炮、拦截者（Interceptor）、侦察者（Scout）、停机力场中和器（Shutdown Field Neutraliser）、八角脉冲中和器、非人类信号源（NHSS）、AX 导弹挂架、守护者高斯炮、热排放光束激光、发电厂（Power Plant）

**备注**: 两页的章节标题均无外部锚点引用，故可中文化；Fandom 来源页名列表、飞船名与蓝图专名保留英文。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] dss-efficiency-expand | 扩充 DSS 效率扫描内容

**操作类型**: 内容补全（用户："DSS的效率扫描相关内容过于简略"）

**数据来源**: Fandom ED Wiki `Detailed Surface Scanner`（2026-07-29 抓取）与 Remlok Industries 探索指南、INARA 日志（2022-11-14）、Deep Space Network 探索入门交叉核对。

**修改文件**:
- `wiki/exploration.md` — 扫描工具链第 3 点修正"效率目标随天体半径变化"为"按天体质量确定（约 2–22 枚）"；新增「DSS 效率扫描（Efficiency Target）」小节，含效率目标范围（2–22，小卫星 2、气巨 21–22、高价值世界 6–7）、奖励机制（测绘档 FSS 4× → 5×，即 +25%）、与首发现/首绘叠加、探针弹匣/自动补充、弧线瞄准、90% 自动补全、环带分段规则、探针半径（stock 20 / G5 30 / 预改 V1 40）
- `wiki/ship-operations.md` — DSS 探针测绘节同步效率奖励数值与环带分段规则
- `raw/glossary-zh-en.md`、`wiki/abbreviations.md` — 「Efficiency Target」词条补齐目标范围与 +25% 奖励

**备注**: Fandom 只写"获得 credit bonus"，具体 4×→5× 由 Remlok 与 Deep Space Network 两处独立来源确认（+25%）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] rename-three-utility-terms | 三处功能挂载译名修正

**操作类型**: 译名统一（用户："异种扫描仪 -> 异形扫描仪，干扰弹发射器是chaff么，箔条发射器吧，点防御 -> 点防御炮塔"）

**修改文件**（6 个）:
- `wiki/modules-utility.md`（异形扫描仪 ×8、箔条发射器 ×2、点防御炮塔 ×2）
- `wiki/engineering-blueprints.md`（箔条发射器 ×4、「干扰箔发射器」旧译一并统一；点防御炮塔 ×5）
- `wiki/engineering.md`、`wiki/modules.md`、`wiki/abbreviations.md`、`raw/glossary-zh-en.md` 同步

**备注**: 「反异种」「异种研究」等无关用法保留；数据表内的英文原名（Chaff Launcher、Point Defence、Xeno Scanner）保留。`log.md` 历史记录不改写。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] caustic-in-abbrev | 缩写表采用社区俗称腐蚀片

**操作类型**: 对照表调整（用户："缩写表是不是应该用社区俗称"）

**修改文件**: `wiki/abbreviations.md` — 「外星生物/反异形」速查表在 Caustic 行后新增 `Caustic Sink | 腐蚀片 / 腐蚀吸收器 | 社区俗称腐蚀片，正式译名腐蚀吸收器…`；「全量中英文术语对照表」词条中文改为「腐蚀片（腐蚀吸收器）」，释义改为「社区俗称腐蚀片，正式译名腐蚀吸收器；类似散热片但用于清除腐蚀物质」。`raw/glossary-zh-en.md` 同步同一词条。

**备注**: 只调整对照表呈现方式，各实体页仍用正式译名「腐蚀吸收器（Caustic Sink）」，并已在 [[modules-utility]] 注明社区俗称。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] caustic-sink-rename | Caustic Sink → 腐蚀吸收器（社区俗称腐蚀片）

**操作类型**: 译名修正（用户先指出"腐蚀性水槽发射器不对，是对应 heat sink 但清除腐蚀用"，后定名"腐蚀吸收器发射器吧"，并要求"提一下社区也叫他腐蚀片"）

**修改文件**（8 页）:
- `wiki/modules-utility.md` — 腐蚀吸收器发射器（Caustic Sink Launcher），机制段补注"社区俗称腐蚀片发射器"
- `raw/glossary-zh-en.md`、`wiki/abbreviations.md` — 词条「腐蚀吸收器 | Caustic Sink」释义补"社区俗称腐蚀片"；Maelstrom 风暴条目同步
- `wiki/anti-xeno.md`（3）、`wiki/materials.md`（4）、`wiki/fsd-technology.md`、`wiki/ship-operations.md`、`wiki/lore.md` — 裸英文 Caustic Sink(s) 与旧译"腐蚀性水槽"统一为腐蚀吸收器（首次标注中英）

**备注**: 上一批日志中的"腐蚀性水槽发射器"为历史记录，按不改写原则保留。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] translate-batch-4 | 第四批通用术语中文化

**操作类型**: 术语翻译（沿用"首次标注中英、后续中文"；属种名与数据表内游戏原名保留英文）

**修改文件**（14 页）:
- `wiki/engineering.md`（24 处）— 脑树（Brain Trees）、红币（Merc Coins）、月神套装（Artemis）/基因采样器、守护者科技经纪人（Guardian Technology Broker）。章节标题「MercGear — Merc Coins 改造项目」因有 3 处外链锚点保留英文
- `wiki/modules-utility.md`（17 处）— 概述与「机制补充」散文：脉冲波分析仪、赏金券扫描仪、货舱扫描仪、异种扫描仪、尾流扫描仪、护盾增强器、干扰弹发射器、散热片发射器、点防御、停机力场中和器、八角脉冲中和器、腐蚀性水槽发射器。表格「名称」列保留英文（页面说明已改写为"表格保留英文名便于与 EDSY 核对；正文用中文译名"）
- `wiki/odyssey-materials.md`（7）、`wiki/odyssey.md`（5）、`wiki/fleet-carriers.md`（4）、`wiki/operations.md`（5）、`wiki/community-goals.md`（2）、`wiki/ranks.md`（2）、`wiki/engineering-blueprints.md`（4）、`wiki/unlockables.md`（2）、`wiki/tools-and-resources.md`（2）、`wiki/alien-sites.md`（2）、`wiki/squadrons.md`（1）、`wiki/conflict-zones.md`（1）— 月神套装（Artemis）、红币（Merc Coins）、维斯塔基因组学（Vista Genomics）、宇宙测绘学（Universal Cartographics）、基因采样器、首踩（First Footfall）、守护者科技经纪人等

**备注**: 数据表服务名/模块名与专有名词（INARA Technology Broker、Fandom 来源页名、玩家组织名等）保留英文；`player-groups.md` 的 Artemis 是星系名，未改。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] restore-hidden-exceptions | 恢复 7 个隐藏模块的例外

**操作类型**: 数据库清理后续调整（用户："Mk II Ablative 装甲 加回去吧，32/64的耐腐蚀货舱应该是活动奖励我记得"；经选项确认加回装甲 + Cap 32/64）

**修改文件**: `raw/module/cbh.json`（10，恢复 5 个 Mk II Ablative 装甲）、`raw/module/icr.json`（16，恢复 Anti-Corrosion Cargo Rack Cap: 32/64）、`_index.json`/`_by_type.json`（各 951）。恢复时**去掉 `hidden` 标记**，按原排序插回。`raw/module/README.md` 总数 944→951、cbh 5→10、icr 14→16，并注明例外清单。

**备注**: 保留移除的 14 个为 Cap: 4 防腐货舱、Vessel/PVH 机库船专属副本（12）、Limpet Control。Cap 32/64 防腐货舱经查证确为社区目标（CG）等奖励途径获得（论坛 CG 奖励记录），属可获得的真实模块，故恢复。全库 `raw/module/` 仍无 `"hidden"` 字段。

## [2026-12-02] wolf-rayet-translation | Wolf-Rayet → 沃尔夫-拉叶

**操作类型**: 译名统一（用户："Wolf-Rayet = 沃尔夫-拉叶"）

**修改文件**: `wiki/celestial-bodies.md`（6 处，含分类表首次标注、章节标题、亚型表、稀有度说明）、`wiki/alien-species.md`（恒星型列表）、`wiki/exploration.md`、`wiki/index.md`（首次标注中英、后续中文）。`raw/glossary-zh-en.md` 与 `wiki/abbreviations.md` 的「19. 探索与扫描」补词条「沃尔夫-拉叶 | Wolf-Rayet」。

**备注**: `wiki/log.md` 历史记录中的 Wolf-Rayet 按不改写原则保留；`wiki/rare-commodities.md` 的「Wolf Fesh（沃尔夫鱼片）」是另一商品名，不属本词。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-02] remove-hidden-modules | 移除 hidden:1 隐藏模块

**操作类型**: 数据库清理（用户："需要移除所有json里 hidden：1的模块，隐藏模块不入库"）

**修改文件**: `raw/module/` 下 7 个 JSON —— 单类文件 `cbh.json`（10→5）、`icr.json`（17→14）、`ifh.json`（12→6）、`ihblc.json`（21→20）、`ipvh.json`（18→12），聚合文件 `_index.json`、`_by_type.json`（各 965→944）。共移除 **21 个**隐藏模块：Mk II Ablative 系列装甲 ×5、Anti-Corrosion Cargo Rack ×3、Limpet Control ×1、Large/Mk II Large Planetary Vehicle Hangar ×6、Vessel/Mk II Vessel Hangar ×6。`raw/module/README.md` 总数 965→944、对应类型变体数同步，并补注"隐藏模块不入库、后续抓取需过滤"。

**备注**: 移前已做结构化检查，其他 JSON（飞船配置、模块字段）无对这些模块 ID 的数值引用；回写格式 `json.dumps(indent=2, ensure_ascii=False)` 与原文件一致（已验证 round-trip 无差异）。全库 `raw/module/` 已无 `"hidden"` 字段。用户在本轮对 `wiki/ship-operations.md` 的描述改动随本次一并提交。

## [2026-12-01] rename-guardian-fsd-final | 守护者FSD增强 → 守护者FSD增强器

**操作类型**: 译名微调（用户："守护者FSD增强器吧"）

**修改文件**: 全库 13 处，将上一轮的"守护者FSD增强"统一改为"守护者FSD增强器"（对照表、galaxy、guardian-technology、modules-optional、ship-operations、ships ×2、source-ed-steam-beginner-guide、engineering、modules、raw glossary ×2）。`log.md` 历史记录保留原写法不改写。

**备注**: 英文 Guardian FSD Booster 不变；校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] rename-guardian-fsd | 守护者FSD助推器 → 守护者FSD增强

**操作类型**: 译名统一（用户："守护者FSD增强吧"）

**修改文件**: 全库 13 处（含带空格写法"守护者 FSD 助推器"）：`wiki/abbreviations.md`（对照表 2 处）、`wiki/galaxy.md`、`wiki/guardian-technology.md`、`wiki/modules-optional.md`、`wiki/ship-operations.md`、`wiki/ships.md`（2）、`wiki/source-ed-steam-beginner-guide.md`、`wiki/engineering.md`、`wiki/modules.md`、`raw/glossary-zh-en.md`（2）。`log.md` 中 4 处为历史记录，按不改写原则保留。

**备注**: 对应英文 Guardian FSD Booster 不变；校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] translate-small-pages | 11 页通用术语翻译与模块名整体中文化

**操作类型**: 术语翻译（逐页推进第三批，用户："Guardian FSD Booster 这种应该整体翻译成中文"）

**修改文件**（11 页）:
- `wiki/ships.md` — 基因采样器（Genetic Sampler）、守护者FSD助推器（Guardian FSD Booster，首次标注、后续中文）
- `wiki/galaxy.md`、`wiki/guardian-technology.md`、`wiki/modules-optional.md`（正文 758 行，章节标题保留英文锚点） — Guardian FSD Booster → 守护者FSD助推器（首次标注）
- `wiki/exploration.md` — 维斯塔基因组学（Vista Genomics）、首踩（First Footfall，含"首足"旧译统一）
- `wiki/celestial-bodies.md` — 首踩（含"可首足"→"可首踩"）
- `wiki/facilities.md`、`wiki/influence-management.md`、`wiki/bgs-manipulation.md`、`wiki/ranks.md` — Vista Genomics → 维斯塔基因组学
- `wiki/new-player-guide.md` — 首踩、月神套装（Artemis）

**备注**: 用户明确"有中文译名的完整模块名/专名整体翻译"，故 Guardian FSD Booster → 守护者FSD助推器（对照表既定译名），不再保留英文。属名/物种名与缩写仍保留英文。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] translate-alien-species | 外星生物总目录页英译中

**操作类型**: 术语翻译（逐页推进第二页，承接 `translate-exobiology-pilot`）

**修改文件**: `wiki/alien-species.md` — 25 处，按"首次标注中英、后续中文"：八角（Thargoid）、守护者（Guardian）、基因采样器（Genetic Sampler）、维斯塔基因组学（Vista Genomics）、月神套装（Artemis）、首录（First Logged）、首踩（First Footfall）、脑树（Brain Tree，泛指）、八角尖塔（Thargoid Spire）。等级/表格中的**属名、物种名与结构专名保留英文**（Brain Tree 属行、Thargoid Heart/Spire/Barnacle/Egg、Guardian Sentinel/Structure、Banshee/Scavenger 等），缩写（CCR/DSS/NSP）保留。

**备注**: 属种名保留原则由用户明确。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] keep-genus-names | 属种名保留英文

**操作类型**: 译名范围修正（用户："属种名保留"）

**修改文件**: `wiki/exobiology.md` — 「各属价值范围」表中 83 行"脑树"改回属名原文 `Brain Tree`；属名表其余行（Aleoida、Anemone、Bacterium、Bark Mound、Cactoida 等）本就保留英文。高价值物种表的完整物种名（Fonticulua Fluctus、Concha Biconcavis 等）亦保留原文。

**备注**: 规则明确：属名/种名（及 Canonn、Fandom 等组织名、CCR/DSS 等缩写）保留英文；只翻译有明确中文译名的通用术语（月神套装、基因采样器、维斯塔基因组学、脑树〔泛指材料农场〕、八角、守护者、首踩、首录等）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] thargoid-bawu-translation | 八角译名补充到试点页

**操作类型**: 译名补充（用户："Guardian → 守护者、Thargoid → 八角"）

**修改文件**: `wiki/exobiology.md` — 4 处 Thargoid 按"首次标注中英、后续中文"改写：46 行首次出现写**八角（Thargoid）**（同句 Thargoid Spire 写"八角尖塔（Thargoid Spire）"）、99 行高价值物种表行首改"八角"、132 行改"八角尖塔"。Guardian 在 46 行已是"守护者（Guardian）"，符合口径无需再改。

**备注**: 该译名将随试点页审阅结果推广到其他实体页时沿用。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] translate-exobiology-pilot | 外生物学页英译中试点（首次标注英文、后续中文）

**操作类型**: 术语翻译试点（用户："缩写保留吧，主要是英文单词"，并定译名 Brain Trees→脑树、First Footfall→首踩）

**修改文件**: `wiki/exobiology.md` — 21 处，按"每个术语在本页首次出现标注『中文（English）』、后续只用中文"改写。采用用户口径与新译名：`Artemis→月神套装`、`Genetic Sampler→基因采样器`、`Vista Genomics→维斯塔基因组学`、`Pioneer Supplies→先驱补给`、`Brain Trees→脑树`、`First Footfall→首踩`、`First Logged→首录`、`Second Footfall→第二次踩踏`、`Organic Data→有机数据`、`Guardian→守护者`。等级表的"套装贴花解锁"列由含混的"Artemis 身体绿色"改为"月神套装·身体绿色贴花"等可读格式。

**范围控制**: 缩写（CCR / DSS / FSS / NSP 等）与属种名（Anemone、Bacterium、Tussock、Concha 等）、组织名（Canonn、Fandom、Frontier）**保留英文**，不强行翻译。全库映射表因 Power/Extraction/Basic 等歧义词不宜自动替换，改为逐页人工审阅渐进推进；本页为试点，用户审阅后再决定是否推广到其他实体页。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] sync-raw-glossary-to-wiki | 将 raw 术语表同步回 wiki

**操作类型**: 数据同步（用户："把 raw 同步回 wiki"）

**修改文件**: `wiki/abbreviations.md` — 全量中英文术语对照表节整段替换为 `raw/glossary-zh-en.md` 的正文（raw 的 `## N.` → wiki 的 `### N.`、`### 小节` → `#### 小节`，955 行）；保留本页前面的常用缩写速查表与节标题/说明段不变。同步后 raw 与 wiki 对照表节的译名完全一致（发电厂/动力装置、采矿/提取、脏推、磁轨炮、红隼、金币弹、资源提取点描述等）。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] glossary-zh-names | 统一中文译名并补充 RES 描述

**操作类型**: 译名统一（用户修改，用户口径"以我为准"）

**修改文件**: `raw/glossary-zh-en.md` — 用户审阅术语表后统一中文译名，共 14 处：①译名更正——`动力装置→发电厂`（Power Plant）、`提取→采矿`（Extraction）、`肮脏驱动→脏推`（Dirty Drives）、`轨道炮→磁轨炮`（Railgun）、`进阶多管炮→高级多管炮`（Advanced Multi-Cannon）、`作战多用途控制器→行动多用途控制器`、`舰载战斗机→舰载机`（SLF）；②补中文名——Imperial Eagle→帝国鹰、Kestrel Mk II→红隼、Dolphin→海豚、Corsair→海盗船、ShinrartaDezhra→创世；③`金币弹` 英文由 `Premium Ammo / Plasma Slug` 改为 `Premium Ammo`（强调并非 Plasma Slug 专属）；④将原 `危险级资源提取点（HazRES）` 改为通用 `资源提取点（Resource Extraction Site）`，并由助手按其要求补充中英描述（行星环内持久信号点、Low/High/HazRES 三档、赏金狩猎主场兼提升矿物产出；口径取自 [[bounty-hunting]] 与 [[abbreviations]]）。同一编辑过程还包含编辑器自动列宽对齐（纯格式）。

**备注**: 用户曾两次修改这批译名——第一次被助手的 `git revert e2773cc` 连带撤销（助手误用 `git add -A` 把用户未提交改动裹进自己的提交），第二次为当前工作区改动，已确认保留。后续 git 操作只 `git add` 指定文件，不再使用 `git add -A` / `revert` / `reset` 触碰用户改动。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] glossary-join-tables | 合并术语表续表到主表

**操作类型**: 格式修复（用户："应该是不创建新表格而是接上之前的表格吧"）

**修改文件**: `raw/glossary-zh-en.md`、`wiki/abbreviations.md`（全量对照表节）— 文档原有结构把补充词条用 **空行** 或 **`---` 分隔符** 与前面的表格断开，Markdown 渲染时后续表格行会脱离表格。本次不动内容，直接**删除这些空行与 `---` 分隔符**，让续表行紧接上一张表的末行、渲染为连续表格：raw 合并 30 处（10 空行 + 20 `---`）、wiki 合并 31 处（11 空行 + 20 `---`）。章节标题间合理的 `---`（后跟 `##` 标题）保留 14 个。

**备注**: 曾尝试在每处续表前补新表头（提交 `e2773cc` / `68a1556`），但那会把一张表拆成两张、不符原意，已 revert 并改为合并。raw 33 个 `##` 章节、wiki 33 个 `###` 编号章节均完整。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-12-01] glossary-backfill-v2 | 缩写表词条回填术语表并补充近期内容（重做）

**操作类型**: 数据补全（用户："glossary-zh-en.md 需要进一步补足"、"缩写表里的内容加回术语表，然后开始补充术语表"；审阅时发现首次插入格式错误，已 revert `eea960c` 后重做）

**修改文件**:
- `raw/glossary-zh-en.md` — 新增 **75 行**（589→691 条）：缩写表速查部分缺失词回填（EDDN/EDDI/TTS/EDHM/EDEB/Miner's Tool/NEWP/PTN/FCOC/GCI、魔改、Vessel Hangar/Rhino/SLV、腿子/步战材料、热船/热模块、船体结构完整度/耐久度、装甲硬度/穿透评级、BP/GGG/FD/DSSA/BEZ、Thargoid 尖塔/长刃/镰刀/报丧女妖/亡魂/拦截者/侦察者、PESCO/TDC/FSDB、MGPC/MGSC、Zemina Torval/Nakato Kaine、Profile Analyzer 等）+ 近期新增（Booze Cruise、公共假日(社区活动)、年度节日、Law & Disorder、Record Cleaner、Copperhead、金币弹、双啸、Ana2、Big 3、David Braben、ED Filter、SrvSurvey、Heavy Duty MRP、满级属性等），按主题精确插入 15 个章节。
- `wiki/abbreviations.md` — 全量对照表节同步 +75 行（692 条）；说明改为"约 690 条"并标注 2026-12-01 补足。
- `wiki/index.md` — abbreviations 摘要"400+"改为"690 条"；raw 资料表条目改为"33 章、约 690 条（2026-12-01 补足）"。

**格式教训**: 首次脚本按"章节编号映射"定位导致部分行插到错误章节（§25/§26 词跑进 §22、§1 新行落到 `---` 之后），已全部 revert 重做。v2 按文件各自标题原文精确切分章节、在表格最后一行后插入；§1/§9/§25 末尾有 `---` 分隔符的插到分隔符之前。校验确认新增行均为 4 列且位于表格内（wiki 速查部分原有的 2 列/6 列 Thargoid 与 Powerplay 表非本次改动）。

**备注**: 用户将审阅后再决定是否调整。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] stale-sweep-1130 | 过时内容与索引修正

**操作类型**: 定期严筛 + 修正（用户："再想想可能还有什么过时和遗留内容"）

**修改文件**:
- `wiki/index.md` — `supercruise-hyperspace` 摘要残留旧数值"白矮 ×1.25"，改为 **×1.5（+50%）**（正文与 `abbreviations.md:1124` 早已修正，仅索引漏改）。
- `wiki/tools-and-resources.md` — 维护者工具"当前 v0.1.4"改为"版本号见 Releases 链接"（版本号随发布变化，避免写死过时）。
- `wiki/factions.md` — Ngalinn↔Mainani 快递"可能仍可用"改为**已基本失效**（用户口径：截至 3312 年末殖民潮已覆盖该区域；经典两站快递不再稳定，仅作历史参考）。
- `wiki/ships.md` — 两处 EDSY 来源行补注"本地快照 2026-10-21；线上已更新至 2026-11-21，本表数值取自本地快照"（只改时效标注，未重算数值表）。

**备注**: 按 `data-freshness.md` 的严筛方法（旧年份 + 强断言 + 排除自注）复核，其余命中的条目均自带"待核实/社区口径/已过时"标注，符合规范，未改。用户提到的 PvP 约架规则（`pvp.md`）、Multicrew/NPC 船员（`ship-operations.md`）、Limpet 控制器（`modules-optional.md` 9 类 + 功能总览）经核查**均已完整入库**，非遗漏，故未重复建页。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] development-page | 新建开发页与核心制作人

**操作类型**: 新建页面 + 数据查证（用户问"游戏主要制作人的信息有没有"）

**修改文件**:
- `wiki/development.md`（新建）— 「开发与主要制作人」：核心制作人表（David Braben 创始人/前总监 2022-08 卸任、Piers Jackson 现任总监、Gauthier Verquerre 现任制作人；其他常见名字 Adam Woods/Michael Brookes/作曲 Erasmus Talbot、Jim Croft、Dan Millidge 仅提及不逐一列）；开发背景（COBRA 引擎、Kickstarter £1,578,316/25,681 人、2014–2017 各平台发行、2014-11-14 取消离线模式、Horizons/Odyssey 资料片）；相关页面与来源。
- `wiki/index.md` — 背景设定节新增 `development` 条目。

**佐证**: [Wikipedia: Elite Dangerous（开发团队 infobox）](https://en.wikipedia.org/wiki/Elite_Dangerous)、[Fandom ED Wiki 镜像: Elite Dangerous](https://elite.mistflux.co.uk/wiki/Elite_Dangerous)、[Frontier 论坛五周年回顾](https://forums.frontier.co.uk/threads/celebrating-5-years-of-elite-dangerous.533151)，查询于 2026-11-30。

**备注**: 用户选择只入库核心几人，不列 Wikipedia 完整约 30 人名单（人员会流动、对玩法知识库价值有限）。此前 wiki 仅在 `lore.md:71` 提到 1984 年原版 Braben/Bell，无现代制作人信息。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] community-festivals | 入库 Booze Cruise 与官方年度节日

**操作类型**: 数据查证 + 入库（用户提及"银河之巅有一个酒水节"，要求周期性活动、不要一次性周年庆）

**修改文件**:
- `wiki/galaxy.md` — 银河之巅条目后新增两节：①「社区活动：**Booze Cruise（酒水巡游）**」——BGS 公共假日使 Rackham's Peak 酒类收购价从约 33k 涨到 >270k Cr/吨（48 小时），PTN Sommelier 团队协调、无固定时间表；价格与利润表（Python 280t 约 +7,200 万、Type-8 400t 约 +1.02 亿、航母 22k 酒前期约 4.84 亿收支平衡）；关键机制（仅 M/S 坪、只能靠航母抵达、梯子航线 N-0～N-16、手铐法/自毁等返回方式、单 M 坪停靠技巧）。②「**官方年度节日与活动**」——现实年度官方活动（万圣节解谜送 4 件外观、年末 Holiday Event 的 Twitch Drops/免费 ARX/送礼任务）+ 世界观年度节日表（新年、帝国日、情人节、Kumo 致敬日、Walden Day、Planetfall、圣诞节等 8 项），并注明一次性活动（Colonia 十周年、Distant Worlds、Galactic Summit）不在此列。
- `wiki/index.md` — `galaxy` 摘要加入 Booze Cruise 与官方年度节日。

**佐证**: [PTN Booze Cruise 指南](https://pilotstradenetwork.com/guides/booze-cruise)、[官方 Galnet：Rackham's Peak Outpost Marks Galactic Zenith](https://www.elitedangerous.com/news/galnet/rackhams-peak-outpost-marks-galactic-zenith)、[Frontier 万圣节公告](https://www.elitedangerous.com/en-US/news/elite-dangerous-halloween-event-2022)、[年末 Holiday Event 社区记录](https://www.reddit.com/r/EliteDangerous/comments/18iys79/3309_holiday_event_15th_dec_to_4th_jan_festive/)、[Holiday（Fandom 镜像，CC BY-SA）](https://elite.mistflux.co.uk/wiki/Holiday)，查询于 2026-11-30。

**备注**: 用户明确不要一次性周年庆（Colonia 十周年那种），故只收周期性活动。Booze Cruise 为社区/BGS 驱动、非固定日程；节日内容每年不同，均注明以当年 Galnet/官方公告为准。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] explorer-rank-srv-wording | 修正探索等级 SRV 推进的翻译歧义

**操作类型**: 翻译纠错（用户质疑"SRV 是小车，怎么远离 Sol"）

**修改文件**: `wiki/exploration.md` — 等级章节原写"远离 Sol 驾驶 SRV、发现新材料、完成 VIP 客运任务等也有少量进度"，改为按 Fandom 原文重译：等级主要按出售星图数据利润计算；其他推进方式为驾驶 SRV（所处星系离 Sol 越远推进越多，明确注明指在远离 Sol 的星系里开 SRV、不是开着 SRV 离开 Sol）、行星/卫星表面采集材料（首次发现新材料有**显著加成**）、VIP 客运任务。

**佐证**: [Explorer（Fandom ED Wiki 镜像）](https://elite.mistflux.co.uk/wiki/Explorer) Ranks 段原文："Other applicable activities include driving an SRV (further away from Sol increases the progression), collecting materials on the surface of a planet or moon (a significant bonus is awarded upon discovering a new material), and by successfully completing VIP passenger transport missions." 同类说法亦见 [Frontier 论坛](https://forums.frontier.co.uk/threads/exploration-elite.563997) 与 [Reddit](https://www.reddit.com/r/EliteDangerous/comments/4zthil/exploration_rank_from_srv_driving)。

**备注**: 原句来自建站早期提交 `8c4b0a4`，无单独来源记录。两处翻译偏差已修：①"远离 Sol 驾驶 SRV"易读成"把 SRV 开远"，原文是"在离 Sol 越远的星系里开 SRV 推进越多"；②"发现新材料"被误列为"少量进度"，原文为 **significant bonus（显著加成）**。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] merc-gear-max-stats-only | 红币装备改为只列满级实际属性

**操作类型**: 结构改写 + 数值纠错（用户："红币装备只提供满级属性即可"）

**修改文件**:
- `wiki/engineering-blueprints.md` — 原「Merc 蓝图（6 条）」+「预改造模块蓝图（14 条）」共 20 个小节的 **G1–G5 逐级百分比表 + 每级材料表整段删除**，替换为统一的「**Merc 与预改造装备（满级实际属性）**」表（21 行）：只列**满级实际属性**（stock → G5）、模组价 / 魔改总消耗、备注。满级实际值 = 普通版 stock × (1 + EDSY G5 高 roll %)；`连发速率` / `连发弹数` / `弹丸数` / `抖动` / 占比类为固定值（直接取 EDSY），无对应 stock 的条目（Force Impact、油勺、Plasma Conversion 等）只列百分比。
- `wiki/engineering.md` — 「红币装备满级（G5）效果速查」百分比表删除，改为一句指向 `engineering-blueprints` 新节的链接 + 口径提示；4 处指向已删锚点的链接（Rapid Phase ×2、Double Screaming、Scoop Rate Enhanced）改指新节。
- `wiki/modules-optional.md` — 修正上一轮写错的 Heavy Duty MRP 满级推算：旧值 40 t / 448.4 / 76.9% 属**重复叠加 G1 与 G5**（EDSY 百分比是相对 stock 的累计值，G5 已含 G1–G4）；正确满级 = 16×2 = **32 t** / 350×1.25 = **437.5** / 60×1.25 = **75%**。表格拆为 G1 买入行（20 t / 358.75 / 61.5%）与 G5 满级行，并注明不可重复乘 G1。
- `wiki/index.md` — `engineering-blueprints` 摘要更新：62 常规蓝图保留 G1–G5 表，6 Merc + 14 预改造 + 1 不完整改为满级实际属性表。

**佐证**: EDSY `eddb.js`（Last-Modified 2026-11-21）+ Almanac-Core `pre-engineered.jsonc`（fdname → 基础武器 stock 映射）+ `raw/module/h*.json`（各武器 stock 数值）。满级值由脚本计算（`stock × (1+G5%)`），`iss_lrd` 探针半径特判 +100%（EDSY `+1` 笔误），`bstsize` / `bstrof` 等固定值直接取 EDSY。

**备注**: 用户口径——满级实际值比逐级百分比更实用。所有满级值标注为基于 EDSY 高 roll 的推算，游戏内实际 roll 可能更低，以工程师界面为准。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] discovery-scanner-no-levels | 修正 Discovery Scanner 等级过时表述

**操作类型**: 错误修正（用户指出：D-Scan 不应有等级）

**修改文件**:
- `wiki/exploration.md` — 扫描工具链 FSS 条原写"Discovery Scanner 等级只影响自动揭示距离，不影响数据价值"，改为：当前 D-Scan 与 FSS 均为**所有飞船内置、无等级**（旧版 Basic/Intermediate/Advanced 三档已于 3.3 移除），数据价值由扫描深度决定（Honk 底价 ＜ FSS 完整扫描 ＜ DSS 测绘），与模块等级无关。
- `wiki/abbreviations.md` — 旧词条"探索扫描仪（基础/中级/高级）"标注为 **3.3 前旧版、已移除**，仅用于历史配船解析，指向 [[modules]]。

**佐证**: [Discovery Scanner（Fandom ED Wiki 镜像，最后编辑 2026-05-25）](https://elite.mistflux.co.uk/wiki/Discovery_Scanner) — "All ships come equipped with a Discovery Scanner by default"；"Prior to Elite Dangerous: Beyond Chapter Four (3.3), the Discovery Scanner was an optional internal module with three variants... The old variants were removed with the Beyond Chapter Four update".

**备注**: 原句来自建立 exploration 页的早期提交（`8c4b0a4`），无单独来源记录；wiki 内部本就自相矛盾（`abbreviations.md` 另一词条已写"所有飞船默认配备"、`modules.md` 已记旧变体内置化）。本条只改机制表述，不动 Honk 底价等数值。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] merc-gear-attributes | 更新 EDSY 快照并入库红币装备属性

**操作类型**: 数据更新 + 入库（用户指出红币 MRP 等属性未入库、要求更新 EDSY 数据）

**修改文件**:
- `raw/engineering/edsy-engineering.json` — 重新抓取 EDSY `eddb.js`（HTTP Last-Modified **2026-11-21**，2026-11-30 抓取）；核对 21 条 Merc/预改造蓝图（6 Merc + 14 预改造 + 1 不完整），**唯一数值变化**是 `icr_xcr` Extended Cargo Rack：由 G5（+3.13/12.5/18.75/25/34.38%）改为 **maxGrade 4（+10/17.2/26.5/37.5%）**。其余红币 G1–G5 数值（含 `imrp_hd` MRP、`cpd_b`/`cpd_uf` PD、`ifs_sre` 油勺、各武器）与旧版一致；用户记忆中"EDSY 现在有 G5"属实——Merc/预改造蓝图本就有完整 G5。
- `wiki/engineering.md` — MercGear 段新增「**红币装备满级（G5）效果速查**」表：21 个蓝图的 G5 关键效果集中一处可查，标注 `iss_lrd` 探针半径 EDSY `+1` 为笔误（按 +100%/40）、`bstsize` 为固定值、Exposing Seeker 仅 G1、Extended Cargo Rack 上限 G4。
- `wiki/engineering-blueprints.md` — `icr_xcr` 属性表改为 G4 口径（+10/17.2/26.5/**+37.5%**），G5 列标"已废弃"，附数据更新说明。
- `wiki/modules-optional.md` — MRP 段新增「红币 Heavy Duty MRP（推算基础值）」小节：普通 5D MRP（16 t / 350 完整度 / 60% 防护）+ Almanac G1 修正（Mass +25% / Integrity +2.5% / DamageProtection +2.5%）推算 G1 基础约 **20 t / 358.75 / 61.5%**，G5 满级约 40 t / 448.4 / 76.9%；明确标注为推算、非官方独立数值。

**佐证**: EDSY `https://edsy.org/eddb.js`（Last-Modified 2026-11-21，2026-11-30 抓取，经 node vm 提取核对）、Almanac-Core `data/ships/pre-engineered.jsonc`（13 个 mercenary 条目，2026-11）、Inara 红币单价（见既有条目）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] credits-smtf-separate-paragraph | 中队鸣谢拆为独立段落

**操作类型**: 排版调整（用户认为与 CMDR 个人鸣谢混在一段不合适）

**修改文件**: `README.md`、`wiki/index.md` — 鸣谢段拆为两段：第一段保留 CMDR 个人鸣谢与 helium mixture optimal 的搭建说明；第二段单独致谢 **Skyline Monopoly Task Force (SMTF)** 中队并附队徽图片。文字内容不变，仅段落结构变化。

**备注**: 校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] smtf-logo-asset | 加入 SMTF 队徽静态图

**操作类型**: 资源入库（用户选择方案 C）

**修改文件**:
- `assets/smtf-logo.webp`（新建）— 由本地 `关键词图片/SMTF.gif`（1311×1334、376 KB、单帧调色板 GIF）用 Pillow 转静态 WebP：缩至 393×400、quality 88、method 6，输出 **43.5 KB**（原图 KB 的约 11.6%，不进动画帧）。
- `README.md` — 目录结构表新增 `assets/`；鸣谢段 SMTF 文字下用 `<img src="assets/smtf-logo.webp" width="160">` 显示队徽。
- `wiki/index.md` — 鸣谢段同步显示队徽（相对路径 `../assets/smtf-logo.webp`）。
- `CLAUDE.md` — 目录结构说明新增 `assets/` 条目。

**备注**: 队徽权利归 Skyline Monopoly Task Force 自身（用户为该中队管理层，另一位管理认可、老大未明确反对），非第三方授权材料。转换只做缩放与格式转换，未改动图案。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-30] credits-smtf | 鸣谢 Skyline Monopoly Task Force 中队

**操作类型**: 鸣谢补充（用户要求；此前于 2026-11-29 曾添加后按用户要求撤回，本次为重新添加）

**修改文件**: `README.md`、`wiki/index.md` — 两份「鸣谢」段同步加入：感谢 **Skyline Monopoly Task Force (SMTF)** 中队在查错过程中帮助发现知识库中的潜在错误、过时与缺失信息。

**备注**: 用户本人为该中队管理层；中队老大未明确表态、另一位管理认为没问题，用户决定添加。纯鸣谢文字，不涉及数据或事实结论；CC BY-NC-SA 4.0 下署名/鸣谢为鼓励项。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] colonization-guide-raw-removal | 移除殖民手册 raw 全文

**操作类型**: 版权风险控制（用户要求）

**修改文件**:
- `raw/精英：危险殖民手册V1.0.md` — 2226 行 / 约 13.7 万字符的中文译本全文删除，改为**存根**：原稿作者 CMDR Mechan 与论坛原稿链接、译者 CMDR Carol Kerman 与 Inara 链接、版本 2.3.0、权利状态（原稿/译文未声明开放再分发许可）、已入库位置索引表、历史说明。
- `raw/README.md` — 该条目标注"全文已移除"，并说明旧全文可能仍在 git 历史中。
- `wiki/colonization.md`、`wiki/colonization-planning.md`、`wiki/economy-types.md`、`wiki/source-ed-colonization-guide.md` — 原"详见 raw 全表"的引用改为指向手册原稿链接与来源页。
- `wiki/data-freshness.md` — 来源页描述由"原始快照"改为"摘要与来源链接"。
- `CLAUDE.md` — 目录说明中殖民手册与 Steam 指南条目更新为"全文已移除"状态。

**备注**: 手册的**事实性机制与数值已全部回写进 wiki 实体页**（宣称/搭桥/CP/港口服务/经济与强弱链/星系统计/人口/得分/运输/案例研究与附录 A、C、D），删除 raw 全文不造成知识库内容损失。**旧全文仍存在于 git 历史中**；本次不 rewrite history，历史日志中的引用为历史记录保持原样。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] gec-ingest | 入库 GEC（银河探索目录）

**操作类型**: 数据查证 + 入库（用户要求）

**修改文件**:
- `wiki/abbreviations.md` — 工具与社区节新增 **GEC → Galactic Exploration Catalog / 银河探索目录** 词条。
- `wiki/tools-and-resources.md` — 参考站点详解新增 **GEC** 条目：托管在 EDAstro 的社区 POI 共享系统，永久性投稿、类别与银河区域浏览、审批与 1–5 星评分、`Report POI`、与 EDSM GMP 自动关联、公开 API（GMP-JSON）、投稿规则、CC BY-NC-SA 3.0 许可提示与三个官方链接；EDAstro 原条目中的"GEC 社区测绘项目"改为指向本节。
- `wiki/index.md` — `tools-and-resources` 摘要加入 GEC 以便检索。

**佐证**: [GEC 主页](https://edastro.com/gec)、[投稿规则与评分建议](https://edastro.com/gec/rules)、[API 说明](https://edastro.com/gec/APIinfo)、[Frontier 论坛帖](https://forums.frontier.co.uk/threads/gec-the-galactic-exploration-catalog.603074)，查询于 2026-11-29。站点标注内容许可 **CC BY-NC-SA 3.0**，与本库 CC BY-NC-SA 4.0 同系列兼容；本条只做机制性事实概述与链接，不复制 GEC 条目描述文字。`/gec/json/stats` 当日返回 500，故未记 POI 总数。

**备注**: 此前 GEC 仅在 `tools-and-resources.md` 的 EDAstro 条目与 `galaxy.md` 来源行被顺带提及，`abbreviations.md` 无词条。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] license-switch-ccbyncsa | 许可改为 CC BY-NC-SA 4.0

**操作类型**: 许可变更（用户决定）

**修改文件**:
- `LICENSE` — 全文替换为 Creative Commons 官方 **Attribution-NonCommercial-ShareAlike 4.0 International** legalcode（2026-11-29 从 https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt 抓取，438 行）。
- `README.md` — 许可段改为 CC BY-NC-SA 4.0，注明商业性使用需另行授权，并记录变更日期与"不追溯"说明。
- `wiki/index.md` — 仓库地址行的许可标注改为 CC BY-NC-SA 4.0。
- `raw/README.md` — 三处许可表述同步：`raw/` 顶层声明、BGS 指南条目（原"与 CC BY-SA 不兼容"改为"与仓库许可一致，权利仍归原作者"）、`audit20260723/` 条目。

**原因**: 与社区 BGS 指南（CC BY-NC-SA 4.0）及 GEC（CC BY-NC-SA 3.0，4.0 为同系列后续版本）的 NC 许可体系一致，消除此前的许可冲突；同时按用户意愿禁止商业性使用。

**备注**: 仓库著作权人仅 kxdxzr 一人（git shortlog 215 提交均为同一作者），无外部贡献者授权问题。**变更不追溯**：此前按 CC BY-SA 4.0 发布的副本仍按旧条款有效，GitHub 历史里的旧 LICENSE 文本保留。`raw/` 中第三方材料仍按各自权利方条款，不受本许可覆盖。本条之前的日志中出现的 CC BY-SA 表述为历史记录，保持原样。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] deep-space-colonisation-projects | 入库社区深空殖民项目

**操作类型**: 数据查证 + 入库（用户提及“有两个社区项目往深空殖民”）

**修改文件**: `wiki/colonization.md` — 新增“**社区深空殖民项目**”节，按 Fandom「System Colonisation」镜像、Project Galtea 官网、Frontier 论坛与 Epic/Frontier 访谈整理：**Project Galtea**（目标距 Sol 24,481.15 ly 的 Arcadian Stream，每约 2,000 ly 补给点，3312-05 破 10,000 ly、3312-08 延伸约 14,000 ly）、**Grand Tiberian Highway / SagWay**（Mercs/Dukes of Mikunn 向 Sgr A*，前身 Lagoon Nebula Highway，3312-09 过 Hollow Veil 到 Hen 2-333，Dukes 人口破万亿）、Sanguineous Rim Highway、Shoulder of Orion Expedition、Deep Space Syndicate。附官方总体规模（3312-02: 101,862 殖民星系 / 307,014 太空设施 / 175,973 地表设施）。

**备注**: 均为社区项目、非官方内容，进度数字会变化；来源与截至日期已在节内标注。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] colonia-bridge-all-ports | 入库 Colonia Bridge 全部站点

**操作类型**: 数据查证 + 入库（用户要求“全部站点位”）

**修改文件**: `wiki/exploration.md` — 补给节新增“**Colonia Bridge 全部站点**”：按 Fandom ED Wiki「Colonia Connection Highway」镜像（页面最后编辑 2026-01-20，CC BY-SA）解析完整表格，列出 **56 艘 CB 巨船**（编号/名称、星系、阶段、距 Sol、距 Colonia）与 **6 座 Ocellus 星港**（星港、星系、同星系巨船、距离）。工程背景：3307-10-07 启动，第一期 30 艘、第二期 26 艘、第三期 6 座星港、第四期补服务；3308-01-27 时整条 highway 有 65 个有人星系 / 82 个港口。注明 CB-12、CB-42 原表无距离、非 Bridge 顺路站点不计入、距离为社区记录。

**佐证**: [Colonia Connection Highway 镜像](https://elite.mistflux.co.uk/wiki/Colonia_Connection_Highway) + 官方 Galnet 三期公告（Twin Initiatives / Project Extended / Additional Services Planned）。解析由脚本从表格 83 行提取，56 艘巨船全部编号对齐。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] dssa-star-carriers | 入库 DSSA / STAR 深空补给航母

**操作类型**: 数据查证 + 入库（用户选择此清单优先）

**修改文件**: `wiki/exploration.md` — 补给节新增“**DSSA / STAR 深空补给航母**”：说明 DSSA（FleetComm 社区常驻航母网络，标准站点服务）与 STAR（FCOC+DSSA+Fuel Rats+Hull Seals 的约 30 个氚补给/救援站，清单在 FCOC Discord `#tritium-depots`）。从 DSSA 公开表 97 条中挑 20 台代表性航母列表：呼号、名称、星系、区域、距 Sol 距离、主要服务、捐赠请求；距 Sol 由 Spansh 逐星系查询。

**佐证**: [DSSA 公开表](https://edutilities.redsupergiant.uk/customtable/display?id=dssa)（数据取自 DSSA Spreadsheet）、[DSSA 论坛帖](https://forums.frontier.co.uk/threads/the-deep-space-support-array-dssa-a-fleetcomm-initiative.540166/)、[FCOC STAR 公告](https://forums.frontier.co.uk/threads/introducing-the-star-strategic-tritium-rescue-initiative.600140)、Spansh `/api/systems/search`（20 个星系距离），查询于 2026-11-29。

**备注**: 表中 "Until" 多条已过期（2023–2025），可能退役或搬迁，已加注出发前须在游戏内/EDMC/Inara 核对；玩家航母服务与库存不保证。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] white-dwarf-boost-risk | 修正白矮星超充数值与风险措辞

**操作类型**: 数值修正 + 口径补充（用户指出）

**修改文件**:
- `wiki/supercruise-hyperspace.md` — 白矮星喷流助推由错误的 **+1.25×** 改为 **+1.5×（+50%）**，与其他页一致；补充风险与损伤说明。
- `wiki/fsd-technology.md`、`wiki/galaxy-map.md`、`wiki/ship-operations.md` — 白矮星超充措辞改为“射流有效距离短、需贴到引力圈很近，禁区/SOI 大、风险高、FSD 损伤更明显、加成少”。

**备注**: 用户口径“白矮星跳跃更危险（射流短距离引力圈太近），效果差，损伤高”；此前助手在候选清单里称其“更安全”是错的。白矮星清单因此不列为优先入库项。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] bubble-ns-union | 中子星清单最终口径：500 ly + 有人口或近有人星系

**操作类型**: 口径修订（用户口径）

**修改文件**: `wiki/galaxy.md` — 中子星清单最终口径为 **距 Sol ≤500 ly**，且满足“**本系有人口** 或 **最近有人星系 ≤15 ly**”（后者照顾本身无人但紧邻聚居区、且可能不可殖民的星系）。500 ly 内 76 个中子星天体，按此口径纳入 **75 个 / 66 个星系**。表格新增“**最近有人星系 (ly)**”列，保留“中子星距主星 (ls / AU)”列；本系有人口时该列记“—（本系有人）”。新增的两个无人口但近聚居区星系：18 Camelopardalis（5.70 ly）、Jackson's Lighthouse（2.68 ly）。

**备注**: 按用户“还是保持距离 sol 500ly”与“15ly 内有有人口的星系就算”，采用两者并集而非单独 15 ly 条件（单独用 15 ly 只剩 2 个）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] bubble-ns-expanded-500 | 中子星清单扩大到 500 ly 并补主星距离

**操作类型**: 口径修订（用户口径）

**修改文件**: `wiki/galaxy.md` — 中子星清单从“200 ly 内 5 个”改为**距 Sol 500 ly 且有人口**的操作口径：Spansh 过滤 `bodies[].subtype = Neutron Star` 后共 76 个中子星天体，其中 **73 个位于 64 个有人口星系**，全部逐行列表。新增两列 **中子星距主星 (ls / AU)**，取自 Spansh `distance_to_arrival`（相对主星，1 ls ≈ 173.14 AU；0 表示中子星本身是主星）。说明多人人口/多中子星逐行、无人口的 18 Camelopardalis 与 Jackson's Lighthouse 不计入但保留提及。Bubble 定义处加注“200 ly 为传统口径，口语文明区已扩大”。

**备注**: 按用户“500ly 然后筛出来的如果有人口那就是文明区内”与“表格要提供中子星距离主星距离”。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] bubble-neutron-systems | 入库文明区内中子星星系

**操作类型**: 数据查证 + 入库（用户问“文明区的中子星星系有入库吗”）

**修改文件**: `wiki/galaxy.md` — Bubble 节新增“**文明区内的中子星星系**”：Spansh `/api/systems/search` 以 `bodies[].subtype = Neutron Star` 过滤、按距 Sol 距离升序，列出 200 ly 内 5 个命中——18 Camelopardalis (139.29 ly)、**Jackson's Lighthouse (174.01 ly，唯一以中子星为主星)**、Beta Sculptoris (174.05)、Rukbat (181.80)、Lalande 25224 (195.65)；含主星、中子星天体名、人口与坐标。五者坐标经 EDSM `/api-v1/system?showCoordinates=1` 独立核对一致。注明索引可能不完整、非实时数据，第 6 近的 c2 Centauri 在 214 ly 已出 Bubble。

**备注**: 此前 wiki 只有中子星机制与扫描收益，没有文明区内具体星系清单。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] srv-survey-vpn | 补充 SRV Survey 国内网络提示

**操作类型**: 用户实测口径入库

**修改文件**: `wiki/tools-and-resources.md` — SRV Survey 功能详解节补“**国内网络提示**”：在中国大陆**首次启动需要开 VPN** 才能完成信息同步，后续使用偶尔也需要；首次卡在同步阶段时先挂 VPN 完成初始化，日常一般不必一直开着。

**备注**: 按用户 2026-11-29 实测口径，标注为社区经验、非官方说明。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] bubble-alias | 补 Bubble 的中文别名“文明区”

**操作类型**: 术语补充（用户口径）

**修改文件**:
- `wiki/galaxy.md` — Bubble 定义改为“**Core Systems**（通称 **The Bubble**，中文社区也叫**核心区 / 泡泡 / 文明区**）”。
- `wiki/abbreviations.md` — 新增 **Bubble / 文明区** 条目：以 Sol 为中心半径约 200 ly 的人类核心聚居区，中文也叫核心区、泡泡、文明区；“出文明区”即离开该区域。

**备注**: 按用户 2026-11-29 口径“bubble 也可以叫做文明区”；`bgs-manipulation.md` 中既有的“飞出文明区 1000 光年”表述与此一致。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] bubble-close-pairs | 文明区 <1 ly 星系对

**操作类型**: 数据查证 + 入库（用户提问机器人答不出）

**修改文件**: `wiki/galaxy.md` — Bubble 节新增“**文明区内的近距离星系对**”：EDSM 以 Sol 中心 50 ly 球查询取坐标算最近邻，Spansh 逐对核对；列出 12 对 <1 ly 的例子，最小为 **Benoit ↔ Zeta Doradus 0.0884 ly**。附坐标缺失陷阱说明：EDSM 返回 `(0,0,0)` 的 `Byae Phlue BW-T d4-2` / `Somewhere Else` 是假象，Spansh 核对前者实际距 Sol 约 29,474 ly、后者无坐标。明确距离为直线距离，非跃迁或飞行时间。

**佐证**: EDSM `/api-v1/system?systemName=Sol&showCoordinates=1` 与 `/api-v1/sphere-systems?x=0&y=0&z=0&radius=50&showCoordinates=1`；Spansh `/api/systems/search`（Benoit/Zeta Doradus、IL Aquarii/Ross 780、Luyten 143-23/Luyten 145-141、Wolf 635/Wolf 636、Anlave/Lorana 五对独立核对），查询于 2026-11-29。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] ed-filter-own-tool | 入库维护者开发的 Elite Dangerous Filter

**操作类型**: 自有工具入库（用户提供仓库）

**修改文件**:
- `wiki/tools-and-resources.md` — 新增“**综合筛选：Elite Dangerous Filter**”节，明确标注为**本库维护者 CMDR kxdxzr 开发**的社区工具（与 Frontier 无关，GPL-3.0-only，早期 MIT 授权仍有效）。按项目 README 收录：自由组合条件筛选（多参考星系距离/交集/外部范围 + 站点/派系/新鲜度，行 AND / 行内 OR）、满配站点查询（排除航母与 Stronghold Carrier）、工程师沿途采购（25 位工程师）、殖民候选（无站点检查仍含普通航母、不支持建造槽位）、海盗猎场（EDTools 配对，非实时任务板）、稀有商品（142 条目/138 星系）、航母停泊参考（非实时空位）、中点系统、中英切换与 CSV 来源行。数据来源 Spansh / EDSM / EDTools / Inara；限制含首次扫描慢、缓存不实时、折扣不叠加、中子规划已拆出独立项目。
- `wiki/index.md` — `tools-and-resources` 摘要补该工具。

**佐证**: [项目 README](https://github.com/kxdxzr/Elite_dangerous_Filter) / [Releases](https://github.com/kxdxzr/Elite_dangerous_Filter/releases/latest)，抓取于 2026-11-29。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] tools-all-expand | 补全所有工具的功能描述

**操作类型**: 工具描述补全（用户要求“其他工具看你也是”）

**修改文件**: `wiki/tools-and-resources.md`（由 192 行扩至 310 行）。除 SRV Survey 外，把各节一行式工具条目改为“简短表格行 + 功能详解小节”，按各项目官方 README / 官网补全：

- **探索**：Elite Observatory / BioInsights（Explorer、Botanist、物种与花色预测）、EDEB（路线/天体/生物预测/语音/双屏）、**EDDiscovery 核心代码 2026-11-26 转私有**（GitHub 仅剩公开部分）、EDSM（约 1.005 亿星系 / 4.8 亿天体、API、坐标确认机制）、EDISON（HUD 箭头+语音、CSV waypoint、2019 后基本停更）
- **语音/AI**：EDCoPilot（40+ 面板、书签自动航线、地点查询、Spansh 路由、遥测说明）、COVAS:NEXT（function calling 实际操控、Whisper/LLM/视觉、约 $0.10/小时）、VoiceAttack（宏引擎、试用限 20 命令）、HCS Voice Packs（Frontier 官方授权、Singularity Plus 与订阅）、EDDI（播报/人格脚本、材料/货舱/任务监控、EDDN 上报）
- **工程材料**：EDOMH（Journal+API、工程指南、配装模拟、AR overlay、**源码 MIT 但二进制 EULA**）、EDEngineer（置顶 overlay、蓝图进度、**2025-07-04 归档**）
- **战斗/HUD/轻型**：OD Elite Tracker（.NET 9、殖民路线规划）、EDTools PvE（叠任务筛选）、INTRA（Shop/Arena 分析）、EDHM UI、Touch Portal（ED 插件需 Pro）、ICARUS（早期访问）、EDDLite、TCE Mk.II（HUD 叠加、TCE-Relay 注意事项）、EliteMining（80,000+ 热点、卖货比价、VoiceAttack 自动化）
- **BGS/殖民/社区**：EliteBGS（**v4 API 已移除**）、Colonia Census、BGS-Tally、Raven Colonial（Spansh 导入、施工跟踪、公开 API、科技值为估算）、DaftMav 表格、Hybrid Market Planner、SCCN、Operation Ida、Fuel Rats、Hull Seals、AXI、EDCodex、EDAstro

**备注**: 4 组并行只读调研，来源均为各项目官网 / GitHub README / 帮助页；重要时效性发现（EDDiscovery 转私有、EDEngineer 归档、EliteBGS v4 移除、EDISON 停更）已写入。`python audit/check_wiki.py` 为 0 errors（修正了两处三列表格被误写成两列的问题）。

## [2026-11-29] srv-survey-expand | 补全 SRV Survey 功能描述

**操作类型**: 工具描述补全（用户反馈过于简略）

**修改文件**: `wiki/tools-and-resources.md` — 探索工具表里的 SRV Survey 条目改为简短摘要 + 指向新增的“**SRV Survey 功能详解**”小节。该小节按项目 README / Wiki 补全：外生物学扫描与 CCR 及命名追踪点命令、物种预测、地面坐标导航、Guardian 遗址交互地图、Ram Tah 助手、探索收益实时估值、球形/盒状范围搜索、人类定居点 POI 地图、截图水印与航拍辅助、游戏内消息命令全集，以及安装方式（Store 签名版 / GitHub 未签名版 / 解压运行）与 Journal 工作原理。

**佐证**: [SRV Survey GitHub README](https://github.com/njthomson/SrvSurvey) 与 [项目 Wiki Home](https://github.com/njthomson/SrvSurvey/wiki)（GPL-3.0）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] system-jump-tested | 实测确认无星系跳跃限制

**操作类型**: 实测更正（用户口径）

**修改文件**: `wiki/engineering-experimental.md`、`wiki/modules-weapons.md` — 把“RG / PA 跳出星系”一项从“回忆／一致认为可行、待核对”改为 **2026-11-29 实测确认：无星系跳跃限制**，RG 与 PA 都可跳出星系并保留高级弹药；早期社区所称“PA 版跳出会重置”不成立。武器页 RG / PA 的油弹注记同步更新。

**备注**: 用户明确指出“刚刚实测了是没有星系跳跃限制”，并不要再写成“据 CMDR Kaelzen 与提问用户一致回忆可行”。此前相关日志条目已加更正指向。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] slug-notes-on-weapons | 油弹特性并入 RG / PA 武器条目

**操作类型**: 结构整理（用户建议）

**修改文件**: `wiki/modules-weapons.md` — 在 **Rail Gun** 与 **Plasma Accelerator** 两节的属性表后各加一条“油弹（Plasma Slug）”注记：单发油耗 0.022 t、伤害 −10%、RG 版另有 −40% 热负荷；**RG 停靠 3R 可补油、PA 停靠 3R 只能维修不能补弹和油**（CMDR Kaelzen 2026-11-29 实测）；跳出星系一项**后经 2026-11-29 实测确认无限制**，见 `system-jump-tested` 条目。原“精准与能量”节的 Plasma Slug 条目改为指向两把武器节与完整机制页。完整“金币弹”说明仍在 [[engineering-experimental]]。

**备注**: 按用户“RG 和 PA 油弹的这个特性也许可以和这俩个武器的信息写一起”的建议。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] kae-agrees | Kaelzen 亦同意跳出星系说法

**操作类型**: 署名更新

**修改文件**: `wiki/engineering-experimental.md`、`wiki/log.md` — “RG 与 PA 都可以跳出星系”一项曾更新为两人一致；**后经 2026-11-29 实测确认无星系跳跃限制**，见 `system-jump-tested` 条目。

**备注**: 用户称“kae 也同意了”。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] recollection-attribution | 澄清跳出星系一项的归属

**操作类型**: 署名更正

**修改文件**: `wiki/engineering-experimental.md`、`wiki/log.md` — 把“RG 与 PA 都可以跳出星系”的归属从 **CMDR Kaelzen 回忆** 改为 **提问用户自己的回忆**，并明确标注**不是 CMDR Kaelzen 的实测**；该条**后经实测确认**，见 `system-jump-tested` 条目。其余 3R / 补油细节仍署名 CMDR Kaelzen 2026-11-29 实测。

**备注**: 用户指出“这个是我的回忆”。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] premium-ammo-maintenance | 金币弹条目最后修正

**操作类型**: 用户口径修订（CMDR Kaelzen）

**修改文件**: `wiki/engineering-experimental.md` — “金币弹”条按 CMDR Kaelzen 最新口径重写：
- **金币弹泛指所有高级弹药**（premium ammo），并非油弹专属；只有油弹 PA / RG 能靠油勺“无限续杯”。
- 其他武器与消耗品（含 **Chaff / Heat Sink / Shield Cell Bank** 弹药）的高级弹药要在站点 **Advanced Maintenance（高级维护）** 里补充，**不是 Synthesis（合成）**——此前误写为“高级合成”，已更正。
- 跳出星系：**2026-11-29 实测确认无星系跳跃限制**（早期社区所称“PA 版跳出会重置”不成立），见 `system-jump-tested` 条目。
- 前两条日志（`plasma-slug-premium-detail`、`premium-ammo-not-slug-only`）中的旧表述已加更正指向。

**备注**: CMDR Kaelzen 2026-11-29 口径。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] premium-ammo-not-slug-only | 澄清金币弹并非油弹专属

**操作类型**: 用户口径修订（CMDR Kaelzen）

**修改文件**: `wiki/engineering-experimental.md` — “金币弹”条改为：通过 **Advanced Synthesis（高级合成）** 制作的 +30% 伤害弹药**并非油弹专属，常规弹药武器同样可用高级合成补充**；“油勺补油不重置”是 Plasma Slug（油弹）特有的表现；PA/RG 的 3R 差异只针对**油弹版**；船上搭配的其他武器与消耗品（含 Chaff / Heat Sink / Shield Cell Bank）的高级弹药需在 **Advanced Maintenance（高级维护）** 里补充（**后更正：不是 Synthesis**，见 `premium-ammo-maintenance` 条目）。

**备注**: 按 CMDR Kaelzen 补充“并非油弹专属，常规弹药也可以用的”。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] credit-kaelzen | 鸣谢 CMDR Kaelzen 并标注金币弹实测来源

**操作类型**: 署名补录

**修改文件**:
- `wiki/engineering-experimental.md` — “金币弹”条把 3R / 补油细节署名 **CMDR Kaelzen**，日期 **2026-11-29**，明确为实测提供而非泛称“用户口径”。
- `README.md`、`wiki/index.md` — 鸣谢名单加入 **CMDR Kaelzen**。
- 本日志 `plasma-slug-premium` / `plasma-slug-premium-detail` 两条的口径来源同步改为 CMDR Kaelzen。

**备注**: 按用户要求把上述内容的实测者署名，并把名字加入 README。

## [2026-11-29] plasma-slug-premium-detail | 细化“金币弹”3R 与补油口径

**操作类型**: 实测口径修订（CMDR Kaelzen 提供）

**修改文件**: `wiki/engineering-experimental.md` — 按 CMDR Kaelzen 的进一步实测说明修正上一条：3R **只能维修，不能补弹药和油**（PA 版）；维持金币弹必须靠油勺补油；**油弹 RG 版可以用 3R 补油**；船上搭配其他武器时，其高级弹药需在 **Advanced Maintenance（高级维护）** 中逐项单独补充（**后更正：不是 Synthesis**，见 `premium-ammo-maintenance` 条目）。

**备注**: CMDR Kaelzen 原话“可以维修，不能补弹药和油，如果搭配其他武器需要在高级里面单独补充，油弹 RG 可以补油”（2026-11-29 实测）。仍标注为非官方机制、可能随版本变化。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] plasma-slug-premium | 补充“金币弹”bug 的 PA/RG 差异

**操作类型**: 实测口径入库（CMDR Kaelzen 提供）

**修改文件**: `wiki/engineering-experimental.md` — Plasma Slug（油弹）节“高级弹药”条改写为“**高级弹药（‘金币弹’）bug**”：合成高级弹药 +30% 伤害，在始终只用油勺补油时不会重置；经 **CMDR Kaelzen** 2026-11-29 实测 **PA 版必须油勺补油、停靠 3R 会重置，RG 版 3R 也可以**；拆下模块也会重置；（PA 版）跳出星系会重置一说**后经 2026-11-29 实测推翻**：无星系跳跃限制，见 `system-jump-tested` 条目。明确标注非官方机制、可能随版本变化，Fandom 只确认“油勺补油不重置”，PA/RG 差异由 CMDR Kaelzen 实测提供。

**备注**: 由 CMDR Kaelzen 指出“油弹 PA 的金币弹必须用油勺加油不能 3R，RG 可以”（2026-11-29 实测）而补。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] low-heat-silent | 修正热信号方向并补充低温/静默细节

**操作类型**: 错误修正 + 概念补充（用户问“低温和静默呢”）

**修改文件**: `wiki/ship-operations.md` “热信号与走私/战斗应用”节：
- **修正方向性错误**：原文“高热量时 NPC/玩家更难通过传感器锁定你”写反了——**高热量会让传感器在更远距离发现你、热追踪武器更易锁定**，压低热信号才是隐蔽手段（来源：[Fandom Silent Running](https://elite-dangerous.fandom.com/wiki/Silent_Running)）。
- 静默飞行补全：散热口关闭、热信号骤降、护盾立即关闭且不回充、内部温度上升须配散热片。
- 低温/冷船思路：低排放发电厂（Low Emissions G5 热效率 −65%、质量 +20%、发电容量 −15%）、少用高热武器、关停无用模块；用途（走私/AX/PvP）与反制（Emissive Munitions）。
- 修正“Heat Sink + Silent Running 数秒内完全消失在雷达上”为“大幅降低被扫描概率，但非完全消失”。
- AX Cold Orbit <20% 保留并指向 [[anti-xeno]]。

**备注**: 与新增的“船体温度（热量）机制”节互补。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] hull-temperature | 补充船体温度（热量）机制

**操作类型**: 概念补充（用户问“船体温度相关信息有么”）

**修改文件**: `wiki/ship-operations.md` — 在“热管理与紧急逃生”下新增“**船体温度（热量）机制**”：明确 HUD 热量百分比即船体温度、全船共享单一数值；正常区间 25–35%；热量来源（能量武器、SCB、FSD、静默飞行、引擎、恒星辐射）；散热途径（散热口、散热片、低排放发电厂）；**>100% 模块先受损、再伤船体**；热信号与隐蔽性、Thermal Conduit 实验效果、油勺/禁区预防。

**备注**: 原有内容只分散在“正常热管理”与“恒星禁区紧急逃生”，未解释该数值本身。来源 Fandom Heat / HUD/Center（社区 Wiki，非官方）。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-29] fcoc-shuttle | 补充 FCOC 免费航母班车服务

**操作类型**: 组织信息补充（用户口径）

**修改文件**:
- `wiki/tools-and-resources.md` — 承包商与货运社区表 FCOC 行补“免费航母班车”：Discord 的 Live Departures 频道有班次表，可搭便车往返 Bubble ↔ Colonia / Beagle Point 等远方，绝大多数免费、欢迎氚捐赠，常配船坞与配船服务，另有氚补给/救援；Discord 补 `https://discord.gg/fcoc` 链接。
- `wiki/abbreviations.md` — FCOC 缩写条目同步补“免费航母班车（Bubble ↔ Colonia 等）”。

**佐证**: INARA FCOC 中队页（free carrier trips around the galaxy、Discord `discord.gg/fcoc`）、[FCOC Reddit FAQ](https://www.reddit.com/r/FCOC/comments/wiqqrs/welcome_and_faqs)（搭航母穿越银河、绝大多数免费、可捐氚、提前 10 分钟停靠）、Frontier 论坛 FCOC STAR 与 Beagle Point 班车公告。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-28] colonization-guide-coverage | 补齐殖民手册未入库内容

**操作类型**: 资料覆盖度审查（用户续问“还有殖民手册的内容”）

**方法**: 提取 `raw/精英：危险殖民手册V1.0.md` 的 56 个章节标题做关键词覆盖筛查，人工核对低命中项。大部分章节已有对应实体页（宣称/搭桥/独占期、设施与 CP、港口服务、经济类型、强弱链、星系统计、人口、得分、运输与承包商），但发现 4 处实质缺口。

**修正清单**:
- `wiki/colonization.md` — 附录 C 此前**只有一个指向来源页的指针、没有数据**；现把按设施的**详细星系得分表**（54 项，从 Coriolis 8 到各枢纽 5）完整入库到“星系得分与每周 CR 奖励”节。
- `wiki/colonization-planning.md` — 新增“空间槽位与地面槽位的价值”（违禁品强链只能轨道、CMM 只能地面、大型 T2 聚居地 1 T2 CP→2 T3 CP、行星枢纽优势等）；“附录 A 其余高级策略”补 **庇护港口 / 倾倒科技值 / 先 T3 后 T2**（原有翻转顺序、刷 T3、港口嵌套已在）；新增“案例研究：精炼 / 农业星系选址”要点（含农业港口偶发不产出的 Bug、潮汐锁定修正、水世界/岩石天体偏好）。
- `wiki/economy-types.md` — 新增“复合经济类型的商品影响（附录 D 摘要）”：说明轨道/地面两侧供货/需求/消耗差异与读法，**逐商品全表（约 460 行）仍留在 raw 手册**，不全文复制。
- `wiki/source-ed-colonization-guide.md` — 案例研究与附录 A/C/D 改为逐项指向实际入库位置。

**备注**: 摘要式入库，全文保存在 `raw/精英：危险殖民手册V1.0.md` 供核对。殖民手册原稿/译文权利归 CMDR Mechan 与 CMDR Carol Kerman（见 `raw/README.md`），未声明开放再分发许可，故只做要点整理与来源标注。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-28] bgs-guide-coverage | 补齐 BGS 手册未入库章节

**操作类型**: 资料覆盖度审查（用户问“BGS 手册里的内容完全入库了么”）

**方法**: 提取 `raw/ED-BGS指南.md` 的 168 个章节标题，与 `wiki/` 各页做关键词覆盖筛查，再人工核对低命中项，区分“标题措辞差异”与“真缺口”。

**结论**: 大部分章节已有对应实体页（派系/状态/影响力/冲突/扩张/撤退/犯罪/PP2.0/殖民/工具箱），但发现 4 处实质缺口，本次补入：

- `wiki/bgs.md` — 新增“**解读空间站新闻**”：Tick 后第一时间渠道、赏金报告、犯罪报告（犯罪活跃度而非损失额）、Top 5 本地势力赏金、详细交通报告、活跃人数；含交通报告读法（Type-9/Cutter 运输船=正常贸易与扩张压力、Squelch 与 Burn Out）与盲区（Apex/航母转移不计入；殖民更新后本地/全局/势力悬赏板块已移除）。
- `wiki/system-states.md` — 在“状态与行动效率”下补**行动 → 滑块/状态效应总表**（源自 2016 开发者直播原理图，明确标注社区推测、非完整清单，逐任务以 Colonia Census 为准），并补“用特定商品缩短事件状态”**尚无定论**的注记。
- `wiki/factions.md` — 四大理念表新增“非法任务概率”列（犯罪类很多、其余一般）。
- `wiki/trade-optimization.md` — 补**高需求贸易循环**与游戏内星图 Economy 模式彩线读法。
- `wiki/source-ed-bgs-guide.md` — 参考附录改为逐项指向对应实体页的入库位置。

**备注**: 仍是**摘要式入库**，`raw/ED-BGS指南.md` 全文保留在 `raw/` 供核对；BGS 指南为 CC BY-NC-SA 4.0，与仓库 CC BY-SA 不兼容，已在 `raw/README.md` 标注。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-28] stale-content-sweep | 潜在过时内容全库排查

**操作类型**: 数据审查 / 修正（用户问“还有什么可能潜在过时的内容”）

**方法**: 先按 `[[data-freshness]]` 的严筛法扫旧年份 + 强断言词，再分 3 组并行只读核实（Powerplay/中队；外生物学价/工程/材料；Operations/CG/版本现状），对照官方更新说明与开发日志、INARA、Fandom、Canonn、DSN、EDEXO、EDFM、EDSY 线上数据。

**修正清单**:
- `wiki/bgs.md`、`wiki/source-ed-bgs-guide.md` — BGS 指南 PDF 旧地址 `sinc.science/guide.pdf` 已 404，改为 **`sinc.science/bgsguide.pdf`**（站点标注新 URL）。
- `wiki/community-goals.md` — 档位改为现行 5 档（Top 100/75/50/25% + Top 10 CMDRs，旧 CG 另有 Top 10%）；补 **Merc Coins**（2026-11 CG Top 75% 得 150 MC）；最低档量级改为常见 7,000 万 Cr。
- `wiki/upcoming.md` — Law & Disorder 记录处理补 **Syndicate Administrators / 向当地 authorities 投案**；海盗顺从判定补**双方船只相对实力**（11 月开发日志）。
- `wiki/operations.md` — Under Siege“提前完成”由“曾存在”改为 **4.4.1.1 列为已知问题、4.4.2.0/4.4.2.1 未见修复**；4.4.1.1 另调整 Easy BT 难度。
- `wiki/version-history.md` — 补 **4.4.1.1（2026-09-03）** 行；4.4.2.0 行补旧船再平衡船型清单（与 `upcoming.md` 交叉引用对齐）；“约 8 万新星系”标为动态社区数字。
- `wiki/squadrons.md` — 采矿特长 **+12%→+20%**（2025-09 Lakon 采矿试验 CG 永久 +8%）；货物保险由“报销 50% 购买价值的信用币”改为 **2025-11-11 Dodec 改版后“恢复 50% 丢失货物到船上”**；排行榜 **7→8**（4.4.2.0 修复 Operations 分类）；奖杯展示加长期性存疑注。
- `wiki/powerplay.md`、`wiki/guide-links.md`、`wiki/rare-commodities.md` — 稀有商品刷功勋的 Reinforcement 减益补 **2025-07-03 起 −20%～+30% 滑动修正**（原只有 −35% 基础项）；数据端口标注 **2025-11-11 已带反滥用措施重新启用**；care package 补 **30 天过期自动开启**；“+25% 赏金加成”标注未找到独立来源。
- `wiki/exobiology.md` — Exobiologist 等级表加注“无官方精确表、多来源分歧”，并列出另一套常见社区口径（Compiler 84,475,000 / Elite 8,426,250,000 / Elite III 21,560,000,000 / Elite IV 26,070,000,000 / Elite V 30,553,600,000）。
- `wiki/materials.md` — “三大类各自总上限 1000”改为**源自 2.4 时代的旧说法、当前只列单材料上限**。
- `wiki/alien-species.md` — 22 属 121 种加注 EDEXO 的 25 属 126 种分类口径差异（物种集合一致）。
- `wiki/engineering.md` — Extended Cargo Rack 加注 **EDSY 2026-11-21 为 G4 +37.5%**，与 Inara +34.4% 冲突，以游戏内为准。
- `wiki/data-freshness.md` — EDSY 本地快照 2026-10-21，**线上 eddb.js 已更新至 2026-11-21**，本地落后约 1 个月，精确数值以 EDSY 现值为准。

**核实为当前、未改动**: Canonn 价格表高价值物种（多源逐项一致，无 2025-09-30 后的调价）、87 蓝图 / 86 实验效果数量、75% 抗性上限、Plasma Slug 0.022 t/发与材料、MercGear 清单、146 种飞船材料与等级映射、Odyssey 33 Assets 酒保值、Powerplay 12×12 解锁矩阵与 Rank 100 福利（逐格一致）、当前版本 4.4.2.1、8 种 Operations 与 Merc Coin 上限、BGS V3.0 仍为最新版。

**仍存不确定性**: 外生物学等级无官方表；EDSY 本地快照滞后；Extended Cargo Rack 两源冲突；中队奖杯是否长期展示。`python audit/check_wiki.py` 为 0 errors。

## [2026-11-28] arx-credits-dates | 补齐 ARX 先行船的信用币开售日期

**操作类型**: 数据更新（用户反馈“类似 Nomad 的过时情况”）

**修改文件**:
- `wiki/version-history.md` — “2024–2026 新船与载具”表补齐 7 艘信用币开售日期：Type-8 **2024-11-28**、Mandalay **2025-02-26**、Corsair **2025-07-04**、Panther Clipper Mk II **2025-10-30**、Type-11 **2026-01-22**、Caspian Explorer **2026-03-23**、Kestrel Mk II **2026-06-25**；Python Mk II / Cobra Mk V / Lynx / Nomad 原有日期保留。Rhino 与 Anaconda Mk II 标注“截至 2026-11-28 仍 ARX 独占”。两处“ARX 抢先通常 3–4 个月”改为“约 3–4 个月或更长，以各船公告为准”。
- `wiki/mining.md` — Type-11 删去“非 Odyssey 玩家需用 ARX 解锁”的过时表述，改为 2026-01-22 已开放信用币；Rhino 机库要求恢复为 **Large Planetary Vehicle Hangar**（Mk II 仅更轻同容量变体），消除与前文矛盾。
- `wiki/fsd-technology.md`、`wiki/ship-operations.md` — SCO 优化船旧 4 艘列表改为 11 艘并指向 `[[ships#完整飞船属性参考]]`，注明 Nomad 无 FSD 不适用。

**佐证**: 官方 Galnet “enters full production”：Type-11 (2026-01-22)、Caspian Explorer (2026-03-23)、Kestrel (2026-06-25)、Panther Clipper (3311-10-30)、Cobra Mk V；官方 Python Mk II 更新说明 (2024-08-07)；Fandom 各船页与官方社交帖（Type-8 2024-11-28、Mandalay 2025-02-26、Corsair 2025-07-04、Caspian/Panther、Rhino/Anaconda Mk II 仍 ARX）。日期为官方 Galnet 的优先，未找到官方精确日期的（Type-8 / Corsair）标为社区口径。

**备注**: 由用户“看看有没有类似 Nomad 的过时情况”触发的全库排查；除上述外未发现“即将推出”式的陈旧断言。校验 `python audit/check_wiki.py` 为 0 errors。

## [2026-11-28] nomad-format | Nomad 按现有飞船格式并入 ships.md

**操作类型**: 结构修正（用户口径）

**修改文件**:
- `wiki/nomad.md` — 删除新建的独立单船页（全库没有单艘飞船的独立页面，不符现有格式）。
- `wiki/ships.md` — 在“2024-2026 年新飞船”表加 Nomad 一行，并在该节下新增 `### Nomad（舰载探索小艇 / SLV）` 小节，完整收录规格、可部署母船（Mk I 13 艘 / Mk II 3 艘）、扫描器/着陆/内部/武装机制、与 SLF 和小型船的区别、来源。
- `wiki/ship-operations.md` — Nomad 段缩为摘要 + 指向 `[[ships#Nomad（舰载探索小艇 / SLV）]]`，避免两处重复维护。

**备注**: 按用户 2026-11-28 口径——飞船内容沿用 `ships.md` 的表格 + 小节格式，不建单船实体页。校验 `python audit/check_wiki.py` 为 0 errors（修正两处锚点写法以匹配实际标题）。

## [2026-11-28] nomad-refresh | 更新 Nomad 信息与规格

**操作类型**: 数据更新（用户反馈过时）

**修改文件**:
- `wiki/ship-operations.md` — Nomad 节重写：补**2026-11-05 起可用信用币购买**（此前只有 6-30 ARX 抢先体验）；补官方规格（极速 255 / Boost 302 m/s、机动 8/10、护盾 60、装甲 81、质量 20 t、14.51×11.06×4.38 m、无 FSD）；澄清 **Mk II Biological Scanner 是脉冲扫描/标绿未采样个体，不能替代 Genetic Sampler**；补固定 Pulse Laser（4.4.0.0）与 4.4.0.2/4.4.0.3/4.4.2.1 相关修复；官方名 **Vessel Bay**（EDSY 名 Vessel Hangar）；单座仅船主可驾驶。
- `wiki/exobiology.md` — 推荐载具与版本沿革同步：Nomad 改为 3312-06 推出、3312-11-05 信用币可购；扫描仪说明改为标绿且仍须下船采样。
- `wiki/version-history.md` — Nomad 行补信用币日期、固定 Pulse Laser 与无 FSD。
- `wiki/abbreviations.md` — SCO 优化船列表**移除 Nomad**（无 FSD、0 LY，不适用 SCO），并加注说明。

**佐证**: [Frontier 官方 4.4.0.0 更新说明](https://elitedangerous.com/news/updates/4-4-0-0)（Nomad、Mk II Biological Scanner、Pulse Laser、Vessel Bay 适配舰船）、[Frontier 商店页](https://www.elitedangerous.com/store/ships/nomad)（规格与 MK II Discovery Scanner）、[Fandom Nomad](https://elite-dangerous.fandom.com/wiki/Nomad)（2026-11-05 信用币开售）、[INARA 实测日志](https://inara.cz/elite/logbook/99320/)（2026-11-12 确认已可用信用币、扫描器标绿行为）、官方 4.4.0.2 / 4.4.0.3 / 4.4.2.1 更新说明（修复项）。

**备注**: 信用币开售日期为 Fandom + INARA 社区日志口径，官方更新说明未单列该日期。

## [2026-11-28] variant-value-note | 明确花色不影响收益

**操作类型**: 概念澄清

**修改文件**: `wiki/alien-species.md` — 在 Canonn 恒星型节的花色缩写后加注：**花色不影响 Vista Genomics 定价**，按物种定价、同一物种不同花色同价，唯一倍率是 First Logged ×5；Fandom 旧表 Anemone Croceum 3,399,800 是过时物种定价而非花色溢价，已按 Canonn 修正为 1,499,900。花色只影响 Codex 收集与辨识。

**佐证**: Canonn [Vista Genomics 价目表](https://canonn.science/codex/vista-genomics-price-list)（按物种列价、无花色列）、[DSN Vista Genomics values](https://ed-dsn.net/en/vista-genomics-values/)（同样按物种列价）、BioInsights 文档 “Base Value: The value in credits of each biological”。

## [2026-11-28] canonn-stellar-variants | 入库 Canonn 恒星型与花色变体数据

**操作类型**: 资料补录（Canonn）

**修改文件**:
- `wiki/alien-species.md` — 在属总览与高价值环境之间新增“**恒星型与花色变体（Canonn）**”节：明确**恒星型决定花色变体、不是能否生成**；15 种影响花色的恒星型（O/B/A/F/G/K/M + L/T/TTS/Ae/Y/W/D/N，约 70% 物种为恒星决定型）；15 属的恒星/材料决定方式表；花色缩写对照；高价值物种表（Fluctus、Tectonicas、Segmentatus、Stigmasis、Vermis、Speculumi、Virgam 为恒星决定型并列属级星型→花色；Biconcavis、Deltahedronix、Extremus、Electricae 为**材料决定型**，不能按星型推断），附 Canonn 物种页的天体/大气/温压重力范围。
- `wiki/exobiology.md` — 价值速查表的指针改到新节，并提示材料决定型物种不能靠筛恒星光谱找。

**佐证**: Canonn [Odyssey Family](https://canonn.science/codex/odyssey-family-familia-odysseae)（属级决定方式、15 星型、约 70% 比例）、[Appendices](https://canonn.science/codex/appendices)（花色缩写与全称）、各属页 Stratum / Fonticulua / Tussock / Cactoida / Clypeus / Recepta / Concha / Fumerola / Electricae（星型→花色表与物种环境数值），数据截至 3311-09-30，为社区统计非 Frontier 官方规则。

**备注**: 此前 wiki 只有 Electricae 的材料花色，没有任何恒星型→花色数据；本次首次入库。旧脚本误报的 25 条已由 `fix-link-checker` 修正，本次校验 0 errors。

## [2026-11-28] credit-wording | 更正搭建者与维护者的表述

**操作类型**: 鸣谢措辞更正

**修改文件**:
- `wiki/index.md`、`README.md` — 鸣谢段中“helium mixture optimal 进行了最初始的工作”改为“**helium mixture optimal 完成了本知识库的搭建，当前的修改与维护是在其基础上进行的**”。

**备注**: 按用户 2026-11-28 口径——知识库由 helium mixture optimal 搭建完成，现维护者（CMDR kxdxzr）只是进一步修改与维护，不应写成“最初始的工作”这种从零起步的表述。原 `credits` 条目保留为历史记录并加注更正指向。

## [2026-11-28] fix-link-checker | 修正 wiki 链接校验脚本

**操作类型**: 工具修复

**修改文件**:
- `audit/check_wiki.py`（新建）— 把原先只在临时目录的校验脚本修好后入库。修复三处 bug：① 链接锚点与标题用同一个 `norm()` 归一化（旧脚本只归一化标题、不归一化链接里的锚点，导致带括号/标点/空格的标题全部误报）；② 省略页名的同页锚点链接按当前页解析（旧脚本查空页名，必然报错）；③ `log.md` 里 `[[wikilink]]` / `[[双向链接]]` 两个格式示例加入忽略名单，不再当成断链。
- `skill/wiki-manager.md` — 健康度检查的基础项改为引用该脚本。

**验证**: 全库运行结果为 `OK pages + anchors + tables / 0 errors`（旧脚本误报 25 条）。另在临时目录做负向测试：合法的带括号锚点与同页锚点通过，故意写坏页面名和锚点仍被正确报出，确认没有放宽到漏检。

**备注**: 原 25 条中 23 条是误报、2 条是格式示例；wiki 链接本身没有断裂。

## [2026-11-28] repo-link-location | 仓库地址写入知识库入口

**操作类型**: 位置调整

**修改文件**:
- `wiki/index.md` — 仓库地址改为用户指定原话：**仓库地址：[https://github.com/kxdxzr/ED_wiki](https://github.com/kxdxzr/ED_wiki) — 公开供他人核对数据与修订记录。** 括号内保留目录说明与许可信息。
- `README.md` — 删除同一句仓库地址（用户明确要求放在知识库，不放 README）。

**备注**: LLM 查询与知识库检索只读 `wiki/`，README 不在检索范围内，故地址以 `wiki/index.md` 为准。此前 `repo-link-record` 条目中“README.md 补同一仓库地址”的记录由本次调整覆盖。

## [2026-11-28] hge-population | 补充 HGE 人口条件口径

**操作类型**: 数据佐证补充

**修改文件**: `wiki/signal-sources.md` — HGE 小节把“人口 ≥100 万的高人口星系最常见”补成完整口径：Frontier 未公布生成公式；人口影响刷新频率、不改变掉落种类（掉落由控制派系归属/状态决定）；10 亿+ 更稳定；Pharmaceutical Isolators 的 `Outbreak + 人口 > 100 万` 是唯一把人口写进掉落判定的条件。

**佐证**: Inara 材料指南（至少 100 万，10 亿+ 更一致）、edmining 材料指南（人口不改变掉落、只改变刷新频率）、Fandom High Grade Emissions 页；Frontier Issue Tracker 有玩家报告低人口 Civil Unrest 系统刷不出 HGE，属玩家报告非官方说明。前次审计把该条列为 Fandom-only，本次补上独立社区来源。

## [2026-11-28] fandom-source-audit | Fandom 来源独立佐证审查

**操作类型**: 信源审查 / 数据修正

**方法**: 5 个并行只读审查覆盖 49 个引用 Fandom 的实体页，对照 Canonn、Inara、EDSM、Spansh、EDSY、Frontier 官方更新说明/开发日志/商店页、Deep Space Network、ED PvE Combat Wiki、EDEXO、Elite Wiki 逐项核对；关键修正再用 websearch 直接复核原始来源。汇总写入 `wiki/data-freshness.md` 新增的“Fandom 来源佐证审查（2026-11-28）”段。

**已确认有独立佐证（保留）**: 材料 146 种与 28/71/47、等级/存储上限、材料交易全矩阵、Odyssey 33 项 Assets 及酒保值、Rhino 规格与 9→12 钻机热修、Haz RES 20 km 翻倍、精炼厂 10 仓、Type-11 规格、高价值外生物学价与 ×5、军衔解锁与邀请任务地点、Law & Disorder 2026-12 机制、Powerplay 2.0 矩阵、CG 档位、Titan/Guardian 遗址数据、飞船制造商与 SCO 优化、75% 抗性上限、官方版本日期。

**修正清单**:
- `wiki/alien-species.md`、`wiki/exobiology.md` — 按 [Canonn Vista Genomics 价目表](https://canonn.science/codex/vista-genomics-price-list) 与 [EDEXO](https://bahuckel.com/projects/edexo-compare/species) 修正 11 处 Fandom 过时价：Brain Tree 五种 3,565,100→1,593,700（八种同价）、Bacterium Nebulus 9,116,600→5,289,900、Scopulum 8,633,800→4,934,500、Crystalline Shard / Amphora Plant 3,626,400→1,628,800、Sinuous Tuber Albidum 3,425,600→1,514,500、Anemone Croceum 3,399,800→1,499,900，首录均按 ×5 同步；属范围同步收紧。Radicoida Unica 补价 119,037 Cr。
- `wiki/alien-species.md` — Anemone 不再写“全部 8 种只在 B/O”（DSN/SrvSurvey 记录 A 型巨星等）；Electricae Pluma 白矮星标为 DSN 待确认 / Canonn 有记录，并注明社区报告“亮星需求可能存在生成 bug”；Radialem 约 100 ly 改为社区经验非硬阈值（有 57–153 ly 实例）。
- `wiki/alien-sites.md` — Oya 摧毁日 3310-03-21→**3310-04-21**、Thor 3310-08-18→**3310-08-19**（Canonn 纪念碑 + GalNet）。
- `wiki/engineering.md` — 75% 抗性上限补丁日期 2025-12-02→**2025-12-11**（官方 4.3.0.1；12-02 是 4.3.0.0）。
- `wiki/odyssey.md` — NPC AI 改进原写“4.3.0.1 (2025-12-02)”，版本号与日期错配；改为 **4.3.0.0（2025-12-02）**，并注明 4.3.0.1 是 12-11 的抗性上限。
- `wiki/operations.md` — 4.4.0.2 热修日期 2026-07-01→**2026-07-02**（官方更新说明/论坛）。
- `wiki/community-goals.md` — CG 时长“持续一周”→“**1–2 周，现行多为两周，达标可提前结束**”（官方 CG 页/Inara 实例）。
- `wiki/factions.md` — 联邦-帝国和约 2381/2382 改为**注明来源分歧**（ED Fandom/Elite Encounters RPG 为 2381，英文维基/Elite Wiki 为 2382），删除不准确的“八百年对峙”。
- `wiki/player-groups.md` — Canonn 成员 3,800 加注为 Fandom 旧记录，Inara 2026-11 快照为 635。
- `wiki/modules-core.md` — 发电厂完整度 0% 且故障的输出补 **20%**（ED PvE Combat Wiki）。
- `wiki/mining.md` — “勘探过岩石产量翻倍”改为社区实测倍率 E1.5/D2/C2.5/B3/A3.5（Frontier 未公布）。
- `wiki/rare-commodities.md`、`wiki/commodities-and-materials.md`、`wiki/odyssey-materials.md` — 商品/材料精确计数加注 Fandom 快照口径，稀有商品现行可购买为 140 种，Odyssey 分类可能不完整。
- `wiki/powerplay.md` — Jerome Archer 武器折扣由“实测不生效”软化为“报告不生效、需游戏内复核”（Fandom 标 bug，INARA 仍列生效）。

**备注**: 大量数值表（赏金券、战斗债券、地面 CZ 收益、威胁等级、恶名度时长、IF 手续费、FSD 燃料公式、NSP 半径、UI/中队细节）确认**无独立来源**，维持原样并在 `data-freshness.md` 汇总标注为社区口径。Fandom-only 不等于错误，但不应当作官方事实。

## [2026-11-28] exo-value-fix | 修正过时的 16,777,215 样本价

**操作类型**: 数据修正

**修改文件**:
- `wiki/exobiology.md` — 高价值表按新值重排：Fonticulua Fluctus **20,000,000**（首录 100,000,000）升到榜首；Concha Biconcavis **19,010,800**（首录 95,054,000）。两处旧的 `*16,777,215` 斜体值及属范围（Concha 2.35M–19.01M、Fonticulua 1.00M–20.00M）同步修正；表下补校正说明。
- `wiki/alien-species.md` — 属总览 Concha / Fonticulua 范围、全物种明细两个物种的基础值与首录值同步修正；表尾注记补校正日期。

**备注**: 2026-11-28 核对来源：
- https://elite-dangerous.fandom.com/wiki/Vista_Genomics （Fluctus 20,000,000；Biconcavis 19,010,800）
- https://elite-dangerous.fandom.com/wiki/Fonticulua （Fluctus 20,000,000；Oxygen 薄大气）
- https://canonn.science/codex/fonticulua （Fluctus 20,000,000，数据截至 3311-09-30）
- https://elite-dangerous.fandom.com/wiki/Exobiology_Sample_Values_and_Details （斜体 16,777,215 为可能过时值）

旧 16,777,215 为 Fandom 斜体标注的可能过时值（2²⁴−1）。用户反馈“价格总榜还是 16m”触发本次全表排查，Concha Biconcavis 一并修正。以上均为社区数据库中玩家上传的成交价，不是 Frontier 官方数值。

**口径确认（用户 2026-11-28）**：以后物种基础价**以 Canonn 为准**，Fandom 仅作补充。已复核 Canonn 价目表 https://canonn.science/codex/vista-genomics-price-list 与 Canonn Fonticulua / Concha 属页，Fonticulua Fluctus 20,000,000、Concha Biconcavis 19,010,800、Stratum Tectonicas 19,010,800 等本表高价值物种均与 Canonn 一致；`exobiology.md` / `alien-species.md` 已写入该口径。

## [2026-11-28] raw-copyright-triage | raw 版权分层处理

**操作类型**: 版权风险控制 / 资料整理

**修改文件**:
- `raw/steam-guide-2026/` — 删除（Steam 指南 #3478531941 全文 HTML/纯文本、IMAGE-MAP 与 554 张截图，约 329 MB）；作者 y1n4 未授予再分发许可，改为在 wiki 中保留原链接与摘要。
- `wiki/source-ed-steam-guide-full.md` — 由 7,900+ 行繁体全文+图片引用改为**原文入口与说明**短页，保留 frontmatter、Steam 原链接与交叉引用。
- `wiki/source-ed-steam-beginner-guide.md` — 移除 raw 文件路径引用，改为 Steam 原链接 + 摘要说明。
- `wiki/index.md` — 对应条目改为“原文入口与说明（原文/截图未随仓库分发）”。
- `raw/README.md`（新建）— 逐项列出来源与权利：数值数据保留并标注；`ED-BGS指南.md` 为 **CC BY-NC-SA 4.0**（与仓库 CC BY-SA 不兼容）；殖民手册译文权利归原作者/译者；官方更新说明 © Frontier；已移除的 Steam 指南条目标注原链接。
- `README.md` — 目录表与许可段改为指向 `raw/README.md`。

**备注**: 按用户 2026-11-28 选择的“分层处理”方案执行；**不重写 git 历史**，旧文件仍可通过历史访问，如需彻底清除须 rewrite history 或将仓库设为私有。

## [2026-11-28] license-switch-ccbysa | 许可证改为 CC BY-SA 4.0

**操作类型**: 许可证调整

**修改文件**:
- `LICENSE` — 用 Creative Commons 官方 `Attribution-ShareAlike 4.0 International` 法律条款全文替换原 GPL-3.0（428 行，取自 creativecommons.org/licenses/by-sa/4.0/legalcode.txt）。
- `README.md`、`wiki/index.md` — 许可说明改为 CC BY-SA 4.0，注明转载/改编需保留署名并以相同方式共享。

**备注**: GPL-3.0 虽可用于文档，但软件条款不贴合；CC BY-SA 4.0 更适合 wiki/数据类知识库。第三方 `raw/` 归档仍按原权利方条款，不受此许可覆盖。原 `license-and-readme` 条目为历史记录。

## [2026-11-28] maintainer-credit | 入库维护者署名与 Inara

**操作类型**: 元数据补录

**修改文件**:
- `wiki/index.md`、`README.md` — 鸣谢段后补一句维护者信息：**[CMDR kxdxzr](https://inara.cz/elite/cmdr/476457/)** ——超链接直接挂在 CMDR 名上。名字与链接取自该 Inara 页面。游戏内名括注后续按用户要求移除。

## [2026-11-28] credits | 入库鸣谢名单

**操作类型**: 鸣谢补录

**修改文件**:
- `wiki/index.md`、`README.md` — 新增“鸣谢”：感谢 CMDR leonora、CMDR AVE-Dorolis、CMDR SAMAR!TAN 等玩家分享经验；helium mixture optimal 进行了最初始的工作（按用户提供的名字原文记录）。**后续按用户 2026-11-28 更正**：helium mixture optimal 是完成了知识库的搭建，现维护者只是在此基础上进一步修改与维护；措辞见 `credit-wording` 条目。

## [2026-11-28] repo-link-record | 入库 GitHub 仓库地址

**操作类型**: 元数据补录

**修改文件**:
- `wiki/index.md` — 标题下补本库 GitHub 地址 https://github.com/kxdxzr/ED_wiki 与用途/许可说明。
- `README.md` — 补同一仓库地址。

## [2026-11-28] license-and-readme | 仓库加入 GPL-3.0 与中文 README

**操作类型**: 仓库元数据

**修改文件**:
- `LICENSE`（新建）— GNU GPL v3.0 全文，逐行对照 gnu.org 官方文本核验一致。
- `README.md`（新建）— 中文项目说明：入口页、目录结构、术语/数据约定、许可范围；明确非官方、第三方 `raw/` 归档仍归原权利方。
- `README.md` — 补“LLM-WIKI 格式说明”：页面类型/frontmatter、`index.md` + `log.md`、Obsidian 风格双向链接、`raw/` 只读、Ingest/Query/Lint 流程与术语规范。

## [2026-11-28] brain-tree-environment-table | 补脑树 8 物种环境表

**操作类型**: 补全

**修改文件**:
- `wiki/alien-species.md` — 新增“Brain Tree 各物种环境”表：属级共性（无大气 + 火山活动、Guardian 遗迹喷出坑、CCR 100 m）+ 8 物种的温度（100–500 K 分档）、是否需要 ELW/水基气巨（Roseum 例外）、地体类型（MR/HMC/Rocky/Rocky Ice）。

## [2026-11-28] brain-tree-same-entity | 明确材料农场与采样对象是同一生物

**操作类型**: 交叉说明与条件修正

**修改文件**:
- `wiki/engineering.md` — Brain Trees 坐标农场节补“同一实体”说明：与 [[exobiology]] / [[alien-species]] 的可采样 Brain Tree 属是同一类地表生物，刷 G4 不用采样、采样则走外生物学流程。
- `wiki/exobiology.md` — 材料农场提示补同一实体说明；Guardian 遗迹关联改为“社区推测，非绝对”。
- `wiki/alien-species.md` — Brain Tree 属总览与物种级条件补“无大气 + 火山活动、喷出坑、按物种温度/地体条件”，Guardian 遗迹关联标注为推测；补与材料农场的交叉链接。

**备注**: 经 Fandom Brain Tree 页、Canonn Guardians Trees、DSN Brain Trees 核对（2026-11-28）；Fandom 原文称 Guardian 遗迹关联 "not yet completely certain"。

## [2026-11-28] electricae-radialem-details | 补 Electricae Radialem 颜色材料

**操作类型**: 补全

**修改文件**:
- `wiki/alien-species.md` — “物种级专属条件”表中 Electricae Radialem 补星云距离（约 100 ly）与按颜色对应的材料（Sb 青、Po 钴、Ru 蓝、Tc 海蓝、Te 品红、Y 绿）。

## [2026-11-28] hardpoint-size-mapping | 明确 S/M/L/H 与 C1–C4 对应

**操作类型**: 术语澄清

**修改文件**:
- `wiki/abbreviations.md` — 武器章节补尺寸记号说明：S/M/L/H（Small/Medium/Large/Huge）即 C1/C2/C3/C4；EDSY 武器 `class` 字段与 `fdname` 后缀对应；强调武器硬点 1–4 级与内部隔舱 Class 1–8 是两套编号，`HP:[C…]` / `Opt:[C…]` 含义不同。
- `wiki/abbreviations.md` — “飞船型号”属性表前补记号说明：`HP:[C…]` 的 C1–C4 对应 S/M/L/H（以 Anaconda 为例），`Opt:[C…]` 为内部隔舱 Class 1–8，并说明 Util / MLF 字段。

## [2026-11-28] rhino-srv-entry | Rhino 入库补全

**操作类型**: 实体补全

**修改文件**:
- `wiki/ship-operations.md` — SRV 入门补 Rhino 购买/车库要求与兼容舰；“Scarab vs Scorpion”扩为三车对照表（用途、扫描器、价格、尺寸/货舱、极速、装甲/护盾、共乘、车库），并注明 50 t / 0.8 t 燃料、不可工程改造、12 台钻机（并行 6 台）。
- `wiki/abbreviations.md` — 新增 Rhino / 犀牛 条目；SRV 总表补第三款车型。

**备注**: Rhino 此前已在 `mining.md`（完整流程与数据）、`version-history.md`、`modules-optional.md`、`index.md` 入库，但 SRV 对照表与缩写表缺漏。规格经 Frontier 官方 Rhino 商店页/发布公告与 Fandom Rhino 页核对（2026-11-28）。

## [2026-11-28] rhino-hangar-variant | 修正 Rhino 机库要求

**操作类型**: 数据修正

**修改文件**:
- `wiki/mining.md`、`wiki/ship-operations.md`、`wiki/abbreviations.md` — 将“必须 Mk II Large Planetary Vehicle Hangar”改为“必须 **Large Planetary Vehicle Hangar**（大型版，普通 PVH 不行）”；Mk II 只是更轻的同容量变体（C2/4/6 为 9/15/25.5 t vs 12/20/34 t），EDS Y `reserved` 显示仅 Anaconda Mk II、Caspian Explorer、PC2、T11 可装。

**备注**: Frontier 官方 Rhino Standard 商店页写 "Requires a Large Planetary Vehicle Hangar (not included)"；8 月开发日志的 "Mk II" 是 ARX 包附赠版本。Fandom 的 Rhino 页写 Mk II，但其兼容表多数船标 Mk I，属资料不一致，按官方 + EDSY 数据修正。

## [2026-11-28] new-big-three | 补录 New Big 3 群内用法

**操作类型**: 术语补录（社区/群内口径）

**修改文件**:
- `wiki/ships.md` — Big Three 小节后补“New Big 3 / 新三大”：Caspian Explorer（里海）+ Panther Clipper Mk II（PC2）+ Anaconda Mk II（Ana2），对应探索/货运/多用途；明确标注非官方、英文主流资料无统一定义，属群内及部分中文社区用法。
- `wiki/abbreviations.md` — 新增 New Big 3 / 新三大 条目，同样标注来源口径。

**备注**: 英文资料仅确认旧 Big Three（Anaconda/Cutter/Corvette）；New Big 3 按用户群内口径收录，未当作官方或普适社区术语。

## [2026-11-28] big-three-term | 补录 Big 3 社区用语

**操作类型**: 术语补录

**修改文件**:
- `wiki/ships.md` — 新增“The Big Three（三大船）”小节：英文社区对 Anaconda / Imperial Cutter / Federal Corvette 的俗称，历史价格前三、定位互补，PC2 与里海上市后价格口径已过时但叫法沿用。
- `wiki/abbreviations.md` — 飞船简写表新增 Big 3 / Big Three 条目。

**备注**: 经 Fandom Anaconda / Federal Corvette 页核对（2026-11-28）。

## [2026-11-28] species-special-conditions | 补全属/物种专属条件

**操作类型**: 完整性核对与修正

**修改文件**:
- `wiki/alien-species.md` — Electricae 属总览行补「Pluma 需 A V/中子星/白矮星，Radialem 需近星云」；新增“物种级专属条件”表，收录 Anemone（B/O）、Bark Mound（星云）、Brain Tree（Guardian 遗迹）、Thargoid（Spire）与 Electricae 两种的母星/星云及颜色材料要求。此前 exobiology.md 提到的 5 条专属条件中，只有 Electricae 的恒星条件缺失，现已补齐并细分到物种级。
- `wiki/exobiology.md` — 前置条件段与高价值表后注记的 Electricae 口径改为「Pluma 需 A V/中子星/白矮星，Radialem 需近星云」，指向 alien-species 的“物种级专属条件”。

**备注**: 经 Fandom Electricae 页与 Deep Space Network 核对（2026-11-28）；原「Electricae 在白矮星/中子星」只适用于 Pluma，不适用于整个属。

## [2026-11-28] spansh-squadron-carrier-fuel | 用 Spansh 核实中队航母氚消耗

**操作类型**: 数据核实与修正

**修改文件**:
- `wiki/squadrons.md` — 氚消耗改为经 Spansh FC Router 核实：选 **Squadron Carrier**（mass=15,000 t、capacity=60,000 t），Sol→Colonia 46 跳估计 **1,934 t**，同路线个人航母 **3,039 t**；确认中队航母消耗更低，不能套用 Drake 的 68–133 t/500 ly。
- `wiki/tools-and-resources.md` — Spansh 舰队航母路线直达补“可选 Player Carrier / Squadron Carrier”说明。

**备注**: 通过 Spansh JS (`carrierStats`) 与 API（`carrier_type` / `capacity` / `mass`）实测对比，2026-11-28。

## [2026-11-28] species-env-single-source | 环境需求只保留一份完整详细版

**操作类型**: 去重

**修改文件**:
- `wiki/alien-species.md` — 新增“高价值物种的具体环境”表，收录 Stratum Tectonicas（HMC + CO2/O2/SO2/Ammonia）、Fonticulua Segmentatus（Neon）、Tussock Stigmasis（SO2）等此前只在 exobiology 高价值表里的环境备注；与“属总览”共同作为环境需求的唯一完整来源。
- `wiki/exobiology.md` — 高价值物种表的环境列改为统一链接 [[alien-species]]；两处价值表都不再维护环境数据。

## [2026-11-28] javelin-fuel-upkeep | 补中队航母氚消耗与维护费

**操作类型**: 机制补全

**修改文件**:
- `wiki/squadrons.md` — Javelin 中队航母表补：基础周维护 1,000 万（仅核心）、可选服务维护与个人 Drake 相近（全配约 3,335 万/周，由航母自身账户/中队金库支付）、跳跃维护 20 万/跳、氚油箱 1,000 t、氚消耗随距离与总质量变化且**不套用 Drake 的 68–133 t/500 ly**、债务超约 2.5 亿强制退役；补氚只能由停靠飞船转入、成员可捐赠与账单查看位置。

## [2026-11-28] exobiology-env-dedupe | 环境需求统一指向 alien-species

**操作类型**: 去重与术语澄清

**修改文件**:
- `wiki/exobiology.md` — “各属价值范围”表删除“典型环境”列，只保留价值/CCR；表后注明环境/重力/温度/恒星类需求以 [[alien-species]] 的“行星可采样生物”属表为准（Anemone 的 B/O 类恒星、Electricae 白矮星/中子星等均在那份详表）；前置条件段也加链接。

## [2026-11-28] squadron-carrier-details | 补中队航母购买与存储规则

**操作类型**: 机制补全

**修改文件**:
- `wiki/squadrons.md` — 中队银行补“拥有中队航母后可额外存无工程改造飞船/货物/步行材料，领取需停靠航母”；中队航母节补**购买流程**（资金存入中队银行 → 有 Squadron Carrier Vendor 的星系空间站购买，仅队长，可用 Inara 找）与使用方式同个人航母。

## [2026-11-27] upcoming-preview | 新建近期前瞻页

**操作类型**: 前瞻入库

**修改文件**:
- `wiki/upcoming.md` — **新建**：Law & Disorder（2026-12-09）完整前瞻——UCB、扫描改动、五档犯罪、PvP 犯罪/ATR、Record Cleaner 与船体恶名度、海盗货物索取与走私、Criminal 星系、Powerplay 关系、Scanner Scrambler / FSD Destabiliser / Copperhead、ARX 商店改版与视觉变化；另附已实装的 Anaconda Mk II、旧船再平衡、Found Adrift。
- `wiki/version-history.md` — 明确 Law & Disorder 日期 2026-12-09 并链接前瞻页。
- `wiki/crime-and-punishment.md`、`wiki/anarchy-factions.md` — 版本提示链接前瞻页。
- `wiki/index.md` — 新增 upcoming 摘要。

**备注**: 来源为 Frontier 官方 2026-09 / 10 / 11 Dev Log（11 月 dev log 发布于 2026-11-26），抓取于 2026-11-27；细节与日期可能变动，页面已标注以更新当天为准。

## [2026-11-27] abbreviation-audit2 | 缩写表二次审计补漏

**操作类型**: 缩写补全

**修改文件**:
- `wiki/abbreviations.md` — 新增 **SCA**（Supercruise Assist）、**FSDI**（Frame Shift Drive Interdictor）、**TTS**（Text-to-Speech）。按候选清单复查，CMDR/FA/PIP/DPS/HUD/SCO/FC/NEWP/PTN/FCOC/GCI/EDDN/EDDI/EDHM/EDEB/MVR/GSRP/GMRP/GHRP/MGPC/MGSC/CQC/Colonia/BEZ/PC2/Ana2/T11/HazRES 等均已存在。

## [2026-11-27] cqc-full-form | 补 CQC 全称条目

**操作类型**: 缩写补全

**修改文件**:
- `wiki/abbreviations.md` — 新增 **CQC = Close Quarters Combat**（近距离战斗竞技场）条目，说明独立匹配、PF 六类等级之一、独立竞技等级 1–50 / Prestige 与 CD-43 11917 许可；此前全称只出现在 [[version-history]] 的 1.4 更新行。

## [2026-11-27] colonia-proper-noun | 明确 Colonia 是专有地名

**操作类型**: 术语澄清

**修改文件**:
- `wiki/galaxy.md` — Colonia 条目注明是专有地名（星系/星云/区域），不是 colonization（殖民）的缩写或同义词。
- `wiki/colonization.md` — 开头提及 Colonia 时加同类澄清。
- `wiki/abbreviations.md` — 新增 Colonia 条目，强调专有地名含义。

## [2026-11-27] t11-vs-ana2-controller | 补 T11 对 Ana2 的核心优势

**操作类型**: 机制补充

**修改文件**:
- `wiki/mining.md` — T11 的 Mk II Mining Multi-Limpet Controller（5A，14 架）明确为相比 Anaconda Mk II 的核心优势：Ana2 装不了 T11 专属控制器（EDSY `reserved` 仅 T11），只能用普通控制器（C3 Mining 多用途 4 架、7C/A Universal 8 架、Class 5/7 专用收集 3/4 架）拼收集量，难以匹配 2 门 Mining Volley Repeater 的碎片产出；删除“只能用多台 3C（每台 4 架）”的错误说法。

## [2026-11-27] abbreviations-gaps | 补常见缺失缩写

**操作类型**: 缩写补全

**修改文件**:
- `wiki/abbreviations.md` — 新增常见缺失缩写：FC、EDDN、EDDI、EDHM/EDHM UI、EDEB、Miner's Tool；Open/PG/Solo、NEWP、PTN、FCOC、GCI；BEZ；SRP 与 **GHRP/GMRP/GSRP**；MVR；Ana2/安娜2（前缀与 Anaconda 的 Ana 相同）、PC2、T11。CG 条目链接改为 [[community-goals]]。

## [2026-11-27] t11-mgpc | 补 T11 作为 MGPC 载体的说明

**操作类型**: 机制补充

**修改文件**:
- `wiki/mining.md` — Type-11 专属优势新增：C7 配电在中型船里相对宽裕，是 **MGPC（Modified Guardian Plasma Charger，预改造守护者等离子充能器）** 不错的载体；链接 [[anti-xeno]]。
- `wiki/abbreviations.md` — 新增 MGPC 与 **MGSC（Modified Guardian Shard Cannon，预改造守护者破片炮）** 缩写条目。

## [2026-11-27] mining-res-context | 澄清 RES 的战斗与采矿语境

**操作类型**: 表述修正

**修改文件**:
- `wiki/mining.md` — “按需求选择”表中 Anaconda（旧型）/Type-10 的“适合 Haz RES”改为“武装采矿 / 高海盗威胁区”“重装防御 / 高海盗威胁区”，注明是以**击杀海盗为主、顺带采矿**的战斗场景，不是采矿效率推荐；表后加注区分 RES 的采矿产出加成与击杀海盗场景。

## [2026-11-27] steam-content-merge | 把 Steam 全文内容拆进实体页

**操作类型**: 内容整合（非原文存档）

**修改文件**:
- `wiki/new-player-guide.md` — 补人物创建/改名与删档：CMDR 前缀、外观可免费改、**500 ARX 改名**（Frontier 官方改名页）、**Options → Clear Save** 删档且 ARX 购买内容保留。
- `wiki/ship-operations.md` — 新增“涂装与外观（Livery）”：ARX 外观、每周免费上限 400、CMDR/载具外观、飞船改名与 ID、VEHICLE EXTRAS、HOLO-ME、SUIT COSMETICS。
- `wiki/settings.md` — 新增“外部摄影机与自由视角”：`Ctrl+Alt+Space`、小键盘 0、Q/E/R/F/ASDW、DETACH CAMERA、Camera Suite/Free Camera 键位。
- `wiki/exobiology.md` — 新增“Codex 扫描”：DSS 蓝区仅示可能位置、CODEX 面板线索、三处不同群落采样、Short Range Composition Scanner 上传、CODEX DISCOVERIES 出售。
- `wiki/index.md` — 更新四个页面摘要。

**备注**: 按用户 2026-11-27 口径，Steam 全文与社区帖要**把知识拆进实体页**，而不是只做原文存档页或文件路径引用；原文页仍保留作溯源。社区帖内容已在此前进入 abbreviations/guide-links/rare-commodities/powerplay。

## [2026-11-27] raw-ingest-glossary-steam-community | 补入库三块 raw 资料

**操作类型**: raw 资料入库

**修改文件**:
- `wiki/abbreviations.md` — 追加 **400+ 条全量中英文术语对照表**（来自 `raw/glossary-zh-en.md`，2026-07-24），原常用缩写表保留在前。
- `wiki/source-ed-steam-guide-full.md` — **新建**：Steam 2026 新手教学 7,900+ 行完整原文（繁体）与图片引用入库；摘要页链接过去。
- `wiki/source-community-posts.md` — **新建**：3 篇社区原帖（模组/武器简写、稀有商品刷功勋、YN 旧视频目录）原文入库。
- `wiki/index.md` — 新增三个来源页摘要，并更新 abbreviations 摘要。

**备注**: 按用户 2026-11-27 口径，raw 中此前未完整入库的三块内容全部纳入 wiki；保留原文措辞与繁体，图片仍引用 `raw/steam-guide-2026/images/`。

## [2026-11-27] settings-page | 新建游戏设置页

**操作类型**: 新页面

**修改文件**:
- `wiki/settings.md` — **新建**：画面预设与高成本项、HUD 缩放/色盲/字幕、音量分层与输出设备、语言、控制与绑定备份；链接 new-player-guide、ship-operations、pvp、tools-and-resources。
- `wiki/index.md` — 新增 settings 摘要。

**备注**: 依据 [[source-ed-steam-beginner-guide]] 第一部分“入门与设置”与游戏内 Options 通用项；不列“最佳数值”，强调随版本/硬件变化。

## [2026-11-26] mobility-score-boost | 机动评分纳入极速与 boost 覆盖率

**操作类型**: 评分公式修订

**修改文件**:
- `wiki/ships.md` — 全量 49 艘的“机动评分”改为 5 项加权：`0.45×俯仰/50 + 0.10×滚转/120 + 0.20×偏航/33 + 0.05×极速/320 + 0.20×boost覆盖率`；按用户口径**俯仰主导、偏航 > 滚转**（滚转降到 0.10、偏航升到 0.20），极速 5%、boost 20%。**boost 覆盖率用 EDSY `boostint`（充能间隔）倒数归一化**（最短 4 s 记满分），Kestrel Mk II（隼）92 仍排第一，Cobra Mk V 91、Eagle 87。49 行分数全部重算。
- `wiki/log.md` — 记录公式。

**备注**: “隼”指 **Kestrel Mk II**，不是 Eagle；原始数据来自 `raw/ship/_index.json`（EDSY 2026-10-21）。boost 覆盖率使用 stock PD 的 `boostint`；换最大 A 级 PD 可把 ENG 充能率提高约 1.45–1.54 倍，但受船体最大 PD 槽位级别限制，评分是 stock 基线而非改装上限。

## [2026-11-26] stale-info-screening | 制定过时信息筛查方法

**操作类型**: 数据审计方法

**修改文件**:
- `wiki/trade-optimization.md` — 承包商系统节残留的“中文社区 10万–20万 Cr/吨”改为常见 2万–10万、上限最多 10万；装满 24,000 t 成本同步改为 4.8亿–24亿。
- `wiki/data-freshness.md` — **新建**：数据源时效表、已知过时/已修正清单、无日期断言的筛查与复核规则。
- `wiki/index.md` — 新增 data-freshness 摘要。
- `wiki/log.md` — 记录筛查方法与结果。

**方法**（两步扫描，均排除 log / version-history / index / source-* 等历史页）：
1. 宽筛：正则找 2023–2025 年份、hedge 词（“可能/预计/待验证/旧版/非官方”等）、“仅 ARX”等，结果 296 行——绝大多数是正常的不确定性描述，不适合直接当过时处理。
2. 严筛：**旧年份 + 数值/推荐/门槛类断言 + 不含“已过时/旧版/历史/估算/待验证/⚠️”等自注**，结果仅 3 行（BGS 指南哲学、银河之巅社区报道、EliteBGS 停更提示），均已带说明，无需修改。

**结论**: 真过时信息应判定为“带旧日期的明确数值/推荐断言，且未被标注为历史/非官方/待验证”；对这类条目再逐条用实时 INARA/EDSY/Spansh 复核。普通 hedge 词不是过时信号。

## [2026-11-26] community-goals-page | 新建社区目标专页

**操作类型**: 新页面

**修改文件**:
- `wiki/community-goals.md` — **新建**：CG 周期、SIGN UP 与 Transactions 追踪、五类目标与上交地点、贡献档位（Top 100%→Top 10）、个人/全球奖励、两周领取规则（信用币自动入账、其它奖励需到 CG 站领）、新手技巧。
- `wiki/new-player-guide.md` — CG 简介节链接专页。
- `wiki/index.md` — 新增 community-goals 摘要。

**备注**: 依据 Fandom Community Goals（2026-11-26）与 [[new-player-guide]] 既有口径；非信用币奖励逾期是否失效以游戏内提示为准。

## [2026-11-26] pvp-evasion-controls | 补 PvP 逃生、反逃脱与控制绑定

**操作类型**: 机制补充与去重

**修改文件**:
- `wiki/pvp.md` — 用户规则补“禁用追踪导弹（Seeker / Pack-Hound）”；新增“PvP 逃生基础”（Cerberus 指南：投降、4 PIP SYS/2 ENG、boost 规避、Plot Next System、高跳离开）；新增“阻止逃脱的手段与应对（PvP 视角）”表（质量锁、质量锁定弹药、FSD Interrupt/FSDI、Shift-Lock/Ion Disruption、FSD Interdictor）。
- `wiki/ship-operations.md` — “推荐按键绑定”新增“PvP / 逃生专用绑定”表（Plot Next System、高跳分离、Submit、Boost、FA、Chaff/Heat Sink/ECM/SCB、Silent Running）。

**备注**: 反逃脱机制的数值细节已存在于 [[supercruise-hyperspace]]、[[engineering-experimental]]、[[modules-weapons]]、[[ship-operations]]，PvP 页只保留应对要点并链接过去，避免重复。术语按用户口径统一：超空间跃迁（Hyperspace，原“高跳”）、超巡（Supercruise，原“低跳”）；ECM 在玩家 PvP 中很少使用，主要靠 **boost + 侧推** 规避与重启后跃迁；进入 Open 要做好随时被拦截的准备，且一切逃脱的基础是船况（护盾/船体完整度/模块损伤）、配置与 rebuy 都提前备好。Chaff 只干扰万向/炮塔锁定，不能干扰导弹；Heat Sink 只在导弹发射前投放可打断热锁定，发射后无效；质量锁由同级/更重船体造成，Mass Lock Munition 是鱼雷实验效果；Shift-Lock Canister / Ion Disruption 是地雷效果。

## [2026-11-26] laser-mining-sites | 补全激光采矿找点知识

**操作类型**: 机制补全

**修改文件**:
- `wiki/mining.md` — 原“激光采矿最佳地点”扩为“激光采矿找点与效率（社区口径）”：Metallic 环限制（Metal-rich 的 Pt 热点不能激光采、双环内侧 Ring A）、DSS 探热点与 2–3 重叠、Miner's Tool 与知名重叠表、Haz RES 20km 产出翻倍与海盗扫描等待、A 级 Prospector / Multi 控制器不可当 Prospector、T11 Volley Repeater 不加普通激光、卖点 Inara 时效与需求 ≥4×、附近存油勺/FSD Booster、社区映射采矿。
- `wiki/index.md` — 更新 mining 摘要。

**备注**: 依据 SiriusCorp《Laser Mining Guide – Platinum Meta》（2026-01）与社区口径；市场/热点数据会随版本变化，以实时工具为准。铂金激光收益估计 1亿–1.5亿 Cr/h 已写入 [[new-player-guide]]。

## [2026-11-26] pvp-duel-rules | 新建 PvP 与约架页

**操作类型**: 新页面与机制补充

**修改文件**:
- `wiki/pvp.md` — **新建**：区分 Open 随机 PvP 与双方约定的切磋；明确下列规则均为**参考规则、实际由双方自行商议**；补开场流程（双方间隔约 10 km 对冲、交错后开战、关闭犯罪/通缉报警避免安保介入）、禁 Drag / 奶光、不能倒车、配装与场地约定，并补 Cerberus / PVP Hub 的 Fight Rules（禁高级弹药、禁 combat log、禁治疗/SLF、高跳不回场、默认中型船等）与推荐约定、通用礼仪。
- `wiki/new-player-guide.md` — 游戏模式节链接约架规则，并说明切磋与 Open 随机 PvP 不同。
- `wiki/index.md` — 新增 pvp 摘要。

**备注**: 规则来自用户 2026-11-26 口径（“切磋约架不能用 drag、奶光”），不同组织具体规则不同；“奶光”按 [[engineering-experimental]] 中的 Regeneration / Concordant Sequence（仅对 Wing 友军生效）解释。

## [2026-11-26] source-gap-followup | 补全来源指南遗留缺口

**操作类型**: 来源对照补全

**修改文件**:
- `wiki/tools-and-resources.md` — Inara 节新增账号配置步骤：注册/链接 Frontier 账号/导入数据、四项隐私设为仅中队成员可见（航行日志/任务日志/战斗日志/当前位置）、生成 API 密钥并在 EDMC 中配置、秘密行动暂停上报；承包商与货运社区补 [PTN Discord](https://discord.gg/ptn) 接单渠道，报价改为常见 **2万–10万 Cr/吨**、**上限最多 10万**（用户更正旧 10万–20万 的 20万上限到不了）。
- `wiki/new-player-guide.md` — 游戏模式改为表格；社区规范按用户 2026-11-26 更正：旧指南“多数团体要求 Open”已过时，现在基本无人强制完全 Open（至少其所在中队不要求），以所在团体规则为准；新增“快速赚取信用币（社区口径）”表（AX、外星生物学、团队采矿任务、承接玩家雇佣运殖民建材、高利润贸易、T11 铂金激光采矿）与 rebuy 第一法则。
- `wiki/colonization.md` — FAQ 补 4 问：拆除视图查确切设施类型、好星系槽位数、运输任务生成时机、理论最大人口。
- `wiki/trade-optimization.md` — 外网/国内承包商社区补 PTN Discord 接单渠道与 2万–10万 Cr/吨（上限 10万）报价。
- `wiki/mining.md`、`wiki/ships.md` — 按用户口径清理过时 Python 采矿推荐：T11 为现役最佳，Python 仅为预算/廉价选择。
- `wiki/index.md` — 更新 new-player-guide 摘要。

**备注**: 对照 [[source-ed-bgs-guide]] 与 [[source-ed-colonization-guide]] 的遗留缺口；赚钱数值为 2024 版指南社区口径，仅作量级参考。

## [2026-11-26] unlockables-index | 新建解锁装备总表

**操作类型**: 解锁物品补全与新页面

**修改文件**:
- `wiki/unlockables.md` — **新建**：人类科技经纪商解锁装备总表（Sirius AX Missile Rack、Azimuth Enhanced AX Multi-cannon、Bobblehead、Corrosion Resistant Cargo Rack、Engineered DSS V1、Enzyme Missile Rack、Engineered FSD 5A、PESCO FSD、Sirius Heat Sink Launcher、Meta Alloy HRP、Modified Mining Laser、Remote Release Flechette、Engineered Seeker Missile Rack、Shock Cannon）及逐级材料；守护者/Powerplay/军衔/CG/红币渠道索引。
- `wiki/index.md` — 新增 unlockables 摘要。
- `wiki/engineering.md`、`wiki/guardian-technology.md`、`wiki/fsd-technology.md` — 相关页面链接新总表。

**备注**: 此前 Sirius AX Missile Rack、Azimuth 强化 AX 多管炮、Bobblehead、Modified Mining Laser、Engineered Seeker Missile Rack、Sirius Heat Sink 的名称与解锁材料均未入库；本次以 INARA Technology Broker（2026-11-26）为准集中补齐。材料数量是解锁条件，不是库存证明。

## [2026-11-26] pesco-tdc | 补全预改造 SCO FSD 与 Titan Drive Component

**操作类型**: 解锁物品补全

**修改文件**:
- `wiki/fsd-technology.md` — 新增“V1 预改造 SCO FSD（PESCO）”：Class 2A–7A 各自的科技经纪商材料表（TDC、Datamined Wake Exceptions、Tellurium、Electrochemical Arrays、Chemical Processors、Propulsion Elements）、内置 G5 Increased Range + Faster Boot 且可再加 Mass Manager、非 SCO 5A 预改说明；新增 TDC 获取与风险（Titan 残骸打捞、腐蚀性货物、耐腐蚀货架、Caustic Sink/Collector），并补用户口径建议打法（高速小船 + RG 清无用掉落、点防拦截海盗破舱无人机）。
- `wiki/modules-optional.md` — Cargo Rack 节新增“耐腐蚀货舱 / 抗腐蚀货架”三级标题，并补 TDC 示例。
- `wiki/materials.md` — Propulsion Elements 用途补 PESCO FSD（每级 4–12 个）与 Titan 残骸来源。
- `wiki/commodities.md` — TDC 中文描述补 PESCO 用途与腐蚀性风险。
- `wiki/abbreviations.md` — 新增 PESCO、TDC 两个简写。
- `wiki/index.md` — 更新 fsd-technology 摘要。

**数据来源**: INARA Technology Broker（2026-11-26），各级预改造 SCO FSD 材料清单；Fandom Titan Drive Component 与社区口径（TDC 仅出自死亡 Titan 残骸、腐蚀性伤害）。PESCO 航程优势随船而异，不写固定数值。

## [2026-11-26] permit-reasons | 补充区域许可要求与不可获得原因

**操作类型**: 机制补全

**修改文件**:
- `wiki/permits.md` — 联邦军衔许可表补 HIP 54530（Silver Legal Group，Allied 后邀请任务，距 Sol 130.98 ly）；新增“为什么拿不到许可”表：未公开 Unknown Permit、剧情/事件封锁（Col 70/Cone/Regor/Horsehead/NGC 2264）、4 Sextantis 永不发放、CG 限时绝版、HIP 54530 版本限制、新手区永久撤销、HIP 22460 默认开放；修正注意事项中 HIP 54530 的旧说法。

**备注**: 剧情封锁原因除 4 Sextantis 外均为官方未公开，表内社区口径已明确标注，不作为官方确认。HIP 54530 邀请地点据 Fandom Permits/Federation 与 Frontier 论坛指南（Malchiodi Plant / Grasp of Unity）。

## [2026-11-26] server-maintenance | 补充服务器维护时间与时长

**操作类型**: 机制补全

**修改文件**:
- `wiki/new-player-guide.md` — “每周维护”改为表格：例行维护每周四 07:00 UTC（游戏内同 UTC），通常 30–60 分钟、偶尔约 2 小时；大版本更新可能数小时；每日 BGS tick 非全球同步。补充维护后生效内容（殖民设施、Powerplay 周循环、Pioneer Supplies、BGS/殖民地结算）。
- `wiki/bgs.md` — 每周维护句补充时长与更新维护差异，链接每日 Tick 结算。

**备注**: 时长为社区观察与官方公告常见区间，不是固定保证；以游戏内公告与 Frontier 官方渠道为准。

## [2026-11-26] od-elite-tracker | 新增战斗/任务工具与 Massacre 叠任务入口

**操作类型**: 工具条目补充

**修改文件**:
- `wiki/tools-and-resources.md` — 新增“战斗与任务工具”节：OD Elite Tracker、EDTools PvE、I.N.T.R.A.；注明 ODMissionStacker / Massacre Stack Manager 已由 OD Elite Tracker 取代（旧仓库 2025-10-23 归档），并链接 Massacre 机制与赏金页。
- `wiki/bounty-hunting.md` — “叠加 Massacre 任务”条目补充 EDTools PvE / I.N.T.R.A. 找任务源与 OD Elite Tracker 追踪进度，链接工具页。

**备注**: ODMissionStacker 仓库 README 明确 discontinued，继任者为 OD Elite Tracker（追踪 Pirate Massacre、贸易任务、殖民仓库、BGS、Powerplay、采矿与航母）。EDTools PvE 为 CMDR VicTic 的网页工具（v0.06，2026-02-04）；I.N.T.R.A. 由 INIV 维护，含 EDMC Agent 与赏金统计。

## [2026-11-26] tools-edison-eddi-edhm | 补全 EDISON、EDDI 与 EDHM UI 条目

**操作类型**: 工具条目修正

**修改文件**:
- `wiki/tools-and-resources.md` — EDISON 补 EDCodex 链接与完整用途（读取 Journal 坐标/朝向/高度、轨道与地表 waypoint 航线、语音与 overlay、坐标表导入；标注 Horizons 时代 v5.1）；EDDI 补事件语音、TTS/人格脚本、VoiceAttack 2、材料/货舱/任务/航母监控与 EDDN/EDSM/Inara 上报；EDHM UI 补内置 EDHM、社区主题、Horizons/Odyssey 兼容与按元素调色；删除“轻型/配套工具”中重复的 EDHM UI 行。
- `wiki/new-player-guide.md` — 工具表后加注：EDDI、EDHM UI、EDISON 等可选工具见 [[tools-and-resources]]。

**备注**: 三个工具此前均已在 `tools-and-resources.md` 入库，本次只补描述与入口说明。EDISON 依据 EDCodex 条目（v5.1，2019-01-08，Horizons 时代）；EDDI 依据 GitHub README（5.x 需 VoiceAttack 2）；EDHM UI 依据其 GitHub README（内置 EDHM、社区主题、Horizons/Odyssey）。

## [2026-11-26] common-tools-edomh-srvsurvey | 补强 EDOMH 与 SRV Survey 条目

**操作类型**: 工具条目修正与入口补充

**修改文件**:
- `wiki/tools-and-resources.md` — EDOMH 条目补官网与完整用途（Journal 实时追踪、套装/武器改装、工程师解锁、蓝图/任务/定居点掉落、配装模拟、航母订单/库存、EDSY wishlist 导入、数据终端 overlay）；SRV Survey 从“工程与材料工具”移到“探索工具”，描述由“表面元素追踪”修正为有机体扫描位置/采样距离、经纬度导航、Guardian 遗迹与建筑追踪。
- `wiki/new-player-guide.md` — “最重要的工具”表新增 EDOMH 与 SRV Survey。

**备注**: 两个工具此前已在 `tools-and-resources.md` 入库，本次是修正描述并补充新手页入口。SRV Survey 依据其 GitHub README（2026-11-26）：三大功能为 organic scans、ground target tracking、Guardian sites。

## [2026-11-26] anaconda-multirole | 明确 Anaconda 为大型多用途船

**操作类型**: 定位修正

**修改文件**:
- `wiki/ships.md` — 货船升级表与贸易船表中 Anaconda 的定位由“长途大型运输/贸易”改为“大型多用途（长途运输/贸易常用）”；贸易船表后新增说明：Anaconda 是大型多用途船，不是专用货船，纯堆货量应选 T9 / PC2。
- `wiki/trade-optimization.md` — 运输船选择第 6 条同步为“大型多用途船，长途运输常用”。
- `wiki/index.md` — ships 摘要注明 Anaconda 为大型多用途船。
- `wiki/abbreviations.md` — Anaconda 条目补“不是专用货船”。

**备注**: 官方描述为 versatile，可运货也可战斗；放在货船/贸易表中仅因为它常被用于长途运输，不代表船型分类是货船。

## [2026-11-26] rank-terminology | 统一「飞行员等级 / 海军军衔」术语

**操作类型**: 术语统一

**修改文件**:
- `wiki/ranks.md` — 标题改为“飞行员等级与海军军衔”；新增术语说明（Pilots Federation Rank = 飞行员等级；Naval Rank = 海军军衔）；正文统一用“等级”指六类飞行员等级，海军部分保留“军衔”；修正列表段落空行。
- `wiki/exploration.md` — 探索军衔→探索等级；表头、Elite 解锁与进度表述同步。
- `wiki/exobiology.md` — 探索军衔→外星生物学等级；表头、升衔、阈值与版本历史同步。
- `wiki/powerplay.md` — 势力军衔→势力等级；初始任务、门槛表、奖励包与路线建议同步。
- `wiki/squadrons.md` — CQC/PF/NPC Crew/贸易/战斗相关“军衔”→等级；中队内部五级军衔保留；申请信息改为“最高飞行员等级”。
- `wiki/permits.md`、`wiki/new-player-guide.md`、`wiki/missions.md`、`wiki/operations.md`、`wiki/bounty-hunting.md`、`wiki/crime-and-punishment.md`、`wiki/anarchy-factions.md`、`wiki/lore.md`、`wiki/alien-species.md`、`wiki/galaxy.md`、`wiki/index.md` — 按同一规则替换；海军军衔与“无军衔要求”等表述保留。

**备注**: 规则：单独说“军衔”指联邦/帝国海军；Combat/Trade/Explorer/CQC/Mercenary/Exobiologist 及 Elite 称“等级”。`log.md` 历史记录不改写。`wiki/ranks.md` 的改动为会话中已有的用户编辑，本次一并纳入提交。

## [2026-11-26] planet-atmosphere-landing | 补全行星档案、大气与可着陆条件

**操作类型**: 机制补全与数据统计

**修改文件**:
- `wiki/celestial-bodies.md` — 新增“行星档案字段（System Map）”：质量/半径/重力/温度/气压/火山/轨道/自转/轴倾角/固体成分/大气/地表材料及单位；新增“大气与可着陆条件”：0.1 atm 硬上限、Odyssey/Advanced Planetary Approach Suite 条件、可着陆天体类型限制、大气前缀命名（Thin/Hot thin/Hot/Thick/Hot thick）、可着陆稀薄大气的抽样占比/气压/成分/常见天体、`-rich` 标签不代表主成分、大气对天空颜色与生物的影响；修正 Tenuous atmosphere 与 Landable 两行。
- `wiki/index.md` — 更新 celestial-bodies 摘要。
- `wiki/ship-operations.md` — 行星登陆节链接可着陆条件。
- `wiki/exploration.md` — 相关页面链接行星大气节。

**数据**: Spansh `bodies/search` 2026-11-26 抽样（9,500 可着陆 + 9,500 不可着陆）；可着陆带大气 825 个（8.7%），气压 0.001–0.0987 atm；类型以 HMC 375 / Rocky 330 / Icy 112 / Rocky Ice 8 为主；Thin CO2 37.3%、SO2 27.9%、NH3 15.2%。示例成分来自 EDSM Sol（Earth/Venus/Titan）。大气颜色参考 Élite Dangereuse。占比只代表抽样，不是全银河生成率。

## [2026-11-26] multi-limpet-details | 补全多用途无人机控制器功能与属性

**操作类型**: 机制补全

**修改文件**:
- `wiki/modules-optional.md` — Multi Limpet Controller 节新增“功能矩阵”（Mining/Operations/Rescue/Xeno/Universal 各自支持功能与在飞上限）、“工作机制”（射击组选功能、单架单功能、所有功能共享在飞上限、启动 6 s、不可工程改造）、“选型建议”（T11 Mk II、Universal、Operations、Xeno、纯采矿）；补表注（EDSY 2026-10-21、Mk II 仅 T11）。
- `wiki/modules-optional.md` — “机制补充”的 Limpet Controller 条目同步“每次发射前选功能、共享在飞上限”。
- `wiki/abbreviations.md` — Anaconda 条目补 Ana/Anna/Ann 别名。

**备注**: 多用途控制器在普通舾装以 credits 出售，不需要 Tech Broker 解锁；表中 `—` 表示该列不适用于该功能或数据未提供。

## [2026-11-24] crew-and-fighters | 补全组队、共乘、NPC 船员与舰载机

**操作类型**: 机制补全与数据修正

**修改文件**:
- `wiki/ship-operations.md` — 扩写“组队、共乘与舰载机”：Team 赏金全额/战斗债券分摊/5% 贸易分红与 Nav-Lock；Multicrew 座位上限、远程投影与肉身登船、三职位、额外 PIP、双 SLF；NPC Crew 雇佣费/抽成表、训练曲线、inactive 抽成、母船被毁保险；Vessel Hangar 容量、80 秒补充、1,030 Cr 补充、30 km 限制、6 种 SLF、指令表；Nomad SLV。
- `wiki/modules-optional.md` — 修正 Vessel Hangar 表：区分机库位与总补充次数（C6 16、C7 30），补充 80 秒/1,030 Cr/Guardian 战斗机说明。
- `wiki/guardian-technology.md` — 修正“Guardian Fighter Hangar 仅大型舰”说法：Guardian 战斗机使用普通 Vessel Hangar。
- `wiki/abbreviations.md` — 更新 SLF 定义，新增 Team/Multicrew/NPC Crew/Vessel Hangar 术语。
- `wiki/ships.md` — 注明“战斗舱”列含义并链接机制页。
- `wiki/index.md` — 更新 ship-operations 摘要。

**备注**: 共乘上限按 Odyssey Update 8 后“船主 + 3 Crew（共 4 人）”；Krait Mk II 仍为 3 座。NPC 抽成为直接雇佣 2%/4%/6%/9%/12%，从 Harmless 培养每级 +1%（Elite 10%），直接雇 Expert 练到 Elite 为 15%。旧页“NPC 母船被毁永久死亡”已按 2026 版 Steam 指南与 2020 保险救援更新修正。

## [2026-11-24] hull-integrity | 补充船体与完整度说明

**操作类型**: 机制补充与术语澄清

**修改文件**:
- `wiki/ship-operations.md` — 新增“船体、完整度与维修”：区分 Ship Integrity（船体结构完整度）、Hull Strength（船体耐久度）与 Module Integrity（模块完整度）；补充护盾/装甲硬度/穿透评级、伤害来源及站点、Repair Limpet、AFMU、Reboot/Repair、Hull Seals 的维修范围。
- `wiki/abbreviations.md` — 新增“船体与防御（补充）”术语表。
- `wiki/modules-core.md` — Bulkheads 表后注明船体耐久不含 HRP/工程，并链接新章节。
- `wiki/ships.md` — 属性表注脚说明“装甲”列是 Hull Strength，不是 Ship Integrity。
- `wiki/index.md` — 更新 ship-operations 摘要。

**备注**: 船体结构完整度 0% 时船体耐久上限降至 70% 的说法来自 Steam 新手图文指南（2026 版）与社区测试，未在游戏内 UI 直接标出；普通 Repair All 不修复该值，需在站点 Advanced Maintenance 单独处理。

## [2026-11-22] guide-links | 攻略列表链接与内容入库

**操作类型**: 外部链接与社区攻略入库

**修改文件**:
- `wiki/guide-links.md` — 新建：收录《攻略列表》5 项公开链接及入库状态；整理 YN Steam 图文、YN Bilibili 14 集旧视频目录、稀有商品刷功勋路线、模组简称来源。
- `wiki/powerplay.md` — 新增“5. 功勋获取：稀有商品长途贸易（社区方法）”：Ngurii/Soontill Relics 买货、200 ly 外 Acquisition 星系卖货、−35% Reinforcement 惩罚、收益参考与飞船配置。
- `wiki/rare-commodities.md` — 新增“稀有商品与 Powerplay 功勋”小节，标注 Soontill Relics 货源与航母限制。
- `wiki/abbreviations.md` — 补充模组/武器简写来源（Bilibili 专栏，2025-07-17）。
- `wiki/new-player-guide.md` — 新增“教程与资料”表，并在相关页面加入 [[guide-links]]。
- `wiki/index.md` — 新增“链接与索引”章节；更新 powerplay/new-player-guide/rare-commodities/abbreviations 摘要。
- `raw/community-posts/` — 归档两篇 Bilibili 专栏正文（稀有商品刷功勋、模组简称）与 YN 视频系列目录。

**备注**: Bilibili 专栏正文经 opus API 提取，视频目录经 series API 核对（14 条，含时长/发布日期）。原文时效性与“可能失效”提示已保留。脚本校验：新增/修改页面的 wiki 链接、表格列数与 frontmatter 格式均通过。

## [2026-11-22] materials-audit | 补全材料页缺失信息

**操作类型**: wiki 内容审计与补全（飞船材料 + Odyssey 材料）

**修改文件**:
- `wiki/materials.md` — 新增日期与 4.4.2.1 口径；补 G1–G5 等级分布/存储上限表；新增 Guardian/Thargoid 材料专节（来源、Tech Broker 与合成区分、3312 年 Titan/Maelstrom 绝版清单）；补 18 条来源与 2 条用途（Sensor Fragment → Palin/Sedesi；Hardened Surface Fragments → Anti-Guardian Zone Resistance）；明确与 Odyssey 材料隔离。
- `wiki/odyssey-materials.md` — 消耗品表新增价格（E-Breach 仅无政府 Pioneer Supplies）；Impact Site 补 Threat 1–3 内容；新增按经济类型找数据速查；修正“非法下载”表述为端口权限/任务标记；标注“—”价格为 Fandom 未记录。
- `wiki/index.md` — 更新两页摘要。

**备注**: 审计确认 146 种飞船材料与 200 种 Odyssey 材料数量、分类无缺漏；Fandom 原缺的 18 条材料来源已按物品页正文补全并标 †；10 条无已知用途的材料保留“—”。脚本校验：`materials.md` 8 张表、`odyssey-materials.md` 24 张表列数一致，wiki 链接均存在。

## [2026-11-22] terminology | 明确“腿子/步战材料”口径

**操作类型**: 术语与交叉链接修正

**修改文件**:
- `wiki/abbreviations.md` — 新增“腿子”与“步战材料 / 奥德赛材料”两条：腿子 = Odyssey 步行战斗；奥德赛材料 = 套装/手持武器工程材料，不用于飞船。
- `wiki/odyssey-materials.md` — 概述标明“步战材料 / 腿子材料”，新增术语澄清框，并与飞船材料 [[materials]] 明确区分。
- `wiki/odyssey.md` — 简介补充“腿子”说法；相关页面新增 [[odyssey-materials]]。
- `wiki/index.md` — 更新 [[odyssey]] 与 [[odyssey-materials]] 摘要。

**备注**: 按用户口径：腿子 = 步战；奥德赛材料 = 步战的材料。材料页原有分类与数量不变（200 种 + 6 消耗品）。

## [2026-11-22] version-history | 新增版本与更新历史页

**操作类型**: wiki 内容补充（版本史 / 更新记录）

**修改文件**:
- `wiki/version-history.md` — 新建：Live 4.0 / Legacy 3.8 / Horizons / Odyssey 分支差异；2014–2021、2022–2024、2024–2026 三段更新时间线；2024–2026 新船与载具表（13 项）；当前版本 4.4.2.1（2026-10-23）、2026-12 Law & Disorder 预告；ARX 抢先、主机版与回坑常见问题。
- `wiki/index.md` — 新增 [[version-history]] 条目并更新日期。

**备注**: 版本号与日期以 Frontier 官方更新说明为主，Fandom `Content update history` 与 SteamDB 交叉核对（2026-11-22 抓取）。Fandom 的 Ascendancy（2024-10-22）与 Trailblazers（2025-02-27）各比官方早一天，本页按官方 2024-10-31 / 2025-02-26。脚本校验：5 张表列数一致、14 个 wiki 链接均存在、无重复行。Rhino 新增商品按官方 4.4.1.0 列表为 13 种。

## [2026-11-21] alien-sites | 新增外星遗迹与站点页

**操作类型**: wiki 内容补充（Thargoid / Guardian 站点导航）

**修改文件**:
- `wiki/alien-sites.md` — 新建：站点速查与找点方法；Thargoid Surface Site（10 处坐标、Device 三件套、Scavenger、数据/材料）、Barnacle 与 Matrix（Pleiades/Witch Head/California/Coalsack 集群）、45 处休眠 Spire（10 处坐标）、8 艘 Titan 墓地与掉落、HIP 22460（Proteus Wave 与 3311 清除）；Guardian Ancient Ruins（Alpha/Beta/Gamma、101 条数据、Ram Tah 1.11 亿）、小型结构（17 处模块蓝图 + 5 处武器站点）、Guardian Beacon→大型结构 30 组中的 10 组（Vessel 蓝图）、Sentinel 战法与两条推荐路线。
- `wiki/index.md` — 新增 [[alien-sites]] 条目。

**备注**: 站点状态按 3312 年口径：Titan 全毁、Spire 全部休眠、Maelstrom 腐蚀云散去、HIP 22460 于 3311-01-16 被 AXI/XSF 清除。位置表来自 Fandom `Thargoid Surface Site`、`Thargoid Barnacle`、`Thargoid Spire`、`Thargoid Titan`、`Guardian Structure`、`Guardian Beacon`、`Ancient Ruins`、`HIP 22460`（2026-11-20 抓取）；武器蓝图站点为社区整理并已在页内标注。脚本校验：9 个 wiki 链接均存在、全部表格列数一致、速查 8 行、Surface Site 10 行、Barnacle 10 行、Spire 10 行、Titan 8 行、Ancient Ruins 8 行、模块蓝图 17 行、Beacon 10 行。

## [2026-11-20] mining | 扩充采矿矿物表与地表采矿

**操作类型**: wiki 内容补充（采矿 / 商品数据）

**修改文件**:
- `wiki/mining.md` — 新增“矿床类型与工具”表（表面/次表层/深层核心/地表热点及对应装备）；补充次表层采矿流程；新增 Rhino 地表热点采矿流程与钻机数据（12 台钻机、6 台并行、单台 12 单位、Rhino 72 t 货舱、热点约 2 周刷新）；新增 30 种环带矿物表（热点、Rocky/Metal Rich/Metallic/Icy 的核心与激光/磨料/次表层分布、银河均价）与 34 种地表热点矿物表（HMC/MR/Rocky/岩冰/Icy、银河均价、社区均价/最高卖价）；补充价格观察与来源。
- `wiki/index.md` — 更新 [[mining]] 摘要。

**备注**: 环带表与地表表来自 Fandom `Miner`（2026-11-20 抓取）；地表表原始来源为 Frontier 论坛 `Rhino Surface Hotspot list`（Connor11223，2026-09-04）。价格列中“银河均价”取自 `raw/commodities/_index.json`，地表“均价/最高”为社区成交统计，二者不可直接比较。脚本校验：环带 30 行、地表 34 行、无重复、无表格列数错误、价格与商品库一致、12 种环带商品带热点。

## [2026-11-20] alien-species | 新增外星生物全物种表

**操作类型**: wiki 内容补充（外星生物 / 图鉴）

**修改文件**:
- `wiki/alien-species.md` — 新建：智慧物种（人类/Thargoid/守护者/Constructs/Mudlark/未知痕迹）；Thargoid 社会阶层、4 级 12 变体舰船（Scout/Hunter/Interceptor/Titan）、4 种无人机（Banshee/Revenant/Scavenger/Thargon）、Barnacle/Matrix/Spire/Surface Site/Egg/Heart；Guardian Constructs 与 Sentinel；行星可采样 22 属 121 种全表（基础价值/首录×5/CCR/环境）；太空软体动物 11 属 38 型；荚/树/水晶 20 属 70 型；能量异常 6 类 53 型；稀有、特有与已灭绝物种。
- `wiki/index.md` — 新增 [[alien-species]] 条目，并给 [[exobiology]] 摘要补全物种表链接。
- `wiki/exobiology.md` — 补全物种表链接；修正 Recepta Conditivus、Tussock Virgam 的首录值（70,568,500 → 71,568,500，按基础值×5）。
- `wiki/anti-xeno.md`、`wiki/lore.md`、`wiki/guardian-technology.md` — 补 [[alien-species]] 互链。

**备注**: 物种数据来自 Fandom `Species` 与 `Exobiology Sample Values and Details`（2026-06-21 修订，2026-11-20 抓取）。可采样物种按脚本校验为 22 属 121 种、无重复、全部首录值 = 基础值×5；太空生物变体按各属页面列出的型名计数，Ice Crystal/Silicate Crystal 按实际列表 7/8 型（Fandom 正文误写 6 型）。

## [2026-11-19] lore-page | 新增世界观与历史页

**操作类型**: wiki 内容补充（背景设定）

**修改文件**:
- `wiki/lore.md` — 新建：Elite 系列前传；守护者社会、Monolith Network、Constructs、守护者-Thargoid 战争与自我灭绝；Thargoid 生物学、Barnacles/Meta-Alloys、Oresrians vs Klaxians；三大超级大国与当代领袖；第一次 Thargoid 战争与 INRA/mycoid；The Club 与 Project Dynasty/*Zurara*；第二次 Thargoid 战争全史（3303–3310，含 Proteus Wave 与 8 艘 Titan）；Salvation/Azimuth 与 Project Seraph/Nemesis；Colonia 建国与 Colonia Bridge；战后重建（3311–3312）；关键人物、术语与 FTL 世代总结。
- `wiki/index.md` — 新增「背景设定（世界观与历史）」分组与 [[lore]] 条目。

**备注**: 以 `raw/game_lore.md` 为底稿，按 Fandom `Second Thargoid War`、`Thargoid Titan`、`Thargoid Maelstrom`、`Colonia`、`Salvation` 与 GalNet 3310-12 条目校对。Cocijo 采用 GalNet 日期：3310-12-17 进入熔毁、12-18 确认摧毁（旧页 `colonization.md` 的 12-17 为战役结算日，未回改）。The Club、Oresrians/Klaxians、守护者内战细节来自小说与解密日志，已在页首标注推断口径。

## [2026-11-19] community-service-sites | 补救援/反异形/开发社区站点

**操作类型**: wiki 内容补充（工具与资源 / 玩家组织）

**修改文件**:
- `wiki/tools-and-resources.md` — 新增「救援、反异形与开发社区」表：Fuel Rats、Hull Seals、AXI（含 AXI Wiki）、EDCD GitHub。
- `wiki/player-groups.md` — Fuel Rats、Hull Seals、Canonn、AXI 标题补官网链接；AXI Wiki 改为可点击链接。
- `wiki/index.md` — tools 与 player-groups 摘要补对应关键词。

**备注**: 链接于 2026-11-19 实测可访问（AXI 主站重定向至 antixenoinitiative.com）。

## [2026-11-19] common-web-pages | 补常用网页（EDSM、官方论坛、Galnet、Issue Tracker）

**操作类型**: wiki 内容补充（工具与资源）

**修改文件**:
- `wiki/tools-and-resources.md` — 「实用参考站点」改为「常用网页与参考站点」，新增 EDSM、Inara、Spansh、Frontier Forums、Elite Dangerous 官网、Galnet、Frontier Issue Tracker；EDSM 探索工具行补星系搜索/路线规划/远征直达。
- `wiki/index.md` — tools 摘要补常用网页关键词。

**备注**: EDSM 对自动请求返回 403、官方论坛返回 202（反爬/队列），浏览器访问正常；其余新增链接实测 200。

## [2026-11-19] inara-spansh-deeplinks | Inara/Spansh 补常用直达链接

**操作类型**: wiki 内容补充（工具与资源）

**修改文件**:
- `wiki/tools-and-resources.md` — Inara.cz 补工程师/材料/贸易路线/星系搜索/中队直达；Spansh 补贸易/殖民/Road to Riches/舰队航母/星系搜索直达；必备工具区的 Inara、EDMC、Spansh、Coriolis/EDSY 网址改为可点击链接。

**备注**: Spansh 直达页均已实测 200；Inara 对自动请求返回 503，但链接为其标准栏目路径。

## [2026-11-19] tools-links | 补全工具站官网与 GitHub 链接

**操作类型**: wiki 内容补充（工具与资源）

**修改文件**:
- `wiki/tools-and-resources.md` — 探索、语音、工程、HUD、轻型、BGS、殖民与参考站点各表补全官网/GitHub/论坛发布帖链接；Coriolis 改为 `https://coriolis.io`（旧 `coriolis.edcd.io` 域名已失效）；Elite Observatory 补 BioInsights 插件页；EDEngineer 标注已归档；BGS-Tally 标注 EDMC 插件；SCCN / Operation Ida 改为官网链接，PTN 补官网、FCOC 补 r/FCOC；新增 EDCodex、EDAstro、Canonn Research 三个参考站。
- `wiki/index.md` — tools 摘要注明条目附官网/GitHub 链接。

**备注**: 链接于 2026-11-19 核实。Remlok 站点证书异常，保留 Fandom 使用的 http 链接；EliteBGS 偶发 500，链接仍为官网。

## [2026-11-19] coordinate-only-material-farming | 材料农场改为坐标导航

**操作类型**: wiki 更正（工程 / 材料获取）

**修改文件**:
- `wiki/engineering.md` — 「飞船材料最佳获取点」顶部明确 **Biological Signals 是旧版本机制**，地表材料点全部按坐标直飞；Jameson 坠机点去掉 DSS 定位步骤与 DSS 装备，改为直接飞坐标 -54.38, -50.36；Brain Trees 段落与流程强调现版本只能按坐标，旧 bio 信号不再显示；旧果子园把 bio 1/4 标为历史资料；Crashed Anaconda 表补 Koli Discii ~28.56/7.16、Orrere ~43.81/-173.97、HIP 16613 ~-11.02/-95.69（Live 4.0）坐标，流程改为按坐标飞。
- `wiki/exobiology.md` — 采样流程后补充：材料农场点位不走 DSS 生物信号，现版本按坐标，见工程页。
- `wiki/materials-trading.md`、`wiki/signal-sources.md`、`wiki/materials.md`、`wiki/index.md` — 同步“按坐标直飞、Biological Signals 为旧版”的说明。

**备注**: 依据用户 2026-11-19 口径。Crashed Anaconda 坐标分别来自 Frontier 论坛 / EDUtilities（Koli Discii）、Fandom Shipwreck（Orrere）与 Canonn Codex（HIP 16613 Live 4.0）；均为社区常用值，可能有轻微偏差。

## [2026-11-19] jameson-anaconda-keep-dss | 保留 Jameson 与坠毁 Anaconda 的 DSS 旧步骤

**操作类型**: wiki 更正（工程 / 材料获取）

**修改文件**:
- `wiki/engineering.md` — 顶部说明改为仅 Brain Trees / 水晶碎片等原始材料点按坐标直飞；Jameson 坠机点恢复 DSS 扫描定位与 DSS 装备要求，坐标改为直飞备选；坠毁 Anaconda 恢复 DSS "Crashed Ship" 信号流程，表中坐标保留为备选。
- `wiki/materials.md` — 同步区分：原始材料点按坐标，Jameson 与坠毁 Anaconda 用 DSS 旧步骤。

**备注**: 用户 2026-11-19 口径：Biological Signals 只对 Brain Trees 等旧版生物信号点位失效；Jameson 与坠毁 Anaconda 仍按旧步骤。

## [2026-11-17] community-material-farming-spots | 补社区材料农场与 Jameson 坠机点

**操作类型**: wiki 内容补充（工程 / 材料获取）

**修改文件**:
- `wiki/engineering.md` — 「飞船材料最佳获取点」顶部新增三条循环。编码段补 **Jameson 坠机点**：HIP 12099 1 B、初代《Elite》主角背景、9 个扫描点产出表、SRV 扫描与刷新流程。原始段根据用户提供的 `raw.jpg` 改为 Brain Trees 坐标农场：8 个点位，位于 Synuefe、HR 3230、35 G. Carinae，含 patch 坐标、方位角和图示产量；明确旧果子园水晶碎片是另一条历史路线，不再混称为新点。补 Flak + Collector 无人机流程与 HGE 主菜单刷新说明。
- `wiki/materials-trading.md` — Raw 高效刷法补果子园。
- `wiki/signal-sources.md` — 材料路线交叉引用补果子园水晶碎片。
- `wiki/materials.md` — 概述补社区刷取点与坐标的指向。
- `wiki/index.md` — 工程摘要补社区刷取点关键词。

**备注**: Brain Trees 坐标与 patch 路线直接据用户提供的 `中队材料/关键词图片/raw.jpg` 转录；方位依图片中的 procedure 指示。旧果子园坐标另据巴哈姆特 2024 指南及 edmining.com / Fandom Crystalline Shard 页。Jameson 坐标为社区常用 -54.3803, -50.3575；9 个扫描点为 2024 年 18.08 更新后资料。社区路线与产量不是官方数据，patch 实际产量可能因游戏状态而异。

## [2026-11-17] multi-limpet-no-engineering | 修正无人机控制器可魔改范围

**操作类型**: wiki 更正（工程 / 可选内部模块）

**修改文件**:
- `wiki/engineering.md` — 「其他 Optional 内部模块」表的无人机控制器一行：从笼统写 Lightweight 改为**仅 Collector / Prospector / Fuel Transfer / Hatch Breaker 四类基础控制器**可改；Repair / Decontamination / Recon / Research / Multi（含 Universal、Mk II Mining）不能魔改。
- `wiki/engineering-blueprints.md` — 通用模块蓝图段新增「不适用」说明：多用途控制器与 Repair/Decon/Recon/Research 没有工程改造选项，Lightweight/Reinforced/Shielded 只适用于四种基础控制器。
- `wiki/modules-optional.md` — Multi Limpet Controller 小节与「机制补充」的 Limpet Controller 条目同步该限制。
- `wiki/index.md` — 工程摘要标注“仅四类基础控制器可改”。

**备注**: 用户更正“通用/多用途无人机控制器不能魔改”。核对 Fandom：Repair、Decontamination、Recon、Research 页的 Engineering 均为 No；Collector、Fuel Transfer 页为 Yes（并列出 Lightweight/Reinforced/Shielded），EDSY `misc_lw` 的 appliedTo 也只含 Collection / Fuel Transfer / Hatch Breaker / Prospecting 四类。多用途控制器（Mining/Operations/Rescue/Xeno/Universal/Mk II Mining）为固定配置、无工程选项。

## [2026-11-17] plasma-slug-fuel-consumption | 补 Plasma Slug（油弹）耗油量

**操作类型**: wiki 内容补充（工程 / 武器实验效果）

**修改文件**:
- `wiki/engineering-experimental.md` — Plasma Slug 两条表项补每发 **0.022 t**、约 **45 发/吨**；新增「Plasma Slug（油弹）油耗」小节：装填时按弹数扣油（5 发 PA 弹匣约 0.11 t）、与跳跃/SCO 共用主油箱、油勺免费补弹、高级弹药重置条件，并附 7 种适用武器（1D/2B Railgun、Imperial Hammer、2C/3B/4A PA、3B APA）的每吨燃料伤害表。
- `wiki/engineering.md` — 武器改造推荐表下补 Plasma Slug 油耗说明。
- `wiki/modules-weapons.md` — 精准与能量段补 Plasma Slug 机制与油耗。
- `wiki/abbreviations.md` — 武器缩写新增「油弹 = Plasma Slug」。
- `wiki/index.md` — 实验效果摘要补油耗要点。

**备注**: 油耗数据来自 Fandom ED Wiki **Plasma Slug** 页（2026-11-17 抓取）：0.022 t/发、45 发/吨；工具站 Plasma Slug Calculator 同样按 0.022 t/发、0.11 t/满 5 发弹匣计算。每吨伤害为对无抗性船体的理论值，已含 -10% 伤害惩罚；版本更新后以游戏内为准。

## [2026-11-17] celestial-bodies-glossary | 新建天体类型与探索词汇页

**操作类型**: wiki 内容补充（探索 / 词汇表）

**修改文件**:
- `wiki/celestial-bodies.md` — 新建。光谱标识读法（G2 V）、恒星类别与占全部恒星比例（主序 77%、褐矮星 15%、中子星 4%、原恒星 2.4%、黑洞 0.41%、白矮星 0.36%、巨星 0.25%、碳星 0.08%、Wolf-Rayet 0.05%）；主序/巨星/原恒星/碳星/S/MS/WR/致密天体/褐矮星逐类表（可舀燃料、亚型占比）；类地行星与气巨全类型稀有度；行星特征（矮行星归类、潮汐锁定、稀薄大气、地球化候选、BEZ）；星带/行星环/拉格朗日点/非序列天体；稀有打卡（GGG、氦气巨、水巨、带环恒星、Sgr A*）与 NSP 分类。
- `wiki/exploration.md` — 顶部导航与扫描价值表补 `[[celestial-bodies]]` 交叉引用，明确本页只列收益、类型词汇另见新页。
- `wiki/abbreviations.md` — 天体与探索缩写新增 NS/WD/BH/NSP/TC，并指向 `[[celestial-bodies]]`。
- `wiki/signal-sources.md` — 关联页补 `[[celestial-bodies]]`（NSP/拉格朗日云）。
- `wiki/index.md` — 新增 `[[celestial-bodies]]` 摘要行。

**备注**: 稀有度百分比为 Fandom Stars/Planets 社区样本统计（2026-11-17 抓取），不是官方生成率；NSP 分类来自 Fandom NSP 页，生成范围 10–1,000 ly。矮行星不是独立扫描类别，Sol 实测 Pluto=Rocky body、Eris/Haumea/Makemake=Icy body、Orcus/Salacia/Quaoar=Rocky Ice world。

## [2026-11-16] lynx-free-starter-hauler | 货船推荐补 Lynx 0 Cr 预构舰

**操作类型**: wiki 内容补充（飞船 / 贸易）

**修改文件**:
- `wiki/ships.md` — 货船升级路径表置顶新增 Lynx Highliner（0 Cr Standard 预构舰，最大 142T）；贸易船表同步；概览路线与 2024-2026 新船点评补 0 ARX 免费预构舰说明，并加脚注区分预构舰价与船厂船体价（~69.3M Cr）。
- `wiki/trade-optimization.md` — 运输船选择与贸易船升级路径把 Lynx 作为 0 Cr 起步选项，T6 改为“首艘专属货船”。
- `wiki/index.md` — 摘要同步为 Lynx→T6→T7→T8→T9→PC2。

**备注**: Lynx Standard 预构舰在官方 Pre-Built Ships 商店为 0 ARX（需 Odyssey，Legacy 不可用），领取后船坞免费部署；只有一份，毁后本体可免费重新部署，后加模块按正常 rebuy 取回。最大 142T 需把可更换客舱换成货架（3 个固定客舱位保留）；中型停机坪，不能进只收小船的哨站。

## [2026-11-16] powerplay-module-unlock-matrix | 补 12 势力 × 12 模块解锁等级表

**操作类型**: wiki 内容补充（Powerplay）

**修改文件**:
- `wiki/powerplay.md` — 「势力专属模块」改为「势力模块解锁顺序」，新增 12 势力 × 12 等级矩阵：行 = 势力，列 = Rank 34/39/44/50/57/63/70/76/83/88/91/97，单元格 = 该级新解锁模块；附模块缩写对照（PS/PFC/PD/IH/APA/Ret/CC/EC/Cyto/CM/PHM/ML）与各级累计功勋。
- `wiki/engineering.md` — Prismatic 护盾“获取”栏不再写具体势力与等级，只保留 PP 2.0 购买权规则并指向模块表。
- `wiki/modules-weapons.md` — 「势力与专属变体」开头加一句指向模块表，武器条目只讲性能。
- `wiki/modules.md` — 数据口径里补一句：势力模块的解锁等级见模块表。
- `wiki/index.md` — 摘要补“12 势力 × 12 模块等级表”。

**备注**: 矩阵依据 INARA Powerplay 2.0 指南（2024-12）与 Fandom Powerplay「Power Module Unlock Matrix」，两份数据逐格一致；Rank 34 首个模块即各势力 PP 1.0 招牌模块（Kaine 的 Concord Cannon 为 2.0 新增）。按用户要求，等级信息不再写进装备主描述。

## [2026-11-16] ggg-abbreviation | 补 GGG = Green Gas Giant

**操作类型**: wiki 内容补充（缩写 / 探索）

**修改文件**:
- `wiki/abbreviations.md` — 天体缩写表新增 `GGG = Green Gas Giant`（绿色气态巨行星），注明是稀有着色变体、不是独立天体类别，与 `GG = Gas Giant` 区分。
- `wiki/exploration.md` — 收益表下补一条 GGG 说明：扫描收益按对应气巨等级计算，绿色本身不额外加成。

**备注**: 中文社区说 GGG 一般指 Green Gas Giant，而非泛指气巨。

## [2026-11-16] prismatic-unlock-fix | 修正 Prismatic 获取条件的 PP 1.0 旧描述

**操作类型**: wiki 内容修正（护盾 / Powerplay）

**修改文件**:
- `wiki/engineering.md` — 护盾类型对比表中 Prismatic 的“获取”栏原为“PowerPlay—pledge Aisling Duval 4周+ Rank 3”，改成 PP 2.0 口径：宣誓任一势力后按 Rank 解锁**购买权**，Aisling Duval 最早，**Rank 34** 即可买；并注明不再有 PP 1.0 的“宣誓满 4 周”门槛。

**备注**: “宣誓满 4 周 + Rank 3”是 PP 1.0 的模块解锁规则。PP 2.0 取消了 4 周等待，12 个模块统一按忠诚等级 34–97 逐个解锁，所有势力最终都能拿到全部模块，只是顺序不同。

## [2026-11-16] powerplay-public-vs-pledge | 区分领地公共效果与宣誓福利

**操作类型**: wiki 内容修正（Powerplay）

**修改文件**:
- `wiki/powerplay.md` — 十二势力详解前新增“两类加成”说明：`福利摘要` = **宣誓福利**（需宣誓、按 Rank 解锁、叛变失效），`领地公共效果` = **无需宣誓**、任何人在该势力控制的星系里都享受，两者可叠加（ALD 兑赏金最高 +140%）。
- 各势力表新增 `领地公共效果（无需宣誓）` 行：**ALD / Grom** 兑赏金 +20%（Exploited）／+40%（Fortified / Stronghold）；**LYR** 飞船与模块 −15%（原“公开折扣”行并入）；**Delaine** 黑市强制开放；**Aisling** 领地内 Imperial Slaves 与 Narcotics 违禁；**Antal** 关闭黑市。**Archer** 的“武器 −10%／−20%”经队员实测确认不生效，已标注为 PP1.0 Hudson 旧数据残留。
- `wiki/powerplay.md` — 势力速选表 ALD、LYR 两行改写，区分“宣誓才有的 +100%”与“不用宣誓就有的领地折扣/赏金加成”。

**备注**: 公共效果来源为 INTRA 赏金说明、Fandom 折扣表与 4.0.19.01 更新说明。Patreus、Archer 的兑赏金加成是否含公共部分尚无定论，未写入。

## [2026-11-16] powerplay-minor-faction-rep | 补势力的小派系声望加成

**操作类型**: wiki 内容修正（Powerplay）

**修改文件**:
- `wiki/powerplay.md` — Aisling Duval、Felicia Winters、Edmund Mahon 补上 **+100% 小派系声望**，Nakato Kaine、Pranav Antal 补上 **+150%**；「通用福利」下新增说明，写明该加成只在势力领地内加速与小派系（Minor Faction）的声望获取，不影响影响力与信用收益。
- `wiki/powerplay.md` — 一并提交此前未提交的“公开/宣誓福利口径”改写：`核心福利` → `福利摘要（公开或宣誓、等级与条件待核实）`，LYR 折扣改为「公开折扣（社区资料）」。

**备注**: 声望加成数值依据 INARA Powerplay 2.0 指南与 Fandom Powerplay 页面，取 Rank 100 上限；只有这 5 个势力带此加成。

## [2026-11-16] operation-combat-tips | 补 TT 首领与 TP 集火目标

**操作类型**: wiki 内容补充（Operations 实战技巧）

**修改文件**:
- `wiki/operations.md` — **TT**：将军座舰为 **Type-10 Defender**，盾极厚，建议带 1 艘鱼雷舰用 **Reverberating Cascade** 破盾鱼雷直击盾发生器，至少 6 发命中才能把盾打崩。**TP**：队里大型舰（玩家）多时优先集火 **Corsair**，它带 PA，绝对伤害对大船威胁最大。

**备注**: 两条均来自队员实战经验，非官方数值；具体波次构成随实例随机，6 发为下限估计。

## [2026-11-16] firestorm-rescue-field-flow | 按实战修正 FR 流程

**操作类型**: wiki 内容修正（Operations / Firestorm Rescue）

**修改文件**:
- `wiki/operations.md` — Firestorm Rescue 流程改为队员实战顺序：**导弹轰 door clamp 开门 → 进站用 Recon Limpet 骇 incinerator（需在 Contacts 面板选子目标，每次进出骇 4 个）→ 载客送往救援巨舰**，之后循环第 2、3 步；温度管理补充 jammer 与焚化炉可交替；装备改为客舱 + 导弹 + Recon Limpet 三件套，注明 4 艘 Lynx 的常见配置，以及 Lynx 装 Thermal Vent Beam 对站体开火排自身热的技巧。

**备注**: 与 PTN 指南“别管焚化炉、骇入太慢”的说法不同，实战队伍每次进出都会骇 4 个焚化炉。Recon Limpet 的用途是焚化炉而非开门，开门以导弹为主。Thermal Vent 属玩家实测技巧，非官方说明。

## [2026-11-16] operations-stage-breakdowns | 补全八种行动的逐阶段流程

**操作类型**: wiki 内容补充（Operations）

**修改文件**:
- `wiki/operations.md` — 将「各行动装备要求」扩为「各行动流程与装备」，为 8 种行动（Biohazard Takedown、Firestorm Rescue、Found Adrift、Rapid Response、Reclamation Point、Tactical Takedown、Terminal Prosecution、Under Siege）各加编号流程：抵达与停靠、进入/开门、阶段目标、计时或热量压力、撤离/首领战。补充具体机制：Biohazard 扫描研究员获 3 级权限；Firestorm 用 Recon Limpet 黑门或打 clamp、摧毁 environmental jammer 降温；Found Adrift 必须由 Maverick 切割且 classified material 为可掉落物理物品；Rapid Response 25 分钟、Easy 约 1,218 人 / Hard 约 2,460 人；Reclamation Point 15 分钟一层；Tactical Takedown 守下载、重启 circuit breaker、刺杀将军；Under Siege 反舰炮塔、dropship 与 capital ship heat relay。
- `wiki/operations.md` — 八种行动表新增“缩写”与 Merc Coin 上限（Easy/Hard）两列，缩写为 **BT/FR/FA/RR/RP/TT/TP/US**；页首与来源补充 PTN Operations Guide、2026-05-26 开发者日志。
- `wiki/index.md` — operations 摘要改为“逐阶段流程与装备要求”。

**备注**: Operations 仍在 Networking & Balancing Beta，阶段名称、目标数量、计时与奖励会随版本调整；页面已注明以游戏内目标面板为准。Biohazard 的“每阶段 4 名研究员”、Rapid Response 人数等来自社区实测，未写入官方固定值。

## [2026-11-16] repair-limpet-capacity | 补充维修无人机容量与级别的说明

**操作类型**: wiki 内容补充（模块数值解释）

**修改文件**:
- `wiki/modules-optional.md` — Repair Limpet Controller 表后加注：**维修容量为单架无人机一次投放可修复的船体总量**，只随级别（尺寸）提高（1/3/5/7 级 = 60/180/310/450）；同级内 E→A 维修量相同，评级只影响活动范围、质量与功耗（D 最轻、功耗最低）；级别还决定同时活动无人机数与可携带数量。
- `wiki/missions.md` — 救援支持工具中的 Repair Limpet 补充容量与级别关系。
- `wiki/anti-xeno.md` — AX 护盾衰减期的维修条目补充 1/3/5/7 级维修量。

**数据核对**: `raw/module/irlc.json` 的 `lmprepcap` 字段——同尺寸 5 个评级均为同一值（1 级 60、3 级 180、5 级 310、7 级 450），评级间仅 `lpactrng`/`mass`/`pwrdraw` 不同，确认“级别决定维修量、评级不影响”。

## [2026-11-15] on-foot-mission-categories | 补全地面任务类别

**操作类型**: wiki 内容补充（任务系统）

**修改文件**:
- `wiki/missions.md` — 「地面任务（Odyssey）」由简短要点扩为完整分类表：递送、采购交付、回收、支援/重启供电、盗窃、抢劫、隐蔽盗窃/抢劫、入侵与数据窃取、刺杀、突袭/清剿、破坏、防守、定居点争夺战；新增接取与报酬、潜行与合法性两节（Concourse 终端/面对面发布者、影响力 3-4 点、警报终端、权限 0-3、链式克隆、Terra Velasquez 解锁）；「任务类型」表后加注区分飞船/SRV 任务与步行任务；「地面行动」改名为「地面行动（飞船/SRV）」。
- `wiki/odyssey.md` — 相关页面中 missions 的描述同步为地面任务类别清单。
- `wiki/index.md` — missions 摘要补入地面任务类别。

**备注**: 游戏内合同标题与分类会随派系状态和版本变化，表中按“要做什么”归类，未声称固定官方分类；隐蔽盗窃/抢劫的警报判定、Heist 开容器约 3 分钟、盗窃储物柜密码等细节依据社区任务指南与 Frontier Odyssey 说明。

## [2026-11-15] cargo-ship-progression-order | 货船说明改为 T6→PC2 升级顺序

**操作类型**: wiki 内容整理（排序口径）

**修改文件**:
- `wiki/ships.md` — 原「殖民运输船」改为「货船与殖民运输船」，表头改为 T6→T7→T8→T9→Anaconda→里海→PC2 的价格递增顺序并补价格列；「贸易船」表同步按价格排序、货舱取最大值、跳跃列改标注为出厂满载（最大货舱）；概述路线补入 T7。
- `wiki/trade-optimization.md` — 「运输船选择」按价格从低到高重写为升级顺序（T6→T7→T8→T9→Anaconda→里海→PC2），Cutter 降为脚注；贸易船升级路径同步补入 T7 与价格。
- `wiki/index.md` — ships 摘要改为 T6→T7→T8→T9→PC2 的升级路径表述。

**备注**: 价格与货舱取 EDSY 2026-10-21 出厂数据（T6 1.0M/178T、T7 17M/502T、T8 38M/406T、T9 77M/790T、Anaconda 147M/470T、里海 195M/434T、PC2 301M/1,238T、Cutter 209M/794T）。Cutter 虽比 PC2 便宜，但需公爵且运输定位已被取代，故列在末尾作反例而非升级步骤。

## [2026-11-15] cargo-ship-meta | 更新货船推荐：T9 过渡、PC2 终局、长途 Anaconda/里海

**操作类型**: wiki 内容更新（船舰推荐口径）

**数据来源**: EDSY 2026-10-21 船体数据（货舱/满载跳跃）；用户口径（2026-11-15）：T9 现为廉价过渡、PC2 为终局、长途推荐 Anaconda 与 Caspian Explorer（里海）、Cutter 不再作为运输目标。

**修改文件**:
- `wiki/ships.md` — 殖民运输船与贸易船表改为按定位：PC2 终局、T9 廉价过渡、Anaconda/里海 长途、T8 中型、Cutter 标注不推荐；运输配置建议与升级路径同步；其他舰船点评补充 T9/Cutter；新船表更新 PC2 与 Caspian 描述。
- `wiki/trade-optimization.md` — 运输船选择、配置原则、贸易船升级路径、卡特税示例同步；注明 PC2 大货舱更易触发大宗交易惩罚。
- `wiki/index.md` — 更新 ships / trade-optimization 摘要。

**备注**: 货舱数字沿用本页 EDSY 口径（T9 约 740-790T、Cutter 约 712-794T、Anaconda 470T、里海 434T、PC2 1,238T）；满载跳跃改用出厂值，避免继续引用无法核实的“改造后”数字。Cutter 仍可作武装多用途，但不必为运输专门肝公爵。

## [2026-11-15] landmark-systems | 补录银河之巅与自然地标

**操作类型**: wiki 内容补充（地标星系）

**数据来源**: Spansh / EDSM API（2026-11-15 查询）：HIP 58832 坐标 (-111.69, 5319.22, -1115.38)、Rackham's Peak 站点服务、Great Annihilator 双黑洞、Skaude AA-A h294 天体构成、Mitterand Hollow 轨道周期 0.001 d、VY Canis Majoris 半径 1,420 R☉、Betelgeuse 半径 640 R☉；距最近恒星系约 390 ly 与需航母抵达来自玩家社区报道（游研社 2025-02-02）。

**修改文件**:
- `wiki/galaxy.md` — “著名星系”新增 HIP 58832（银河之巅 / Rackham's Peak），注明距 Sol 5,436 ly、银道面上方 5,319 ly、Outpost 仅中小型停机坪、需航母；新增“自然地标”表（Mitterand Hollow、Betelgeuse、VY Canis Majoris、Collection of Wonders、Great Annihilator）；数据说明补来源。
- `wiki/exploration.md` — “日志与景点”增加地标星系入口，指向 [[galaxy]]。
- `wiki/index.md` — 更新 galaxy 摘要。

**备注**: Rackham's Peak 为 Outpost，有市场、装备店、Universal Cartographics，无船坞；大型船需停航母。银河之巅不再是“无站点”状态，但 390 ly 的跳跃空档仍使常规飞船无法直达。

## [2026-11-15] module-usage-modes | 标注模块的超巡/常规空间使用场景

**操作类型**: wiki 内容补充（使用方式）

**数据来源**: Fandom ED Wiki 的 Detailed Surface Scanner（“Can only be used in supercruise and only functions in analysis mode”）、Pulse Wave Analyser（“Can only be used in normal space”）、Frame Shift Wake Scanner、Kill Warrant Scanner；游戏内描述

**修改文件**:
- `wiki/modules-optional.md` — 概述补使用场景总览；燃料勺、FSD 拦截器、DSS 小节各补“只能在超巡中使用”；DSS 注明需分析模式并减速到低/最低超巡速度；无人机总览注明“无法在超巡中发射，必须先进入常规空间”
- `wiki/modules-utility.md` — 概述补使用场景总览；机制补充注明 PWA 只能常规空间 + 分析模式，KWS/Manifest/Xeno 扫描仪只能常规空间，Wake Scanner 常规空间与超巡均可
- `wiki/exploration.md` — DSS 步骤补“在超巡中接近并减速后发射探针”

**说明**: 之前只有燃料勺与 FSD 拦截器写了超巡限制；这次把 DSS、无人机与功能挂载扫描仪的使用场景一并标明，避免在常规空间误用。

## [2026-11-15] limpet-controller-functions | 补充无人机控制器功能总览

**操作类型**: wiki 内容补充（速查表）

**数据来源**: Fandom ED Wiki Limpet Controller 页；本页既有 `raw/module/*.json` 数值与“机制补充”条目

**修改文件**:
- `wiki/modules-optional.md` — 在 Collector 小节前新增“无人机控制器功能总览”表（Collector/Prospector/Repair/Fuel Transfer/Hatch Breaker/Decontamination/Recon/Research/Multi 的功能与典型用途）；Multi Limpet Controller 小节补功能组合说明；Repair 小节补 AX 用途（先去污再修船体）；删除“机制补充”中已被总览覆盖的重复条目

**说明**: 此前各控制器只有数值表，功能只散落在页末“机制补充”；现改为开头一张总览表，各控制器具体级别/评级数值仍在后续小节。

## [2026-11-15] fuel-scoop-merc-correction | 更正燃料勺 Merc 模块说法

**操作类型**: wiki 内容修订（数据更正）

**修改文件**:
- `wiki/engineering.md` — 注明 Scoop Rate Enhanced（`ifs_sre`）可直接用于普通燃料勺，不存在需另购的 Merc 燃料勺模块
- `wiki/engineering-blueprints.md` — 同上，蓝图适用范围更正
- `wiki/modules-optional.md` — 燃料勺小节同步更正，结论改为“普通燃料勺可不改，按需考虑 Scoop Rate Enhanced”

## [2026-11-15] powerplay-power-nicknames | 补充十二势力中文昵称

**操作类型**: wiki 内容补充（速查表）

**修改文件**:
- `wiki/powerplay.md` — “十二势力速查”的“简称”列改为“简称 / 昵称”，补入女皇、公主、阿彻、海盗王、李永瑞等中文称呼；补注阿彻 = Jerome Archer（JA），Delaine = 海盗王 / 德莱恩
- `wiki/abbreviations.md` — Powerplay 十二势力表新增“中文称呼”列；补注阿彻与 Archon Delaine 的区分
- `wiki/index.md` — 摘要补充中文昵称

**说明**: 中文社区常以“公主”称 Aisling Duval、“女皇”称 Arissa Lavigny-Duval、“阿彻”称 Jerome Archer；“海盗王 / 德莱恩”指 Archon Delaine。其余势力多用姓氏简称。

## [2026-11-15] powerplay-power-names | 补充十二势力中英文名与简称

**操作类型**: wiki 内容补充（速查表）

**数据来源**: Fandom Powerplay 活动表的势力缩写（A / ALD / D / DP / EM / FW / JA / LYR / NK / PA / YG / ZT）；中文站 Fandom 的 Nakato Kaine 译名（纳卡托·凯恩）

**修改文件**:
- `wiki/powerplay.md` — 概述新增“十二势力速查”表（简称/英文名/中文名/阵营/总部/核心玩法）；12 个势力小节标题补简称；Nakato Kaine 中文名由“中里·凯恩”更正为“纳卡托·凯恩”；速查表下补注“固定福利仅在本势力领地生效、不随 Rank 提升”
- `wiki/abbreviations.md` — 新增“Powerplay 十二势力”表，含简称、英文名、中文名、阵营与核心福利；表下补注“固定福利仅在本势力领地生效、不随 Rank 提升”
- `wiki/index.md` — 更新 powerplay 与 abbreviations 摘要

**说明**: 简称采用 Fandom Powerplay 活动表的写法；`A` = Aisling Duval、`D` = Archon Delaine，避免与 ALD、DP、ZT 等双字母简称混淆。社区也常直接用 Aisling、Delaine 或姓氏称呼。表中百分比为势力固定福利，仅在本势力领地（Exploited / Fortified / Stronghold）内生效，不随 Rank 提升；Rank 解锁的是模块、补给包与保险减免。

## [2026-11-14] ship-table-maneuver-score | 舰船属性表机动性合并为综合评分

**操作类型**: wiki 内容修订（属性表）

**数据来源**: `raw/ship/*.json`（EDSY `eddb.js` 2026-10-21）中的 `pitch` / `roll` / `yaw` 基准角速度

**修改文件**:
- `wiki/ships.md` — 全量 49 艘属性表把“俯仰 / 滚转 / 偏航 (°/s)”三列合并为单列“机动评分”（0–100）；数据来源注写明公式与基准
- `wiki/index.md` — ships 摘要改为速度与机动综合评分

**评分口径**: `100 × (0.5×俯仰/50 + 0.3×滚转/120 + 0.2×偏航/33)`，以本表三轴最高值（俯仰 50、滚转 120、偏航 33 °/s）为满分基准，按俯仰 > 滚转 > 偏航加权后四舍五入。最高为 Cobra Mk V / Kestrel Mk II（95），Eagle 91；三轴原始值仍保留在 `raw/ship/*.json`。

## [2026-11-14] ship-table-rotation | 舰船属性表拆分机动性

**操作类型**: wiki 内容修订（属性表）

**数据来源**: `raw/ship/*.json`（EDSY `eddb.js` 2026-10-21）中的 `pitch` / `roll` / `yaw` 基准角速度

**修改文件**:
- `wiki/ships.md` — 全量属性表把单一“机动”评级替换为“俯仰 / 滚转 / 偏航 (°/s)”三列，速度/助推保留；数据来源注同步更新
- `wiki/index.md` — ships 摘要注明属性表含速度与三轴角速度

**说明**: 三轴数值为 EDSY 基准角速度，未按 stock 总质量曲线折算；实际角速度随推进器、总质量、ENG 分配电与油门区间变化。

## [2026-11-14] ship-commentary-dbx | 补充 Diamondback Explorer 玩家点评

**操作类型**: wiki 内容补充（玩家口径）

**修改文件**:
- `wiki/ships.md` — “其他舰船点评”小型表新增 Diamondback Explorer
- `wiki/index.md` — ships 摘要的点评数量更新为 13 艘

**说明**: 玩家口径：上一个时代的优秀探索船，可作为相对廉价的 Mandalay 替代（DBX 1,894,760 Cr，Mandalay 17,639,220 Cr）。剩余 14 艘暂无点评。

## [2026-11-14] merc-coin-prices | 补充 MercGear 红币价格与魔改总消耗

**操作类型**: wiki 内容补充（价格数据）

**修改文件**:
- `wiki/engineering.md` — MercGear 段新增红币价格口径；武器表补充 15 个武器条目（含小型/大型变体）的模组价格、G2–G5 魔改总消耗与合计；核心/可选模块表同步补价；来源加入 Almanac-Core
- `wiki/engineering-blueprints.md` — 6 条 Merc 蓝图与 13 条预改造武器/DSS 蓝图新增逐级红币成本、G2–G5 总消耗、模组价格与合计；补记 Extended Cargo Rack 当前 G4 上限与现值、Exposing Missiles 数据缺口与 Force Impact 材料缺口
- `wiki/index.md` — 更新 engineering / engineering-blueprints 摘要

**价格口径**: 模组价格 + 魔改总消耗 = 合计；魔改总消耗按每级 g 次 roll 计算（G2 2 次、G3 3 次、G4 4 次、G5 5 次），即 Σ(g × 该级单次红币)。MercGear 买入即为 G1，通常只计 G2–G5。数据来自 Almanac-Core `pre-engineered.jsonc` 与 `blueprint-merc-coin-costs.jsonc`（转自 Inara），并与 Inara 2026-11-14 逐级价格抽查核对。Extended Cargo Rack 当前上限 G4，Inara 现值逐级 15/20/40，总消耗 250、合计 800；Almanac 旧快照的 100 会低估。

**示例**: Enduring Feedback Rail Gun 950 + 415 = 1365；Double Screaming 小型 800 + 415 = 1215、大型 950 + 415 = 1365；Rapid Phase MC 850 + 370 = 1220；Extended Cargo Rack 550 + 250 = 800。

## [2026-11-14] ship-commentary-player | 收录玩家口径的 12 艘舰船点评

**操作类型**: wiki 内容补充（玩家口径）

**修改文件**:
- `wiki/ships.md` — 新增“其他舰船点评”，按小型/中型/大型收录 Imperial Eagle、Viper Mk III、Hauler、Cobra Mk IV、Kestrel Mk II、Imperial Courier、Type-6、Keelback、Krait Mk II、Fer-de-Lance、Type-7、Type-10 Defender 的玩家点评
- `wiki/index.md` — ships 摘要注明含玩家口径的补充点评

**说明**: 点评内容由玩家提供，仅做措辞整理，不替代上方按角色划分的首选表。剩余 15 艘（Eagle、Adder、Viper Mk IV、Diamondback Scout/Explorer、Asp Scout、Federal Dropship/Assault Ship/Gunship、Alliance Crusader/Challenger、Mamba、Imperial Clipper、Orca、Beluga）暂无点评。

## [2026-11-13] mining-large-ana2 | 大型采矿船改为 Anaconda Mk II

**操作类型**: wiki 内容修订（用户口径）

**数据来源**: EDSY `raw/ship/AnacondaMkII.json`（硬点 1×C4 + 4×C3 + 2×C1、C8 配电、12 个可选内部、750 t 最大货舱、8 个功能挂载）；`raw/module/hmtl.json` 80339 Mining Volley Repeater（class 3，`reserved` 仅 18/38）；Fandom 补充（Odyssey、舰载机）

**修改文件**:
- `wiki/mining.md` — 新增“Anaconda Mk II（大型首选）”专节；总述改为大型船选 Ana2；按需求表新增大船行，Cutter 降为“传统大型激光”、Panther 标注“最大货舱但无 Volley Repeater”，旧 Anaconda 标注“旧型”
- `wiki/ships.md` — 采矿船摘要加入 Ana2，Cutter/Panther 调整定位；新船表 Ana2 描述注明可装 Mining Volley Repeater
- `wiki/index.md` — ships 摘要改为 T11/Ana2/Cutter/Python/AspX

**说明**: Ana2 是唯一能装 Mining Volley Repeater 的大型船，750 t 货舱 + C8 配电 + SCO 优化，作为大型矿船优于 Cutter（512 t、无 Repeater）和 Panther（1,238 t、无 Repeater）。注意 Ana2 没有 T11 的 5A Mk II 采矿多用途无人机控制器，需用多台 3C 控制器补足。

## [2026-11-13] mining-ship-t11 | 采矿船推荐统一以 Type-11 Prospector 为首选

**操作类型**: wiki 内容修订

**数据来源**: EDSY 舰船数据（Type-11 硬点/配电/内部槽，Last-Modified 2026-11-11）；SiriusCorp《Laser Mining Guide - Platinum Meta》（2026-01）、Pilots Trade Network Mining Builds、NEWP Mining Guide（2026）

**修改文件**:
- `wiki/mining.md` — 原“采矿船配置”与“采矿船详细推荐”两张表合并为“采矿船推荐”：新增 Type-11 Prospector 专节（价格、采矿硬点、C7 配电、12 个可选内部、288 t 货舱、Mining Volley Repeater 与 5A Mk II 采矿无人机控制器），并按需求列出 Cutter/Panther/Anaconda/Python/Type-8/Krait Mk II/AspX/Type-9/Type-10；核心爆破“最佳飞船”改为 Type-11，Python 降为预算/纯核心选项
- `wiki/ships.md` — 采矿船表压缩为 T11/Cutter/Python/AspX 四行摘要，并指向 [[mining#采矿船推荐]]；新手路径与 2024-2026 新船表同步 T11 描述
- `wiki/index.md` — ships 与 mining 摘要注明采矿船推荐以 mining 为准、T11 为首选

**说明**: 旧推荐仍以 Cutter 为“激光之王”、Python 为“最佳核心采矿船”，未反映 Type-11 的专属采矿武器与 14 架无人机控制器带来的吨/小时优势。现统一为单一权威表，其他页面只保留摘要，避免多处口径漂移。

**来源**:
- https://siriuscorp.cc/guides/laser-mining.html
- https://pilotstradenetwork.com/ship-builds/mining
- https://newp.io/mining

## [2026-11-13] bulkhead-prices | 补各船装甲价格表

**操作类型**: wiki 数据补充

**数据来源**: EDSY `eddb.js`（Last-Modified 2026-11-11）中各船的 `module` 装甲条目；旧 47 艘取 `40122/40113/40114/40115`，Anaconda Mk II 与 Caspian Explorer 取 Mk II Ablative 系列 `40127/40118/40119/40110`

**修改文件**:
- `raw/ship/_bulkheads.json` — 新增 49 艘船 × 5 种装甲价格（Lightweight / Reinforced / Military / Mirrored / Reactive）
- `raw/ship/README.md` — 补充该文件的字段与来源说明
- `wiki/modules-core.md` — Bulkheads 段新增“各船装甲价格”表（49 行），说明轻量合金随船 0 Cr、价格未计折扣/折抵，以及两艘新船的 Mk II Ablative 特例
- `wiki/index.md` — modules 摘要注明含各船装甲价格

**说明**: 装甲与船体绑定，同型号装甲在不同船上价格不同，因此不在 10 变体总表中放单一价格列，而是单独列各船价格。

## [2026-11-13] ftl-generation-count | FTL 世代计数统一为 FSD=第五代

**操作类型**: 术语口径统一

**修改文件**:
- `raw/game_lore.md` — 第十三章“世代零：亚光速时代”改为“第一代：亚光速世代飞船（前FTL）”，后续各代顺延；术语表同步为 Faraway=第三代、Type 2b=第四代、FSD=第五代、SCO=第六代
- `raw/glossary-zh-en.md` — §8 与 §22 的 FSD/SCO 词条改为第五/第六代；Faraway、Type 2b 顺延；早期超空间引擎改称“首个 FTL 引擎”（仍为第一个 FTL，但按整体世代为第二代）
- `wiki/fsd-technology.md` — 世代表加入“第一代～第六代”编号，并注明计数从亚光速世代飞船起算
- `wiki/ship-operations.md` — SCO FSD 由“第五代”改为“第六代”
- `wiki/engineering.md`、`wiki/index.md` — “五代演进史”改为完整世代列表，避免与代次编号冲突

**说明**: 采用“世代飞船=第一代”的口径，因此 FSD 为第五代、SCO FSD 为第六代。`wiki/log.md` 中旧记录保持原样，不回改历史日志。

## [2026-11-13] fsd-cn-name | FSD 中文译名统一为“时空系切换引擎”

**操作类型**: 术语/译名统一

**修改文件**:
- `raw/glossary-zh-en.md` — FSD 两条词条（§8 速查、§22 技术史）由“空间折叠引擎”改为“时空系切换引擎”
- `wiki/fsd-technology.md` — 概述与命名说明改用“时空系切换引擎 / 时空系切换”
- `raw/game_lore.md` — 第十三章 FSD 命名说明同步
- `wiki/abbreviations.md` — 新增 FSD 词条，标注中文名与相关页面
- `.stashed_ideas/translation-high-low-wake.md` — 尾流扫描仪草案同步（Frame Shift → 时空系切换）

**说明**: 仅改中文译名，英文原名 Frame Shift Drive 和缩写 FSD 不变；`audit/glossary-audit-2026-07-31.md` 为历史审计记录，保留原样。

## [2026-11-13] ship-prices | 飞船全量表补价格列

**操作类型**: wiki 数据表补充

**数据来源**: `raw/ship/_index.json` 的 `retail`（EDSY `eddb.js`，2026-10-21）

**修改文件**:
- `wiki/ships.md` — 49 艘飞船属性表在“定位”后新增“价格 (Cr)”列，并补价格口径说明（stock 整船价、不含配装/改装、受折扣影响）
- `wiki/index.md` — ships 摘要注明含价格

**说明**: 模组页各表原本已有“价格 (Cr)”列；仅 Bulkheads（装甲）表没有价格，因为装甲随船体、不能单独购买，属正常。

## [2026-11-13] shield-only-modules | AFMU/精炼厂工程说明并入模块页

**操作类型**: wiki 结构整理

**修改文件**:
- `wiki/modules-optional.md` — AFMU、Refinery 段各补一句：唯一蓝图 Shielded（G5 完整性 +300%、功耗翻倍），无实战价值，不改
- `wiki/engineering.md` — “FSD 拦截器 / AFMU / 精炼厂 / MRP”行的说明改为引用模块页

**说明**: 与 DSS / 燃料勺 / 生命维持同一写法：单一且无意义的蓝图直接在模块段给出结论，不再单独列工程条目。

## [2026-11-13] life-support-engineering | 生命维持工程说明并入模块页

**操作类型**: wiki 结构整理 + 工程说明

**数据来源**: EDSY 蓝图 `misc_lw` / `misc_rf` / `misc_sh` 数值；`wiki/modules-core.md` 的 Life Support stock 表

**修改文件**:
- `wiki/modules-core.md` — Life Support 段补工程说明：Lightweight 常用（G5 质量 −85% / 完整性 −50%），Reinforced / Shielded 堆完整性无意义；G5 仅 Colonia 的 Etienne Dorn
- `wiki/engineering.md` — 生命维持推荐行改为“Lightweight 或干脆不改”，并指向模块页

**说明**: 延续 2026-11-12 的写法：模块只有通用蓝图、且实际只有一种合理选择时，工程说明并入模块页，工程页只保留结论与链接。

## [2026-11-12] fuel-scoop-alias | 补充“油勺”= Fuel Scoop 社区简称

**操作类型**: 术语补充

**修改文件**:
- `wiki/abbreviations.md` — 通用术语新增“油勺 → Fuel Scoop”
- `wiki/modules.md`、`wiki/modules-optional.md`、`wiki/engineering.md` — Fuel Scoop 处补“油勺”别名

**说明**: wiki 正文原用“燃料勺”，社区口语与部分 raw 资料（`raw/engineering-manifest-2-optional-internal.md`、`raw/ED-BGS指南.md`）用“油勺”；统一写作“燃料勺（油勺）”以便检索。`raw/glossary-zh-en.md` 仍用“燃料采集器”，只读存档未改。

## [2026-11-12] dss-preengineered | 修正 DSS 预改/工程数据并写入模块页

**操作类型**: wiki 数据修正 + 机制补充

**数据来源**:
- Fandom ED Wiki：`Detailed Surface Scanner`、`Expanded Probe Scanning Radius Scanner`（2026-11-12 抓取）
- Inara 蓝图 177（Expanded probe scanning radius）、205（Long range detailed）
- 玩家 Journal（2026-11-10）：双 G5/预改 DSS `DSS_PatchRadius` 40（stock 20）
- `raw/module/iss.json`、`raw/update logs/Patch4.4.0.0.md`

**修改文件**:
- `wiki/modules-optional.md` — DSS 段补 stock 质量/功耗/弹夹、探针半径口径（20 = +20%）、常规 G5（+50% → 30）、预改 V1（+100% → 40）、Merc Long Range（升满同为 40，不推荐）与结论
- `wiki/engineering.md` — 修正 Optional 推荐表中 DSS 预改名称（V1，不是 Long Range）；Merc Long Range 行明确为 MercGear、G5 +100% → 40、不推荐
- `wiki/engineering-blueprints.md` — `iss_lrd` 适用改为仅 Merc 模块；G5 由 EDSY 笔误 `+1%` 修正为 `+100%`，并注明来源
- `wiki/ship-operations.md` — DSS 测绘段补探针半径口径（V1 40 vs 常规 G5 30）
- `wiki/exploration.md` — DSS 工具链段补模块选择（V1 优先）
- `wiki/abbreviations.md` — DSS 释义补探针测绘/生物信号
- `wiki/index.md` — modules 摘要补 DSS stock/常规 G5/预改 V1/Merc 对比
- `wiki/log.md` — 本条目

**说明**: 旧清单 `raw/engineering-manifest-2-optional-internal.md` 的 DSS G1–G5 +6/+13/+20/+27/+34% 已过时；现行常规工程为 +10/+20/+30/+40/+50%。预改 V1 是两次 G5（相对 +100%，最终 40），Merc `iss_lrd` G5 也是 +100%，两者最终半径相同，但 Merc 需 Merc Coins 逐级升级，故不推荐。`raw/` 为只读存档，未改动。

**结构说明**: 单一/无意义蓝图的模块，工程信息并入 `modules-optional.md` 的模块描述：DSS 只有一条常规蓝图，燃料勺只有 Shielded（无意义）与 Merc 的 Scoop Rate Enhanced（按需），两者均已写进各自模块段。其他页面只保留一句结论与链接，避免同一数值在多个页面重复漂移。

## [2026-11-12] ships-racing-speed | 新增满魔改竞速极速参考表

**操作类型**: wiki 数据表补充

**数据来源**:
- `raw/ship/*.json`、`raw/module/*.json`（EDSY 2026-10-21 数据）
- `raw/engineering/edsy-engineering.json`（Dirty Tuning G5、Drag Drives）
- EDSY 质量曲线公式（`getMassCurveMultiplier`）与核心槽位缩级规则

**修改文件**:
- `wiki/ships.md` — 在主属性表后新增「满魔改竞速极速（参考）」：49 艘船的 2A/3A EPT 或最大 A 级标准推进器、轻装竞速配置质量、极速/助推；标注 34 艘已达到推进器倍率上限；补充 Corsair 7A 约 600 m/s 的阈值说明（总质量 ≤ 约 945 t）
- `wiki/index.md` — 更新 ships 摘要
- `wiki/log.md` — 本条目

**说明**: 表中为轻装竞速配置（最小 D 级核心、2 t 油箱、无武器/可选），不是实用战斗/贸易速度；原厂速度已用同一公式复算并与此前 stock 表一致。

## [2026-11-12] galaxy-map-settings | 星系图设置与标签页补全

**操作类型**: wiki 机制页补充

**数据来源**:
- Fandom ED Wiki（中文 Maps，2026-11-12 抓取）：基础键鼠操作、五标签页、Map View Configuration、Options/Display Options、FSD Boost
- 本地既有 `galaxy-map.md` 与 `ship-operations.md` 口径

**修改文件**:
- `wiki/galaxy-map.md` — 新增基础键鼠操作表；标签页由 3 个补为 5 个（Info/Navigation/Bookmarks/View/Options）；View 补全 Map View Configuration 选项与 Apply Filter To Route 说明；新增 Display Options 图标开关表；KGBFOAM 步骤改为当前 UI 名称并加重算提示；新增 FSD Boost 路线设置；路线模式补「默认改为 Fastest」推荐
- `wiki/index.md` — 更新 galaxy-map 摘要
- `wiki/log.md` — 本条目

**说明**: 选项名称随版本可能变化，已在页内注明以游戏内 Display Options 为准。

## [2026-11-11] crime-anarchy-bounty-signals-materials-permits | 新增犯罪/无政府/赏金/信号/材料交易/许可六页

**操作类型**: wiki 机制页批次新增（此前 lint 报告列为缺失页的四项 + 高频玩法两项）

**数据来源**:
- Fandom ED Wiki（2026-11-11 抓取）：Crime & Punishment、Notoriety、Bounty、Interstellar Factor、Detention Centre、Advanced Tactical Response、Anarchy、Black Market、Bounty Hunter、Bounty Voucher、Resource Extraction Site、System Signal Sources、Unidentified Signal Source、High Grade Emissions、Material Trader、Materials、Permits 及 Permits/Federation、Permits/Empire、Permits/Independent、Permits/Alliance、Permits/Uninhabited、Permits/Region、Permits/Local
- 版本提示：Fandom 引用的 Law & Disorder Dev Log（2026-09/10）——2026-12 重构犯罪系统，恶名度改为与舰船关联、移除 Interstellar Factors、有人无政府星系改称 Criminal
- 本地既有口径：`security.md`、`bgs.md`、`bgs-manipulation.md`、`influence-management.md`、`conflict-zones.md`、`missions.md`、`materials.md`、`engineering.md`、`ranks.md`、`galaxy.md`、`facilities.md`

**修改文件**:
- `wiki/crime-and-punishment.md` — 新增：罚款/赏金/三种特殊赏金、Wanted vs Warrant、热船热模块与清洗、恶名度增减表与 2 小时/点衰减、ATR、拘留中心/破产/扣押、Interstellar Factors 25% 与 Odyssey 限制、无政府例外、实务清单
- `wiki/anarchy-factions.md` — 新增：无政府法律效果、政府属性、黑市与走私、BGS 维护优劣与收缩资产策略、Odyssey 定居点、玩法建议、Law & Disorder 改名预告
- `wiki/bounty-hunting.md` — 新增：KWS/扫描、RES 四档与激光采矿加成、NAV/CNB、击杀判定 15–30 秒窗口、赏金券兑现与典型数值表、Massacre/CZ 叠加、飞船配置、误伤与恶名
- `wiki/signal-sources.md` — 新增：Deep Space/Shipping Lane/SOI、USS 类型表（含量子威胁等级）、固定/事件信号表、HGE 状态-材料表与刷法、材料/任务/探索/AX 交叉、已移除信号
- `wiki/materials-trading.md` — 新增：三类交易商与经济/治安/人口条件、G1–G5 存储上限、Raw/Manufactured/Encoded 类别表、同类别与跨类别兑换矩阵及公式、兑换策略、材料来源
- `wiki/permits.md` — 新增：许可机制、联邦/帝国军衔许可、Shinrarta/CQC/Alioth、独立派系邀请任务表、无人/不可进入区域、地方天体许可、Pilots' Federation District、航母限制与 Odyssey 注意事项
- `wiki/security.md` — 纠正“罚款未支付会转赏金”的旧说法为“罚款与赏金均不自动过期”；犯罪节加 [[crime-and-punishment]] 链接；相关页面补三页
- `wiki/anti-xeno.md`、`missions.md`、`ranks.md`、`system-states.md`、`galaxy.md`、`materials.md` — 相关页面/说明补六页交叉链接
- `wiki/index.md` — 实体页表新增六行摘要
- `wiki/log.md` — 本条目

**说明**: 本批以机制为主，数值仅赏金券参考区间与材料兑换率/上限；Fandom 的赏金券页自带“可能过时”标注，已在页内注明。表格列数校验与链接校验见下。`git add -A` 仅纳入以上 wiki 文件。

## [2026-11-11] abbreviations-expansion | 缩写页扩充六类术语

**操作类型**: wiki 术语表扩充（用户口径 + 高频词扫描）

**数据来源**:
- 用户口径（2026-11-11）：Artemis/Maverick/Dominator 套装社区简称“探索甲/工程甲/战斗甲”；Thargoid 简称“八角”
- wiki 全文扫描：按 `\b缩写\b` 出现频率定位未收录高频词（BGS 145、AX 84、SRV 59、CZ 47、CP 23、PMF/RES 19、AXI 13、HGE/CG 9 等）
- 译名对齐：`system-states.md`（Boom=经济繁荣、Bust=经济衰退、Lockdown=戒严、Civil Liberty=安居乐业等）、`powerplay.md`（Exploited=被开发、Fortified=被强化、Stronghold=要塞、Undermining=削弱）、`source-ed-colonization-guide.md`（CP=建筑点）

**修改文件**:
- `wiki/abbreviations.md` — 新增 5 个分区：玩法与信号（BGS/AX/AXI/CZ/RES/CNB/NAV/USS/NHSS/HGE/CG/PMF/MF/SRV/SLF/SLV/SCB/KWS/CP）、Thargoid 专名（Interceptor/Scout/四变体/Orthrus/Titan/Maelstrom/Spire/Glaive/Scythe/Banshee/Revenant/Caustic）、天体与探索（ELW/WW/AW/HMC/MR/GG/FD/FM/FF/R2R/DSSA/KGBFOAM）、BGS 状态与 Powerplay 等级中英对照、Odyssey 装备与地点（三套装含“探索甲/工程甲/战斗甲”、工具、Pioneer/Vista/Apex/Frontline）；飞船表扩充 FDL/DBX/AspX/FAS/FDS/FGS/T6–T10/iCourier/iClipper/iCutter 及 18 个中文船名
- `wiki/index.md` — abbreviations 摘要同步新分区内容
- `wiki/log.md` — 本条目

**说明**: 仅收社区已通用的叫法，官方中文名以游戏内为准。`check_wiki_links.js` 与表格列数校验通过。

## [2026-11-11] caustic-translation | 修正 caustic 误译为“钙化”

**操作类型**: wiki 术语修正

**数据来源**:
- 游戏中文口径：现有 [[anti-xeno]]、[[materials]] 页均用“腐蚀”（Caustic Sink=腐蚀吸收器、腐蚀伤害/腐蚀性云）
- EDSY 字段 `caures` = caustic resistance

**修改文件**:
- `wiki/guardian-technology.md` — “钙化抗性/钙化抗/钙化环境”改为“腐蚀抗性/腐蚀抗/腐蚀环境”（3 处）
- `wiki/index.md` — guardian-technology 摘要同步为“腐蚀抗”
- `wiki/log.md` — 本条目；同日四页批次条目中的两处措辞同步修正

**说明**: caustic 应为“腐蚀（性）”，此前误作“钙化”。`check_wiki_links.js` 与表格列数校验通过。

## [2026-11-11] abbreviations-thargoid | 新增社区简称“八角”

**操作类型**: wiki 术语补充（用户口径）

**数据来源**:
- 用户口径（2026-11-11）：Thargoid 简称“八角”（也作“八角怪”）

**修改文件**:
- `wiki/abbreviations.md` — 通用术语表新增“八角 = Thargoid”行；日期更新
- `wiki/anti-xeno.md` — 概述首次出现 Thargoid 处补注中文社区简称
- `wiki/index.md` — abbreviations 摘要补“八角=Thargoid”
- `wiki/log.md` — 本条目

**说明**: `check_wiki_links.js` 与表格列数校验通过。

## [2026-11-11] exploration-exobiology-guardian-supercharge | 新增探索/外生物/守护者/超巡航四页

**操作类型**: wiki 机制页新增（批次 4 页）

**数据来源**:
- Fandom ED Wiki：Explorer、Exobiologist、Technology Broker、Frame Shift Drive、Mass Lock、Interdiction（2026-11-11 抓取）
- EDSY `eddb.js`（2026-10-21）：`raw/module/ifsdb.json`（Guardian FSD Booster）、`ihrp.json`（Guardian HRP，确认 E/D 双评级与 caures 腐蚀抗字段）、`isrp.json`（Guardian SRP）、`imrp.json`（Guardian MRP）、Guardian 武器文件
- FSD 燃料公式为 Fandom 页面标注的推测性公式（社区实测逆推）

**修改文件**:
- `wiki/exploration.md` — 新增：探索军衔利润表（Fandom Explorer 页，Aimless→Elite V）、Honk/FSS/DSS 工具链、出售规则（20 ly 距离限制、首发现/首绘按出售判定、首绘 +50%）、扫描价值表（22 行中位值，Beyond 3.3 起）、可地球化倍率（WW ~2x/HMC ~6x/Rocky ~3x）、KGBFOAM、深空补给点（DSSA）、First Footfall
- `wiki/exobiology.md` — 新增：Artemis + Genetic Sampler 三样本流程、CCR 克隆群落距离（100–1000 m）、Vista Genomics 出售规则（First Logged 首录 ×5）、高价值物种表（Stratum Tectonicas 等 19.01M 基础值）、各属价值范围表、Exobiologist 军衔阈值（Aunty Sledge 2023 口径，Elite V 为估算）、舰毁数据清零风险
- `wiki/supercruise-hyperspace.md` — 新增：Low/High Wake 机制差异、超巡航机制、Mass Lock 范围表（2/2.5/5 km、2 秒启停延迟）、全舰 Mass Lock Factor 表（40+ 船型：主力舰 100、Interceptor 40、Cutter/T-10 26、Corvette 24、Anaconda 23…Sidewinder 6）、MLF 只拖慢低跳充能（标准 5 秒→30–80+ 秒，高跳免疫）、高跳燃料公式与评级/等级常数（r: A12/B10/C8/D10/E11；p: C2–C8 2.00–2.90）、喷射锥助推（中子星 ×4/白矮 ×1.25，不可与 Injection 叠加）、FSD Injection +25/+50/+100%、拦截判定（拔河/逃生向量/Submit 投降规则/执法舰与海盗行为）、Hyperdiction
- `wiki/guardian-technology.md` — 新增：Guardian Tech Broker 解锁机制与三类蓝图碎片、23 项解锁材料总表（Fandom Technology Broker 页）、预改造武器按次购买说明、FSD Booster C1–C5 绝对加成表（+4/6/7.75/9.25/10.5 ly）、HRP（E/D 双评级，+腐蚀抗 caures +5，无动能/爆炸抗性——与普通 HRP 关键差异）、MRP（integ 85–424）、SRP（shieldrnf 44–215）、固定型武器 DPS 表（Gauss 48.2/84.3、Plasma Charger、Shard Cannon）、Nanite Torpedo 专用性、材料获取流程（柱碑 Pattern 数据/Sentinel 卫兵）、Anti-Guardian Zone 与 AGZR 改造
- `wiki/index.md` — 实体页表新增 4 行摘要；日期更新
- `wiki/log.md` — 本条目

**说明**: 四页互相交叉链接并回链现有页（fsd-technology、ship-operations、anti-xeno、odyssey、ranks、ships 等）。`check_wiki_links.js` 与表格列数校验通过。

**补记（同日）**: 复查翻译时清理了 4 页中残留的普通英文词（victim / scooping / Ship destroyed / skim / Rough / integrity / stock），统一为中文表述；船名、模块名与游戏术语（Mass Lock、First Footfall 等）保留英文。推荐载具补充 Cobra Mk V（用户口径）。

## [2026-11-11] engineering-mc-pp-pd | MC 魔改推荐补充 PP/PD 需求说明

**操作类型**: wiki 内容补充（用户口径）

**数据来源**:
- 用户口径（2026-11-11）：实弹武器对 PP 和 PD 的需求低，所以 OC/SRB 适合
- 佐证：`wiki/engineering.md` 现有 OC 蓝图表（G5 电容 +35% 是相对原装 MC 的低基线）；`raw/module/hel.json`（激光功耗/电容显著高于 MC）

**修改文件**:
- `wiki/engineering.md` — 各武器魔改推荐表中 Multi-Cannon 行的 OC/SRB 说明补充：MC 对发电厂（PP）和配电（PD，WEP 电容）需求本来就低，即使 OC/SRB 抬高功耗与电容后绝对值仍远低于激光，适合功率/配电紧张的配装或长时间持续开火
- `wiki/engineering-blueprints.md` — （待提交修改一并纳入）Short Range 蓝图段补 MC OC/SRB 同级伤害对照说明
- `wiki/index.md` — （待提交修改一并纳入）engineering 摘要更新为 OC/SRB 同级加成对照（OC G1-G2 略高、SRB G3-G5 略高）
- `wiki/log.md` — 本条目

**说明**: 仅补充一句说明，不改动数值。`check_wiki_links.js` 校验 52 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] conflict-zones | 新增冲突区 (Conflict Zone) 词条

**操作类型**: wiki 机制页新增（此前 2026-07-20 lint 报告中列为建议补建的缺失页）

**数据来源**:
- Fandom ED Wiki：Conflict Zone (Signal Source)、Conflict Zone (On Foot)、AX Conflict Zone、Bonds（2026-11-11 抓取）
- 交叉核对：`wiki/odyssey.md`（地面 CZ 旧摘要）、`wiki/conflict-management.md`（War/Civil War 胜负判定）、`wiki/missions.md`（Massacre 与 warzone）、`wiki/powerplay.md`（Stronghold Carrier）

**修改文件**:
- `wiki/conflict-zones.md` — 新增：太空冲突区（出现条件/选边/特殊目标/派系船型/重置规则）、战斗债券数值全表（人类舰船 + Thargoid，含历次调整）、地面冲突区（FS 加入流程、12v12 增援点与 Alpha–Foxtrot 控制点、NPC 五兵种、装备建议、载具规则）、势力冲突区（Power CZ 与 Stronghold Carrier 兑现）、AX 冲突区、与 BGS/任务/CG 的关系、版本历史
- `wiki/missions.md` — Massacre 小节补充指向 [[conflict-zones]] 的 double dip 说明
- `wiki/anti-xeno.md` — 相关页面补 [[conflict-zones]]
- `wiki/conflict-management.md` — 相关页面补 [[conflict-zones]]
- `wiki/odyssey.md` — Ground CZ 小节补指向 [[conflict-zones]]
- `wiki/powerplay.md` — Stronghold Carrier 表补势力冲突区债券兑现行
- `wiki/index.md` — 实体页新增 conflict-zones 摘要
- `wiki/log.md` — 本条目

**说明**: 地面 CZ 收益数字（低强度 ~50 万 Cr、高强度 500 万–2,000 万 Cr）为 Fandom 社区口径，已在页面标注。太空 CZ 击杀不掉材料、Spec Ops 不计入屠杀任务等易错点均已注明。`check_wiki_links.js` 校验 52 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] ships-sco | 补充 SCO 优化船标注与说明

**操作类型**: wiki 内容修正

**数据来源**:
- EDSY `eddb.js`（Last-Modified 2026-10-21）— `raw/ship/*.json` 出厂 FSD 类型（`cfsdo` = SCO FSD）
- Fandom ED Wiki `Frame Shift Drive (SCO)`（2026-11-11 抓取）— “Ships designed for SCO” 列表与 SCO 增益/代价说明
- `raw/ship/_fandom_supplement.json` — 部分船 `scoOptimised` 字段（Mandalay、Type-11 等为空，以 Fandom 正文为准）

**修改文件**:
- `wiki/ships.md` — 「完整飞船属性参考」表前新增 SCO 优化船说明：11 艘（Anaconda Mk II、Caspian Explorer、Cobra Mk V、Corsair、Kestrel Mk II、Lynx Highliner、Mandalay、Panther Clipper Mk II、Python Mk II、Type-8 Transporter、Type-11 Prospector），并说明其余旧船也能装 SCO FSD 但无优化增益
- `wiki/ships.md` — 探索船配置注由原来只列 4 艘 SCO 优化船，补全为 11 艘
- `wiki/ships.md` — 表脚注明确 FSD 列 `SCO` = 出厂默认 SCO FSD 且属于 SCO 优化船，不等于只有这些船能装 SCO FSD
- `wiki/index.md` — ships 摘要补充 11 艘 SCO 优化船说明
- `wiki/log.md` — 本条目

**说明**: 此前的 FSD 列已经用 `SCO` 标出这 11 艘，但正文只列了 Mandalay/Cobra Mk V/Python Mk II/Type-8 四艘，容易被误读为其余新船没有 SCO 增益。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] abbreviations-ships-gunship | 新增飞船昵称“滚船”

**操作类型**: wiki 别名补充

**数据来源**:
- 用户口径（2026-11-11）：滚船 = Federal Gunship
- 交叉核对：`wiki/ships.md`（Federal Gunship 联邦战斗船定位）、`wiki/ranks.md`（需联邦海军 Ensign）

**修改文件**:
- `wiki/abbreviations.md` — 「飞船（Ship）」小节新增：滚船 = Federal Gunship
- `wiki/index.md` — abbreviations 摘要补充该昵称
- `wiki/log.md` — 本条目

**说明**: “滚船”指 **Federal Gunship**，该船需联邦海军军衔 **Ensign** 解锁。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] abbreviations-ships-batch2 | 新增飞船昵称“卡卡鲸”“里海”“帝国鹰/地锅鸡”“隼/红隼”

**操作类型**: wiki 别名补充

**数据来源**:
- 用户口径（2026-11-11）：卡卡鲸 = Beluga Liner，里海 = Caspian Explorer，帝国鹰/地锅鸡 = Imperial Eagle，隼/红隼 = Kestrel Mk II
- 交叉核对：`wiki/ships.md`（Beluga Liner 客运定位、Caspian Explorer 大型探索与中子星跳跃 +50%、Imperial Eagle 小型战斗、Kestrel Mk II 小型战斗）、`wiki/modules.md`（Kestrel Mk II 专属 Mk II 模块）

**修改文件**:
- `wiki/abbreviations.md` — 「飞船（Ship）」小节新增 4 行（帝国鹰与地锅鸡、隼与红隼各合并为一行）
- `wiki/index.md` — abbreviations 摘要补充上述昵称
- `wiki/log.md` — 本条目

**说明**: “卡卡鲸”指 **Beluga Liner**；“里海”指 **Caspian Explorer**；“帝国鹰”“地锅鸡”均指 **Imperial Eagle**，后者为谐音叫法；“隼”“红隼”均指 **Kestrel Mk II**。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] abbreviations-ships-cutter | 新增飞船昵称“卡特”

**操作类型**: wiki 别名补充

**数据来源**:
- 用户口径（2026-11-11）：卡特 = Cutter
- 交叉核对：`wiki/ships.md`（Imperial Cutter 定位）、`wiki/ranks.md`（Imperial Cutter 需帝国海军 Duke）

**修改文件**:
- `wiki/abbreviations.md` — 「飞船（Ship）」小节新增：卡特 = Imperial Cutter
- `wiki/index.md` — abbreviations 摘要补充该昵称
- `wiki/log.md` — 本条目

**说明**: “卡特”指游戏内的 **Imperial Cutter**，不是泛指所有 Cutter；该船需帝国海军军衔 **Duke** 解锁。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] abbreviations-ships | 新增飞船昵称“可儿”“安娜”

**操作类型**: wiki 别名补充

**数据来源**:
- 用户口径（2026-11-11）：可儿 = Corvette，安娜 = Anaconda
- 交叉核对：`wiki/ships.md`（Federal Corvette / Anaconda 定位）、`wiki/ranks.md`（Federal Corvette 需联邦海军 Rear Admiral）

**修改文件**:
- `wiki/abbreviations.md` — 新增「飞船（Ship）」小节：可儿 = Federal Corvette、安娜 = Anaconda
- `wiki/index.md` — abbreviations 摘要补充两个飞船昵称
- `wiki/log.md` — 本条目

**说明**: “可儿”指游戏内的 **Federal Corvette**，不是泛指所有 Corvette；该船需联邦海军军衔 **Rear Admiral** 解锁。“安娜”指 Faulcon DeLacy 的 **Anaconda**。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-11] modules-mkii | 新增 Mk II 变体索引

**操作类型**: wiki 索引补充

**数据来源**:
- EDSY `eddb.js`（Last-Modified 2026-10-21）— `raw/module/_index.json`、`raw/module/{ct,cfsdo,cbh,icr,ipc,ipvh,ifh,imlc,hpa}.json`
- EDSY `reserved` 字段与 `raw/ship/_index.json` — 核对 Mk II 模块的专用/兼容飞船
- Fandom ED Wiki：Mk II Cargo Rack、Mk II Passenger Cabin、Mk II Mining Multi-Limpet Controller、Mk II Large Planetary Vehicle Hangar、Vessel Hangar、Nomad、Content update history（2026-11-11 抓取）

**修改文件**:
- `wiki/modules.md` — 新增「Mk II 变体索引」：28 个型号 / 34 条 EDSY 记录，按推进器、SCO FSD、Ablative 装甲、货架、客舱、采矿多用途无人机、Large PVH、Vessel Hangar、Plasma Shock Accelerator 汇总；列级别/评级、关键差异、兼容/专属飞船与详情页
- `wiki/modules.md` — 新增「名称差异与未列入项」：Vessel Bay = Vessel Hangar、Mk II Mining Repeater = Mining Volley Repeater、Operations Multi Limpet Controller = Operations Limpet Controller、Nomad 的 Mk II Discovery/Biological Scanner 为机体内置
- `wiki/index.md` — modules 摘要补充 Mk II 索引
- `wiki/log.md` — 本条目

**说明**: EDSY 2026-10-21 中所有名称含 “Mk II” 的模块在 `modules-*` 各页本来都已收录，缺的是 `modules.md` 的汇总入口与部分游戏内/EDSY 命名差异。`Mk II Cargo Rack` 的 6/7/8 级在 EDSY `reserved` 中同时绑定 Anaconda Mk II 与 Panther Clipper Mk II，Fandom 旧页只写 Panther，本页以 EDSY 为准。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-10] operations | 新增小队行动（Operations）词条

**操作类型**: wiki 新页面 + 交叉索引

**数据来源**:
- Fandom ED Wiki：Operations、Operation Runner（抓取于 2026-11-10）
- Fandom 中文维基：Operations（行动名称与界面术语中译参考）
- Frontier：Elite Dangerous: Operations Update 4.4.0.0（2026-06-30）、4.4.0.2 Hotfix（2026-07-01）
- Frontier 开发者日志：2026-07-30（统计）、2026-08-27（Under Siege）、2026-10-14（Found Adrift）

**修改文件**:
- `wiki/operations.md` — **新建**：1–4 人 PvE 多阶段行动概述、右面板入口与匹配、Operation Runner 部署/重生/免费补给、材料快照与合成免费、Mercenary/Powerplay 模式、8 种行动与各行动装备要求、Merc Coins 奖励与 9,999 持有上限/每周 1,000 软上限、官方统计、版本沿革
- `wiki/ship-operations.md` — Operations 段改为摘要并链接新页；原“六种任务”表由新页的八种行动取代
- `wiki/engineering.md` — MercGear 段补充 operations 链接，移除旧 ship-operations 锚点
- `wiki/index.md` — 新增 operations 摘要；ship-operations 与 abbreviations 摘要同步
- `wiki/missions.md` — 概述注明 Operations 独立于任务板；相关页面新增 operations
- `wiki/odyssey.md` — 相关页面新增 operations
- `wiki/powerplay.md` — 相关页面新增 operations
- `wiki/ranks.md` — 相关页面新增 operations，注明 Merc Coins 与 Mercenary 军衔分开
- `wiki/squadrons.md` — 相关页面新增 operations，注明 squad ≠ squadron
- `wiki/abbreviations.md` — 通用术语新增“红币 = Merc Coins”“Ops / 行动 = Operations”
- `wiki/log.md` — 本条目

**说明**: Fandom 英文页表格已列 8 种行动，但正文仍写“7 operations”；本页按表格与版本沿革记为 8 种。中文维基把 Rapid Response 标为步战、Terminal Prosecution 标为步战/太空，与英文页及其行动指南冲突，已按英文页修正为太空/仅太空。首发 6 种；Under Siege 于 2026-09-02 加入，Found Adrift 于 2026-10-20 加入。`check_wiki_links.js` 校验 51 个 md 文件、0 断链；表格列数校验通过。

## [2026-11-10] missions-ranks | 新增任务系统与军衔词条

**操作类型**: wiki 新页面 + 交叉索引

**数据来源**:
- Fandom ED Wiki：Mission Board、Mission Board/Types、Team Missions、Passenger Liner、Search and Rescue、Mercenary、Ranks、Pilots Federation、Federation/Ranks、Empire/Ranks、Combat、Trader、Explorer、Exobiologist、CQC Championship（抓取于 2026-11-10）
- Fandom 中文维基：Federation/Ranks、Empire/Ranks（军衔中译参考）

**修改文件**:
- `wiki/missions.md` — **新建**：任务板接入、8 类任务（Courier/Supply/Assassination/Massacre/Theft-Liberation/Recovery/Data Recovery/Generator Sabotage）、威胁等级速查、非法与走私风险、队伍任务、VIP/Bulk 客运合同、搜索与救援、Odyssey 地面任务、任务与 BGS 的关系
- `wiki/ranks.md` — **新建**：Pilots Federation 六类军衔对照、Trade/Explorer/CQC/Exobiologist/Mercenary 晋升门槛、Elite 特权（Shinrarta Dezhra、2.5% 舾装折扣、Jameson Memorial 10%）、Triple Elite、CQC Prestige、联邦/帝国各 14 级海军军衔与飞船/许可解锁
- `wiki/index.md` — 新增 missions / ranks 摘要
- `wiki/new-player-guide.md` — 核心循环“任务”链接 missions；贷款段落链接 ranks
- `wiki/factions.md` — 海军军衔章节链接 ranks
- `wiki/odyssey.md` — 相关页面新增 missions
- `wiki/ships.md` — 相关页面新增 ranks
- `wiki/ship-operations.md` — Wing 标题补充 Team 命名，并链接队伍任务
- `wiki/modules-optional.md` — Passenger Cabin 章节链接客运合同，注明 Luxury 客舱限制
- `wiki/log.md` — 本条目

**说明**: 任务奖励、可用任务与威胁等级是动态数据，EDSY 无对应数据；军衔门槛多为 Fandom 估算或玩家报告值。`check_wiki_links.js` 校验 50 个 md 文件、0 断链。

## [2026-11-10] double-screaming-alias | “尖叫喷”别名入库

**操作类型**: wiki 别名补充（便于检索）

**修改文件**:
- `wiki/abbreviations.md` — 武器简写表新增「尖叫喷 = Double Screaming（Fragment Cannon 红币预改造，正式名双啸）」
- `wiki/engineering.md` — Fragment Cannon 推荐行与 MercGear 段落补充“社区称尖叫喷”
- `wiki/engineering-blueprints.md` — Double Screaming 节新增「社区别名：尖叫喷」；用户口径说明同步
- `wiki/index.md` — engineering / abbreviations 摘要补充“尖叫喷”
- `wiki/log.md` — 本条目

**说明**: 保留 `### Double Screaming（双啸）` 原标题，避免已有 `#Double Screaming（双啸）` 锚点失效；别名同时写入简写表，检索“尖叫喷”可命中。`check_wiki_links.js` 校验 48 个 md 文件、0 断链。

## [2026-11-10] frag-double-screaming | 喷子新增红币预改造推荐

**操作类型**: wiki 武器推荐补充（用户口径）

**数据来源**:
- 用户口径（2026-11-10）：Fragment Cannon 另一个推荐是红币（Merc Coins）预改造 Double Screaming，爆发输出非常高
- EDSY/蓝图数据：Double Screaming `wpn_dscr` G5 连发速率 18 发/秒、连发弹数 2、弹匣 +166.6%、总弹量 +67.8%、最大射程 −7.5%、质量 +60%（`raw/engineering/edsy-engineering.json`）

**修改文件**:
- `wiki/engineering.md` — 武器推荐表 Fragment Cannon 行加入 **Double Screaming（红币）**；MercGear 预改造武器表后新增「喷子：Double Screaming」说明（用户口径高爆发 + G5 关键数值 + 蓝图链接）
- `wiki/engineering-blueprints.md` — Double Screaming 蓝图节补充用户口径与 OC + Screening Shell 的取向差异
- `wiki/index.md` — engineering / engineering-blueprints 摘要补充 Double Screaming
- `wiki/log.md` — 本条目

**说明**: “红币”是 Merc Coins 的社区叫法；Double Screaming 属于 MercGear 预改造破片炮，不能套用普通工程师蓝图。`check_wiki_links.js` 校验 48 个 md 文件、0 断链。

## [2026-11-10] player-groups | 新增知名玩家组织词条

**操作类型**: wiki 新页面 + 交叉索引

**数据来源**:
- Elite Dangerous Wiki (Fandom): Fuel Rats、Hull Seals、Canonn Interstellar Research Group、Anti-Xeno Initiative、East India Company、Cosmic State、EG Pilots、Distant Worlds、Player Minor Faction、Dangerous Games（抓取于 2026-11-10）

**修改文件**:
- `wiki/player-groups.md` — **新建**：玩家组织/中队/PMF 概念；Fuel Rats（免费燃料救援、去中心化、两个代表派系）、Hull Seals（船体/座舱/SRV 救援、HSRC Limpet's Call）、Canonn（科研、Varati、The Gnosis）、AXI（HR 1185、The Astras、HIP 22460 封锁、与 Canonn 合作）、East India Company（Kappa Fornacis、Harvestport、Onionhead）、Cosmic State（Hel、维京主题）、EG Pilots（Yuri Grom、Dangerous Games、Clayakarma）、Distant Worlds（3302 远征、Colonia）；PMF 母星系示例表与招募渠道
- `wiki/index.md` — 新增 player-groups 摘要
- `wiki/squadrons.md` — 相关页面新增 player-groups
- `wiki/anti-xeno.md` — 相关页面新增 player-groups（AXI/AX 社区）
- `wiki/tools-and-resources.md` — 相关页面新增 player-groups
- `wiki/log.md` — 本条目

**说明**: PMF 申请已于 2023 年 Update 15 关闭；组织人数、母星系与控制范围会随版本/BGS 变化。`check_wiki_links.js` 校验 48 个 md 文件、0 断链。

## [2026-11-10] commodities-zh-galaxy-factions | 商品中文描述、银河与知名派系

**操作类型**: wiki 内容补充 + 新页面

**数据来源**:
- Elite Dangerous Wiki (Fandom) 英文版：Core Systems、Sol、Achenar、Alioth、Shinrarta Dezhra、Colonia、Beagle Point、Sagittarius A\*、Pleiades Nebula、Coalsack Nebula、Witch Head Nebula、Hutton Orbital、Dav's Hope、Deciat、Old Worlds（抓取于 2026-11-10）
- Elite Dangerous Wiki (Fandom) 中文版：商品页 `{{Quote|...|游戏内描述}}`（`elite-dangerous.fandom.com/zh`）
- Elite Dangerous Wiki (Fandom) 英文版：Pilots Federation、The Dark Wheel、Sirius Corporation、Core Dynamics、Faulcon DeLacy、Lakon Spaceways、Gutamaya、Saud Kruger、Zorgon Peterson、Brewer Corporation、Azimuth Biotech、Nova Paresa、Aegis、Universal Cartographics

**修改文件**:
- `wiki/commodities.md` — 全部 261 种标准商品表格新增「中文描述」列：234 条取自 Fandom 中文维基游戏内描述，27 条中文维基缺页的由英文原文翻译（Helium、Helium-3、Iridium、Deuterium、Diamond、Ruby、Sapphire、Sagittarius 相关打捞物等）；概述与数据说明补充来源
- `wiki/galaxy.md` — **新建**：银河系 1:1 模型与 4000 亿恒星系、42 个 Galactic Regions、银心 Sgr A\*、Bubble（半径约 200ly、2 万+ 有人星系、47 万+ 站点）、旧世界与 GalCop、Colonia/Pleiades/煤袋/女巫头；著名星系表（Sol、Achenar、Alioth、Shinrarta Dezhra、Lave、Leesti、Maia、Merope、HIP 22460、Colonia、Sgr A\*、Beagle Point、Hutton Orbital、Deciat、Dav's Hope）与探索基础
- `wiki/factions.md` — 新增「常见/知名派系与组织」：Pilots Federation、The Dark Wheel、Sirius、Core Dynamics、Faulcon DeLacy、Lakon、Gutamaya、Saud Kruger、Zorgon Peterson、Brewer、Azimuth Biotech、Nova Paresa、Aegis、Universal Cartographics；相关页面与来源同步
- `wiki/rare-commodities.md` — 全部 143 种稀有商品补上 Fandom 中文维基译名（如 Aepyornis Egg（象鸟蛋））；中文维基无商品页，背景描述保留英文；概述补充来源与 140/143 差异说明
- `wiki/index.md` — 新增 galaxy 摘要；factions / commodities / rare-commodities 摘要更新
- `wiki/log.md` — 本条目

**说明**: 中文商品描述保持中文维基原文（简体为主，个别繁体），未逐字校对游戏文本；中文维基 143 种稀有商品均无对应商品页，稀有商品保留英文描述，但已补中文译名。`check_wiki_links.js` 校验 47 个 md 文件、0 断链。

## [2026-11-10] new-pages-galaxy-map-squadrons | 新建星系图与中队词条

**操作类型**: wiki 新页面 + 内容重组

**数据来源**:
- Elite Dangerous Wiki (Fandom): Galaxy Map — https://elite-dangerous.fandom.com/wiki/Galaxy_Map
- Elite Dangerous Wiki (Fandom): Squadrons — https://elite-dangerous.fandom.com/wiki/Squadrons
- Elite Dangerous Wiki (Fandom): Javelin-Class Carrier — https://elite-dangerous.fandom.com/wiki/Javelin-Class_Carrier
- Frontier Forums: Squadron Perks quick reference / Vanguards Update（2025-08-19）

**修改文件**:
- `wiki/galaxy-map.md` — **新建**：Info/Navigation/View 三标签页、悬停菜单与约 20ly 数据购买限制、Economical vs Fastest、KGBFOAM 过滤器、Jet Cone Boost、200 个人书签 + 100 中队书签、任务路线、数据购买、Powerplay/Colonisation 视图
- `wiki/squadrons.md` — **新建**：创建费用与不可改名称/ID、600 人上限、军衔与权限、通讯与公告、7 项排行榜、Vanguards 2.0、中队银行、Javelin 中队航母规格、17 项中队特长表、新手选队建议
- `wiki/ship-operations.md` — 原「星系图路线规划」详细内容移入 `galaxy-map.md`，原位改为指引链接；油勺段补充燃料表、跳跃耗油与燃料耗尽自救/救援说明；相关页面补充 galaxy-map / squadrons
- `wiki/new-player-guide.md` — 新增「Rebuy 与死亡处理」：Incident Report、95% 保险、三种重生选项、Bank of Zaonce 贷款额度、恶名度影响、重生地点
- `wiki/powerplay.md` — 新增「新手入门」：右面板 Powerplay 宣誓、5 个初始任务、Rank 1-100+ 功勋门槛、星系图 Powerplay/activity filter、Strategic view、Power Contact 功能与 +25% 赏金兑现
- `wiki/index.md` — 新增 galaxy-map / squadrons 摘要；ship-operations / powerplay 摘要更新
- `wiki/log.md` — 本条目

**说明**: 路线规划与星系图书签统一放在 `galaxy-map.md`，避免与 `ship-operations.md` 重复。中队航母基础参数与个人航母区分：Javelin 250 亿 Cr、32 停机坪、60,000 t、周维护 1,000 万 Cr。Rebuy 数据来自 Fandom Redeployment 页（含贷款上限表）。

## [2026-11-10] engineering-odyssey-image | Odyssey 改装推荐改为整张图

**操作类型**: wiki 页面补充 + bot 工具规则

**数据来源**: `关键词图片/地面装备.jpg`（用户指定，由 bot 整张发送）

**修改文件**:
- `wiki/engineering.md` — 「Odyssey 地面工程改造」开头注明：套装与武器的改装搭配见整张图 `关键词图片/地面装备.jpg`（图片关键词：地面装备）
- `wiki/odyssey.md` — 武器段补充同一图片指引
- `wiki/index.md` — engineering / odyssey 摘要补充推荐图关键词
- `plugins/astrbot_plugin_smtf_materials/main.py` — COMMAND_TOOLS_RULE 增加：询问 Odyssey 套装/武器改装推荐时调用 send_keyword_image 发送关键词「地面装备」整张图，不自行列推荐
- `wiki/log.md` — 本条目

**说明**: 不在 wiki 中逐条转录图片里的配装，避免 bot 把推荐当成正文数据；图片本身即推荐内容

## [2026-11-10] engineering-rec-heatsink-pre | 补充 Heat Sink 预改版本

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — Utility 表 Heat Sink 行补充“也可用预改版本”，表下注明：预改版本来自天狼星科技商（Sirius Tech Broker），弹药量比自行改造多一发
- `wiki/log.md` — 本条目

**口径说明**: 该说明为中队口径，不是 EDSY 数值

## [2026-11-10] engineering-rec-optional | 录入 Optional 内部模块的用户口径推荐

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — 新增**其他 Optional 内部模块（用户口径，2026-11-10）**表：DSS 用预改版本（Long Range DSS，人类科技商，探针半径更大）；红币（Merc）版本无意义——过于昂贵且效果与预改版本一致，不要买；Fuel Scoop 可选加油速度（Scoop Rate Enhanced）；HRP 用 Heavy Duty + Deep Plating，特定抗性配 Deep Plating 且通常用最小 HRP 平衡装甲抗性；Limpet Controllers 可点 Lightweight；FSD 拦截器/AFMU/精炼厂/MRP 不必魔改。表下注明 EDSY 中相关蓝图的 Merc/预改造标注
- `wiki/index.md` — engineering 摘要补充 Optional 内部模块推荐
- `wiki/log.md` — 本条目

**口径说明**: 该表为中队口径推荐，不是 EDSY 数值

## [2026-11-10] engineering-rec-utility | 录入 Utility 槽位的用户口径推荐

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — 「常见改造目标」新增**功能模块 (Utility)（用户口径，2026-11-10）**表：Chaff / Heat Sink / Point Defence 通常点 Ammo Capacity；ECM、KWS、Manifest、Wake Scanner 暂无推荐口径
- `wiki/index.md` — engineering 摘要补充 Utility 推荐
- `wiki/log.md` — 本条目

**口径说明**: 该表为中队口径推荐，不是 EDSY 数值

## [2026-11-10] engineering-rec-shield | 录入护盾电池与护盾增强器的用户口径推荐

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — 护盾段新增**护盾电池与护盾增强器（用户口径，2026-11-10）**表：SCB PvE = Specialised + Boss Cells（提升回盾量）；SCB PvP = Rapid Charge + Recycling Cell（缩短启动、降低被 Feedback Cascade 命中概率）；Shield Booster = Heavy Duty / Resistance Augmented + Super Capacitors，热抗 = Thermal Resistant + Thermo Block；护盾场景表更新：采矿 = Bi-Weave（双编盾）+ Reinforced + Fast Charge，探索 = D 级 Standard，大船 PvE = Prismatic + Reinforced + Hi-Cap
- `wiki/index.md` — engineering 摘要补充护盾电池/增强器推荐
- `wiki/log.md` — 本条目

**口径说明**: 该表为中队口径推荐，不是 EDSY 数值

## [2026-11-10] engineering-fsd-exp | 补充 FSD 实验效果选择

**操作类型**: wiki 页面补充

**数据来源**: `raw/engineering-manifest-1-core-internal.md`（原文 `[Exp]` 标注）

**修改文件**:
- `wiki/engineering.md` — FSD 段补充：G4 及以上 FSD 推荐 Mass Manager；G3 及以下推荐 Deep Charge
- `wiki/log.md` — 本条目

## [2026-11-10] engineering-rec-core | 录入核心组件与装甲的用户口径推荐

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — 「常见改造目标」新增**其他核心与装甲推荐（用户口径，2026-11-10）**表：发电厂（Overcharged；压热 Armoured；低温船 Low Emissions；实验 Thermal Spread / Stripped Down，缺电 Monstered）、传感器（战斗船 D 级 + Long Range；探索船 D 级 + Lightweight）、生命维持（探索船 Lightweight；战斗船 Lightweight 或不改造）、装甲（Heavy Duty + Deep Plating）
- `wiki/index.md` — engineering 摘要补充核心组件/装甲推荐
- `wiki/log.md` — 本条目

**口径说明**: 该表为中队口径推荐，不是 EDSY 数值；与 EDSY 冲突时以游戏内为准

## [2026-11-10] engineering-rec-user | 录入用户口径的各武器魔改推荐

**操作类型**: wiki 页面补充

**数据来源**: 用户提供（中队口径），非 EDSY 数据

**修改文件**:
- `wiki/engineering.md` — 「武器」段新增**各武器魔改推荐（用户口径，2026-11-10）**表，覆盖 Beam/Burst/Pulse Laser、Cannon、Fragment Cannon、Multi-Cannon、Plasma Accelerator、Rail Gun、Missile Rack、Torpedo Pylon、Mine Launcher；包含主改造、实验效果与场景说明（激光 600 m 衰减、SRB 与 OC 的射程差、MC 按尺寸分配 Auto Loader/Incendiary/Corrosive/Emissive 等）
- `wiki/index.md` — engineering 摘要补充“各武器魔改推荐（用户口径）”
- `wiki/log.md` — 本条目

**口径说明**: 该表为中队口径推荐，不是 EDSY 数值；Fragment Cannon 为 OC + Screening Shell；Pack-Hound 不能对地，其可选实验性包括 Drag、Overload（转热伤）、Thermal Cascade（提升热量）、Oversized（加伤害）；鱼雷主改造无所谓（G5 可选 Sturdy 降产热或 Lightweight 减重），地雷 Rapid Fire 点满；Plasma Accelerator 热量不足以触发 TC 时可带少量 SRB 补热。与 EDSY 冲突时以游戏内为准

## [2026-11-09] engineering-edsy | 从 EDSY 补全 87 条蓝图与 86 条实验效果

**操作类型**: wiki 新增页面 + 数据修正

**数据来源**: EDSY `eddb.js`（https://edsy.org/eddb.js，HTTP `Last-Modified: 2026-10-21`，抓取于 2026-11-09）；Inara/Fandom/EDSM 交叉验证

**新增文件**:
- `wiki/engineering-blueprints.md` — 87 条蓝图全表（62 常规 + 6 Merc + 14 预改造 + 4 装饰 + 1 不完整），按武器/核心/通用/可选/功能/装甲/Merc/预改造分组，含 G1-G5 属性修正与每次 roll 材料
- `wiki/engineering-experimental.md` — 86 条实验效果全表，按适用模块分组，含属性修正、安装材料与适用武器
- `raw/engineering/edsy-engineering.json` — 机器可读提取（ID、英文名、中译、属性、材料、适用模块）

**修改文件**:
- `wiki/engineering.md` — 修正 Multi-Cannon Overcharged 段（原 +15%→+55% / Mechanical Scrap 系材料，改为 EDSY 的 +30%→+70% / Nickel→Zirconium 系材料）；MC 蓝图由 4 条补为 8 条；修正 Corrosive Shell/Incendiary Rounds 描述；manifest 表与来源新增 EDSY 条目
- `wiki/index.md` — 新增 2 个实体页摘要与 `raw/engineering/edsy-engineering.json` 参考行
- `wiki/log.md` — 本条目

**口径说明**:
- 表中数值为**高 roll（最大）百分比**，相对模块 stock 基础值；材料为**每次 roll**消耗，升级 G1→G5 需多次 roll
- 常规蓝图按类别共享（如 Overcharged 适用 7 种常规模块，另有 AX 多管炮/守护者等离子炮预改造变体），不是逐武器复制
- Merc 蓝图需 Merc Coins，且只能用于对应的 MercGear 模块；预改造蓝图用于预改造模块的 G2-G5 升级路径，G1 通常为模块自带等级
- 修正适用范围：EDSY 的 mtype 会把预改造/Merc 变体附在常规模块类型上，新页已排除这些变体并单独标注；MC 的 Merc 升级为 Rapid Phase（`wpn_rp`），Plasma Conversion 仅适用于激光的 Merc 变体；已在 MC 专段、武器蓝图段、Merc 段与 ship-operations 交叉引用
- 旧 `raw/engineering-manifest-3-weapons.md` 的 MC 数据被证实错误，保留作历史存档，冲突时以新页为准
- `iss_lrd` G5 `proberad=1`、`wpn_lrml` 热负荷与 Inara 不一致，均照录 EDSY 并加注
- 与游戏内工程师界面冲突时，以游戏内为准

## [2026-11-09] engineering-mc | 补充 Multi-Cannon 工程改造完整数据

**操作类型**: wiki 页面补充

**数据来源**: `raw/engineering-manifest-3-weapons.md`（武器卷，Multi-Cannon 段与实验效果速查表）

**修改文件**: `wiki/engineering.md`
- “武器”章节新增通用武器蓝图表（Overcharged / Efficient / Long Range / Short Range / Sturdy / Focused / Lightweight）
- 新增 Multi-Cannon 专段：Tod McQuinn（Wolf 397 / Trophy Camp，G5）
- 收录 MC 四条改造路径与 Overcharged G1-G5 的伤害/功耗数值、逐级材料
- 收录 MC 实验效果：Autoloader、Corrosive Shell、Incendiary Rounds、Oversized，并列出 raw 未给描述的 Emissive Munitions、Thermal Shock、Smart Rounds
- `wiki/index.md` 工程改造摘要同步补充 MC Overcharged 完整材料表

**口径说明**:
- raw 的 MC 段只给 Overcharged 的逐级数值；High Capacity / Long Range / Short Range 只有方向性描述
- Efficient 不在 raw 的 MC 蓝图列表中，主要用于能量武器
- 表中为蓝图主效果，游戏内改造会附加随机次要属性

## [2026-11-09] abbreviations | 补充“突击炮”与“魔改”社区叫法

**操作类型**: wiki 页面补充

**修改文件**: `wiki/abbreviations.md`
- 武器表新增“突击炮 = Shock Cannon（震荡炮）”
- 新增“通用术语”表，加入“魔改 = Engineering Modification（工程师改造）”
- frontmatter 日期更新为 2026-11-09
- `wiki/index.md` 缩写摘要同步补充“魔改”“突击炮”

## [2026-11-09] module-wiki | 将 raw/module 模块数据库整理进 wiki

**操作类型**: wiki 新页面（本地原始数据整理）

**数据来源**: EDSY `eddb.js`（Last-Modified 2026-10-21，提取日期 2026-11-07），本地文件 `raw/module/`

**新增 wiki 页面**:
- `wiki/modules.md` — 模块目录总览；965 个变体 / 68 个类型的分类统计、类型索引、读表方法与数据口径
- `wiki/modules-core.md` — 核心内部模块（Core Internals），10 类 / 294 个变体
- `wiki/modules-optional.md` — 可选内部模块（Optional Internals），27 类 / 477 个变体
- `wiki/modules-weapons.md` — 武器挂载（Hardpoints），21 类 / 159 个变体
- `wiki/modules-utility.md` — 功能挂载（Utility Mounts），10 类 / 35 个变体

**同步更新**:
- `wiki/index.md` — 增加 [[modules]] 摘要行与 `raw/module/` 参考资料行
- `wiki/ships.md` — 增加模块目录入口与相关页面链接
- `wiki/engineering.md` — 蓝图清单与相关页面增加 [[modules]] 链接
- `wiki/ship-operations.md` — 模块评级系统增加 [[modules]] 链接；按 EDSY 模块数据修正功能部件的 Class/质量描述（多数为 Class 0，Shield Booster 有 E-A 评级）
- `wiki/mining.md`、`wiki/anti-xeno.md` — 相关页面增加 [[modules]] 链接
- `wiki/log.md` — 本日志

**数据口径**:
- 表内数值为 EDSY **stock（未工程改造）** 数据；工程改造后的属性、实验效果与材料消耗仍以 `raw/engineering-manifest-{1-5}.md` 为准
- 模块名称保留游戏内英文，类型名提供中英对照；价格为基础价格，不含势力折扣
- `raw/module/isbs.json` 的 3 个 Discovery Scanner 旧变体不计入 965/68，保留用于历史配船解析
- 与游戏内当前版本冲突时，以游戏内 outfitting 界面为准

**验证**:
- 分类计数：核心 294 + 可选 477 + 武器 159 + 功能 35 = 965；类型数 10 + 27 + 21 + 10 = 68，与 `raw/module/_index.json` 一致
- 四页共 965 行表格数据，逐类型与 `_index.json` 计数一致
- 各页表格由 `_index.json` 直接生成，未手工转录数值
- wiki 全库 `[[wikilink]]` 检查：42 个页面、0 断链

## [2026-11-08] fandom-supplement | 从 Fandom ED Wiki 补充商品、材料与飞船描述数据

**操作类型**: 原始数据补充 + wiki 新页面

**数据来源**: Fandom ED Wiki（elite-dangerous.fandom.com），快照 2026-11-08

**新增数据**:
- `raw/commodities/` — 404 种商品（261 标准 + 143 稀有），15 种类型；含 GAP、生产/消费经济、稀有商品销售点、游戏内描述
- `raw/materials/` — 146 种材料（28 原始 + 71 制造 + 47 编码）；含等级、工程用途、飞船合成用途、SRV 用途、来源分组、游戏内描述
- `raw/ship/_fandom_supplement.json` — 49 艘飞船的制造商、生产年份、船型标签、尺寸、座位数、多乘员（multicrew）、舰载机、资料片要求、着陆坪、SCO 优化、游戏内描述
- `raw/ship/FANDOM-SUPPLEMENT.md` — 飞船补充的字段说明、覆盖缺口与权威性规则
- `raw/commodities/README.md`、`raw/materials/README.md` — 商品/材料目录的字段、计数与使用说明

**新增 wiki 页面**:
- `wiki/commodities-and-materials.md` — 商品与材料总览；含 15 类商品计数、常用商品速查、稀有商品示例、材料等级/用途/来源、JSON 查询示例、与 BGS/贸易/采矿/工程的交叉链接
- `wiki/commodities.md` — 261 种标准商品完整目录，按 15 个类型分组，含 GAP、生产/消费经济与游戏内描述
- `wiki/rare-commodities.md` — 143 种稀有商品完整目录，含类型、GAP、已知销售点和描述
- `wiki/materials.md` — 146 种工程材料完整目录，按 Raw/Manufactured/Encoded 分组，含等级、工程/合成/SRV 用途、来源与描述

**同步更新**:
- `wiki/engineering.md` — 材料系统改为指向 [[materials]] 完整目录
- `wiki/mining.md` — 商品入口改为指向 [[commodities]] / [[rare-commodities]]
- `wiki/trade-optimization.md` — 商品入口改为指向 [[commodities]] / [[rare-commodities]]
- `wiki/ships.md` — 增加 Fandom 描述性补充说明与相关页面链接
- `wiki/index.md`、`wiki/log.md` — 同步索引与日志
- `raw/ship/README.md` — 增加 Fandom 描述性补充章节

**数据口径与冲突处理**:
- Fandom 仅用于补充本地缺失的结构化目录和描述性字段；飞船速度、护盾、装甲、质量、跳跃、货舱等数值不导入，仍以 `raw/ship/` 的 EDSY 数据为准
- 工程改造数值、配方和工程师条件仍以 `raw/engineering-manifest-{1-5}.md`、`raw/engineers-database.md` 为准
- Type-7 仍以 EDSY 内部槽位/最大货舱为准；Fandom 和官方商店页的部分旧补丁数值不覆盖本地数据
- Fandom 缺失字段保留 `null` 或空数组，不反推、不猜测；`seats` 与 EDSY `crew`、`landingPad` 与 EDSY `class` 已逐船对照，本次 49 艘无冲突

**验证**:
- 商品 404 条、稀有商品 143 条、材料 146 条、飞船补充 49 条，全部 JSON 可解析
- 商品类型计数合计 404；材料类别计数 28+71+47=146；等级计数 27+29+37+30+23=146
- 关键值抽查：Gold GAP 47,610；Painite 53,016；Void Opals 135,214；Tritium 51,707；Meta-Alloys 195,453
- 飞船补充：49/49 找到 Fandom 页面；2 艘缺尺寸（Alliance Challenger、Caspian Explorer）；7 艘缺 Fandom 座位数（EDSY `crew` 可用）

## [2026-11-07] edsy-update | EDSY 数据刷新与飞船属性表全量重算

**操作类型**: 原始数据更新 + wiki 数据表重算

**数据来源**: EDSY `eddb.js`（Last-Modified 2026-10-21；旧存档 2026-04-28）

**修改文件**:
- `raw/ship/` — 48 → 49 艘；新增 **Anaconda Mk II**；同步 `_index.json`、`_by_class.json`、`_by_size.json`（兼容别名）、49 个单船 JSON、README
- `raw/module/` — 785 → 965 个变体，59 → 68 类；新增 AFMU、货架、客舱、精炼机、装甲包、模块包、行星车库、战机库、飞行辅助等 10 类；单文件改为保留完整 EDSY 字段
- `wiki/ships.md` — “完整飞船属性参考”由 28 艘扩至 49 艘，按 EDSY stock 配置重算护盾/装甲/默认货舱/最大货舱/最远-满载跳跃；新增“定位”“FSD”列
- `wiki/index.md`、`wiki/log.md` — 同步摘要与日志

**主要修正**:
- Panther Clipper Mk II 护盾 2245 → 245（旧表数量级错误）
- Panther Clipper Mk II 最大货舱按专用货舱 + Mk II 优化货架计为 1,238 t；Anaconda Mk II 按 6D Mk II 货架计为 750 t，与官方游戏口径一致
- 速度/助推改按默认推进器质量曲线计算（如 Anaconda Mk II 185/243、Panther 182/252）；跳跃改为“最远（仅 FSD 最大燃料）/满载（默认货舱装满+满油）”口径
- Type-7 最大货舱 502 t，已按官方 4.4.2.0 补丁的 +1 Size 7、+1 Size 6 内部槽核对；EDSY 的 `slotnames` 标签对少数再平衡船滞后，不影响以 `slots.internal` 为准的计算
- Python Mk II 货舱 96 → 8/96（旧表把最大货舱当成默认货舱；新表同时列出两者）
- Sidewinder/Eagle/Hauler 等小型船护盾、跳跃按最新 stock 数据更新
- 新增 Anaconda Mk II、Lynx Highliner 两艘新船；Caspian Explorer 等新船数据同步

**备份**: 旧版 raw 数据保存在 `raw/_archive/edsy-2026-04-28/`

**验证**: 49 个飞船 JSON、69 个模块类型文件（含 legacy `isbs`）全部可解析；wiki 属性表 49 行；模块总变体 965。

## [2026-08-03] glossary-fix | 基于审计报告修正术语表

**操作类型**: 术语表修正（依据 `audit/glossary-audit-2026-07-31.md`）

**修改文件**: `raw/glossary-zh-en.md`（515 → ~574 条术语；980 行）

**修正内容**:
- **🔴 15 项英文释义修正**: 材料交易比率 5:1→6:1/1:3、Jameson Base→Jameson Memorial、航母退役退款规则、Pulse Disruptor 归属 Felicia Winters、Guardian Hybrid PP/PD 性能方向、Volcanism 分类、PP 1.0 旧机制标注（CC/动乱/叛乱）等
- **🟡 90 项英文释义修正**: 冲突胜差旧机制、状态优先级、Boom/Bust 无上限时长、PMF 关闭时间口径、PP 六状态 Unoccupied 术语、Bi-Weave 充能速率、SCO 优化船清单补全、军衔序列补全、CG 非每周、Lakon/Zorgon 清单补 Mandalay/Corsair 等
- **重复条目清理（8 行删除）**: 表内 5 处（Shock Cannon/Remote Release Flechette/Enzyme Missile/Mining Lance/Mining Volley 重复行）+ §16 Cordial Cannon（与 §11 Concord Cannon 重复，官方拼写确认为 Concord Cannon）+ §31 Material Trader（与 §14 重复）；跨章节 8 组重复改为交叉引用标注（§8 FSD/§9 GFSD Booster/§10 SFN/§30 Achilles/§1 航母/§19 合成/§32 FSD注入/§28 AXCZ）
- **§13 飞船章节英文化**: 全 48 行英文释义列由中文改为英文（Small/Medium/Large combat/explorer/freighter...），MNV:? → MNV:0（Type-9/Type-10/Cutter），MLF:0 → MLF:—（Kestrel/Type-11/Lynx，EDSY 无数据）
- **增添缺失专有名词 67 条**（按分类插入）: 扩张/入侵/CZ/战斗债券/黑市/已失效状态、政府理念、殖民宣称费/殖民巨舰/搭桥/支援设施/前置条件/本地天体/专用港口、6 类天体、燃料罐/SCO FSD、探索扫描仪三档、增强/脉冲波异种扫描仪、进阶多管炮/制导导弹挂架/冲击水雷/Mk II 等离子冲击炮/拘束火箭/改良型采矿激光/改良版AX武器、深度充能/超导线圈/热扩散/轻量化/科技经纪商、消音器/音频掩蔽/Vista Genomics/能量连接工具、忠诚等级/无主星系/扩张中星系/势力专属模块/控制半径、侵入停机坪/全能警探/SAS/拘留中心、重叠热区、首次发现、航母维护费/航母跳跃、Thargoid 侦察机/泰坦级母舰/Orthrus、银河合作社/误跳、守护者战机/守护者材料/方尖碑/巨石网络、反异形损伤、联合作战/走私/掠夺任务、4 类信号源、资本舰、晶体碎屑/树皮堆、扩容弹药/地面合成、CQC 军衔

**约束遵守**: 中文术语列与中文释义列**未修改**（3 处中文列残留错误——材料交易 5:1、"心跳(Hear)"×2——按用户指示保留，修改意见在审计报告中）

**验证**: 表格结构完整（无列数异常行）、33 章编号连续、英文列无旧错误残留、重复条目复检通过

## [2026-07-31] glossary-audit | 术语表全量独立审核（33章 515条）

**操作类型**: 术语表专项审核（只读，按用户指示暂不修改术语表）

**审核报告**: `audit/glossary-audit-2026-07-31.md`

**方式**: 9 个并行审核 agent 分章逐条审核（A1-A9，全部只读）。信源优先级：本地 raw 英文资料（EDSY 模块库 785 变体 / EDSY 52 艘飞船 JSON / 官方英文补丁说明 / 殖民手册 / BGS 指南 / game_lore / engineers-database / steam-guide）→ ED Fandom → 官方 → Inara → EDSY/Coriolis

**审核结果**: 515 条中 ✅408（79%）/ 🟡90 / 🔴15

**🔴 主要发现**:
- **PP 1.0 旧机制残留（3处）**: Command Capital/动乱/叛乱 在 PP 2.0 已移除（行566/578/579）
- **重复条目（15组）**: 表内 5 处（Shock Cannon/Flechette/Enzyme/Mining Lance×2）+ 跨章节 10 组（FSD/守护者FSD助推器/SFN/Achilles Aerospace/Concord Cannon/材料交易商等）
- **事实错误**: 材料交易比率 5:1→实际 6:1/1:3（行526/845）、Jameson Base→Jameson Memorial（行878）、航母退役服务费不退→实为全退（行663）、Pulse Disruptor 归属 Yuri Grom→Felicia Winters（行430）、Guardian Hybrid PP/PD 三项对比方向颠倒（行300/301）、Outpost "Criminal"→Pirate（行190）、Volcanism 分类错误（行251）
- **过时数据**: Security -10%→-20%（Patch 4.2.2.0）、冲突胜差 5%/3% 为 3.3 前旧机制、航母关税固定 25% 已废止（U11）
- **拼写核实**: Concord Cannon 官方拼写确认（EDSY + 官方繁中"協和砲"）；"心跳(Hear)"→"Heart"（行360/679）
- **结构问题**: §8 核心模块缺 Fuel Tank、§13 大型缺 Panther Clipper Mk II、§13 英文释义列未英文化（47行）、行422-435 分类错误、事件状态分节错误

**建议新增 ~60 条**（含 Expansion/Invasion/CZ/Combat Bond、Loyalty Rank/Unoccupied System、Thargoid Scout/Titan、Trespassing、Vista Genomics、Wing Mission、Panther Clipper Mk II 等），全部草案见审计报告

**中文释义**: 约 70 条修改意见已全量记录于报告（未改动原文）

**后续联动项**: wiki/fsd-technology.md 世代计数矛盾、engineers-database.md Jameson 站名、CLAUDE.md 建材比例三处数值统一

## [2026-07-31] lint | 健康度检查 R3

**操作类型**: Lint（健康度检查）

**审计报告**: `audit/health-check-2026-07-31.md`

**修正项 (10项)**:
- **锚点精确化 (6处)**: engineering#odyssey-地面工程改造→#地面套装与武器-Odyssey(2处)、#合成系统→#合成系统-Synthesis、engineering#mercgear--merc-coins-改造项目→#地面套装与武器-Odyssey、factions#海军军衔→#海军军衔-Naval-Rank、colonization#殖民地与-powerplay-整合→#殖民地与-PowerPlay-整合
- **孤立页面修复**: [[fsd-technology]] 入站 0→3（ship-operations/engineering/ships 补交叉引用）
- **低入站修复**: [[mining]] 入站 2→4（trade-optimization/engineering 补链接）
- **编码修复**: log.md "公��"→"公式"

**验证结果**: 0 断裂链接、0 断裂锚点、0 孤立页面、0 编码错误、0 内容矛盾；术语表 621 行覆盖 R2 全部 8 条建议术语，抽查 10 条翻译全部准确；R2 遗留 3 项修正全部确认。

**待改进**: new-player-guide.md 独立来源章节（🟡 P2）

## [2026-07-24] restructure | 术语表全面重构：四列格式+全量舰船模块扩充

**操作类型**: 术语表完全重构

**更新文件**: `raw/glossary-zh-en.md`
**关联更新**: [[index]]

**重构内容**:
- **格式变更**: `|中文|English|游戏内释义|审核|` → `|中文|英文|中文释义|英文释义|`，移除审核追踪列
- **章节重编**: 25个连续编号章节（一→廿五），消除原有编号跳跃（原十六→十八→二十→二十二→二十四→二十五）
- **消除重复**: 整合碎片化内容——AX（原§二十+§二十四）、航母（原§一+§二十二）、守护者科技（原§八+§十五）、高跳/低跳（原§八+§十六）
- **FTL技术独立**: 超光速引擎技术演进（§廿二）从原"飞船系统"分离为独立章节
- **舰船模块全量扩充**: 
  - §八 核心内部模块 8条（动力装置/推进器/FSD/生命维持/动力分配器/传感器/燃料箱/船体装甲）
  - §九 可选内部模块 40+条（护盾与防护7条/守护者模块4条/功能设备12条/无人机控制器13条）
  - §十 功能模块(Utility) 14条（含AX功能模块4条）
  - §十一 武器与采矿工具 28条（激光3/动能5/爆炸7/采矿6/AX武器6）
  - §十二 舰载战斗机 4条
- **飞船型号填充**: §十三 45艘可玩飞船（小型15/中型20/大型10），含SCO优化标注
- **新章节**: §廿三 守护者科技 / §廿四 军衔与声望 / §廿五 工具与社区

**术语表条目**: ~400+条（重构前~340条），全量英文释义与中文翻译
**验证**: 消除7+重复条目、修复~10分类错误、全章节编号连续

## [2026-07-24] ingest | FSD超光速引擎技术演进史 + High/Low Wake翻译方案

**操作类型**: Wiki扩充 + 背景资料更新

**创建页面**: [[fsd-technology]]
**更新页面**: [[index]], `raw/game_lore.md`
**暂存方案**: `.stashed_ideas/translation-high-low-wake.md`

**FSD技术演进史**:
- lore文件新增第十三章——完整五代超光速引擎演进（世代飞船→早期超空间引擎→Faraway/Quirium→Type 2b→FSD→SCO FSD）
- 新建 wiki 实体页 `fsd-technology.md`：FSD双模式、跳跃距离加成、SCO过充、恒星禁区逃生、全世代对比表
- 核心技术细节：Quirium配方3174年丢失、Type 2b云尾追踪问题、FSD逆向工程自Thargoid捕获船舰、SCO逆向工程自Titan Taranis残骸（3310年Achilles Aerospace）
- 新增术语：Quirium、Faraway Jump、Type 2b、SCO FSD、Achilles Aerospace、Witch-space等

**High/Low Wake翻译方案（暂存）**:
- 推荐动作译法：高跳（High Wake）/ 低跳（Low Wake）
- 推荐信号译法：高跳尾流（High Wake Signature）/ 低跳尾流（Low Wake Signature）
- Wake Scanner → 尾流扫描仪
- 待后续统一实施，详见 `.stashed_ideas/translation-high-low-wake.md`

**关键要点**: 超光速引擎的两次真正革命均源于Thargoid逆向工程；FSD最被低估的突破是超巡航（系内FTL）；SCO开启了第二次异形逆向工程时代。

## [2026-07-23] audit-fix | 根据 /comp 审计结果修正 wiki 页面

**操作类型**: 审计驱动的批量修正

**审计报告数**: 24份独立审计 (详见 `raw/audit20260723/`)

**修正概要**:
- **关键修正 (8项)**: 添加Cordial声望层级(bgs/factions/influence-management)、殖民派系分布6%→7%(colonization/factions)、T1行星港口停机坪Large→Medium(facilities/colonization)、犯罪前哨站经济类型(facilities)、经济"保护"规则重写(economy-types/strong-weak-links/colonization-planning)、修正值叠加规则(economy-types)、航母快速装载法移除(trade-optimization)、蚕食配对标记(colonization-planning)
- **重要修正**: BGS公式社区推导声明、扩张税3.2%/天、人口6x→4.2x澄清、SCO引擎缺点、势力玩法2.0模块非专属、系统状态政府分类(邦联→社会类)、戒严对策(债券→赏金券)、政变为社区术语、探索数据非"无法反制"、承包商利润率修正
- **工具/URL修正**: Novaforce→sinc.science、Coriolis→coriolis.edcd.io、EliteBGS休眠警告、Remlok过时警告
- **CLAUDE.md更新**: 核心数据速查修正

**创建页面**: 无
**更新页面**: bgs, factions, influence-management, colonization, facilities, economy-types, strong-weak-links, colonization-planning, trade-optimization, powerplay, system-states, ship-operations, population, tools-and-resources, bgs-manipulation, CLAUDE.md
**关键要点**: 24份独立审计报告82%确认率，8项需立即修正，5项细微偏差。主要问题集中在社区反推公式的确定性陈述、经济系统"自动保护"的误解、以及少量硬编码数值错误。

## [2026-07-20] ingest | Steam 新手图文教学 2026 版

- 创建页面: [[source-ed-steam-beginner-guide]], [[new-player-guide]], [[ship-operations]], [[odyssey]], [[engineering]], [[mining]], [[tools-and-resources]]
- 更新页面: [[index]], [[ships]]
- 关键要点: 导入零基础新手教学（60+章、511张图），填补 wiki 的基础操作层空白。与现有的殖民/BGS 深度内容形成入门→进阶→专业三级知识结构。
- 与已有知识的关联: **补充**——现有wiki无基础操作/工程/采矿/地面玩法/工具汇总页面
- 归档位置: `raw/steam-guide-2026/` (HTML + 511 images + IMAGE-MAP)
- 流程改进: 将 Ingest 流程细化为五阶段（归档→分析→摘要→创建实体→索引与日志），已固化到 CLAUDE.md

---

## [2026-07-20] lint-compare | raw 源文件 vs wiki 内容全面对比

**操作类型**: Lint（深度对比检查）

**对比范围**: 
- `raw/精英：危险殖民手册V1.0.md` (2225行) vs wiki 殖民相关 12 页
- `raw/ED-BGS指南.md` (2091行) vs wiki BGS 相关 10 页

**对比方法**: 逐章对照 raw 源文件查询 wiki 对应页面，记录缺失、简化、矛盾之处

### 发现概要

**严重缺失 (源文件完整章节未覆盖)**:
1. 殖民手册第5章完整服务启用条件表 → `facilities.md` 高度简化
2. 殖民手册第8章星系统计数据六大属性详述 → wiki 仅覆盖安全值，缺财富值/生活质量/发展值/科技值/幸福度
3. 殖民手册第13章星系得分与CR奖励 → wiki 无覆盖
4. BGS指南"快速赚取信用币"章节 → wiki 无覆盖
5. BGS指南"犯罪与惩罚"全章 → wiki/security.md 覆盖不完整（缺ATR系统、恶名度机制详述）
6. BGS指南"活动状态详解"25+状态 → wiki/system-states.md 仅简短描述
7. BGS指南"势力玩法2.0"战略分析 → wiki/powerplay.md 仅89行
8. BGS指南"撤退关键日"全天倒计时 → wiki/expansion-strategy.md 缺撤退详述

**中等缺失 (重要细节未纳入)**:
9. 殖民手册独占期精确计时 → wiki 已覆盖
10. 殖民手册命名/自定义/内饰/拆除规则 → wiki 简化
11. 殖民手册FAQ → wiki 无
12. BGS指南"大宗交易惩罚/卡特级税" → wiki/trade-optimization.md 无
13. BGS指南"航母快速装载法" → wiki 无
14. BGS指南"无政府主义派系特殊维护" → wiki 无
15. BGS指南"入侵规则" → wiki/expansion-strategy.md 缺
16. BGS指南"政变机制" → wiki/conflict-management.md 简略
17. BGS指南"探测停运派系五步法" → wiki/diplomacy.md 无
18. BGS指南"扩张立方体√3公式" → wiki/expansion-strategy.md 缺
19. BGS指南详细飞船配置(采矿船、SCO引擎等) → wiki/ships.md 简略
20. BGS指南"BGS必备工具"完整列表 → wiki 无专门页面

**轻微简化 (精华内容丢失)**:
21. 殖民手册案例研究1&2（理想精炼/农业星系）→ wiki/colonization-planning.md 仅总结
22. BGS指南"阴阳模型"深度解析 → wiki/bgs-manipulation.md 仅提及
23. BGS指南Inara隐私设置步骤 → wiki 无
24. BGS指南"开放/私密组/单机"社区规范 → wiki 无
25. 殖民手册附录A高级策略(翻转经济、刷T3 CP、嵌套港口) → wiki 部分覆盖

**内容矛盾**: 0处（所有数据点均一致）

**断链**: 0个（所有 wikilink 均有对应页面）

**孤立/低入站页面**: 
- `trade-optimization.md` (6入站)
- `ships.md` (5入站)
- `powerplay.md` (7入站)
- `system-states.md` (7入站)

### 建议补充的新页面
- [[fleet-carriers]] — 12页提及
- `conflict-zones` — 3页提及（未建页）
- `crime-and-punishment` — 多页提及但分散（未建页）
- [[tools-and-resources]] — 第三方工具汇总
- [[engineering]] — 飞船改造系统
- [[mining]] — 采矿作为BGS活动
- `anarchy-factions` — 无政府主义派系特殊机制（未建页）

### 待补充到已有页面的关键数据
详见对比报告中的 ~40 项缺失条目

---

## [2026-06-09] lint | 知识库健康检查与修复

**操作类型**: Lint（维护检查）

**发现的问题**:
1. **1个断链**: `log.md` 中 `[[双向链接]]` 被误解析为 wikilink → 已修复为纯文本
2. **4个入站链接稀疏页面**: population(1)、ships(1)、powerplay(2)、security(3) → 已补充
3. **11处缺失交叉引用**: 分布在9个文件中 → 已全部补充

**修复详情**:
- `log.md`: 断链修复
- `economy-types.md`: +[[population]]
- `facilities.md`: +[[population]]
- `colonization-planning.md`: +[[population]], +[[ships]]
- `bgs-manipulation.md`: +[[population]], +[[security]]
- `colonization.md`: +[[ships]], +[[bgs-manipulation]]
- `conflict-management.md`: +[[security]]
- `diplomacy.md`: +[[security]], +[[powerplay]]
- `expansion-strategy.md`: +[[powerplay]]

**验证结果**: 无断链，所有页面入站链接数显著改善。无内容矛盾。

**可考虑的后续改进**: 创建 [[fleet-carriers]] 舰队航母专属页面（8个页面提及）；创建 `conflict-zones` 冲突区域页面（2个页面提及，未建页）。

---

## [2026-06-09] init | LLM-WIKI 初始化

**操作类型**: 初始化

**描述**: 基于 `raw/` 目录中的两份精英：危险指南资料，从零构建新的 LLM-WIKI 知识库。

**原始资料**:
- `raw/ED-BGS指南.md` — 精英：危险全面背景模拟指南（2025版 V3.0），338KB
- `raw/精英：危险殖民手册V1.0.md` — 精英：危险殖民手册中文翻译版，2226行

**创建的页面**:
- 资料摘要页: [[source-ed-colonization-guide]], [[source-ed-bgs-guide]]
- 实体页: [[colonization]], [[bgs]], [[economy-types]], [[facilities]], [[strong-weak-links]], [[system-states]], [[factions]], [[ships]], [[population]], [[security]], [[powerplay]]
- 概念页: [[colonization-planning]], [[bgs-manipulation]], [[influence-management]], [[conflict-management]], [[expansion-strategy]], [[trade-optimization]], [[diplomacy]]
- 基础设施: [[index]], log.md, CLAUDE.md

**总计**: 20个wiki页面 + 1个CLAUDE.md schema文件

**备注**: 旧有 wiki（机械工程/CAD 主题）已清除。新 wiki 聚焦于精英：危险游戏的殖民与 BGS 两大核心系统。所有页面间已建立双向链接交叉引用网络。

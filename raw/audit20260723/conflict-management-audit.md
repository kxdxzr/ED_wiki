# Audit Report: conflict-management.md
## Search date: 2026-07-20
## Source material benchmarked against: 《精英：危险》全面背景模拟指南 (2025版 V3.0) by Cmdr Purrfect

---

### Claim 1: War duration 4-7 days
> "War lasts 4-7 days" / "战争通常持续4-7天"

- **English search**: `Elite Dangerous BGS war duration 4 7 days` → **CONFIRMED**
- **Chinese search**: `精英危险 BGS 战争 持续时间 4-7天` → **UNVERIFIABLE** (no relevant Chinese results)
- **Source guide (V3.0)**: Line 1264 -- "一场战争最短会持续 4 天，但最长也只会拖到 7 天". State duration table (line 1785): War/Civil War = Pending 1 day, Duration 4-7 days, Cooldown 1 day.
- **Web sources**: Novaforce BGS Guide confirms 4-7 day range; one source notes earlier BGS versions allowed up to 28-day max wars (possibly old/invasion data).
- **Verdict**: **CONFIRMED**. The 4-7 day range is correct per the authoritative V3.0 (2025) guide. Note: some older sources mention a 28-day maximum -- this may reflect pre-V3.0 behavior or special invasion-type conflicts.
- **Action**: None required.

---

### Claim 2: War trigger -- influence gap <5%
> "两个派系影响力水平接近（通常差距<5%）" / "Two factions must have influence within ~5% to trigger conflict"

- **English search**: `Elite Dangerous BGS conflict trigger influence threshold 5 percent` → **CONTRADICTED**
- **Chinese search**: `精英危险 冲突触发 影响力 5% 阈值` → **UNVERIFIABLE** (Chinese wiki mentions 70% threshold, which refers to a different mechanic)
- **Source guide (V3.0)**: Line 1231 -- conflicts trigger via **influence crossover** (one faction's influence rises to match/overtake another), NOT by being within any fixed proximity band. The 5% figure is the **victory margin** for wars (winner must lead by 5% to win), not the trigger condition.
- **Web sources**: Multiple authoritative BGS players explicitly state: "It's the crossover specifically that triggers the conflict — you can hang around 1% below them for months without it doing anything" and "If your BGS guide is telling you that proximity rather than crossover is what causes conflicts, you should throw it away."
- **Verdict**: **CONTRADICTED -- significant error**. The trigger is influence crossover (one faction's influence attempting to pass another), not a <5% proximity gap. The 5% number refers to the War victory margin, not the trigger condition. Additionally, both factions must be above ~7% influence for conflicts to go pending.
- **Action**: **REQUIRED**. Rewrite the trigger condition to describe influence crossover, not proximity. Add a note about the 7% minimum threshold. Move the 5% reference to the victory-margin section.

---

### Claim 3: Election duration 3-5 days
> "Elections last 3-5 days" / "选举持续通常3-5天"

- **English search**: `Elite Dangerous BGS elections duration 3 5 days` → **PARTIALLY CONTRADICTED**
- **Chinese search**: `精英危险 选举 持续 3-5天` → **PARTIALLY CONTRADICTED** (one source said "minimum 3 days")
- **Source guide (V3.0)**: Line 1298 -- "一场选举最短可能会在分出胜负后的 4 天匆忙结束，但在双方胶着的情况下最长也不会超过 7 天". State duration table (line 1784): Elections = Pending 1 day, Duration 4-7 days, Cooldown 1 day.
- **Web sources**: One guide mentions a 3-day countdown followed by 4-5 day active period (total 7-8 days with pending). A Steam discussion says "minimum of 3 days."
- **Verdict**: **PARTIALLY INACCURATE**. The authoritative V3.0 guide states elections last **4-7 days** (same range as wars), not 3-5 days. The "3 days" figure from some community sources likely refers to the minimum **active** phase in earlier BGS versions. Current (V3.0, 2025) data is 4-7 days active with 1-day pending and 1-day cooldown.
- **Action**: **REQUIRED**. Change "3-5天" to "4-7天" to match the current authoritative source.

---

### Claim 4: Coup triggered at >60% influence
> "非控制派系影响力被极其猛烈地推高，突破60%红线时自动触发" / "Non-controlling faction reaching >60% triggers a coup"

- **English search**: `Elite Dangerous BGS coup 60 percent influence trigger` → **CONFIRMED**
- **Chinese search**: `精英危险 政变 60%影响力 触发` → **UNVERIFIABLE** (Chinese wiki mentions 70% instead, likely a different/outdated threshold)
- **Source guide (V3.0)**: Line 1292 -- "它的影响力被极其猛烈地一路推高，并最终突破了极为夸张的 60% 这一绝对红线的时候，就会自动触发一个极其特殊的'闪击战'冲突类型，也就是俗称的政变"
- **Web sources**: Multiple forums confirm: "A non-ruling faction over 60% should generate a coup with the ruler, and on victory, give the winner the ruling station and the system." Prerequisites: neither faction can be in another active/pending conflict.
- **Verdict**: **CONFIRMED**. The 60% threshold is correct per both the source guide and community documentation.
- **Action**: None required.

---

### Claim 5: Coup from retreat <2.5% to >60%
> "在撤退状态下将影响力从<2.5%猛推至>60%" / "Pushing from retreat state (<2.5%) to >60% triggers coup"

- **English search**: `Elite Dangerous retreat coup strategy 2.5 to 60 percent` → **UNVERIFIABLE** (no direct web results)
- **Chinese search**: `精英危险 撤退 政变 2.5% 60% 策略` → **UNVERIFIABLE** (no relevant results)
- **Source guide (V3.0)**: Line 1493 -- explicitly confirms this strategy: "从活跃期的第一天开始，就将你的派系推向一个史无前例的巨量助推，让它一路直接从撤退的深渊狂飙突进 60% 甚至更高，从而直接点燃那场万钧的、高悬于星系控制派系头顶的'政变'风暴". Also line 1292: being in retreat state and assetless enables coup approach.
- **Web sources**: No independent web confirmation found for this specific combination strategy. It appears to be an advanced tactic documented primarily in the V3.0 guide.
- **Verdict**: **CONFIRMED** (from authoritative source guide). The retreat-to-coup strategy is explicitly documented in the V3.0 guide as a valid path. However, it is a high-risk, advanced tactic.
- **Action**: None required, but consider adding a citation to the source guide.

---

### Claim 6: No diminishing returns in war/elections
> "没有收益递减——多多益善" / "War and election efforts have no diminishing returns"

- **English search**: `Elite Dangerous BGS war elections no diminishing returns` → **PARTIALLY CONTRADICTED**
- **Chinese search**: `精英危险 战争 选举 收益递减 无` → **PARTIALLY CONTRADICTED** (one source mentions combat bond contribution cap)
- **Source guide (V3.0)**: Section on transactional BGS (line 63-65 in TOC) discusses that BGS counts actions per-transaction -- many small hand-ins are far more effective than one large hand-in. This IS a form of diminishing returns. However, within the specific context of war daily wins, winning more CZs always helps (no cap on CZ wins).
- **Web sources**: While more CZ wins always help, individual combat bond transactions have effective caps -- turning in 10M Cr in 10 transactions of 1M each produces ~10x the BGS effect of turning in 10M Cr in one transaction. A source mentions "cap on how many bonds you can contribute before it maxes out."
- **Verdict**: **MISLEADING / NUANCED**. The claim is correct in the narrow sense that winning more CZs and submitting more bonds always helps win the day, but it ignores the critical transactional mechanic: MANY SMALL transactions are dramatically more effective than ONE LARGE transaction. A player turning in 11 small bond batches can beat 10 players each turning in 1 large batch. The wiki should clarify this or risk giving players inefficient advice.
- **Action**: **RECOMMENDED**. Add a note about the transactional nature of BGS effort (many small hand-ins > one big hand-in) and clarify that while there's no hard cap on daily wins, efficiency varies dramatically.

---

### Claim 7: Post-conflict +1.5%/-1.5% influence
> "获胜方 +~1.5%影响力，失败方 -~1.5%" / "Winner +1.5%, loser -1.5% after conflict"

- **English search**: `Elite Dangerous BGS post conflict influence shift 1.5 percent` → **CONFIRMED**
- **Chinese search**: `精英危险 冲突后 影响力 变化 1.5%` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: Line 1280 -- "胜利一方还会因为这场胜利直接额外收获大约 1.5% 的绝对影响力，而失败方则会相应地直接损失大约 1.5% 的影响力". Line 1318 confirms same for elections.
- **Web sources**: Multiple BGS guides corroborate: "the winning faction gains approximately +1.5% influence and the losing faction drops by about -1.5%."
- **Verdict**: **CONFIRMED**. The ~1.5% figure is documented in both the source guide and community resources.
- **Action**: None required.

---

### Claim 8: Last day bonds convert to extra security influence
> "最后一天上交的战斗债券/任务/赏金转化为战后额外治安影响力" / "Last day bonds become extra security influence beyond base +-1.5%"

- **English search**: `Elite Dangerous BGS last day combat bonds security influence` → **CONFIRMED**
- **Chinese search**: `精英危险 最后一天 战斗债券 安全影响力` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: Line 1283 -- "所有用于作为平局决胜因子的战斗债券、战斗类任务完成和赏金兑换...会被作为一份'战后额外增加的治安影响力'在战争结束后的一天内发放". Also explicitly states it's possible to lose the war but still gain more influence than the winner by outworking them on the last day.
- **Web sources**: Confirmed: "submitting tie breaker bonds and combat missions on the last day can push your faction higher than the base 1.5% gain" and "you can lose the war and still end up with higher influence."
- **Verdict**: **CONFIRMED**. The mechanics are correctly described.
- **Action**: None required.

---

### Claim 9: Odyssey settlements independent of wagered asset
> "奥德赛定居点独立于押注资产——在特定定居点累积更多地面战胜场的一方获得该定居点" / "Ground CZ wins at settlements determine settlement ownership independently"

- **English search**: `Elite Dangerous Odyssey settlements conflict ground CZ ownership` → **CONFIRMED**
- **Chinese search**: `精英危险 奥德赛 定居点 冲突 地面CZ 归属` → **PARTIALLY SUPPORTIVE** (Chinese results discuss ground CZ mechanics but not the independence rule explicitly)
- **Source guide (V3.0)**: Line 1284 -- "不论该星系发生了什么级别的战争，不论谁最终在系统判定上赢得了这场总战争...在这个特定的定居点上，哪一边的派系在我们刚刚经历过的这7天的战争进程中，累积地取得了更多的该点'局部地面战'的胜利，那么等到战争结束尘埃落定的那一刻，这个独立的定居点的最终所有权就将交给哪一方"
- **Web sources**: Frontier Forums confirm: settlement ownership is resolved per-settlement, not based on overall war outcome. "It's possible to lose the overall war but still flip individual Odyssey settlements." Exception: if a settlement is listed as the formally "contested" asset, it follows the overall war result instead.
- **Verdict**: **CONFIRMED** with nuance. Settlements are independently resolved UNLESS they are the formally contested/wagered asset. The wiki correctly captures the independence rule.
- **Action**: Optional -- add the exception that if a settlement IS the wagered asset, it follows the overall war result.

---

### Claim 10: 1-day cooldown after conflict
> "战争结束后1天强制冷却保护" / "There is a 1-day cooldown after conflict ends"

- **English search**: `Elite Dangerous BGS conflict cooldown 1 day` → **CONFIRMED**
- **Chinese search**: `精英危险 冲突 冷却 1天` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: Line 1286 -- "一场战争结束后必定会立刻进入一个短暂但无比重要的仅有一天的'冷却'（cool down）保护期". State duration table (lines 1784-1785): Both War/Civil War and Elections have 1-day cooldown.
- **Web sources**: Multiple guides describe a "dead day" (Day 8 of a 7-day conflict) that serves as cooldown. Some sources show the cooldown as 0 days for War/Civil War in their tables -- this discrepancy may reflect different BGS versions. The authoritative V3.0 guide clearly states 1 day for both.
- **Verdict**: **CONFIRMED**. Per the V3.0 (2025) source guide, both war and election cooldown is 1 day.
- **Action**: None required.

---

### Claim 11: Daily tick order -- conflict -> state -> effort
> "每日结算顺序: 1.首先结算冲突结果 2.然后结算状态结果 3.最后分配玩家努力值" / "Conflict results resolve first, then states, then player effort"

- **English search**: `Elite Dangerous BGS daily tick order conflict state effort` → **CONTRADICTED**
- **Chinese search**: `精英危险 每日结算 顺序 冲突 状态 努力` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: No explicit section on daily tick ordering found in the TOC mapping. The guide describes tick mechanics but doesn't provide a numbered processing order.
- **Web sources**: Community documentation consistently describes the tick order as: **1) Influence recalculation (player effort)** -- all player actions tallied and new influence percentages calculated, **2) State bucket evaluation** -- state-specific thresholds checked, **3) Conflict resolution / asset transfers** -- war/election daily wins decided and asset transfers executed, **4) State transitions** -- pending states become active, active states end.
- **Verdict**: **CONTRADICTED**. The wiki reverses the order. Based on community documentation, player effort (influence recalculation) happens FIRST, then state evaluations, and conflict resolution comes LATER in the tick cycle. The wiki's ordering (conflict first, state second, effort last) is incorrect.
- **Action**: **REQUIRED**. Rewrite the daily tick order to reflect: (1) player effort/influence recalculation, (2) state bucket evaluation, (3) conflict resolution and asset transfers, (4) state transitions.

---

### Claim 12: Controlling asset always last
> "控制资产总是最后一个被转移" / "The controlling station/asset is always the last one transferred"

- **English search**: `Elite Dangerous BGS asset transfer controlling station last` → **CONFIRMED**
- **Chinese search**: `精英危险 资产转移 控制资产 最后` → **UNVERIFIABLE** (no relevant Chinese results)
- **Source guide (V3.0)**: Controls discussion at line 361: "控制资产通常是距离主A恒星最近且规模最大的太空港". The conflict section implies the controlling asset is the most valuable and transferred when the controller loses.
- **Web sources**: "If the system controller loses the conflict, the transferred asset is always the controlling station (the one that governs the system)." The most valuable asset is transferred first in earlier conflicts; the controlling station is transferred only when the controller finally loses a conflict (making it effectively the last asset a controller can lose).
- **Verdict**: **CONFIRMED**. The controlling asset is indeed the last one a faction can lose -- it's the most valuable asset and only transferred when the controlling faction loses a conflict.
- **Action**: None required.

---

### Claim 13: War type depends on government types
> "战争(WAR): 双方政府类型不同 / 内战(CIVIL WAR): 双方政府类型相同" / "War vs Civil War determined by matching/different government types"

- **English search**: `Elite Dangerous war civil war government type difference` → **CONTRADICTED**
- **Chinese search**: `精英危险 战争 内战 政府类型 区别` → **CONTRADICTED** (Chinese wiki shows different classification)
- **Source guide (V3.0)**: Lines 1233-1262 provide the definitive answer:
  - **War vs Election** is determined by government ETHOS matching: same ethos category = Election, different categories = War/Civil War, Anarchy always = War (Conflict Rules Table, lines 1251-1256)
  - **War vs Civil War** is determined by HOME SYSTEM: both factions native to same system = Civil War; at least one from another system = War (line 1262: "而'内战'则特指那些共享同一个母星系，但在理念上属于会走向战争的类型的派系之间爆发的冲突")
- **Web sources**: "Civil War occurs when both factions are native to the system; War occurs when at least one is non-native." Government type categories determine War/Civil War vs. Election, not War vs. Civil War.
- **Verdict**: **CONTRADICTED -- significant error**. The wiki conflates two separate mechanics. Government type (ethos) determines whether the conflict is a combat conflict (War/Civil War) or a peaceful one (Election) -- NOT whether it's War vs Civil War. War vs Civil War is determined by whether the factions share the same home system. The wiki's claim that "双方政府类型相同→内战" is wrong; same government ethos actually leads to ELECTIONS, not Civil War.
- **Action**: **REQUIRED**. Completely rewrite the War/Civil War classification:
  - War: combat conflict where at least one faction is non-native to the system
  - Civil War: combat conflict where both factions are native to the same system
  - Election: peaceful conflict where both factions share the same government ethos category (neither is Anarchy)
  - Include the Conflict Rules Table from the source guide showing which ethos combinations produce War vs Election

---

### Claim 14: Draw -- both keep assets, influence unchanged
> "平局: 双方保留各自资产，影响力基本不变" / "Tie results in both keeping assets and no influence change"

- **English search**: `Elite Dangerous BGS conflict draw result assets influence` → **CONFIRMED**
- **Chinese search**: `精英危险 冲突 平局 资产 影响力` → **UNVERIFIABLE** (no relevant game results)
- **Source guide (V3.0)**: Line 1282 -- "双方各自压在赌桌上的资产将继续维持战争开始前的归属现状。战争结束后，两个派系之间的影响力数值也几乎不会有任何过于明显的变化"
- **Web sources**: Multiple sources confirm: "No assets change hands... influences remain close to even... a new conflict will trigger shortly after."
- **Verdict**: **CONFIRMED**. Draw mechanics correctly described.
- **Action**: None required.

---

### Claim 15: No combat during elections
> "选举期间绝对不要进行战斗活动（赏金、债券、暴力任务=不计入任何贡献）" / "Combat activities count for nothing during elections"

- **English search**: `Elite Dangerous elections no combat bounties bonds` → **CONFIRMED**
- **Chinese search**: `精英危险 选举 禁止战斗 赏金 债券` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: Line 1300 -- "绝对不要去做任何涉及暴力、上缴赏金、上缴战斗债券等纯战斗性质的活动，因为在选举期间，它们被设定为'完全不计入任何贡献'"
- **Web sources**: "Elections are NOT influenced by combat bounties or bonds... combat actions have zero effect during elections."
- **Verdict**: **CONFIRMED**. Combat activities count for nothing during election periods.
- **Action**: None required.

---

### Claim 16: Smuggling valid during elections with black market
> "走私（前提是你控制着设有黑市的空间站）" / "Smuggling counts during elections if you control a station with black market"

- **English search**: `Elite Dangerous elections smuggling black market valid` → **PARTIALLY CONTRADICTED** (one forum thread claimed influence is locked during elections, making smuggling ineffective)
- **Chinese search**: `精英危险 选举 走私 黑市 有效` → **UNVERIFIABLE** (no relevant game-mechanic results)
- **Source guide (V3.0)**: Line 1313 -- "走私（对，你没看错）：这也是一种有效的平局决胜因子！但这前提是，你也必须得控制着该星系内某个开设了黑市服务的空间站"
- **Web sources**: One Frontier Forums discussion claimed influence is "locked" during elections the same as wars, making black market actions ineffective. However, the authoritative V3.0 guide explicitly lists smuggling as a valid tie-breaker factor during elections, with the caveat that you must control a station with a black market.
- **Verdict**: **CONFIRMED** (as a tie-breaker, per authoritative source). Smuggling is listed as an election tie-breaker in the V3.0 guide, but note: (1) it only matters as a tie-breaker (when election task counts are equal), (2) you MUST control a station with a black market in that system. Some community sources disagree, but the V3.0 guide is the most comprehensive and recent authority.
- **Action**: Optional -- clarify that smuggling is a tie-breaker factor only (not a primary win condition), and emphasize the controlling-a-black-market prerequisite.

---

### Claim 17: Retreat threshold <2.5%
> "撤退阈值<2.5%" / "Faction retreat threshold is below 2.5% influence"

- **English search**: `Elite Dangerous BGS retreat threshold 2.5 percent` → **CONFIRMED**
- **Chinese search**: `精英危险 撤退 阈值 2.5%` → **UNVERIFIABLE** (no Chinese results)
- **Source guide (V3.0)**: Line 1470 -- "当...影响力...被永久性地压低到了低于 2.5% 的生存最低红线以下". State duration table (line 1800): Retreat = Pending 1 day, Duration 6 days, Cooldown 1 day, daily -2 influence penalty.
- **Web sources**: Multiple BGS guides confirm: "Retreat is triggered when a non-native minor faction drops below 2.5% influence." Faction must be above 2.5% on the final day to survive.
- **Verdict**: **CONFIRMED**. The 2.5% threshold is correct.
- **Action**: None required.

---

### Claim 18: Tie-breaker -- CZ wins first, then all combat efforts except courier/salvage
> "首要指标: 谁赢得更多CZ实例 / 平局决胜: 击杀敌舰任务、战斗债券、战斗赏金、暗杀任务、战斗类即时场景 / 战时战略快递和打捞回收任务不计入战斗贡献" / "CZ wins primary; tie-breaker includes kills, bonds, bounties, assassinations, combat scenarios; courier and salvage excluded"

- **English search**: `Elite Dangerous war tie breaker CZ combat bonds bounties assassinations courier salvage` → **CONFIRMED**
- **Chinese search**: `精英危险 战争 平局决胜 CZ 战斗债券 暗杀` → **PARTIALLY SUPPORTIVE** (Chinese results discuss combat bonds but not full tie-breaker details)
- **Source guide (V3.0)**: Lines 1266-1275 provide the full list. CZ wins are primary; tie-breakers include: kill missions, combat bonds, bounties, assassination missions, combat scenarios. Explicitly excluded: "战时战略性快递任务" (strategic courier) and "战时打捞回收任务" (salvage).
- **Web sources**: BGS guide confirms the same list: bonds count, bounties count, kill missions count, assassination missions count, installation combat scenarios count. Courier and salvage missions are explicitly excluded as non-combat.
- **Verdict**: **CONFIRMED**. The tie-breaker mechanics are correctly and comprehensively described in the wiki.
- **Action**: None required.

---

## Summary of Findings

### CONFIRMED (10 claims):
1. War duration 4-7 days
4. Coup triggered at >60% influence
5. Coup from retreat <2.5% to >60% strategy
7. Post-conflict +1.5%/-1.5% influence shift
8. Last day bonds convert to extra security influence
9. Odyssey settlements independent of wagered asset
10. 1-day cooldown after conflict
12. Controlling asset always last
14. Draw: both keep assets, influence unchanged
15. No combat during elections
17. Retreat threshold <2.5%

### CONFIRMED WITH NUANCE (3 claims):
6. No diminishing returns -- MISLEADING (transactional BGS means many small > one big)
16. Smuggling during elections -- CONFIRMED as tie-breaker only, with prerequisites
18. Tie-breaker mechanics -- CONFIRMED in full detail

### CONTRADICTED / SIGNIFICANT ERRORS (4 claims):
2. War trigger <5% gap -- **WRONG**: trigger is influence crossover, not proximity; 5% is victory margin
3. Election duration 3-5 days -- **WRONG**: current V3.0 data shows 4-7 days (same as wars)
11. Daily tick order conflict->state->effort -- **WRONG**: player effort/influence is processed FIRST
13. War/Civil War by government types -- **WRONG**: government ethos determines War vs Election, NOT War vs Civil War (which is determined by home system)

### CRITICAL ISSUES REQUIRING IMMEDIATE CORRECTION:
1. **Claim 13** (War/Civil War classification): The most fundamental error. Government type sameness produces ELECTIONS, not Civil War. War vs Civil War is about home system, not government type.
2. **Claim 2** (Conflict trigger): Proximity-based trigger (<5%) is incorrect; must describe crossover mechanism.
3. **Claim 11** (Tick order): Processing order is reversed; player effort happens first, not last.
4. **Claim 3** (Election duration): 3-5 days should be 4-7 days per current authoritative data.

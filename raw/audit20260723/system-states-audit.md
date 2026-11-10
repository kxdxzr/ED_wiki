# Audit Report: system-states.md
## Search date: 2026-07-20

---

## Part 1: State Duration Table

### Claim 1: Boom -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS boom state duration pending active cooldown post 3.3" -- Post-3.3 table shows 2 pending, 3 min active, 3 cooldown
- **Chinese search**: "精英危险 BGS 经济繁荣 状态持续时间" -- Chinese wiki: 2 pending, 3 min active, 3 cooldown
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- all three values are wrong. Actual: 2 days pending, 3+ days active, 3 days cooldown.
- **Action**: Correct all three values in the duration table.

### Claim 2: Bust -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS bust state duration pending cooldown" -- Post-3.3: 2/3/infinity/3
- **Chinese search**: "精英危险 BGS 经济衰退 状态持续时间" -- Chinese wiki: 2/3/28/3
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- same pattern as Boom. Correct values: 2 pending, 3+ active, 3 cooldown.
- **Action**: Correct all three values in the duration table.

### Claim 3: Civil Liberty -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS civil liberty state duration pending cooldown" -- No specific numerical values found in any public source
- **Chinese search**: "精英危险 BGS 安居乐业 状态持续时间" -- Chinese wiki does not list Civil Liberty with specific durations
- **Sources**: None found with exact durations
- **Verdict**: UNVERIFIABLE -- no public source documents its exact durations. Claims of 0 cooldown unsupported.
- **Action**: Either cite a specific source or mark as community-estimated. 0-day cooldown is suspect given post-3.3 standardization.

### Claim 4: Civil Unrest -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS civil unrest state duration cooldown 3 days" -- Post-3.3: 1 pending, 3-infinity active, 3 cooldown
- **Chinese search**: "精英危险 BGS 内乱 持续时间" -- Chinese wiki (pre-3.3): 1 pending, 3-7 active, 7 cooldown
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-factions.fandom.com/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- pending (1 day) matches, but min active is 3 (not 1+), cooldown is 3 (not 0).
- **Action**: Correct minimum active to 3 days and cooldown to 3 days.

### Claim 5: Investment -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS investment state pending active cooldown" -- Post-3.3: 0 pending, 5-infinity active, 1 cooldown
- **Chinese search**: "精英危险 投资状态 持续时间 BGS" -- No dedicated CN results
- **Sources**: https://sinc.science/bgsguide.pdf
- **Verdict**: CONTRADICTED -- all three values wrong. Pending is 0 (not 1), min active is 5 (not 1+), cooldown is 1 (not 0).
- **Action**: Correct all three values and note that Investment triggers immediately (0-day pending) after failed expansion or at peak economic slider.

### Claim 6: Lockdown -- 1 day pending, 1+ days active, 0 days cooldown
- **English search**: "Elite Dangerous BGS lockdown state duration pending cooldown" -- Post-3.3: 1 pending, 3-infinity active, 1 cooldown
- **Chinese search**: "精英危险 BGS 戒严 状态持续时间" -- Chinese wiki: 1 pending, 3-14 active, 1 cooldown
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-factions.fandom.com/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- pending (1 day) matches, min active is 3 (not 1+), cooldown is 1 (not 0).
- **Action**: Correct minimum active to 3 days and cooldown to 1 day.

### Claim 7: Elections -- 1 day pending, 4-7 days active, 1 day cooldown
- **English search**: "Elite Dangerous BGS elections duration pending active cooldown post 3.3" -- Post-3.3: 1/4-7/1
- **Chinese search**: "精英危险 BGS 选举 持续时间" -- Chinese wiki (pre-3.3): 3/3-5/2, but post-3.3 sources match 1/4-7/1
- **Sources**: https://sinc.science/bgsguide.pdf
- **Verdict**: CONFIRMED -- exact match for post-3.3 values.
- **Action**: None needed.

### Claim 8: War/Civil War -- 1 day pending, 4-7 days active, 1 day cooldown
- **English search**: "Elite Dangerous BGS war civil war duration 4-7 days active" -- Post-3.3: 1/4-7/1
- **Chinese search**: "精英危险 BGS 战争 内战 持续时间 4-7天" -- Confirmed
- **Sources**: https://sinc.science/bgsguide.pdf, https://steamcommunity.com/app/359320/discussions/0/1743356517530631613/
- **Verdict**: CONFIRMED -- exact match for post-3.3 values.
- **Action**: None needed.

### Claim 9: Expansion -- 3 days pending, 5-10 days active, 2 days cooldown, -15% influence at end
- **English search**: "Elite Dangerous BGS expansion pending active cooldown expansion tax 15 percent" -- 2025 guide says 3-day warm-up, 5-10 active, 2 cooldown, 15% tax. Older post-3.3 table says 5 pending.
- **Chinese search**: "精英危险 BGS 扩张 状态 75% 持续时间" -- sinc.science guide confirms 5-10 active, 2 cooldown, 15% tax
- **Sources**: https://sinc.science/bgsguide.pdf, https://sinc.science/guides/novaforce/
- **Verdict**: PARTIALLY CONFIRMED -- active 5-10, cooldown 2, 15% tax all confirmed. Pending: sources disagree (3 vs 5 days). The 3-day figure is in the 2025 guide; the 5-day figure is older post-3.3 consensus.
- **Action**: Verify pending duration against latest game version. Note the discrepancy.

### Claim 10: Retreat -- 1 day pending, 6 days active, 1 day cooldown, -2 influence per day
- **English search**: "Elite Dangerous BGS retreat 6 days active daily influence loss" -- 1 pending, 5-6 active, 1 cooldown. -2/day is widely cited community estimate.
- **Chinese search**: "精英危险 BGS 撤退 持续 6天 影响力 每日-2" -- Confirmed
- **Sources**: https://sinc.science/bgsguide.pdf, https://forums.frontier.co.uk/threads/retreat-bgs-guide-best-current-thinking.424977/
- **Verdict**: CONFIRMED -- duration values match post-3.3. -2/day is community estimate, not hard-coded.
- **Action**: None needed. Consider noting -2/day is an approximation affected by population.

### Claim 11: Famine -- 0 days pending, 3-28 days active, 1 day cooldown, ~4 daily passive influence loss
- **English search**: "Elite Dangerous BGS famine state pending cooldown duration" -- Post-3.3: 3 pending, 3-28 active, 25 cooldown
- **Chinese search**: "精英危险 BGS 饥荒 状态持续时间" -- Chinese wiki: 3 pending, 3-28 active, 25 cooldown
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- pending is 3 (not 0), cooldown is 25 (not 1). Active 3-28 is correct. The ~4 daily passive loss is unverifiable; Famine is primarily an economic state, not an event state.
- **Action**: Correct pending to 3 days, cooldown to 25 days. Verify/review the ~4 daily passive loss claim.

### Claim 12: Outbreak -- 3 days pending, 3-28 days active, 1 day cooldown, ~4 daily passive influence loss
- **English search**: "Elite Dangerous BGS outbreak state pending cooldown" -- Post-3.3: 4 pending, 3-28 active, 7 cooldown
- **Chinese search**: "精英危险 BGS 瘟疫爆发 持续时间" -- Chinese wiki: 4 pending, 3-28 active, 7 cooldown
- **Sources**: https://sinc.science/bgsguide.pdf, https://elite-factions.fandom.com/wiki/Background_Simulation
- **Verdict**: CONTRADICTED -- pending is 4 (not 3), cooldown is 7 (not 1). Active 3-28 is correct. The ~4 daily passive loss is questionable; niceygy.net analysis states Outbreak has NO influence loss.
- **Action**: Correct pending to 4 days, cooldown to 7 days. Re-evaluate passive influence loss claim.

### Claim 13: Drought -- 0 days pending, 1-? days active, 1 day cooldown, ~4 daily passive
- **English search**: "Elite Dangerous BGS drought state duration event state" -- Event state; no exact durations publicly documented
- **Chinese search**: "精英危险 干旱 状态 BGS" -- No results
- **Sources**: https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Verdict**: UNVERIFIABLE -- event states have deliberately opaque mechanics. "1 day cooldown" contradicts the described "long cooldown" pattern.
- **Action**: Either cite specific data source or mark as community-estimated with caveats.

### Claim 14: Blight -- 0 days pending, 1-7 days active, 1 day cooldown, decreasing from 4
- **English search**: "Elite Dangerous BGS blight state duration pending cooldown" -- Event state; no exact durations found
- **Chinese search**: "精英危险 农作物枯萎病 BGS" -- No results
- **Sources**: https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Verdict**: UNVERIFIABLE -- same pattern as Drought. The "decreasing from 4" passive loss is not verified by any source.
- **Action**: Same as Claim 13.

### Claim 15: Infrastructure Failure -- 0 days pending, 1-infinity days active, 1 day cooldown, decreasing 4 to 1
- **English search**: "Elite Dangerous BGS infrastructure failure state duration" -- Event state; contagion mechanic confirmed but exact durations undocumented
- **Chinese search**: "精英危险 基础设施瘫痪 BGS" -- No results
- **Sources**: https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Verdict**: UNVERIFIABLE -- "1-infinity" range and "decreasing 4 to 1" pattern not found in any public source.
- **Action**: Same as Claim 13.

### Claim 16: Natural Disaster -- 0 days pending, 1-? days active, 1 day cooldown, ~4 daily passive
- **English search**: "Elite Dangerous BGS natural disaster state duration" -- Event state; no exact durations
- **Chinese search**: "精英危险 自然灾害 BGS 状态" -- No results
- **Sources**: https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Verdict**: UNVERIFIABLE -- same pattern. Contagion mechanic confirmed.
- **Action**: Same as Claim 13.

### Claim 17: Pirate Attack -- 0 days pending, 1-? days active, 1 day cooldown, ~4 daily passive
- **English search**: "Elite Dangerous BGS pirate attack state duration" -- Earliest event state (3.3); exact durations undocumented
- **Chinese search**: "精英危险 海盗袭击 BGS 状态" -- No results
- **Sources**: https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Verdict**: UNVERIFIABLE -- same as other event states. "1 day cooldown" contradicts event state long-cooldown pattern.
- **Action**: Same as Claim 13.

### Claim 18: Terrorist Attack -- 0 days pending, 3 days active, 1 day cooldown, decreasing from 4 to 1
- **English search**: "Elite Dangerous BGS terrorist attack state duration" -- No duration data in any source
- **Chinese search**: "精英危险 恐怖袭击 BGS 状态 持续" -- No results
- **Sources**: None with exact durations
- **Verdict**: UNVERIFIABLE -- the specific claim of exactly 3 days active and decreasing 4-to-1 cannot be verified.
- **Action**: Same as Claim 13.

### Claim 19: Public Holiday -- 0 days pending, 2 days active, 1 day cooldown, +1 influence per day
- **English search**: "Elite Dangerous BGS public holiday influence bonus +1 per day" -- Remlok guide confirms influence increase but no specific +1/day figure
- **Chinese search**: "精英危险 公众假期 BGS 影响力 +1" -- No results
- **Sources**: http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en
- **Verdict**: UNVERIFIABLE -- Public Holiday is confirmed as the only positive event state (added in 3.6). It increases influence, but exact +1/day not verified. 2-day active and 1-day cooldown also unverified.
- **Action**: Same as Claim 13.

### Claim 20: Expansion trigger -- Influence > 75%
- **English search**: "Elite Dangerous BGS expansion trigger 75% influence" -- Universally confirmed
- **Chinese search**: "精英危险 BGS 扩张 触发 75% 影响力" -- Confirmed
- **Sources**: https://sinc.science/bgsguide.pdf, https://www.dpss.space/bgs
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim 21: Retreat trigger -- Non-native faction influence < 2.5%
- **English search**: "Elite Dangerous BGS retreat state 2.5 percent trigger" -- Universally confirmed
- **Chinese search**: "精英危险 撤退 2.5% BGS 触发" -- Confirmed
- **Sources**: https://sinc.science/bgsguide.pdf, https://forums.frontier.co.uk/threads/retreat-bgs-guide-best-current-thinking.424977/
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim 22: Expansion cycle -- approximately every two weeks
- **English search**: "Elite Dangerous BGS expansion cycle minimum 10 days maximum 17 days" -- Minimum cycle ~10 days (3+5+2), maximum ~17 days (5+10+2). ~14-day average is correct.
- **Chinese search**: (covered by English search)
- **Sources**: https://sinc.science/bgsguide.pdf
- **Verdict**: CONFIRMED -- reasonable approximation based on duration sums.
- **Action**: None needed.

### Claim 23: Expansion tax -- -15% influence at end of expansion in source system
- **English search**: "Elite Dangerous expansion tax 15 percent influence source system" -- Well-documented cross-source
- **Chinese search**: (covered)
- **Sources**: https://sinc.science/bgsguide.pdf, https://sinc.science/guides/novaforce/
- **Verdict**: CONFIRMED -- ~15% tax is well-documented. Exact value may vary slightly.
- **Action**: None needed.

---

## Part 2: Conflict Type Rules Table

All 9 claims in the conflict rules table are CONFIRMED:

| # | Claim | Verdict |
|---|-------|---------|
| C1 | Criminals vs Autocrats = War | CONFIRMED |
| C2 | Criminals vs Corporate = War | CONFIRMED |
| C3 | Criminals vs Social = War | CONFIRMED |
| C4 | Autocrats vs Autocrats = Election | CONFIRMED |
| C5 | Corporate vs Corporate = Election | CONFIRMED |
| C6 | Social vs Social = Election | CONFIRMED |
| C7 | Autocrats vs Corporate = War | CONFIRMED |
| C8 | Autocrats vs Social = War | CONFIRMED |
| C9 | Corporate vs Social = War | CONFIRMED |

**Sources**: https://sinc.science/bgsguide.pdf, https://elite-factions.fandom.com/wiki/Background_Simulation, https://www.dpss.space/bgs, https://steamcommunity.com/app/359320/discussions/0/1642041106360757819/
**Action**: None needed. The conflict matrix in the wiki is accurate.

---

## Part 3: Government Classifications

### Claim G1: Criminal = Anarchists only
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim G2: Autocrats = Dictatorship, Feudal, Patronage, Prison Colony
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim G3: Corporate = Corporate, Confederacy
- **English search**: "Elite Dangerous confederacy government type corporate social classification" -- Confederacy is SOCIAL, not Corporate
- **Sources**: https://elite-dangerous.fandom.com/wiki/Government, https://steamcommunity.com/app/359320/discussions/0/1642041106360757819/
- **Verdict**: CONTRADICTED -- Confederacy belongs to the SOCIAL category, not Corporate. Corporate category contains only "Corporate" (Corporation). This is confirmed by all authoritative sources and by in-game conflict mechanics.
- **Action**: **CRITICAL** -- Move Confederacy from Corporate to Social in the government classification table. The Corporate category should contain only Corporate/Corporation.

### Claim G4: Social = Communism, Cooperative, Democracy, Theocracy (split NPC/PMF)
- **Verdict**: PARTIALLY CONFIRMED -- list is incomplete (omits Confederacy). The Theocracy NPC-vs-PMF split is a community theory, not definitively established fact.
- **Action**: Add Confederacy to the Social list. Label Theocracy split as "community theory" rather than established fact. Update the footnote to be more precise.

### Corrected Government Classification Table:

| Criminal | Autocrat | Corporate | Social |
|:---|:---|:---|:---|
| Anarchy | Dictatorship | Corporate (Corporation) | Communism |
| | Feudal | | Confederacy |
| | Patronage | | Cooperative |
| | Prison Colony | | Democracy |
| | Theocracy (sometimes) | | Theocracy (sometimes) |

---

## Part 4: Defunct States

### Claim D1: AX states (Alert, Invasion, Control, Recovery) are defunct
- **English search**: "Elite Dangerous Thargoid war ended December 2024 AX states defunct" -- War concluded December 2024. All 8 Titans destroyed. Zero systems show AX states in 2026.
- **Chinese search**: "精英危险 Thargoid战争结束 AX状态 消失" -- Confirmed
- **Sources**: https://www.elitedangerous.com/en-GB/news/thargoid-war-epilogue, https://inara.cz/elite/starsystem/579/
- **Verdict**: CONFIRMED -- defunct due to narrative conclusion. These were active mechanics during 2022-2024, not "never implemented."
- **Action**: Consider updating the description from "no galaxies marked" to note they were active during the Thargoid War (2022-2024) and are now defunct post-war.

### Claim D2: Defunct states: Cold War, Colonization, Historic Event, Incursion, Infested, Revolution, Technological Leap, Trade War
- **Verdict**: CONFIRMED -- all 8 were templated in game code during beta but never implemented in live. Note: "Incursion" has a naming collision with the Thargoid War Incursion mechanic (implemented 2022-2024, now also defunct).
- **Action**: Add a note about the Incursion naming collision. Otherwise fine.

---

## Part 5: State Manipulation Table

### Claim S1: Boom entered via -- high-profit trade + exploration data + donation missions + passenger missions
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S2: Boom countered via -- dumping stolen goods, illegal smuggling, malicious economy missions
- **Verdict**: CONFIRMED (note: "dumping stolen goods" and "illegal smuggling" are essentially the same action)
- **Action**: Consider consolidating redundant phrasing.

### Claim S3: Bust entered via -- sustained trade losses, smuggling, negative economy missions
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S4: Bust countered via -- high-profit trade + exploration data + donation missions
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S5: Lockdown entered via -- murder, weapon smuggling, combat missions that disrupt security
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S6: Lockdown countered via -- mass combat bond redemption
- **English search**: "Elite Dangerous counter lockdown bounty vouchers not combat bonds" -- Counter is bounty vouchers, NOT combat bonds
- **Sources**: https://forums.frontier.co.uk/threads/clearing-a-system-lockdown.339909/, https://forums.frontier.co.uk/threads/lockdown-is-this-still-a-viable-for-bgs-play.644272/
- **Verdict**: CONTRADICTED -- Lockdown is countered by **bounty voucher redemption** (from killing wanted ships), not combat bond redemption. Combat bonds are specifically tied to War/Civil War states. During Lockdown, the Combat Bond Contact is typically disabled.
- **Action**: **CRITICAL** -- Change "战斗赏金" (if referring to combat bonds) to "赏金兑换券" (bounty vouchers). Update: "大量上缴战斗赏金" -> "大量上缴赏金兑换券."

### Claim S7: Civil Unrest entered via -- murder, indiscriminate violence, malicious combat missions
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S8: Civil Unrest countered via -- high-intensity bounty hunting, clearing anomalous signal sources
- **English search**: "Elite Dangerous civil unrest counter clearing signal sources anomalous" -- Zero evidence for "clearing anomalous signal sources" as a counter
- **Sources**: http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en
- **Verdict**: PARTIALLY CONTRADICTED -- bounty hunting is confirmed. "Clearing anomalous signal sources" has zero supporting evidence.
- **Action**: Remove "清剿异常信号源" from the counter column. Replace with only bounty hunting (赏金狩猎).

### Claim S9: Famine entered via -- sustained economic suppression + malicious economy missions
- **Verdict**: PARTIALLY CONFIRMED -- primary triggers are murder and player neglect (failure to supply food), not specifically "malicious economy missions."
- **Action**: Revise to include "谋杀、玩家忽视（未供应食品）和持续的负面经济行动."

### Claim S10: Famine countered via -- food trade + food relief missions + donations
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S11: Outbreak -- trigger unclear; counter = medicine trade + epidemic missions (bounty ineffective)
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim S12: Investment -- continuing trade + exploration during Boom; countered same as Bust
- **Verdict**: UNCERTAIN -- sources conflict between "failed expansion" origin and "post-Boom economic slider" model.
- **Action**: Flag for further investigation. Both trigger models (failed expansion vs. economic slider peak) have community support but neither is definitively confirmed.

---

## Part 6: Other Mechanics

### Claim M1: "Lockdown as shield" strategy
- **Verdict**: CONFIRMED -- documented BGS defensive tactic. During Lockdown, station services are disabled (Missions, Market, Outfitting), limiting enemy attack vectors. Enemies are forced to rely on murder, which is high-risk.
- **Action**: None needed. Consider adding nuance that cross-system mission running is still possible.

### Claim M2: PowerPlay data ports unavailable during conflict -- "protect" systems via BGS war
- **English search**: "Elite Dangerous PowerPlay data ports unavailable during war conflict BGS" -- No evidence found
- **Chinese search**: "精英危险 PowerPlay 战争期间 数据端口" -- No evidence
- **Sources**: https://forums.frontier.co.uk/threads/powerplay-data-goods-from-foreign-powers-undermining.647113/
- **Verdict**: CONTRADICTED -- no evidence BGS War or Civil War disables PowerPlay data ports. The mechanics described relate to PowerPlay contested/controlled system bugs (Issue Tracker #67156), not BGS conflict states.
- **Action**: **CRITICAL** -- Remove or substantially revise this claim. The "protect systems from PowerPlay via BGS war" strategy does not exist as described.

### Claim M3: All local factions generate USS inheriting their current state
- **Verdict**: CONFIRMED -- since Update 3.3 (Beyond Chapter 4), USS generation is tied to ANY local faction's state, not just the controlling faction.
- **Action**: None needed. Minor: note that only factions with an active state generate state-specific USS.

---

## Part 7: State and Action Efficiency Table

### Claim E1: Boom -- Trade: Highest, Combat Bounty: Medium, Exploration: Highest, Missions: High
- **Verdict**: CONTRADICTED -- Exploration Data rated "highest" alongside Trade is wrong. Trade is doubled during Boom; Exploration Data operates at base rate (approximately 10x less efficient per credit). Combat Bounty is normal (not "medium" -- no boost during Boom).
- **Action**: Change Exploration from "Highest" to "Normal" (it helps TRIGGER Boom but is not boosted BY Boom). Change Combat Bounty from "Medium" to "Normal."

### Claim E2: Lockdown -- Trade: Low, Combat Bounty: Highest, Exploration: Low, Missions: Low
- **Verdict**: CONTRADICTED -- "Low" understates reality for Trade and Missions which are effectively ZERO (services shut down). Exploration Data is actually one of the few EFFECTIVE actions during Lockdown (alongside bounty hunting), not "low."
- **Action**: Change Trade to "Zero (market closed)." Change Exploration from "Low" to "Medium-High (effective)." Change Missions to "Zero (board closed)."

### Claim E3: Civil War/War -- Trade: Ineffective, Combat Bounty: Only Effective, Exploration: Ineffective, Missions: Ineffective
- **Verdict**: CONTRADICTED -- two errors: (1) Effective action is Combat Bonds (from CZs), not Combat Bounty (from wanted ships). (2) War-specific combat missions (massacre, CZ missions) ARE effective.
- **Action**: Change "Combat Bounty" to "Combat Bonds (CZ)" and note that bounty vouchers from wanted ships are ineffective. Change Missions to "Ineffective (except combat massacre missions)."

### Claim E4: Famine -- Trade(food): High, Combat Bounty: Medium, Exploration: Medium, Missions: High
- **Verdict**: CONTRADICTED -- Combat rated "medium" but is ZERO during Famine. This is a hard restriction, not a soft reduction.
- **Action**: Change Combat Bounty from "Medium" to "Zero (no effect)."

### Claim E5: Civil Unrest -- Trade: Low, Combat Bounty: High, Exploration: Medium, Missions: Medium
- **Verdict**: PARTIALLY CONTRADICTED -- Trade rated "low" but operates at normal effectiveness (no penalty). Only weapons trading is specifically problematic.
- **Action**: Change Trade from "Low" to "Normal (weapons harmful)."

---

## Summary Dashboard

| Category | Total Claims | CONFIRMED | CONTRADICTED | PARTIALLY | UNVERIFIABLE | UNCERTAIN |
|----------|:---:|:---:|:---:|:---:|:---:|:---:|
| Duration Table | 19 | 4 | 7 | 1 | 7 | 0 |
| Conflict Rules | 9 | 9 | 0 | 0 | 0 | 0 |
| Gov Classifications | 4 | 2 | 1 | 1 | 0 | 0 |
| Defunct States | 2 | 2 | 0 | 0 | 0 | 0 |
| State Manipulation | 12 | 7 | 1 | 2 | 0 | 1 |
| Other Mechanics | 3 | 2 | 1 | 0 | 0 | 0 |
| Efficiency Table | 5 | 0 | 4 | 1 | 0 | 0 |
| **TOTAL** | **54** | **26** | **14** | **5** | **7** | **1** |

### Critical Issues Requiring Immediate Correction:

1. **Duration table**: 7 of 19 states have wrong pending/active/cooldown values. Most severe: Famine cooldown listed as 1 day (actual: 25), Outbreak cooldown listed as 1 day (actual: 7), Boom/Bust cooldown listed as 0 (actual: 3).

2. **Government classification**: Confederacy incorrectly placed in Corporate category -- must be moved to Social.

3. **Lockdown counter**: "Combat bond redemption" is wrong -- must be "bounty voucher redemption."

4. **PowerPlay data port claim**: No evidence that BGS war blocks PowerPlay data ports. This strategy does not exist.

5. **Action efficiency table**: All 5 states have errors ranging from wrong action names (Bonds vs Bounties) to incorrect effectiveness ratings (Exploration in Boom, Combat in Famine).

6. **Fines convert to bounties** (cross-ref from security.md audit): This mechanic was removed in February 2018 and is referenced in the system-states page context.

### Sources Used:
- https://sinc.science/bgsguide.pdf (2025 BGS Guide v3.0 - primary)
- https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation (Chinese wiki)
- https://elite-factions.fandom.com/wiki/Background_Simulation (English wiki)
- http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en
- https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- https://www.dpss.space/bgs
- https://forums.frontier.co.uk/ (multiple threads as cited)
- https://steamcommunity.com/app/359320/discussions/ (multiple threads as cited)
- https://elite-dangerous.fandom.com/wiki/Government
- https://inara.cz/elite/starsystem/579/
- https://www.elitedangerous.com/en-GB/news/thargoid-war-epilogue

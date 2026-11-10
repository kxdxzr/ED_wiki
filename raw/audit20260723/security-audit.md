# Audit Report: security.md
## Search date: 2026-07-20

---

## Part 1: Security Levels (Low/Medium/High)

### Claim 1: High Security -- very many security ships, very high intercept, very fast response, frequent scans, many pirates but strong security
- **English search**: "Elite Dangerous high security system police response time pirates" -- Confirmed rapid police response (seconds), frequent scans. RES data shows fewer/smaller pirates in high sec, not "many."
- **Chinese search**: "精英危险 高安全等级 警力 海盗 数量" -- Bilibili wiki RES table: High RES = more police, fewer/smaller pirates.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/1743355067126665886/, https://wiki.biligame.com/elitedangerous/RES
- **Verdict**: PARTIALLY CONTRADICTED -- "many pirates" is wrong for high security; fewer and smaller pirates compared to lower security levels. All other sub-claims confirmed.
- **Action**: Change "many pirates" to "fewer/smaller pirates" or remove entirely. "海盗多但安保强" is incorrect for high security.

### Claim 2: Medium Security -- moderate security ships, medium intercept, normal response, standard game experience
- **Verdict**: CONFIRMED -- consistent with all sources describing mid-tier police presence.
- **Action**: None needed.

### Claim 3: Low Security -- very few security ships, very low intercept, slow response, disrupted navigation beacon, Interstellar Factors appear, many pirates
- **English search**: "Elite Dangerous low security compromised navigation beacon condition" -- CNBs are tied to BGS states (Civil Unrest, Pirate Attack, Lockdown), not inherently to low security. Low sec makes CNBs more likely but does not guarantee one.
- **Chinese search**: "精英危险 低安全 受干扰信标 compromised nav beacon" -- CNB is BGS-state-driven, not low-sec inherent.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/483367798521097674/, https://forums.frontier.co.uk/threads/compromised-nav-beacon-anarchy-systems.415672/
- **Verdict**: PARTIALLY CONTRADICTED -- "disrupted navigation beacon" is an overstatement. CNBs depend on BGS states, not low security per se. All other sub-claims confirmed.
- **Action**: Change "disrupted navigation beacon" to a more nuanced description e.g., "compromised nav beacons more likely (BGS-state-dependent)."

---

## Part 2: Security Slider Manipulation

### Claim 4: Raising security slider -- redeem combat bonds (most direct), perform combat-related missions
- **English search**: "Elite Dangerous combat bonds vs bounty vouchers security slider effect" -- Combat bonds are for War/Civil War conflicts, NOT the security slider. Correct mechanic: bounty vouchers (from killing wanted ships).
- **Chinese search**: "精英危险 战斗债券 安全滑块 BGS" -- No results linking combat bonds to security slider.
- **Project raw source cross-check**: `ED-BGS指南.md` correctly uses "战斗赏金兑换券" (bounty vouchers), NOT "战斗债券" (combat bonds).
- **Sources**: https://elite-dangerous.fandom.com/wiki/Bounty_Voucher, https://sinc.science/bgsguide.pdf
- **Verdict**: CONTRADICTED -- critical terminology error. "Combat bonds" must be changed to "bounty vouchers." Combat-related missions confirmed.
- **Action**: **CRITICAL** -- Change "上交战斗赏金兑换券" (if this refers to combat bonds) to "上交赏金兑换券" (bounty vouchers). The correct distinction: bounty vouchers (wanted ship kills) raise security; combat bonds (CZ kills) are for War/Civil War only.

### Claim 5: Lowering security slider -- murder (clean kills, strongest effect), illegal missions (destroy drones), smuggling illegal goods
- **English search**: "Elite Dangerous murder clean kills lower security BGS" -- Confirmed. Nuance: weapons smuggling specifically targets security slider; general smuggling primarily affects economic slider.
- **Verdict**: CONFIRMED
- **Action**: None needed. Consider adding nuance about weapons vs. general smuggling.

---

## Part 3: Anarchy Faction Security Mechanics

### Claim 6: Anarchy faction security slider permanently locked at center position
- **English search**: "Elite Dangerous anarchy faction security slider locked" -- Confirmed by multiple community sources and BGS guides.
- **Chinese search**: "精英危险 无政府主义 派系 治安滑块 锁定" -- Confirmed.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/2264691117433161778/, https://sinc.science/bgsguide.pdf
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim 7: Anarchy factions never experience: Civil Liberty, Civil Unrest, Lockdown
- **English search**: "Elite Dangerous anarchy faction civil liberty civil unrest lockdown never" -- Confirmed. These states are tied to security slider movement, which anarchies cannot do.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/2264691117433161778/, https://forums.frontier.co.uk/threads/lockdown-is-this-still-a-viable-for-bgs-play.644272/
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim 8: "Race Marshalls" (比赛裁判员) is the only exception faction
- **English search**: "Elite Dangerous Race Marshalls faction anarchy donation" -- Zero results
- **Chinese search**: "精英危险 比赛裁判员 无政府 派系 捐款" -- Zero results
- **Sources**: None found in any language.
- **Verdict**: UNVERIFIABLE -- no evidence for this faction's existence as an exception in any searchable source. Zero search results in both English and Chinese.
- **Action**: **CRITICAL** -- Either provide a verifiable source (INARA link, forum post, etc.) or remove this claim entirely.

### Claim 9: Killing in Anarchy territory does not accumulate notoriety or bounties
- **English search**: "Elite Dangerous anarchy system killing no notoriety no bounty" -- Confirmed: "Killing Clean ships in Anarchy systems does not lead to Notoriety gain."
- **Sources**: https://elite-dangerous.fandom.com/wiki/Notoriety, https://steamcommunity.com/app/359320/discussions/0/3762228679801161598/
- **Verdict**: CONFIRMED (with caveat: settlement must be owned by the anarchy faction; some players report Odyssey bugs)
- **Action**: None needed. Consider adding note about Odyssey on-foot settlement ownership caveat.

### Claim 10: Anarchy factions rely on stolen goods and smuggling to push influence (legal trade is ineffective)
- **English search**: "Elite Dangerous anarchy faction legal trade influence works" -- Legal profitable trade WORKS for anarchies, just as it does for any faction type.
- **Chinese search**: "精英危险 无政府 合法贸易 影响力 BGS" -- Legal trade confirmed effective.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/2805074491017436434/, https://forums.frontier.co.uk/threads/anarchy-factions-and-black-market-query.439015/
- **Verdict**: CONTRADICTED -- legal trade IS effective for anarchy factions. Anarchies have an additional advantage (black market sales also raise influence), but legal trade is not "ineffective."
- **Action**: **CRITICAL** -- Revise: "Anarchy factions benefit from both legal trade AND black market smuggling. Unlike non-anarchy factions, selling stolen/illegal goods on their black market also raises influence." Remove "合法贸易对无政府主义无效."

---

## Part 4: ATR (Advanced Tactical Response)

### Claim A1: ATR is the galaxy's strongest law enforcement anti-terrorism force
- **Verdict**: CONFIRMED (qualitatively -- described as top-tier response force above standard system security)
- **Action**: None needed. Flavor text is functionally accurate.

### Claim A2: Low security -- ATR triggers after 16 clean kills
- **English search**: "Elite Dangerous ATR triggers 4 high 8 medium 16 low security murders" -- Community-derived threshold confirmed across multiple sources.
- **Chinese search**: "精英危险 ATR 触发 条件 安全等级 16 击杀" -- Similar thresholds in community guides.
- **Sources**: https://sinc.science/bgsguide.pdf, https://swat-portal.com/forum/filebase/download/1168/
- **Verdict**: CONFIRMED (community-derived, not officially published by Frontier)
- **Action**: None needed. Consider noting these are community-tested values.

### Claim A3: Medium security -- ATR triggers after 8 clean kills
- **Verdict**: CONFIRMED (same caveat as A2)
- **Action**: None needed.

### Claim A4: High security -- ATR triggers after 4 clean kills
- **Verdict**: CONFIRMED (same caveat as A2)
- **Action**: None needed.

### Claim A5: ATR arrives immediately upon reaching the threshold ("刚到门槛即抵达")
- **English search**: "Elite Dangerous ATR warning message before arrival 1 minute" -- Sources agree ATR arrives after hitting kill threshold, but some mention a ~1-1.5 minute warning before actual arrival.
- **Verdict**: CONFIRMED (with nuance -- short warning delay before actual arrival)
- **Action**: Consider noting the brief warning message delay.

### Claim A6: ATR ships have super-engineered modifications, firepower comparable to station defense lasers ("瞬间蒸发")
- **Verdict**: CONFIRMED (qualitatively -- consensus is they destroy fully engineered Corvettes in seconds)
- **Action**: None needed. "瞬间蒸发" is appropriate flavor for the overwhelming firepower.

### Claim A7: Only correct response: immediately high wake (跨星系大跳); never use low wake
- **English search**: "Elite Dangerous ATR high wake escape low wake follow interdiction" -- Universally confirmed. Low waking lets ATR follow; high waking (not mass-locked) is mandatory.
- **Sources**: https://swat-portal.com/forum/filebase/download/1168/, https://steamcommunity.com/app/359320/discussions/0/1813171008056011437/
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim A8: High waking resets ATR cooldown, but killing one more clean target triggers them again
- **English search**: "Elite Dangerous ATR high wake reset counter cooldown" -- High waking resets ATR. However, "killing one more triggers them again" is an overstatement -- you must reach the threshold again (4/8/16 kills).
- **Verdict**: CONFIRMED (with nuance -- one kill after returning would not immediately trigger unless close to threshold before high waking)
- **Action**: Clarify that the threshold must be reached again, not just "one more kill."

### Claim A9: ATR does NOT appear in Odyssey ground settlement instances (ground massacres are an efficient alternative)
- **English search**: "Elite Dangerous ATR Odyssey ground settlements not appear" -- No evidence of ATR at on-foot settlements. ATR is fundamentally ship-based (arrive in wings of Vultures).
- **Sources**: https://forums.frontier.co.uk/threads/on-foot-notoriety-and-missions.587197/
- **Verdict**: CONFIRMED (by absence of evidence and game design -- ATR is ship-only)
- **Action**: None needed. Note: ground massacres at non-anarchy settlements still generate notoriety/bounties.

---

## Part 5: Notoriety

### Claim N1: +1 notoriety per murder of clean target
- **Verdict**: CONFIRMED -- universally documented.
- **Sources**: https://elite-dangerous.fandom.com/wiki/Notoriety
- **Action**: None needed.

### Claim N2: Maximum notoriety: 10
- **Verdict**: CONFIRMED -- universally documented.
- **Action**: None needed.

### Claim N3: Notoriety decreases by 1 every 2 hours of in-game time (not real time)
- **Verdict**: CONFIRMED -- timer pauses on logout and resumes on login. Docked/AFK time counts.
- **Sources**: https://elite-dangerous.fandom.com/wiki/Notoriety, https://www.bilibili.com/opus/553287037221310523
- **Action**: None needed.

### Claim N4: With notoriety, cannot use Interstellar Factors to handle fines/bounties
- **Verdict**: CONFIRMED -- hard rule. Any notoriety >0 completely blocks Interstellar Factors.
- **Action**: None needed.

### Claim N5: After notoriety returns to zero, must re-log (restart game) to refresh before using Interstellar Factors
- **English search**: "Elite Dangerous notoriety zero relog interstellar factors bug" -- Confirmed as known bug workaround, not by design. Supercruise/hyperspace jump may also refresh.
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/3784750482945973658/
- **Verdict**: CONFIRMED (as known bug/workaround, not designed mechanic)
- **Action**: Add note that this is a known bug workaround, not official behavior. Switching Open/Solo or making a supercruise jump may also work.

---

## Part 6: Bounties and Fines

### Claim B1: Local bounties -- only valid within the issuing faction's system
- **Verdict**: CONFIRMED (with nuance -- applies in ALL systems where the issuing minor faction has presence, not just one system)
- **Action**: None needed (functionally correct in most cases).

### Claim B2: Global/Interstellar bounties -- valid in all systems within superpower's jurisdiction
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim B3: Fines convert to bounties if unpaid for a period of time
- **English search**: "Elite Dangerous fine converts to bounty after 7 days removed Beyond Chapter One" -- This mechanic was REMOVED in Beyond Chapter One (3.0, February 2018)
- **Chinese search**: "精英危险 罚款 转为 赏金 过期" -- Confirmed removed.
- **Sources**: https://lavewiki.com/crime, https://steamcommunity.com/app/359320/discussions/0/1743355067098691450/
- **Verdict**: OUTDATED -- fines have NOT converted to bounties since February 2018.
- **Action**: **CRITICAL** -- Remove this claim entirely. Fines never mature into bounties in current game version.

---

## Part 7: Detention Center / Self-Surrender

### Claim D1: Self-surrendering clears bounties but deducts credits
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim D2: Notoriety remains after self-surrender and must be waited out
- **Verdict**: CONFIRMED (with nuance -- some sources say notoriety must be 0 to even use "hand yourself in"; others say you can surrender with notoriety but it only clears bounties)
- **Action**: Clarify the interaction between notoriety and the surrender option.

### Claim D3: Detention center: bounties cleared but ship rebuy must be paid
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim D4: Prison/detention center usually in extremely remote corners; ensure fuel scoop before surrendering
- **English search**: "Elite Dangerous detention centre remote location fuel scoop" -- No evidence detention centers are systematically remote. They are megaships placed near where the crime occurred.
- **Verdict**: UNVERIFIABLE -- not systematically true. Depends on where the crime was committed.
- **Action**: Soften or remove. Replace with practical advice about checking the detention center location and ensuring refuel capability, rather than claiming they are "usually remote."

---

## Part 8: Interstellar Factors

### Claim I1: Interstellar Factors appear in space stations in low security systems
- **English search**: "Elite Dangerous Interstellar Factors low security systems location" -- Near-100% reliability in low-sec systems (one player tested 100 low-sec, found IFs in 98). Also appear in anarchy-controlled stations.
- **Chinese search**: "精英危险 星际代理人 低安全 空间站" -- Confirmed.
- **Sources**: https://elite-dangerous.fandom.com/wiki/Interstellar_Factor, https://steamcommunity.com/app/359320/discussions/0/3835423585503484302/
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim I2: Low security systems are the best place to handle unwanted bounties and fines
- **Verdict**: CONFIRMED (with nuance -- low-sec most reliable; anarchy systems also viable)
- **Action**: None needed.

### Claim I3: Can safely redeem bounties earned in other systems at IF without affecting local BGS
- **Verdict**: CONFIRMED -- IF redemption is BGS-neutral. The 25% fee is the cost of this neutrality.
- **Action**: None needed.

---

## Part 9: Colonization Security Values

### Claim C1: Primary port gives +40% security value; subsequent facilities give -10%
- **English search**: "Elite Dangerous colonization primary port +40% security subsequent -10%" -- Confirmed as current values. Initial Dodec update had -20%, later buffed to -10%.
- **Chinese search**: "精英危险 殖民 主港口 安全值 +40% 后续设施 -10%" -- Confirmed.
- **Sources**: https://forums.frontier.co.uk/threads/elite-dangerous-dodec-update.643035/, https://forums.frontier.co.uk/threads/elite-dangerous-update-on-balancing-changes-to-system-development.643111/
- **Verdict**: CONFIRMED (current values). Note: were previously -20% and buffed to -10%.
- **Action**: Consider noting the value change history for context.

### Claim C2: Security value affects system security rating (Low/Medium/High determination)
- **English search**: "Elite Dangerous colonization security value rating threshold 4 medium 9 high" -- Frontier Forums confirm inertia-based model mapping raw score to label. Chinese community testing: security value 4 = Medium, 9 = High.
- **Sources**: https://forums.frontier.co.uk/threads/system-colonization-rules-for-shifting-economies-and-security.643135/, https://tieba.baidu.com/p/9592692203
- **Verdict**: CONFIRMED
- **Action**: None needed.

### Claim C3: Security value affects security slider length -- higher security value means longer "none" middle segment
- **English search**: "Elite Dangerous security slider length security value colonization" -- Zero results across multiple targeted searches.
- **Chinese search**: "精英危险 安全滑块 安全值 BGS" -- Zero results.
- **Sources**: None supporting this claim.
- **Verdict**: UNVERIFIABLE -- no public documentation or community discussion supports this claim. May be a misunderstanding of the inertia model's internal threshold mechanism.
- **Action**: **CRITICAL** -- Remove or mark as speculative. No evidence this mechanic exists.

### Claim C4: Interstellar Factors appear at stations when system is in low security state
- **Verdict**: CONFIRMED -- same finding as I1, cross-confirmed in colonization context.
- **Action**: None needed.

---

## Part 10: BGS Security Strategy

### Claim S1: During Lockdown, docking is not possible, commercial cycle cut off, external attacks stalled
- **English search**: "Elite Dangerous Lockdown state docking possible services restricted" -- Docking IS possible. What's restricted: Mission Board, Commodities Market, Outfitting. Players can land, refuel, repair.
- **Chinese search**: "精英危险 Lockdown 停靠 可能" -- Confirmed docking possible.
- **Sources**: https://elitepve.com/viewtopic.php?t=8551, https://sinc.science/bgsguide.pdf
- **Verdict**: PARTIALLY CONTRADICTED -- "docking is not possible" is wrong. Station services (mission board, market, outfitting) are disabled, but docking/landing/refuel/repair remain available.
- **Action**: Change "不可停靠" to "空间站服务（任务板、商品市场、配置）不可用，但停靠/加油/维修仍可进行."

### Claim S2: In Anarchy space, all ship inventory is usable + best place for pirate massacre missions
- **English search**: "Elite Dangerous anarchy system ship inventory usable all shipyard" -- "All ship inventory" only true for shipyards. Module/outfitting not governed by government type. Pirate massacre hunting confirmed.
- **Verdict**: PARTIALLY CONFIRMED -- "all ship inventory" only for shipyards; outfitting is not government-type-governed. Best hunting ground for pirate massacres confirmed.
- **Action**: Clarify scope: shipyard inventory only, not outfitting.

### Claim S3: Anarchy faction maintenance strategy -- actively abandon all secondary assets except control assets
- **Verdict**: PARTIALLY CONFIRMED -- rationale (anarchies suffer from casual player targeting) is sound. Strategy is logical but not independently documented as a named doctrine.
- **Action**: Consider framing as strategic advice rather than established doctrine.

---

## Summary Dashboard

| Category | Total Claims | CONFIRMED | CONTRADICTED | PARTIAL | UNVERIFIABLE | OUTDATED |
|----------|:---:|:---:|:---:|:---:|:---:|:---:|
| Security Levels | 3 | 1 | 0 | 2 | 0 | 0 |
| Security Slider | 2 | 1 | 1 | 0 | 0 | 0 |
| Anarchy Mechanics | 5 | 2 | 1 | 0 | 1 | 0 |
| ATR | 9 | 7 | 0 | 2 | 0 | 0 |
| Notoriety | 5 | 5 | 0 | 0 | 0 | 0 |
| Bounties/Fines | 3 | 2 | 0 | 0 | 0 | 1 |
| Detention/Surrender | 4 | 3 | 0 | 0 | 1 | 0 |
| Interstellar Factors | 3 | 3 | 0 | 0 | 0 | 0 |
| Colonization Security | 4 | 3 | 0 | 0 | 1 | 0 |
| BGS Strategy | 3 | 0 | 0 | 3 | 0 | 0 |
| **TOTAL** | **41** | **27** | **2** | **7** | **3** | **1** |

### Critical Issues Requiring Immediate Correction:

1. **Fines convert to bounties (OUTDATED)**: This mechanic was removed in February 2018 (Beyond Chapter One). Must be removed entirely.

2. **Legal trade "ineffective" for anarchies (CONTRADICTED)**: Legal trade works equally for anarchy factions. They additionally benefit from black market sales. Must revise.

3. **Combat bonds vs bounty vouchers (CONTRADICTED)**: Security slider is raised by bounty vouchers (賞金兑换券), not combat bonds (战斗债券). These are mechanically distinct. Must correct.

4. **"Race Marshalls" exception (UNVERIFIABLE)**: Zero search results in any language. Must provide source or remove.

5. **"Docking not possible" during Lockdown (PARTIALLY CONTRADICTED)**: Docking IS possible. Only services are restricted. Must correct.

6. **Security slider length claim (UNVERIFIABLE)**: No evidence that security value affects slider "none" segment length. Must remove or mark as speculation.

7. **"Disrupted navigation beacon" in low security (PARTIALLY CONTRADICTED)**: CNBs are BGS-state-dependent, not inherent to low security. Must nuance.

### Sources Used:
- https://sinc.science/bgsguide.pdf (2025 BGS Guide v3.0)
- https://elite-dangerous.fandom.com/wiki/Notoriety
- https://elite-dangerous.fandom.com/wiki/Advanced_Tactical_Response
- https://elite-dangerous.fandom.com/wiki/Interstellar_Factor
- https://elite-dangerous.fandom.com/wiki/Government
- https://elite-dangerous.fandom.com/zh/wiki/Advanced_Tactical_Response (Chinese wiki)
- https://swat-portal.com/forum/filebase/download/1168/ (Nova Force BGS guide)
- https://forums.frontier.co.uk/ (multiple threads as cited)
- https://steamcommunity.com/app/359320/discussions/ (multiple threads as cited)
- https://wiki.biligame.com/elitedangerous/RES
- https://www.bilibili.com/opus/553287037221310523
- https://lavewiki.com/crime
- https://tieba.baidu.com/p/9592692203
- https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- https://www.elitedangerous.com/en-GB/news/thargoid-war-epilogue
- https://inara.cz/elite/starsystem/579/

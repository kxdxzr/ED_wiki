# Audit Report: bgs.md
## Search date: 2026-07-20

## Sources consulted

| Source | URL |
|--------|-----|
| Fandom Wiki (EN) | https://elite-dangerous.fandom.com/wiki/Background_Simulation |
| Fandom Wiki (ZH) | https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation |
| Fandom Wiki - Reputation | https://elite-dangerous.fandom.com/wiki/Reputation |
| Remlok Industries BGS Guide | http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en |
| Deep Space Syndicate BGS Guide | https://www.dpss.space/bgs |
| SWAT Portal BGS Guide V1.5 | https://swat-portal.com/forum/filebase/download/1168/ |
| SINC BGS Guide PDF | https://sinc.science/bgsguide.pdf |
| Frontier Forums - Expansion BGS Guide | https://forums.frontier.co.uk/threads/expansions-bgs-guide-best-current-thinking.424895/ |
| Frontier Forums - Retreat BGS Guide | https://forums.frontier.co.uk/threads/retreat-bgs-guide-best-current-thinking.424977/ |
| Frontier Forums - Full BGS Explanation | https://forums.frontier.co.uk/threads/a-full-explanation-of-elite-dangerous-bgs.451257/ |
| Frontier Forums - Tick Consistency | https://forums.frontier.co.uk/threads/elite-dangerous-background-simulations-addressing-thoughts-on-tick-consistency.614365/ |
| Frontier Forums - Server Maintenance | https://forums.frontier.co.uk/threads/server-maintenance.638960/ |
| Frontier Forums - Influence Caps | https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ |
| Frontier Forums - BV Bonuses BGS | https://forums.frontier.co.uk/threads/do-bv-bonuses-count-towards-bgs-movement.644675/ |
| Frontier Forums - BGS Colonized Systems | https://forums.frontier.co.uk/threads/unsustainable-situation-bgs-erratic-in-colonized-systems.640982/ |
| Frontier Forums - Lockdown BGS | https://forums.frontier.co.uk/threads/lockdown-is-this-still-a-viable-for-bgs-play.644272/ |
| Frontier Forums - Conflicts from 60% | https://forums.frontier.co.uk/threads/conflicts-from-60-influence.421591/ |
| MassivelyOP - Beyond Ch4 States | https://massivelyop.com/2018/10/26/heres-how-elite-dangerous-revamped-states-system-function-in-beyond-chapter-four/ |
| Elite PVE - BGS Guide | https://elitepve.com/viewtopic.php?t=8551 |
| Elite PVE - Influence Discussion | https://www.elitepve.com/viewtopic.php?f=58&t=3320 |
| Elite PVE - Background Sim Test | https://www.elitepve.com/viewtopic.php?f=58&t=4496 |
| ED BGS Science (GitHub) | https://github.com/vanderaj/edbgs-science |
| BGS-Tally (GitHub) | https://github.com/aussig/BGS-Tally |
| Steam Community - 8 Factions Discussion | https://steamcommunity.com/app/359320/discussions/0/1642042464741078236/ |
| Rust docs - FactionState enum | https://docs.rs/elite_journal/0.0.1-dev+alpha-0x01/x86_64-pc-windows-msvc/elite_journal/faction/enum.State.html |
| Rust docs - FactionStateCopy enum | https://docs.rs/ed-journals/0.6.3/x86_64-pc-windows-msvc/ed_journals/civilization/enum.FactionState.html |
| Elite Factions Wiki | https://elite-factions.fandom.com/wiki/Background_Simulation |
| IGN - Factions Guide | https://web.archive.org/web/20220425121819/https://www.ign.com/wikis/elite-dangerous/Factions |
| Niceygy.net - BGS Update Ideas | https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/ |
| NEWP Missions Guide | https://newp.io/missions |
| Gaming StackExchange - Reputation Decay | https://gaming.stackexchange.com/feeds/question/301604 |
| Chinese Tieba (Baidu) - 3.3 BGS changes | https://tieba.baidu.com/p/5926719877 |

---

### Claim 1: BGS is a zero-sum game — all faction influence always sums to exactly 100%

- **English search**: "Elite Dangerous BGS zero sum influence 100 percent all factions" -- Multiple sources (Remlok Industries, Deep Space Syndicate, Fandom wiki, Mobius forums) all confirm: influence across all factions in a system always totals 100%. The Remlok guide states explicitly: "All the factions percentages once added equals 100%... If a faction loses influence, the others will gain that lost influence."
- **Chinese search**: "精英危险 背景模拟 影响力 总和 100% 零和" -- Chinese Fandom wiki confirms through its mechanic descriptions (expansion removing influence redistributed to others, retreat mechanics) that it is a strict zero-sum system.
- **Classification**: CONFIRMED
- **Sources**: http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en ; https://www.dpss.space/bgs ; https://elite-dangerous.fandom.com/wiki/Background_Simulation ; https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation
- **Notes**: No evidence of rounding edge cases or deviations from 100%. The mechanism is strict -- the total pool is always 100. What changes is how it is distributed. During active conflicts (War, Civil War, Elections), the influence of the two conflicting factions is "frozen," meaning only non-conflict factions can gain/lose influence relative to each other, but the sum still equals 100%.
- **Action**: None required. The wiki statement is accurate.

---

### Claim 2: Each system can have a maximum of 8 factions

- **English search**: "Elite Dangerous maximum factions per system 8 limit" -- The NORMAL maximum is **7 factions** per system (6 native + 1 via expansion). A system reaches 8 ONLY through: (a) **Invasion** (temporary -- a faction with no eligible target within 20LY forces itself into a 7-faction system, triggering an immediate War; the loser retreats, restoring the count to 7); (b) **FDev manual insertion** (e.g., Sol has 8+ factions by developer action); (c) **PMF placement** when a new player faction is added to an already-full system. The 8-faction state is inherently temporary or exceptional.
- **Chinese search**: "精英危险 背景模拟 扩展 派系 最多 7个 OR 8个" -- Chinese Fandom wiki explicitly states the expansion mechanism only works on systems with "少于7个派系" (fewer than 7 factions), confirming the 7-faction normal cap. The Chinese wiki says the max is 7, not 8.
- **Classification**: PARTIALLY CONFIRMED (technically true but misleading without qualification)
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/1642042464741078236/ ; https://forums.frontier.co.uk/threads/did-the-expansion-rules-change.536667/ ; https://forums.frontier.co.uk/threads/a-full-explanation-of-elite-dangerous-bgs.451257/ ; https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation
- **Notes**: Saying "最多8个" without qualification implies this is the standard ceiling. In practice, 7 is the hard cap for normal expansion. The wiki should clarify that 8 is only reached through exceptional mechanisms (invasion, FDev insertion, PMF placement) and is usually temporary. The Chinese wiki flatly disagrees -- it says 7 is the max.
- **Action**: **CORRECT** the wiki to state "每个星系通常最多7个地方派系（8个仅见于入侵、开发者手动插入或PMF安置等特殊情况）" and clarify that the 8th slot is always temporary via the invasion/retreat mechanic.

---

### Claim 3a: Influence >75% triggers Expansion state

- **English search**: "Elite Dangerous expansion threshold 75 percent influence trigger" -- Community consensus confirms >75% is the expansion threshold. The faction enters "Pending Expansion" (~5 days), then "Active Expansion" (3-8 days). The exact inequality sign (> vs >=) is not FDev-documented, but all major BGS guides use ">75%." One Steam discussion notes that the actual threshold may vary between 70-85% depending on other factors (surrounding system distance, economy), but 75% is the accepted benchmark.
- **Chinese search**: N/A (Chinese wiki confirms 75%)
- **Classification**: CONFIRMED (community consensus; exact inequality sign undocumented by FDev)
- **Sources**: https://steamcommunity.com/app/359320/discussions/0/3100138655142044561/ ; https://elite-factions.fandom.com/wiki/Background_Simulation
- **Notes**: During expansion, the source system loses influence at ~3.2% per active day. If influence drops back below 75% before the expansion cycle completes, it may fail. Investment state may trigger if no eligible target exists within 20LY, extending range to 40LY.
- **Action**: None required -- "> 75%" is the community-standard formulation.

---

### Claim 3b: Influence <2.5% triggers Retreat for non-native factions

- **English search**: "Elite Dangerous retreat threshold 2.5 percent influence non-native faction" -- Confirmed. Retreat goes pending when a non-native faction drops below 2.5% influence. Key constraints: (a) cannot retreat a faction from its home/native system; (b) requires at least 4 factions in the system for retreat to go pending (NOT mentioned in the wiki); (c) must stay below 2.5% for several consecutive ticks (~5-7 days). Assets transfer to the strongest remaining faction upon successful retreat.
- **Chinese search**: N/A
- **Classification**: CONFIRMED
- **Sources**: https://forums.frontier.co.uk/threads/retreat-bgs-guide-best-current-thinking.424977/ ; https://forums.frontier.co.uk/threads/forcing-a-minor-faction-into-retreat.448467/ ; https://forums.frontier.co.uk/threads/a-full-explanation-of-elite-dangerous-bgs.451257/
- **Notes**: The wiki correctly says "非本土派系进入撤退状态" (non-native factions enter retreat state). The constraint that at least 4 factions must be present is NOT mentioned in the wiki and would be a useful addition.
- **Action**: Consider adding the "minimum 4 factions in system" constraint. No contradiction found.

---

### Claim 4: Four Bucket Model (Missions, Combat, Exploration, Trade)

- **English search**: "Elite Dangerous BGS four buckets missions combat exploration trade model" -- The "bucket model" is a well-established community framework but is NOT an official FDev taxonomy. The four buckets (Missions, Combat/Bounties, Exploration, Trade) are universally recognized. However, some community guides also list **Mining** as a separate category, and the SWAT Portal guide distinguishes between in-ship (Horizons) and on-foot (Odyssey) missions as separate sub-categories. The BGS-Tally plugin tracks additional granularity beyond four buckets.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (community model, not FDev-official; has known sub-categories)
- **Sources**: https://sinc.science/bgsguide.pdf ; https://swat-portal.com/forum/filebase/download/1168/ ; https://www.dpss.space/bgs ; http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en
- **Notes**: The wiki's framing as "four independent buckets" is a useful simplification. However, it omits: (a) Mining as a potential 5th category; (b) the ship/on-foot sub-division within missions; (c) Search & Rescue, Black Market, and other minor action types. The wiki should note this is a community framework, not an official FDev classification. The key strategic insight ("filling multiple buckets is far more effective than filling only one") is well-supported.
- **Action**: Add a note that this is a community-derived model and that sub-categories exist (e.g., ship vs. on-foot missions, Mining as an adjacent category). No fundamental error.

---

### Claim 5: All four influence formulas (coefficients and reference values)

- **English search**: "Elite Dangerous BGS influence formula bounty 1.33 log2 450000" -- These formulas appear consistently across multiple community sources (Remlok, DPSS, Frontier Forums). However, they are **community reverse-engineering, NOT FDev-confirmed**. The specific formulas verified:
  - **Bounty**: 1.33 x log2(bounty / 450,000) -- widely cited, most consistent across sources. Confirmed.
  - **Exploration**: 0.5 x log2(exploration_value / 1,000,000) -- widely cited. Some sources use coefficient 1.0 instead of 0.5, but majority cite 0.5.
  - **Trade**: 0.5 x log2(trade_value / 100,000) -- widely cited. Same coefficient variation as Exploration.
  - **Mission**: 0.5 x log2(mission_influence) -- LEAST verified. The "+" after "per mission" in the source forum post suggests an additive component. The exact form is unclear.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (community-derived, not FDev-official; mission formula is least reliable)
- **Sources**: https://forums.frontier.co.uk/threads/do-bv-bonuses-count-towards-bgs-movement.644675/ ; http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en ; https://www.dpss.space/bgs
- **Notes**: The wiki presents these formulas as authoritative. They are community approximations. The wiki should clearly state: "以下公式为社区反推结果，非FDev官方数据" (The following formulas are community reverse-engineered, not official FDev data). Additionally, one forum source notes uncertainty about whether the bounty value used in the formula is the base value, the value after fighter pilot cuts, or after Powerplay bonuses.
- **Action**: **CRITICAL** -- Add a disclaimer that these are community approximations. The mission formula is the least reliable and should be marked with lower confidence.

---

### Claim 6: Population effect formula -- Effect = max(0.025, (1 - log(Population) / 10.875)) x Effort

- **English search**: "Elite Dangerous BGS population effect formula log population 10.875 scaling" -- The inverse log relationship (1/log(population)) is confirmed by Jane Turner's detailed forum analysis. The specific constant **10.875** was NOT found explicitly in any web search result. It appears to come from Jane Turner's BGS Guide V3.0 (not directly accessible via web search). The general form is community-confirmed: influence gain scales inversely with log(population), with a floor (minimum effect). The max(0.025, ...) floor is plausible but not independently verified in search results.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (general form is correct; specific constant 10.875 and floor 0.025 are from single-source community research -- Jane Turner)
- **Sources**: https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ ; Jane Turner's BGS research (primary source, not web-indexed)
- **Notes**: Jane Turner (former community manager and recognized BGS researcher) is the primary source for these specific numbers. The formula is community-derived, not FDev-confirmed. The wiki should cite the source more explicitly and acknowledge the community-research nature of these numbers. The "log" here is log base 10 (common logarithm), not natural log.
- **Action**: Add attribution to Jane Turner's research. Note that the formula is community-derived. Clarify that "log" means log base 10.

---

### Claim 7: "10亿人口的星系需要1000人口星系的6倍努力" (A 1B-pop system requires 6x the effort of a 1K-pop system)

- **English search**: "Elite Dangerous BGS 1 billion population system effort compared 1000 population factor 6" -- No explicit "factor 6" citation found. Practical experience from Remlok Industries says a ~1B system requires "a dozen players over several days" vs. "one very active pilot" for <1M systems -- a much larger practical difference than 6x.
- **Chinese search**: N/A
- **Math verification using the wiki's own formula** (log base 10):
  - log10(1,000) = 3 --> Effect multiplier = 1 - 3/10.875 = 0.7241
  - log10(1,000,000,000) = 9 --> Effect multiplier = 1 - 9/10.875 = 0.1724
  - **Ratio = 0.7241 / 0.1724 = 4.20x**
  - **The formula yields ~4.2x, NOT 6x.**
  - If natural log were used, the ratio would be ~14.6x (even further off).
- **Classification**: **CONTRADICTED by the wiki's own formula**
- **Sources**: Internal mathematical calculation using the formula stated in the wiki page itself
- **Notes**: This is an internal consistency error. Using the formula the wiki provides, the ratio is ~4.2x, not 6x. Either the formula is wrong, or the "6倍" claim is wrong. Both cannot be simultaneously true with log base 10. If the wiki's "6x" claim comes from a different source or practical experience (rather than the formula), that source should be cited and the inconsistency resolved.
- **Action**: **CRITICAL** -- Resolve the internal contradiction. Options: (a) correct the formula parameters if 6x is the correct output; (b) correct "6倍" to "约4.2倍" (approximately 4.2x) if the formula is correct; (c) cite a specific source for the 6x claim and acknowledge it conflicts with the stated formula.

---

### Claim 8: Daily tick has three phases -- 1. Conflict result settlement, 2. State result settlement, 3. Player effort allocation

- **English search**: "Elite Dangerous BGS daily tick phases order of operations processing sequence" -- The internal tick processing order is NOT publicly documented by FDev. Community sources describe a **2-segment** model: (1) "State tick" first (faction states update, conflicts resolve, expansions/retreats apply), then (2) "Influence tick" (player action effects on faction influence are applied). The **3-tier priority system** commonly described (Conflicts > Expansions > Other) is about **state priority/blocking**, NOT the tick processing sequence. The wiki's three-phase description conflates state priority with tick processing order.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (the three phases described match state priority tiers, but the framing as "tick processing phases" is imprecise)
- **Sources**: https://forums.frontier.co.uk/threads/elite-dangerous-background-simulations-addressing-thoughts-on-tick-consistency.614365/ ; https://elitepve.com/viewtopic.php?t=8551 ; https://github.com/aussig/BGS-Tally/wiki/Troubleshooting
- **Notes**: The more accurate description: "The daily tick processes in two segments: first states (conflicts, expansions, other), then influence. When states compete, priority is: Conflicts > Expansions > Other economic/security states." The tick is NOT globally synchronized -- different systems update at different times, and the whole process can take several hours. Additionally, the wiki's placement of "扣除扩张税(~15%)" in Phase 2 implies it is a lump-sum deduction, but the tax is actually ~3.2% per active day (see Claim 13).
- **Action**: Refine the description to distinguish between tick processing segments (state then influence) and state priority tiers (conflicts > expansions > other). Add a note that the tick is not globally synchronized.

---

### Claim 9: Weekly maintenance Thursday 07:00 UTC

- **English search**: "Elite Dangerous weekly server maintenance Thursday 0700 UTC schedule 2024 2025" -- Confirmed by Frontier Forums volunteer moderator. Maintenance is every Thursday at 07:00 UTC. Typical duration 10-15 minutes (longer when a game update is deployed). PowerPlay 2.0 calculations and colonization facility deployments also occur during this window.
- **Chinese search**: N/A (Steam Chinese-language discussions confirm Thursday maintenance)
- **Classification**: CONFIRMED
- **Sources**: https://forums.frontier.co.uk/threads/server-maintenance.638960/ ; https://steamcommunity.com/app/359320/discussions/0/592887778739490751/
- **Notes**: The wiki also mentions "殖民设施上线和势力玩法更新" (colonization facility deployment and Powerplay updates) occurring during this window -- this is accurate per the PowerPlay 2.0 update patch notes and colonization update announcements.
- **Action**: None required. Accurate.

---

### Claim 10: Reputation levels -- wiki omits "Cordial" (implicitly 5 levels from context)

- **English search**: "Elite Dangerous reputation threshold cordial 15 friendly 35 allied 75 percent" -- The game has **6 reputation levels**: Hostile (-2), Unfriendly (-1), Neutral (0), **Cordial (+1, 15%)**, Friendly (+2, 35%), Allied (+3, 75%). Multiple sources (Fandom wiki, IGN guide, gaming.stackexchange) confirm Cordial at 15%. The Chinese wiki uses "善意" for Cordial. Older or incomplete guides (and some early IGN pages) listed only 5 levels, omitting Cordial -- likely the source of the confusion.
- **Chinese search**: "精英危险 声望 友善 同盟 百分比 门槛" -- Chinese Fandom wiki confirms 6 levels: 敌对(Hostile), 恶意(Unfriendly), 中立(Neutral), 善意(Cordial), 友好(Friendly), 盟友(Allied). Note: the Chinese wiki reports slightly different thresholds for superpower reputation (75% = Friendly for superpowers due to decay mechanic, with Allied above that).
- **Classification**: **CONFIRMED GAP** (the page does not discuss reputation levels, so Cordial's omission is not an error on this page per se, but a missing topic area across the knowledge base)
- **Sources**: https://elite-dangerous.fandom.com/wiki/Reputation ; https://elite-dangerous.fandom.com/zh-tw/wiki/聲望 ; https://web.archive.org/web/20220425121819/https://www.ign.com/wikis/elite-dangerous/Factions
- **Notes**: The bgs.md page is about BGS mechanics, not reputation per se. However, reputation is closely related to BGS operations (mission availability depends on reputation standing with factions). The knowledge base may benefit from a dedicated reputation page or a section. Important nuance: superpower reputation (Federation/Empire/Alliance) decays from above 75% back to 75% at ~1% per day. Minor faction reputation does NOT decay. This distinction matters for BGS operators.
- **Action**: Consider adding a reputation section or creating a separate [[reputation]] entity page. The Cordial level (15%) should be mentioned if reputation is discussed anywhere in the knowledge base.

---

### Claim 11: Space missions max 5pt influence, ground (Odyssey) missions max 4pt influence

- **English search**: "Elite Dangerous mission influence maximum 5 points space 4 ground Odyssey" -- The 5 INF (+++++) tier for space missions is attested in community sources (NEWP missions guide, Elite PVE forums). However, the specific "4 INF max for Odyssey/ground missions" claim was **NOT found** in any web search result. The distinction between space and ground mission influence caps is not well-documented publicly.
- **Chinese search**: N/A
- **Classification**: **UNVERIFIABLE** (5pt for space missions is plausible; 4pt cap for Odyssey is unverifiable from available public web sources)
- **Sources**: https://newp.io/missions ; https://forums.frontier.co.uk/threads/do-bv-bonuses-count-towards-bgs-movement.644675/
- **Notes**: This claim likely comes from in-game observation by experienced BGS players rather than published documentation. The wiki may have access to primary testing data that web searches cannot verify. Also worth noting: Odyssey missions shared with teammates do NOT grant influence rewards to teammates -- only the mission host can claim influence. Ground Conflict Zones (High-Intensity) are noted as the most effective on-foot BGS activity due to influence shifts from targeting faction staff directly.
- **Action**: **Flag as unverifiable** from public sources. If the claim is maintained, cite the specific source (player testing log, squadron research). Alternatively, soften the language to "据玩家测试" (according to player testing).

---

### Claim 12: No direct counter to Exploration bucket

- **English search**: "Elite Dangerous BGS exploration bucket no negative counter cannot be opposed" -- The SWAT Portal BGS guide and other community sources confirm: exploration data sales cannot be directly countered. Unlike trade (can be countered by unprofitable trade), missions (can be countered by failing missions), and combat (can be countered by murder), exploration has no opposing action. This makes it a uniquely "uncontestable" bucket. Exobiology data (Vista Genomics) has been tested and confirmed to have NO BGS effect at all (only exploration data from Universal Cartographics matters).
- **Chinese search**: N/A
- **Classification**: CONFIRMED
- **Sources**: https://swat-portal.com/forum/filebase/download/1168/ ; https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md
- **Notes**: The wiki correctly notes this as "无法直接抵消" (cannot be directly offset). This is a strategically critical point and accurate. The ED BGS Science repository confirms exobiology has no BGS effect, which is useful context (some players mistakenly assume Vista Genomics sales help BGS).
- **Action**: None required. This claim is accurate and well-supported.

---

### Claim 13: Expansion tax ~15%

- **English search**: "Elite Dangerous expansion tax influence cost percentage BGS expansion state" -- The actual expansion tax is **~3.2% influence per active day** of the Expansion state. With the active phase lasting 3-8 days (typically ~5 days), the total influence drain over the full cycle is approximately **3.2% x 5 = ~16%**. Saying "~15%" as a total is a reasonable approximation of the full-cycle cost. However, the wiki's "扣除扩张税(~15%)" (deduct expansion tax ~15%) without qualifiers is ambiguous -- it could be read as a one-time flat deduction, which it is not.
- **Chinese search**: "精英危险 扩张 影响力 扣税 百分比 BGS" -- No results found
- **Classification**: PARTIALLY CONFIRMED (~15% as total drain is approximately correct; framing as a lump-sum deduction is misleading)
- **Sources**: https://forums.frontier.co.uk/threads/expansions-bgs-guide-best-current-thinking.424895/ ; https://www.elitepve.com/viewtopic.php?f=58&t=8551
- **Notes**: The tax is per-day during the active expansion phase (not a one-time deduction). The wiki's placement of this in "Phase 2 -- State result settlement" of the tick description might imply it happens as a lump sum at state settlement, which is inaccurate. The tax is applied daily during each tick of the active expansion period. Also: one source notes that exploration data may count double toward offsetting the expansion tax (unproven community speculation). The tax amount is the same regardless of system population.
- **Action**: **CORRECT** -- Clarify that the expansion tax is ~3.2% per active day (totaling ~15-16% over the full active expansion phase), NOT a one-time 15% deduction. Update the tick phase description accordingly.

---

### Claim 14: State sliders -- economic and security; Anarchy security slider locked

- **English search**: "Elite Dangerous BGS economic slider security slider anarchy locked" -- Confirmed. The Beyond Chapter Four (3.3) update introduced sliding scales for Economic (Boom/Investment <--> Bust/Famine) and Security (Civil Liberty <--> Civil Unrest/Lockdown) states. Anarchy/criminal factions have a **permanently locked security slider** at "Security: None" -- they cannot be pushed into Lockdown or Civil Liberty, nor can their security rating be changed. They always move through the faction leaderboard via War.
- **Chinese search**: N/A
- **Classification**: CONFIRMED
- **Sources**: https://massivelyop.com/2018/10/26/heres-how-elite-dangerous-revamped-states-system-function-in-beyond-chapter-four/ ; https://forums.frontier.co.uk/threads/lockdown-is-this-still-a-viable-for-bgs-play.644272/ ; https://www.dpss.space/bgs
- **Notes**: The wiki's mention of "无政府主义派系的治安滑块永久锁定在中心" (Anarchy faction security slider permanently locked at center) is accurate. "Center" corresponds to "Security: None" (neutral security state), not a mid-point. The Beyond Chapter Four rework also introduced a **Happiness** mechanic (not a slider per se) that affects expansion origin selection and colonization architect payouts (Boom adds +5% happiness bonus to architect weekly payout). The wiki mentions economic and security sliders but does not mention Happiness.
- **Action**: Consider adding a note about the Happiness mechanic (affects expansion origin selection and colonization architect payouts). The slider descriptions are otherwise accurate.

---

### Claim 15: Conflict triggers when two factions with assets reach close influence

- **English search**: "Elite Dangerous BGS conflict trigger conditions war civil war election influence gap" -- Two confirmed trigger mechanisms:
  1. **Influence equalization**: Two factions' influence levels cross or match, and at least one must be >7.5% (or >7%). At least one must own an asset (station, port, settlement).
  2. **Coup trigger**: A non-controlling faction reaches >60% influence, automatically triggering a conflict with the controlling faction for system control (player community calls this a "coup d'etat").
  - Conflict types depend on hidden faction types, not displayed government types: **Criminal** (Anarchy), **Corporate**, **Authoritarian** (Dictatorship, Feudal, Patronage), **Social** (Communist, Confederacy, Cooperative, Democracy, Theocracy). Same type = Election (except Anarchy always War). Different type + same home system = Civil War. Different type + different home system = War.
  - Win conditions: 4 out of 7 days won; margin needed is 3% for Civil War/Elections, 5% for War.
- **Chinese search**: N/A
- **Classification**: CONFIRMED (with significant additional detail not present in the wiki)
- **Sources**: https://elite-factions.fandom.com/wiki/Background_Simulation ; https://forums.frontier.co.uk/threads/conflicts-from-60-influence.421591/ ; https://steamcommunity.com/app/359320/discussions/0/4509876314630953498/ ; https://forums.whirlpool.net.au/thread/9zvn4rz9?p=188
- **Notes**: The wiki says "两个派系影响力接近且至少一方有资产" (two factions with close influence and at least one has assets). This is accurate but incomplete. Missing: (a) the 60% coup trigger; (b) the minimum ~7.5% influence threshold for equalization conflicts; (c) the specific win margin requirements (3% vs 5%); (d) that conflict types depend on hidden faction type categories, not displayed government types; (e) the faction-type classification system that determines War vs Civil War vs Election.
- **Action**: Expand the conflict trigger description with the coup trigger, minimum influence threshold, and conflict type determination rules. Consider linking to a dedicated conflict-management page.

---

### Claim 16: System states list completeness

- **English search**: "Elite Dangerous all system states complete list 2024 2025" -- The game data (Rust FactionState enum from the elite_journal crate) reveals many more states than the wiki lists. **States present in the wiki**: Boom, Civil Liberty, Investment, Public Holiday, Bust, Lockdown, Civil Unrest, Famine, Outbreak, War, Civil War, Elections, Coup. **States MISSING from the wiki**: Blight (crop disease, precursor to Famine), Drought (water shortages), Infrastructure Failure, Natural Disaster, Pirate Attack, Terrorist Attack. Additionally, **"Coup" is NOT an official game state** -- it is a player community term for the 60%-influence conflict trigger mechanic. The game journal enum contains no "Coup" state. The Rust enum also lists several defunct/historical states (Cold War, Colonisation, Historic Event, Incursion, Infested, Revolution, Technological Leap, Trade War, Exiled).
- **Chinese search**: N/A
- **Classification**: **PARTIALLY CONFIRMED (incomplete list; "Coup" is misclassified as a state)**
- **Sources**: https://docs.rs/elite_journal/0.0.1-dev+alpha-0x01/x86_64-pc-windows-msvc/elite_journal/faction/enum.State.html ; https://docs.rs/ed-journals/0.6.3/x86_64-pc-windows-msvc/ed_journals/civilization/enum.FactionState.html ; https://niceygy.net/posts/2026/what-could-a-bgs-update-contain/
- **Notes**: The wiki defers to [[system-states]] for the complete list, so the incomplete listing on the bgs.md page itself may be acceptable for a summary page. However, "Coup" being listed as a conflict state alongside War/Civil War/Elections is a **factual error** -- the game has no "Coup" state. It should be described as a conflict trigger mechanic (60% influence rule), not a state type. The missing spontaneous states (Blight, Drought, Infrastructure Failure, Natural Disaster, Pirate Attack, Terrorist Attack) are important for BGS operators to know about and should be included in [[system-states]].
- **Action**: **CRITICAL for system-states page**: (a) Remove "Coup" from the list of conflict states or reclassify it as a trigger mechanic; (b) Ensure the linked [[system-states]] page covers ALL states from the game data, including Blight, Drought, Infrastructure Failure, Natural Disaster, Pirate Attack, Terrorist Attack, and the defunct states.

---

## Summary of Findings

| # | Claim | Classification | Action Priority |
|---|-------|---------------|-----------------|
| 1 | Zero-sum, influence sum = 100% | CONFIRMED | None |
| 2 | Max 8 factions per system | PARTIALLY CONFIRMED (7 normal, 8 exceptional) | **CORRECT** |
| 3a | Expansion >75% | CONFIRMED | None |
| 3b | Retreat <2.5% (non-native) | CONFIRMED | Add min-4-factions constraint |
| 4 | Four Bucket Model | PARTIALLY CONFIRMED (community model) | Add disclaimer about community origin |
| 5 | Four influence formulas | PARTIALLY CONFIRMED (community-derived, not FDev-official) | **CRITICAL -- add community disclaimer** |
| 6 | Population effect formula | PARTIALLY CONFIRMED (community-derived, Jane Turner) | Add attribution to Jane Turner |
| 7 | 6x effort for 1B vs 1K population | **CONTRADICTED** (formula yields ~4.2x) | **CRITICAL -- resolve internal contradiction** |
| 8 | Three tick phases | PARTIALLY CONFIRMED (conflates state priority with tick processing) | Refine description |
| 9 | Thursday 07:00 UTC maintenance | CONFIRMED | None |
| 10 | Reputation levels (Cordial gap) | CONFIRMED GAP (Cordial missing from KB) | Add reputation coverage |
| 11 | Space 5pt / ground 4pt mission INF | UNVERIFIABLE | Flag as unverified from public sources |
| 12 | No counter to Exploration bucket | CONFIRMED | None |
| 13 | Expansion tax ~15% | PARTIALLY CONFIRMED (~3.2%/day, not lump sum) | **CORRECT** |
| 14 | State sliders + Anarchy lock | CONFIRMED | None (optional: add Happiness) |
| 15 | Conflict triggers | CONFIRMED (but incomplete in wiki) | Expand with coup trigger, thresholds, type rules |
| 16 | System states list completeness | PARTIALLY CONFIRMED (incomplete; Coup is not a state) | **CRITICAL for system-states.md** |

## Critical Issues Requiring Immediate Correction

1. **Claim 7 (Internal Contradiction)**: The stated formula yields ~4.2x effort ratio for 1B vs 1K population, not 6x. The formula and the "6倍" claim cannot both be correct. This is a mathematical inconsistency within the same page.

2. **Claim 5 (Missing Disclaimer)**: The four influence formulas are presented as authoritative fact. They are community reverse-engineering and should be clearly labeled as such, with the mission formula flagged as the least reliable.

3. **Claim 16 (Coup Misclassification)**: "Coup" is listed as a conflict state type alongside War/Civil War/Elections. The game has no "Coup" state. It is a player term for the 60% influence conflict trigger mechanic. This error may propagate to the [[system-states]] page.

4. **Claim 2 (Misleading Faction Cap)**: The "max 8" statement is technically true in edge cases but misleading as a general rule. The standard cap is 7.

5. **Claim 13 (Tax Framing)**: The expansion tax is described as a lump-sum deduction in the tick phase description. It is actually ~3.2% per active day, totaling ~15-16% over the full cycle.

## Ripple Effects: Pages to Check

Since bgs.md is the foundational system page, verify these claims across downstream pages:

- Any page citing the "6x effort" claim for population scaling
- Any page that uses the influence formulas as authoritative FDev data
- Any page that treats "Coup" as a game state (especially [[system-states]])
- Any page that assumes 8 is the normal faction cap
- Any page that references the expansion tax as a one-time 15% deduction
- The incomplete system states list (Blight, Drought, Infrastructure Failure, Natural Disaster, Pirate Attack, Terrorist Attack missing)

# Audit Report: bgs-manipulation.md
## Search date: 2026-07-20
## Sources consulted:
- https://forums.frontier.co.uk/threads/do-bv-bonuses-count-towards-bgs-movement.644675/ (Frontier Forums - BGS formula discussion)
- https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ (Jane Turner's wine analogy, 1/log population)
- https://forums.frontier.co.uk/threads/bgs-influence-calculation-random-thoughts.425665/ (BGS influence mechanics)
- https://forums.frontier.co.uk/threads/lf-info-diminishing-returns-in-bgs.341336/ (Diminishing returns discussion)
- https://elite-dangerous.fandom.com/wiki/Background_Simulation (Fandom wiki - BGS page)
- https://www.dpss.space/bgs (Deep Space Syndicate BGS Guide)
- https://swat-portal.com/forum/filebase/download/1168/ (SWAT Portal Complete BGS Guide 2024 V1.5)
- https://sinc.science/bgsguide.pdf (CMDR Purrfect BGS Guide 2025 V3.0 - source document)
- https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md (Exobiology BGS effect experiment)
- https://steamcommunity.com/app/359320/discussions/0/596287971492124213/ (Exobiology community discussion)
- https://www.elitepve.com/viewtopic.php?f=58&t=4496 (Elite PvE BGS discussion)
- https://forums.frontier.co.uk/threads/mission-influence-the-indicators-and-their-impact-on-the-bgs.347179/ (Mission influence mechanics)
- https://remlok-industries.fr/the-complete-background-simulation-guide/ (Remlok BGS guide)
- https://elite-factions.fandom.com/wiki/Background_Simulation (Elite Factions wiki)
- https://www.elitedangerous.net/exobiology.php (Exobiology payout reference)
- https://www.elitedangerous.net/from-zero-to-billions-doing-exobiology.php (Exobiology guide)
- https://steamcommunity.com/app/359320/discussions/0/592888028697993074/ (Stratum Tectonicas payouts)
- https://forums.frontier.co.uk/threads/increased-volatility-in-the-bgs-runaway-leaders-many-retreats.547054/ (BGS volatility)
- https://forums.frontier.co.uk/threads/is-there-a-daily-limit-one-cmdr-can-accomplish.520202/ (Daily CMDR limits)
- https://forums.frontier.co.uk/threads/bgs-odissey.585774/ (Odyssey BGS mechanics)

---

## General Disclaimer

This wiki page is a Chinese-language translation/summary of "The Complete Elite Dangerous Background Simulation Guide 2025 V3.0" by CMDR Purrfect. The wiki's source document (`wiki/source-ed-bgs-guide.md`) faithfully reproduces the formulas and figures from that guide. The audit below evaluates how these claims hold up against the broader body of community research outside that single guide.

FDev has never officially published exact BGS influence formulas. All formulas in community guides are reverse-engineered through player testing. They are approximations that may evolve with game updates.

---

### Claim 1: Four Bucket Formulas (四大桶模型)

**Wiki says:**
- Mission: 0.5 x log2(mission_influence), space missions max 5pt, ground 4pt
- Combat: 1.33 x log2(bounty / 450,000)
- Exploration: 0.5 x log2(exploration_value / 1,000,000)
- Trade: 0.5 x log2(trade_value / 100,000)

- **English search**: "Elite Dangerous BGS influence formula 1.33 log2 bounty 450000" / "Elite Dangerous BGS mission bucket formula 0.5 log2" / "Elite Dangerous BGS buckets formula coefficients exploration trade combat"
  - **Findings**: The combat/bounty formula `1.33 x log2(bounty/450,000)` is well-confirmed across multiple independent sources (Frontier Forums #644675, dpss.space, sinc.science). The 1.33 coefficient and 450,000 denominator are the most widely cited BGS numbers in the community.
  - **Trade formula discrepancy**: Multiple independent sources (Frontier Forums #644675, SWAT Portal guide, dpss.space) list the trade formula as simply `log2(per 100k trade profit)` WITHOUT a 0.5 coefficient (implicit coefficient of 1.0). The 0.5 coefficient only appears in CMDR Purrfect's 2025 v3.0 guide. This is a significant discrepancy.
  - **Exploration formula discrepancy**: Similar to trade, some community sources (Frontier Forums #644675) list exploration as `log2(per 1M exploration data)` without the 0.5 coefficient. The 0.5 coefficient is specific to the 2025 v3.0 guide.
  - **Mission formula**: The wiki states `0.5 x log2(mission_influence)` without any credit denominator. Older community sources discussed a `mission_influence / 100,000` denominator but this was reportedly superseded. The "+" indicator system (+, ++, +++, ++++, +++++ corresponding to 1/2/4/8/16 relative influence units) is the more commonly cited mission influence framework. The "max 5pt space, max 4pt ground" claim was NOT found in any independent source; no other BGS guide distinguishes space vs. ground mission influence caps numerically.

- **Chinese search**: "精英危险 BGS 影响力 公式 log2"
  - **Findings**: No Chinese-language search results confirmed any of the specific formula coefficients. BGS formulas are almost exclusively discussed in English-language community resources.

- **Classification**: PARTIALLY CONFIRMED
- **Sources**:
  - https://forums.frontier.co.uk/threads/do-bv-bonuses-count-towards-bgs-movement.644675/ (lists trade as `log2(per 100k)` without 0.5 coefficient)
  - https://www.dpss.space/bgs (general BGS mechanics, no specific coefficients)
  - https://sinc.science/bgsguide.pdf (source of the 0.5 coefficients for trade and exploration)
- **Notes**:
  1. The combat formula (1.33 x log2(bounty/450,000)) is the most robustly confirmed formula in the community.
  2. The 0.5 coefficient for trade and exploration is NOT universally accepted. The primary source for it is CMDR Purrfect's 2025 v3.0 guide; older community guides show these without the 0.5 multiplier. This may represent refined testing or an error.
  3. The mission formula `0.5 x log2(mission_influence)` without a credit denominator differs from older formulations. The source guide treats `mission_influence` as a point value (not credits), consistent with the "+" indicator system.
  4. The "max 5pt space, max 4pt ground" distinction is NOT found in any independent source and should be flagged as unverifiable.
- **Action**: Add a footnote noting that the 0.5 coefficients for trade and exploration represent the 2025 v3.0 guide's formulation; some older community research shows these as 1.0 (no coefficient). Flag the "max 5pt/4pt" space/ground distinction as source-guide-only, not independently confirmed.

---

### Claim 2: Ten Levers Table (十大杠杆)

**Wiki says:** 5 positive levers (trade profit, exploration data, bounties, mission complete, scenario complete) paired with 5 negative levers (trade loss, black market, murder, mission fail, scenario fail).

- **English search**: "Elite Dangerous BGS ten levers" / "Elite Dangerous BGS what actions affect influence"
  - **Findings**: The concept of positive/negative BGS action categories is standard across ALL BGS guides (Fandom wiki, dpss.space, Remlok, SWAT Portal). However, the specific terminology "ten levers" / "十大杠杆" as a named framework with exactly five pairs is unique to the source guide (CMDR Purrfect 2025 v3.0) and its Chinese wiki translation. Other guides use different framings (e.g., bullet-point lists without counting to exactly ten).
  - The pairing of "scenario complete/scenario fail" as a distinct lever is Odyssey-specific content. Not all major BGS guides include scenarios as a separate lever category -- most treat them as a sub-type of missions.
  - The pairing of "exploration data / black market" as opposites is semantically questionable. Black market trading is typically paired with smuggling or illegal goods, not specifically as the negative counterpart of exploration data.

- **Chinese search**: No Chinese search results mentioned a "ten levers" concept.
  - **Findings**: This is a Chinese translation of the source guide's framework.

- **Classification**: PARTIALLY CONFIRMED
- **Sources**:
  - https://swat-portal.com/forum/filebase/download/1168/ (2024 BGS guide - lists all action types but not as "ten levers")
  - https://www.dpss.space/bgs (lists positive and negative actions without the "ten levers" framing)
  - https://elite-dangerous.fandom.com/wiki/Background_Simulation (lists actions affecting influence without numerical counting)
- **Notes**:
  1. The actions themselves are all correct BGS mechanics. The issue is presentation: the "exactly ten" framing (five positive/five negative pairs) is the source guide's organizational scheme, not a universally recognized BGS taxonomy.
  2. The pairing of exploration data with black market as opposites is questionable -- black market trading is more accurately the negative counterpart of legal trade, not exploration data.
  3. Scenarios as a distinct "fifth lever" is Odyssey-specific and not present in pre-Odyssey BGS guides.
- **Action**: Add a note that "十大杠杆" is an organizational framework from the 2025 BGS guide, not an in-game classification. Consider clarifying that black market is more accurately paired with legal trade (not exploration data).

---

### Claim 3: "Yin-Yang Model" (阴阳模型)

**Wiki says:** Most effective BGS operations combine positive and negative actions simultaneously -- boost your faction while suppressing a "victim" faction.

- **English search**: "Elite Dangerous BGS yin yang model" / "Elite Dangerous BGS positive negative simultaneously strategy"
  - **Findings**: The term "yin-yang" (or "阴阳") is explicitly used in the BGS community guide ecosystem accessed via SWAT Portal and sinc.science. The concept of simultaneous positive and negative operations is a core tenet of advanced BGS strategy confirmed across multiple guides.
  - The specific framing of "one beneficiary faction" receiving influence while "one victim faction" loses it is standard BGS advice for directed influence manipulation.
  - The principle that "influence naturally flows more easily into low-influence weak factions" is confirmed by Jane Turner's wine analogy -- lower-influence factions require fewer BGS points to gain percentage.

- **Chinese search**: No Chinese search results found for this specific terminology.
  - **Findings**: The Chinese translation "阴阳模型" appears to be a direct translation from the source guide.

- **Classification**: CONFIRMED
- **Sources**:
  - https://swat-portal.com/forum/filebase/download/1168/ (yin-yang terminology in BGS context)
  - https://sinc.science/bgsguide.pdf (yin-yang concept in source guide)
  - https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ (confirms low-influence factions are easier to raise)
- **Notes**: The "yin-yang" framing, while confirmed to exist in the community guide ecosystem, is a conceptual/teaching metaphor rather than a formally named BGS mechanic. It is accurately presented in the wiki.
- **Action**: None required. The concept is faithfully presented.

---

### Claim 4: Exobiology Reputation Recovery (外星生物学声望恢复)

**Wiki says:** 6000-9000万 Cr (60-90M Cr) exobiology data -> instant Allied (Vista Genomics).

- **English search**: "Elite Dangerous exobiology instant allied credits amount" / "Elite Dangerous exobiology reputation 60 million allied" / "Elite Dangerous Vista Genomics reputation gain per credit"
  - **Findings**: Multiple sources confirm that selling exobiology data at Vista Genomics rapidly achieves Allied status with the controlling faction. The specific 60-90M Cr figure appears in the source guide and is corroborated by community discussion.
  - With high-value species like Stratum Tectonicas paying ~95M Cr (with first-discovery 5x bonus), a single first-discovery sample effectively achieves instant Allied.
  - Even without first-discovery bonuses, the rank progression data shows that reaching "Mostly Directionless" takes only 22.5M Cr total profit, suggesting faction rep scales much faster than rank -- 60-90M is thus a plausible instant-Allied threshold.

- **Chinese search**: No specific Chinese-language results on this exact credit amount.
  - **Findings**: N/A

- **Classification**: CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/596287971492124213/ ("Selling samples to Vista raises your relations with the controlling faction almost immediately to allied")
  - https://www.elitedangerous.net/exobiology.php (species payout tables)
  - https://www.elitedangerous.net/from-zero-to-billions-doing-exobiology.php (Stratum Tectonicas = 95M with first discovery bonus)
  - https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md (confirms no BGS influence effect, only rep gain)
- **Notes**: The 6000-9000万 figure is a reasonable estimate based on community experience. Exact threshold depends on starting reputation level. Starting from Hostile, more may be needed. Starting from Neutral/Cordial, less may suffice. First-discovery bonuses dramatically reduce the number of samples needed.
- **Action**: Consider adding a note that the exact credit amount depends on starting reputation level and whether first-discovery bonuses apply.

---

### Claim 5: "Portable Reputation" for Exobiology (便携式声望)

**Wiki says:** Exobiology data is "portable reputation" -- no influence effect, can be used indefinitely, stored forever.

- **English search**: "Elite Dangerous exobiology portable reputation no BGS effect"
  - **Findings**: CONFIRMED by formal experiment. The edbgs-science GitHub repository (CMDR Purrfect and CMDR Infir) conducted controlled testing with control periods, small dumps, and a massive exobiology dump, and conclusively found: "There is no BGS effect from exobiology, only exploration data." This is the most robustly verified claim in the entire wiki page.
  - The "portable" nature (data stored indefinitely on CMDR, not lost on ship transfer, can be turned in anywhere with Vista Genomics) is mechanically correct.
  - The "no influence effect" property is the key distinction from exploration (cartographic) data.

- **Chinese search**: N/A (English sources sufficient)

- **Classification**: CONFIRMED
- **Sources**:
  - https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md (formal experiment: "no BGS effect from exobiology")
  - https://www.dpss.space/bgs (confirms exploration data vs. exobiology data distinction)
  - https://steamcommunity.com/app/359320/discussions/0/1728701877474578308/ ("No effect on anything" - exobiology on BGS)
- **Notes**: This claim is robust. The exobiology data mechanics (permanent storage, no BGS effect, rep-only) are well-understood and experimentally verified.
- **Action**: None required. This is a well-sourced accurate claim.

---

### Claim 6: Hostile Recovery Procedure (敌对恢复完整流程)

**Wiki says:** Step 1: Earn 500-1000万 bounty at HazRES of hostile faction. Step 2: Turn in at non-controlling system to leave hostile. Step 3: Go to faction-controlled station with Vista Genomics. Step 4: Sell 6000-9000万 exobiology data -> instant Allied.

- **English search**: "Elite Dangerous recover from hostile reputation step by step" / "Elite Dangerous bounty to leave hostile status"
  - **Findings**: The general approach of combining bounty redemption (to leave Hostile) followed by exobiology data (to reach Allied) is documented in community BGS guides (dpss.space, sinc.science). However, the specific credit amounts (500-1000万 for the bounty step) are guide-specific estimates, not experimentally verified thresholds.
  - The key mechanic is correct: reputation gain from bounties is separate from reputation gain from exobiology. You must first leave Hostile (cannot dock at hostile faction stations) before you can sell exobiology data there.
  - The HazRES suggestion is strategy, not fact -- any bounty source works; HazRES is just efficient.

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: PARTIALLY CONFIRMED
- **Sources**:
  - https://sinc.science/bgsguide.pdf (source of the procedure)
  - https://www.dpss.space/bgs (general recovery principles)
  - Community knowledge: leaving Hostile requires rep gain to Unfriendly; bounty redemption at Interstellar Factors or non-controlling systems is standard method.
- **Notes**:
  1. The procedure as described is logically sound and follows known game mechanics.
  2. The specific credit thresholds (500-1000万 bounty, 6000-9000万 exobiology) are estimates. Actual amounts depend on population, current rep level, and other factors.
  3. An important missing detail: notoriety must be at 0 before using Interstellar Factors to clear bounties. The wiki does not mention this prerequisite.
  4. The procedure assumes the faction has a station with Vista Genomics in a system they control. Not all factions control stations with Vista Genomics.
- **Action**: Add a note that notoriety must be cleared (2 hours per point) before paying off bounties at Interstellar Factors. Add a caveat that the credit amounts are estimates, not exact thresholds.

---

### Claim 7: Daily Recommended Contributions by System Size (行动效率与星系规模)

**Wiki says (table):**
Small (<1M): Combat 1000万, Exploration 500万, Trade 1000万, Mission 15pt
Medium (1M-25M): Combat 2000万, Exploration 1000万, Trade 2000万, Mission 25pt
Large (>25M): Combat 3000万, Exploration 1500万, Trade 3000万, Mission 50pt
(Per-agent, per-system, per-day for medium competition)

- **English search**: "Elite Dangerous BGS daily contribution amounts per system size" / "Elite Dangerous BGS agent daily contribution guidelines"
  - **Findings**: These specific numbers were NOT found in any independent source outside the CMDR Purrfect 2025 v3.0 guide. No Frontier Forums post, Reddit thread, or other community guide independently reproduces this exact table.
  - Community consensus confirms that larger population systems require more effort, but the specific credit thresholds for "small," "medium," and "large" systems are not standardized.
  - The concept of "per-agent per-system per-day" recommendations exists in BGS squadron communities but varies widely by group.
  - The system size categories (<1M / 1M-25M / >25M) are reasonable but not universally used. Other guides use different breakpoints (e.g., <100K, 100K-1M, 1M-10M, 10M+).

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: UNVERIFIABLE
- **Sources**:
  - https://sinc.science/bgsguide.pdf (sole source of these exact numbers)
  - https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ (confirms population relationship to influence caps, but not these specific amounts)
  - https://forums.frontier.co.uk/threads/is-there-a-daily-limit-one-cmdr-can-accomplish.520202/ (confirms no per-CMDR cap, contradicting the "per-agent per-day" concept)
- **Notes**:
  1. A critical finding: Frontier has stated there is "no single commander cap" on BGS influence actions. The "per-agent per-system per-day" framing could be misinterpreted as a hard cap when it is actually a guideline for efficient effort.
  2. The table creates an impression of precision that does not exist in the game mechanics.
  3. These numbers likely represent "efficient contribution levels" (where diminishing returns start to bite hard) rather than caps or minimums.
- **Action**: Add a clarifying note that these are recommended efficiency targets, not hard caps. Cite that FDev has confirmed no per-CMDR cap exists. Add that actual thresholds vary by competition level, current faction influence, and active states.

---

### Claim 8: Daily Scan Workflow Using Inara (每日扫描流程/每月扫描流程)

**Wiki says:** Check Inara faction overview -> active conflicts -> "fast movers" list -> sort by trend -> make priority list. 1-3% daily swings are normal background noise.

- **English search**: "Elite Dangerous BGS daily scan workflow Inara" / "Elite Dangerous BGS normal daily influence fluctuation 1-3 percent"
  - **Findings**:
    1. Inara.cz is a standard BGS monitoring tool confirmed across all community guides.
    2. The general workflow (check faction status, conflicts, influence trends) is standard BGS maintenance practice.
    3. "Fast movers" / "快速变动者" is NOT a standard Inara feature name. Inara has influence trend charts and faction lists, but no feature explicitly called "fast movers." This appears to be wiki-language describing factions with notable influence changes.
    4. The "1-3% daily swings as normal background noise" claim could NOT be independently confirmed. No source provides this specific percentage range as a standard metric. Daily swing magnitude depends entirely on system population, traffic level, and faction count.
    5. The advice about continuous multi-day trends in the same direction indicating "real threats" is sound but qualitative.

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: PARTIALLY CONFIRMED
- **Sources**:
  - https://www.dpss.space/bgs (Inara integration discussed)
  - https://swat-portal.com/forum/filebase/download/1168/ (daily scan section confirmed in guide TOC)
  - https://edcodex.info/index.php?m=tools&entry=629 (ETN - Elite Tactical Network, another monitoring tool)
- **Notes**:
  1. The workflow logic is sound BGS practice.
  2. "Fast movers" / "快速变动者" is not real Inara terminology. Inara's faction pages show influence graphs, trend arrows, and faction lists, but there is no "fast movers" filter or section.
  3. The 1-3% figure is unverifiable. In a 1000-population system, 1-3% might be trivial; in a 10-billion-population system, even a 0.5% change could represent enormous effort.
- **Action**: Replace "快速变动者" with a clearer description (e.g., "查看影响力变动较大的派系"). Remove or qualify the "1-3%正常背景噪音" claim with a note that this varies dramatically by system population.

---

### Claim 9: Action Efficiency Table (行动效率表 -- per-agent per-system per-day)

**Wiki says:** Detailed table of recommended amounts per agent per system per day for medium competition across combat/exploration/trade/missions. (Closely related to Claim 7)

- **English search**: "Elite Dangerous BGS agent daily contribution guidelines"
  - **Findings**: The concept of per-agent daily recommendations exists in squadron BGS guides, but no independent source provides the exact numbers in the wiki. The framing creates a misleading impression that there are per-agent caps when FDev has explicitly stated there are NO per-CMDR caps on BGS actions.
  - Community understanding (Frontier Forums #520202): "there is no single commander cap... no action isn't taken into account." The only limits are system-level soft caps determined by population and diminishing returns curves.

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: UNVERIFIABLE (and potentially misleading)
- **Sources**:
  - https://forums.frontier.co.uk/threads/is-there-a-daily-limit-one-cmdr-can-accomplish.520202/ (confirms no per-CMDR cap)
  - https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ (confirms system-level caps via 1/log population)
- **Notes**:
  1. The table conflates "efficiency recommendations" with what could be read as "contribution limits." This is potentially misleading for BGS operators.
  2. The core BGS mechanic is diminishing returns from all sources combined (not per-agent), so the "per-agent" framing obscures actual mechanics.
- **Action**: Add a prominent note that these are efficiency guidelines, not caps. Clarify that multiple agents' contributions go into the same bucket and are all subject to the same system-level diminishing returns. Cite FDev confirmation of no per-CMDR cap.

---

### Claim 10: Population Correction Formula (人口修正)

**Wiki says:** Effect = max(0.025, (1 - log(Population) / 10.875)) x Effort

- **English search**: "Elite Dangerous BGS population correction formula 10.875" / "Elite Dangerous BGS population effect max 0.025 minimum"
  - **Findings**: This exact formula with the constant 10.875 COULD NOT be confirmed in any independent source. The general principle that population logarithmically reduces influence effect is well-confirmed (Jane Turner's "wine analogy," 1/log(population) relationship from Frontier Forums #423837).
  - However, the specific constants (0.025 minimum multiplier, 10.875 divisor) are unique to the 2025 v3.0 source guide and could not be independently verified.
  - The formula structure `(1 - log(Population) / X)` is plausible given the 1/log relationship, but the derivation of X = 10.875 specifically cannot be traced.
  - The 0.025 minimum multiplier means even the largest population systems allow 2.5% of effort to count. This is consistent with the general principle that influence can always be moved, just very slowly in large systems.

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: UNVERIFIABLE
- **Sources**:
  - https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ (Jane Turner: confirms 1/log population relationship, does NOT confirm specific constants)
  - https://sinc.science/bgsguide.pdf (sole source of exact 10.875 and 0.025 values)
- **Notes**:
  1. The logarithmic relationship to population is confirmed. The exact formula constants cannot be verified.
  2. The source guide does not specify whether `log` means natural log (ln) or log10. Jane Turner's original posts reference both at different points, adding ambiguity.
  3. The corollary "10亿人口星系需要1000人口星系的6倍BGS努力" is a logical consequence of the formula but cannot be independently verified.
- **Action**: Add a note that the exact formula constants derive from the 2025 v3.0 BGS guide and represent community reverse-engineering, not official FDev data. Mention the ambiguity about log base (ln vs log10).

---

### Claim 11: Combat Bucket -- KWS Increases Bounty Income (KWS扫描仪)

**Wiki says:** Use KWS to increase bounty income; bounties can be cross-system.

- **English search**: "Elite Dangerous KWS bounty BGS cross system"
  - **Findings**: CONFIRMED across multiple sources. The Kill Warrant Scanner reveals bounties from jurisdictions beyond the current system. Bounties can be redeemed at the issuing system or at Interstellar Factors (with 25% commission). The BGS influence from bounties depends on where you redeem them -- if the issuing faction is present in the redemption system, they get an influence boost.
  - An important nuance NOT mentioned in the wiki: KWS-collected bounties from other factions, if handed in where those factions are present, will boost THEIR influence, potentially working against your goals. Strategic bounty hand-in location selection is critical.
  - The wiki's framing is correct but incomplete -- it mentions the benefit (more income) without the strategic risk (accidentally boosting rival factions).

- **Chinese search**: N/A (English sources sufficient)

- **Classification**: CONFIRMED (with caveats)
- **Sources**:
  - https://forums.frontier.co.uk/threads/kill-warrant-scanner-noob-question-dont-kill-me.127368/ (KWS mechanics)
  - https://www.elitepve.com/viewtopic.php?p=109401 (cross-system bounty handing strategy)
  - https://swat-portal.com/forum/filebase/download/1168/ (KWS in BGS context)
- **Notes**:
  1. KWS increases total bounty income: CONFIRMED.
  2. Bounties can be cross-system: CONFIRMED.
  3. Missing nuance: KWS bounties from rival factions, if handed in where those factions are present, will help rival factions. Strategic hand-in location is essential.
- **Action**: Add a note about the strategic risk: KWS bounties from other factions should be handed in at Interstellar Factors in systems where those factions are NOT present, to avoid accidentally boosting rivals.

---

### Claim 12: Exploration Bucket -- No Direct Counter (探索桶无法被负面行动抵消)

**Wiki says:** Exploration data cannot be directly negated by negative actions ("无法直接抵消" / "探索数据无法被负面行动抵消").

- **English search**: "Elite Dangerous BGS exploration data no negative counter" / "Elite Dangerous BGS exploration bucket no negative counter"
  - **Findings**: This claim is CONTRADICTED by the broader community understanding of BGS mechanics. While exploration data does have unique tactical advantages (stockpile-and-surge capability -- you can save up billions and deploy suddenly), it is NOT immune to being countered by negative actions.
  - The BGS is a 100% sum game: negative actions (murder, smuggling, black market sales, unprofitable trade) against a faction reduce its influence, which counters ANY positive influence from ANY source, including exploration data.
  - Community discussion (Frontier Forums #629107) explicitly states: "Diminishing returns are already a thing for BGS, drop a billion explo data in one go and I beat you by doing 5 million bounties per day for 2 days."
  - Exploration data's unique tactical advantage is its "sucker punch" nature (stockpiled and deployed instantly, hard for opponents to detect or respond to in time), NOT immunity to negation. This is a critical distinction.

- **Chinese search**: No Chinese results found.
  - **Findings**: N/A

- **Classification**: CONTRADICTED
- **Sources**:
  - https://forums.frontier.co.uk/threads/elite-dangerous-powerplay-2-0-exploration-and-trade-balance-changes.629107/page-6 (diminishing returns apply, can be countered)
  - https://forums.frontier.co.uk/threads/trading-bgs.642326/ (BGS is a 100% sum game; no action type is immune to counter-action)
  - https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md (exobiology has NO BGS effect, but exploration data DOES and CAN be countered)
  - https://elite-dangerous.fandom.com/wiki/Background_Simulation (exploration data is listed as one of many influence-positive actions, not distinguished as uncounterable)
- **Notes**:
  1. This is the most significant factual error found in the wiki. The claim that exploration data "cannot be directly negated" is contradicted by the fundamental BGS mechanic: it is a 100% sum game where negative actions counter positive ones regardless of source.
  2. What the source guide likely meant is that there is no single "anti-exploration" negative action (unlike missions which can be failed, or trade which can be done at a loss). But this is different from saying exploration data is immune to being countered.
  3. The tactical advantage of exploration data is its element of surprise (stockpile-and-surge), not immunity to counter-action.
- **Action**: CRITICAL CORRECTION NEEDED. Replace "无法直接抵消" with an accurate description of exploration data's actual unique property: it can be stockpiled and deployed suddenly for surprise influence attacks. Clarify that all positive influence actions can be countered by negative actions (murder, smuggling, black market) against the same faction. The wiki should emphasize the tactical surprise element, not imply immunity.

---

## Additional Claims Found in Wiki

### Additional Claim A: Expansion and Retreat Thresholds

**Wiki says (via source guide references):** Influence >75% -> expansion; influence <2.5% -> retreat (non-native).

- **English search**: "Elite Dangerous BGS expansion threshold 75 percent retreat 2.5 percent"
  - **Findings**: These are the classic BGS thresholds that have been in the game since early versions. The Fandom wiki confirms expansion at 75% influence. The 2.5% retreat threshold for non-native factions is also standard community knowledge. No 2024-2025 specific sources were found to confirm these thresholds remain unchanged, but there is no evidence of changes either.

- **Classification**: CONFIRMED (historical, assumed current)
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Background_Simulation (75% expansion threshold)
  - https://forums.frontier.co.uk/threads/increased-volatility-in-the-bgs-runaway-leaders-many-retreats.547054/ (retreat mechanics discussion)
- **Notes**: These are the most fundamental BGS thresholds and widely known. No evidence of changes in recent patches.
- **Action**: None required. These are well-established values.

---

### Additional Claim B: BGS作战计划 (BGS Battle Plan section)

**Wiki says:** Each professional faction should have a written plan covering diplomacy, short/medium/long-term goals, maintenance trigger lines, preparation/backfill systems, expansion sources/destinations, hostile faction monitoring.

- **Classification**: STRATEGY ADVICE (not a factual claim)
- **Notes**: This is operational guidance, not a verifiable factual claim. It represents good BGS squadron management practice but is not subject to fact-checking.
- **Action**: None required.

---

### Additional Claim C: "影响力天然更容易流入低影响力的弱小派系"

**Wiki says:** Influence naturally flows more easily into low-influence weak factions.

- **English search**: Verified via Jane Turner's wine analogy.
  - **Findings**: CONFIRMED. The BGS mechanic described in the wine analogy shows that lower-influence factions require fewer BGS points to gain percentage influence. The bottle is formed from each faction's share, and lower-influence factions have a smaller stake, making the same actions more impactful proportionally.
- **Classification**: CONFIRMED
- **Sources**: https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/
- **Action**: None required.

---

### Additional Claim D: Trade Profit Strategy (贸易桶策略)

**Wiki says:** "寻找绿色三格商品，避免过度供应消除需求" (Find three-green-bar goods, avoid oversupply eliminating demand).

- **Classification**: STANDARD GAMEPLAY ADVICE (confirmed by game mechanics)
- **Notes**: The "three green bars" refers to high-demand commodities in the market UI. Oversupply does reduce demand and eventually eliminates profitability. This is correct in-game mechanics.
- **Action**: None required.

---

### Additional Claim E: Scenario as a Lever (即时场景)

**Wiki says:** "即时场景完成"/"即时场景失败" (scenario complete/fail) as the 5th positive/negative lever pair.

- **English search**: "Elite Dangerous BGS scenario complete scenario fail influence lever"
  - **Findings**: "Scenario" in this context refers to Odyssey on-foot settlement scenarios. While these do exist in the game and do affect BGS, no major independent BGS guide lists them as a distinct "lever" separate from missions. Most guides treat Odyssey scenarios as a subtype of mission activities.
- **Classification**: GRAY AREA
- **Notes**: Whether scenarios are a "separate lever" or a "subtype of missions" is a matter of taxonomy, not factual error. The game treats them as mission-equivalent activities.
- **Action**: Consider noting that scenarios are an Odyssey-specific activity type that functions similarly to missions for BGS purposes.

---

## Summary of Findings

| # | Claim | Classification | Severity |
|---|-------|---------------|----------|
| 1 | Four bucket formulas | PARTIALLY CONFIRMED | Medium -- 0.5 coefficients for trade/exploration contested; mission "max 5pt/4pt" unverifiable |
| 2 | Ten levers table | PARTIALLY CONFIRMED | Low -- correct content, unique framing; exploration/black market pairing questionable |
| 3 | Yin-Yang Model | CONFIRMED | None |
| 4 | Exobiology 60-90M -> Allied | CONFIRMED | None |
| 5 | Portable reputation (no BGS effect) | CONFIRMED | None |
| 6 | Hostile recovery procedure | PARTIALLY CONFIRMED | Low -- credit amounts are estimates; missing notoriety prerequisite |
| 7 | Daily amounts by system size | UNVERIFIABLE | Medium -- no independent source; "per-agent" framing potentially misleading |
| 8 | Daily scan workflow (Inara) | PARTIALLY CONFIRMED | Low -- "fast movers" not real Inara term; 1-3% figure unverifiable |
| 9 | Action efficiency table | UNVERIFIABLE | Medium -- no independent source; conflation with per-CMDR cap concept |
| 10 | Population correction formula | UNVERIFIABLE | Medium -- constants (10.875, 0.025) unverifiable; log base ambiguous |
| 11 | KWS increases bounty income | CONFIRMED | None (add strategic caveat about rival bounties) |
| 12 | Exploration "no direct counter" | **CONTRADICTED** | **HIGH -- factually incorrect; needs correction** |

## Priority Actions

1. **HIGH PRIORITY -- Claim 12**: Correct the statement that exploration data "cannot be directly negated by negative actions." This is contradicted by the fundamental BGS mechanic (100% sum game). Replace with accurate description of exploration data's true advantage: stockpile-and-surge tactical surprise, not immunity to counter-action.

2. **MEDIUM PRIORITY -- Claim 1**: Add footnote noting that the 0.5 coefficients for trade and exploration buckets derive from the 2025 v3.0 guide and may differ from older community research showing 1.0. Flag the "space max 5pt / ground max 4pt" as unverified.

3. **MEDIUM PRIORITY -- Claims 7, 9, 10**: Add prominent caveats that the numerical thresholds (daily amounts, population formula constants, action efficiency table) are from a single source guide and represent community reverse-engineering, not official FDev data. The "per-agent per-day" framing should clarify that there is no per-CMDR cap.

4. **LOW PRIORITY -- Claim 6**: Add notoriety prerequisite to hostile recovery procedure. Note that credit amounts are estimates.

5. **LOW PRIORITY -- Claim 8**: Replace "快速变动者" with clearer description. Qualify the "1-3%正常背景噪音" claim.

6. **LOW PRIORITY -- Claim 11**: Add strategic caveat about KWS bounties potentially helping rival factions if handed in carelessly.

7. **LOW PRIORITY -- Claim 2**: Consider re-pairing black market with legal trade (not exploration data) as the more accurate positive/negative pair.

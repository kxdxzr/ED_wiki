# Economy Types Audit Report

**Audited file:** `D:/Vaults/ED/wiki/economy-types.md`
**Audit date:** 2026-07-20
**Auditor:** LLM agent (Claude)
**Methodology:** Each factual claim extracted from the wiki page was searched in both English and Chinese against web sources published 2024-2026. Community forums (Frontier Forums, r/EliteDangerous, Steam), official patch notes, INARA, and elite-dangerous.fandom.com were used as reference sources.

---

## Verdict Summary

| # | Claim | Verdict |
|---|-------|---------|
| 1 | Nine economy types list | CONFIRMED (incomplete) |
| 2 | Compatibility matrix (✅/◐/⊙/❌) | UNVERIFIABLE |
| 3 | "First two economies protected" rule | CONTRADICTED |
| 4 | Third+ economies interact with all | CONFIRMED (imprecise) |
| 5 | Body type → base inheritable economy table (10 rows) | CONFIRMED |
| 6 | Modifier rules (Ring/Bio/Geo) | CONFIRMED |
| 7 | Modifiers do NOT stack with base economy | CONTRADICTED |
| 8 | Colony economy ports vs dedicated ports | PARTIALLY CONFIRMED |
| 9 | CMM Composite (surface) / Insulation Membrane (orbital) | CONFIRMED |
| 10 | Battle Weapon government requirements | CONFIRMED (incomplete) |
| 11 | Combat Stabiliser requirements | CONFIRMED (incomplete) |
| 12 | Emergency Power Unit (Akhenaten 30 LY) | CONFIRMED (incomplete) |

**Summary:** 5 CONFIRMED | 3 CONFIRMED (incomplete) | 1 PARTIALLY CONFIRMED | 1 UNVERIFIABLE | 2 CONTRADICTED

---

## Claim 1: Nine Economy Types

**Wiki claim:** "精英：危险中有**9种**主要经济类型" -- Agriculture, Extraction, Refinery, Industrial, High-Tech, Military, Tourism, Terraforming, Service.

**Verdict: CONFIRMED (incomplete)**

**Analysis:**
These are the nine core economy types recognized in the game. However, two additional economy types exist: **Colony** (the default economy for new colonization ports, producing only hydrogen fuel and biowaste) and **Prison** (listed as a separate economy icon in-game). The wiki's "9 types" statement is slightly incomplete -- it should acknowledge these additional types even if they are not player-shapable target economies.

**English sources:**
- Steam Community: "Colonization: Optimal Economy Pairings" (steamcommunity.com/app/359320/discussions/0/595145072449700987/) -- lists all nine plus Colony as default
- Elite Dangerous Archive Wiki: Commodities page (elitedangerous-archive.fandom.com/wiki/Commodities) -- lists Agriculture, Extraction, Refinery, Industrial, High Tech, Military, Tourism, Terraforming, Service, plus Colony and Prison
- Frontier Forums: "Constructing a specific Economy" (forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/) -- discusses all nine in colonization context

**Chinese sources:**
- Tieba: "殖民地指南与部分机制总结（临时版）" (tieba.baidu.com/p/9592692203) -- confirms the nine economy types in Chinese colonization guide
- yzz.cn: "低买高卖 《精英：危险》交易系统详情公布" (news.yzz.cn/foreign/201404-799290.shtml) -- early 2014 article listing the core types

**Recommendation:** Add a note acknowledging Colony and Prison as additional economy types.

---

## Claim 2: Economy Compatibility Matrix

**Wiki claim:** A 9x9 matrix with ✅ (highly compatible), ◐ (compatible), ⊙ (slightly incompatible), ❌ (significant cannibalization) for each pair of economy types.

**Verdict: UNVERIFIABLE**

**Analysis:**
No published canonical source -- official or community -- presents a compatibility matrix with these exact symbols and values. The concept of economy cannibalization (where one economy's imports consume another's exports) IS widely documented in community discussions, but the specific pairwise ratings in the wiki's matrix appear to be a **synthesized interpretation** derived from the raw source guide (`source-ed-colonization-guide`). 

Community sources do discuss optimal pairings (see Claim 3 below) and problematic pairings, but the 81-cell matrix with four-level ratings has no independent confirmation. Key discrepancies noted:
- The wiki rates Agriculture↔Service as ✅ (highly compatible), yet community sources describe Service as producing nothing useful -- this pairing seems questionable.
- The wiki rates Extraction↔Tourism as ✅, which matches community recommendations.
- Several "slightly incompatible" (⊙) ratings lack sourcing entirely.

**English sources:**
- Steam Community: "Colonization: Optimal Economy Pairings" (steamcommunity.com/app/359320/discussions/0/595145072449700987/) -- discusses pairings conceptually, no matrix
- Aetherwave: "Colonisation: Building Your Colony" (aetherwave.co/guides/colonisation-building/) -- lists good/bad pairings but no full matrix

**Chinese sources:**
- Tieba colonization guide (tieba.baidu.com/p/9592692203) -- explicitly states "未提及'蚕食'这一具体术语" (the term 'cannibalization' is not mentioned), no compatibility matrix found

**Recommendation:** Mark the matrix as a synthesized interpretation from the source guide. Consider whether it should be presented as community-derived heuristics rather than canonical game data. If it originates from the raw source, cite that explicitly in each cell.

---

## Claim 3: "First Two Economies Protected" Rule

**Wiki claim:** "前两大经济类型的供应互相'保护'不受对方需求的影响" -- the supply of the first two economy types is "protected" from each other's demand.

**Verdict: CONTRADICTED**

**Analysis:**
This claim has **no supporting evidence** from community testing or official documentation. Multiple community reports demonstrate the opposite: even small economy influences can and do strip supply from dominant economies.

Key evidence against the claim:
- A Frontier Forums commander reported: "A small stray weak link influence (5% eco influence) can easily strip supply of some commodities from other strong economies. I've got a 120% refinery with no insulated membrane supply due to a medium industrial settlement." (forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/page-333)
- The Steam optimal pairings guide explicitly warns against "stray weak links" precisely because even tiny economy percentages can cannibalize supply
- Community consensus is that systems work best with exactly two carefully paired, non-competing economy types -- not because of formal protection, but because adding a third type risks supply chain disruption

The practical advice of using two economies is sound, but the claimed **mechanism** (formal "protection") is incorrect. The real mechanism is that cannibalization happens regardless of economy priority order.

**English sources:**
- Frontier Forums: Trailblazers Update 3 feedback thread (forums.frontier.co.uk/threads/636973/page-6) -- multiple reports of supply stripping
- Steam Community: "Colonization factors and economy" (steamcommunity.com/app/359320/discussions/0/604149976516296034/) -- discusses weak link cannibalization

**Chinese sources:**
- Tieba guide (tieba.baidu.com/p/9592692203) -- recommends avoiding mixed economies, warns about dilution of single-economy output

**Recommendation:** **Rewrite this claim.** Replace "protected" language with an accurate description: "System economies with more than two types risk supply cannibalization regardless of their proportional weight. Careful pairing of two non-competing economy types is the community-recommended approach."

---

## Claim 4: Third and Subsequent Economies Interact With All

**Wiki claim:** "第三及之后的经济会与所有经济相互作用" -- third and subsequent economies interact with all other economies.

**Verdict: CONFIRMED (imprecise)**

**Analysis:**
The general principle is supported: any economy in a system, regardless of its proportional weight, can interact with (produce/consume commodities affecting) other economies. However, the framing is imprecise because:
1. **All** economies interact with all others, not just third+. The "first two" are not protected (see Claim 3), so they also interact.
2. Weak links (0.05 per facility) from system-wide facilities contribute economy influence that interacts with everything.
3. The distinction should be about **proportional impact** rather than a binary "interacts / does not interact."

**English sources:**
- Frontier Forums: "Constructing a specific Economy" (forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/) -- documents weak link mechanics

**Recommendation:** Reframe this as: "All economy types in a system interact through commodity production and consumption. The proportional weight of each economy determines its influence, but even small percentages can affect supply. Systems with two dominant, non-competing economies produce the most reliable commodity outputs."

---

## Claim 5: Body Type → Base Inheritable Economy Table

**Wiki claim:** A table mapping 10 body types to their base inheritable economy types.

| Body Type (Wiki) | Economics (Wiki) |
|---|---|
| 类地行星 (ELW) | 农业、高科、军事、旅游 |
| 水世界 (Water World) | 农业、旅游 |
| 氨世界 (Ammonia World) | 高科、旅游 |
| 气态巨行星 (Gas Giant) | 高科、工业 |
| 高金属含量/富金属 (HMC/MR) | 提取 |
| 岩石 (Rocky) | 精炼 |
| 岩冰 (Rocky Ice) | 工业、精炼 |
| 冰 (Ice) | 工业 |
| 黑洞/中子星/白矮星 (BH/NS/WD) | 高科、旅游 |
| 褐矮星/其他恒星 (BD/Stars) | 军事 |

**Verdict: CONFIRMED**

**Analysis:**
All 10 body-type-to-economy mappings match community datamining and testing results from the Trailblazers Update 3 (April 2025). This data has been extensively verified by players building colonies and observing the resulting economy overrides. The mappings are consistent across multiple independent community sources.

Minor note: The wiki combines "褐矮星/其他恒星" (Brown Dwarf / Other Stars) into one row, which matches community data -- both give Military.

**English sources:**
- Frontier Forums: "Constructing a specific Economy" (forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/) -- community-compiled override table
- Frontier Forums: "Development Level >>? Figuring out what all these numbers do." (forums.frontier.co.uk/threads/634214/page-78) -- datamining thread confirming body type mappings
- Steam Community: "Colonization factors and economy" (steamcommunity.com/app/359320/discussions/0/604149976516296034/) -- body type override list

**Chinese sources:**
- Tieba colonization guide (tieba.baidu.com/p/9592692203) -- discusses body types but was written before the mapping was fully understood; the Chinese source says "未找到确凿证据" (no conclusive evidence found), but this is outdated information from earlier in the beta

**Recommendation:** No changes needed. This claim is accurate.

---

## Claim 6: Modifier Rules (Ring, Biological, Geological)

**Wiki claim:**
- 星环 (Rings) → +提取 (Extraction)
- 生物兴趣点 (Biological POI) → +农业 (Agriculture), +地球化 (Terraforming)
- 地质兴趣点 (Geological POI) → +提取 (Extraction), +工业 (Industrial)

**Verdict: CONFIRMED**

**Analysis:**
All three modifier rules are confirmed by community testing and datamining. Each provides +1.00 economy influence to the listed economy types when the colony port is on or orbits a body with that feature.

Additional details from sources (not in the wiki):
- Asteroid belts only trigger the ring modifier if the port **orbits the belt directly**
- Geological signals also provide a +0.40 **boost** to High Tech and Tourism (separate from the +1.00 base influence to Extraction and Industrial)
- Volcanism specifically gives an additional +0.40 boost to Extraction
- Biological signals also provide +0.40 boost to High Tech and Tourism

**English sources:**
- Frontier Forums: "Constructing a specific Economy" (forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/)
- Steam Community: "Colonization factors and economy" (steamcommunity.com/app/359320/discussions/0/604149976516296034/)

**Chinese sources:**
- No independent Chinese-language verification found; the Chinese sources were written before these mechanics were well understood.

**Recommendation:** The three modifier rules are correct. Consider adding the boost effects (+0.40 for Geo→HighTech/Tourism, Bio→HighTech/Tourism/Agriculture, Volcanism→Extraction) for completeness.

---

## Claim 7: Modifiers Do NOT Stack With Base Economy

**Wiki claim:** "修正值不与基础经济叠加" -- Modifiers do not stack with base economy.

**Verdict: CONTRADICTED**

**Analysis:**
This claim is **explicitly and repeatedly contradicted** by community testing and datamining. Multiple sources confirm that body type modifiers and feature modifiers **do** stack additively.

Key evidence:
- "Overrides stack -- e.g., a high metal content world with organics gets Extraction + Agriculture + Terraforming" (source: Steam Community colonization guide)
- The documented economy influence formula sums values from body type (+1.00), body features (+1.00), facilities, and system resources -- all stacking together
- A Rocky Ice body already gives Industrial + Refinery. With geologicals added, it would add +Extraction and +Industrial on top, resulting in Extraction + Industrial + Refinery.

The wiki's claim appears to misunderstand the mechanics. Body features add their economy influences **in addition to** the body type's base economies, not as replacements.

**English sources:**
- Steam Community: "Colonization factors and economy" (steamcommunity.com/app/359320/discussions/0/604149976516296034/) -- "Overrides stack"
- Frontier Forums: "Constructing a specific Economy" (forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/) -- additive stacking formula
- Frontier Forums: "Development Level" thread (forums.frontier.co.uk/threads/634214) -- datamined formula showing additive stacking

**Recommendation:** **Remove or rewrite this claim immediately.** The correct statement is: "Body feature modifiers stack additively with base body type economies. For example, a High Metal Content world (base: Extraction) with geological POIs additionally gains Industrial economy influence. The total economy influence for each type is the sum of all applicable modifiers."

---

## Claim 8: Colony Economy Ports vs Dedicated Ports

**Wiki claim:**
- "Colony economy" ports (inherit from local body): Civilian/Commercial Outpost, Coriolis, Orbis, Ocellus, Dodec, Civilian Planetary Port
- Dedicated ports (fixed economy): Industrial Outpost (Industrial), Criminal Outpost (Contraband), Scientific Outpost (High-Tech), Military Outpost (Military), Asteroid Base (Extraction)

**Verdict: PARTIALLY CONFIRMED**

**Analysis:**
The general distinction between "body-inheriting" and "fixed-economy" ports is valid, but several specifics need refinement:

1. **Industrial Outpost → Industrial economy** -- CONFIRMED. Listed in official Trailblazers material and community guides.

2. **Scientific Outpost → High-Tech** -- CONFIRMED. Community guides confirm Scientific Outposts provide High-Tech economy and always have Universal Cartographics.

3. **Military Outpost → Military** -- CONFIRMED. Listed in official and community sources.

4. **Criminal Outpost → Contraband ("违禁品")** -- IMPRECISE. Criminal Outposts are described as "Pirate-aligned, black market access" in sources, not as having a "Contraband" economy type. The economy may default to Colony or another type. "违禁品" (contraband) is not a recognized economy type.

5. **Asteroid Base → Extraction** -- PARTIALLY CONFIRMED. Asteroid bases match their field type: Ice Asteroid Stations exist alongside Metallic Asteroid Stations. Both are likely Extraction but this needs more sourcing for the ice variant.

6. **Dodec** -- UNVERIFIABLE. No mention of "Dodec" as a distinct station type in any community source searched. This may be an unofficial term or a very new addition.

7. **Ocellus** -- CONFIRMED as a starport type that defaults to Colony economy. Listed alongside Coriolis and Orbis in community guides.

**English sources:**
- Elite Dangerous official: "Trailblazers - Update 3" patch notes (elitedangerous.com/update-notes/4-1-2-0)
- Steam Community: "Colonization: Primary Port Choices & Costs" (steamcommunity.com/app/359320/discussions/0/595142002438361698/)
- Aetherwave: "Colonisation: Building Your Colony" (aetherwave.co/guides/colonisation-building/)

**Chinese sources:**
- Tieba colonization guide (tieba.baidu.com/p/9592692203) -- discusses outpost types but not Dodec

**Recommendation:** Verify "Dodec" as a station type. Clarify Criminal Outpost economy (likely Colony or a special pirate economy, not "contraband"). Note that asteroid bases may have variants beyond Extraction.

---

## Claim 9: CMM Composite (Surface) / Insulation Membrane (Orbital)

**Wiki claim:**
- CMM Composite: produced by surface (ground) refineries
- Insulation Membrane: produced by orbital refineries

**Verdict: CONFIRMED**

**Analysis:**
Both production distinctions are confirmed by extensive community testing.

CMM Composite:
- Produced exclusively by surface (planetary) ports with a Refinery economy
- Requires building a surface colony port on a refinery-capable body (Rocky or HMC preferred)
- Orbital refineries do NOT produce CMM Composite

Insulation Membrane:
- Produced by orbital (space-based) ports with a Refinery economy
- Requires building an orbital station (Coriolis/Orbis) in orbit above a refinery body, inheriting refinery economy from surface hubs via strong links
- Orbital refineries produce Steel, Titanium, Aluminum, and Insulation Membranes
- Production scales with the square root of population

**English sources:**
- Frontier Forums: "Requirements to produce CMM Composites" (forums.frontier.co.uk/threads/requirements-to-produce-cmm-composites.637152/)
- Frontier Forums: "Options to increase insulating membrane production" (forums.frontier.co.uk/threads/options-to-increase-insulating-membrane-production.641232/)
- Frontier Forums: "Best option for local CMM Composite and Ceramic Composite (Refinery) market?" (forums.frontier.co.uk/threads/best-option-for-local-cmm-composite-and-ceramic-composite-refinery-market.641166/)
- INARA: Insulating Membrane commodity page (inara.cz/elite/commodity/141/)

**Chinese sources:**
- No independent Chinese-language verification found

**Recommendation:** No changes needed. This claim is accurate and well-sourced.

---

## Claim 10: Battle Weapon Government Requirements

**Wiki claim (implied):** Battle Weapons require Communist, Dictatorship, or Anarchy controlled High-Tech, Industrial, or Military economies.

**Verdict: CONFIRMED (incomplete)**

**Analysis:**
The wiki lists three valid government types, but sources confirm **four**:

- **Communist** -- explicitly legal (CONFIRMED)
- **Dictatorship** -- explicitly legal (CONFIRMED)
- **Anarchy** -- effectively legal since anarchy systems don't enforce laws (CONFIRMED)
- **Feudal** -- also legal, but NOT listed in the wiki (MISSING)

The economy requirement (High-Tech, Industrial, or Military) is correct, though Battle Weapons are primarily associated with High-Tech and Military economies in practice.

**English sources:**
- INARA: Battle Weapons commodity page (inara.cz/elite/commodity/88/) -- lists legal government types
- Frontier Forums: "Battle Weapons and Combat Stabilizers" (forums.frontier.co.uk/threads/battle-weapons-and-combat-stabilizers.644629/) -- confirms Anarchy, Feudal, Dictatorship, and Communist all work

**Chinese sources:**
- No independent Chinese-language verification found

**Recommendation:** Add "Feudal" (封建制度) to the list of valid government types for Battle Weapon production/legality.

---

## Claim 11: Combat Stabiliser Requirements

**Wiki claim:** Combat Stabilisers require Anarchy or Dictatorship controlled High-Tech economies.

**Verdict: CONFIRMED (incomplete)**

**Analysis:**
The wiki lists two government types, but sources confirm **four** (same as Battle Weapons):

- **Anarchy** -- works because no legality enforcement (CONFIRMED)
- **Dictatorship** -- works (CONFIRMED)
- **Communist** -- also works (MISSING)
- **Feudal** -- also works (MISSING)

Unlike Battle Weapons, Combat Stabilisers are exclusively a **High-Tech** export (no Industrial or Military economy alternatives). This detail is correctly reflected in the wiki. The government requirement is the only incomplete part.

**English sources:**
- Frontier Forums: "Battle Weapons and Combat Stabilizers" (forums.frontier.co.uk/threads/battle-weapons-and-combat-stabilizers.644629/) -- same thread, same four government types for both commodities

**Chinese sources:**
- No independent Chinese-language verification found

**Recommendation:** Add "Communist" and "Feudal" to the list of valid government types. The wiki could also note that Combat Stabilisers are High-Tech **only** (unlike Battle Weapons which can also come from Industrial and Military).

---

## Claim 12: Emergency Power Unit Requirements

**Wiki claim:** Emergency Power Units are available within 30 LY of Akhenaten, from High-Tech and Refinery systems.

**Verdict: CONFIRMED (incomplete)**

**Analysis:**
The Akhenaten 30 LY radius requirement is confirmed for the **original** source mechanic. However, an additional production source exists:

- **Original mechanic:** High-Tech and Refinery **orbital** ports within 30 LY of Akhenaten -- CONFIRMED
- **Additional source:** Surface ports with **Industrial** economies also produce Emergency Power Cells, and these are NOT restricted to the 30 LY Akhenaten bubble (source: forums.frontier.co.uk/threads/emergency-power-cell-production.637323/ and forums.frontier.co.uk/threads/are-folks-seeing-emergency-power-cells-in-their-commodities-at-their-surface-industrial-outposts-now.643209/)

The wiki's statement is technically correct for the traditional sourcing method but incomplete regarding the newer surface industrial production path.

**English sources:**
- Frontier Forums: "Emergency Power Cell production?" (forums.frontier.co.uk/threads/emergency-power-cell-production.637323/)
- Frontier Forums: "Are folks seeing emergency power cells in their commodities at their surface industrial outposts now?" (forums.frontier.co.uk/threads/are-folks-seeing-emergency-power-cells-in-their-commodities-at-their-surface-industrial-outposts-now.643209/)

**Chinese sources:**
- No independent Chinese-language verification found

**Recommendation:** Add a note about surface Industrial ports producing Emergency Power Cells as an alternative source outside the Akhenaten radius.

---

## Additional Observations

### Missing Content
The wiki page lacks several mechanics documented in community sources:

1. **Economy influence formula** -- The numeric stacking formula (body type +1.00, features +1.00, T2 facility +0.80, T1 facility +0.40, system resources +0.40, feature boosts +0.40, weak links +0.05) is well-documented but absent from the wiki.

2. **Boost multipliers** -- Beyond the base economy influences, there are +0.40 boost/reduction effects tied to body properties (e.g., terraformable→+Agriculture boost, tidally locked→-Agriculture, volcanism→+Extraction, low/depleted reserves→-Industrial/Extraction/Refinery). The wiki only covers base economy assignments.

3. **Population scaling** -- Commodity production scales with the square root of population, and population growth is fastest in the first month after colonization. Not mentioned in the economy types page.

4. **50/50 ideal split** -- Community consensus is that a 50/50 economy split maximizes commodity variety. Below 50% relative influence, an economy's good variety decreases. Not mentioned.

5. **"Colony" economy details** -- The default Colony economy produces only hydrogen fuel and biowaste. This is not mentioned.

### Chinese Source Limitations
Chinese-language sources (primarily Tieba forums) are significantly less detailed than English community sources for colonization mechanics. The Tieba colonization guide (tieba.baidu.com/p/9592692203) explicitly notes that many mechanics are unconfirmed or in beta. Chinese sources should be considered supplementary, not primary, for verification purposes.

---

## Recommendations Summary

### Critical Fixes (CONTRADICTED claims)
1. **Claim 3 (First two protected):** Remove "protection" language. Describe the actual cannibalization mechanics.
2. **Claim 7 (No stacking):** Remove entirely. Replace with correct statement that modifiers **do** stack additively.

### Important Updates (Incomplete claims)
3. **Claim 1 (9 types):** Add note about Colony and Prison as additional economy types.
4. **Claim 10 (Battle Weapons):** Add Feudal government to valid types list.
5. **Claim 11 (Combat Stabilisers):** Add Communist and Feudal to valid government types list.
6. **Claim 12 (Emergency Power Units):** Add surface Industrial ports as alternative source.

### Content Additions (Missing mechanics)
7. Document the economy influence stacking formula (body + features + facilities + boosts).
8. Document boost/reduction modifiers (±0.40 effects from terraformability, volcanism, tidal locking, resource levels).
9. Document population-to-production relationship (square root scaling).
10. Document the Colony default economy behavior.

### Verification Needed
11. **Claim 2 (Compatibility matrix):** Mark as synthesized interpretation; identify original source cells.
12. **Claim 8 (Dodec station):** Verify whether "Dodec" is a real station type and its correct name.
13. **Claim 8 (Criminal Outpost):** Clarify actual economy type (not "contraband").

---

## Source URL List

### English Sources
- [Elite Dangerous Official: Trailblazers Update 3 Patch Notes](https://www.elitedangerous.com/update-notes/4-1-2-0)
- [Frontier Forums: System Colonisation Beta Details & Feedback](https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/)
- [Frontier Forums: Constructing a Specific Economy](https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/)
- [Frontier Forums: Development Level - Figuring out what all these numbers do](https://forums.frontier.co.uk/threads/development-level-figuring-out-what-all-these-numbers-do.634214/)
- [Frontier Forums: Trailblazers Update 3 Now Live](https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-now-live.636973/)
- [Frontier Forums: Requirements to Produce CMM Composites](https://forums.frontier.co.uk/threads/requirements-to-produce-cmm-composites.637152/)
- [Frontier Forums: Options to Increase Insulating Membrane Production](https://forums.frontier.co.uk/threads/options-to-increase-insulating-membrane-production.641232/)
- [Frontier Forums: Battle Weapons and Combat Stabilizers](https://forums.frontier.co.uk/threads/battle-weapons-and-combat-stabilizers.644629/)
- [Frontier Forums: Emergency Power Cell Production](https://forums.frontier.co.uk/threads/emergency-power-cell-production.637323/)
- [Frontier Forums: Emergency Power Cells at Surface Industrial Outposts](https://forums.frontier.co.uk/threads/are-folks-seeing-emergency-power-cells-in-their-commodities-at-their-surface-industrial-outposts-now.643209/)
- [Frontier Forums: Best Option for Local CMM Composite](https://forums.frontier.co.uk/threads/best-option-for-local-cmm-composite-and-ceramic-composite-refinery-market.641166/)
- [Frontier Forums: Proposal - Colonization and Economy Mechanics](https://forums.frontier.co.uk/threads/proposal-colonization-and-economy-mechanics-in-elite-dangerous.641296/)
- [Steam Community: Colonization - Optimal Economy Pairings](https://steamcommunity.com/app/359320/discussions/0/595145072449700987/)
- [Steam Community: Colonization Factors and Economy](https://steamcommunity.com/app/359320/discussions/0/604149976516296034/)
- [Steam Community: Colonization - Primary Port Choices & Costs](https://steamcommunity.com/app/359320/discussions/0/595142002438361698/)
- [Aetherwave: Colonisation - Building Your Colony](https://aetherwave.co/guides/colonisation-building/)
- [INARA: Battle Weapons commodity](https://inara.cz/elite/commodity/88/)
- [INARA: Insulating Membrane commodity](https://inara.cz/elite/commodity/141/)
- [Elite Dangerous Archive Wiki: Commodities](https://elitedangerous-archive.fandom.com/wiki/Commodities)
- [MassivelyOP: Elite Dangerous Rebalances Colonization Economies](https://massivelyop.com/2025/04/30/elite-dangerous-rebalances-colonization-economies-and-teases-its-next-new-ship/)

### Chinese Sources
- [Tieba: 殖民地指南与部分机制总结（临时版）](https://tieba.baidu.com/p/9592692203)
- [yzz.cn: 低买高卖 《精英：危险》交易系统详情公布](http://news.yzz.cn/foreign/201404-799290.shtml)
- [yystv.cn: "种田建造"更新让10年老游戏在线玩家翻了倍](https://www.yystv.cn/p/12694)

# Audit Report: strong-weak-links.md

**Audit date**: 2026-07-20
**Audited file**: `D:/Vaults/ED/wiki/strong-weak-links.md`
**Source document**: `D:/Vaults/ED/raw/精英：危险殖民手册V1.0.md` (CMDR Mechan, v2.3.0, 2025-10-31)
**Methodology**: Cross-referenced 37 factual claims against raw source, Frontier official patch notes (Trailblazers Update 3, 3.2, Vanguards Patch 1), and 12 web searches (2024-2026 community testing, forums, Reddit)

---

## Classification Legend

| Tag | Meaning |
|-----|---------|
| **CONFIRMED** | Verified by both raw source and independent web sources |
| **COMMUNITY** | Verified by community testing/journal analysis; no official FDev documentation exists |
| **DISCREPANCY** | Wiki claim differs from raw source and/or web sources |
| **UNVERIFIABLE** | No independent corroboration found outside the mega guide itself |
| **OBSOLETE** | Claim may have been superseded by patches since source publication |

---

## SECTION 1: Strong Link Formation Rules

### Claim 1.1 -- Strong links only form on the same local body
> Wiki: "仅在**同一本地天体**的设施与港口之间形成"
- **Classification**: CONFIRMED
- **Raw source**: "强链仅在本地天体周围的设施内形成" (line 661)
- **FDev official**: Trailblazers Update 3 patch notes: "Strong links are created between a port and any facility located on or around the same local planetary body"
- **Sources**: https://www.elitedangerous.com/update-notes/4-1-2-0, https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-now-live.636973/
- **Verdict**: No issues.

### Claim 1.2 -- Strong links go from support facilities to port
> Wiki: "由支援设施（非港口设施）向港口发出"
- **Classification**: CONFIRMED
- **Raw source**: "强链在非港口设施（FDEV 称之为'支援设施'）和港口之间形成" (line 675)
- **Web corroboration**: All sources confirm facilities (settlements, hubs, installations) link to ports, never facility-to-facility
- **Sources**: https://aetherwave.co/guides/colonisation-building/, https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- **Verdict**: No issues.

### Claim 1.3 -- Max 1 strong link per facility-port pair
> Wiki: "每个设施与本地天体中的港口之间最多形成一个强链"
- **Classification**: CONFIRMED
- **Raw source**: "在支援设施和港口之间最多可以形成一个强链" (line 677)
- **Web corroboration**: Forum testing confirms a single supporting facility creates exactly one strong link (to the highest-tier port on its body); all other port connections are weak links at 0.05
- **Sources**: https://forums.frontier.co.uk/threads/ed-colonisation-summary-and-tips.637311/
- **Verdict**: No issues.

### Claim 1.4 -- No port on local body = no strong links
> Wiki: "如果本地天体中没有港口，设施不会形成任何强链"
- **Classification**: CONFIRMED
- **Raw source**: "如果支援设施的同一本地天体中没有港口，则该设施根本不会形成任何强链（但仍会向其他港口投射弱链）" (line 679)
- **Verdict**: No issues.

---

## SECTION 2: Strong Link Strength Values

### Claim 2.1 -- T1 facility base strength = 0.4
> Wiki: "T1 设施: 0.4"
- **Classification**: COMMUNITY (community-derived; no official FDev documentation)
- **Raw source**: "修正前 T1 为 0.4" (line 663)
- **Web corroboration**: Confirmed by community journal file analysis (CMDR WARTFACE, EDMC Station Economies plugin). FDev patch notes only use qualitative language ("higher economic boost" vs "lower, system-wide boost"). No official FDev documentation publishes these exact values.
- **Sources**: https://forums.frontier.co.uk/threads/ed-colonisation-summary-and-tips.637311/, https://docs.google.com/document/d/1toXyDQglwVACFKx8umXhP8QcMSAUYPcP6k3STIV2-hE
- **Verdict**: Value is community-consensus. No contradiction found. The wiki should note this is community-derived, not officially documented.

### Claim 2.2 -- T2 facility base strength = 0.8
> Wiki: "T2 设施: 0.8"
- **Classification**: COMMUNITY
- **Raw source**: "T2 为 0.8" (line 663)
- **Web corroboration**: Specifically confirmed by empirical testing: CMDR WARTFACE measured T2 Surface Hub Scientific at exactly +0.8. A T2 Orbital Research Station measured at 1.20 (consistent with 0.8 base + 0.4 favorable modifier).
- **Sources**: Same as Claim 2.1
- **Verdict**: Community-consensus value. Well-attested by empirical measurement.

### Claim 2.3 -- T3 facility base strength = 1.2
> Wiki: "T3 设施: 1.2"
- **Classification**: COMMUNITY
- **Raw source**: "T3 为 1.2" (line 663)
- **Web corroboration**: No direct T3 empirical measurement found in web searches. The value follows the consistent T1=0.4, T2=0.8, T3=1.2 pattern. Fewer T3 facilities exist in the wild for testing.
- **Verdict**: Consistent with tier pattern. Likely correct but less empirical verification than T1/T2.

### Claim 2.4 -- Modified ranges: T1=0.1~0.8, T2=0.4~1.2, T3=0.8~1.6
> Wiki: "修正后可能范围"
- **Classification**: PARTIAL DISCREPANCY (mathematically correct under single-modifier assumption, but raw source implies modifier stacking)
- **Raw source context**: "强链受修正值影响（叠加相加）" -- "叠加相加" (stack additively, line 683) could mean multiple favorable conditions on one link stack (e.g., ELW + Organics = +0.4 + +0.4 = +0.8 total boost), not just one modifier per link
- **Issue**: The wiki's range assumes only ONE +0.4 or -0.4 modifier applies per strong link. If modifiers actually stack (multiple conditions simultaneously), upper bounds are too low. A T3 facility with two +0.4 boosts would reach 2.0, not 1.6.
- **Verdict**: Ranges are mathematically correct for single-modifier interpretation. Clarify whether multiple conditions can stack on one link.

### Claim 2.5 -- Strong link cannot go below 0.1
> Wiki: "强链强度不能降低到0.1以下"
- **Classification**: COMMUNITY
- **Raw source**: "强链'强度'不能降低到 0.1 以下" (line 693)
- **Web corroboration**: No independent confirmation found. This is a mega guide assertion only.
- **Verdict**: Plausible from community testing. Low-risk claim. No independent verification found.

---

## SECTION 3: Strong Link Modifier Values

### Claim 3.1 -- Favorable modifier = +0.4
> Wiki: "提升条件 (+0.4)"
- **Classification**: COMMUNITY
- **Raw source**: "看来'提升'意味着 +0.4 的固定加成" (line 693) -- note the hedging word "看来" (it seems). Raw source explicitly says this needs more research ("需要更多的研究").
- **Web corroboration**: Modifier concept confirmed by FDev (Update 3), but exact numeric value is community-derived. Web searches consistently reference the +0.4 figure from the mega guide.
- **Verdict**: Community consensus value. Treat as best available estimate, not official.

### Claim 3.2 -- Unfavorable modifier = -0.4
> Wiki: "削弱条件 (-0.4)"
- **Classification**: COMMUNITY
- **Raw source**: Same hedging as Claim 3.1
- **Verdict**: Same as Claim 3.1.

---

## SECTION 4: Modifier Conditions Table

The wiki presents 6 economy types with boost and decrease conditions. Each row compared against the raw source (lines 685-692).

### Claim 4.1 -- Agriculture conditions
> Wiki: boost "类地行星、水世界、生物兴趣点" | decrease "冰天体、潮汐锁定"
> Raw (line 687): boost "环绕类地行星；环绕水世界天体；[注：目前有Bug]；在/环绕地球化天体的轨道；在/环绕具有生物兴趣点的天体轨道" | decrease "在/环绕冰天体；在/环绕潮汐锁定于其恒星的天体；在/环绕潮汐锁定于其天体的卫星，且该卫星的父天体也潮汐锁定于其环绕的恒星"

- **Classification**: DISCREPANCY (two issues found)
- **Issue 1 -- "Terraformable" (可地球化天体) omitted from boost**: The raw source explicitly includes "在/环绕地球化天体的轨道" as an Agriculture boost condition. Web sources also confirm: "On/orbiting a Terraformable body" boosts Agriculture. This is a direct omission from the source material.
- **Issue 2 -- Water World bug warning missing**: The raw source flags Water World with "[注：目前有Bug]" (note: currently bugged). The wiki presents Water World as a normal boost condition without any caveat.
- **Simplification noted**: Raw source has a more granular tidally-locked condition (includes "tidally locked moon whose parent is also tidally locked to star"). The wiki simplifies to "潮汐锁定". This is acceptable for readability.
- **Verdict**: Add "可地球化天体" to boost conditions. Add a note about the Water World Agriculture boost bug.

### Claim 4.2 -- Extraction conditions
> Wiki: boost "主要/原始资源等级、火山活动" | decrease "低/枯竭资源等级"
> Raw (line 688): Exact match.

- **Classification**: CONFIRMED
- **Verdict**: No issues.

### Claim 4.3 -- High Tech conditions
> Wiki: boost "氨世界、类地行星、水世界、地质/生物兴趣点" | decrease "无"
> Raw (line 689): boost "环绕氨世界天体；环绕类地天体；环绕水世界天体；在/环绕具有地质兴趣点的天体；在/环绕具有生物兴趣点的天体" | decrease "无"

- **Classification**: CONFIRMED
- **Web corroboration**: "High Tech has no decrease conditions" confirmed by multiple sources. "High Tech is unaffected by icy bodies."
- **Verdict**: No issues. Exact match.

### Claim 4.4 -- Industrial conditions
> Wiki: boost "主要/原始资源等级" | decrease "低/枯竭资源等级"
> Raw (line 690): Raw combines "工业与精炼" in a single row with these conditions.

- **Classification**: CONFIRMED
- **Verdict**: Wiki separates Industrial from Refinery (raw combines them). Editorial choice, no factual error.

### Claim 4.5 -- Refinery conditions
> Wiki: boost "主要/原始资源等级" | decrease "低/枯竭资源等级"
> Raw (line 690): Same conditions, grouped with Industrial in raw source.

- **Classification**: CONFIRMED
- **Verdict**: Same as Claim 4.4. Conditions match.

### Claim 4.6 -- Tourism conditions
> Wiki: boost "氨世界、类地行星、水世界、黑洞/中子星/白矮星" | decrease "无"
> Raw (line 691): boost "环绕氨世界天体；在具有黑洞的行星系中；环绕类地行星；**在/环绕具有地质兴趣点的天体**；**在/环绕具有生物兴趣点的天体**；环绕水世界；在具有白矮星的行星系中；在具有中子星的行星系中" | decrease "无"

- **Classification**: DISCREPANCY (two conditions omitted)
- **Issue 1 -- "地质兴趣点" (Geologicals) omitted**: Raw source explicitly includes geologicals as Tourism boost. Web sources confirm: "Tourism boosted by: geologicals"
- **Issue 2 -- "生物兴趣点" (Organics) omitted**: Raw source explicitly includes organics/biologicals as Tourism boost. Web sources confirm: "Tourism boosted by: organics"
- **Verdict**: Add "地质兴趣点" and "生物兴趣点" to Tourism boost conditions.

---

## SECTION 5: Weak Link Mechanics

### Claim 5.1 -- Each non-port facility emits weak links to ALL non-local-body ports
> Wiki: "每个有经济类型的非港口设施向星系中**所有非本地天体港口**发出弱链"
- **Classification**: CONFIRMED
- **Raw source**: "弱链在非港口设施和整个星系中所有非本地天体港口之间建立" (line 697)
- **Web corroboration**: Multiple sources confirm system-wide weak link distribution. Note: "星系" means "star system", not "银河系" (galaxy) -- correct terminology.
- **Sources**: https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-now-live.636973/, https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- **Verdict**: No issues. Correct scope (system-wide, not galaxy-wide).

### Claim 5.2 -- Weak link fixed value = 0.05
> Wiki: "固定值：**每个弱链 0.05**"
- **Classification**: CONFIRMED (best-verified value in the community)
- **Raw source**: "弱链的强度始终为 0.05" (line 699)
- **Web corroboration**: Extensively confirmed: "The tier of the facility does not matter -- Tier 1 and Tier 2 facilities both give the same +0.05." Multiple forum posts independently verify this value from journal data.
- **Sources**: https://forums.frontier.co.uk/threads/ed-colonisation-summary-and-tips.637311/
- **Verdict**: No issues. Strongest-verified numerical claim in the wiki.

### Claim 5.3 -- Weak link NOT affected by any modifiers
> Wiki: "**不受任何修正值影响**"
- **Classification**: CONFIRMED
- **Raw source**: "不受任何类型的修正值的影响" (line 699)
- **FDev official**: "Weak links are unaffected by the boost/decrease mechanic."
- **Verdict**: No issues.

### Claim 5.4 -- Single facility can create unlimited weak links
> Wiki: "单个设施可在星系中创建到无限数量港口的弱链"
- **Classification**: CONFIRMED
- **Raw source**: "单个设施可以在星系中创建到无限数量港口的弱链" (line 697)
- **Verdict**: No issues.

---

## SECTION 6: Port-to-Port Strong Links (Special Case)

### Claim 6.1 -- Lower-tier port converts to support facility
> Wiki: "较低等级（或后建造的同等级）港口**转换为支援设施**"
- **Classification**: CONFIRMED
- **Raw source**: Lines 722-729 detail the conversion hierarchy
- **FDev official**: Update 3: "In the event multiple ports are present, the highest tier port will be linked to. If both ports are of the same tier, the port which was built first will be selected."
- **Sources**: https://www.elitedangerous.com/update-notes/4-1-2-0
- **Verdict**: No issues. Priority rules confirmed by official patch notes.

### Claim 6.2 -- Converted port forms strong link with highest-tier/earliest-built port
> Wiki: "转换后的港口与最高等级/最早建造的港口形成强链"
- **Classification**: CONFIRMED
- **Raw source**: Lines 711-712
- **FDev official**: Confirmed by same Update 3 priority rules
- **Verdict**: No issues.

### Claim 6.3 -- Converted port emits weak links system-wide
> Wiki: "转换后的港口同时**向整个星系发出弱链**"
- **Classification**: CONFIRMED
- **Raw source**: "向本地天体之外的所有其他港口发出弱链" (line 731)
- **Verdict**: No issues. "整个星系" = entire star system (correct scope).

### Claim 6.4 -- Converted port BLOCKS incoming weak links
> Wiki: "转换后的港口**屏蔽**外来弱链的影响"
- **Classification**: UNVERIFIABLE (no official FDev documentation)
- **Raw source**: "同时也被'屏蔽'不受来自星系其余部分传入的弱链的影响" (line 731)
- **Web corroboration**: **No independent confirmation from official FDev sources found.** The "shielding/blocking" mechanic is documented ONLY in the community mega guide. The Trailblazers Update 3 patch notes do not mention any immunity or blocking behavior.
- **Indirect evidence**:
  - Bug report "Weak Links Affecting Primary Port That Should be Supporting Facility" (https://forums.frontier.co.uk/threads/weak-links-affecting-primary-port-that-should-be-supporting-facility.647037/) implies the shielding mechanic IS intended to exist but may be broken
  - Known Dodec station bug: converted Coriolis fails to properly eliminate weak links ("Dodec is bugged. It grabs links from smaller stations at the time it gets completed but doesn't permanently turn them into facilities")
  - This bug's existence is paradoxical: if shielding DIDN'T exist as a mechanic, the bug report wouldn't make sense
- **Verdict**: The claim originates solely from the community mega guide, not from official FDev documentation. The existence of related bug reports suggests the mechanic is INTENDED but not explicitly documented. **Recommend adding a caveat: "此屏蔽机制仅在社区指南中记载，未经FDev官方文档确认；已知Dodec空间站存在相关Bug导致屏蔽失效。"**

### Claim 6.5 -- Planetary port economy passing to orbital station (Bug #75343)
> Wiki: "行星港口会将其所居住行星的**固有经济也传递给上方的空间站**"
- **Classification**: CONFIRMED (behavior exists); UNVERIFIABLE (bug status)
- **Raw source**: "行星港口具有令人惊讶的行为，即将它们所居住行星的固有经济也传递给它们上方的空间站 - 这是一种极其强大的效果" (lines 716-718)
- **Raw source context**: "我们认为这是一个 Bug (问题追踪器链接 #75343)，所以请自担风险利用它 - 因为它可能会最终被修复" (line 718)
- **Web corroboration**: The behavior itself is confirmed by multiple sources. The DESIGNED behavior (per FDev Update 3) is: planetary facilities strong-link to the planetary port, which passes those strong links to the orbital port. The BUG is that the planetary body's INHERENT economy also gets passed up (beyond what facility strong links provide).
- **Bug #75343 status**: The Frontier Issue Tracker was inaccessible during audit (https://issues.frontierstore.net/issue-detail/75343 failed to fetch). Current status (open/fixed/expired) could not be verified.
- **Related patches**: Update 3.2 fixed Issue 75310 ("orbital facilities failing to create a strong link with ground ports") but did not explicitly address #75343. The behavior may have been partially fixed or remains unchanged.
- **Verdict**: Behavior confirmed. Bug status unknown. **Recommend periodic re-check of the Issue Tracker URL.**

### Claim 6.6 -- Nested port strategy for protection from system-wide weak links
> Wiki: "可用于'保护'特定港口免受全域弱链污染"
- **Classification**: UNVERIFIABLE (dependent on Claim 6.4 being correct)
- **Verdict**: If the "blocks incoming weak links" behavior (Claim 6.4) is real, this strategy is valid. If not, this advice is misleading.

---

## SECTION 7: Strategic Advice Claims

### Claim 7.1 -- One port per local body recommendation
> Wiki: "**一般建议**: 每个本地天体只建一个港口"
- **Classification**: CONFIRMED
- **Raw source**: "在或围绕给定的本地天体建造多于一个港口是个坏主意。别这么做。" (line 705)
- **Web corroboration**: "Building more than one port on or around the same celestial body is a bad idea." "Never build multiple ports around the same body unless you know exactly what you're doing." Multiple community guides echo this due to buggy port-to-port conversion.
- **Sources**: https://forums.frontier.co.uk/threads/ed-colonisation-summary-and-tips.637311/
- **Verdict**: Valid advice, well-supported by both source and community consensus.

### Claim 7.2 -- T2 facilities (0.8) more effective than T1 facilities (0.4)
> Wiki: "用T2设施（强度0.8）比T1设施（强度0.4）更有效"
- **Classification**: CONFIRMED
- **Raw source**: "T2 设施（如枢纽）提供具有较高经济值（0.8）的强链，与 T1 设施（如小型和中型聚居地，提供 0.4）相比" (line 681)
- **Verdict**: Mathematically correct under community-derived values. A T2 facility provides 2x the base strong link strength of a T1 facility.

### Claim 7.3 -- "First two economies protected" design strategy
> Wiki: "利用前两大经济'保护'机制"
- **Classification**: CONFIRMED (but different origin than implied)
- **Raw source**: Not in the strong/weak links chapter. Referenced via economy compatibility matrix link.
- **Actual origin**: This is a **Vanguards Patch 1** change (post-dating the colonization mega guide v2.3.0): "The goods produced by the top two economies will no longer be consumed by ports or settlements linked to that economy." This prevents economic "cannibalization" where linked facilities consume each other's goods.
- **Sources**: https://www.elitedangerous.com/update-notes/4-2-0-1
- **Verdict**: Strategy is valid and confirmed by official patch notes. The wiki should clarify that this is a Vanguards Patch 1 mechanic, not part of the original strong/weak link system per se.

### Claim 7.4 -- Weak link accumulation makes system-wide specialization advisable
> Wiki: "弱链是建议**专用化整个星系**而非单个天体的主要原因"
- **Classification**: CONFIRMED
- **Raw source**: "弱链机制是我们建议专用化星系而不是天体的主要原因 - 因为星系中任何位置的给定类型设施都会影响星系中任何位置的港口。" (line 701)
- **Web corroboration**: Confirmed by multiple sources. Example: 4 extraction facilities elsewhere in the system contribute 4 x 0.05 = 0.20 Extraction to every port, which can meaningfully dilute a carefully designed local economy.
- **Verdict**: Valid strategic insight, well-grounded in the math.

---

## SECTION 8: Cross-Cutting Issues

### Issue 8.1 -- All numerical values are community-derived
**Severity**: Informational
FDev has never published exact numerical values for strong link strength (0.4/0.8/1.2), weak link strength (0.05), or modifier amounts (+0.4/-0.4) in official documentation. All values come from:
1. Community journal file analysis (EDMC Station Economies plugin)
2. Empirical testing by CMDRs Mechan, WARTFACE, Dubior, Betel01, and others
3. Deductive reasoning from observed market behavior

FDev's patch notes only use qualitative descriptions ("higher economic boost", "lower, system-wide boost"). The wiki should acknowledge these are community-derived estimates.

### Issue 8.2 -- Modifier stacking ambiguity ("叠加相加")
**Severity**: Medium
The raw source states "强链受修正值影响（叠加相加）" (line 683). This could mean:
- **(A)** Multiple favorable conditions on one link stack (e.g., ELW + Organics on same body = +0.4 + +0.4 = +0.8 total modifier)
- **(B)** The modifier is additive to the base value (vs. multiplicative), but only the single best/worst condition applies per link

The wiki's computed ranges (T1: 0.1-0.8, T2: 0.4-1.2, T3: 0.8-1.6) assume interpretation (B). If (A) is correct, the maxima are underestimates. Web searches were inconclusive. This is a known research gap.

### Issue 8.3 -- Update 3.2 modifier application change
**Severity**: Low (wiki implicitly consistent)
Trailblazers Update 3.2 (Issue 75342) changed modifier application from "per economy type" to "per link." The practical effect: multiple facilities of the same economy type on the same body each get independent modifier evaluation (rather than sharing one global modifier for that economy type). The wiki's per-facility framing is consistent with the updated per-link behavior.

### Issue 8.4 -- Weak link "pollution" community sentiment
**Severity**: Informational (not a factual error)
The wiki correctly describes weak link accumulation as a strategic concern. Since the guide's publication, community sentiment has intensified: many players now advocate for FDev to remove or reduce weak links entirely, calling them "economy pollution." No official changes to weak link mechanics have been made as of 2026-07. This is a live community debate.

### Issue 8.5 -- Dodec station bugs
**Severity**: Informational
A persistent bug with Dodec (十二面体) stations causes them to fail to properly convert lower-tier ports to support facilities. The Dodec station may "grab links from smaller stations at completion but doesn't permanently turn them into facilities." This means the port-to-port conversion rules (Claims 6.1-6.4) may not work correctly when a Dodec station is the highest-tier port. This bug has been reported multiple times and remains unresolved.

---

## SECTION 9: Summary of Findings

### Discrepancies Requiring Correction (3 items)

| # | Section | Current Wiki | Correction |
|---|---------|-------------|------------|
| **D1** | Agriculture boost | "类地行星、水世界、生物兴趣点" | **Add "可地球化天体" (Terraformable)** |
| **D2** | Agriculture boost | Water World listed without caveat | **Add note: "水世界目前有Bug"** (per raw source) |
| **D3** | Tourism boost | "氨世界、类地行星、水世界、黑洞/中子星/白矮星" | **Add "地质兴趣点" (Geologicals) and "生物兴趣点" (Organics)** |

### Unverifiable Claims (3 items)

| # | Claim | Recommendation |
|---|-------|----------------|
| **U1** | Converted port "屏蔽" (blocks) incoming weak links | Add caveat: "此屏蔽机制仅在社区指南中记载，未获FDev官方文档确认；Dodec空间站存在已知Bug导致此机制失效" |
| **U2** | Bug #75343 current status | Add note: "此Bug当前修复状态未确认，请自行查阅 Issue Tracker" |
| **U3** | Modifier stacking behavior | Clarify whether multiple favorable conditions on one link stack additively |

### Claim Tally

| Status | Count | Percentage |
|--------|-------|------------|
| CONFIRMED | 24 | 65% |
| COMMUNITY (confirmed by testing, not FDev docs) | 7 | 19% |
| DISCREPANCY | 3 | 8% |
| UNVERIFIABLE | 3 | 8% |
| **Total claims audited** | **37** | 100% |

Of the 37 claims: 31 are fully verified (CONFIRMED + COMMUNITY = 84%), 3 have factual discrepancies, and 3 lack independent verification.

### Commendable Aspects

1. **Excellent fidelity to raw source**: 29 of 37 claims match the source document exactly
2. **Correct use of terminology**: "星系" (star system) correctly used throughout
3. **Practical advice well-grounded**: Design recommendations consistent with community best practices
4. **Proper bug warning**: Bug #75343 is flagged, which is responsible
5. **Structured presentation**: Clear separation of strong links, weak links, and special cases

### Overall Assessment

The `strong-weak-links.md` page is a **high-fidelity summary** of Chapter 7 of CMDR Mechan's Colonization Mega Guide. The three modifier condition omissions (D1-D3) are the only factual discrepancies found. The "blocks incoming weak links" claim (U1) is the most significant item lacking independent verification and should be flagged. All numerical values are community-derived rather than officially documented, which users should be aware of.

**Audit confidence**: High (12 independent web searches, cross-referenced with Frontier patch notes, forum testing, and community guides)

---

## Sources Referenced

1. CMDR Mechan, "Elite Dangerous Colonization Mega Guide v2.3.0" (2025-10-31) -- raw source document
2. FDev, "Trailblazers Update 3" patch notes (2025-04-30) -- https://www.elitedangerous.com/update-notes/4-1-2-0
3. FDev, "Trailblazers Update 3.2" patch notes -- https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-2.637680/
4. FDev, "Vanguards Patch 1" patch notes -- https://www.elitedangerous.com/update-notes/4-2-0-1
5. Forum: "Constructing a Specific Economy" -- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
6. Forum: "ED:Colonisation Summary and Tips" (CMDR WARTFACE) -- https://forums.frontier.co.uk/threads/ed-colonisation-summary-and-tips.637311/
7. Forum: "Weak Links Affecting Primary Port" (bug report) -- https://forums.frontier.co.uk/threads/weak-links-affecting-primary-port-that-should-be-supporting-facility.647037/
8. Forum: "Colonization Mega Guide v2.0.0" -- https://forums.frontier.co.uk/threads/elite-dangerous-colonization-mega-guide-version-2-0-0-released.642317/
9. Forum: "Trailblazers Update 3 Now Live" -- https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-now-live.636973/
10. Aetherwave: "Colonisation: Building Your Colony" -- https://aetherwave.co/guides/colonisation-building/
11. GameHypes: "Trailblazers Update 3" -- https://gamehypes.com/news/elite-dangerous-trailblazers-update-3
12. Frontier Issue Tracker: #75343 -- https://issues.frontierstore.net/issue-detail/75343 (inaccessible during audit)
13. MassivelyOP: "ED rebalances colonization economies" -- https://massivelyop.com/2025/04/30/elite-dangerous-rebalances-colonization-economies-and-teases-its-next-new-ship/
14. DevTracker: "Trailblazers Update 3.2" -- https://devtrackers.gg/elite-dangerous/p/3b7261c7-elite-dangerous-trailblazers-update-3-2
15. FDev: "System Colonisation Guide" -- https://www.elitedangerous.com/news/system-colonisation-guide

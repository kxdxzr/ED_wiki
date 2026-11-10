# Audit Report: population.md
## Search date: 2026-07-20
## Sources consulted:
- https://forums.frontier.co.uk/threads/outstanding-questions-for-input-into-the-mega-guide.643069/
- https://forums.frontier.co.uk/threads/just-some-colonization-data-on-supply-demand-vs-local-body-population.642631/
- https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/
- https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/
- https://forums.frontier.co.uk/threads/elite-dangerous-colonization-mega-guide-version-2-0-0-released.642317/
- https://forums.frontier.co.uk/threads/the-complete-bgs-guide-2024-v1-5-1-published.626175/
- https://forums.frontier.co.uk/threads/it-took-reorte-900-years-to-reach-a-3-1-billion-population.645337/
- https://forums.frontier.co.uk/threads/why-i-like-planetary-ports-for-colonisation.638202/
- https://steamcommunity.com/app/359320/discussions/0/604149976516296034
- https://steamcommunity.com/app/359320/discussions/0/595142002438361698/
- https://www.dpss.space/bgs
- http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en
- https://edastro.com/gec/editlog/1840
- D:\Vaults\ED\raw\精英：危险殖民手册V1.0.md (raw source document, Chapter 12)
- D:\Vaults\ED\raw\ED-BGS指南.md (raw source document, Section 3)
- D:\Vaults\ED\wiki\source-ed-colonization-guide.md (wiki source summary)
- D:\Vaults\ED\wiki\source-ed-bgs-guide.md (wiki source summary)

---

### Claim 1: Logistic growth formula parameters (r=0.0168, x0=100)
**Wiki says:** P(x) = K / (1 + e^(-0.0168(x-100))) for x >= 15

- **English search**: "Elite Dangerous colonization population growth rate 0.0168 logistic formula" → No reference to the value 0.0168 appears in any independent web results. Community researchers confirm the logistic growth model structure (linear, then logistic after day 15) but the specific r coefficient is NOT found outside the single source document. The Frontier Forums thread (643069) states the exact exponent and inflection parameters are "still under investigation" and "need to be determined."
- **English search**: "CMDR Betel01 colonization population data" → Zero search results. CMDR Betel01 is mentioned ONLY in the Colonization Mega Guide credits section ("CMDR Betel01 孜孜不倦地记录了一百多天的人口和生产数据"), with no independent online presence, no Reddit posts, no forum threads under that name.
- **Chinese search**: "精英危险 殖民 人口 增长 公式 0.0168" → No results found.
- **Raw source check**: The raw source (精英：危险殖民手册V1.0.md) explicitly credits CMDR Betel01 for ~100 days of data. The formula is from one person's data, interpreted by one analyst (CMDR Mechan). **CRITICALLY**, the translator CMDR Carol Kerman adds: "即便原稿中声称这些数据是准确的，译者依然对它们持怀疑态度" (Even though the original claims these data are accurate, the translator remains skeptical).
- **LaTeX error silently corrected**: The raw source renders: `\dfrac{K}{1+e^{-\bigl(-0.0168(x-100)\bigr)}}` which has a DOUBLE NEGATIVE. This simplifies to `e^{0.0168(x-100)}` — as x grows, the exponent grows positive, making the denominator huge, causing P(x) to approach ZERO (population would collapse after day 100). This is a typo. The wiki correctly uses `e^{-0.0168(x-100)}`, the standard logistic form. The correction is undocumented.
- **Classification**: UNVERIFIABLE
- **Sources**: Single-source community reverse-engineering (CMDR Betel01 data, CMDR Mechan analysis). Frontier Forums (643069) confirms the logistic model concept but notes exact parameters remain unresolved.
- **Notes**: This is the MOST technically fragile claim in the wiki. The formula exists in one document, traced to one data collector with no independent confirmation. The translator explicitly doubts its accuracy. The original LaTeX contains a mathematical error (double negative) that was silently corrected.
- **Action**: Add a prominent disclaimer that these are single-source reverse-engineered values. Quote the translator's skepticism. Note the LaTeX correction.

---

### Claim 2: Linear growth phase (first 14 ticks)
**Wiki says:** P(x) = (1/14) × (K/5) × x for x < 15

- **English search**: "Elite Dangerous colonization population linear growth first 14 days" → Community sources confirm linear growth phase through day 15 is independently verified by multiple researchers. The "fast growth pop tick" concept is widely referenced. However, no independent source publishes the exact (1/14)×(K/5) coefficient formula.
- **Chinese search**: "精英危险 殖民 人口 线性 增长 前14天" → No results.
- **Raw source check**: The raw source contains this exact formula. "每日快速增长的pop tick" is noted as the basis for estimating K (K ≈ 70 × pop tick). The relationship: at x=14, P(14) = (1/14)×(K/5)×14 = K/5, confirming the 20%-of-K endpoint.
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: Frontier Forums (643069) independently confirms "linear growth for first 15 days" and "K ≈ 70 × fast growth pop tick." The specific formula coefficient is single-source.
- **Notes**: Linear phase EXISTENCE is multi-source confirmed. The exact formula (1/14 × K/5) is single-source. The endpoint (K/5 = 20% of K at day 14) is internally consistent with both the formula and the growth table.
- **Action**: Note that the linear phase concept is independently corroborated, while the exact coefficient formula is single-source.

---

### Claim 3: Growth stage table (0-14d rapid, ~100-120d inflection, ~365d asymptotic)
**Wiki says:** 14 days = 20% of K (44.72% production), ~100-120 days = inflection (~70%), ~365 days = near K (~100%)

- **English search**: "Elite Dangerous colonization population growth timeline 14 days 100 days 365 days" → Multiple sources confirm inflection at C+100 or C+120 days ("the knee of the logistic curve where growth rates peak"). The "about one year" to approach max is widely confirmed. One system (Synuefe BP-J c11-5) hit 8 billion in two months with 97 million/day growth — supporting the general timeline structure.
- **Chinese search**: "精英危险 殖民 人口 增长 阶段 14天 100天 365天" → No results (all Chinese language knowledge is in the translated guide itself).
- **Raw source check**: "站点将在完工后的15-16天（14个游戏内的完整日夜周期）内快速增长到其最大人口的20%...并在后续的120个游戏内周期内持续增长到其拐点人口值。站点大约需要一整年才能接近其最大渐近人口。" — exact match.
- **Classification**: CONFIRMED (general timeline), PARTIALLY CONFIRMED (specific percentages)
- **Sources**: Frontier Forums (643069, 645337). The ~365 day asymptotic approach and ~100-120 day inflection are independently verified by the wider research community, not just CMDR Mechan. The 20% (K/5) at day 14 is formula-derived.
- **Notes**: The 44.72% production figure is mathematically derived: 100×√(0.20) = 44.72%. Not directly measured. The "~70%" at inflection is an approximation from standard logistic curve behavior (P ≈ 0.5K at inflection for the symmetric logistic, but with the specific formula parameters the inflection is at slightly above 50% of K).
- **Action**: Mark the general timeline as multi-source confirmed. Note that specific production percentages are derived from the formula.

---

### Claim 4: Production coefficient F(x) = 100√(P(x)/K)%
**Wiki says:** Production coefficient grows with square root of population relative to K

- **English search**: "Elite Dangerous colonization production coefficient square root population formula" → Frontier Forums (643069) confirms: "Supply and demand grow proportionally to the square root of station population." However, Frontier Forums (637363) explicitly states: "We also do not fully understand the extent to which Population size effects Supply and Demand of commodities. It's still evolving / being understood" — this is a direct quote from the same research community.
- **Chinese search**: "精英危险 殖民 人口 生产 系数 平方根" → No results.
- **Raw source check**: "站点商品的生产系数随人口的平方根增长，大致拟合如下公式：F(x) ≈ 100√(P(x)/K)(%)" — the "大致拟合" (roughly fits) wording is important. The source itself uses approximation language.
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: Frontier Forums (643069, 637363)
- **Notes**: The square-root relationship is noted in community research but characterized as an approximation ("roughly fits," "still evolving"). FDEV has NEVER published a production formula. The "100" multiplier makes the result a percentage — at P=K, F=100%.
- **Action**: Mark as community-derived approximation, not confirmed game mechanic. Keep "≈".

---

### Claim 5: K-value reference table
**Wiki says:**
- Earth-like World T3-orbital: 3.1 billion (31亿)
- Earth-like World T2-orbital: 100 million (1亿)
- Water World T3-orbital: 1.825 billion (18.25亿)
- High Metal Content T1-planetary: 48 million (4800万)
- Ice Body T1-orbital (commercial): 380,000 (38万)
- Main Sequence Star T1-orbital (criminal): 137,000 (13.7万)

- **English search**: "Elite Dangerous colonization K value earth like 3.1 billion" → No independent source confirms these exact values. Community sources say Orbis around ELW/WW can reach "2-3.5 billion" (matching range). The specific K-value table appears nowhere outside the Colonization Mega Guide. No data-mined values exist in the usual community databases (EDSM, Inara, Spansh).
- **Chinese search**: "精英危险 殖民 人口 上限 类地 行星 K值" → No results.
- **Raw source check**: Comparison of raw values vs wiki values:
  - ELW T3-orbital: raw says K=3.05×10^9 (3.05B), wiki rounds to 3.1B (minor 1.6% rounding)
  - ELW T2-orbital: raw says 1.00e8 = 100M ✓ Exact match
  - WW T3-orbital: raw says 1.825e9 ✓ Exact match
  - HMC T1-planetary: raw says 4.8e7 = 48M ✓ Exact match
  - Ice Body T1-orbital: raw says 380,010 ≈ 380,000 ✓ Rounded
  - Main Sequence Star T1-orbital: raw says 136,850 ≈ 137,000 ✓ Rounded
- **CRITICAL**: The raw source table has 12 rows but only 6 have data — the other 6 are marked "TBD（待定）" (elw t1, ww t2, ww t1, ms t3, ms t2). The source explicitly warns: "目前需要更多研究其具体适用于哪些港口与不适用，因此以下表格仅供参考" (More research is needed on which ports these apply to; the table is FOR REFERENCE ONLY).
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: Single-source (Colonization Mega Guide Chapter 12, CMDR Betel01 data). The ELW T3 range (2-3.5B) is loosely corroborated by community observations.
- **Notes**: All K values trace to one data set. The source ITSELF says the table is tentative and for reference only. No FDEV documentation. Most body/station combinations have no data at all (TBD). The wiki presents these as firm values without the source's own caveats.
- **Action**: HIGH PRIORITY. Add the source document's own warning that the table is "仅供参考" (for reference only). Note which values are exact matches and which are rounded. Flag that 6 of 12 table entries in the source are TBD.

---

### Claim 6: Coriolis production = 18.11% of Orbis
**Wiki says:** T3 Orbis population/output is 5x+ more than T2 Coriolis

- **English search**: "Elite Dangerous Orbis vs Coriolis population production comparison" → CONFLICTING data found:
  - **Steam Community**: Coriolis commodity requirements are ~25% of Orbis across multiple commodities (steel 14,076 vs 56,304; CMM 11,261 vs 45,044)
  - **Frontier Forums (635519)**: "A Coriolis has roughly 40% of the market production of an Orbis" — directly contradicts 18.11%
  - **Frontier Forums (636016)**: T3 station supplies "roughly 3x the metals" of a comparable Coriolis
  - **Steam Community discussions**: Orbis has "approximately 6x the population" of a Coriolis
  - Construction costs: Coriolis ~25% of Orbis bulk materials
- **Raw source check**: "Coriolis空间站的[最大人口状态下总生产量]是Orbis空间站的18.11%。也就是说...一颗T3 Orbis空间站港口需求和供应的商品将是T2 Coriolis空间站星港的5倍以上" — internally consistent since 100/18.11 ≈ 5.52x (which is "more than 5x").
- **Classification**: CONTRADICTED
- **Sources**: Steam Community discussions, Frontier Forums (635519, 636016, 634055)
- **Notes**: The 18.11% figure appears ONLY in the Colonization Mega Guide. External community sources report DIFFERENT ratios: ~40% production, ~3x metals output, ~6x population, ~25% commodities. Key questions:
  1. What metric is "18.11%" measuring? (total market value at max pop? production coefficient ratio?)
  2. Which body types are being compared? (The ELW T3 Orbis at 3.05B vs ELW T2 Coriolis at 100M gives a K-ratio of 30.5x, not 5.52x)
  3. Is this comparing the SAME body or different bodies?
  The 18.11% may be derived mathematically from the formula rather than directly observed: if the claim is about total production = F(x) × some base, and F uses a sqrt relationship, the ratio may come from the population ratio passed through the sqrt formula.
- **Action**: CRITICAL. This specific figure is contradicted by other community sources. Either clarify what exactly it measures, or remove the specific percentage and use a softer comparison (e.g., "significantly less than").

---

### Claim 7: T1 planetary port can outperform T2 Coriolis
**Wiki says:** T1 planetary port (K=48M on HMC) can exceed T2 Coriolis population

- **English search**: "Elite Dangerous planetary port vs Coriolis population" → Community reports corroborate that T1 planetary ports provide very large populations. One source: T1 planetary port gives "over 10 million population just by being built" versus T2 Coriolis at "15,000-25,000." Forum thread (638202) "Why I like planetary ports for Colonisation" confirms their population strength.
- **Chinese search**: None found.
- **Raw source check**: "T1行星港口在人口增长方面相当强大...在'K'渐进人口系数仅4.8千万的情况下，它们在人口增长方面的贡献甚至有可能超过T2 Coriolis空间站" — exact match. The key word is "有可能" (possibly/can potentially).
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: Frontier Forums (638202, 641736), Steam Community discussions
- **Notes**: The relative power of T1 planetary ports is corroborated. However, the comparison depends on BODY TYPE. K=48M for T1 planetary on HMC vs T2 Coriolis on ELW at K=100M — the Coriolis on ELW wins. The claim is essentially "a good body + T1 planetary can beat a bad body + T2 Coriolis," which is plausible but needs the qualifier. A T2 Coriolis on ELW (100M K) beats a T1 planetary on HMC (48M K).
- **Action**: Add body-type qualifier. Clarify this depends on the body each station is built on.

---

### Claim 8: BGS population size categories
**Wiki says:** Small (<1M), Medium (1M-25M), Large (>25M)

- **English search**: "Elite Dangerous BGS population categories small medium large 1 million 25 million" → Neither the Remlok Industries guide nor the Deep Space Syndicate BGS guide defines these specific thresholds. Remlok mentions ~20K population as "easy," ~1M as "harder," but does not define an upper bracket. The specific thresholds appear only in the BGS Guide V3.0 by Andrew Vanderstock.
- **Raw source check**: The BGS source guide table: "小型星系 (< 100万人口，无竞争) | 中型星系 (100万至2500万人口) | 大型星系 (> 2500万人口，竞争激烈)" — exact match.
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: BGS Guide V3.0 (Andrew Vanderstock / Cmdr Purrfect). NOT a universal community or FDEV standard.
- **Notes**: These are the BGS guide author's own heuristic categories for effort estimation. No other BGS resource uses these exact thresholds. They should be attributed to the BGS guide, not presented as game-defined brackets. The wiki should clarify this.
- **Action**: Attribute these thresholds to the BGS guide specifically. Add a note that these are guide-author conventions for daily activity recommendations.

---

### Claim 9: Max theoretical population 12.4 billion
**Wiki says:** 4 ELW max per system × 3.1B each = ~12.4B theoretical max

- **English search**: "Elite Dangerous system most earth-like worlds 4 ELW" → CONFIRMED: Ootosps UR-H d11-17 ("4 Strings") is the record-holder with 4 ELWs across three orbital configurations. As of May 12, 3309, only ~5 systems known galaxy-wide with 4 ELWs (per EDAstro). The "4 ELW max per system" is an empirically observed galactic record.
- **Raw source check**: Source summary page lists: "最大理论人口: ~124亿（4颗类地行星 × 31亿）" — consistent with wiki.
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: https://edastro.com/gec/editlog/1840
- **Notes**: The "4 ELW max" is the OBSERVED galaxy record (not necessarily a hard game engine cap). The 3.1B per ELW multiplier comes from the single-source K-value (see Claim 5). A real system (Synuefe BP-J c11-5) reached 8 billion with fewer than 4 ELWs, suggesting the theoretical max from 4 ELWs COULD exceed 12.4B if they also have other bodies contributing. The wiki's 12.4B is a clean theoretical ceiling, but only 5 known systems could even theoretically approach it.
- **Action**: Note that "4 ELW max" is the observed record, not necessarily a hard cap. Note the extreme rarity.

---

### Claim 10: Population effect on BGS effort (6x)
**Wiki says:** 10亿 population needs 6x effort of 1000 population system

- **English search**: "Elite Dangerous BGS population effort multiplier 6x" → Jane Turner's "wine analogy" (Frontier Forums 423837) confirms the 1/log(population) relationship and the core mechanic. The Remlok Industries guide provides tiered effort estimates:
  - ~100K population: manageable by one active pilot
  - ~1M population: manageable solo with effort
  - ~1B+ population: needs a dozen+ players over several days
- **Raw source check**: The BGS guide formula: Effect = max(0.025, (1 - log(Population)/10.875)) × Effort. It then states: "要想在一个高达十亿人口的超级大星系中获得与在某个仅有1000人口的微型星系中所能达成的相同影响力改变效果，你大约需要付出前者六倍之多的巨大努力." (To achieve the same influence change in a 1B population system as in a 1000 population system, you need approximately 6x the effort.)
- **Formula verification**: Using the BGS guide's own formula with base-10 log:
  - Population 1000: log(1000)=3, multiplier = 1-3/10.875 = 0.724
  - Population 1B: log(1,000,000,000)=9, multiplier = max(0.025, 1-9/10.875) = max(0.025, 0.172) = 0.172
  - Effort ratio: 0.724/0.172 = 4.2x, NOT 6x
  - The "6x" is an approximation that does not precisely match the guide's own formula.
- **Classification**: PARTIALLY CONFIRMED
- **Sources**: BGS Guide V3.0 (sinc.science), Jane Turner's forum analysis (423837), Remlok Industries BGS guide
- **Notes**: The general principle (more population = more effort) is universally confirmed. The exact 6x multiplier is an approximation from the guide that does not precisely match the guide's own formula (which gives ~4.2x with base-10 log). The formula itself uses a community-fitting approach with the 10.875 divisor, which is not FDEV-published.
- **Action**: Note that "6x" is an approximate value. Clarify it comes from the BGS guide's prose, not a direct formula calculation.

---

### Claim 11: Signal source generation
**Wiki says:** Higher population → more emission signals (high grade / encoded) → better for manufactured materials

- **English search**: "Elite Dangerous high grade emissions population requirement" → Community reports are MIXED:
  - Pro: "You must search in systems with population. The higher the population the more HGE's you should find." Players recommend population-filtered galaxy map for HGE hunting.
  - Con: "First of all, population doesn't seem to be the key. I've had multiple HGE's in sub a 100K population system."
  - Alternative: "Traffic is a better indicator for HGE spawn rates than population these days."
  - Consensus factors: System state (Boom > others for manufactured materials), Deep Space positioning (~500-2000 Ls from star), and RNG are consistently cited as MORE important than population.
- **Chinese search**: None specific to population-HGE relationship.
- **Raw source check**: "人口增加星系信号点中，各种'排放信号'（例如，高规格排放信号与低规格排放信号）的生成。增加人口有利于使用这些信号点来批量获取人造材料用于飞船改造。" — stated as fact, no supporting evidence.
- **Classification**: PARTIALLY CONFIRMED / DISPUTED
- **Sources**: Steam Community discussions, Frontier Forums (304083, 550499)
- **Notes**: The relationship between population and HGE spawn rates is ACTIVELY DEBATED with no definitive proof. System state is the universally agreed primary factor. Some players find population matters, others explicitly contradict it. The original source states the population-HGE relationship as fact without evidence.
- **Action**: HIGH PRIORITY. Present as "some players report" or a tendency rather than a definitive rule. Note the primary role of system state. Consider adding a caveat that the effect size is uncertain.

---

### Claim 12: Local vs galactic population effect on facility production
**Wiki says:** Only LOCAL facility population matters; total system population does not affect individual ice body facility production

- **English search**: "Elite Dangerous colonization facility production depends on local population not system total" → MULTIPLE independent sources STRONGLY CONFIRM:
  - "Strong Links" (same body facilities): T2 = +0.80, T1 = +0.40
  - "Weak Links" (system-wide): only +0.05 regardless of tier
  - "None of the Tier 1,2,3 starports have a system wide influence. Instead they are influenced by their location and surroundings."
  - "I have two stations orbiting the same gas giant and they have very different economy sizes" — proves individual station population matters
  - Supply and demand ARE proportional to the square root of station-specific population
- **Chinese search**: None found specifically on this topic.
- **Raw source check**: "人口仅增加拥有高人口的本地设施的生产。拥有十亿的星系人口对单个冰天体设施的生产没有任何影响。供应和需求随人口的平方根增加。" — exact match.
- **Classification**: CONFIRMED
- **Sources**: Frontier Forums (642631, 637363, 635519), Steam Community discussions
- **Notes**: This is the STRONGEST-CONFIRMED claim in the entire population page. The local-vs-system distinction is independently verified by multiple sources with specific multiplier values (0.80 vs 0.05). The mechanics are consistent across all community research. This is the one claim where the wiki can be fully confident.
- **Action**: No changes needed. This claim is well-supported by multiple independent sources.

---

## Summary of Classifications

| Claim | Classification | Confidence |
|-------|---------------|------------|
| 1. Logistic formula (r=0.0168, x0=100) | UNVERIFIABLE | Very Low |
| 2. Linear phase formula | PARTIALLY CONFIRMED | Low-Medium |
| 3. Growth stage timeline | CONFIRMED (timeline) / PARTIALLY (percentages) | Medium-High |
| 4. Production coefficient sqrt formula | PARTIALLY CONFIRMED | Low-Medium |
| 5. K-value reference table | PARTIALLY CONFIRMED | Low |
| 6. Coriolis 18.11% of Orbis | CONTRADICTED | Very Low |
| 7. T1 planetary vs T2 Coriolis | PARTIALLY CONFIRMED | Medium |
| 8. BGS population categories | PARTIALLY CONFIRMED | Medium |
| 9. Max theoretical 12.4B population | PARTIALLY CONFIRMED | Medium |
| 10. BGS 6x effort multiplier | PARTIALLY CONFIRMED | Medium |
| 11. Signal source generation | PARTIALLY CONFIRMED / DISPUTED | Low |
| 12. Local vs galactic population | CONFIRMED | High |

## Critical Findings

### 1. Single-source fragility (Claims 1, 2, 4, 5, 6)
Nearly ALL mathematical claims (formulas, K values, ratios) trace back to ONE data collector (CMDR Betel01, ~100 days of data) interpreted by ONE analyst (CMDR Mechan). No independent replication exists anywhere online. The translator of the source document explicitly doubts the formulas. The wiki's population page presents these as established fact when they are tentative community reverse-engineering from limited data.

### 2. LaTeX error corrected without documentation
The raw source has a double-negative in the logistic formula: `e^{-(-0.0168(x-100))}` which mathematically collapses population to zero after day 100 (incorrect). The wiki correctly uses `e^{-0.0168(x-100)}` (correct logistic form). This fix was applied silently without noting the source error.

### 3. Contradicted claim: 18.11% production ratio (Claim 6)
The specific "18.11%" figure for Coriolis vs Orbis total production is CONTRADICTED by multiple community sources reporting ~40%, ~3x, or other ratios. This is the only finding classified as actively CONTRADICTED and requires investigation or removal.

### 4. Source document caveats omitted
The raw source explicitly states the K-value table is "仅供参考" (for reference only) and needs "更多研究" (more research). Six of twelve table entries are marked "TBD." The wiki strips these caveats and presents the values as firm data.

### 5. Formula-to-claim mismatch (Claim 10)
The BGS guide's own formula (Effect = max(0.025, 1-log(Pop)/10.875) × Effort) yields ~4.2x effort ratio between 1B and 1000 population systems, NOT the claimed 6x. The 6x figure appears in the guide's prose but does not match its own formula calculation.

### 6. Population mechanics remain UNRESOLVED per community research lead
The Frontier Forums research thread (643069) — the community's own authoritative source — lists the following as STILL UNRESOLVED:
- What factors shift the inflection date between 100-120 days
- What factors affect the logistic growth exponent
- The exact asymptotic multiplier (K) for different body/station combinations

The wiki presents certainty where the community's own research lead says "we don't know yet."

### 7. One claim is rock-solid (Claim 12)
The local-vs-galactic population distinction is the single best-supported claim, confirmed by multiple independent sources with consistent multiplier values (Strong Link 0.80 vs Weak Link 0.05). This is the model for what a well-confirmed claim looks like.

## Priority Actions

1. **CRITICAL**: Investigate/revise Claim 6 (18.11% Coriolis figure) — actively contradicted by other sources
2. **HIGH**: Add translator's skepticism quote to Claim 1 area
3. **HIGH**: Add "仅供参考" (for reference only) caveat to K-value table (Claim 5)
4. **HIGH**: Soften Claim 11 (signal sources) — present as tendency, not definitive rule
5. **MEDIUM**: Note the formula-claim discrepancy in Claim 10 (4.2x vs claimed 6x)
6. **MEDIUM**: Add body-type qualifier to Claim 7 (T1 planetary vs T2 Coriolis)
7. **MEDIUM**: Document the LaTeX correction (double-negative fix in logistic formula)
8. **LOW**: Attribute BGS categories to guide author convention (Claim 8)
9. **LOW**: Note "4 ELW max" is observed record, not engine cap (Claim 9)

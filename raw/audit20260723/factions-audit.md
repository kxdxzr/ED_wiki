# Audit Report: factions.md
## Search date: 2026-07-20
## Sources consulted:

- https://elite-dangerous.fandom.com/wiki/Background_Simulation
- https://elite-dangerous.fandom.com/wiki/Government
- https://elite-dangerous.fandom.com/wiki/Reputation
- https://elite-dangerous.fandom.com/wiki/Factions
- https://forums.frontier.co.uk/threads/retreat-with-2-pmf-in-the-same-system-is-it-possible-to-do.516335/
- https://forums.frontier.co.uk/threads/hostile-with-minor-faction.551742/
- https://forums.frontier.co.uk/threads/understanding-reputation-and-influence-decay-mechanics.637752/
- https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/
- https://forums.frontier.co.uk/threads/a-full-explanation-of-elite-dangerous-bgs.451257/
- https://forums.frontier.co.uk/threads/bgs-question.637844/
- https://forums.frontier.co.uk/threads/did-the-expansion-rules-change.536667/
- https://forums.frontier.co.uk/threads/how-do-i-make-a-pmf.635683/
- https://steamcommunity.com/app/359320/discussions/0/1642042464741078236/
- https://gaming.stackexchange.com/feeds/question/301604
- https://gaming.stackexchange.com/feeds/question/247179
- https://www.dpss.space/bgs (Deep Space Syndicate BGS Guide)
- https://sinc.science/bgsguide.pdf (Complete BGS Guide 2025 v3.0)
- https://elite-dangerous.fandom.com/zh/wiki/Factions (Chinese wiki)
- https://inara.cz/elite

---

### Claim 1: "每个已开发星系最多容纳8个地方派系" (Max 8 factions per system)
- **English search**: "Elite Dangerous max 8 factions per system" / "Elite Dangerous how many factions per system" / "Elite Dangerous 7 vs 8 factions per system invasion"
  - **Findings**: The standard maximum under normal BGS rules is **7 factions**. The 8th faction slot is only possible via two exceptional mechanisms:
    1. **Invasion** (temporary): When a faction expands but all nearby systems have 7 factions, an "invasion" triggers — the invader enters a system at 8 temporarily, immediately enters conflict, and the loser retreats. Post-conflict, the system returns to 7.
    2. **FDev PMF insertion**: Frontier manually inserts a new PMF into a system with 7 existing NPC factions, making 8. This is a one-time placement.
    3. Very rare legacy systems (e.g., Sol) may have more factions due to developer intervention.
  - The system with 8 factions is **not considered by the normal expansion algorithm** — factions cannot expand into a 7-faction system under normal conditions; they must invade.
- **Chinese search**: "精英危险 派系 数量 限制 8 个" — Chinese wiki does not document the exact cap number.
- **Classification**: PARTIALLY CONFIRMED (imprecise)
- **Sources**:
  - Fandom wiki: "minor factions, up to 7 per system" (Background Simulation page)
  - Frontier Forums: expansion targeting skips systems with 7 factions; 8 requires invasion (https://forums.frontier.co.uk/threads/did-the-expansion-rules-change.536667/)
  - Steam discussions on 8-faction systems (https://steamcommunity.com/app/359320/discussions/0/1642042464741078236/)
- **Notes**: The wiki states "max 8" which is the absolute ceiling but fails to distinguish between the normal cap (7) and the exceptional cap (8). This matters for BGS strategy — a system with 7 factions blocks normal expansion; it can only be entered via invasion.
- **Action**: Clarify the text to read something like: "每个已开发星系通常最多容纳**7**个地方派系。在入侵(Invasions)或FDev手动植入PMF的特殊情况下可临时达到8个。"

---

### Claim 2: "拥有母星系（无法被撤退）" / "本土派系（母星系）无法被撤退"
- **English search**: "Elite Dangerous PMF home system cannot retreat" / "Elite Dangerous native faction retreat immune"
  - **Findings**: CONFIRMED unequivocally.
    - Frontier Volunteer Moderator **Jane Turner** stated: "PMFs, other than the insertion process, work exactly like any other faction in the game. They can be retreated from anywhere apart from their home system."
    - Forum member Robert Maynard: "If it is in the home system for the PMF that you are trying to eliminate... then it cannot be removed from that system."
    - This applies to both PMFs and NPC factions — any faction's home (native) system is permanently immune to retreat mechanics.
- **Chinese search**: N/A (no relevant Chinese search results found)
- **Classification**: CONFIRMED
- **Sources**:
  - https://forums.frontier.co.uk/threads/retreat-with-2-pmf-in-the-same-system-is-it-possible-to-do.516335/
- **Notes**: The immunity applies to native/host status, not just PMFs. An NPC faction also cannot be retreated from its home system. The wiki correctly links this to PMF but could strengthen the statement to note it applies to ALL native factions.
- **Action**: Consider adding a note that this immunity extends to NPC native factions as well.

---

### Claim 3: "从敌对(Hostile) → 不友好(Unfriendly) → 中立(Neutral) → 友好(Friendly) → 同盟(Allied)" — ONLY 5 LEVELS
- **English search**: "Elite Dangerous reputation levels cordial friendly allied percentage thresholds" / "Elite Dangerous cordial reputation tier"
  - **Findings**: **Missing "Cordial" tier.** The actual reputation system has **6 levels**:
    | Level | Reputation % | Status |
    |-------|-------------|--------|
    | -2 | (negative) | Hostile (敌对) |
    | -1 | (negative) | Unfriendly (不友好) |
    | 0 | 0-14% | Neutral (中立) |
    | +1 | **15%** | **Cordial (友善/亲切)** |
    | +2 | **35%** | Friendly (友好) |
    | +3 | **75%** | Allied (同盟) |
  - The Fandom wiki Reputation page explicitly lists these 6 levels with the exact thresholds.
  - All players start at Neutral (0%).
- **Chinese search**: "精英危险 派系 声望 等级 友善 cordial" — Chinese wiki (https://elite-dangerous.fandom.com/zh/wiki/Factions) does not document the full reputation ladder, but Chinese community translations consistently use "友善/亲切" for Cordial.
- **Classification**: CONTRADICTED — missing one tier (Cordial between Neutral and Friendly)
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Reputation — full reputation table with thresholds
  - https://gaming.stackexchange.com/feeds/question/301604 — reputation decay discussion
  - https://steamcommunity.com/app/359320/discussions/0/1743352529768411816/ — Alliance reputation grind
- **Notes**: This is the most consequential factual error in the page. The 5-level list omits Cordial (15%), which is the crucial first positive tier that unlocks basic mission access after neutral. The wiki also provides exact percentage thresholds in the CLAUDE.md (75% for expansion) but omits the reputation thresholds that would make the page self-contained.
- **Action**: **URGENT FIX** — Add "友善(Cordial)" as the tier between Neutral and Friendly. Update the list to:
  ```
  敌对(Hostile) → 不友好(Unfriendly) → 中立(Neutral) → 友善(Cordial, 15%) → 友好(Friendly, 35%) → 同盟(Allied, 75%)
  ```
  Consider adding the exact percentage thresholds for reference.

---

### Claim 4: "60% / 20% / 13% / 6% (无政府主义派系)"
- **English search**: "Elite Dangerous colonization initial faction distribution 60 20 13 7 percentage" / "Elite Dangerous colony system faction percentages"
  - **Findings**: The anarchy faction gets **7%**, not 6%.
    - Frontier forums (System Colonisation Beta Details thread, page 39): community members documenting observed mechanics confirm the 4th faction (Anarchy from nearby system) receives **7%**.
    - Multiple sources consistently report: 60% (colonization contact faction), 20% (another faction from originating system), 13% (squadron faction of architect), **7%** (anarchy faction).
    - Exception: If the squadron faction is already one of the first two (60% or 20% slots), then the Anarchy faction receives **20%** instead of 7%.
- **Chinese search**: "精英危险 殖民 初始 派系 分布 60% 20% 13%" — No Chinese-language sources found confirming these specific numbers.
- **Classification**: CONTRADICTED — 6% should be **7%**
- **Sources**:
  - https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/page-39#post-10558108
  - https://forums.frontier.co.uk/threads/elite-dangerous-colonisation-facilities-markets.635519/page-22
- **Notes**: The 1% difference is small but matters because these initial distributions set the BGS baseline for colony systems. The original source (colonization guide translation) may have a rounding or transcription error.
- **Action**: Update 6% → 7% in factions.md. Also check colonization.md for the same error.

---

### Claim 5: Government type → black market policy mapping
**Wiki says:**
- 无政府主义: 开放黑市, 治安滑块锁定
- 独裁: 关闭黑市
- 民主/联邦/合作: 开放黑市
- 公司/封建/监狱殖民地: 关闭黑市

- **English search**: "Elite Dangerous government types black market open closed" / "Elite Dangerous station black market government type" / "Elite Dangerous government type black market anarchy open dictatorship closed corporate feudal democracy"
  - **Findings**: The mapping is **mostly correct** but has errors/imprecisions:

    **Confirmed correct:**
    - Anarchy → open black market ✓
    - Dictatorship → closed black market ✓
    - Democracy → open black market ✓
    - Cooperative → open black market ✓
    - Corporate → closed black market ✓
    - Feudal → closed black market ✓
    - Prison Colony → closed black market ✓

    **Errors identified:**
    - **"联邦(Federal)" is NOT a government type.** It is a **superpower allegiance**. The government types available to Federal-aligned factions are: Democracy, Confederacy, Corporate, Theocracy, and Anarchy (Rebel). Listing "Federal" alongside Democracy, Cooperative, etc. conflates allegiance with government type.
    - **Missing government types**: The list omits **Communist** (Social → open BM), **Confederacy** (Social → open BM), **Patronage** (Autocrat → closed BM), and **Theocracy** (Social or Autocrat → depends).
    - **"合作(Cooperative)"** is correctly identified as Social/open BM.

    **Corrected mapping should be:**
    | Government Type | Ethos | Black Market |
    |---|---|---|
    | Anarchy (无政府) | Criminal | OPEN |
    | Communist (共产主义) | Social | OPEN |
    | Confederacy (邦联) | Social | OPEN |
    | Cooperative (合作) | Social | OPEN |
    | Democracy (民主) | Social | OPEN |
    | Theocracy (神权) | Social/Autocrat | VARIES |
    | Corporate (公司) | Corporation | CLOSED |
    | Dictatorship (独裁) | Autocrat | CLOSED |
    | Feudal (封建) | Autocrat | CLOSED |
    | Patronage (赞助) | Autocrat | CLOSED |
    | Prison Colony (监狱) | Autocrat | CLOSED |

    **Dynamic override**: Authoritarian (including Dictatorship) and Corporate factions DO open black markets during a **Civil Unrest (内乱)** state.

- **Chinese search**: "精英危险 政府 类型 黑市 开放 关闭" — No specific Chinese results found.
- **Classification**: PARTIALLY CONFIRMED — mapping mostly correct but "Federal" is misclassified as a government type, and several government types are missing.
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Government
  - https://steamcommunity.com/app/359320/discussions/0/2805074491017436434/ (BGS/black market question)
  - https://www.gamerswithjobs.com/comment/16303170 (Elite Dangerous Catch-All)
  - Elite Dangerous Dev Tracker (devtrackers.gg) — government type effects on services
- **Notes**: The Black Market availability is also influenced by BGS states, not just government type. A dictatorship station in Civil Unrest will temporarily open a black market.
- **Action**: Replace "民主/联邦/合作" with the full list of Social government types (民主/共产主义/邦联/合作). Remove "联邦" as a government type — it's a superpower allegiance. Add a note about BGS state overrides (Civil Unrest opens black markets in Autocrat/Corporate systems).

---

### Claim 6: Government type → ship inventory restrictions
**Wiki says:** "无政府主义: 全飞船库存" / "独裁: 仅开放特定飞船"
- **English search**: "Elite Dangerous government type ship inventory" / "Elite Dangerous station ship selection government type" / "Elite Dangerous dictatorship station ship selection limited"
  - **Findings**: The claim has some truth but is **oversimplified**.
    - **Anarchy stations CAN have full shipyards**: Eckford Horizons (Col 359 Sector VC-T c4-11, Anarchy government, Orbis Starport) has one of the most comprehensive shipyards documented — nearly every major ship available.
    - **Dictatorship stations generally lack shipyards**: Multiple INARA listings show Dictatorship stations with "No shipyard data known" or extremely sparse outfitting. However, this is more accurately attributed to **economy type** (often Military/Industrial), **station type**, and **system population**, not JUST government type.
    - Ship inventory in Elite Dangerous is primarily determined by: economy type (High Tech = best selection), station type (Orbis/Coriolis > Outpost), population size, and faction states.
    - The government type directly affects station **services** (black market, security level, illegal goods legality), while ship/outfitting inventory is more tied to economy.
    - **No official documentation** from Frontier explicitly maps government type to ship inventory range.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (true as a correlation, but misleading as a causal claim)
- **Sources**:
  - https://inara.cz/elite/station-outfitting/ — multiple station listings
  - https://www.edsm.net/en/system/stations/ — EDSM station data
  - Community BGS guides (sinc.science/bgsguide.pdf, dpss.space/bgs)
- **Notes**: The wiki's claim about Anarchy = full inventory and Dictatorship = limited ships is a community heuristic, not a hard-coded game rule. High Tech Anarchy stations have great inventory; Military Dictatorship stations generally don't. The government type is a proxy for what kind of station facilities exist, not the direct determinant.
- **Action**: Consider softening the claim. Instead of stating it as a deterministic rule, reframe as: "飞船和装备库存主要由星系经济类型、空间站类型和人口决定，但政府类型间接影响可用服务。无政府主义空间站通常有更全面的库存，而独裁空间站库存往往有限。"

---

### Claim 7: Ethos classification — 4 categories (Criminals/Autocrats/Corporations/Social)
- **English search**: "Elite Dangerous faction ethos criminals autocrats corporations social" / "Elite Dangerous BGS government ethos categories" / "Novaforce government ethos"
  - **Findings**: CONFIRMED. The 4-category ethos system is the standard BGS classification used by the community.

    **Standard 4 Ethos:**
    | Ethos | Government Types | Conflict Type with Same Ethos |
    |---|---|---|
    | **Criminals** (罪犯) | Anarchy | Always **War** (even vs other Anarchy) |
    | **Autocrats** (独裁者) | Dictatorship, Feudal, Patronage, Prison Colony, sometimes Theocracy | **Elections** |
    | **Corporations** (企业) | Corporate | **Elections** |
    | **Social** (社会) | Communist, Confederacy, Cooperative, Democracy, sometimes Theocracy | **Elections** |

    - Same ethos → Elections (except Criminals, who always War)
    - Different ethos → War or Civil War
    - Theocracy is the ambiguous type — it can be Autocrat or Social depending on origin (NPC vs PMF, or specific faction data)

    This classification is documented in the Novaforce BGS Guide, the Complete BGS Guide 2025 v3.0, and the Deep Space Syndicate BGS Guide.

- **Chinese search**: N/A (no Chinese sources found for ethos classification)
- **Classification**: CONFIRMED
- **Sources**:
  - https://sinc.science/bgsguide.pdf (Complete BGS Guide 2025 v3.0 — Novaforce ethos table)
  - https://www.dpss.space/bgs (Deep Space Syndicate BGS Guide)
  - https://elite-dangerous.fandom.com/wiki/Government
- **Notes**: The wiki page does not explicitly mention the 4-category ethos classification in the current text, but the government type mapping implies it (via the groupings in the government type section). The ethos classification determines conflict types (War vs Election), which is a critical BGS mechanic.
- **Action**: Consider adding a dedicated "Ethos分类" sub-section under "政府类型" to explicitly document the 4 categories and their conflict implications.

---

### Claim 8: "受托派系 (Adopted Factions) — 玩家照顾已停运的PMF或NPC派系"
- **English search**: "Elite Dangerous adopt defunct PMF faction" / "Elite Dangerous adopted faction caretaker squadron defunct PMF support" / "how do i make a PMF"
  - **Findings**: CONFIRMED as a community practice, but it is informal — not an official game mechanic.
    - **"Adopting" a faction** means players/squadrons choose to consistently support an existing minor faction through BGS activities (missions, trade, bounty hunting, exploration data).
    - This practice became more common after Frontier **permanently suspended new PMF applications** (announced with Update 15, early 2023).
    - As one community member stated: "you can still 'adopt' a faction that has been abandoned by whoever made it, plenty of those to go around."
    - Another noted: "the adoption is in your head. pick one of the many thousands of inhabited systems... imagine you being their leader."
    - There is **no in-game mechanic** for "adopting" — it is purely roleplay/BGS activity. Functionally, supporting an "adopted" faction is identical to supporting any other faction.
    - A squadron can be linked to an adopted faction via the squadron menu, giving it a formal association without needing a PMF.
- **Chinese search**: N/A
- **Classification**: CONFIRMED (as community practice/informal classification, not official game mechanic)
- **Sources**:
  - https://forums.frontier.co.uk/threads/how-do-i-make-a-pmf.635683/
  - https://steamcommunity.com/app/359320/discussions/0/4343229540497985252/ (what happens to dead PMFs)
  - https://steamcommunity.com/app/359320/discussions/0/4414173228276063143/ (video explaining player factions)
  - https://forums.frontier.co.uk/threads/new-player-minor-faction-system.440466/ (PMF application closure)
- **Notes**: The 3-way classification (PMF / NPC / Adopted) is a useful community taxonomy but is not recognized by the game engine. All three are mechanically identical minor factions. The wiki correctly identifies this in the NPC派系 section: "机制上与PMF无区别."
- **Action**: Consider adding a note clarifying that "受托派系" is community terminology with no in-game mechanical distinction.

---

### Claim 9: "声望每天自动微幅恢复" (Reputation auto-recovers slightly each day)
- **English search**: "Elite Dangerous reputation auto recovery rate daily" / "Elite Dangerous reputation decay passive recovery" / "Hostile with Minor Faction"
  - **Findings**: The claim is **partially correct but imprecise and misleading**.
    - **For Minor Factions:**
      - **Hostile → Unfriendly**: DOES passively recover at approximately **~2% per day**, even when logged out. This "anti-decay" was specifically designed to allow players to eventually repair relations.
      - **Allied status**: Does **NOT** decay. Once Allied with a minor faction, you stay Allied unless you actively work against them.
      - **Neutral/Cordial/Friendly**: No passive decay. Reputation changes only through player actions.
    - **For Major Factions (Federation, Empire, Alliance):**
      - **Allied → Friendly**: Decays at about **1 percentage point every couple of days**, stopping at 75% (top of Friendly).
      - **Hostile → Unfriendly**: "Anti-decays" upward similarly.
      - This decay happens whether logged in or not.
    - The wiki's phrasing "微幅恢复" (slightly recovers) is vague and implies reputation always drifts toward neutral from both directions, which is incorrect for minor factions — only negative reputation recovers.
- **Chinese search**: N/A
- **Classification**: PARTIALLY CONFIRMED (true for negative reputation, false for positive — Allied does NOT decay for minor factions)
- **Sources**:
  - https://forums.frontier.co.uk/threads/hostile-with-minor-faction.551742/#post-8619247
  - https://forums.frontier.co.uk/threads/understanding-reputation-and-influence-decay-mechanics.637752/
  - https://elite-dangerous.fandom.com/wiki/Reputation
  - https://gaming.stackexchange.com/feeds/question/301604
- **Notes**: The wiki page correctly notes that hostile prevents mission acceptance and docking, so the passive recovery is important for players who become accidentally hostile. However, the claim should distinguish between major and minor faction reputation mechanics.
- **Action**: Rewrite the reputation auto-recovery claim to be accurate:
  - "敌对声望每天自动微幅恢复（约2%/天），直到回到不友善。友好和同盟声望不会被动衰减（但超级大国声望会缓慢衰减至75%）。"

---

### Claim 10: Superpower reputation mechanics (implied by government type listing)
- **English search**: "Elite Dangerous superpower reputation federation empire alliance mechanics" / "Elite Dangerous major faction reputation"
  - **Findings**: The wiki page mentions "联邦(Federal)" as if it were a government type in the black market mapping section, which is a category error.
    - **"Federal" is a superpower allegiance**, not a government type. Federal-aligned factions can have various government types (Democracy, Confederacy, Corporate, Theocracy, Anarchy/Rebel).
    - Superpower reputation operates as a **separate layer** from minor faction reputation. Superpower reputation:
      - Has the same 6-level scale (Hostile → Allied) as minor factions
      - **Decays** from Allied back toward Friendly (unlike minor factions, which do NOT decay from Allied)
      - **Amplifies** minor faction rep gains/losses with aligned factions
      - Is gained through missions for aligned minor factions, trade at aligned stations, bounty redemption, and exploration data sales
    - **Superpower Rank** (naval rank for Federation and Empire only) is a separate third system that unlocks permits and ships — this is NOT reputation.
    - The Alliance has superpower reputation but no naval ranks.
- **Chinese search**: N/A
- **Classification**: NOT A CLAIM in the wiki per se — but the wiki's use of "联邦" as a government type is an error that conflates two game systems.
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/357284767242607846/ (Increasing Reputation vs. Increasing Rank)
  - https://forums.frontier.co.uk/threads/what-is-the-point-of-alliance-reputation-other-than-homeworld-access.552472/
  - https://elitedangerous-archive.fandom.com/wiki/The_Federation
- **Notes**: This is closely tied to Claim 5's error (listing "Federal" as a government type). The faction page conflates superpower allegiance with government type.
- **Action**: Remove "联邦" from the government type list. Consider adding a brief note distinguishing: 政府类型 (government type, e.g., Democracy) vs 超级大国隶属 (superpower allegiance, e.g., Federal). If the page wants to address superpower reputation, that should be a separate section or a link to a dedicated page.

---

### Claim 11: Faction types — PMF vs NPC vs "Adopted" (3-type classification)
- **English search**: "Elite Dangerous PMF NPC faction types adopted" / "Elite Dangerous player minor faction definition" / "Player Minor Factions vs NPC Factions"
  - **Findings**: CONFIRMED as a useful community taxonomy, but with the following nuances:
    - **PMF (Player Minor Faction)**: Created by Frontier at player group request. Applications permanently suspended as of Update 15 (early 2023). Functionally identical to NPC factions.
    - **NPC Faction**: Generated by Frontier as part of galaxy generation. "原生派系名称常包含其母星系名" — partially true. Many native NPC factions do include the system name (e.g., "Sol Workers' Party"), but this is a convention, not a rule. Many NPC factions have names unrelated to their system.
    - **Adopted Faction**: Community terminology for any faction (PMF or NPC) that a player/squadron has chosen to consistently support. No in-game distinction. As one source states: "Nobody can own a minor faction, player-named or otherwise. Only influence them."
    - **Mechanically, all three are identical.** The BGS treats them exactly the same.
- **Chinese search**: N/A
- **Classification**: CONFIRMED (as community taxonomy, not official game categories)
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4414173228276063143/ (Video explaining player factions)
  - https://steamcommunity.com/app/359320/discussions/0/4343229540497985252/ (what happens to dead PMFs)
  - https://forums.frontier.co.uk/threads/new-player-minor-faction-system.440466/ (New PMF system announcement)
  - https://www.dpss.space/bgs (BGS Guide)
- **Notes**: The "NPC派系" section says "原生派系名称常包含其母星系名" — this is a weak convention at best. Many NPC factions do NOT follow this pattern.
- **Action**: Consider softening the "原生派系名称常包含其母星系名" claim or adding a note that it's a tendency, not a rule.

---

### Claim 12: "控制资产 = 星系的主空间站（通常距A恒星最近的大型太空港）"
- **English search**: "Elite Dangerous controlling station definition BGS" / "Elite Dangerous BGS controlling faction station" / "Elite Dangerous primary starport definition"
  - **Findings**: The official BGS definition is: "Whichever minor faction controls the **primary Starport** for the system is considered the controlling faction for the system." (Fandom wiki, Background Simulation page)
    - The "primary Starport" is the system's main orbital station — typically the largest starport (Coriolis, Orbis, or Ocellus) in the system.
    - The "距A恒星最近的大型太空港" (closest to A star, largest starport) is a **community heuristic**, not an official definition. However, it is operationally correct in the vast majority of systems. The primary starport is almost always:
      1. The closest large starport to the system's primary star (arrival point)
      2. Typically a Coriolis, Orbis, or Ocellus type (not an Outpost)
    - The System Map shows the "Arrival Point" distance from the main star, which allows players to verify which station is closest.
    - Control of the primary starport determines: system controlling faction name, system map faction display, jurisdiction/laws, and which faction's influence appears as "controlling" in the UI.
- **Chinese search**: N/A
- **Classification**: CONFIRMED (the operational definition is correct; the phrasing "通常" acknowledges it's a heuristic)
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Background_Simulation — "Whichever minor faction controls the primary Starport for the system is considered the controlling faction for the system."
  - https://www.elitedangerous.net/landing-pad-size-distance-from-star-tutorial.php
- **Notes**: The wiki's phrasing with "通常" (usually) is appropriately hedged. The definition is accurate for gameplay purposes.
- **Action**: None required. The current phrasing is good.

---

## Summary of Required Actions

| Priority | Claim | Issue | Action |
|----------|-------|-------|--------|
| **CRITICAL** | Claim 3 | Missing "Cordial" reputation tier | Add "友善(Cordial, 15%)" between Neutral and Friendly. Add percentage thresholds. |
| **HIGH** | Claim 4 | Anarchy faction is 7% not 6% | Change 6% → 7% |
| **HIGH** | Claim 5 | "联邦" incorrectly listed as government type | Remove "联邦" from government type list. Add missing types (Communist, Confederacy, Patronage, Theocracy). |
| **HIGH** | Claim 9 | Reputation recovery claim is imprecise | Specify that only negative (Hostile) rep recovers, Allied does NOT decay for minor factions. |
| **MEDIUM** | Claim 1 | "Max 8" is imprecise | Clarify standard cap is 7, 8 only in invasions or PMF insertion. |
| **MEDIUM** | Claim 5 | Missing BGS state overrides | Add note that Civil Unrest temporarily opens black markets in Autocrat/Corporate systems. |
| **MEDIUM** | Claim 6 | Ship inventory oversimplified | Soften the claim — note economy type and station type as primary determinants. |
| **LOW** | Claim 2 | Native faction immunity applies to all, not just PMF | Consider noting NPC factions also immune in home system. |
| **LOW** | Claim 7 | Ethos classification not explicitly documented | Add dedicated "Ethos分类" sub-section. |
| **LOW** | Claim 8 | "Adopted" is community terminology | Add note clarifying no official in-game "adoption" mechanic. |
| **LOW** | Claim 11 | "原生派系名称常包含其母星系名" is weak convention | Soften or qualify this claim. |

## Overall Assessment

The factions.md page has **2 critical factual errors** (missing reputation tier, wrong anarchy percentage) and **1 significant category error** (conflating "Federal" superpower allegiance with government type). The remaining claims are mostly correct but several are imprecise or oversimplified. The page is generally well-structured and the cross-references are solid.

The most impactful fix is adding the **Cordial reputation tier**, as this affects player understanding of reputation progression and mission access thresholds.

# Audit Report: influence-management.md
## Search date: 2026-07-20
## Sources consulted
### Primary
- **ED-BGS指南 V3.0 (2025版)** — Chinese translation of Cmdr Purrfect's BGS Guide; the wiki's primary raw source
- **SINC BGS Guide** (Cmdr Purrfect) — https://sinc.science/bgsguide.pdf
- **SWAT Portal BGS 2024 Guide** — https://swat-portal.com/forum/filebase/download/1168/

### Elite Dangerous Fandom Wiki
- https://elite-dangerous.fandom.com/wiki/Background_Simulation
- https://elite-dangerous.fandom.com/wiki/Influence
- https://elite-dangerous.fandom.com/wiki/Mission_Board
- https://elite-dangerous.fandom.com/wiki/Black_Market
- https://elite-dangerous.fandom.com/wiki/Notoriety
- https://elite-dangerous.fandom.com/zh/wiki/Background_Simulation (Chinese)

### Frontier Forums
- https://forums.frontier.co.uk/threads/bgs-question.628948/
- https://forums.frontier.co.uk/threads/problems-with-exobiology-and-proposed-solutions.599520/
- https://forums.frontier.co.uk/threads/bgs-guide-2024-2-0-released.629028/
- https://forums.frontier.co.uk/threads/bgs-guide-2025-draft-for-review.635917/
- https://forums.frontier.co.uk/threads/hostile-with-minor-faction.551742/
- https://forums.frontier.co.uk/threads/the-balance-of-atr-response-bgs-wise.402450/
- https://forums.frontier.co.uk/threads/smuggling-influence-question.543773/
- https://forums.frontier.co.uk/threads/anarchy-factions-and-black-market-query.439015/
- https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/
- https://forums.frontier.co.uk/threads/bgs-odissey.585774/
- https://forums.frontier.co.uk/threads/how-to-change-which-faction-controls-my-station.639296/
- https://forums.frontier.co.uk/threads/bgs-trading-smuggling-decorrelate-system-source-and-goods-when-registering-a-bgs-transaction.476108/
- https://forums.frontier.co.uk/threads/advice-needed-how-to-retreat-a-faction.645131/
- https://forums.frontier.co.uk/threads/convenient-way-to-get-rid-of-notoriety.637318/

### Community Guides & Tools
- **Deep Space Syndicate BGS Guide** — https://www.dpss.space/bgs
- **SINC BGS Controlled Experiment (Exobiology)** — https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md
- **EDBGS Tool** — https://git.aror.org/florian/EDBGS
- **Colonia Census BGS Reference** — https://cdb.sotl.org.uk/missions
- **Remlok Industries BGS Guide** — http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en

### Steam Community
- https://steamcommunity.com/app/359320/discussions/0/3272435584434870880/
- https://steamcommunity.com/app/359320/discussions/0/5750503966472890907/
- https://steamcommunity.com/app/359320/discussions/0/1290691308590309927/
- https://steamcommunity.com/app/359320/discussions/0/3762228679801161598/
- https://steamcommunity.com/app/359320/discussions/0/595158831570596625/

### Other Community Sources
- https://www.elitepve.com/viewtopic.php?p=109401
- https://www.elitepve.com/viewtopic.php?p=49229
- https://www.elitepve.com/viewtopic.php?p=50303
- https://inara.cz/elite/board-thread/2/391845/
- https://forums.mmorpg.com/discussion/425166/elite-dangerous-removing-hostile-faction-rating

---

### Claim 1: Control margin thresholds (5%, 10%, 20%, 30%)
**Wiki says:**
- < 5%: Danger — conflict imminent
- 5-10%: Warning — needs attention
- 10-20%: Healthy
- > 20%: Stable
- > 30%: Watch for unwanted expansion

- **English search**: "Elite Dangerous BGS control margin thresholds" "Elite Dangerous conflict trigger influence gap threshold" "elite-dangerous.fandom.com influence conflict" → Conflict is triggered when two factions' influence levels "collide" (become close enough to cross into each other's range), not at a fixed percentage gap. The game locks the two factions at equal influence and initiates a pending conflict state. No fixed percentage gap is coded in the game — it depends on the trajectory of influence movement. The specific 5%/10%/20%/30% bands are practical heuristics developed by the BGS community through experience.
- **Chinese search**: "精英危险 BGS 控制利润率 阈值" "精英危险 影响力 冲突 触发 差距" → No official Chinese-language documentation with these exact bands. These are community guidelines.
- **Classification**: PARTIALLY CONFIRMED (as community heuristics, not hard-coded game mechanics)
- **Sources**:
  - Source document line 695: Mentions "必须维持的最低控制利润率" as a concept each faction should define for itself — confirming it's a faction-defined threshold, not game-enforced.
  - Source document line 787: States each faction should have a plan defining at what control margin deterioration level to intervene — further confirming these are self-defined triggers.
  - Source document line 791: Uses 4.5% as an example of "极低的比例" where conflict could erupt — consistent with wiki's <5% danger zone.
  - Source document line 349-353: Explains conflict triggers when two factions' influence "碰撞" (collide/become close), and the conflict locks them at similar influence levels. No fixed percentage is specified.
  - elite-dangerous.fandom.com: Conflicts trigger when factions reach similar influence and at least one owns an asset. The exact gap varies by situation.
- **Notes**: The threshold bands are reasonable community guidelines and commonly used by BGS squadrons. However: (1) The actual conflict trigger is influence CROSSOVER (two factions' influence paths crossing each other), not a fixed gap. Both factions must also be above ~7.5% minimum — factions below this floor can pass each other without triggering a conflict. (2) A separate "60% coup" mechanic exists: if a non-controlling faction reaches >60% influence, it auto-triggers a conflict for system control regardless of the gap. (3) The "> 30%: Watch for unwanted expansion" entry is logically disconnected from the margin concept — expansion triggers at 75% absolute influence, not at any margin level. A margin of >30% could mean the faction is at 45% (no expansion risk) or at 75% (expansion imminent). The margin alone does not indicate expansion risk. (4) There is no game-coded "conflict gap" — the wiki's 5% threshold is a community heuristic for "close enough that crossing is imminent given normal influence movement rates."
- **Action**: Add a note clarifying these are community best-practice guidelines, not hard-coded game thresholds. Revise the >30% entry to "> 30%: Verify absolute influence is below the 75% expansion threshold." Consider adding the 60% coup mechanic and 7.5% minimum floor as additional conflict risk factors.

---

### Claim 2: Boosting high-influence (>60%) faction is extremely difficult
**Wiki says:** "高影响力（>60%）: 极难继续推高" — High influence (>60%): extremely difficult to continue boosting

- **English search**: "Elite Dangerous BGS boosting high influence faction difficult diminishing returns" "Elite Dangerous influence 60 percent diminishing returns" → No specific 60% threshold exists in game code. The difficulty is a consequence of diminishing returns and zero-sum math. Community sources vary on the exact percentage where boosting becomes notably harder (some say 50%, some 65%, some 70%).
- **Chinese search**: "精英危险 BGS 高影响力 提升困难 60%" → Limited results. The source document mentions this concept but without specifying 60% as a hard threshold.
- **Classification**: PARTIALLY CONFIRMED (true in practice but not a coded threshold)
- **Sources**:
  - Source document lines 845-865: Documents the diminishing returns with logarithmic formulas. Bounty: `1.33 * log2(bounty/450000)`, Exploration: `0.5 * log2(value/1000000)`, Trade: `0.5 * log2(value/100000)`, Missions: `0.5 * log2(mission_influence)`.
  - Source document lines 827-829: "填充这些桶是非常快的，但...这个桶自身好像也在不断地'变深变宽'" — buckets become progressively harder to fill.
  - Source document line 851-852: Notes the curves "在后期是多么快速地趋向于平缓" (how quickly the curves flatten in later stages).
  - The zero-sum constraint (all factions must sum to 100%) compounds the difficulty: pushing from 60% to 70% requires extracting 10% from a shrinking pool of other factions.
- **Notes**: The 60% figure is a practical rule of thumb, not a coded threshold. The underlying mechanism is: (a) logarithmic diminishing returns on action inputs, (b) zero-sum redistribution from an increasingly small pool, (c) potential "resistance" from opposing player groups. The source document does not cite 60% specifically — this appears to be the wiki author's chosen threshold based on community consensus.
- **Action**: Consider adding a brief explanation that this difficulty comes from diminishing returns + zero-sum math, not a specific 60% game cap. The exact percentage where boosting becomes notably harder depends on system population and other factors.

---

### Claim 3: Low-influence factions gain influence more easily ("influence naturally flows high to low")
**Wiki says:** "低影响力（<10%）: 少量行动即可显著提升" and "影响力天然从高流向低" — Low influence (<10%): small actions can significantly increase; influence naturally flows from high to low

- **English search**: "Elite Dangerous BGS low influence easier to boost mechanic" "Elite Dangerous influence flows to weak factions passive mechanic" → There is NO passive "natural flow" mechanic in the game. The effect is purely a mathematical consequence of the zero-sum system combined with diminishing returns. Some community guides use the "flow" metaphor but it is misleading.
- **Chinese search**: "精英危险 BGS 低影响力 更容易提升 机制" "精英危险 影响力 自然流动" → No separate "natural flow" mechanic documented.
- **Classification**: PARTIALLY CONFIRMED (effect is real; explanation as "natural flow" is misleading)
- **Sources**:
  - Source document line 903: "影响力总和始终为 100%" — all influence sums to 100%, confirming the zero-sum constraint.
  - Source document line 895: Recommends targeting a single beneficiary and a single victim for maximum transfer — reinforcing the active, zero-sum nature.
  - Source document line 309: Describes the "阴阳模型" — simultaneously pushing up and pulling down, which is active manipulation, not passive flow.
  - The mathematical reality: at low influence, the same absolute influence gain translates to a larger percentage increase. And since influence is redistributed from higher factions (due to zero-sum), low factions appear to "attract" influence — but only because active player actions are redistributing it.
- **Notes**: The phrase "影响力天然从高流向低" (influence naturally flows from high to low) is problematic because it implies a passive game mechanic that does not exist. In reality, player actions push influence from one faction to another. The zero-sum system means any gain for one faction must come as a loss from another, and diminishing returns mean it's easier to push a low faction up than a high faction further up. But nothing "naturally flows" — all changes require active player input. This distinction matters for strategic planning: you cannot wait for influence to passively shift; you must actively transfer it.
- **Action**: Rephrase to clarify this is a mathematical consequence: "由于零和系统与收益递减效应，低影响力派系更容易通过少量行动获得百分比提升" (Due to the zero-sum system and diminishing returns, low-influence factions more easily gain percentage increases from small actions). Remove or significantly qualify the "natural flow" language.

---

### Claim 4: Murder is most efficient suppression action
**Wiki says:** Murder ranked first in negative actions table with "极高" (extremely high) efficiency, with side effects: high bounty, high notoriety

- **English search**: "Elite Dangerous BGS murder most effective suppression influence" "Elite Dangerous negative influence actions ranked efficiency" "Elite Dangerous murder vs smuggling BGS efficiency comparison" "site:forums.frontier.co.uk ATR balance BGS murder" → Murder has the highest per-action impact of all negative actions. However, calling it "most efficient" overall needs context: ATR (Advanced Tactical Response) rate-limits sustained murder — after 4-16 kills (depending on security level), invincible ATR forces retreat. In a ~9M population system, smuggling ~10,000 tons on black market yields ~4-5% influence decline per tick, which is more sustainable over time than murder. Critical caveat: during War/Civil War, murder has NO influence effect (only combat bonds work). Murder works universally against ALL government types; black market does not (backfires on Anarchy factions).
- **Chinese search**: "精英危险 BGS 谋杀 降低影响力 效率最高" → Chinese Fandom wiki confirms murder lowers influence; no comprehensive Chinese comparison of suppression methods found.
- **Classification**: PARTIALLY CONFIRMED (per-action ranking correct; "most efficient" label needs contextual caveats)
- **Sources**:
  - Source document line 1178: "谋杀（清清白白杀生）：依然是所有负面行动中权重最大、见效最快的" (Murder remains the highest-weight, fastest-acting of all negative actions).
  - Source document line 1148: Space murder is "快得多且影响力权重也高得多" (much faster with much higher influence weight) — but this is per-action, not per-unit-time.
  - Source document lines 1102-1104: Consequences — bounties 100-200M in under an hour, ATR after 4-16 kills.
  - ATR thresholds (line 1108): Low = 16 kills, Medium = 8, High = 4 before ATR deploys.
  - **Frontier Forums ATR balance**: https://forums.frontier.co.uk/threads/the-balance-of-atr-response-bgs-wise.402450/ — ATR was designed so "one kill and out" is comparable to one bounty kill.
  - **Smuggling vs murder comparison**: https://forums.frontier.co.uk/threads/smuggling-influence-question.543773/ — ~10,000 tons black market = ~4-5% influence decline per tick in ~9M pop system.
  - **Notoriety mechanics**: https://elite-dangerous.fandom.com/wiki/Notoriety — 1 pt/kill, cap at 10, decays at 1 pt per 2 hours active gameplay.
  - **SWAT Portal BGS Guide**: https://swat-portal.com/forum/filebase/download/1168/
  - **SINC BGS Guide**: https://sinc.science/bgsguide.pdf
  - **Deep Space Syndicate BGS Guide**: https://www.dpss.space/bgs — confirms the "force multiplier" strategy.
- **Notes**: The wiki correctly ranks murder at the top per-action, but the "efficiency" label is misleading without context: (1) Smuggling is more efficient per unit of sustained play time due to ATR constraints on murder. (2) Murder at Odyssey settlements bypasses ATR (ATR never spawns on ground), making it truly efficient there — this is the 2024 "meta" and should be noted. (3) During War/Civil War, murder has ZERO influence effect — a critical omission from the wiki. (4) An "assault loophole" exists: shooting but not destroying ships counts as ~1/4 of a murder for BGS without generating notoriety.
- **Action**: Add contextual caveats: (a) note ATR rate-limiting makes smuggling potentially more efficient for sustained ops, (b) note Odyssey settlement murder bypasses ATR, (c) add critical warning that murder has NO influence effect during War/Civil War states.

---

### Claim 5: Bulk stolen goods technique for suppressing influence
**Wiki says:** Collect large amount of stolen goods → sell to target station black market → significantly lower controlling faction influence

- **English search**: "Elite Dangerous bulk stolen goods black market lower influence technique" "Elite Dangerous illegal salvage black market BGS fleet carrier" "site:forums.frontier.co.uk anarchy black market BGS" → The technique is explicitly documented in the definitive BGS guide under the exact name "Top Tip: Boosting (and reducing) influence using bulk stolen goods." Frontier moderator Jane Turner confirmed the Anarchy exception: "You can actually raise the influence of Anarchies by selling your stolen booty to their BM." Community calibration: in a ~9M population system, ~10,000 tons = ~4-5% influence decline. Transaction optimization: source goods from multiple different systems for maximum BGS transaction count.
- **Chinese search**: "精英危险 黑市 赃物 降低影响力" → Chinese Fandom wiki's action-effects table confirms smuggling = DOWN influence, pushes Bust.
- **Classification**: CONFIRMED (with critical caveats not in wiki)
- **Sources**:
  - **SWAT Portal BGS 2024 Guide** (page 41): https://swat-portal.com/forum/filebase/download/1168/ — dedicated section on bulk stolen goods technique.
  - Source document lines 1193-1212: Full section "顶级技巧：利用大宗赃物来压低影响力" (Top Technique: Using Bulk Stolen Goods to Suppress Influence).
  - **Frontier Forums Anarchy BM Query**: https://forums.frontier.co.uk/threads/anarchy-factions-and-black-market-query.439015/ — Frontier moderator Jane Turner confirmed Anarchy factions GAIN influence from black market sales.
  - **Smuggling influence calibration**: https://forums.frontier.co.uk/threads/smuggling-influence-question.543773/ — ~10,000 tons in ~9M pop system = ~4-5% influence decline.
  - **BGS transaction optimization**: https://forums.frontier.co.uk/threads/bgs-trading-smuggling-decorrelate-system-source-and-goods-when-registering-a-bgs-transaction.476108/ — goods from same source may count as single transaction.
  - **Steam Community piracy BGS**: https://steamcommunity.com/app/359320/discussions/0/1290691308590309927/ — confirms black market decreases controlling faction influence for non-anarchy factions.
- **Notes**: The wiki's description is accurate but omits critical operational details. Key omissions: (1) **Anarchy exception**: selling at Anarchy-controlled station black markets RAISES their influence — this is Frontier-confirmed and could ruin a suppression operation. (2) **State restrictions**: black market sales have ZERO effect during War, Civil War, Bust, or Lockdown; black market is entirely SHUT during Lockdown. (3) **Boom amplification**: black market effect is DOUBLED during Boom — optimal timing. (4) **Transaction optimization**: source stolen goods from multiple different systems to maximize BGS transaction count (same-source goods may count as single transaction). (5) The optimal Fleet Carrier version requires Secure Warehouse module. (6) Getting scanned with illegal goods damages personal reputation but does NOT directly affect influence — only completed black market sales affect influence.
- **Action**: Add the Anarchy exception prominently. Add state restrictions (no effect during War/Civil War/Bust/Lockdown). Add Boom amplification note. Add source diversification tip.

---

### Claim 6: Simultaneously boost all weak factions while suppressing target
**Wiki says:** Best suppression strategy = negative actions against controlling faction + slightly boost all other weak factions, because influence naturally flows from high to low

- **English search**: "Elite Dangerous BGS suppress faction boost all others strategy" "Elite Dangerous BGS force multiplier multiple factions" "site:forums.frontier.co.uk boost all rival factions BGS" → The strategy is fully substantiated by multiple independent sources. Deep Space Syndicate BGS Guide uses the exact "force multiplier" language: "Pushing all other (low-influence) factions upward while performing negative actions against the controlling faction is a force multiplier." Frontier Forums confirms: "supporting all of them will drop the controlling faction faster than supporting just one." The mechanism is proportional redistribution at the daily tick — a portion of pooled influence (~10% estimated) is redistributed. However, the optimal approach is a two-phase strategy: Phase 1 spread across all rivals for rapid target suppression, Phase 2 concentrate on whichever rival emerges closest to target to trigger conflict (both factions must be above ~7.5% and within ~5% of each other).
- **Chinese search**: "精英危险 BGS 同时压制和提升 所有弱小派系" → Chinese Fandom wiki confirms zero-sum nature but no dedicated multi-faction strategy section found.
- **Classification**: CONFIRMED
- **Sources**:
  - **Deep Space Syndicate BGS Guide**: https://www.dpss.space/bgs — uses exact "force multiplier" terminology for this strategy.
  - Source document line 895: Recommends targeting a single beneficiary and a single victim — a more focused variant.
  - Source document line 309: "阴阳模型" (Yin-Yang model) — the approach of simultaneously pushing up and pulling down.
  - **Frontier Forums change controlling faction**: https://forums.frontier.co.uk/threads/how-to-change-which-faction-controls-my-station.639296/ — "supporting all of them will drop the controlling faction faster."
  - **Steam Community removing controlling faction**: https://steamcommunity.com/app/359320/discussions/0/3272435584434870880/ — "if you raise the INF of all the other factions, the INF of the controlling faction will drop to match."
  - **Frontier Forums influence caps**: https://forums.frontier.co.uk/threads/influence-caps-gains-and-the-wine-analogy.423837/ — Jane Turner's "bucket/pool" model explaining proportional redistribution at tick.
  - **SINC BGS Guide**: https://sinc.science/bgsguide.pdf
- **Notes**: The wiki's claim is confirmed as a valid and commonly recommended strategy. However, the rationale "because influence naturally flows from high to low" (see Claim 3) is an oversimplification — the actual mechanism is proportional redistribution at the daily tick, not continuous flow. Two important strategic additions from community sources: (1) Two-phase approach: spread efforts across all rivals for rapid suppression, then concentrate on the strongest contender to trigger conflict. (2) Kill Warrant Scanner synergy: one kill benefits multiple factions simultaneously, making it highly efficient for boosting all weak factions at once. (3) Population scaling: this strategy requires proportionally more effort in high-population systems (~6x for 1B vs 1K population).
- **Action**: Consider adding: (a) the two-phase strategy nuance, (b) Kill Warrant Scanner synergy note, (c) population scaling reminder, (d) clarify that redistribution happens at daily tick, not as continuous "flow." Despite the source document recommending a single beneficiary, the multi-faction boost strategy is widely validated and should remain in the wiki.

---

### Claim 7: Exobiology is fastest reputation recovery AND has zero BGS influence effect
**Wiki says:** "外星生物学数据是恢复声望的最快方法且不影响影响力，可无限使用" — Exobiology data is the fastest reputation recovery method, does not affect influence, can be used unlimited times

- **English search**: "Elite Dangerous exobiology no influence effect Vista Genomics BGS" "site:forums.frontier.co.uk exobiology BGS influence" "Elite Dangerous Vista Genomics reputation only no BGS" → Massively confirmed. The SINC BGS experiment (vanderaj/edbgs-science GitHub) conducted controlled testing: 3 days control, 3 days exobiology dumps, 3 days exploration dumps, then massive dumps of both. Conclusion: "There is no BGS effect from exobiology, only exploration data." Results reviewed by the ED BGS Discord Server. The EDBGS tool developer removed exobiology from BGS reports citing "multiple confirmations." Frontier Forums threads #628948, #588489, #599520 all confirm zero BGS impact.
- **Chinese search**: "精英危险 外星生物学 Vista Genomics 不影响影响力" → Source document explicitly confirms; no Chinese-language primary sources contradict.
- **Classification**: CONFIRMED
- **Sources**:
  - **SINC BGS Controlled Experiment**: https://github.com/vanderaj/edbgs-science/blob/main/exploration/exobiology-bgs-effect.md — rigorous controlled experiment proving zero BGS effect from exobiology data.
  - **EDBGS tool changelog**: Exobiology removed from BGS reports in commit 1c0c864e62, citing "multiple confirmations that exo biology donations don't affect BGS at all."
  - Source document line 956: "外星生物学数据对于派系影响力本身是没有任何直接效果的" (Exobiology data has absolutely no direct effect on faction influence).
  - Source document line 958: "外星生物学数据对派系影响力没有任何影响，你可以放心大胆地随时根据需要重复这个操作无数次" (Exobiology data has zero effect on faction influence; you can safely repeat this operation unlimited times).
  - Source document line 803: "外空生物学数据：恢复声望最快的方式，但它只能提高你在该空间站拥有者派系的声望，而不会影响其影响力" (Exobiology data: fastest reputation recovery, but only raises reputation with the station owner faction, does not affect its influence).
  - Source document line 975: "永远首选使用外星生物学数据来解决声望危机。它比战斗赏金兑换的方式更快，且对BGS没有任何副作用" (Always prefer exobiology data for reputation crises. It's faster than bounty redemption and has zero BGS side effects).
  - Frontier Forums BGS question: https://forums.frontier.co.uk/threads/bgs-question.628948/
  - Frontier Forums exobiology problems: https://forums.frontier.co.uk/threads/problems-with-exobiology-and-proposed-solutions.599520/
  - SINC BGS Guide: https://sinc.science/bgsguide.pdf
- **Notes**: This is a critical strategic mechanic and one of the most emphatically confirmed claims across both the source document and the wider community. The SINC BGS experiment provides the definitive empirical proof. Vista Genomics is the only "pure reputation" action in the game — it affects reputation without touching the BGS influence landscape. One caveat: "fastest" assumes pre-collected exobiology data. Collecting 60-90M Cr from scratch requires hours to days of exploration. No official Frontier Developments statement was found confirming this mechanic, but community testing is rigorous and independently corroborated by multiple parties.
- **Action**: None needed for core claim. Consider adding a note that "fastest" assumes pre-collected data; collecting exobiology samples from scratch is time-consuming.

---

### Claim 8: Reputation recovery comparison ranking
**Wiki says:** Exobiology (fastest, zero BGS) > Bounties (fast, affects BGS) > Exploration data (somewhat fast, affects controlling faction)

- **English search**: "Elite Dangerous reputation gain comparison exobiology bounty exploration ranking" "Elite Dangerous fastest way to gain reputation with faction 2024 2025" → The SINC BGS guide explicitly ranks exobiology first, stating "Use exobiology by preference. It is faster than combat bounties and better for BGS." Exploration data only affects the controlling faction at the station (~8-18M Cr for Neutral to Allied). Bounty vouchers redeemed at a controlled station affect that faction's influence.
- **Chinese search**: "精英危险 声望恢复 最快方法 对比 外星生物学 赏金 探索" → Source document provides this exact ranking; no Chinese-language primary sources independently compared all three.
- **Classification**: CONFIRMED
- **Sources**:
  - **SINC BGS Guide**: https://sinc.science/bgsguide.pdf — explicitly ranks exobiology first for reputation recovery.
  - Source document lines 801-805: Lists the three methods in exactly this order with matching descriptions.
  - Steam Community discussion on exploration data reputation: https://steamcommunity.com/app/359320/discussions/0/5750503966472890907/ — confirms exploration data only affects the controlling faction.
  - Frontier Forums BGS guide announcement: https://forums.frontier.co.uk/threads/bgs-guide-2024-2-0-released.629028/
- **Notes**: The wiki accurately reflects the source document and community consensus. An important nuance from the source (line 805) and community discussions: exploration data specifically benefits the CONTROLLING faction (not any faction), and reduces ALL other factions' influence. This distinction matters: if you need reputation with a non-controlling faction, bounty hunting at that faction's station is the correct approach; exploration data would help the wrong faction. Also notable: exploration data "has no natural enemy" (line 947) — other players cannot directly counter exploration data dumps, making it uniquely resilient as a reputation/BGS tool.
- **Action**: Consider adding a note that exploration data specifically benefits the CONTROLLING faction, which may not be the faction you want to help. This nuance is important for strategic decision-making. Consider adding credit thresholds for each method.

---

### Claim 9: Hostile recovery flow with specific credit amounts
**Wiki says:** 
1. Earn 5-10 million bounty at hazardous RES in hostile faction's system
2. Fly to system where faction exists but doesn't control, turn in bounties → leave hostile
3. Fly to Vista Genomics station the faction controls
4. Sell 60-90 million exobiology data → instant Allied

- **English search**: "Elite Dangerous hostile to allied recovery procedure bounty exobiology credits needed" "Elite Dangerous how much bounty to leave hostile status" → The specific procedure appears in multiple BGS community guides. Credit thresholds vary slightly between sources (some say 4-8 million bounty, some say 8-12 million) but the 5-10 million range is a reasonable consensus.
- **Chinese search**: "精英危险 敌对 恢复 同盟 赏金 外星生物学 5000万 9000万" → Source document provides exact procedure.
- **Classification**: CONFIRMED (matches source document exactly)
- **Sources**:
  - Source document lines 964-971: Describes the exact same 6-step procedure with identical credit thresholds:
    1. "前往该派系所控制的一个星系里的危险级资源提取点" (Go to hazardous RES in hostile faction's system)
    2. "赚取价值 500万到1000万信用币的战斗赏金" (Earn 5-10 million in bounties)
    3. "立刻离开该星系，飞到一个该派系虽然存在、但并未真正控制的星系去" (Leave and go to system where faction exists but doesn't control)
    4. "在那个非由其控制的空间站内交掉手中全部的赏金券。这一步将能把你从敌对状态立刻解救出来" (Redeem bounties at non-controlled station → leave hostile)
    5. "再次直接飞到一个该派系控制的星系，并且锁定一个设有 Vista Genomics 联络点的空间站" (Fly to Vista Genomics station the faction controls)
    6. "一次性卖掉你库存中价值 6000万至9000万信用币的外星生物学样本数据。你与该派系的声望将立刻重回同盟巅峰" (Sell 60-90 million exobiology data → instant Allied)
  - Source document line 973: Mentions the alternative (3000万+ bounty at a limited-size system alone) but warns it will significantly disrupt the BGS landscape.
  - Source document line 343: Confirms reputation automatically recovers very slowly from hostile status (passive daily recovery).
- **Notes**: The credit thresholds are estimates and may vary based on system population size and other factors. The exobiology amount (60-90M) is significantly higher than the bounty amount (5-10M) because exobiology only affects reputation (no influence side effect), requiring more credits for equivalent reputation gain. The bounty method has a dual effect (reputation + influence), which is why less is needed, but this makes it strategically risky. Additional context not in the wiki: (1) Hostile status naturally decays at ~2% per day back to Unfriendly — this is a slow passive recovery path if no action is taken. (2) Interstellar Factors (IF) cannot help with faction reputation recovery — IF only clears your own bounties/fines, which is a separate mechanic. For IF to work, the issuing faction must have NO presence in that system at all (stricter than the "doesn't control" requirement for bounty voucher redemption). (3) Allied status with minor factions does NOT decay. (4) The distinction between "redeeming bounty vouchers for reputation" (step 2) and "paying off bounties at IF" is important — they are different mechanics that are easy to confuse.
- **Action**: Consider adding a note that credit thresholds are estimates and may vary by system population and other factors. Add note about the alternative all-bounty method (30M+ bounties) as a fallback with BGS disruption warning. Clarify distinction between bounty voucher redemption (for reputation) and Interstellar Factors (for clearing player bounties).

---

### Claim 10: Donation missions and passenger missions have no BGS side effects
**Wiki says:** In the boosting actions table: "捐款和团队客运无副作用" (Donations and team passenger missions have no side effects)

- **English search**: "Elite Dangerous donation missions BGS effect influence" "Elite Dangerous passenger missions BGS influence effect" "site:forums.frontier.co.uk donation mission side effect" → Significant findings. Donation missions DO push the Boom economic state (a positive side effect). Passenger missions are UNIQUE among mission types — they affect destination faction influence, not just the source (issuing) faction, making them a "double-edged BGS tool." Specific passenger types (bulk prisoners, protesters, rebels, refugees) contribute to triggering Civil Unrest and Lockdown pending states at the destination system. Failing passenger missions reduces the target faction's influence.
- **Chinese search**: "精英危险 捐款任务 BGS 影响 副作用" "精英危险 客运任务 BGS 影响力 目的地" → Source document says "最不容易产生副作用的" (least likely to produce side effects), which is less absolute than the wiki's "无副作用."
- **Classification**: **CONTRADICTED** (passenger missions definitively have side effects; donation missions have Boom state effect)
- **Sources**:
  - **Fandom wiki Mission Board page**: https://elite-dangerous.fandom.com/wiki/Mission_Board — confirms donation missions "offer only reputation and influence as rewards" but does not address state effects.
  - Source document line 915: "直接捐款（Donations）和团队客运任务（Group Passenger Missions）是两种最不容易产生副作用的正面影响力获取方式，因为它们完全不会为任何其他派系带去额外的负面影响力" (Donations and group passenger missions are the two positive influence methods least likely to produce side effects, because they completely do not bring additional negative influence to any other faction).
  - **ElitePVE community**: https://www.elitepve.com/viewtopic.php?p=109401 — discussion of passenger mission destination effects.
  - **ElitePVE state effects**: https://www.elitepve.com/viewtopic.php?p=49229 — minor factions, system states, and charity missions.
  - **INARA discussion**: https://inara.cz/elite/board-thread/2/391845/ — passenger mission BGS effects discussed.
  - **Steam Community**: https://steamcommunity.com/app/359320/discussions/0/595158831570596625/ — passenger missions in 2025.
  - **SINC BGS Guide**: https://sinc.science/bgsguide.pdf
- **Notes**: The source document's claim is more nuanced than the wiki's simplified version. The source says these are "最不容易产生副作用的" (LEAST LIKELY to produce side effects) — not that they have NO side effects. Key distinctions: (1) Donation missions: boost influence, push Boom state, do NOT trigger negative states like Civil Unrest or Lockdown. They are relatively "clean" but not side-effect-free. (2) Passenger missions: uniquely affect destination faction influence (other mission types only affect the issuing faction). Specific passenger types (prisoners, protesters, rebels, refugees) can trigger Civil Unrest and Lockdown at the destination. Failing passenger missions reduces target influence. (3) Exobiology "donations" at Vista Genomics (Odyssey) are confirmed by EDBGS tool developers to have zero BGS effect — but these are NOT Mission Board donation missions. The wiki's table conflates these concepts and the "无副作用" label is factually incorrect for both mission types.
- **Action**: **REVISE.** The "无副作用" claim needs correction: (a) Donation missions should be described as boosting influence and pushing Boom, with no negative state triggers; (b) Passenger missions need a note about destination-faction influence effects and specific passenger type state triggers; (c) Clarify that Odyssey exobiology at Vista Genomics (not Mission Board donations) is the truly BGS-neutral action.

---

### Claim 11: Slaughtering ground settlements = medium efficiency, high notoriety
**Wiki says:** "屠戮地面定居点 | 中 | 高恶名度" — Slaughtering ground settlements = medium efficiency, high notoriety

- **English search**: "Elite Dangerous ground settlement massacre BGS influence effect" "Elite Dangerous Odyssey settlement raid BGS reduce influence notoriety" "site:forums.frontier.co.uk BGS Odyssey settlement" → Settlement massacres are listed as a recognized suppression method in SWAT Portal 2024 BGS Guide and Cmdr Purrfect's guide. On-foot murder in non-anarchy settlements does generate notoriety (1 point per kill, decays at 1 point per 2 hours active gameplay), with 10 kills potentially producing "10M+ bounty with high notoriety." HOWEVER, the source document (the wiki's own source material) states ground notoriety is GREATLY REDUCED compared to space murder by FDev's design. Anarchy settlements are an exception — zero notoriety.
- **Chinese search**: "精英危险 地面定居点 屠杀 恶名度" → No Chinese primary sources.
- **Classification**: PARTIALLY CONFIRMED (efficiency correct; notoriety needs contextual description instead of absolute "high")
- **Sources**:
  - **SWAT Portal BGS 2024 Guide**: https://swat-portal.com/forum/filebase/download/1168/ — lists settlement wiping as suppression method.
  - Source document line 1146: "FDev 的设计师们有意将在地面上屠杀 NPC 居民所带来的恶名值惩罚极大地降低了" (FDev's designers intentionally greatly reduced the notoriety penalty for killing NPCs on the ground).
  - Source document line 1148: "你需要在地面上杀非常非常多的人，才有可能勉强累积起一两点恶名度" (You need to kill a very, very large number of people on the ground to barely accumulate 1-2 points of notoriety).
  - Source document line 1148 also confirms efficiency: space murder is "快得多且影响力权重也高得多" (much faster with much higher influence weight). Ground slaughter IS medium efficiency — correct.
  - Source document line 1155: "在地面定居点绝不会有 ATR 降临" (ATR will never appear at ground settlements).
  - **Frontier Forums BGS and Odyssey**: https://forums.frontier.co.uk/threads/bgs-odissey.585774/
  - **Anarchy settlement exception**: https://steamcommunity.com/app/359320/discussions/0/3762228679801161598/ — anarchy settlements = zero notoriety.
  - **Notoriety clearing**: https://forums.frontier.co.uk/threads/convenient-way-to-get-rid-of-notoriety.637318/
- **Notes**: Reconciling the notoriety claim: the source document explicitly states ground notoriety is GREATLY REDUCED by FDev's design compared to space murder. The wiki says "高恶名度" (high notoriety) which is misleading in comparative context — ground notoriety is MUCH lower than space murder notoriety. The truth sits in the middle: ground killing does generate notoriety (1 pt/kill) so it's non-zero, but at a much slower rate than space murder. The wiki's table presents it as if ground notoriety is comparable to space murder, which contradicts the source document. Anarchy settlements generate zero notoriety — an important strategic exception not in the wiki.
- **Action**: **CORRECT.** Change "高恶名度" to a more accurate description: "低恶名度（相比太空谋杀）" or "较低恶名度，无政府定居点无恶名度." Add the anarchy settlement exception. The "中" (medium) efficiency rating is correct.

---

### Claim 12: "Diversify across buckets" as most efficient approach
**Wiki says:** "多样化组合 | 所有场景 | 最高效——同时填充4个桶" — Diversified combination = most efficient, suitable for all scenarios, fills all 4 buckets simultaneously

- **English search**: "Elite Dangerous BGS fill all buckets most efficient strategy" "Elite Dangerous BGS four bucket diversification diminishing returns" → The "Four Bucket Model" is a foundational BGS concept widely accepted by the community. Every major BGS guide emphasizes diversification.
- **Chinese search**: "精英危险 BGS 四个桶 多元化 效率最高" "精英危险 水桶模型 收益递减" → Source document provides extensive documentation and mathematical proof.
- **Classification**: CONFIRMED
- **Sources**:
  - Source document lines 817-819: "如果只集中精力去疯狂填充一个桶，那么它所带来的最终影响力效果，远远比不上同时去填满所有四个桶" (If you focus on crazily filling just one bucket, the influence result is far less than filling all four simultaneously).
  - Source document lines 822-823: "同时去填充四个不同的桶，最终能够带来远超只做单一活动的巨大影响力收益" (Filling four different buckets simultaneously brings influence gains far exceeding single-activity focus).
  - Source document lines 855-861: Provides the mathematical formulas showing each activity type has its own logarithmic curve, and these curves stack independently.
  - Source document line 851: "各条曲线效应是可以简单叠加的" (each curve's effect can be simply added together).
  - Source document lines 808-830: Full explanation of the bucket model — four main buckets (trade, exploration, combat, missions), each with independent diminishing returns curves, encouraging participation in multiple game loops.
  - Source document line 827: Practical advice: if you only have 15-20 minutes, focusing on one bucket (combat) is fine since you won't hit diminishing returns. But with several hours of playtime, diversification is dramatically more efficient.
- **Notes**: This is one of the most fundamental BGS principles and is thoroughly documented. The wiki correctly identifies diversification as the most efficient approach for boosting. The diminishing returns within each bucket (logarithmic formulas) naturally push players toward diversification. Important nuance: the exact composition of the "4 buckets" varies between sources. Some models break it down further (e.g., separating "missions" into space missions and ground missions, or adding mining as a separate bucket). The wiki uses trade/combat/exploration/missions which is the most common framing.
- **Action**: None needed for the core claim. Consider adding the diminishing returns formulas for advanced readers. Consider noting that "missions" as a bucket is broader than just mission board tasks — it also includes passenger missions and donation missions per the source document.

---

## Summary of Findings

| # | Claim | Classification | Severity |
|---|-------|---------------|----------|
| 1 | Control margin thresholds (5/10/20/30%) | PARTIALLY CONFIRMED | Low — community heuristics labeled as game mechanics |
| 2 | Boosting >60% is extremely difficult | PARTIALLY CONFIRMED | Low — true due to DR/zero-sum, not coded threshold |
| 3 | Low-influence factions gain more easily / "natural flow" | PARTIALLY CONFIRMED | Medium — misleading "natural flow" language; effect is mathematical, not a passive mechanic |
| 4 | Murder is most efficient suppression action | PARTIALLY CONFIRMED | Medium — per-action ranking correct but "most efficient" needs context; omission of War/Civil War zero-effect rule |
| 5 | Bulk stolen goods technique | CONFIRMED | Medium — technique correct but missing Anarchy exception, state restrictions, Boom amplification |
| 6 | Boost all weak factions while suppressing target | CONFIRMED | Low — strategy validated by multiple sources; add two-phase nuance |
| 7 | Exobiology zero BGS influence + fastest reputation | CONFIRMED | None — strongest confirmation in audit |
| 8 | Reputation recovery ranking (exo > bounty > explo) | CONFIRMED | Low — add controlling faction nuance for exploration data |
| 9 | Hostile recovery flow (5-10M bounty + 60-90M exobiology) | CONFIRMED | Low — thresholds are estimates; add natural 2%/day decay and IF distinction |
| 10 | Donation/passenger missions "no side effects" | **CONTRADICTED** | **HIGH — passenger missions have definitive BGS side effects; donations push Boom** |
| 11 | Ground settlement slaughter = high notoriety | PARTIALLY CONFIRMED | **HIGH — notoriety description misleading; should be "lower than space murder" not "high"** |
| 12 | Diversify across buckets most efficient | CONFIRMED | None — strongly confirmed by math and multiple guides |

## Priority Corrections Required

### CRITICAL: Claim 10 — Passenger missions have definitive BGS side effects
The wiki states donations and passenger missions have "无副作用" (no side effects). This is contradicted by multiple sources:
- Passenger missions are UNIQUE among mission types — they affect DESTINATION faction influence, not just source faction.
- Specific passenger types (prisoners, protesters, rebels, refugees) trigger Civil Unrest and Lockdown at destination.
- Donation missions push the Boom economic state (a side effect, though a positive one).
- The source document's actual wording is "最不容易产生副作用的" (LEAST likely to produce side effects) — NOT "no side effects."
- Clarify that Odyssey exobiology at Vista Genomics (NOT Mission Board donations) is the truly BGS-neutral action.
- **Action**: Revise the boosting actions table. Donations: "提升影响力，推动经济繁荣状态，无负面副作用." Passenger missions: "影响目的地派系影响力；特定乘客类型可能触发内乱/戒严."

### HIGH: Claim 11 — Notoriety description misleading
The wiki says "高恶名度" (high notoriety) for ground settlement slaughter. The source document states FDev deliberately REDUCED notoriety for ground kills. The truth: ground killing does generate notoriety (1 pt/kill) but at a MUCH lower rate than space murder. Change to "低恶名度（相比太空谋杀），无政府定居点无恶名度."
- Add anarchy settlement exception (zero notoriety).
- Add note: no ATR response at ground settlements (a key advantage).

### HIGH: Claim 4 — Missing War/Civil War zero-effect rule for murder
Murder has NO influence effect during War or Civil War states (only combat bonds work). This is a critical operational omission that could waste player effort. Add this warning to the wiki.

### MEDIUM: Claim 3 — "Natural flow" language misleading
Replace "影响力天然从高流向低" with explanation of zero-sum proportional redistribution at daily tick. There is no passive "flow" mechanic — all changes require active player input.

### MEDIUM: Claim 5 — Missing Anarchy exception and state restrictions
Add: (a) Anarchy-controlled station black markets RAISE Anarchy influence (confirmed by Frontier moderator Jane Turner), (b) black market has zero effect during War/Civil War/Bust/Lockdown, (c) effect doubled during Boom, (d) source goods from multiple systems for maximum transactions.

### MEDIUM: Claim 10 — Ambiguous wording for donations
Even if corrected, ensure the distinction between "affects BGS" (yes, they do) and "has negative side effects on other factions" (no, they don't) is crystal clear.

### LOW: Various clarifications
- Claim 1: Label thresholds as community heuristics
- Claim 4: Add Odyssey settlement murder bypass (no ATR) and assault loophole (~1/4 effect without notoriety)
- Claim 6: Add two-phase strategy and KWS synergy
- Claim 8: Note exploration data benefits controlling faction specifically
- Claim 9: Add natural ~2%/day hostile decay and Interstellar Factors distinction

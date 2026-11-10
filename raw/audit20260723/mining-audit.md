# Audit Report: mining.md
## Search date: 2026-07-20

---

## Laser Mining Claims

### Claim 1: Laser mining applicable minerals -- Platinum, Osmium, Bromellite, Samarium
- **English search**: "Elite Dangerous laser mining minerals Platinum Osmium Bromellite Samarium" -- PARTIALLY CONFIRMED (Samarium is wrong)
- **Chinese search**: "精英危险 激光采矿 矿物 铂金 锇" -- PARTIALLY CONFIRMED (Samarium not found in any mining context)
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/3372657330746067506/
  - https://elite-dangerous.fandom.com/wiki/Miner
  - https://tieba.baidu.com/p/4941231396
- **Verdict**: Platinum, Osmium, and Bromellite are all confirmed as laser-minable commodities. **Samarium (Sm) is incorrect** -- it is a Grade 4 raw engineering material obtained exclusively via SRV surface prospecting on planetary surfaces. It is not an asteroid-minable commodity. This appears to be a confusion between a commodity and an engineering material.
- **Action**: Remove Samarium from the list. Replace with Painite, which all mining guides cite alongside Platinum as a top laser-mining target. Alternatively, add a separate list for "mission-relevant byproduct minerals" and include Samarium there with a note that it is a surface-prospected engineering material, not a mined commodity.

---

### Claim 2: Laser mining required equipment -- Mining Laser, Refinery, Collector Limpets
- **English search**: "Elite Dangerous laser mining equipment Mining Laser Refinery Collector Limpets" -- CONFIRMED
- **Chinese search**: "精英危险 激光采矿 装备 采矿激光 精炼厂 收集无人机" -- CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Miner
  - https://ed.spacedock.cn/d/138/5
  - https://elite-dangerous.fandom.com/zh/wiki/%E6%8E%A1%E7%A4%A6%E5%B7%A5%E5%85%B7
- **Verdict**: All three items are the minimum essential equipment, confirmed across all English and Chinese sources. Note: all sources also strongly recommend an A-rated Prospector Limpet Controller (~3.5x yield increase), though it is not strictly "required" to perform the activity. Consider adding it as strongly recommended.
- **Action**: No correction needed, but consider adding Prospector Limpet Controller as a recommended addition.

---

### Claim 3: Best location for laser mining -- Platinum Hotspot Overlap
- **English search**: "Elite Dangerous platinum hotspot overlap best mining location" -- CONFIRMED
- **Chinese search**: "精英危险 铂金 重叠热点 最佳采矿地点" -- CONFIRMED
- **Sources**:
  - https://edmining.com/where-to-mine-in-elite-dangerous/
  - https://edtools.cc/index.php
  - https://steamcommunity.com/app/359320/discussions/0/595149850200266181/
- **Verdict**: Double-overlapping Platinum hotspots in Pristine Metallic rings are universally cited as the optimal laser mining location. Critical caveat: the ring must be **Metallic**, not Metal-Rich (Metal-Rich rings only contain core-mineable Platinum). Top confirmed locations include Omicron Capricorni B B1. This caveat should be added to the wiki page.
- **Action**: Add a note specifying that the ring must be Metallic (not Metal-Rich) for laser-minable Platinum.

---

### Claim 4: Laser mining efficiency -- ~50 million Cr/hour (Python configuration)
- **English search**: "Elite Dangerous laser mining Platinum 50 million per hour Python" -- CONFIRMED
- **Chinese search**: "精英危险 激光采矿 铂金 每小时5000万" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/595159120097890171/
  - https://wiki.biligame.com/elitedangerous
  - https://steamcommunity.com/app/359320/discussions/0/3051733836201116240/
- **Verdict**: The 50M Cr/hr figure sits in the middle of community-reported ranges (25M-60M+ Cr/hr). Example breakdown: Python with ~400t cargo, filled in ~2 hours, selling at 250k-300k Cr/ton yields ~50-60M Cr/hr effective. Chinese player sources independently confirm "50 million per hour is completely achievable." Key dependency: finding stations buying at 250k+ Cr/ton via INARA. The claim is realistic and verified.
- **Action**: No correction needed.

---

## Core Mining Claims

### Claim 5: Core mining applicable minerals -- Void Opals, LTDs (Low Temperature Diamonds), Alexandrite
- **English search**: "Elite Dangerous core mining minerals Void Opals Low Temperature Diamonds Alexandrite" -- CONFIRMED (with nuance)
- **Chinese search**: "精英危险 核心采矿 虚空蛋白石 低温钻石" -- CONFIRMED (with nuance)
- **Sources**:
  - https://gaming.stackexchange.com/questions/382843
  - https://elite-dangerous.fandom.com/zh/wiki/Low_Temperature_Diamonds
  - https://steamcommunity.com/app/359320/discussions/0/4366878568235216720/
- **Verdict**: All three minerals CAN be obtained via core mining. Void Opals and Alexandrite are core-exclusive. However, **Low Temperature Diamonds (LTDs) are NOT core-exclusive** -- they can also be laser-mined and subsurface-mined in Icy rings. Other core-exclusive minerals not listed include Serendibite, Monazite, Musgravite, Grandidierite, Rhodplumsite, and Benitoite.
- **Action**: Clarify that LTDs are core-minable but not core-exclusive. The current wording "适用矿物" (applicable minerals) is ambiguous -- consider noting which are core-exclusive vs. core-available.

---

### Claim 6: Core mining required equipment -- Pulse Wave Analyser, Seismic Charge Launcher, Abrasion Blaster
- **English search**: "Elite Dangerous core mining equipment Pulse Wave Analyser Seismic Charge Launcher Abrasion Blaster" -- CONFIRMED
- **Chinese search**: "精英危险 核心采矿 脉冲波分析仪 地震炸药" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1630790506931517793/
  - https://ed.spacedock.cn/d/134-beyond
  - https://elite-dangerous.fandom.com/zh/wiki/Pulse_Wave_Analyser
- **Verdict**: All three are the defining core mining tools. Each handles a distinct stage: (1) PWA (utility mount) scans for glowing asteroids with fissures; (2) Seismic Charge Launcher (requires Class 2 medium hardpoint) fires explosive charges into fissures to crack the asteroid; (3) Abrasion Blaster (small hardpoint, no ammo) blasts surface deposits off shattered fragments. The Seismic Charge Launcher's Class 2 requirement means the Sidewinder and Type-6 cannot perform core mining.
- **Action**: No correction needed.

---

### Claim 7: Best ship for core mining -- Python (nimble enough to navigate between shattered asteroid fragments)
- **English search**: "Elite Dangerous best ship for core mining Python" -- CONFIRMED
- **Chinese search**: "精英危险 核心采矿 最佳飞船 Python" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4363502774085118927/
  - https://www.elitedangerous.com/store/product/FORC_FDEV_V_PYTHON_BUNDLE_002
  - https://steamcommunity.com/app/359320/discussions/0/2653115517062052397/
- **Verdict**: Python is universally ranked as a top-tier core mining ship. Strengths: ~170-200t cargo with full mining fit, medium pad access, excellent module slots, adequate maneuverability for navigating shattered fragments. Frontier sells an official "Python Core Mining Jumpstart" pre-built ship. The Krait Mk2 is cited as an equal alternative (faster/more agile, slightly less cargo). Python's unique advantage is dual-role capability: excellent for both core and laser mining in one hull.
- **Action**: No correction needed.

---

## Torval Modified Mining Laser Claims

### Claim 8: Torval Modified Mining Laser is a powerful mining laser usable without engineering
- **English search**: "Elite Dangerous Torval Modified Mining Laser no engineering required" -- CONFIRMED
- **Chinese search**: "精英危险 托瓦尔改造采矿激光 无需工程" -- UNVERIFIABLE (Chinese wiki only covers the older Mining Lance, not the Modified Mining Laser)
- **Sources**:
  - https://forums.frontier.co.uk/threads/mining-lance-zemina-torval.645347/
  - https://steamcommunity.com/app/359320/discussions/0/3482997257351461368/
  - https://elite-dangerous.fandom.com/zh/wiki/Mining_Lance
- **Verdict**: CONFIRMED. The Modified Mining Laser is a pre-engineered Class 1 Mining Laser with Long Range, reduced Distributor Draw, and the Incendiary Rounds experimental effect permanently baked in. The player does not need to unlock any engineers, perform any engineering rolls, or spend engineering materials beyond the tech-broker purchase cost. Engineers cannot re-apply or modify these pre-applied effects.
- **Action**: No correction needed. (Note: This is distinct from the older "Mining Lance" PowerPlay item from Zemina Torval.)

---

### Claim 9: Torval Modified Mining Laser has lower energy consumption and longer range
- **English search**: "Elite Dangerous Torval Modified Mining Laser stats power consumption range" -- CONFIRMED
- **Chinese search**: "精英危险 托瓦尔采矿激光 能耗 射程" -- UNVERIFIABLE (Chinese results describe the Mining Lance, not the Modified Mining Laser, with different stats)
- **Sources**:
  - https://forums.frontier.co.uk/threads/whats-your-favorite-laser-mining-ship.637430/
  - https://elite-dangerous.fandom.com/wiki/Mining_Laser
- **Verdict**: CONFIRMED. Compared to a standard 1D Mining Laser, the Modified Mining Laser has: Power Draw -50% (0.25 MW vs 0.50 MW), Distributor Draw -50% (0.75 MW vs 1.50 MW), Thermal Load -49% (1.0 vs 2.0), Max Range +400% (2,500m vs 500m), Damage Falloff +733% (2,500m vs ~300m). Minor tradeoffs: DPS -5% (1.9 vs 2.0), Integrity -50% (20 vs 40). The claim is accurate; the tradeoffs are minor and do not contradict the statement.
- **Action**: No correction needed. Consider noting the slight DPS and integrity tradeoffs for completeness.

---

### Claim 10: Unlock method -- Allied with Torval Mining Ltd faction in EGM 559 system --> obtain LTT 198 permit --> collect materials --> exchange at Zetian's Recall megaship Human Tech Broker
- **English search**: "Elite Dangerous Torval Mining Laser unlock EGM 559 Torval Mining Ltd LTT 198 permit Zetian's Recall" -- CONFIRMED BUT INCOMPLETE
- **Chinese search**: "精英危险 托瓦尔采矿激光 EGM 559 LTT 198 Zetian's Recall" -- CONFIRMED BUT INCOMPLETE
- **Supplementary search**: "Elite Dangerous Torval Mining Laser unlock how to get 2024 2025" -- CONFIRMED multiple locations
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Torval_Mining_Ltd
  - https://forums.frontier.co.uk/threads/torval-mining-ltd-requests-resources-trade.591817/
  - https://inara.cz/elite/cmdr-logbook/119186/
- **Verdict**: The described unlock path is ONE valid method, but the claim has three critical omissions:
  1. **Three alternative non-permit locations exist**: Pride of Bitterwood (EGM 559 -- same system, no permit needed), Champion of Commerce (Laguz), and The House Ascendant (21 Eridani). The LTT 198 permit grind is the hardest route.
  2. **Per-unit cost**: Each material submission yields ONE module. Materials per module: 20 Arsenic, 24 Rhenium, 28 Phosphorus, 16 Osmium.
  3. **Historical context**: The laser was originally a 2021 Community Goal reward; made permanently available at Tech Brokers after CG Tier 3 completion.
- **Action**: Revise to: "Obtainable at Human Tech Brokers on any Torval Mining megaship. Three locations require NO permit: Pride of Bitterwood (EGM 559), Champion of Commerce (Laguz), and The House Ascendant (21 Eridani). Zetian's Recall (LTT 198) requires the LTT 198 permit (earned by reaching Allied with Torval Mining Ltd in EGM 559). Each unlock costs 20 Arsenic, 24 Rhenium, 28 Phosphorus, 16 Osmium and grants one module."

---

## Ship Recommendation Claims

### Claim 11: Python -- all-round miner / core mining, flexible, medium pad
- **English search**: "Elite Dangerous Python mining ship all-round core mining medium landing pad" -- CONFIRMED
- **Chinese search**: "精英危险 Python 采矿船 全能 中型停机坪" -- CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/f/p/4400000000000110095/r/4400000000000277980
  - https://steamcommunity.com/app/359320/discussions/0/595152944226137893/
  - https://www.elitedangerous.com/store/product/python-core-mining-jumpstart
- **Verdict**: Fully CONFIRMED. The Python is widely recognized as the definitive all-round medium-pad miner, excelling at both laser and core mining. The official Frontier store sells a "Python Core Mining Jumpstart" pre-built ship. Common mining progression: AspX --> Python --> Anaconda --> Cutter. The Python MkII is a combat variant NOT suitable for mining -- this is worth noting to avoid confusion.
- **Action**: No correction needed.

---

### Claim 12: Type 8 -- laser miner, can equip Torval mining laser
- **English search**: "Elite Dangerous Type 8 mining Torval mining laser" -- CONFIRMED (with significant caveats)
- **Chinese search**: "精英危险 Type 8 采矿 托瓦尔采矿激光" -- CONFIRMED (with significant caveats)
- **Sources**:
  - https://forums.frontier.co.uk/threads/type-8-worse-for-mining-than-the-python.627523/page-8
  - https://steamcommunity.com/app/359320/discussions/0/603044859897522619/
  - https://inara.cz/elite/cmdr-logbook/119186/
- **Verdict**: Technically true but **MISLEADING**. The Type 8 CAN equip Torval Modified Mining Lasers and CAN perform laser mining, but its Size 4 Power Distributor is a critical bottleneck. Community consensus: the Type 8 "cannot sustain mining lasers" without a weapons-engineered distributor AND Torval mining lasers. The Type 8's natural role is **core mining, cargo, and salvage** -- not laser mining. Describing it simply as a "laser miner" without caveats may lead players to an underperforming purchase.
- **Action**: Reclassify the Type 8 as a **core miner** (its primary strength) with a note: "Can perform laser mining only with Torval Modified Mining Lasers and heavy distributor engineering." Alternatively, add a separate table row for core-focused ships and laser-focused ships.

---

### Claim 13: Cutter -- large capacity laser miner, fastest bulk laser mining ship
- **English search**: "Elite Dangerous Cutter mining best bulk laser mining fastest" -- CONFIRMED
- **Chinese search**: "精英危险 帝国切割机 采矿 最快 大宗激光采矿" -- CONFIRMED
- **Sources**:
  - https://forums.frontier.co.uk/threads/whats-your-favorite-laser-mining-ship.637430/page-3
  - https://probablyretep.com/mining/#content
  - https://steamcommunity.com/app/359320/discussions/0/595159120097890171/
- **Verdict**: Fully CONFIRMED. The Imperial Cutter is consistently described as "the single best laser mining ship in the game" and "the king of laser mining." It is the only ship capable of running 4x Class 2 mining lasers, 12-13+ active collector limpets, and 512-586 tons of cargo simultaneously. Expected performance: ~512 tons in 70-90 minutes, earning 50-60 million Cr/hr on Platinum.
- **Action**: No correction needed.

---

### Claim 14: Anaconda -- hazardous RES miner, armed mining
- **English search**: "Elite Dangerous Anaconda hazardous RES mining armed" -- CONFIRMED
- **Chinese search**: "精英危险 巨蟒 危险资源点 武装采矿" -- UNVERIFIABLE (no results in Chinese)
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1620599015882268158/
  - https://forums.frontier.co.uk/threads/hazardous-res-sites-are-not-hazardous-enough-risk-and-reward.448031/
  - https://www.elitepve.com/viewtopic.php?p=47241
- **Verdict**: CONFIRMED by English-language sources. The Anaconda is viable as an armed miner in Hazardous RES sites. It has enough hardpoints to split between mining lasers (small/medium) and combat weapons (large/huge). Key recommendations: bi-weave shields, Ship-Launched Fighter for distraction, point defense against hatch breakers. The Chinese query returned no results, but this is a coverage gap, not a contradiction.
- **Action**: No correction needed.

---

### Claim 15: Type 10 -- heavy defense miner, can survive in hazardous RES
- **English search**: "Elite Dangerous Type 10 Defender mining hazardous RES survival" -- CONFIRMED
- **Chinese search**: "精英危险 Type 10 采矿 危险资源点 防御" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/2990917484129736913/
  - https://steamcommunity.com/app/359320/discussions/0/4747332851294474942/
  - https://tieba.baidu.com/p/9911293316
- **Verdict**: Fully CONFIRMED by both English and Chinese sources. The Type 10 Defender is explicitly recommended for Haz RES mining as a "turret boat." 9 hardpoints allow full turret loadouts that auto-engage while mining; SLF provides distraction; bi-weave shields with hull/module reinforcements provide tanking. Chinese sources describe it as "RES采矿的最优解之一" (one of the optimal solutions for RES mining). Important caveat: engineering is critical -- without it, the T10 is described as "garbage" for serious combat.
- **Action**: No correction needed, but consider adding a note that heavy engineering is required for Haz RES survival in the Type 10.

---

## RES Types Table Claims

### Claim 16: Low RES -- low pirates, normal yield, security present
- **English search**: "Elite Dangerous Low RES pirates security normal yield" -- PARTIALLY CONFIRMED (wording issue)
- **Chinese search**: "精英危险 低风险资源点 海盗 安保 产出" -- PARTIALLY CONFIRMED (wording issue)
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Resource_Extraction_Site
  - https://steamcommunity.com/app/359320/discussions/0/1696043179706428634/
- **Verdict**: The pirate count and security presence are correct. However, **"normal yield" is misleading**. Low RES sites have a ~25% fragment bonus over baseline mining (which is 0% -- mining outside any RES). The true baseline ("normal yield") occurs when mining outside any RES, not in a Low RES. A more accurate description would be "slightly increased yield" or "low yield bonus."
- **Action**: Change "正常" (normal yield) to reflect that Low RES yields are actually above baseline. Use a relative scale (e.g., "+25% fragments") or qualitative terms like "slightly increased."

---

### Claim 17: Medium RES -- medium pirates, slightly higher yield, security present
- **English search**: "Elite Dangerous Medium RES pirates yield security" -- CONFIRMED (naming issue)
- **Chinese search**: "精英危险 中风险资源点 产出 安保" -- CONFIRMED (naming issue)
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Resource_Extraction_Site
- **Verdict**: The description is factually accurate. However, the official in-game name is **"RES"** or **"Normal RES"** (sometimes "Standard RES"), NOT "Medium RES." The wiki page uses "中风险RES" which translates to "Medium Risk RES" -- this is a translated term that does not match the official English naming convention. This is a naming issue, not a factual error about mechanics.
- **Action**: Consider renaming to match official terminology. Use "RES (普通资源点)" or "标准RES" with a note that the English term is simply "RES" or "Normal RES."

---

### Claim 18: High RES -- high pirates, high yield, security present
- **English search**: "Elite Dangerous High RES pirates high yield security" -- CONFIRMED
- **Chinese search**: "精英危险 高风险资源点 海盗 产出" -- CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Resource_Extraction_Site
  - https://steamcommunity.com/app/359320/discussions/0/1696043179706428634/
- **Verdict**: CONFIRMED. High RES has a substantial fragment bonus (reported at ~75% above baseline) with a corresponding increase in pirate spawns. System security is present. The claim is accurate.
- **Action**: No correction needed.

---

### Claim 19: Haz RES -- very high pirates, very high yield, NO security
- **English search**: "Elite Dangerous Hazardous RES no security very high yield" -- CONFIRMED
- **Chinese search**: "精英危险 危险级资源点 无安保" -- CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Resource_Extraction_Site
  - https://steamcommunity.com/app/359320/discussions/0/1696043179706428634/
- **Verdict**: CONFIRMED. Hazardous RES has the highest fragment bonus among all RES types (~100% above baseline) with the highest pirate spawns and no system security response. The claim is accurate.
- **Action**: No correction needed.

---

### Claim 20: Hotspot Overlap -- variable pirates, HIGHEST yield, variable security
- **English search**: "Elite Dangerous hotspot overlap mining yield vs RES comparison" -- OUTDATED
- **Chinese search**: "精英危险 热点重叠 采矿 产量 最高" -- PARTIALLY CONFIRMED (with caveats)
- **Sources**:
  - https://edmining.com/where-to-mine-in-elite-dangerous/
  - https://forums.frontier.co.uk/threads/overlapping-hotspots-nerfed.548826/
  - https://steamcommunity.com/app/359320/discussions/0/1696043179706428634/
- **Verdict**: **OUTDATED.** Hotspot overlaps were significantly nerfed around 2020. The current maximum fragment yield comes from mining in a **Haz RES that falls inside a hotspot**, not from hotspot overlaps alone. A Haz RES inside a hotspot produces the highest fragment count in the game. A hotspot overlap (without a RES) provides a yield bonus but is no longer "最高" (highest). The claim is inaccurate for the current game state (2024-2026).
- **Action**: Revise to: "Haz RES within a hotspot = highest yield. Hotspot overlaps (without RES) provide a significant boost but are no longer the maximum. The true peak yield requires a Haz RES located inside a hotspot."

---

## Mining and BGS Claims

### Claim 21: Selling mined minerals belongs to Trade bucket --> raises controlling faction influence
- **English search**: "Elite Dangerous BGS trade bucket mining selling minerals influence" -- CONTRADICTED
- **Chinese search**: "精英危险 BGS 贸易桶 采矿 出售 影响力" -- PARTIALLY SUPPORTED (inaccurate community info)
- **Sources**:
  - https://sinc.science/bgsguide.pdf (2025 BGS Guide v3.0)
  - https://forums.frontier.co.uk/threads/bgs-trading-smuggling-decorrelate-system-source-and-goods-when-registering-a-bgs-transaction.476108/
  - https://forums.mudspike.com/t/elite-dangerous-2024/16001/690
- **Verdict**: **CONTRADICTED.** The 2025 BGS Guide v3.0 explicitly states: "sales of mined commodities do not affect trade influence or the economy slider through sales or smuggling, unless you use mined goods as a mission commodity." Selling mined minerals on the commodity market generates credits but does NOT register as a Trade bucket BGS transaction. The only way mining benefits BGS influence is indirectly -- by fulfilling mining missions (which count as the Mission bucket, not Trade bucket). This is a significant factual error.
- **Action**: Replace with: "Selling mined minerals on the commodity market does NOT raise controlling faction influence via the Trade bucket. To leverage mining for BGS, store mission-required minerals (Osmium, Bromellite) on a fleet carrier and turn them in via mining/source-and-return missions, which count toward the Mission bucket."

---

### Claim 22: Team mining missions (50M Cr) are extremely efficient for influence + credits
- **English search**: "Elite Dangerous wing mining missions 50 million influence BGS" -- CONFIRMED
- **Chinese search**: "精英危险 团队采矿任务 5000万 影响力" -- UNVERIFIABLE (no relevant Chinese results)
- **Sources**:
  - https://pilotstradenetwork.com/guides/wing-mining-missions/
  - https://steamcommunity.com/app/359320/discussions/0/4811511685071117343/
  - https://forums.frontier.co.uk/threads/what-is-your-experience-with-wing-mining-missions.646512/
- **Verdict**: CONFIRMED. Wing Mining Missions (WMMs) pay up to 50M Cr each and can be stacked to 20 missions. Commanders can choose INF+++++ influence rewards instead of credits. In a full wing of 4, the influence impact multiplies across ~80 turn-ins. Most WMMs do not actually require mining -- requested commodities (Bertrandite, Indite, Gold, Silver, Gallite) can be purchased. Only Bromellite missions require actual mining. The Pilots Trade Network (PTN) maintains fleet carriers specifically to support this.
- **Action**: No correction needed. Consider adding that most WMM commodities can be purchased rather than mined, and full Allied reputation is required for 50M Cr payouts.

---

### Claim 23: In expansion state systems, team mining missions refresh at high frequency
- **English search**: "Elite Dangerous expansion state wing mining missions refresh rate" -- PARTIALLY CONFIRMED
- **Chinese search**: "精英危险 扩张状态 团队采矿任务 刷新" -- UNVERIFIABLE (insufficient Chinese results)
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4351116536709419605/
  - https://www.dpss.space/bgs
  - https://pilotstradenetwork.com/guides/wing-mining-missions/
- **Verdict**: **PARTIALLY CONFIRMED (needs qualification).** Expansion state is the key enabler for Wing Mining Missions to appear -- factions in Expansion with Industrial/Agricultural economies and large landing pads are where 50M Cr WMMs spawn. However, the claim that they refresh at "high frequency" is misleading. The mission board refresh cycle (~10 minutes at :00, :10, :20, etc.) is **standard for all mission types**, not uniquely fast for expansion systems. Expansion makes WMMs available in the mission pool; it does not accelerate the refresh interval. The Investment state (which can follow Expansion) also spawns these missions.
- **Action**: Revise to: "In Expansion (or Investment) state systems with Industrial/Agricultural economies, Wing Mining Missions spawn reliably on the mission board, which refreshes on the universal ~10-minute cycle. Full Allied reputation is required for maximum 50M Cr payouts."

---

### Claim 24: Platinum mining + selling combined with Boom state doubles the effect (效果翻倍)
- **English search**: "Elite Dangerous platinum mining Boom state double effect influence" -- CONTRADICTED
- **Chinese search**: "精英危险 铂金采矿 经济繁荣 效果翻倍 BGS" -- CONTRADICTED
- **Sources**:
  - https://sinc.science/bgsguide.pdf (2025 BGS Guide v3.0 -- no mention of Boom 2x multiplier)
  - https://forums.frontier.co.uk/threads/your-questions-needed-join-the-elite-tutorial-livestream-everything-you-need-to-know-about-the-background-sim.242830/page-4 (question asked, never answered by Frontier)
- **Verdict**: **CONTRADICTED on two independent grounds.** (a) Mining sales do not count for Trade bucket BGS influence at all (see Claim 21). Even if Boom state provided a multiplier, it would apply to zero base effect. (b) The existence of a Boom-state "2x trade multiplier" is itself unverified community folklore. The 2025 BGS Guide does not list any Boom-state trade multiplier. A player explicitly asked Frontier about this in a livestream Q&A but no answer was ever documented. This claim is a compound error.
- **Action**: **Replace entirely.** The accurate statement would be: "Turning in mining missions (Mission bucket) during Boom state may benefit from improved mission availability. Boom state's primary BGS benefit is maximizing three-green-bar demand for conventional trade commodities. Mining commodity sales do not affect BGS Trade bucket influence regardless of system state."

---

### Claim 25: Storing Osmium/Bromellite mission minerals on carrier for later mission turn-in
- **English search**: "Elite Dangerous storing Osmium Bromellite fleet carrier mining missions" -- CONFIRMED
- **Chinese search**: "精英危险 航母储存 锇 溴榄石 任务矿物" -- UNVERIFIABLE (no results)
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4811511685071117343
  - https://edmining.com/page/2/
  - https://sinc.science/bgsguide.pdf (2025 BGS Guide)
- **Verdict**: CONFIRMED. This is a well-documented BGS strategy. Osmium is acquired passively while laser-mining Platinum in metallic rings; Bromellite from icy rings with Bromellite hotspots. These minerals cannot be purchased from stations, so stockpiling them on a fleet carrier allows instant mission completion when mining missions appear. Fleet carriers act as mobile storage depots, decoupling mining activity from mission board RNG.
- **Action**: No correction needed.

---

## Mining for Colonization Claims

### Claim 26: Refinery system mining output (Steel, Titanium, Aluminum) greatly aids colonization construction
- **English search**: "Elite Dangerous colonization refinery system Steel Titanium Aluminum construction materials" -- CONFIRMED
- **Chinese search**: "精英危险 殖民 精炼厂 钢 钛 铝 建材" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/595158831570449465/
  - https://inara.cz/elite/station-depot/668751/
  - https://tieba.baidu.com/p/9592692203
  - https://forums.frontier.co.uk/threads/constructing-a-specific-economy.637363/page-14#post-10705057
- **Verdict**: CONFIRMED. Steel, Titanium, and Aluminum are the bulk construction commodities for colonization. INARA data shows single station builds requiring Steel (~19,436t), Aluminum (~12,555t), and Titanium (~11,660t). Refinery-economy stations are the primary producers. Note: production is "void production" -- output depends entirely on economy type, not on actual mining activity in the system.
- **Action**: No correction needed.

---

### Claim 27: Build refinery systems FIRST when constructing new batch of systems
- **English search**: "Elite Dangerous colonization build refinery first priority strategy" -- CONFIRMED
- **Chinese search**: "精英危险 殖民建设 优先精炼厂 策略" -- CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/595158831570449465/
  - https://steamcommunity.com/app/359320/discussions/0/595142432657529607/
  - https://forums.frontier.co.uk/threads/elite-dangerous-colonisation-facilities-markets.635519/page-18#post-10609640
  - https://tieba.baidu.com/p/9592692203
- **Verdict**: CONFIRMED as an optimal community-developed strategy. Both English and Chinese community guides agree that building a Refinery economy first is the most efficient way to jump-start colonization because refinery commodities (Steel, Titanium, CMM Composite, Aluminum) make up ~90%+ of all construction tonnage. The recommended sequence: find a Rocky Body planet --> place 2+ Refinery Hubs --> build a Tier 1 Planetary Outpost on the same body --> later add an orbital station. Note: this is a player-developed optimal strategy, not an official Frontier directive. Some players successfully use alternative approaches.
- **Action**: No correction needed. Consider adding a note that this is a community-developed optimal strategy, not a game requirement.

---

### Claim 28: Local refineries greatly reduce construction material transport distance
- **English search**: "Elite Dangerous colonization local refinery reduce transport distance materials" -- CONFIRMED
- **Chinese search**: "精英危险 本地精炼厂 减少运输距离 殖民建材" -- PARTIALLY SUPPORTED (no direct Chinese match, but broader guides support the concept)
- **Sources**:
  - https://forums.frontier.co.uk/threads/elite-dangerous-colonisation-building-materials-transport-help.634727/page-2
  - https://steamcommunity.com/app/359320/discussions/0/595142571487942782/
  - https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/page-134#post-10567161
  - https://tieba.baidu.com/p/9592692203
- **Verdict**: CONFIRMED. Community sources directly state that local refineries slash hauling distances -- instead of repeated trips to NPC refineries potentially 100+ LY away, materials become available within 1 jump. One player calculated that refinery commodities make up ~93% of a Tier 1 Outpost build (~17,264 out of ~18,473 total tons). Producing them locally eliminates the bulk of long-distance hauling. Nuance: local production starts small and scales with system development; it supplements rather than fully replaces external sourcing initially.
- **Action**: No correction needed.

---

## Summary of All Issues Found

| # | Claim | Verdict | Severity |
|---|-------|---------|----------|
| 1 | Samarium as laser-minable mineral | **ERROR** (engineering material, not commodity) | HIGH |
| 2 | Laser equipment list | CORRECT | -- |
| 3 | Platinum Hotspot Overlap best location | CORRECT (needs Metallic ring caveat) | LOW |
| 4 | ~50M Cr/hr Python efficiency | CORRECT | -- |
| 5 | Core minerals: VO, LTD, Alexandrite | CORRECT (LTDs not core-exclusive) | LOW |
| 6 | Core equipment: PWA, Seismic, Abrasion | CORRECT | -- |
| 7 | Python best core mining ship | CORRECT | -- |
| 8 | Torval laser: no engineering needed | CORRECT | -- |
| 9 | Torval laser: lower energy, longer range | CORRECT (incomplete: minor tradeoffs omitted) | LOW |
| 10 | Torval unlock via EGM 559/LTT 198 only | **INCOMPLETE** (3 non-permit locations omitted) | MEDIUM |
| 11 | Python: all-round, medium pad | CORRECT | -- |
| 12 | Type 8 as laser miner | **MISLEADING** (primarily core miner; laser needs Torval + engineering) | MEDIUM |
| 13 | Cutter: fastest bulk laser miner | CORRECT | -- |
| 14 | Anaconda: HazRES armed miner | CORRECT | -- |
| 15 | Type 10: HazRES heavy defense miner | CORRECT | -- |
| 16 | Low RES: "normal yield" | **MISLEADING** (25% bonus, baseline is outside RES) | LOW |
| 17 | "Medium RES" naming | **WRONG NAME** (official: RES / Normal RES) | LOW |
| 18 | High RES: high yield, security | CORRECT | -- |
| 19 | Haz RES: very high yield, NO security | CORRECT | -- |
| 20 | Hotspot Overlap: HIGHEST yield | **OUTDATED** (nerfed ~2020; Haz RES in hotspot is max) | MEDIUM |
| 21 | Mining sales -> Trade bucket -> influence | **CONTRADICTED** (mined goods excluded from BGS trade) | HIGH |
| 22 | WMMs 50M Cr efficient for influence+credits | CORRECT | -- |
| 23 | Expansion = high WMM refresh frequency | **PARTIALLY CORRECT** (enables WMMs but refresh is standard ~10 min) | LOW |
| 24 | Platinum + Boom = doubled effect | **CONTRADICTED** (mining excluded + Boom 2x unverified) | HIGH |
| 25 | Carrier storage for Osmium/Bromellite missions | CORRECT | -- |
| 26 | Refinery metals aid colonization | CORRECT | -- |
| 27 | Build refinery first in new systems | CORRECT (community strategy) | -- |
| 28 | Local refineries reduce transport distance | CORRECT | -- |

**8 of 28 claims have issues**: 3 HIGH severity (Claims 1, 21, 24), 3 MEDIUM severity (Claims 10, 12, 20), and 3 LOW severity (Claims 5, 16, 17, 23). Claims 21 and 24 are the most critical findings, as they propagate a fundamental misunderstanding of how mining interacts with the BGS Trade bucket.

---

## Priority Actions

1. **HIGH**: Fix Claim 1 -- Remove Samarium (it is an SRV-prospected engineering material, not a laser-minable commodity). Replace with Painite.
2. **HIGH**: Fix Claim 21 -- Rewrite to state that selling mined commodities does NOT count for BGS Trade bucket influence. Only missions do.
3. **HIGH**: Fix Claim 24 -- Remove the "Boom state doubles effect" claim entirely. It is unverified and based on a false premise (mining sales already excluded from Trade bucket).
4. **MEDIUM**: Fix Claim 10 -- Add all four Torval megaship locations and note that 3 require no permit.
5. **MEDIUM**: Fix Claim 12 -- Reclassify Type 8 as a core miner with a caveat about laser mining viability.
6. **MEDIUM**: Fix Claim 20 -- Update to reflect that Haz RES inside a hotspot is the true max yield, not hotspot overlaps.
7. **LOW**: Fix Claim 5 -- Note that LTDs are not core-exclusive.
8. **LOW**: Fix Claim 16 -- Clarify that Low RES has a fragment bonus, not "normal yield."
9. **LOW**: Fix Claim 17 -- Rename to match official terminology (RES / Normal RES).
10. **LOW**: Fix Claim 23 -- Clarify that mission refresh interval is standard (~10 min) for all mission types.

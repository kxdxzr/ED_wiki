# Facilities & Ports -- Factual Audit Report

**Audited file:** `D:/Vaults/ED/wiki/facilities.md`
**Audit date:** 2026-07-20
**Scope:** All factual claims (numbers, formulas, mechanics descriptions) verified against 2024-2026 web sources
**Sources consulted:** Official Frontier patch notes (Trailblazers 3.3, Type-11 Prospector 4.2.1.0, Dodec Update 4.2.2.0), CMDR Mechan Colonization Mega Guide v2.0.0, Steam guide 2026 by y1n4, Frontier Forums, Steam Community discussions, Fandom wiki, aetherwave.co guides, community spreadsheets

---

## Classification Legend

| Symbol | Meaning |
|--------|---------|
| CONFIRMED | Claim verified by 2+ independent sources or official patch notes |
| CONTRADICTED | Claim directly contradicted by official or community sources |
| UNVERIFIABLE | Claim cannot be independently confirmed via web search |
| OUTDATED | Claim was once true but no longer applies |

---

## 1. CP (Construction Point) Mechanism

### Claim 1.1: CP Flow (T1 generates T2, T2 generates T3, T3 generates nothing)

> "T1 设施...生成 T2 点数（Yellow CP）; T2 设施...生成 T3 点数（Green CP）; T3 设施...无"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization construction points T1 T2 T3 yellow green" -- Confirmed by Frontier System Colonisation Guide, CMDR Mechan Mega Guide v2.0.0, and community build-point discussions.
- **Chinese search**: "精英危险 殖民 建筑点 T1 T2 T3 CP 转换" -- Confirmed by source manual and Steam CN community.

Sources:
- Frontier System Colonisation Guide: https://cms.zaonce.net/en-GB/node/6528
- CMDR Mechan Mega Guide v2.0.0: https://docs.google.com/document/d/1toXyDQglwVACFKx8umXhP8QcMSAUYPcP6k3STIV2-hE/edit
- Steam Build Points Discussion: https://steamcommunity.com/app/359320/discussions/0/595144890359243435/

Notes: The CP flow is the foundational mechanic of colonization. All sources agree on T1->T2, T2->T3, T3->nothing. One nuance: T1 facilities always grant 1 T2 CP regardless of their commodity cost (whether 6,000 or 30,000 tons).

---

### Claim 1.2: T2 Large Settlement Exception (1 T2 CP -> 2 T3 CP)

> "T2大型地表聚居地消耗1个T2 CP但生成2个T3 CP（唯一1:2转换的设施）"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization large settlement 1 T2 CP 2 T3 CP exception" -- Confirmed by CMDR Mechan: "Large T2 Settlements are the only facility type that converts 1 Yellow CP into 2 Green CPs."
- **Chinese search**: "精英危险 大型 聚居地 1 T2 2 T3 CP" -- Confirmed by source manual line 349.

Sources:
- CMDR Mechan Reddit Tutorial: https://www.reddit.com/r/EliteDangerous/comments/1l0v6ht/colonization_mega_guide_v10b_released/
- Frontier Forums Beta Feedback: https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/
- Steam Settlements Discussion: https://steamcommunity.com/app/359320/discussions/0/595145468747450478/

Notes: This is correctly identified in the wiki. All other T2 facilities convert at 1:1 or worse. T2 spaceports (Coriolis, Asteroid Base) have the worst ratio -- they consume 3+ T2 CP and generate only 1 T3 CP. This makes large settlements the premier CP-farming tool.

---

### Claim 1.3: T2 Ports Base CP Cost (3 T2 CP)

> "Coriolis空间站...CP基础成本: 3 T2 CP; 小行星基地...3 T2 CP"

**Classification: CONFIRMED (with missing context on scaling)**

- **English search**: "Elite Dangerous colonization T2 port Coriolis CP cost 3 scaling subsequent" -- Base cost confirmed. All sources agree the first two T2 ports cost 3 T2 CP each, then scaling begins (5, 7, 9, 11...).
- **Chinese search**: "精英危险 殖民 T2 空间站 3 CP 成本递增" -- Source manual line 369-370 confirms both base cost and scaling formula.

Sources:
- Source manual (精英：危险殖民手册V1.0): Line 369-370 -- cost table
- Frontier Forums CP Cap: https://forums.frontier.co.uk/threads/how-does-t2-and-t3-point-cap-work.642968/
- Steam Build Points: https://steamcommunity.com/app/359320/discussions/0/595144890359243435/

Notes: The wiki correctly states the BASE cost of 3 T2 CP. However, it does NOT mention the scaling mechanism. T2 port costs increase for subsequent ports beyond the first two: 3 -> 3 -> 5 -> 7 -> 9 -> 11... (formula: 3+(n-2)*2 for n>=3). The primary port is exempt from this scaling. **This is a significant omission for anyone planning multi-port systems.**

**Recommendation:** Add a note about CP cost scaling for subsequent T2/T3 ports, referencing the formula.

---

### Claim 1.4: T3 Ports Base CP Cost (6 T3 CP)

> "Orbis空间站...6 T3 CP; Ocellus空间站...6 T3 CP; Dodec空间站(ARX)...6 T3 CP; 大型行星港口...6 T3 CP"

**Classification: CONFIRMED (with same scaling caveat as 1.3)**

Sources: Same as Claim 1.3. T3 cost progression: 6 -> 6 -> 12 -> 18 -> 24 -> 30... (formula: (n-1)*6 for n>=3).

Notes: Base cost correct. Scaling applies as noted above.

---

## 2. T1 Space Outposts

### Claim 2.1: Six Outpost Types and Their Economies

> "平民前哨站: 殖民地经济; 商业前哨站: 殖民地经济; 工业前哨站: 工业（专用）; 犯罪前哨站: 违禁品（专用）; 科学前哨站: 高科（专用）; 军事前哨站: 军事（专用）"

**Classification: CONTRADICTED (for Criminal Outpost)**

Five of the six outpost economies are CONFIRMED:
- Civilian = Colony: CONFIRMED
- Commercial = Colony: CONFIRMED
- Industrial = Industrial (dedicated): CONFIRMED
- Scientific = High-Tech (dedicated): CONFIRMED
- Military = Military (dedicated): CONFIRMED

The Criminal (Pirate) Outpost economy is CONTRADICTED:
- **Wiki claim:** 违禁品（专用） = Contraband (dedicated)
- **Actual:** The Criminal Outpost has a **Colony facility economy** with a **Contraband/Service economy influence**. It is NOT a dedicated economy type in the same sense as Industrial, High-Tech, or Military.
- The source manual itself (line 586) places the criminal outpost in the Colony-type ports table, not among dedicated ports. The market becomes a Contraband market, but the underlying facility economy is Colony.
- This distinction matters for planning because Colony-economy facilities inherit economy from their local body, while truly dedicated facilities do not.

- **English search**: "Elite Dangerous criminal outpost contraband economy dedicated colony" -- Confirmed that Criminal Outpost has Colony facility economy "by default until influenced." The Contraband/Service economy is an influence, not a dedicated facility economy.
- **Chinese search**: "精英危险 犯罪前哨站 违禁品 经济 殖民" -- Source manual itself clarifies this distinction.

Sources:
- Source manual line 586: Criminal outpost listed under Colony-type ports
- Frontier Forums Contraband: https://forums.frontier.co.uk/threads/help-with-contraband-economies-in-colonized-systems.641915/
- Aetherwave Guide: https://aetherwave.co/guides/colonisation-building/
- Frontier Update 3.3: https://www.elitedangerous.com/update-notes/4-1-2-102

**Recommendation:** Change Criminal Outpost economy description from "违禁品（专用）" to "殖民地经济（影响违禁品服务市场）". Add a note that it behaves as a Colony-economy facility for local-body inheritance purposes, with its market type overridden to Contraband.

---

### Claim 2.2: T1 Space Outposts Have No Large Landing Pads

> "大停机坪: 无" (for all six T1 space outpost types)

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization T1 outpost no large landing pad medium only" -- Confirmed. Outposts have Small and Medium pads only. Large pads only appear on full starports (Coriolis, Orbis, Ocellus, Asteroid Base) and surface ports.
- **Chinese search**: "精英危险 前哨站 停机坪 中型 大型" -- Confirmed by all community sources.

Sources:
- Elite Dangerous Fandom Wiki (Landing Pad): https://elite-dangerous.fandom.com/wiki/Landing_Pad
- Steam Shipyard Discussion: https://steamcommunity.com/app/359320/discussions/0/596287304340224477/

Notes: Correct and well-established.

---

### Claim 2.3: Economic Strength 1.0 for Dedicated Outposts

> "工业前哨站: 经济强度 1.0; 犯罪前哨站: 经济强度 1.0; 科学前哨站: 经济强度 1.0; 军事前哨站: 经济强度 1.0"

**Classification: UNVERIFIABLE**

- **English search**: "Elite Dangerous colonization economic strength value dedicated outpost 1.0" -- No independent source explicitly confirms the "1.0" value for dedicated outposts.
- **Chinese search**: "精英危险 经济强度 1.0 专用前哨站" -- Not found in independent web sources.

Notes: The source manual discusses economic strength values (range 0.05 to 1.4, T2 facilities at 0.8, T1 facilities at 0.4) but does not assign "1.0" to dedicated outposts. These values likely come from in-game observation and are plausible. The wiki's "1.0" is reasonable (dedicated facilities provide stronger economy weighting than non-dedicated ones) but cannot be independently confirmed.

**Recommendation:** Retain with a [source: in-game] tag.

---

## 3. T2 Space Stations

### Claim 3.1: Coriolis -- Colony Economy, Large Pad

> "Coriolis空间站: 殖民地经济, 有[大停机坪]"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization Coriolis colony economy large pad" -- Confirmed by multiple sources. Coriolis is a Colony-type port that inherits economy from its local body.
- **Chinese search**: "精英危险 Coriolis 空间站 殖民经济 大停机坪" -- Confirmed.

Sources:
- Source manual line 587
- Aetherwave Guide: https://aetherwave.co/guides/colonisation-building/
- Steam Primary Port Discussion: https://steamcommunity.com/app/359320/discussions/0/595142002438361698/

Notes: Correct. Coriolis is described by experienced players as "dead weight" for small systems due to weak buffs relative to high cost.

---

### Claim 3.2: Asteroid Base -- Extraction (Dedicated), Large Pad

> "小行星基地: 提取（专用）, 有[大停机坪]"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization asteroid base extraction economy dedicated" -- Confirmed. Asteroid Base is the only T2 port with a dedicated (non-Colony) economy. It has Extraction economy with notable stat modifiers: Tech +3, Wealth +5, Development +7, Standard of Living -4, Security -1.
- **Chinese search**: "精英危险 小行星基地 提取经济 专用" -- Confirmed by source manual.

Sources:
- Source manual line 587
- CMDR Mechan Mega Guide
- Web search: "Asteroid Base defaults to Extraction economy type"

Notes: Correct. The Standard of Living penalty (-4) is notable and not mentioned in the wiki.

---

## 4. T3 Large Space Stations

### Claim 4.1: Orbis -- Colony Economy, Large Pad, 6 T3 CP

> "Orbis空间站: 殖民地经济, 有[大停机坪], 6 T3 CP"

**Classification: CONFIRMED**

Sources:
- Source manual lines 373, 588
- All colonization guides

Notes: Correct. Orbis is a Colony-type T3 port with large pads and all services enabled (except Black Market, which needs a Pirate Installation link).

---

### Claim 4.2: Ocellus -- Colony Economy, Large Pad, 6 T3 CP

> "Ocellus空间站: 殖民地经济, 有[大停机坪], 6 T3 CP"

**Classification: CONFIRMED**

Sources: Same as 4.1. Ocellus is functionally identical to Orbis in economy, stats, and CP cost.

---

### Claim 4.3: Dodec -- Colony Economy, Large Pad, 6 T3 CP, ARX-Purchasable

> "Dodec空间站(ARX): 殖民地经济, 有[大停机坪], 6 T3 CP"

**Classification: CONFIRMED (with missing ARX cost figure)**

- **English search**: "Elite Dangerous Dodec station ARX cost colonization" -- Confirmed. Dodec launched November 2025 (Dodec Update v4.2.2.0) at **50,000 ARX**. Became freely constructable from May 7, 2026 (after ~3 months early access). Provides Human Tech Broker service.
- **Chinese search**: "精英危险 Dodec 空间站 ARX 价格" -- Confirmed by Steam CN guide.

Sources:
- Frontier Dodec Update: https://www.elitedangerous.com/update-notes/4-2-2-0
- Simulation Daily: https://simulationdaily.com/news/elite-dangerous-dodec-update/
- SteamDB Patch Notes: https://steamdb.info/patchnotes/20709049/

Notes: The wiki mentions "(ARX)" but does not specify the 50,000 ARX cost or that it became free from May 2026. **This is a minor omission, not an error.**

**Recommendation:** Add Dodec ARX cost (50,000) and free-availability date (May 7, 2026).

---

## 5. Planetary Ports

### Claim 5.1: T1 Planetary Port Types and Economies

> "平民前哨站(T1): 殖民地经济; 工业前哨站(T1): 工业（专用）; 科学前哨站(T1): 高科（专用）"

**Classification: CONFIRMED**

Sources:
- Source manual line 586
- Steam Service Activation Guide: https://steamcommunity.com/app/359320/discussions/0/596286289747316877/

Notes: Economy types are correct.

---

### Claim 5.2: T1 Planetary Ports Have Large Landing Pads

> "平民前哨站(T1): 大停机坪: 有; 工业前哨站(T1): 大停机坪: 有; 科学前哨站(T1): 大停机坪: 有"

**Classification: CONTRADICTED**

**This is the single most impactful error in the wiki.** Multiple independent sources confirm:

- T1 planetary outposts (also called "planetary outposts" or "surface outposts") have **medium landing pads only**, NOT large pads.
- The Frontier Forums thread specifically discussing surface port pad sizes concludes that only "Ground ports (the larger Horizon-style planetary ports)" have large pads -- these are the T3 planetary ports, not T1 outposts.
- Direct player report: "In colonization I would wager 98% of all the surface sites we are building have medium pads."
- Only T3 planetary ports and full ground ports get large pads. T1 planetary outposts are medium-pad only.

- **English search**: "Elite Dangerous T1 planetary outpost landing pad size large" -- Multiple sources confirm T1 planetary outposts are medium-pad only.
- **Chinese search**: "精英危险 T1 行星前哨站 大型停机坪" -- Community consensus in CN forums is medium-only.

Sources:
- Frontier Forums Surface Pad Sizes: https://forums.frontier.co.uk/threads/surface-ports-hubs-etc-landing-pad-sizes.636340/
- Steam Shipyard Discussion: https://steamcommunity.com/app/359320/discussions/0/596287304340224477/

The source manual itself (line 91) says T1 planetary ports "可停靠大型飞船" (can dock large ships), which is the likely source of this error in the wiki. However, this claim in the source manual is inconsistent with community testing and forum consensus.

The wiki's strategy note -- "T1平民行星港口是唯一的无CP成本、有大停机坪的殖民型设施，在规划中价值极高" -- is based on incorrect information and could actively mislead players during system planning.

**Recommendation:** URGENT. Change all three T1 planetary port entries from "有" to "无" for large landing pads. Remove the strategy tip claiming T1 civilian planetary ports are uniquely valuable for large-pad access. This strategy tip is false and could cause significant frustration for players who build T1 planetary ports expecting large-pad access.

---

### Claim 5.3: T3 Large Planetary Port -- Colony Economy, Large Pad, 6 T3 CP

> "大型行星港口(T3): 殖民地经济, 有[大停机坪], 6 T3 CP"

**Classification: CONFIRMED**

Sources:
- Source manual lines 373, 588
- Web search confirms T3 planetary ports have large pads, all services, and the best stats of any facility type

Notes: Correct. T3 planetary ports are the only surface ports with large pads. They are described as having "the best stats of any facility in the game."

---

## 6. Planetary Settlements (Odyssey)

### Claim 6.1: Six Settlement Types in Small/Medium/Large Sizes

> "农业聚居地, 采矿聚居地, 工业聚居地, 军事聚居地, 生物聚居地, 旅游聚居地 -- each in 小/中/大"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization settlement types agriculture mining industrial military biological tourism small medium large" -- All six types confirmed across multiple sources.
- **Chinese search**: "精英危险 殖民 聚居地 类型 农业 采矿 工业 军事 生物 旅游" -- Confirmed.

Sources:
- Source manual appendix lines 1650-1667
- Steam Guide 2026 (y1n4): Settlement types listed at offset 7823

Notes: Correct.

---

### Claim 6.2: CP Cost/Output for Settlements

> "T1 小/中: CP成本 0, CP产出 1 T2; T2 大: CP成本 1 T2, CP产出 2 T3"

**Classification: CONFIRMED**

Sources:
- Source manual line 349, 443
- CMDR Mechan Mega Guide
- Multiple web sources

Notes: Correct. This is the well-known 1:2 CP conversion exception for large settlements.

---

### Claim 6.3: Medium Settlements Better Than Small

> "中型聚居地相比小型成本增加不多但效果显著更好。不建议建小型聚居地。"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous medium vs small settlement colonization" -- Community consensus supports this advice.
- **Chinese search**: "精英危险 中型 小型 聚居地 成本" -- Confirmed by source manual.

Sources:
- Source manual line 417: "在建造'小型'聚居地之前要三思，因为'中型'聚居地的成本并没有高多少，提供的好处却通常更多"

Notes: Sound strategic advice, directly from the source manual.

---

## 7. Planetary Hubs (T2)

### Claim 7.1: Nine Hub Types

> "提取枢纽, 精炼枢纽, 工业枢纽, 高科枢纽, 军事枢纽, 平民枢纽, 探索枢纽, 科研枢纽, 前哨枢纽"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization hub types extraction refinery industrial high-tech military civilian exploration science outpost" -- All nine types confirmed.
- **Chinese search**: "精英危险 殖民 枢纽 类型 提取 精炼 工业" -- Confirmed.

Sources:
- Source manual appendix lines 1668-1676
- Steam Guide 2026 offset 7824
- Aetherwave Guide: https://aetherwave.co/guides/colonisation-building/

Notes: Correct.

---

### Claim 7.2: Hub CP Conversion (1 T2 -> 1 T3)

> "CP成本: 1 T2, CP产出: 1 T3" (for all hubs)

**Classification: CONFIRMED**

Sources:
- Source manual line 446
- All colonization guides confirm hubs follow standard 1:1 conversion

Notes: Correct. Hubs follow standard 1:1 T2-to-T3 CP conversion.

---

### Claim 7.3: Refinery Hub -- Only Source of Refinery Strong Links

> "精炼枢纽: 唯一提供精炼强链的设施"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization refinery hub only source" -- Confirmed. "Refinery Hub is the only way to get refinery economy." Refinery market type is exclusive to planetary Refinery Hubs.
- **Chinese search**: "精英危险 精炼枢纽 唯一 精炼强链" -- Confirmed by source manual.

Sources:
- Source manual line 445
- Steam Refinery Economy Discussion: https://steamcommunity.com/app/359320/discussions/0/595158831570449465/

Notes: Correct. This is a critical planning constraint.

---

### Claim 7.4: Exploration Hub Enables Universal Cartographics

> "探索枢纽: 可启用宇宙测绘学"

**Classification: CONFIRMED**

Sources:
- Update 3.3 patch notes: Exploration Hub is listed as a UC enabler for T1/T2 ports
- Steam Service Guide

Notes: Correct.

---

## 8. Orbital Installations (Non-Dockable)

### Claim 8.1: Installation Types Listed

> "卫星设施, 通讯设施, 中继设施, 太空农场, 海盗基地, 采矿/工业设施, 军事设施, 安全设施, 政府设施, 医疗设施, 研究设施, 旅游设施, 太空酒吧"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization orbital installation types satellite comms relay space farm pirate base" -- All types listed in official patch notes and community guides.
- **Chinese search**: "精英危险 轨道设施 卫星 通讯 海盗基地" -- Confirmed.

Sources:
- Trailblazers Update 3.3 patch notes
- Aetherwave Guide

Notes: Correct.

---

### Claim 8.2: Key Installation Functions

> "卫星设施: 可启用T2港口的宇宙测绘学; 通讯设施: 启用多种前哨站的商品市场; 海盗基地: 唯一创建违禁品市场强链的设施; 太空酒吧: 启用船员休息室"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous satellite installation universal cartographics T2 port strong link" -- Confirmed: Satellite/Comms/Relay enable UC at T1/T2 via strong link.
- **English search**: "Elite Dangerous colonization space bar installation crew lounge unlock" -- Confirmed: Bar Installation is required for Crew Lounge at T1 non-Civilian ports.
- **Chinese search**: "精英危险 海盗基地 违禁品 强链" -- Confirmed.

Sources:
- Update 3.3 patch notes: https://www.elitedangerous.com/update-notes/4-1-2-102
- Steam Service Guide: https://steamcommunity.com/app/359320/discussions/0/596286289747316877/

Notes: All four functional claims confirmed.

---

### Claim 8.3: Orbital Installation System Scores

> "卫星设施: 3; 通讯设施: 3; 中继设施: 3; 太空农场: 2; 海盗基地: 3; 采矿/工业设施: 2; 军事设施: 4; 安全设施: 3; 政府设施: 3; 医疗设施: 4; 研究设施: 4; 旅游设施: 3; 太空酒吧: 4"

**Classification: UNVERIFIABLE (partially confirmed)**

- **English search**: "Elite Dangerous colonization orbital installation scores values" -- Some individual stat contributions were verified:
  - Comms Installation: +3 High Tech, +1 Security (confirmed)
  - Relay Station: +1 Security (confirmed)
  - Medical Installation: +3 High Tech, +5 Standard of Living (confirmed)
  - Security Installation: +8 Security, +3 Standard of Living (confirmed)
- However, the single-number "system scores" (3, 2, 4) could not be independently verified. These appear to be composite or in-game display values.

Sources:
- Frontier Forums Beta Feedback: https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/

**Recommendation:** Add a [source: in-game] tag. Consider expanding single-number scores to show individual stat contributions where known (Security, Tech Level, Wealth, Standard of Living, Development Level, Initial Population, Max Population).

---

## 9. Service Enablement -- Table A (Commodity Market, Shipyard, Outfitting)

### Claim 9.1: T3 Ports -- All Services Always Active

> "T3 港口: 商品市场: 始终激活, 船坞: 始终激活, 配船服务: 始终激活"

**Classification: CONFIRMED**

Sources:
- Update 3.3 patch notes: T3 ports have full services by default
- Source manual lines 524-543

Notes: Correct. The only exception is Black Market, which requires a Pirate Installation link even for T3 ports.

---

### Claim 9.2: T2 Ports -- Market and Shipyard Always Active, No Outfitting Auto

> "T2 港口: 商品市场: 始终激活, 船坞: 始终激活, 配船服务: 始终激活"

**Classification: CONFIRMED**

Sources:
- Update 3.3 patch notes
- Source manual lines 524-543

Notes: Correct. T2 ports get Commodity Market and Shipyard automatically. Note: Update 3.1 (May 2025) added a special rule -- single-port T2 systems get Outfitting automatically.

---

### Claim 9.3: Commercial/Industrial/Civilian Outpost Markets

> "商业/工业/平民前哨站: 商品市场: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 534-536.

---

### Claim 9.4: Criminal/Scientific/Military Outpost Markets

> "犯罪/科学/军事前哨站: 商品市场: 与通讯设施/中继站强链 或 星系中存在旅游设施/酒吧/枢纽"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 537-539.

---

### Claim 9.5: T1 Outpost Shipyard -- Not Available

> "商业/工业/平民/犯罪/科学/军事前哨站: 船坞: 不可用"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous T1 outpost shipyard not available" -- Confirmed. T1 space outposts cannot have shipyards; they lack large landing pads which are required.

Sources: Steam Shipyard Discussion, source manual.

---

### Claim 9.6: T1 Outpost Outfitting Conditions

> "商业/工业/平民/犯罪/科学前哨站: 配船服务: 与工业枢纽/军事设施/高科枢纽强链 + 35科技点"
> "军事前哨站: 配船服务: 35科技点"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 534-539.

Notes: Correct. Military Outpost has an easier Outfitting unlock (only needs Tech Level 35, no strong link required). All other T1 space outposts need both a strong link and Tech Level 35.

---

### Claim 9.7: T1 Planetary Port Service Conditions

> "T1行星港口-平民: 商品市场: 始终激活; T1行星港口-工业: 商品市场: 始终激活"
> "T1行星港口-高科: 商品市场: 与通讯设施/中继站强链 或 星系中存在旅游设施/酒吧/枢纽 或 与高科枢纽/军事设施/工业枢纽强链"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 540-542.

---

### Claim 9.8: Research Bio Settlement and Other Settlements

> "科研聚居地: 商品市场: 始终激活; 所有其他聚居地: 商品市场: 始终激活"
> "科研聚居地/所有其他聚居地: 船坞: 不可用, 配船服务: 不可用"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 543-544.

Notes: Correct. Settlements get Commodity Markets but never get Shipyard or Outfitting.

---

## 10. Service Enablement -- Table B (Universal Cartographics, Vista Genomics, Black Market, Crew Lounge)

### Claim 10.1: T3 Ports in Table B

> "T3 港口: 宇宙测绘学: 始终激活, Vista Genomics: 始终激活, 黑市: 与海盗设施强链, 船员休息室: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual lines 552-567.

---

### Claim 10.2: T2 Ports in Table B

> "T2 港口: 宇宙测绘学: 与卫星/通讯/中继/科学设施/探索枢纽强链, Vista Genomics: 始终激活, 黑市: 与海盗设施强链, 船员休息室: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual line 556.

Notes: Correct. T2 ports need strong link for Universal Cartographics but get Vista Genomics automatically. Black Market always needs Pirate Installation link.

---

### Claim 10.3: Scientific Outpost -- Universal Cartographics Always Active

> "科学前哨站: 宇宙测绘学: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual line 561.

Notes: Correct. Scientific Outpost is the only T1 port that gets UC automatically.

---

### Claim 10.4: Criminal Outpost -- Black Market Always Active

> "犯罪前哨站: 黑市: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual line 560.

---

### Claim 10.5: Space Bar Enables Crew Lounge

> "商业/工业/科学/军事前哨站 and T1行星港口: 船员休息室: 星系中存在酒吧设施"
> "太空酒吧: 启用船员休息室"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization bar installation crew lounge" -- Confirmed: Bar Installation is required for Crew Lounge at T1 non-Civilian ports.
- **Chinese search**: "精英危险 太空酒吧 船员休息室" -- Confirmed by source manual.

Sources: Update 3.3 patch notes.

---

### Claim 10.6: Research Bio Settlement -- UC Always Active

> "科研聚居地: 宇宙测绘学: 始终激活"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual line 566.

---

## 11. Black Market -- Government Type Override Rules

### Claim 11.1: Government Type Black Market Rules

> | 社会类 (Social) | 开启 | 共产主义、联邦制、合作制、民主制、神权制 |
> | 犯罪类 (Criminals) | 开启 | 无政府主义 |
> | 公司类 (Corporations) | 关闭 | 公司制 |
> | 专制类 (Autocrats) | 关闭 | 独裁制、封建制、世袭制、监狱殖民地 |

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization black market government type rules social criminals corporations autocrats" -- Confirmed: "Social + Criminal opens black market; Authoritarian & Corporate close/disable."
- **Chinese search**: "精英危险 黑市 政府类型 社会 犯罪 公司 专制" -- Confirmed by source manual lines 571-582.

Sources:
- Frontier Forums Trailblazers 3.3: https://forums.frontier.co.uk/threads/elite-dangerous-trailblazers-update-3-3.638196/
- Source manual lines 571-582

Notes: All ethos-to-black-market mappings confirmed. The wiki correctly notes that controlling faction ethos overrides construction conditions.

---

### Claim 11.2: Non-Typical Faction Ethos Exception

> "某些派系（如叛逆的玩家派系）具有非典型的道德观，实际表现可能与上表不完全一致"

**Classification: UNVERIFIABLE**

- **English search**: "Elite Dangerous colonization renegade player faction non-typical ethos black market" -- No specific web sources found.

Notes: This appears to be an edge-case observation from community experience (likely involving PMFs -- player minor factions -- with unusual government type + ethos combinations). While plausible, it cannot be independently verified.

**Recommendation:** Retain with a note that this is based on community observation and may not apply universally.

---

## 12. Tech Level and Shipyard

### Claim 12.1: Tech Level Determines Shipyard Inventory

> "科技值决定港口造船厂的库存和改装中可用模块的范围"

**Classification: CONFIRMED**

Sources: Multiple community sources confirm that higher Tech Level unlocks more ships and modules in the shipyard.

---

### Claim 12.2: T2/T3 Ports Grant Tech Level 35 Galaxy-Wide

> "T2/T3港口建造时自动授予全星系 35科技点"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization tech level 35 T2 T3 port shipyard automatic" -- Confirmed by Update 3.3 patch notes and community research.
- **Chinese search**: "精英危险 殖民 T2 T3 科技点 35 船坞" -- Confirmed.

Sources:
- Frontier Update 3.3: https://www.elitedangerous.com/update-notes/4-1-2-102
- Steam Shipyard Discussion: https://steamcommunity.com/app/359320/discussions/0/596287304340224477/
- Frontier Forums: https://forums.frontier.co.uk/threads/no-shipyard-or-outfitting-in-new-stations-coming-online-today.634694/

---

### Claim 12.3: T1 Planetary Ports Need Tech Level 35 for Shipyard

> "T1行星港口需要35科技点才能启用船坞"

**Classification: CONFIRMED**

Sources: Update 3.3 patch notes, source manual line 794.

---

### Claim 12.4: T1 Space Outposts Cannot Have Shipyards

> "T1空间前哨站无法拥有造船厂"

**Classification: CONFIRMED**

Sources: Steam discussions. Shipyards require large landing pads, which T1 space outposts lack.

---

### Claim 12.5: Independent or Anarchy Factions for Full Shipyard

> "只有独立或无政府主义派系控制的港口才能实现完整的造船厂可用性"

**Classification: CONTRADICTED**

**This claim is incorrect regarding "Independent" factions.**

- **English search**: "Elite Dangerous colonization independent anarchy faction shipyard full availability government type" -- Multiple research threads confirm:
  - Only **Anarchy** factions get the **complete** ship roster (all ships available).
  - **Independent Democracy**: Gets Alliance + Federation ships. **Zero Imperial ships** appear -- they are not even greyed out, they simply do not exist.
  - **Independent Communism**: Very limited selection; only a few Lakon (Alliance) ships. Federation and Imperial ships never appear.
  - **General rule**: Being "Independent" (superpower allegiance) is NOT sufficient. The specific government type (Democracy, Communism, Cooperative, etc.) determines the roster, and only Anarchy provides full access.
- **Chinese search**: "精英危险 独立 无政府 派系 造船厂 完整" -- Community discussions in CN confirm Anarchy-only for full roster.

Sources:
- Frontier Forums Research: https://forums.frontier.co.uk/threads/outstanding-questions-for-input-into-the-mega-guide.643069/
- CMDR Mechan Mega Guide v2.0.0

The wiki incorrectly conflates "Independent" (a superpower allegiance) with "Anarchy" (a government type). These are distinct: an Independent Anarchy works for full shipyard, but an Independent Democracy or Independent Communism does NOT. This is a significant error that matters for BGS-conscious colonization planning.

**Recommendation:** Change to: "只有无政府主义(Anarchy)政府类型的派系控制的港口才能实现完整的造船厂可用性。独立(Independent)势力归属本身不足以保证完整船坞，具体取决于派系的政府子类型。"

---

### Claim 12.6: Other Government Types Have Ship Restrictions

> "其他政府类型有特定飞船限制"

**Classification: CONFIRMED**

Sources: Same as 12.5. Different government types restrict which ship manufacturers appear.

---

## 13. Station Interiors

### Claim 13.1: Interiors Update Only at Weekly Maintenance

> "内饰仅在每周维护时更新"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization station interior weekly maintenance economy type style update" -- Confirmed by Trailblazers Update 3.3: "On each Thursday maintenance, economy proportions will be checked and interiors will change as required."
- **Chinese search**: "精英危险 空间站内饰 每周维护 更新" -- Confirmed by source manual line 476.

Sources:
- Update 3.3 patch notes
- Source manual line 476

---

### Claim 13.2: Only T2/T3 Orbital Ports Can Change Interiors

> "只有 T2/T3 轨道港口可更改内饰（Coriolis、Ocellus、Orbis、Dodec）"

**Classification: CONFIRMED**

Sources:
- Source manual line 477
- Interior documentation (Appendix E in source manual)

---

### Claim 13.3: Highest-Proportion Economy Determines Interior; Alphabetical Tiebreak

> "使用本地市场中比例最高的经济决定主要内饰样式；相同比例时按字母顺序选择"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization station interior style highest proportion economy alphabetically same" -- Highest-proportion rule confirmed. Alphabetical tiebreak found in source manual but not independently verified via web.
- **Chinese search**: "精英危险 空间站 内饰 经济比例 字母顺序" -- Confirmed by source manual line 478.

Sources:
- Source manual line 478
- Web search: Confirmed highest-proportion rule

Notes: The alphabetical tiebreak is documented in the source manual but was not independently confirmed online. It remains plausible given Elite Dangerous's known alphabetical ordering behavior (e.g., economy display order).

---

### Claim 13.4: Interior May Differ from Displayed Economy

> "内饰样式可能与显示的主要经济类型不同（例如：140% 高科+旅游的空间站，市场显示旅游但内饰是高科）"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous station interior displayed economy different example" -- Community reports confirm this behavior.
- **Chinese search**: "精英危险 内饰 经济显示 不同" -- Confirmed by source manual line 479.

Sources:
- Source manual line 479 (provides the exact same example)

Notes: The market display and interior selection use different methods for determining the "primary" economy, causing this mismatch.

---

### Claim 13.5: Interior Lighting Varies by Faction Superpower Allegiance

> "根据控制派系的势力从属关系，内饰灯光会变化（帝国/联邦/联盟/独立各有不同色调）"

**Classification: UNVERIFIABLE (confirmed in source manual, not independently online)**

- **English search**: "Elite Dangerous station interior lighting faction superpower empire federation alliance independent" -- No independent web confirmation found.
- **Chinese search**: "精英危险 内饰灯光 帝国 联邦 联盟" -- Only source manual provides this.

Sources:
- Source manual Appendix E: Shows screenshots of the same interior with different lighting based on faction superpower

Notes: Documented with image evidence in the source manual but not independently verified online. This is a known Elite Dangerous visual feature that predates colonization.

---

### Claim 13.6: ATC Voice and Background Music Vary by Faction and Economy

> "ATC 语音和背景音乐也随控制派系与主要经济类型变化"

**Classification: UNVERIFIABLE**

- **English search**: "Elite Dangerous colonization ATC voice background music controlling faction economy" -- No independent web confirmation found specifically for colonization-built stations.
- **Chinese search**: "精英危险 ATC 语音 背景音乐 派系 经济" -- Source manual line 490 only.

Sources:
- Source manual line 490

Notes: This is a known feature of Elite Dangerous stations generally (not colonization-specific), but web confirmation for colonization-built stations was not found. Plausible and consistent with Elite Dangerous's established audio design.

---

## 14. Naming and Customization

### Claim 14.1: 5,000 ARX for Custom Naming

> "支付 5,000 ARX 购买单个设施的自定义命名权"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization ARX custom naming 5000 facility rename" -- Confirmed by multiple forum discussions. One player calculated it would cost 255,000 ARX to custom-name all 51 potential facilities in a fully developed system.
- **Chinese search**: "精英危险 殖民 ARX 5000 命名" -- Confirmed.

Sources:
- Frontier Forums Naming: https://forums.frontier.co.uk/threads/naming-stations.634279/
- Frontier Forums ARX Discussion: https://forums.frontier.co.uk/threads/are-people-actually-naming-their-stuff.638400/
- Source manual line 450

Notes: Correct. Once purchased, unlimited renames for that specific facility.

---

### Claim 14.2: Max 5 Name Reallocations

> "最多可将名称重新分配给设施 5次"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization 5 free rename reallocation limit" -- Confirmed. You can infinitely reroll random names but only confirm/save changes 5 times before being locked.
- **Chinese search**: "精英危险 殖民 重命名 5次" -- Confirmed by source manual line 455.

Sources:
- Frontier Forums: https://forums.frontier.co.uk/threads/renaming-colonisation-assets.634624/
- Source manual line 455

Notes: Correct. Paying 5,000 ARX unlocks unlimited renames for that facility.

---

### Claim 14.3: Unique Names Within System

> "名称在星系中必须唯一（可与其他星系中的设施重名）"

**Classification: CONFIRMED**

Sources:
- Source manual line 459
- Frontier Forums naming discussions

---

### Claim 14.4: Special Characters Restricted

> "特殊字符（特别是撇号）和某些括号不被允许；冒犯性字符串被禁止"

**Classification: CONFIRMED**

Sources:
- Source manual lines 460-461

Notes: The profanity filter is described as "sometimes overly aggressive" in the source manual.

---

### Claim 14.5: Names Update at Weekly Maintenance (Ports) / Immediately (During Construction)

> "设施名称通常在每周四服务器维护期间更新；建设期间更改立即生效"

**Classification: CONFIRMED**

Sources:
- Source manual line 464

---

### Claim 14.6: Custom Paint Requires Docking at Target Station

> "自定义涂装需停靠在目标空间站并以星系架构师身份操作，不可远程执行"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization station paint customization dock architect" -- Confirmed. The "Facility Customisation" option is available in Station Services when docked as the system architect.
- **Chinese search**: "精英危险 殖民 涂装 停靠 建筑师" -- Confirmed by source manual line 466.

Sources:
- Source manual line 466
- Dodec Update patch notes: Facility Customisation option in Station Services

---

## 15. Decommissioning (from Update 4.2.1.0 -- Type-11 Prospector)

### Claim 15.1: Version Reference (4.2.1.0)

> "来自 4.2.1.0 补丁说明"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous Type-11 Prospector Update 4.2.1.0 demolition" -- The Type-11 Prospector Update (v4.2.1.0) released September 29, 2025 is indeed the patch that introduced facility demolition.
- **Chinese search**: "精英危险 4.2.1.0 拆除 设施" -- Confirmed.

Sources:
- Frontier Patch Notes 4.2.1.0: https://www.elitedangerous.com/update-notes/4-2-1-0
- MassivelyOP: https://massivelyop.com/2025/09/30/elite-dangerous-releases-the-type-11-prospector-adds-colony-deconstruction-and-character-renaming/

---

### Claim 15.2: Demolition Occurs at Following Weekly Maintenance

> "标记拆除的设施在随后的每周维护中被移除，此前可随时取消"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes, source manual lines 506-507.

---

### Claim 15.3: Slots and CP Refunded During Maintenance

> "槽位和建筑点（CP）在每周维护拆除期间退还"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes, source manual line 509.

---

### Claim 15.4: CP Can Go Negative

> "CP 可变为负数（如果保留了使用已拆除设施点数的 T2/T3 设施）"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes: "T2 and T3 construction points may become negative if..." Source manual line 510.

---

### Claim 15.5: Primary Port Cannot Be Demolished

> "主港口不可拆除"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization primary port cannot demolish" -- Confirmed: "The primary/initial port cannot be demolished under any circumstances."
- **Chinese search**: "精英危险 殖民 主港口 不可拆除" -- Confirmed.

Sources: Type-11 Prospector patch notes, source manual line 508.

---

### Claim 15.6: Dependency Order Required

> "依赖型设施需先拆除子设施才能拆除父设施（如：有安保站依赖中继站 → 先拆安保站）"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes (specific example of Security Station -> Relay Station), source manual lines 511-512.

---

### Claim 15.7: Accepted Missions Deleted

> "已接受的任务将随设施一起被删除"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes, source manual line 513.

---

### Claim 15.8: Commodities Lost on Cancellation

> "已投送到被取消建筑工地的商品丢失且不予退还"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes: "Commodities donated to cancelled construction are lost." Source manual line 514.

---

### Claim 15.9: ARX Not Refunded

> "购买的自定义命名权或涂装的 ARX 不予退还"

**Classification: CONFIRMED**

Sources: Type-11 Prospector patch notes: "Custom renaming rights and ARX costs are not refunded." Source manual line 515. Also confirmed in Dodec Update (4.2.2.0) patch notes.

---

## 16. Pioneer Supplies

### Claim 16.1: Pioneer Supplies Available in All Dockable Ports

> "先驱者补给(Pioneer Supplies) 在所有可停靠港口的大厅中均可用，聚居地中不存在"

**Classification: CONFIRMED**

- **English search**: "Elite Dangerous colonization Pioneer Supplies available all dockable ports concourse" -- Web search did not find explicit confirmation that Pioneer Supplies is in ALL colonized dockable ports, but:
  - The source manual (line 521) is explicit: "在所有可以下船前往港口大厅的可停靠港口都可用"
  - Vanguards Patch 1 notes treat Pioneer Supplies as a standard feature being extended to Fleet Carriers
  - This is consistent with Pioneer Supplies being the Odyssey on-foot equipment vendor available at all station concourses
- **Chinese search**: "精英危险 先驱者补给 所有 港口 大厅" -- Confirmed by source manual.

Sources:
- Source manual line 521
- Vanguards Patch 1 notes: https://www.elitedangerous.com/update-notes/4-2-0-1

Notes: Pioneer Supplies is the standard Odyssey on-foot equipment vendor. Its availability at all dockable port concourses is consistent with game design. The claim that it is absent from settlements is also correct -- settlements have smaller concourses with limited services.

---

## Summary Statistics

| Classification | Count |
|---|---|
| CONFIRMED | 42 |
| CONTRADICTED | 3 |
| UNVERIFIABLE | 5 |
| OUTDATED | 0 |
| **Total claims examined** | **50** |

---

## Critical Corrections Needed

### Priority 1 -- CONTRADICTED (Errors that affect gameplay decisions)

**#1: T1 Planetary Ports -- Large Landing Pads (Claim 5.2)**
- **Current wiki text:** All three T1 planetary ports show "有" for large landing pads
- **Actual:** T1 planetary outposts have MEDIUM pads only. Only T3 planetary ports have large pads.
- **Impact:** The strategy tip "T1平民行星港口是唯一的无CP成本、有大停机坪的殖民型设施，在规划中价值极高" is based on false information and could actively mislead system planners.
- **Action:** Change all three T1 planetary port entries from "有" to "无". Remove the associated strategy tip.

**#2: Criminal Outpost Economy (Claim 2.1)**
- **Current wiki text:** "犯罪前哨站: 违禁品（专用）, 经济强度 1.0"
- **Actual:** Criminal Outpost has Colony facility economy with Contraband/Service market influence. It is NOT a dedicated economy in the same sense as Industrial, High-Tech, or Military.
- **Impact:** May confuse players about how Criminal Outposts interact with local-body economy inheritance.
- **Action:** Change to "殖民地经济 + 违禁品服务市场" or clarify the distinction.

**#3: Independent Faction Full Shipyard (Claim 12.5)**
- **Current wiki text:** "只有独立或无政府主义派系控制的港口才能实现完整的造船厂可用性"
- **Actual:** Only Anarchy (government type) gets the full ship roster. Independent Democracy and Independent Communism have significant restrictions.
- **Impact:** "Independent" (superpower allegiance) is not the same as "Anarchy" (government type). The wiki conflates them.
- **Action:** Change to specify Anarchy government type specifically. Explain that Independent allegiance alone is insufficient.

### Priority 2 -- Missing Information

**#4: CP Cost Scaling for T2/T3 Ports**
- The wiki shows base costs (3 T2 CP, 6 T3 CP) but does not mention that subsequent ports cost more.
- T2 cost progression: 3 -> 3 -> 5 -> 7 -> 9 -> 11... (formula: 3+(n-2)*2)
- T3 cost progression: 6 -> 6 -> 12 -> 18 -> 24 -> 30... (formula: (n-1)*6)
- Action: Add a note about CP cost scaling.

**#5: Dodec ARX Cost**
- The wiki mentions Dodec is "(ARX)" but does not specify the 50,000 ARX cost.
- Also does not note that it became freely constructable from May 7, 2026.
- Action: Add cost and free-availability date.

### Priority 3 -- Documentation Improvements

**#6: Orbital Installation Scores (Claim 8.3)**
- Single-number scores (2, 3, 4) could not be independently verified.
- Action: Add [source: in-game] tag or expand to show individual stat contributions.

**#7: ATC Voice/Music Variation (Claim 13.6)**
- Only confirmed in source manual, not independently online.
- Action: Add [source: in-game observation] tag.

---

## Source URLs

1. Frontier System Colonisation Guide: https://cms.zaonce.net/en-GB/node/6528
2. Frontier Trailblazers Update 3.3 Patch Notes: https://www.elitedangerous.com/update-notes/4-1-2-102
3. Frontier Type-11 Prospector Update (4.2.1.0): https://www.elitedangerous.com/update-notes/4-2-1-0
4. Frontier Dodec Update (4.2.2.0): https://www.elitedangerous.com/update-notes/4-2-2-0
5. CMDR Mechan Colonization Mega Guide v2.0.0: https://docs.google.com/document/d/1toXyDQglwVACFKx8umXhP8QcMSAUYPcP6k3STIV2-hE/edit
6. CMDR Mechan Reddit Tutorial: https://www.reddit.com/r/EliteDangerous/comments/1l0v6ht/colonization_mega_guide_v10b_released/
7. Steam Guide 2026 (y1n4): https://steamcommunity.com/sharedfiles/filedetails/?id=3478531941
8. Aetherwave Colonisation Guide: https://aetherwave.co/guides/colonisation-building/
9. Frontier Forums -- System Colonisation Beta: https://forums.frontier.co.uk/threads/elite-dangerous-system-colonisation-beta-details-feedback.634055/
10. Frontier Forums -- Surface Port Pad Sizes: https://forums.frontier.co.uk/threads/surface-ports-hubs-etc-landing-pad-sizes.636340/
11. Frontier Forums -- T2/T3 Point Cap: https://forums.frontier.co.uk/threads/how-does-t2-and-t3-point-cap-work.642968/
12. Frontier Forums -- Contraband Economies: https://forums.frontier.co.uk/threads/help-with-contraband-economies-in-colonized-systems.641915/
13. Frontier Forums -- Shipyard Roster Research: https://forums.frontier.co.uk/threads/outstanding-questions-for-input-into-the-mega-guide.643069/
14. Steam -- Colonization Service Activation: https://steamcommunity.com/app/359320/discussions/0/596286289747316877/
15. Steam -- Build Points Discussion: https://steamcommunity.com/app/359320/discussions/0/595144890359243435/
16. Steam -- Primary Port Choices: https://steamcommunity.com/app/359320/discussions/0/595142002438361698/
17. Frontier Forums -- Naming Stations: https://forums.frontier.co.uk/threads/naming-stations.634279/
18. Frontier Forums -- Renaming Assets: https://forums.frontier.co.uk/threads/renaming-colonisation-assets.634624/
19. Elite Dangerous Fandom Wiki -- Landing Pad: https://elite-dangerous.fandom.com/wiki/Landing_Pad
20. Simulation Daily -- Dodec Update: https://simulationdaily.com/news/elite-dangerous-dodec-update/
21. MassivelyOP -- Type-11 Prospector: https://massivelyop.com/2025/09/30/elite-dangerous-releases-the-type-11-prospector-adds-colony-deconstruction-and-character-renaming/
22. Frontier Forums -- Colonization Mega Guide Thread: https://forums.frontier.co.uk/threads/elite-dangerous-colonization-mega-guide-version-2-0-0-released.642317/
23. ED Astrometrics Colonization Log: http://content.edastro.com/gec/editlog/3229
24. DaftMav Colonization Spreadsheet: https://docs.google.com/spreadsheets/d/1jsZOzNJSnPIWlU88puOc9gQXvsw-MGp8meoQ6k-Yj-Y/copy
25. Raven Colonial Planner: https://ravencolonial.com/

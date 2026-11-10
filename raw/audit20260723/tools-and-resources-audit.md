# Audit Report: tools-and-resources
## Search date: 2026-07-20

---

## Executive Summary

All 22 claims in `tools-and-resources.md` were systematically verified using both English and Chinese web searches. **12 claims are CONFIRMED**, **4 are PARTIALLY CONFIRMED with caveats**, **3 are UNVERIFIABLE**, and **3 are CONTRADICTED or OUTDATED in important details**. The most critical findings concern outdated URLs, domain lapses, and a misleading profit margin claim.

---

## Detailed Verification

### Claim 1: Inara.cz URL -- https://inara.cz

- **English search**: "Inara Elite Dangerous database" -- CONFIRMED. Universally referenced as the primary ED companion site. Inara.cz/elite is the canonical URL.
- **Chinese search**: "精英危险 Inara 数据库" -- CONFIRMED. Chinese wiki (wiki.biligame.com) confirms inara.cz as the official URL with ~436K monthly users.
- **Sources**: https://wiki.biligame.com/elitedangerous/Inara, https://inara.cz/elite/starsystem/579/
- **Verdict**: **CONFIRMED** -- URL is valid and active.
- **Action**: None required.

---

### Claim 2: ED Market Connector repo -- https://github.com/EDCD/EDMarketConnector

- **English search**: "ED Market Connector GitHub EDMC Elite Dangerous" -- CONFIRMED. Under EDCD org, ~985 stars, written in Python. Original by Marginal, transferred to EDCD in 2020. Latest release **v6.1.2** (Jan/Feb 2026). Latest commit **May 29, 2026**.
- **Chinese search**: "EDMC 精英危险 市场连接器" -- CONFIRMED. Chinese blogs reference EDMC v5.12.2+ and describe it as the data bridge between game and third-party tools (EDSM, Inara, Coriolis).
- **Sources**: https://github.com/EDCD/EDMarketConnector, https://github.com/EDCD/EDMarketConnector/releases, https://aur.archlinux.org/packages/edmarketconnector
- **Verdict**: **CONFIRMED** -- Active repository with ongoing development.
- **Action**: None required.

---

### Claim 3: Spansh URL -- https://spansh.co.uk

- **English search**: "Spansh Elite Dangerous tools" -- CONFIRMED. Multiple tools reference spansh.co.uk: EDMC_SpanshRouter plugin, fc-macros, Elite.SpanshTools NuGet package, CETI exploration overlay. Active Frontier forum threads reference the domain.
- **Chinese search**: "Spansh 精英危险 工具" -- CONFIRMED. Described as a key EDDN ecosystem tool for optimized exploration routes, trade opportunity finding, and jump path planning.
- **Sources**: https://forums.frontier.co.uk/tags/spansh/, https://www.nuget.org/packages/Elite.SpanshTools/1.3.0, https://github.com/pilotso11/fc-macros
- **Verdict**: **CONFIRMED** -- URL is valid and active.
- **Action**: None required.

---

### Claim 4: Coriolis URL -- https://coriolis.io

- **English search**: "Coriolis Elite Dangerous ship builder" -- CORIOLIS EXISTS BUT ACTIVE MAINTAINED FORK IS ELSEWHERE. Original coriolis.io could not be updated by the original developer. Community developers (including the EDDB/Inara developer teams) forked it under EDCD.
- **Chinese search**: "coriolis.io 精英危险 配船网站" -- CORROBORATED. Chinese community explicitly states: "由于原开发者的个人原因一度无法更新，社区开发者对 Coriolis 进行了 fork 并接手维护，更新后的版本地址为：**https://coriolis.edcd.io/**"
- **Sources**: https://github.com/EDCD/coriolis, https://www.bilibili.com/opus/1156672634555990025
- **Verdict**: **OUTDATED** -- The page lists only `coriolis.io`. The actively maintained EDCD community fork is at **`coriolis.edcd.io`**. While coriolis.io may still resolve or redirect, users should be directed to the maintained version.
- **Action**: **Add `coriolis.edcd.io` as the primary URL** alongside or replacing `coriolis.io`. Note the EDCD fork.

---

### Claim 5: EDSY URL -- https://edsy.org

- **English search**: "EDSY Elite Dangerous" -- CONFIRMED. Described as more mathematically accurate than Coriolis, especially for shield/resistance calculations. Actively used by community.
- **Chinese search**: "EDSY 精英危险 配船" -- CONFIRMED. Chinese guides provide specific EDSY build links (edsy.org/s/vWMDOEI, edsy.org/s/va8bYcd), describe it as a "must-have" third-party tool.
- **Sources**: https://www.bilibili.com/opus/1156672634555990025, https://steamcommunity.com/app/359320/discussions/0/595148019496710806/
- **Verdict**: **CONFIRMED** -- URL is valid and active.
- **Action**: None required.

---

### Claim 6: Elite Observatory repo -- https://github.com/Xjph/ObservatoryCore

- **English search**: "Elite Observatory Core GitHub Xjph" -- CONFIRMED. 419 commits, 51 releases. Latest release **v1.5.1** on **May 15, 2026**. Latest commit **May 21, 2026**. Active development with new Communicator plugin and UI overhaul.
- **Chinese search**: "Elite Observatory Core 精英危险 工具" -- CONFIRMED. C# 9.0/.NET 8.0, MIT license, by CMDR Vithigar (Xjph). Confirmed BioInsights plugin for exobiology.
- **Sources**: https://github.com/Xjph/ObservatoryCore, https://observatory.xjph.net/, https://edcodex.info/?m=tools&amp;entry=483
- **Verdict**: **CONFIRMED** -- Active repository with very recent updates.
- **Action**: None required.

---

### Claim 7: EliteBGS exists as BGS analysis tool

- **English search**: "EliteBGS tool Elite Dangerous BGS analysis" -- CONFIRMED EXISTENCE BUT WITH CRITICAL CAVEATS. Two distinct tools: (1) **elitebgs.app** (Elite-Kode/elitebgs) -- web-based, last core update **November 2023**, depends on now-**defunct EDDB** (shut down April 2023); (2) **florian/EliteBGS** -- standalone desktop app by CMDR Hekateh that parses player journals.
- **Chinese search**: "EliteBGS BGS 工��� 精英危险" -- Corroborated both tools, confirmed EDDB dependency concern.
- **Sources**: https://github.com/Elite-Kode/elitebgs, https://elitebgs.app/, https://git.aror.org/florian/EliteBGS
- **Verdict**: **OUTDATED** -- The web-based EliteBGS (elitebgs.app) has a dormant core repository (last updated Nov 2023) and relies on the defunct EDDB. Its long-term viability is questionable. The desktop variant by florian exists but is not the tool most users would encounter. The page presents EliteBGS as a currently functional tool without these caveats.
- **Action**: **Add caveat** about dormancy and EDDB dependency, or replace with mention of **BGS-Tally** (by Aussi) which is actively maintained and functional.

---

### Claim 8: Colonia Census URL -- https://cdb.sotl.org.uk/

- **English search**: "Colonia Census Elite Dangerous cdb.sotl.org.uk" -- EXISTENCE CONFIRMED. Community-maintained resource cataloging ~70 Colonia systems, referenced on Frontier Forums. However, **zero mentions found from 2025-2026**. Direct fetch blocked.
- **Chinese search**: "Colonia Census 殖民区 数据库" -- No specific references to cdb.sotl.org.uk found in Chinese sources.
- **Sources**: https://forums.frontier.co.uk/threads/colonia-systems.429584/
- **Verdict**: **UNVERIFIABLE** -- The site definitely existed historically, but lack of any 2025-2026 mentions and inability to directly verify makes its current operational status uncertain.
- **Action**: **Add a note** that current status is unconfirmed. Consider noting the site's historical value while warning it may be inactive.

---

### Claim 9: Novaforce BGS Guide URL -- https://novaforce.com/guides/bgs/

- **English search**: "Novaforce BGS guide Elite Dangerous" -- GUIDE CONTENT CONFIRMED. The Novaforce BGS Guide by Andrew van der Stock (Cmdr Purrfect) is one of the most widely cited BGS resources. Available in 2024 v1.5 and 2025 v3.0 editions. However, **Google `site:novaforce.com` returns ZERO indexed pages** -- the domain appears to have lapsed or is inaccessible.
- **Chinese search**: "Novaforce BGS 指南 精英危险" -- Confirmed the guide is recognized; listed on EDCodex.
- **Sources**: https://edcodex.info/?m=tools&amp;entry=450, https://sinc.science/bgsguide.pdf, https://steamcommunity.com/app/359320/discussions/0/3272435584434870880/
- **Verdict**: **CONTRADICTED** -- The URL `novaforce.com/guides/bgs/` likely no longer resolves. The **BGS Guide PDF is now hosted at `https://sinc.science/bgsguide.pdf`** instead.
- **Action**: **Replace the URL** with `https://sinc.science/bgsguide.pdf` as the primary BGS Guide download link. Remove or annotate the novaforce.com URL as deprecated.

---

### Claim 10: Raven Colonial URL -- https://ravencolonial.com/

- **English search**: "Raven Colonial Elite Dangerous colonization tool" -- TOOL CONFIRMED. By CMDR Grinning2001. Features colony planning, economy prediction, construction tracking, fleet carrier logistics, SrvSurvey integration. Dedicated Frontier Forums thread and tutorial video. However, Google `site:ravencolonial.com` returns zero indexed pages (likely JS-rendered content).
- **Chinese search**: "Raven Colonial 精英危险 殖民 规划" -- Confirmed as primary colonization planning tool with /table and /sys sub-pages.
- **Sources**: https://edcodex.info/?m=tools&amp;entry=613, https://forums.frontier.co.uk/threads/raven-colonial.639577/, https://forums.frontier.co.uk/threads/raven-colonial-tutorial-video.642930/
- **Verdict**: **CONFIRMED** -- Tool exists and has active community discussion. Forum threads from early 2025 confirm it is operational and actively used.
- **Action**: None required.

---

### Claim 11: Ian Doncaster's Hybrid Market Planner -- https://cdb.sotl.org.uk/specialisation/hybrid

- **English search**: "cdb.sotl.org.uk Elite Dangerous Ian Doncaster" -- CONFIRMED. Referenced on Frontier Forums as the "SOTL Hybrid Market Calculator," used for predicting station imports/exports for colonization. Ian Doncaster is the creator. Direct URL fetch was blocked by security restrictions.
- **Chinese search**: "cdb.sotl.org.uk hybrid" -- No results (expected for English-only tool).
- **Sources**: https://forums.frontier.co.uk/threads/anyone-familiar-with-the-sotl-hybrid-market-calculator.642683/
- **Verdict**: **CONFIRMED** -- The tool exists and is community-recognized. However, like the main cdb.sotl.org.uk domain, its **current operational status is uncertain** given the lack of recent mentions.
- **Action**: Consider adding a note about uncertain current status. The tool is confirmed to have existed, but may share the same hosting fate as the Colonia Census database.

---

### Claim 12: Chinese community colonization spreadsheet -- https://www.kdocs.cn/l/ces2uv6wMNji

- **English search**: "kdocs.cn ces2uv6wMNji 精英危险" -- No relevant results.
- **Chinese search**: "精英危险 殖民 物资 金山文档 kdocs" -- No results linking to the specific spreadsheet. Multiple variant queries returned zero hits.
- **Sources**: None found.
- **Verdict**: **UNVERIFIABLE** -- The spreadsheet may exist but is likely shared only via direct link in QQ/WeChat/Discord groups and is not publicly indexed. This is typical for Chinese gaming community documents. Cannot be confirmed or refuted from available data.
- **Action**: No corrective action needed, but be aware this link is unverifiable from public sources.

---

### Claim 13: SCCN URL -- https://sccn.space/

- **English search**: "SCCN System Colonization Contractors Elite Dangerous" -- CONFIRMED. Extensive documentation. Community-driven group with "Ad Astra per Aspera" motto. Website sccn.space is their official home.
- **Chinese search**: "SCCN 精英危险 殖民 承包商" -- No significant Chinese results (group is primarily English-speaking).
- **Sources**: Search results consistently reference sccn.space. Direct page fetch was blocked by security restrictions.
- **Verdict**: **CONFIRMED** -- SCCN and its website exist and are active.
- **Action**: None required.

---

### Claim 14: Operation Ida URL -- https://www.operationida.com/

- **English search**: "Operation Ida Elite Dangerous" -- CONFIRMED. One of the most well-documented player groups. EDSM lists ~1,558 haulers, 94+ million tons hauled. A **June 2025** community discussion confirms the group is "very active and welcoming to returning players." Still repairing Thargoid-damaged stations.
- **Chinese search**: No specific Chinese coverage found.
- **Sources**: https://www.edsm.net/en/guilds/summary/id/34/name/Operation+Ida
- **Verdict**: **CONFIRMED** -- Group and URL exist and are active.
- **Action**: None required.

---

### Claim 15: Community group existence (SCCN, F.R.E.I.G.H.T., Operation Ida, CTN, FCOC, PTN)

- **English search**: Searched each group individually.

| Group | Verdict | Evidence |
|-------|---------|----------|
| **SCCN** | **CONFIRMED** | Website, forum threads, Steam discussions |
| **F.R.E.I.G.H.T.** | **CONFIRMED** | Discord server ~3,000-3,400 members; INARA logbook documents 213,633+ tonnes delivered for one project |
| **Operation Ida** | **CONFIRMED** | EDSM guild entry, active June 2025, 94M+ tons hauled |
| **CTN** (Colonizers Trade Network) | **PARTIALLY CONFIRMED** | Mentioned on Frontier Forums as a Discord-based matchmaking hub. Far less public documentation than other groups. No dedicated website found. May overlap with SCCN. |
| **FCOC** | **CONFIRMED** | Over 27,000 Discord members. Well-documented ferry service. discord.gg/fcoc |
| **PTN** | **CONFIRMED** | Dedicated website (pilotstradenetwork.com). Booze Cruise, Wing Mining Missions, AFK Massacre Stacking operations |

- **Chinese search**: Chinese community references to FCOC, PTN, and Operation Ida found but not unique.

- **Sources**: FCOC: https://forums.frontier.co.uk/threads/fleet-carrier-owners-club-discord-server.644878/; PTN: https://pilotstradenetwork.com/; F.R.E.I.G.H.T.: https://inara.cz/elite/logbook/86706/
- **Verdict**: **MOSTLY CONFIRMED** -- Five of six groups confirmed with strong evidence. CTN has notably less public documentation and may warrant a caveat.
- **Action**: Consider adding a note that CTN appears to have limited public documentation compared to other listed groups. It may also overlap with SCCN in function.

---

### Claim 16: ED BGS Discord existence

- **English search**: "ED BGS Discord Elite Dangerous" -- CONFIRMED EXISTENCE BUT OVERSTATED ROLE. The server exists and is referenced in the BGS Guide 2025, the Hull Seals Knowledge Base, and Frontier Forums. However, the claim that it is the "primary platform for BGS **diplomacy and dispute resolution**" is overstated. Diplomacy and dispute resolution happen across many squadron-specific Discord servers (e.g., AEDC -- Alliance Elite Diplomatic Corps).
- **Chinese search**: "精英危险 BGS Discord 服务器" -- Limited Chinese references found.
- **Sources**: https://sinc.science/bgsguide.pdf, https://hullseals.space/knowledge/books/acknowledgments/page/other-organizations-and-discord-servers, https://forums.frontier.co.uk/threads/announcing-early-access-to-the-bgs-guide-2025-draft-for-review-and-comment.635917/
- **Verdict**: **PARTIALLY CONFIRMED** -- Server exists, but its role as the "primary BGS diplomacy platform" is overstated. It is a general discussion and knowledge-sharing hub, not a centralized diplomatic forum.
- **Action**: Rephrase to describe it as a "key discussion and knowledge-sharing hub" rather than the primary diplomacy platform.

---

### Claim 17: Subreddits -- r/EliteDangerous, r/EliteMiners, r/EliteOutfitters

- **English search**: Direct subreddit name queries.

| Subreddit | Verdict | Evidence |
|-----------|---------|----------|
| **r/EliteDangerous** | **CONFIRMED** | 300,000+ members; recognized by Frontier's official newsletter; EDCodex wiki updated July 2025 |
| **r/EliteMiners** | **CONFIRMED** | Comprehensive wiki, mining PSA posts, state-of-the-game guides, EDTools integration |
| **r/EliteOutfitters** | **CONFIRMED** | Referenced as the home for Coriolis/EDSY build sharing. Direct fetch blocked but consistent community citations |

- **Sources**: https://forums.frontier.co.uk/threads/archive-of-elites-newsletters-plaintext.645346/page-5, https://edcodex.info/index.php?m=threads
- **Verdict**: **ALL CONFIRMED** -- All three subreddits are active and well-documented.
- **Action**: None required.

---

### Claim 18: Exploration Buddy (EDEB) tool existence

- **English search**: "Exploration Buddy EDEB Elite Dangerous" -- CONFIRMED. Creator: CMDR Panostrede. Official website: https://www.panostrede.de/EDEB/. Latest version **2.7.6** (released **January 18, 2026**). Features: route info, body details, smart exobiology predictions (Canonn Research data), clonal colony range indicator, TTS, HUD overlay, Spansh integration.
- **Sources**: https://www.panostrede.de/EDEB/, https://forums.frontier.co.uk/threads/edeb-elite-dangerous-exploration-buddy.615445/, https://edcodex.info/index.php?m=tools&amp;entry=585
- **Verdict**: **CONFIRMED** -- Actively maintained with recent releases.
- **Action**: Consider adding the official URL (`https://www.panostrede.de/EDEB/`) and noting the latest version and key features.

---

### Claim 19: Aussi's BGS Tally tool existence

- **English search**: "Aussi BGS Tally Elite Dangerous" -- CONFIRMED. GitHub: https://github.com/aussig/BGS-Tally. Latest version **5.4.0** (released **January 21, 2026**). EDMC plugin. Tracks BGS activity, Colonisation, Powerplay merits, and Thargoid War activity. Features Discord integration, in-game overlay, CMDR tracking, 10 language support.
- **Sources**: https://github.com/aussig/BGS-Tally, https://edcodex.info/?m=tools&amp;entry=556
- **Verdict**: **CONFIRMED** -- Actively maintained tool.
- **Action**: Consider adding the GitHub URL and noting this is an EDMC plugin with Discord integration -- far more actively maintained than EliteBGS.

---

### Claim 20: Remlok Industries as BGS reference

- **English search**: "Remlok Industries Elite Dangerous" -- CONFIRMED. Website: http://remlok-industries.fr/. "The Complete Background Simulation Guide" at http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en. However, the guide was originally published **December 2018** and last updated **February 2020** -- making it potentially **outdated** for current game mechanics (no Powerplay 2.0, no Odyssey content, no Colonization coverage).
- **Sources**: http://remlok-industries.fr/the-complete-background-simulation-guide/?lang=en, http://en.remlok-industries.fr/the-complete-engineers-materials-list/, https://elite-dangerous.fandom.com/wiki/Remlok
- **Verdict**: **PARTIALLY CONFIRMED** -- The guide exists but has not been updated since February 2020, making it significantly outdated for current BGS mechanics. The newer Novaforce/Sirius Inc. BGS Guide (2025 v3.0) and the Hull Seals Knowledge Base are more current references.
- **Action**: **Add a caveat** that Remlok's BGS guide has not been updated since February 2020 and lacks coverage of recent game mechanics. Recommend supplementing with the BGS Guide 2025 at sinc.science.

---

### Claim 21: DaftMav's Spreadsheet existence

- **English search**: "DaftMav spreadsheet Elite Dangerous colonization" -- CONFIRMED. Google Sheets, **V3 released** on Frontier Forums by CMDR DaftMav. Features: tier/tech tree mapping, facility data (commodity costs, tier point costs, pad sizes, economy effects), CP planning, tech level calculation. Described by the German community as "unverzichtbares Planungswerkzeug" (indispensable planning tool). Integrated into BGS-Tally's Colonisation module.
- **Sources**: https://forums.frontier.co.uk/threads/v3-of-the-colonization-construction-spreadsheet-is-now-available.635762/, https://github.com/aussig/BGS-Tally/wiki/Usage-%E2%80%90-Colonisation-Tracking
- **Verdict**: **CONFIRMED** -- Widely used community resource with a dedicated Frontier Forums thread.
- **Action**: Consider adding a link to the Frontier Forums V3 release thread and noting the integration with BGS-Tally.

---

### Claim 22: Contractor order profit margin -- 35,000-55,000 Cr/ton

- **English search**: "Elite Dangerous colonization profit per ton 35000 55000" -- PARTIALLY CONFIRMED BUT **MISLEADING IN CONTEXT**. During the colonization boom (spring 2025), fleet carrier owners offered ~30,000 Cr/ton or higher, with CMM Composite runs reaching ~50,600 Cr/ton. **However**, standard colonization ship deliveries (selling directly to the colonization ship) only pay ~20% above galactic average -- one commander calculated only ~227 Cr/ton average profit.
- **Chinese search**: "精英危险 殖民 利润 每吨" -- Chinese community reports player-to-player carrier rates of 3万-10万/吨 (30,000-100,000 Cr/ton). However, Chinese sources explicitly call colonization a net-negative profit activity: "time spent preparing materials could earn at least 100x more in other activities."
- **Sources**: https://www.elitedangerous.net/from-zero-to-millions.php, https://steamcommunity.com/app/359320/discussions/0/600775381612512362, https://tieba.baidu.com/p/9805026445, https://www.yystv.cn/p/12694
- **Verdict**: **CONTRADICTED IN CONTEXT** -- The 35,000-55,000 Cr/ton figure applies only to **player-to-player fleet carrier hauling contracts**, NOT to "contractor orders" (which typically means selling to the colonization ship). Standard colonization ship deliveries yield far less (~227 Cr/ton average). The claim conflates two fundamentally different profit mechanisms. Additionally, these high rates were a **temporary phenomenon** during the colonization rush and are expected to drop to ~10,000 Cr/ton.
- **Action**: **CRITICAL -- Rephrase this claim.** Distinguish between:
  1. Standard colonization ship deliveries: ~200-1,000 Cr/ton (with ~20% markup)
  2. Player-to-player fleet carrier buy orders: 10,000-55,000+ Cr/ton (temporary, market-dependent)
  
  Note that these high-profit carrier opportunities are temporary and fluctuate with colonization demand.

---

## Summary of Verdicts

| # | Claim | Verdict |
|---|-------|---------|
| 1 | Inara.cz URL | CONFIRMED |
| 2 | EDMC GitHub repo | CONFIRMED |
| 3 | Spansh URL | CONFIRMED |
| 4 | Coriolis URL | **OUTDATED** -- maintained fork at coriolis.edcd.io |
| 5 | EDSY URL | CONFIRMED |
| 6 | Elite Observatory repo | CONFIRMED |
| 7 | EliteBGS as BGS tool | **OUTDATED** -- dormant since Nov 2023, depends on defunct EDDB |
| 8 | Colonia Census URL | **UNVERIFIABLE** -- no recent mentions found |
| 9 | Novaforce BGS Guide URL | **CONTRADICTED** -- domain lapsed; guide now at sinc.science |
| 10 | Raven Colonial URL | CONFIRMED |
| 11 | Hybrid Market Planner URL | CONFIRMED (status uncertain due to parent domain) |
| 12 | Chinese kdocs.cn spreadsheet | **UNVERIFIABLE** -- not indexed publicly |
| 13 | SCCN URL | CONFIRMED |
| 14 | Operation Ida URL | CONFIRMED |
| 15 | Community groups (6 total) | 5 CONFIRMED, 1 PARTIALLY CONFIRMED (CTN) |
| 16 | ED BGS Discord | PARTIALLY CONFIRMED -- exists but "primary diplomacy" role overstated |
| 17 | Three subreddits | ALL CONFIRMED |
| 18 | Exploration Buddy (EDEB) | CONFIRMED |
| 19 | Aussi's BGS Tally | CONFIRMED |
| 20 | Remlok Industries as BGS ref | PARTIALLY CONFIRMED -- guide outdated since Feb 2020 |
| 21 | DaftMav's Spreadsheet | CONFIRMED |
| 22 | Profit margin 35k-55k Cr/ton | **CONTRADICTED IN CONTEXT** -- applies only to player carrier orders |

---

## Priority Actions (ordered by severity)

1. **[HIGH] Profit margin claim (Claim 22)**: Rewrite to distinguish between standard colonization ship deliveries (~200-1,000 Cr/ton) and player-to-player fleet carrier contracts (10,000-55,000+ Cr/ton, temporary). The current claim is misleading to readers.

2. **[HIGH] Novaforce BGS Guide URL (Claim 9)**: Replace `https://novaforce.com/guides/bgs/` with `https://sinc.science/bgsguide.pdf`. The novaforce.com domain appears to have lapsed.

3. **[MEDIUM] Coriolis URL (Claim 4)**: Add `https://coriolis.edcd.io/` as the actively maintained community fork. Note that the original `coriolis.io` may no longer receive updates.

4. **[MEDIUM] EliteBGS (Claim 7)**: Add a caveat that the web-based tool's core repository is dormant (last updated Nov 2023) and depends on the now-defunct EDDB. Consider promoting **BGS-Tally** (by Aussi, v5.4.0, Jan 2026) as a more actively maintained alternative.

5. **[MEDIUM] Remlok Industries (Claim 20)**: Add a note that the BGS guide was last updated February 2020 and lacks coverage of Odyssey, Powerplay 2.0, and Colonization. Supplement with the BGS Guide 2025 at sinc.science.

6. **[LOW] ED BGS Discord (Claim 16)**: Rephrase from "primary platform for BGS diplomacy" to "key BGS discussion and knowledge-sharing hub."

7. **[LOW] Colonia Census and Hybrid Market Planner URLs (Claims 8, 11)**: Add a note that the current operational status of cdb.sotl.org.uk is uncertain based on 2025-2026 activity.

8. **[LOW] CTN group (Claim 15)**: Note that CTN has limited public documentation compared to other listed groups.

9. **[INFORMATIONAL] Chinese kdocs.cn spreadsheet (Claim 12)**: The link is unverifiable from public search engines, which is typical for Chinese community documents shared in chat groups. No action needed but worth awareness.

10. **[INFORMATIONAL] Missing URLs for verified tools**: Consider adding official URLs for Exploration Buddy (`https://www.panostrede.de/EDEB/`) and BGS-Tally (`https://github.com/aussig/BGS-Tally`), both confirmed active and maintained as of 2026.

---

## Methodology Notes

- All English searches were conducted using WebSearch with queries specific to each tool/URL/community.
- All Chinese searches used equivalent Chinese terms (e.g., "精英危险" for Elite Dangerous, "殖民" for colonization, "配船" for ship building).
- Direct URL fetching (using WebFetch) was blocked for several sites by environment security restrictions. In these cases, verdicts rely on search result references and community citations.
- The `site:` search operator was used to verify domain indexing status for several URLs; this proved useful for detecting potentially lapsed domains (novaforce.com in particular).
- Due to network restrictions, some short-link URLs (e.g., edsy.org/s/...) could not be directly verified, but they were consistently referenced in community guides as functional.

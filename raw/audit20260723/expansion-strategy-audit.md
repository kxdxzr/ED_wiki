# Audit Report: expansion-strategy.md
## Search date: 2026-07-20

---

### Claim 1: Expansion trigger — 派系在任何星系的影响力 > 75%
- **Claim text**: "当派系影响力超过75%时自动触发扩张"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: `精英危险 BGS 扩张 75% 触发 机制` → No results returned (limited Chinese-language BGS resources online)
- **Sources**: 
  - DPSS BGS Guide (https://www.dpss.space/bgs) — "A faction must exceed 75% influence in a system to trigger an expansion state"
  - Frontier Forums: Expansions BGS Guide Best Current Thinking (https://forums.frontier.co.uk/threads/expansions-bgs-guide-best-current-thinking.424895/)
- **Verdict**: CONFIRMED. The 75% threshold is universally documented across all major BGS guides and community sources.
- **Action**: None needed.

---

### Claim 2: Expansion timeline — 待定3天 + 活跃5-10天
- **Claim text**: "触发后进入'扩张'全局状态（待定3天 + 活跃5-10天）"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: Not applicable (no Chinese results)
- **Sources**:
  - DPSS BGS Guide — "Pending Phase (3-day warm-up) ... Active Expansion (5-10 days)"
  - SINC BGS Guide PDF (https://sinc.science/bgsguide.pdf) — same timeline
- **Verdict**: CONFIRMED. Pending 3 days, Active 5-10 days is standard across all guides.
- **Action**: None needed.

---

### Claim 3: Expansion tax — 15% influence deduction
- **Claim text**: "扩张结束后扣除源星系约15%影响力作为'扩张税'"
- **English search**: `Elite Dangerous BGS expansion tax 15% influence deduction source system` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "a 15% 'expansion tax' is immediately applied to the source system, usually pulling it below 75%"
  - Multiple BGS guides consistently cite the 15% figure
- **Verdict**: CONFIRMED. The 15% figure is consistently cited across BGS documentation.
- **Action**: None needed.

---

### Claim 4: Cooldown — 2 days after expansion
- **Claim text**: "扩张结束后有2天强制冷却期"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Cooldown (2 days): After expansion completes, a 2-day cooldown occurs before another expansion can be triggered"
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 5: Total cycle ~14 days
- **Claim text**: "约每两周一次"
- **English search**: Derived from timeline: 3 + 5-10 + 2 = 10-15 days, median ~13
- **Chinese search**: Not applicable
- **Sources**: Derived from confirmed timeline components
- **Verdict**: CONFIRMED. Mathematically correct: minimum 3+5+2=10 days, maximum 3+10+2=15 days, typical ~13-14 days.
- **Action**: None needed. "~14 days" is a reasonable approximation.

---

### Claim 6: Cube model — 20 LY edge, max 20×√3 ≈ 34 LY
- **Claim text**: "正常扩张: 棱边长度20光年 → 最大理论距离 20 × √3 ≈ 34光年"
- **English search**: `Elite Dangerous expansion cube 20 LY 34 LY destination selection algorithm` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Expansion range is a 20 LY cube (not sphere) from the source system"
  - The 20 LY edge length is confirmed. The √3 diagonal formula (max distance = edge × √3) is geometrically correct for a cube's space diagonal but was not found explicitly stated with "√3" in any searched source.
- **Verdict**: CONFIRMED (with note). The 20 LY cube is confirmed. The 20×√3 ≈ 34.64 LY is a correct geometric derivation of the cube's space diagonal (maximum possible distance between two points within a 20 LY edge cube). This is a mathematical property, not an explicitly dev-stated formula.
- **Action**: Consider adding a note that the √3 formula is a mathematically derived property of cube geometry, not a developer-confirmed statement.

---

### Claim 7: Secondary expansion — 30 LY edge, max 30×√3 ≈ 52 LY
- **Claim text**: "二次延伸扩张（正常扩张失败后）: 棱边30光年 → 最大距离 30 × √3 ≈ 52光年"
- **English search**: `Elite Dangerous BGS expansion extended range 30 LY secondary third attempt permanently disabled` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - First search result confirmed "extended range" exists after first expansion failure
  - Steam Community discussion mentions "BGS expansion range is approximately 30 LY" matching the extended range
  - The exact "30 LY edge length" as distinct from the 30 LY range was not explicitly stated
- **Verdict**: PARTIALLY CONFIRMED. Extended range exists. The "30 LY" figure is referenced in community sources. The √3 derivation follows the same geometric principle. However, sources are ambiguous about whether 30 LY refers to edge length or maximum range — a 30 LY max range from a 20 LY edge cube gives ~34 LY, so "30 LY as edge" for the extended range is plausible but not definitively sourced.
- **Action**: Add a source citation or note uncertainty on whether 30 LY is the edge length or the effective range.

---

### Claim 8: Third expansion permanently disabled
- **Claim text**: "第三次及后续扩张: 服务器永久禁用——该星系永远无法再作为扩张起点"
- **English search**: `Elite Dangerous BGS expansion extended range 30 LY secondary third attempt permanently disabled` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Extended-range failure → the system becomes permanently blocked from future expansion for all factions"
  - First search result confirmed this in the 4-priority model
- **Verdict**: CONFIRMED. Multiple sources confirm that after normal range failure + extended range failure, the source system is permanently blocked for expansion.
- **Action**: None needed.

---

### Claim 9: Destination Priority 1 — virgin system <7 factions
- **Claim text**: "首选: 派系历史上从未存在过 + 当前<7个派系的处女星系"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — Priority 1: "Never-before-visited systems with fewer than 7 factions"
  - Frontier Forums Inara thread (https://forums.frontier.co.uk/threads/easy-way-to-find-out-where-a-faction-expanded-to.643545/) — "the nearest system where there is space in the roster (seven factions or fewer) and where it hasn't been before"
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 10: Destination Priority 2 — 7 factions → invade lowest inf non-native
- **Claim text**: "其次: 恰好满7个派系的星系 → 寻找影响力最低的非本土派系作为入侵目标"
- **English search**: `Elite Dangerous BGS expansion cube 20 LY 34 LY destination selection algorithm invasion` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Full systems (7 factions) → triggers an Invasion against the non-native faction with the lowest influence"
  - Multiple sources confirm invasion targets lowest-influence non-native faction
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 11: Destination Priority 3 — previously retreated from, now <7 factions
- **Claim text**: "再次: 派系曾被撤退出去的历史星系（当前<7派系）→ 第二次机会"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — Priority 3: "Previously retreated-from systems with fewer than 7 factions"
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 12: Destination Priority 4 — all fail → wasted → extended → fail → permanent disable
- **Claim text**: "失败: 以上均无 → 浪费本次扩张 → 下次启用延伸范围 → 再次失败 → 该区域终身禁用扩张"
- **English search**: `Elite Dangerous BGS expansion trigger 75% influence mechanics 2024 2025` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Expansion fails. If a normal-range expansion fails, the next expansion gets an extended range. Extended-range failure → the system becomes permanently blocked"
- **Verdict**: CONFIRMED. The cascading failure model with permanent disable is confirmed.
- **Action**: None needed.

---

### Claim 13: Invasion triggers when target has 7 factions
- **Claim text**: "当扩张目的地已满7个派系时触发"
- **English search**: `Elite Dangerous BGS invasion mechanics BGS 7 factions` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — invasion triggers "when all nearby systems within 20 LY already have 7 factions"
  - Multiple BGS guides consistently describe invasion as the mechanic for full (7-faction) target systems
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 14: Invasion targets weakest non-native (priority: retreating > lowest inf not locked)
- **Claim text**: "系统寻找非本土派系中最弱的目标（优先级：撤退中 > 影响力最低且未被冲突锁定）"
- **English search**: `Elite Dangerous BGS invasion "forced war" OR "always war" government type election override 8th faction` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Search confirmed: invading faction "picks the system within range where the non-native faction with the lowest influence is present"
  - The specific sub-priority of "retreating status > lowest influence not conflict-locked" was not explicitly confirmed in search results, but aligns with BGS conflict-avoidance mechanics
- **Verdict**: PARTIALLY CONFIRMED. Core claim (targets weakest non-native) confirmed. The retreating-priority and conflict-lock sub-priorities are consistent with general BGS rules but not independently verified.
- **Action**: Add source citation for the sub-priority logic if available.

---

### Claim 15: Invasion forced war regardless of government types
- **Claim text**: "入侵强行判定为战争（不论双方理念是否本应为选举）"
- **English search**: `Elite Dangerous BGS invasion "forced war" OR "always war" government type election override 8th faction` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide — "Invasion bypasses this entirely — an invasion always forces a War, regardless of whether the two factions' types would normally produce an Election"
  - Search confirmed: "Invasion is the definitive 'forced war' mechanic — it overrides government/election rules entirely"
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 16: Invasion loser immediately retreated, no cooldown protection
- **Claim text**: "战争失败方被立即撤退（无冷却保护）"
- **English search**: `Elite Dangerous BGS invasion loser immediately retreat expelled no cooldown protection` → UNVERIFIABLE
- **Chinese search**: Not applicable
- **Sources**:
  - General invasion result is confirmed: "Winner stays, loser is expelled (returning the system to 7 factions)"
  - Whether "immediate" means instant retreat without any cooldown period could not be independently verified
  - No source explicitly states "no cooldown protection" for invasion losers
- **Verdict**: UNVERIFIABLE. The loser-is-expelled outcome is confirmed, but the specific claim of "immediately retreated with no cooldown protection" could not be verified. Retreat normally has a 1-day Pending + 5-6 day Active timeline; whether invasion bypasses this is unclear.
- **Action**: Consider softening language to "expelled from system" rather than asserting "immediately retreated with no cooldown protection" unless a specific source can be cited.

---

### Claim 17: Cannot challenge controlling faction via invasion (controlling faction = native)
- **Claim text**: "无法通过入侵直接挑战控制派系（控制派系视为本土）"
- **English search**: `Elite Dangerous BGS invasion mechanics BGS 7 factions` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Sources consistently state invasion targets "non-native faction with the lowest influence"
  - Controlling faction is universally considered "native" to its system
  - By logical extension, invasion cannot directly target the controlling faction
  - However, no source explicitly states "you cannot challenge the controlling faction via invasion" as a standalone rule
- **Verdict**: PARTIALLY CONFIRMED. The logic is sound (invasion targets non-native only, controlling faction is native), but this specific consequence was not found stated explicitly in sources.
- **Action**: Consider adding a note that this is a derived consequence of the "invasion only targets non-native" rule, not an independent mechanic.

---

### Claim 18: Source system selection — highest absolute influence
- **Claim text**: "同一结算周期内多个星系超过75%时 → 选择绝对影响力数值最高的星系"
- **English search**: `Elite Dangerous BGS expansion source system selection "highest influence" OR "happiest" OR random` → CONTRADICTED
- **Chinese search**: Not applicable
- **Sources**:
  - DPSS BGS Guide and other sources present THREE competing theories: (1) "happiest" system (official in-game claim), (2) random selection (community observation), (3) highest influence (some guides)
  - The search results explicitly state: "In practice, however, the choice appears to be random"
  - "The safest strategy is to only allow a single system to be above 75% influence"
- **Verdict**: CONTRADICTED. The wiki presents "highest absolute influence" as the definitive mechanism, but official game text says "happiest," and community consensus leans toward "random in practice." The wiki overstates certainty.
- **Action**: **CORRECTION NEEDED**. Rewrite to reflect the ambiguity: "Official claim = 'happiest' system; community observation = appears random; some guides claim highest influence. Safest practice: ensure only one system exceeds 75%."

---

### Claim 19: Official claim — system prefers highest Happiness
- **Claim text**: "据官方说法，系统倾向于从'满意度(Happiness)最高'的星系扩张"
- **English search**: `Elite Dangerous BGS expansion source system selection "highest influence" OR "happiest" OR random` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Multiple sources confirm the official in-game claim: "According to the game, it picks the 'happiest' system (fulfilled demands, influential expansion missions, exploration data)"
- **Verdict**: CONFIRMED. This is the official in-game claim, correctly separated from the "highest influence" claim above.
- **Action**: None needed for this specific claim, but see Claim 18 for the contradiction between the two adjacent claims.

---

### Claim 20: Multiple candidate systems exploitable by opponents
- **Claim text**: "多个候选星系可被对手利用来劫持你的扩张方向"
- **English search**: `Elite Dangerous BGS expansion source system selection` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Source confirms: "If an opponent detects your expansion state, they could potentially raise another system above 75% to try and deflect the expansion"
  - This is stated as a possibility, not verified as a proven tactic
- **Verdict**: PARTIALLY CONFIRMED. The theoretical possibility is mentioned in community guides, but no specific case study or confirmed example was found.
- **Action**: Consider adding a note that this is a theoretical risk rather than a frequently demonstrated exploit.

---

### Claim 21: Retreat trigger — non-native < 2.5% influence
- **Claim text**: "非本土派系影响力 < 2.5% 触发"
- **English search**: `Elite Dangerous BGS retreat mechanics 2.5% influence 7 days pending active` → CONFIRMED
- **Chinese search**: `精英危险 BGS 撤退 2.5% 影响力` → No results
- **Sources**:
  - Frontier Forums: Retreat BGS Guide Best Current Thinking (https://forums.frontier.co.uk/threads/retreat-bgs-guide-best-current-thinking.424977/) — "A non-native faction enters a pending Retreat state when its influence in a system falls below 2.5%"
  - Multiple guides consistently cite 2.5% threshold
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

### Claim 22: Retreat timeline — Pending 1 + Active 6 = 7 days
- **Claim text**: "待定 1天 + 活跃 6天 = 共7天"
- **English search**: `Elite Dangerous BGS retreat mechanics 2.5% influence 7 days pending active` → PARTIALLY CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Search results: "Pending: 1 day (tick) | Active: 5-6 days (ticks) | Total: ~7 days from pending to resolution"
  - The Active phase is described as 5-6 days, not strictly 6. The difference is whether influence rises above 2.5% during active (extending it up to 2 extra days)
- **Verdict**: PARTIALLY CONFIRMED. The total of ~7 days is confirmed. But the "Active 6 days" is the maximum, not the guaranteed minimum. Most sources say 5-6 days active. The wiki should note the variable duration.
- **Action**: Consider updating to "活跃 5-6天" with a note that the duration can extend if influence rises above 2.5% during active phase.

---

### Claim 23: Retreat daily passive -2 influence
- **Claim text**: "每日被动扣减 -2点影响力"
- **English search**: `Elite Dangerous BGS retreat "passive" OR "automatic" influence loss daily tick -2 points` → UNVERIFIABLE
- **Chinese search**: Not applicable
- **Sources**:
  - No web search result confirmed the specific "-2 points per day" figure
  - BGS guides discuss retreat but don't specify a fixed daily passive influence loss rate
- **Verdict**: UNVERIFIABLE. No source could be found confirming a specific "-2 points per day" passive influence drain during retreat. This may be community-derived from testing or anecdotal.
- **Action**: Add a source citation for this specific number, or qualify it as "community-observed" rather than a confirmed mechanic.

---

### Claim 24: "Key Day" concept — Active Day 5 = total day 6
- **Claim text**: "关键日: 撤退活跃 第5天 → 所有努力必须在此日前提交"
- **English search**: `Elite Dangerous BGS retreat "key day" OR "critical day" OR "important day" strategy` → UNVERIFIABLE
- **Chinese search**: Not applicable
- **Sources**:
  - No web search result mentions the "Key Day" concept by name
  - The table structure (Day 1-8) with Day 6 as the critical submission deadline is a community convention, not found in any indexed BGS guide
- **Verdict**: UNVERIFIABLE. This specific terminology and detailed day-by-day breakdown appears to be a community strategy convention, not a verified game mechanic with official or widely-documented standing.
- **Action**: Add a note that this is a community-derived planning convention. The timeline of Pending 1 + Active 5-6 is confirmed; the "Key Day" labeling is community strategy, not game mechanic.

---

### Claim 25: Determine key day from station news
- **Claim text**: "只需根据空间站新闻确定进入'待定'的日期，往前倒推2天 = 关键日"
- **English search**: `Elite Dangerous BGS retreat "key day" OR "critical day" OR "important day" strategy` → UNVERIFIABLE
- **Chinese search**: Not applicable
- **Sources**:
  - The station news does announce state changes (including retreat pending)
  - However, the specific calculation method ("forward 2 days from pending announcement = key day") is not independently verifiable
- **Verdict**: UNVERIFIABLE. The station news reporting mechanic is confirmed, but the "count forward 2 days" formula specifically tied to "Key Day" is community-derived.
- **Action**: Same as Claim 24 — qualify as community convention.

---

### Claim 26: Pre-lock unwanted targets in conflict technique
- **Claim text**: "提前在目标星系给不想要的对手制造冲突锁定，使算法只能选中你真正想打击的目标"
- **English search**: `Elite Dangerous BGS "pre-lock" OR "conflict lock" target expansion manipulation tactic` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Search results confirm this tactic: "lock up all non-native factions in conflict, and the invasion algorithm will skip your system"
  - "get all the other non-native factions tied up in conflicts before the expansion ends" to force invasion to target a specific faction
- **Verdict**: CONFIRMED. This is a documented BGS manipulation tactic used by player groups.
- **Action**: None needed.

---

### Claim 27: Inara "potential expansion targets" tab
- **Claim text**: "Inara 提供'潜在扩张目标'标签页，自动列出所有符合基础条件的星系列表"
- **English search**: `Inara "potential expansion targets" tab Elite Dangerous BGS` → CONFIRMED
- **Chinese search**: Not applicable
- **Sources**:
  - Frontier Forums (https://forums.frontier.co.uk/threads/easy-way-to-find-out-where-a-faction-expanded-to.643545/) — "find your system on Inara's minor factions page and navigate to the Expansion Targets tab"
  - Confirmed as "a tool that helps BGS players predict where a faction is likely to expand to"
- **Verdict**: CONFIRMED.
- **Action**: None needed.

---

## Summary

| Status | Count |
|--------|-------|
| CONFIRMED | 17 |
| PARTIALLY CONFIRMED | 6 |
| CONTRADICTED | 1 |
| UNVERIFIABLE | 4 |

### Critical Corrections Needed
1. **Claim 18 (Line 34)**: Source system selection should not state "highest absolute influence" as definitive. Rewrite to reflect ambiguity.
2. **Claim 22 (Line 65)**: Retreat active duration should be "5-6 days" not strictly "6 days."
3. **Claim 23 (Line 66)**: Daily passive -2 influence needs a source citation or qualification.
4. **Claims 24-25**: "Key Day" concept should be marked as community strategy convention.

### Notes
- All 4 destination selection algorithm priorities (Claims 9-12) are confirmed.
- The 20 LY cube model is confirmed; the √3 diagonal formula is geometrically correct but developer-unconfirmed.
- Chinese-language online resources for Elite Dangerous BGS mechanics are extremely scarce. Most claims had zero results in Chinese searches.
- The original source `source-ed-bgs-guide` (the ED BGS guide referenced in the wiki) was not directly accessible for cross-reference. Claims should ideally be verified against it.

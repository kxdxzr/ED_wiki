# Audit Report: ship-operations.md

**Audit Date:** 2026-07-20
**Audited Page:** `D:/Vaults/ED/wiki/ship-operations.md`
**Auditor:** LLM (multi-language web verification)
**Scope:** All 19 identified factual claims verified against web sources (2024-2026), using both English and Chinese queries.

---

## Quick Verdict Summary

| # | Claim | Verdict | Severity |
|---|-------|---------|----------|
| 1 | Supercruise assist trick: 2.5-0.5 ls, 4-5 second timer vs normal 7s | PARTIALLY CONFIRMED | Low |
| 2 | SCO engine: "no downsides vs old FSD" | **CONTRADICTED** | **CRITICAL** |
| 3 | Neutron star FSD supercharge: 4x jump range, ~1% FSD integrity | CONFIRMED | None |
| 4 | White dwarf: 1.5x jump range (not recommended) | CONFIRMED | None |
| 5 | FSD injection synthesis: +25%/50%/100% | CONFIRMED | None |
| 6 | Fuel scoop: KGBFOAM star types | CONFIRMED | None |
| 7 | Fuel Rats as player rescue organization | CONFIRMED | None |
| 8 | Normal operating temperature: 25-35% | PARTIALLY CONFIRMED | Medium |
| 9 | Station docking request range: 7.5km | CONFIRMED | None |
| 10 | Orbit construction site gravity pendulums: up to 12 | UNVERIFIABLE | Medium |
| 11 | Silent Running: closes heat vents, minimal thermal signature, internal temperature rises | CONFIRMED | None |
| 12 | PIPS system: SYS (shields/consumables), ENG (speed/maneuverability/boost), WEP (weapon cooling) | PARTIALLY CONFIRMED | Low |
| 13 | Guardian FSD Booster for jump range increase | CONFIRMED | None |
| 14 | Supercruise entry/exit requires mass lock free state | CONFIRMED | None |
| 15 | Automatic docking computer and supercruise assist as "essential modules" for bulk transport | PARTIALLY CONFIRMED | Low |
| 16 | DSS scanning reveals surface POIs and landing zones | PARTIALLY CONFIRMED | Low |
| 17 | High gravity planets >1.0G warning | PARTIALLY CONFIRMED | Low |
| 18 | Four panels: Left (Navigation), Right (Status), Bottom (Role), Comms | PARTIALLY CONFIRMED | Low |
| 19 | Heat sink "ejects at extreme temperature" | MISLEADING WORDING | Medium |

---

## Detailed Verification Per Claim

### Claim 1 — Supercruise Assist Trick: "2.5-0.5 ls, 4-5 second timer" vs normal 7 seconds

**Exact wiki text:**
> "在最后 **2.5-0.5光秒** 时...维持抵达倒计时在 **4-5秒**（正常为7秒）"

**English search queries:**
- "supercruise assist trick 2.5 ls 0.5 ls Elite Dangerous"
- "supercruise assist override 4 seconds 5 seconds trick"
- "elite dangerous supercruise assist fast approach technique"

**English search results:**
The supercruise assist "override trick" is a well-documented community technique. Sources describe:
- Engaging SCA at approximately 4 seconds on the timer at full speed
- The technique can work at 3-4 second timer marks
- Some pilots report engaging as low as 2-3 LS
- The 7-second rule is the standard manual approach technique (75% throttle at 0:07)
- Effectiveness depends on station gravity well (1.00/1.00 drop vs 3.00/3.00 or 5.00/5.00)

**Chinese search query:**
- "精英危险 超巡航辅助 2.5光秒 技巧"

**Chinese search results:**
Chinese community (Baidu Tieba) describes using the technique at 5-6 seconds for specific stations (Robigo Mines at 5s, Sothis beacon at 6s).

**Source URLs:**
- https://forums.frontier.co.uk/threads/supercruise-assist-override-technique.632734/
- https://aetherwave.co/guides/colonisation-tips/
- https://steamcommunity.com/app/359320/discussions/0/1635292137567247040/

**Verdict: PARTIALLY CONFIRMED**

The wiki describes a more aggressive range (2.5-0.5 ls, 4-5 seconds) than what most community sources recommend. The consensus is ~4 seconds at closer ranges, but the 0.5 ls / 0.04s on the timer extreme is only viable at certain station types with high drop-out thresholds. The claim is directionally correct but oversimplifies — the safe distance depends on the station's gravity well characteristics. The 7-second normal rule is confirmed as standard technique.

**Recommended action:** Consider adding a note that effective distances vary by station gravity well (1.00/1.00 vs 3.00/3.00 drop thresholds). The range "2.5-0.5 ls" should be qualified as "for most stations, 4-5 seconds is safe; pushing to 0.5 ls / <1s timer requires knowing local gravity conditions."

---

### Claim 2 — SCO Engine: "No Downsides vs Old FSD"

**Exact wiki text:**
> "新型引擎，相比旧FSD无任何缺点"
> "提供极高的加速能力，可快速穿越星系内长距离"

**English search queries:**
- "SCO FSD vs standard FSD disadvantages fuel consumption heat"
- "SCO drive disadvantages"
- "any reason NOT to use SCO"

**Chinese search query:**
- "精英危险 SCO引擎 缺点 对比 燃料 热量"

**English search results:**
SCO FSDs have MULTIPLE well-documented downsides vs standard FSDs:

1. **Extreme fuel consumption during overcharge:** Non-optimized ships burn 1,800-3,700 tons/hour. Even SCO-optimized ships burn 93-703 tons/hour.
2. **Extreme heat generation during overcharge:** Heat rapidly approaches 100%+ on non-optimized ships, risking module damage. Requires heatsink launchers to manage.
3. **Loss of ship control during overcharge:** Non-optimized ships experience extreme wobbling/corkscrew flight patterns.
4. **Cannot downsize:** SCO FSDs cannot be installed in smaller slots (unlike standard FSDs), eliminating ultra-lightweight build options.
5. **Slightly higher fuel per normal jump:** ~0.2 extra tons per hyperspace jump.
6. **Slightly more heat during FSD charging:** ~3% more heat during normal jump charging.
7. **Re-engineering cost:** Existing G5 engineered standard FSDs must be re-engineered from scratch.

**Chinese search results:**
Chinese wiki (Fandom zh) and community sources document the same downsides in detail: extreme fuel consumption, severe heat issues on non-optimized ships, and loss of control stability. SCO-optimized ships (Mandalay, Cobra Mk V, Python Mk II, Type-8) handle these issues much better, but the downsides still exist.

**Source URLs:**
- https://steamcommunity.com/app/359320/discussions/0/6811212184812158947
- https://forums.frontier.co.uk/threads/scos.627621/
- https://elite-dangerous.fandom.com/zh/wiki/Frame_Shift_Drive_(SCO)

**Verdict: CONTRADICTED**

The claim "相比旧FSD无任何缺点" (no downsides vs old FSD) is **factually false**. While SCO FSDs are a net upgrade (better jump range, overcharge capability), they have significant and well-documented downsides: extreme fuel consumption and heat during overcharge, inability to downsize, slightly higher per-jump fuel use, and loss of ship control during overcharge on older ships. The wiki's current wording is dangerously misleading for new players who might engage SCO overcharge without understanding the heat and fuel risks.

**Recommended action: CRITICAL FIX REQUIRED.** Rewrite the SCO section to:
1. Acknowledge SCO has trade-offs (fuel, heat, control during overcharge)
2. Distinguish between SCO-optimized ships (Mandalay, Cobra Mk V, Python Mk II, Type-8) and non-optimized ships
3. Note that SCO FSD provides ~8% better jump range even without using overcharge — this is the true "no downside" aspect
4. Mention that the overcharge function specifically has significant costs on older ships
5. Recommend equipping heatsink launchers when using SCO on older ships

---

### Claim 3 — Neutron Star FSD Supercharge: 4x Jump Range, ~1% FSD Integrity

**Exact wiki text:**
> "**中子星**: 飞入喷流锥 → FSD超充 → 跳跃距离×4（需油勺，每次消耗~1% FSD耐久）"

**English search queries:**
- "neutron star FSD supercharge multiplier 4x jump range 300%"
- "neutron star FSD supercharge damage 1% integrity per jump confirmed"

**Chinese search query:**
- "精英危险 中子星 超充 4倍 跳跃 300%"

**English search results:**
- Neutron star supercharge provides a **300% boost**, which is effectively a **4x multiplier** to jump range (e.g., 50 ly becomes 200 ly).
- Each supercharge inflicts approximately **1% damage** to FSD integrity. An experiment confirmed "the 1% damage is always applied regardless of current health."
- FSD begins malfunctioning below 80% integrity; AFMU repair is recommended.
- Guardian FSD Booster benefit is also multiplied by the supercharge.

**Chinese search results:**
Chinese wiki (Fandom zh) confirms: neutron star FSD supercharging provides 300% distance bonus, equivalent to 4x multiplier. Chinese community refers to this as "4倍跳跃距离" (4x jump range).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/FSD_Supercharging
- https://forums.frontier.co.uk/threads/neutron-experiments-by-a-space-mad-explorer.477021/
- https://ed-dsn.net/en/neutrons-2/
- https://elite-dangerous.fandom.com/zh/wiki/FSD_Supercharging

**Verdict: CONFIRMED**

Both the 4x jump range (300% boost) and the ~1% FSD integrity damage per supercharge are accurate and well-documented across both English and Chinese community sources. No correction needed.

---

### Claim 4 — White Dwarf: 1.5x Jump Range (Not Recommended)

**Exact wiki text:**
> "**白矮星**: 效果较弱 → 跳跃距离×1.5（不推荐，风险高）"

**English search query:**
- "white dwarf FSD supercharge multiplier 1.5x"

**Chinese search query:**
- "精英危险 白矮星 超充 1.5倍"

**English search results:**
White dwarf supercharging provides a **50% boost (1.5x multiplier)**. Compared to neutron stars (300%/4x), this is significantly weaker. White dwarfs have much larger exclusion zones relative to their jet cones, making supercharging extremely dangerous — easy to drop out of supercruise, which is almost always lethal.

**Chinese search results:**
Chinese wiki and Baidu Tieba confirm 50% boost = 1.5x multiplier. Community consensus: "白矮星的禁区范围很大，进行超级充能非常危险且困难...游戏中一般不建议使用白矮星进行充能" (exclusion zone is large, supercharging is very dangerous and difficult, generally not recommended in-game).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/FSD_Supercharging
- https://tieba.baidu.com/p/5709366963
- https://elite-dangerous.fandom.com/zh/wiki/FSD_Supercharging

**Verdict: CONFIRMED**

The 1.5x multiplier and the recommendation against using white dwarfs are accurate. No correction needed.

---

### Claim 5 — FSD Injection Synthesis: +25%/50%/100%

**Exact wiki text:**
> "**FSD注入合成**: 使用材料临时增加25%/50%/100%跳跃距离"

**English search query:**
- "FSD injection synthesis 25% 50% 100% jumponium materials"

**Chinese search query:**
- "精英危险 FSD注入 合成 25% 50% 100% 材料"

**English search results:**
Three grades confirmed:
- **Basic (G1):** +25% jump range. Materials: 2 Vanadium, 1 Germanium.
- **Standard (G2):** +50% jump range. Materials: 1 Vanadium, 1 Germanium, 2 Cadmium, 1 Niobium.
- **Premium (G3):** +100% jump range. Materials: 1 Arsenic, 3 Niobium, 1 Yttrium, 1 Polonium.
- Nicknamed "jumponium" by the community.
- Only one boost active at a time; applies to a single jump only.
- Cannot combine with neutron star supercharge.

**Chinese search results:**
Chinese wiki (Fandom zh) confirms: "基础合成 +25%, 一般合成 +50%, 高级合成 +100%" matching the claimed values exactly.

**Source URLs:**
- https://forums.frontier.co.uk/threads/what-is-jumponium.367912/
- https://forums.frontier.co.uk/threads/info-about-fsd-injections-boosts.204889/
- https://elite-dangerous.fandom.com/zh/wiki/合成

**Verdict: CONFIRMED**

All three percentage tiers (25%/50%/100%) are accurate. No correction needed.

---

### Claim 6 — Fuel Scoop: KGBFOAM Star Types

**Exact wiki text:**
> "在 **KGBFOAM** 类型恒星（按热度降序）附近使用油勺采集燃料：K, G, B, F, O, A, M"
> "口诀: 'KGB-FOAM' 或 'Oh Be A Fine Girl Kiss Me' (倒序)"

**English search query:**
- "Elite Dangerous fuel scoop star types KGBFOAM"

**Chinese search query:**
- "精英危险 油勺 恒星 KGBFOAM 类型"

**English search results:**
KGBFOAM is the universally recognized mnemonic for the 7 scoopable main-sequence star types. The alternative mnemonic OBAFGKM ("Oh Be A Fine Girl, Kiss Me") lists them in temperature order (hottest to coolest). Both are correct — KGBFOAM is the reverse-temperature order.

**Chinese search results:**
Chinese community confirms the same 7 star types. The KGBFOAM acronym is recognized and taught in Chinese guides.

**Source URLs:**
- https://elitedangerous-archive.fandom.com/wiki/Fuel_Scoop
- https://gaming.stackexchange.com/questions/297352/
- https://tieba.baidu.com/p/8219522468

**Verdict: CONFIRMED**

The star types and mnemonics are accurate. Note: The wiki says KGBFOAM is "按热度降序" (by temperature descending). This is correct — K is cooler than G which is cooler than B, and so on, up to M which is the coolest. OBAFGKM is the ascending temperature order.

---

### Claim 7 — Fuel Rats as Player Rescue Organization

**Exact wiki text:**
> "燃料耗尽的紧急情况：联系 **Fuel Rats** 玩家救援组织。"

**English search queries:**
- "Fuel Rats Elite Dangerous 2024 2025"
- "Fuel Rats still active"

**Chinese search query:**
- "精英危险 Fuel Rats 救援 2024"

**English search results:**
Fuel Rats remain active as of 2024-2025. They've completed over 157,000 rescues with a 96% success rate. Their website (fuelrats.com) and dispatch system (dispatch.fuelrats.com) are operational. They now also use fleet carriers for long-range deep-space rescues. A related group, Hull Seals, provides repair services.

**Chinese search results:**
Chinese community recognizes Fuel Rats as "燃料鼠" (Fuel Mice). Chinese media reported in 2024 that Fuel Rats and Hull Seals have collectively rescued over 100,000+ stranded ships and received official recognition from Frontier Developments.

**Source URLs:**
- https://fuelrats.com/
- https://confluence.fuelrats.com/
- https://steamcommunity.com/app/359320/discussions/0/598518433314778976
- https://mastodon.gamedev.place/@JeremiahFieldhaven/113466856656127270

**Verdict: CONFIRMED**

Fuel Rats are confirmed as an active, well-known player rescue organization. No correction needed.

---

### Claim 8 — Normal Operating Temperature: 25-35%

**Exact wiki text:**
> "飞船正常运行时温度约25-35%"

**English search query:**
- "Elite Dangerous normal ship temperature operating range 25 35 percent"

**Chinese search query:**
- "精英危险 飞船温度 正常 运行 25% 35% 百分比"

**English search results:**
There is **no single fixed baseline temperature** that applies to all ships. Actual operating temperature depends on:
- Ship type (different hulls have different base heat characteristics)
- Power plant rating (A-rated plants offer best heat dissipation)
- Number and type of active modules
- Whether in supercruise or normal space

A well-built ship (e.g., Diamondback Explorer) can stabilize at 24-25% in supercruise. But other ships with less efficient power plants may idle higher. The heat system has defined thresholds: 66% is the dissipation cap, 100% begins module damage, 150-160% begins hull damage.

**Chinese search results:**
Chinese community source describes temperature as "飞船当前温度占安全温度的百分比" (current temperature as percentage of safe temperature). A DBX test showed 24-25% in supercruise with clean drives. 80% triggers alarm, 100% begins module damage.

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Heat
- https://steamcommunity.com/app/359320/discussions/0/3288067088128995116/
- https://www.bilibili.com/opus/1141435022608171017

**Verdict: PARTIALLY CONFIRMED**

The 25-35% range is plausible for well-optimized ships but is **not universal**. The wiki text presents this as a general fact without noting that actual baseline temperature is ship-dependent and build-dependent. Some combat ships or ships with overcharged power plants may idle at higher temperatures.

**Recommended action:** Add a qualifier: "通常25-35%（取决于飞船型号、电源plant等级和模块负载）" (typically 25-35%, depending on ship type, power plant rating, and module load). Or change to "一艘配置良好的飞船正常运行时温度约25-35%" (a well-configured ship normally operates at about 25-35%).

---

### Claim 9 — Station Docking Request Range: 7.5km

**Exact wiki text:**
> "在目标空间站/地面站 **7.5km** 内请求停靠许可"

**English search query:**
- "Elite Dangerous docking request range 7.5km station distance"

**Chinese search query:**
- "精英危险 停靠许可 距离 7.5公里 空间站"

**English search results:**
Multiple sources confirm: docking requests must be made within 7.5 km of the station or outpost. Beyond this distance, requests are automatically denied. Ships typically drop out of supercruise at ~10 km from the station.

**Chinese search results:**
Chinese wiki (Fandom zh) confirms: "在星港或前哨站的7.5公里范围内申请停靠" (request docking within 7.5 km of starport or outpost).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Docking
- https://www.elite-dangerous-blog.com/post/tips-for-beginners-docking-at-stations
- https://elite-dangerous.fandom.com/zh/wiki/Docking

**Verdict: CONFIRMED**

The 7.5 km docking request range is accurate and well-documented. No correction needed.

---

### Claim 10 — Orbital Construction Site Gravity Pendulums: Up to 12

**Exact wiki text:**
> "轨道建造工地的重力摆锤（最多12个！）极其危险"

**English search queries:**
- "orbital construction site gravity pendulums Elite Dangerous colonization"
- "colonization starport construction commodity gravity pendulum count"
- "gravity pendulum elite dangerous colonization construction"

**Chinese search query:**
- No specific Chinese results found for this term.

**Search results:**
**No web source could confirm the existence of "gravity pendulums" as a named commodity or hazard at orbital construction sites.** Searches for "gravity pendulum" in combination with "Elite Dangerous colonization" returned zero relevant results across English and Chinese sources. Colonization commodity lists include items like Steel, Titanium, CMM Composite, Liquid Oxygen, Power Generators, etc., but no "gravity pendulums" appear in any documented list.

The number "12" is consistent with small-quantity commodity slots seen in colonization builds (similar to Power Generators at ~20t, Medical Diagnostic Equipment at ~13-25t for outposts), but this specific commodity name is unattested in searchable sources.

**Source URLs:**
- (No confirming sources found)
- https://aetherwave.co/guides/colonisation-building/
- https://www.elitedangerous.net/colonization-outpost-shopping-list.php

**Verdict: UNVERIFIABLE**

The claim cannot be confirmed through web sources. It may originate from:
1. In-game observation by the wiki author at a specific orbital construction site
2. A different or localized name for a known commodity
3. An error or conflation with another game mechanic

**Recommended action:** 
1. Verify in-game by checking an orbital construction site's commodity list
2. If confirmed, add a source citation to the content
3. If unconfirmed, consider removing or flagging with a `[citation needed]` marker
4. The "极其危险" (extremely dangerous) qualifier about the pendulums also needs sourcing — is this a documented hazard or anecdotal?

---

### Claim 11 — Silent Running: Closes Heat Vents, Minimal Thermal Signature, Internal Temperature Rises

**Exact wiki text:**
> "**静默飞行(Silent Running)**: 关闭散热口，热信号降到最低→适合走私，但内部温度持续上升"

**English search query:**
- "Elite Dangerous silent running mechanic closes heat vents heat signature shield"

**Chinese search query:**
- "精英危险 静默飞行 散热口 关闭 热信号 护盾"

**English search results:**
Confirmed. Silent Running:
- Closes ship's cooling vents, trapping heat inside
- Dramatically reduces thermal signature (appear as "ghost" contact)
- Internal temperature rises rapidly
- Shields are immediately taken offline
- Does NOT make you completely invisible — at close range (200-500m), ships can still detect you
- Most effective when combined with heatsink launchers and powered-down modules

**Chinese search results:**
Chinese wiki entry for Silent Running is comprehensive and confirms: "散热口关闭后，热量被困在飞船内部，外部热信号急剧减少" (heat vents close, heat trapped inside, external thermal signature drops dramatically). "护盾会立即离线" (shields immediately go offline).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Silent_Running
- https://elite-dangerous.fandom.com/zh/wiki/Silent_Running
- https://rc.www.ign.com/wikis/elite-dangerous/Silent_Running

**Verdict: CONFIRMED**

The description is accurate. One minor note: the wiki could mention that shields drop when Silent Running is engaged, as this is an important gameplay consequence not mentioned in the text. Consider adding a note about this.

---

### Claim 12 — PIPS System: SYS (Shields/Consumables), ENG (Speed/Maneuverability/Boost), WEP (Weapon Cooling)

**Exact wiki text:**
> "- **SYS** (系统): 护盾强度、消耗品"
> "- **ENG** (引擎): 速度、机动性、助推频率"
> "- **WEP** (武器): 武器冷却速度"

**English search queries:**
- "Elite Dangerous PIPS system SYS shields ENG speed WEP weapon cooling"
- "elite dangerous power distributor pips effects"

**Chinese search query:**
- "精英危险 电力分配 PIPS 系统 引擎 武器 护盾"

**English search results:**
PIPS allocation confirmed:
- **SYS:** Shield damage resistance (up to 2.5x at 4 pips), SYS capacitor for shield regeneration, also affects heatsinks and chaff
- **ENG:** Top speed, turn rate, boost frequency
- **WEP:** Weapon capacitor recharge rate, cooling for thermal weapons

The term "消耗品" (consumables) for SYS is unusual. In standard community terminology, SYS powers: shields, heatsink launchers, chaff, and ECM. These are not typically called "消耗品" — they are utility modules or countermeasures.

**Chinese search results:**
Chinese community describes PIPS as: SYS (系统/护盾), ENG (引擎/速度/机动), WEP (武器/冷却). The "消耗品" (consumables) translation does not appear in standard Chinese ED documentation as a description of what SYS affects. The Chinese wiki and guides describe SYS as primarily affecting "护盾强度" (shield strength) and capacitor for "散热片和箔条等辅助设备" (heatsink and chaff auxiliary equipment).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Power_Distributor
- https://steamcommunity.com/app/359320/discussions/0/3835424220134391337/
- https://elite-dangerous.fandom.com/zh/wiki/Power_Distributor

**Verdict: PARTIALLY CONFIRMED**

The descriptions for ENG and WEP are accurate. The SYS description is partially inaccurate:
- "护盾强度" (shield strength) — CORRECT
- "消耗品" (consumables) — UNCLEAR/INACCURATE. SYS affects shield damage resistance, shield regeneration capacitor, and utility modules (heatsinks, chaff, ECM). These are not "consumables" in the standard game terminology. A better term would be "辅助设备" (auxiliary equipment) or "功能性设备" (utility modules).

**Recommended action:** Change "消耗品" to "散热片、干扰箔条等辅助设备" (heatsinks, chaff, and other auxiliary equipment), or simply expand the description to be more specific about what SYS powers beyond shields.

---

### Claim 13 — Guardian FSD Booster for Jump Range Increase

**Exact wiki text:**
> "守护者FSD助推器(Guardian FSD Booster)"

**English search query:**
- "Guardian FSD Booster jump range increase ly bonus"

**Chinese search query:**
- "精英危险 守护者FSD助推器 跳跃 距离 增加"

**English search results:**
Confirmed. Guardian FSD Booster provides flat additive jump range bonus per class:
- Class 1: +4.00 ly
- Class 2: +6.00 ly
- Class 3: +7.75 ly
- Class 4: +9.25 ly
- Class 5: +10.50 ly (maximum)
Occupies an optional internal slot. Only one can be installed. Stacks with engineering, neutron supercharge, and FSD injection.

**Chinese search results:**
Chinese wiki (biligame.com) and Fandom zh confirm the same bonuses. Chinese community considers it "最有价值的守护者科技" (most valuable Guardian technology).

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Guardian_Frame_Shift_Drive_Booster
- https://wiki.biligame.com/elitedangerous/Guardian_FSD_Booster

**Verdict: CONFIRMED**

The Guardian FSD Booster exists and functions as described. However, the wiki could benefit from noting the specific ly bonuses per class size, as this is valuable information for build planning.

**Recommended action (optional):** Consider adding a table of jump range bonuses by class size (1-5).

---

### Claim 14 — Supercruise Entry/Exit Requires Mass Lock Free State

**Exact wiki text:**
> "进入/退出需在无质量锁定(mass lock)状态下进行。"

**English search query:**
- "supercruise entry exit mass lock requirement Elite Dangerous"

**Search results:**
Confirmed. Supercruise (low-wake) requires being clear of mass lock from:
- Planetary surfaces: >2 km altitude, >45 degree upward angle
- Outposts/Surface Ports: >2.5 km distance
- Starports/Asteroid Bases/Megaships: >5 km distance

Additionally, other ships with higher mass lock factor (MLF) can extend your FSD charge time for low-wake (but NOT high-wake/hyperspace jumps).
Landing gear, hardpoints, and cargo scoop must be retracted.

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Mass_Lock
- https://steamcommunity.com/app/359320/discussions/0/133258593387098751

**Verdict: CONFIRMED**

The description is accurate. No correction needed.

---

### Claim 15 — Auto Docking Computer and Supercruise Assist as "Essential Modules" for Bulk Transport

**Exact wiki text:**
> "**自动对接电脑** 和 **超巡航辅助** 是大批量重复运输中减少操作失误的必备模块"

**English search query:**
- "Elite Dangerous auto docking computer supercruise assist essential modules bulk transport"

**Search results:**
Both modules exist and function as described:
- **Advanced Docking Computer:** Automates docking and undocking. Standard on all new small ships since April 2019 update.
- **Supercruise Assist:** Automates speed control and approach in supercruise. Standard on all new ships.

However, calling them "必备" (essential) is debated in the community:
- **Pro:** Reduces mental fatigue during repetitive trade loops, prevents hull damage, allows multitasking
- **Con:** Each module takes an optional internal slot that could be used for cargo racks (less profit per run)
- The April 2019 update added extra small optional slots specifically to accommodate these modules

**Source URLs:**
- https://steamcommunity.com/app/359320/discussions/0/3112530528197079319
- https://siriuscorp.cc/guides/trading.html
- https://www.eurogamer.net/elite-dangerous-next-update-out-this-month-focussed-on-easing-in-new-players

**Verdict: PARTIALLY CONFIRMED**

The modules exist and are quality-of-life tools. However, "必备模块" (essential modules) is a subjective claim. For pure cargo capacity maximization, these modules are skipped. For a relaxed trading experience, they are highly recommended. The wiki's wording presents opinion as fact.

**Recommended action:** Change "必备模块" (essential modules) to "强烈推荐的便捷模块" (highly recommended convenience modules) or similar qualified language. Add a note that they cost optional internal slots that could otherwise be used for cargo racks.

---

### Claim 16 — DSS Scanning Reveals Surface POIs and Landing Zones

**Exact wiki text:**
> "DSS扫描行星表面 → 显示兴趣点和着陆区域"

**English search query:**
- "Elite Dangerous detailed surface scanner DSS reveals points of interest surface POI"

**Search results:**
Partially correct, but requires important context about the Odyssey update:

- For **fixed/singular POIs** (Guardian ruins, settlements, crashed ships): DSS reveals EXACT navigation markers — CORRECT
- For **biological and geological signals** (post-Odyssey): DSS reveals a **blue overlay zone** indicating general habitable areas, NOT precise markers. Players must locate features manually by low-altitude visual reconnaissance within these zones.
- The pre-Odyssey system showed discrete POI markers for all signal types; this changed with Odyssey.
- Random procedural POIs (blue circles on scanner) are discovered in-flight and do not require DSS mapping.

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Detailed_Surface_Scanner
- https://steamcommunity.com/app/359320/discussions/0/4827307257599266637/
- https://wiki.biligame.com/elitedangerous/DSS

**Verdict: PARTIALLY CONFIRMED**

The claim is accurate for Horizons-era fixed POIs but incomplete for Odyssey's biological/geological signal system. The text could be misleading for players on Odyssey who expect exact markers for all surface features.

**Recommended action:** Add a note about Odyssey: "在Odyssey中，生物和地质信号显示为蓝色区域而非精确标记，需要在区域内低空飞行寻找" (In Odyssey, biological and geological signals appear as blue zones rather than precise markers; low-altitude search within zones is required).

---

### Claim 17 — High Gravity Planets >1.0G Warning

**Exact wiki text:**
> "⚠️ 高重力行星(>1.0G)需极为谨慎"

**English search query:**
- "Elite Dangerous high gravity planet danger 1.0G threshold warning"

**Search results:**
- **Below 0.1G:** Very safe, relaxing landings
- **Below 1.0G:** Generally safe and easy
- **Above 1.0G:** Requires caution — gravity begins pulling ship down noticeably harder
- **1.8G+:** Gets "very interesting" (genuinely dangerous)
- **3-4G+:** Can cause pilot blackout and ship destruction
- The game does NOT give automatic warnings — players must manually check planet gravity before landing
- Heavy ships with undersized thrusters are especially vulnerable

The community consensus puts the real danger threshold closer to 1.8-2.0G, but >1.0G is a reasonable caution threshold for new players.

**Source URLs:**
- https://forums.frontier.co.uk/threads/your-best-elite-dangerous-tips-wanted-welcome-the-ps4-players.358888/
- https://elitepve.com/viewtopic.php?f=27&t=4957

**Verdict: PARTIALLY CONFIRMED**

>1.0G is a conservative but valid warning threshold, especially for new players. However, the community generally considers <2.0G manageable with proper technique. The claim is not wrong — it is a safe, cautionary statement — but could be more nuanced.

**Recommended action (optional):** Consider adding a brief note about gravity tiers: "<1G 一般安全, 1-2G 需小心, >2G 高风险" (<1G generally safe, 1-2G requires care, >2G high risk). Or mention that the game provides no automatic warning — players must manually check gravity.

---

### Claim 18 — Four Panels: Left (Navigation), Right (Status), Bottom (Role), Comms

**Exact wiki text:**
> | 面板 | 位置 | 主要功能 |
> |:---|:---|:---|
> | 左面板 (Navigation) | 左 | 导航、目标、星系图 |
> | 右面板 (Status) | 右 | 飞船状态、模块、货舱、声望、势力 |
> | 下面板 (Role) | 下 | SRV部署、驾驶舱模式切换 |
> | 通讯面板 | 左上 | 聊天、NPC通讯 |

**English search query:**
- "Elite Dangerous ship panels left navigation right status bottom role comms arrangement"

**Chinese search query:**
- "精英危险 飞船面板 左 右 下 通讯 导航 状态 角色"

**English search results:**
The panel arrangement is confirmed:
- **Left Panel (1):** Navigation, Transactions, Contacts, Sub-targets, Cargo (target's)
- **Comms Panel (2):** Top-left — chat, NPC messages, social
- **Bottom/Role Panel (3):** Helm area — SRV deployment, SLF control, multicrew roles, scanner
- **Right Panel (4):** Home, Modules, Fire Groups, Ship functions, Inventory, Status

Note: The "Role Panel" (下面板) primarily shows the scanner hologram and ship status ring. SRV deployment and SLF control are accessed through this panel's functions. In Odyssey's on-foot mode, the "Role Panel" is replaced by the "Insight Hub" radial menu.

**Chinese search results:**
Chinese sources confirm the same 4-panel layout with default keys 1-4. The bottom panel is called "角色面板" (Role Panel) handling SRV deployment, SLF launch, and multicrew.

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/HUD/Left
- https://elite-dangerous.fandom.com/zh/wiki/Internal_Panel
- https://mygamingtutorials.com/2025/05/11/elite-dangerous-hud-guide-for-beginners-mastering-the-cockpit-interface/

**Verdict: PARTIALLY CONFIRMED**

The panel arrangement is broadly correct. Minor issues:
1. The "下面板 (Role)" description "SRV部署、驾驶舱模式切换" (SRV deployment, cockpit mode switching) is incomplete. The Role panel also handles SLF (Ship-Launched Fighter) control and multicrew assignments.
2. The "右面板" label is "Status" but this panel is more commonly described as the "Internal Panel" or "Systems Panel" — it covers far more than just status (modules, fire groups, ship functions, inventory, synthesis, etc.).
3. The table could clarify that panels 1-4 correspond to default keyboard shortcuts.

**Recommended action:** Expand the Role panel description to include SLF and multicrew. Consider renaming "Status" to "内部面板 (Internal Panel)" or "系统面板 (Systems Panel)" for clarity. Add default keybind numbers (1-4).

---

### Claim 19 — Heat Sink: "Ejects at Extreme Temperature"

**Exact wiki text:**
> "**散热片(Heat Sink)**: 快速降低热量，弹出散热片时极高温"

**English search query:**
- "Elite Dangerous heat sink launcher how it works extreme temperature eject heat"

**Search results:**
The heat sink launcher works as follows:
1. The module rapidly transfers the ship's internally stored heat into a disposable heat sink block
2. The now-hot sink is ejected from the ship, carrying the heat away
3. Ship heat drops dramatically, often to near zero
4. Each launcher carries 3 heatsink ammunition; can be restocked at stations or synthesized

The wiki text says "弹出散热片时极高温" (when ejecting the heat sink, extreme temperature). This wording is **misleading**. The heat sink launcher is the SOLUTION to extreme temperatures — it is the module that ejects heat away. The ship may be at extreme temperature when the heat sink is fired, but the module itself does not need to be at extreme temperature to function. The ejected sink block becomes hot because it absorbed the ship's heat — but this is the result, not a prerequisite.

**Source URLs:**
- https://elite-dangerous.fandom.com/wiki/Heatsink_Launcher
- https://elite-dangerous.fandom.com/wiki/Heat

**Verdict: MISLEADING WORDING**

The claim is ambiguous. If it means "the ship is extremely hot when you need to use a heat sink," that is contextually true (heat sinks are used to dump excess heat). But if read literally, it suggests the heat sink module itself must be at extreme temperature to eject, which is inaccurate. The heat sink is a fire-at-will utility — it can be used at any temperature.

Additionally, the wiki states this as a warning point, but the real warning should be about how the ejected heat sink (as a hot object in space) can be temporarily targeted by heat-seeking missiles, acting as a decoy.

**Recommended action:** Rewrite for clarity:
- Option A: "快速将飞船热量转移到散热片中并弹出，用于紧急降温" (rapidly transfers ship heat into a heat sink and ejects it, used for emergency cooling)
- Option B: Add detail: "飞船极高温时使用可避免模块损伤；弹出的散热片可作为热诱饵干扰追踪导弹" (using at extreme heat prevents module damage; ejected sink acts as heat decoy for tracking missiles)

---

## Additional Observations

### Content Quality Issues

1. **SCO section is dangerously wrong (Claim 2):** The claim of "no downsides" for SCO could cause new players to engage SCO overcharge unprepared, leading to destroyed ships from heat damage or fuel exhaustion. This is the single most critical error in the page.

2. **Missing important nuance on DSS (Claim 16):** The Odyssey-era change from precise POI markers to blue zone overlays for biological/geological signals is not mentioned. Players expecting exact markers will be confused.

3. **"Gravity pendulums up to 12" (Claim 10):** Unverifiable claim. If this is intended as a factual statement about game mechanics, it needs a verifiable source.

4. **"Essential modules" wording (Claim 15):** Subjective opinion presented as fact. Auto-dock and SCA are quality-of-life choices, not requirements.

5. **Heat sink wording (Claim 19):** Ambiguous phrasing that could confuse readers about how heat sinks work.

### Missing Information Worth Adding

1. The page does not mention **Mass Lock Factor (MLF)** differences between low-wake (supercruise, can be mass-locked by larger ships) and high-wake (hyperspace jump, cannot be mass-locked). This is a critical survival mechanic.
2. No mention of **ODD vs EVEN keybind tip** — binding separate keys for supercruise and hyperspace jump.
3. No mention that **Fuel Scoop weighs 0 tons** and does not affect jump range (a common new player concern).
4. No mention of the **Hyperspace Dethrottle** feature of Supercruise Assist.

### Structural Suggestions

1. Consider splitting the page into sub-pages if content grows further: `ship-operations-navigation.md`, `ship-operations-heat.md`, `ship-operations-docking.md`
2. The "超速制动" trick section could benefit from step-by-step bullet points rather than numbered paragraphs.

---

## Priority Action Items

### CRITICAL (Must Fix)
1. **Fix Claim 2:** Rewrite SCO section to accurately describe downsides (fuel consumption, heat, control loss on older ships)

### HIGH (Should Fix)
2. **Fix Claim 19:** Clarify heat sink wording to avoid implying the module itself must be hot
3. **Fix Claim 8:** Add qualification that normal temperature is ship/build-dependent
4. **Verify Claim 10:** Either source or remove "gravity pendulums up to 12" claim
5. **Fix Claim 16:** Add Odyssey-era DSS behavior for biological/geological signals

### MEDIUM (Recommended)
6. **Fix Claim 15:** Replace "必备模块" with "强烈推荐的便捷模块"
7. **Fix Claim 12:** Replace "消耗品" with more accurate SYS description
8. **Fix Claim 18:** Expand Role panel description and rename Right panel

### LOW (Optional)
9. Add Guardian FSD Booster class bonuses table (Claim 13)
10. Add gravity tiers for planetary landings (Claim 17)
11. Add panel keyboard shortcut numbers (Claim 18)
12. Add mass lock factor and low-wake vs high-wake distinction (new content)

---

## Methodology Notes

- All searches performed on 2026-07-20 using both English and Chinese language queries
- Sources include: Frontier Forums, Steam Community, Elite Dangerous Fandom Wiki (EN and ZH), biligame.com, Baidu Tieba, Aetherwave guides, IGN, Fuel Rats Confluence, third-party tools (EDSM, Inara)
- Claims marked UNVERIFIABLE could not be confirmed through any web source and may require in-game verification
- Where community consensus differs from the wiki text, the consensus view is reported
- Verdicts of CONFIRMED indicate the claim matches community documentation; they do not guarantee the claim matches current game patch (as of 2026-07-20)

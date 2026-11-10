# Audit Report: engineering.md
## Search date: 2026-07-20

---

### Claim 1: Each module can be upgraded from G1 to G5 progressively
- **English search**: "Elite Dangerous engineering grades G1 to G5 progressive upgrade" → CONFIRMED
- **Chinese search**: "精英危险 工程改造 G1到G5 材料类型" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/2998799976083202895/
  - https://wiki.alioth.net/index.php?title=Elite:_Dangerous/Engineers&oldid=64333
  - https://wiki.biligame.com/elitedangerous/%E9%AD%94%E6%94%B9
- **Verdict**: CONFIRMED. Modules must be engineered sequentially from G1 through G5. You cannot skip grades.
- **Action**: None needed.

---

### Claim 2: Each grade consumes different material types (Raw/Manufactured/Encoded)
- **English search**: "Elite Dangerous engineering grades materials raw manufactured encoded" → PARTIALLY INACCURATE
- **Chinese search**: "精英危险 工程改造 G1到G5 材料类型" → PARTIALLY INACCURATE
- **Sources**:
  - https://wiki.biligame.com/elitedangerous/%E9%AD%94%E6%94%B9
  - https://elite-dangerous.fandom.com/zh-tw/wiki/%E6%9D%90%E6%96%99
  - https://forums.frontier.co.uk/threads/have-engineering-materials-quantities-changed.644881/
- **Verdict**: MISLEADING / PARTIALLY INACCURATE. The claim reads as if each grade corresponds to a different material type (G1=Raw, G2=Manufactured, G3=Encoded, etc.). This is incorrect. Raw, Manufactured, and Encoded are three parallel categories of materials that exist at all grades (though Raw materials only go up to G4). Each grade's recipes draw materials from ALL THREE categories — for example, a G1 upgrade might require both Raw and Manufactured materials. The three categories are "classes" of materials, not "per-grade" allocations.
- **Action**: Rewrite to clarify. Suggested text: "每个等级消耗不同稀有度的材料，材料分为三大类：原始(Raw)、制造(Manufactured)、编码(Encoded)。一个改造配方可能同时需要不同类别的材料。"

---

### Claim 3: G5 can be several times more effective than G1
- **English search**: "Elite Dangerous G5 several times more effective than G1 engineering" → CONFIRMED
- **Chinese search**: "精英危险 工程改造 G1到G5 效果提升" → CONFIRMED
- **Sources**:
  - https://wiki.biligame.com/elitedangerous/%E9%AD%94%E6%94%B9
  - https://steamcommunity.com/app/359320/discussions/0/2998799976083202895/
- **Verdict**: CONFIRMED. For example, FSD Increased Range G5 boosts jump range by ~50%+ compared to unengineered; G1 provides only a fraction of that. At G3, you get approximately 90% of G5's benefit at ~1% of the material cost.
- **Action**: None needed.

---

### Claim 4: Upgrade results have random ranges — same grade, different rolls
- **English search**: "Elite Dangerous engineering 2024 overhaul fixed rolls per grade" → OUTDATED
- **Chinese search**: "精英危险 工程改造 随机范围 2024" → OUTDATED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/2998799976083202895/
  - https://www.eprison.de/spiele/elite-dangerous/steam-news/5963413728353422199/2389/72820.html
  - https://steamcommunity.com/app/359320/discussions/0/4509877583652667355/
- **Verdict**: OUTDATED. As of the August 7, 2024 Type-8 Update (Patch 18.08), Frontier Developments completely removed RNG from ship engineering. Each grade now has a fixed, deterministic number of rolls:
  - G1: 1 roll
  - G2: 2 rolls
  - G3: 3 rolls
  - G4: 4 rolls
  - G5: 5 rolls (occasionally 6 based on engineer rank)
  
  Final stats are identical for the same blueprint and module. This was true in the pre-3.0 era (Engineering 1.0) but has been invalid since the 2024 overhaul.
- **Action**: REMOVE or UPDATE. Replace with: "改造进度已固定化（2024年8月更新后）：G1需1次、G2需2次、G3需3次、G4需4次、G5需5次。同一蓝图和模块的最终属性完全相同，不再有随机因素。"

---

### Claim 5: After reaching a certain grade, one special experimental effect can be attached
- **English search**: "Elite Dangerous engineering experimental effect one per module limit how to apply" → CONFIRMED
- **Chinese search**: "精英危险 实验效果 每个模块一个 FSD" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/595158249006757878
  - https://elite-dangerous.fandom.com/wiki/Experimental_Effect
  - https://steamcommunity.com/app/359320/discussions/0/595158831570425044/
- **Verdict**: CONFIRMED. A module must have at least Grade 1 engineering applied before you can add an experimental effect. The experimental can be added at G1 and persists through all subsequent grade upgrades.
- **Action**: None needed, though could add precision: experimental effects can be applied as early as G1 — no need to reach a higher grade first.

---

### Claim 6: Each module can only have ONE experimental effect
- **English search**: "Elite Dangerous engineering experimental effect one per module limit" → CONFIRMED
- **Chinese search**: "精英危险 实验效果 每个模块一个" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/595158249006757878
  - https://elite-dangerous.fandom.com/wiki/Experimental_Effect?oldid=118351
  - https://forums.frontier.co.uk/threads/experimental-effects.475372/
- **Verdict**: CONFIRMED. Applying a second experimental effect overwrites the first. The only exceptions are special pre-engineered modules from Community Goals or Human Tech Brokers, which may have multiple effects pre-built.
- **Action**: None needed.

---

### Claim 7: Experimental effects provide unique bonuses beyond numerical ranges (e.g. FSD "Mass Manager" reduces fuel use, heat dispersal)
- **English search**: "Elite Dangerous FSD Mass Manager reduces fuel consumption" → INACCURATE
- **Chinese search**: "精英危险 FSD 质量效应 燃料消耗" → INACCURATE
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4363502351656884654/
  - https://steamcommunity.com/app/359320/discussions/0/1696095261005809539/
  - https://elite-dangerous.fandom.com/wiki/Deep_Charge
  - https://steamcommunity.com/app/359320/discussions/0/595158831570425044/
- **Verdict**: INACCURATE in two ways:
  1. **Mass Manager does NOT "reduce fuel consumption"** (减少燃料消耗). It increases optimised mass by 4%, which gives more jump range per unit of fuel, but fuel consumption per jump remains at the baseline. It is Deep Charge (an alternative FSD experimental) that modifies fuel consumption — it INCREASES max fuel per jump by 10% in exchange for slightly more range on small FSDs.
  2. **"Heat dispersal" (热扩散) is NOT an FSD experimental effect.** Thermal Spread is an experimental for Power Plants and Thrusters, not for FSDs. The wiki text conflates unrelated effects into one example.
- **Action**: REWRITE this bullet. Suggested: "实验效果提供超出数值范围的独特加成。例如FSD的'质量效应'(Mass Manager)增加优化质量4%，在不额外消耗燃料的情况下提升跳跃距离。其他实验效果如护盾的'快速充能'(Fast Charge)、推进器的'拖动驱动'(Drag Drives)等，各提供独特的机制加成。"

---

### Claim 8: Increased Range G5 + Mass Manager experimental is highest priority
- **English search**: "Elite Dangerous FSD Increased Range G5 Mass Manager best engineering priority" → CONFIRMED
- **Chinese search**: "精英危险 FSD 工程改造 优先级" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/2650805212056040024/
  - https://steamcommunity.com/app/359320/discussions/0/595158831570425044/
- **Verdict**: CONFIRMED. This is the universal community consensus. Mass Manager is strictly better on Class 5+ FSDs. On Class 2-4 FSDs, Deep Charge gives marginally more single-jump range (<1%), but Mass Manager is still preferred for fuel efficiency.
- **Action**: None needed.

---

### Claim 9: FSD engineering is the first upgrade new players should pursue
- **English search**: "Elite Dangerous first engineering upgrade new player FSD" → CONFIRMED
- **Chinese search**: "精英危险 新手 第一个工程改造 FSD" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4331979689558786709/
  - https://forums.frontier.co.uk/threads/unlocked-felicity-farseer-and-now.532032/
- **Verdict**: CONFIRMED. FSD Increased Range is universally recommended as the first engineering unlock because it improves jump range, making all other activities (travel, trade, exploration, material gathering) more efficient.
- **Action**: None needed.

---

### Claim 10: Dirty Drives: greatly increases speed and maneuverability (slightly increases heat)
- **English search**: "Elite Dangerous Dirty Drives Drag Drives thrusters engineering heat speed" → CONFIRMED with nuance
- **Chinese search**: "精英危险 推进器 肮脏驱动 拖动驱动" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1730963192541411094/
  - https://elite-dangerous.fandom.com/wiki/Dirty_Thrusters
  - https://elite-dangerous.fandom.com/wiki/Drag_Drives
- **Verdict**: CONFIRMED, but the word "slightly" (轻微) may understate the heat increase. At G5, Dirty Drives add +40% to +100% thermal load. While manageable in most builds, this is not a trivial amount. The core claim — greatly increases speed at the cost of some heat — is correct.
- **Action**: Consider changing "轻微增加热负荷" to "明显增加热负荷" or "增加热负荷（但大多数飞船可管理）".

---

### Claim 11: Experimental: Drag Drives further increases speed
- **English search**: "Elite Dangerous Dirty Drives Drag Drives experimental effect" → CONFIRMED
- **Chinese search**: "精英危险 拖动驱动 Drag Drives 速度" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Drag_Drives
  - https://elite-dangerous.fandom.com/zh/wiki/Dirty_Thrusters
- **Verdict**: CONFIRMED. Drag Drives increases the optimal multiplier of thrusters, further boosting speed beyond the Dirty Drives blueprint alone.
- **Action**: None needed.

---

### Claim 12: Shield Generator: Thermal Resistant OR Reinforced
- **English search**: "Elite Dangerous shield generator Thermal Resistant Reinforced engineering" → CONFIRMED
- **Chinese search**: "精英危险 护盾生成器 热能抗性 增强低功率" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1728701877457986707/
  - https://forums.frontier.co.uk/threads/patching-shields-thermal-hole-on-gen-vs-booster.646194/
- **Verdict**: CONFIRMED. These are the two primary blueprints for shield generators. Thermal Resistant is preferred for bi-weave shields and PvE (patches the -20% thermal weakness); Reinforced is preferred for prismatic shields, PvP, and Thargoid combat (maximizes raw MJ).
- **Action**: None needed.

---

### Claim 13: Experimental: Fast Charge OR Hi-Cap
- **English search**: "Elite Dangerous shield Fast Charge Hi-Cap experimental" → CONFIRMED
- **Chinese search**: "精英危险 护盾生成器 快速充能 高容量" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Hi-Cap
  - https://elite-dangerous.fandom.com/wiki/Fast_Charge
  - https://steamcommunity.com/app/359320/discussions/0/2958293022017271542/
- **Verdict**: CONFIRMED. Fast Charge (+15% regen) is best for bi-weave shields in sustained PvE combat. Hi-Cap (+8.19% shield strength) is best for large A-rated or prismatic shields where raw HP matters more than recharge.
- **Action**: None needed.

---

### Claim 14: Charge Enhanced: comprehensively improves SYS/ENG/WEP recharge speed
- **English search**: "Elite Dangerous power distributor Charge Enhanced Super Conduits" → CONFIRMED
- **Chinese search**: "精英危险 动力分配器 充能增强" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/4363502774085031737/
  - https://www.edsm.net/cs/engineers/blueprint/id/10/name/The+Dweller/grade/5/
  - https://elitepve.com/viewtopic.php?f=5&t=8776
- **Verdict**: CONFIRMED. Charge Enhanced G5 provides +45% recharge rate to all three capacitors (SYS/ENG/WEP) with a -5% capacity penalty. This is widely considered the best all-around distributor blueprint.
- **Action**: None needed.

---

### Claim 15: Experimental: Super Conduits
- **English search**: "Elite Dangerous power distributor Super Conduits experimental" → CONFIRMED
- **Chinese search**: "精英危险 动力分配器 超充能 Super Conduits" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/2264691117431087298/
  - https://elitepve.com/viewtopic.php?f=5&t=8776
  - https://steamcommunity.com/app/359320/discussions/0/1694917906670621157/
- **Verdict**: CONFIRMED. Super Conduits provides an additional +5% WEP recharge, +4% ENG recharge, and +4% SYS recharge, with corresponding minor capacity reductions. It is the recommended experimental for Charge Enhanced distributors.
- **Action**: None needed.

---

### Claim 16: Common modifications: Overcharged, Efficient, Long Range
- **English search**: "Elite Dangerous weapon engineering Overcharged Efficient Long Range common modifications" → CONFIRMED
- **Chinese search**: "精英危险 武器 工程改造 过充 高效 长距离" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Overcharged_Weapon
  - https://steamcommunity.com/app/359320/discussions/0/4290313152622195979/
  - https://steamcommunity.com/app/359320/discussions/0/1728701877457698216/
- **Verdict**: CONFIRMED. These three are the most commonly discussed and recommended weapon modifications:
  - Overcharged: +70% damage at G5, higher distributor draw and heat
  - Efficient: +30% damage, -60% distributor draw and heat
  - Long Range: removes damage falloff entirely, extends max range to 6 km
- **Action**: None needed.

---

### Claim 17: Raw materials: obtained via SRV surface collection and mining
- **English search**: "Elite Dangerous material acquisition raw SRV mining" → CONFIRMED
- **Chinese search**: "精英危险 原始材料 SRV 采矿" → CONFIRMED
- **Sources**:
  - https://alex.balgavy.eu/org-roam/20220811115832-elite-dangerous-gathering-materials/
  - https://steamcommunity.com/app/359320/discussions/0/2918850377435435637/
  - https://elite-dangerous.fandom.com/zh-tw/wiki/%E6%9D%90%E6%96%99
- **Verdict**: CONFIRMED. Raw materials (elements like Antimony, Polonium, etc.) are obtained via:
  - SRV surface prospecting (shooting meteorites/outcrops and scooping fragments)
  - Crystal shard sites at specific biological signal locations
  - Laser mining asteroids (secondary source)
- **Action**: None needed.

---

### Claim 18: Manufactured materials: obtained from destroyed ship wrecks and signal sources
- **English search**: "Elite Dangerous manufactured materials wrecks signal sources acquisition" → CONFIRMED
- **Chinese search**: "精英危险 制造材料 残骸 信号源" → CONFIRMED
- **Sources**:
  - https://alex.balgavy.eu/org-roam/20220811115832-elite-dangerous-gathering-materials/
  - https://steamcommunity.com/app/359320/discussions/0/4638239688793077343/
  - http://en.remlok-industries.fr/the-complete-engineers-materials-list/
- **Verdict**: CONFIRMED. Manufactured materials are primarily obtained from:
  - High Grade Emissions (HGE) signal sources (most efficient for G5 materials)
  - Destroying ships in combat zones / RES
  - Dav's Hope surface outpost (Hyades Sector DR-V C2-23)
  - Combat Aftermath and Degraded Emissions signal sources
- **Action**: None needed.

---

### Claim 19: Encoded materials: obtained by scanning ships/beacons/settlement data points
- **English search**: "Elite Dangerous encoded materials scanning ships beacons data points" → CONFIRMED
- **Chinese search**: "精英危险 编码材料 扫描 飞船 信标" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Encoded_Materials
  - https://alex.balgavy.eu/org-roam/20220811115832-elite-dangerous-gathering-materials/
- **Verdict**: CONFIRMED. Encoded (data) materials are obtained from:
  - Scanning NPC ships in supercruise or at stations
  - Frame Shift Wake Scanner (scanning high wakes)
  - Jameson Crash Site data beacons (HIP 12099, planet 1 B) — most efficient
  - Planetary settlement data points via SRV
  - Private data beacons in signal sources
- **Action**: None needed.

---

### Claim 20: Material traders exchange same-type materials at ratios (e.g. 5:1 cross-grade)
- **English search**: "Elite Dangerous material trader exchange ratio 5:1 cross grade" → CONTRADICTED
- **Chinese search**: "精英危险 材料交易商 兑换比例 5:1" → CONTRADICTED
- **Sources**:
  - https://wiki.alioth.net/index.php?title=Elite:_Dangerous/Material_Trader&oldid=56793
  - https://www.thedetroitbureau.com/today-report/elite-dangerous-mastering-materials-traders-1767647818
  - https://wiki.biligame.com/elitedangerous/%E9%AD%94%E6%94%B9
- **Verdict**: CONTRADICTED. The claim states a "5:1" exchange ratio, but the actual ratio is **6:1** for upgrading within the same material category. The correct ratios are:
  - **Up 1 grade (same category): 6:1** (6 lower-grade → 1 higher-grade)
  - **Down 1 grade (same category): 1:3** (1 higher-grade → 3 lower-grade)
  - **Cross-category, same grade: 6:1**
  - **Cross-category, up 1 grade: 36:1**
  
  The ratio 5:1 does not appear anywhere in the material trader exchange system. This is a clear factual error.
- **Action**: CORRECT. Change "5:1的跨级交换比" to "6:1的跨级交换比" or more precisely: "同类别内每升一级需6个低级材料换1个高级材料（6:1），每降一级为1:3。"

---

### Claim 21: Three independent trader types (Raw/Manufactured/Encoded)
- **English search**: "Elite Dangerous material trader three types raw manufactured encoded" → CONFIRMED
- **Chinese search**: "精英危险 材料交易商 三种 原始 制造 编码" → CONFIRMED
- **Sources**:
  - https://wiki.alioth.net/index.php?title=Elite:_Dangerous/Material_Trader&oldid=56793
  - https://steamcommunity.com/app/359320/discussions/0/1694914735991765857/
- **Verdict**: CONFIRMED. There are three independent material trader types:
  - Raw Materials Trader (found in Extraction/Refinery economies)
  - Manufactured Materials Trader (found in Industrial economies)
  - Encoded Materials Trader (found in High Tech/Military economies)
  
  Each only trades materials within its own category.
- **Action**: None needed.

---

### Claim 22: "Player colonies currently CANNOT have material traders" (玩家殖民地目前无法拥有材料商人)
- **English search**: "Elite Dangerous colonization player built station material trader service" → CONFIRMED
- **Chinese search**: "精英危险 殖民地 材料商人 玩家殖民地" → CONFIRMED
- **Sources**:
  - https://www.elitedangerous.com/update-notes/4-2-2-0
  - https://www.elitedangerous.com/zh-Hant/%E6%9B%B4%E6%96%B0%E8%AA%AA%E6%98%8E/4-1-0-0
  - https://steamdb.info/patchnotes/20709049/
  - https://simulationdaily.com/news/elite-dangerous-dodec-update/
- **Verdict**: CONFIRMED. As of the Dodec Update (November 2025) and throughout the Colonisation Beta, Material Trader is not among the services available for player-colonized starports. The available services include: Commodities Market, Shipyard, Outfitting, Universal Cartographics, Vista Genomics, Black Market, Crew Lounge, Pioneer Supplies, and Human Tech Broker (via the Dodec Station variant). Material Trader remains NPC-station-exclusive.
- **Action**: None needed. The claim is current and correct as of the search date.

---

### Claim 23: Felicity Farseer: Exploration rank Scout+ + 1 Meta-Alloy
- **English search**: "Elite Dangerous Felicity Farseer unlock Scout rank Meta-Alloy" → CONFIRMED
- **Chinese search**: "精英危险 Felicity Farseer 解锁条件 探索 Scout Meta-Alloy" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Felicity_Farseer?oldid=118088
  - https://elite-dangerous.fandom.com/zh/wiki/Felicity_Farseer
  - https://wiki.biligame.com/elitedangerous/%E5%B7%A5%E7%A8%8B%E5%B8%88
- **Verdict**: CONFIRMED. Unlock requirements:
  1. Exploration rank Scout or higher (low rank, easily achieved through basic system scanning)
  2. Donate 1 unit of Meta-Alloy (purchasable at Darnielle's Progress, Maia system; or harvested from Thargoid barnacle sites)
  
  She is a "public knowledge" engineer — no introductory referral needed.
- **Action**: None needed.

---

### Claim 24: Elvira Martuuk: traveled 300ly+ from starting area
- **English search**: "Elite Dangerous Elvira Martuuk unlock travel 300 light years" → CONFIRMED (but incomplete)
- **Chinese search**: "精英危险 Elvira Martuuk 解锁条件 300光年" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Elvira_Martuuk?diff=88702&oldid=87766
  - https://wiki.alioth.net/index.php?title=Elite:_Dangerous/Engineers&oldid=56802
  - https://steamcommunity.com/app/359320/discussions/0/1710690018666551337/
- **Verdict**: CONFIRMED but INCOMPLETE. The meeting requirement is indeed travelling 300+ LY from the career start system. However, the actual UNLOCK (not just meeting) also requires donating **3 units of Soontill Relics** (purchasable at Cheranovsky City, Ngurii system). The table in the wiki page lists only the meeting requirement ("距起始区300ly以上旅行") and omits the unlock commodity cost. This is a partial omission.
- **Action**: Add the unlock commodity cost for consistency. Suggested: "距起始区300ly以上旅行 + 提供3个Soontill Relics"

---

### Claim 25: Tod "The Blaster" McQuinn: turn in 100k+ Cr bounties
- **English search**: "Elite Dangerous Tod McQuinn unlock 100k bounties" → CONFIRMED
- **Chinese search**: "精英危险 Tod McQuinn 解锁 赏金" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1750150829750006358/
  - https://elite-dangerous.fandom.com/zh/wiki/Tod_%22The_Blaster%22_Mcquinn
  - https://forums.frontier.co.uk/threads/tod-mcquinn-wont-take-my-bounty-vouchers.637948/
- **Verdict**: CONFIRMED. The unlock requirement is to donate 100,000 credits worth of bounty vouchers at his base (Trophy Camp, Wolf 397 system). The vouchers must be handed in personally at his base via the "Donate" button (not standard contacts), and you must be inside the hangar.
- **Action**: None needed.

---

### Claim 26: The Dweller: sell 5+ items on black market
- **English search**: "Elite Dangerous The Dweller 5 black market unlock" → PARTIALLY INACCURATE
- **Chinese search**: "精英危险 The Dweller 解锁 黑市 5件" → PARTIALLY INACCURATE
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1750150829750006358/
  - https://forums.frontier.co.uk/threads/small-tips-for-unlocking-all-engineers.315024/
- **Verdict**: PARTIALLY INACCURATE. The actual requirement is to deal with **5 different black markets** (i.e., at 5 different stations), not simply "sell 5 or more items on the black market" at any single location. The Chinese wiki text "在黑市卖出5件以上货物" (sell 5+ items on black market) could be satisfied at a single black market, which would not unlock The Dweller. The distinction matters for gameplay.
- **Action**: CORRECT. Change "在黑市卖出5件以上货物" to "在5个不同空间站的黑市进行交易" (deal with black markets at 5 different stations).

---

### Claim 27: Lei Cheung: traded at 50+ markets
- **English search**: "Elite Dangerous Lei Cheung 50 markets unlock" → CONFIRMED
- **Chinese search**: "精英危险 Lei Cheung 解锁 50个市场" → CONFIRMED
- **Sources**:
  - https://steamcommunity.com/app/359320/discussions/0/1750150829750006358/
  - https://forums.frontier.co.uk/threads/small-tips-for-unlocking-all-engineers.315024/
- **Verdict**: CONFIRMED. The requirement is having traded at 50 different markets. Note: Lei Cheung also requires The Dweller to be unlocked first (The Dweller provides the referral/introduction).
- **Action**: Optionally add the prerequisite note: "需先解锁The Dweller获取引荐".

---

### Claim 28: Hera Tani: Imperial rank Outsider+
- **English search**: "Elite Dangerous Hera Tani unlock Imperial rank Outsider" → CONFIRMED (but incomplete)
- **Chinese search**: "精英危险 Hera Tani 帝国军阶 Outsider" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Hera_Tani?oldid=154498
  - https://roguey.co.uk/elite-dangerous/engineers/browse/hera-tani/
  - https://steamcommunity.com/app/359320/discussions/0/2425614361139424818/
- **Verdict**: CONFIRMED for the meeting requirement, but INCOMPLETE. The full unlock path for Hera Tani is:
  1. Achieve Grade 3 access + 33% toward Grade 4 with **Liz Ryder** (discovery requirement)
  2. Imperial Navy rank of **Outsider** or higher (meeting requirement — triggers invitation)
  3. Donate **50 units of Kamitra Cigars** (from Hammel Terminal, Kamitra system)
  
  The wiki table only lists the Imperial rank. This is the most incomplete entry in the table.
- **Action**: ADD the full unlock path. Suggested: "帝国军阶Outsider以上 + 与Liz Ryder有G3以上改造关系 + 50个Kamitra Cigars"

---

### Claim 29: Professor Palin: G3-4 access with Marco Qwent
- **English search**: "Elite Dangerous Professor Palin Marco Qwent G3 access unlock" → CONFIRMED (but incomplete)
- **Chinese search**: "精英危险 Professor Palin 解锁 Marco Qwent" → CONFIRMED
- **Sources**:
  - https://www.roguey.co.uk/elite-dangerous/engineers/browse/chloe-sedesi/
  - https://munkjensen.net/wiki/index.php?title=Fox%27s_step-by-step_Guide_to_Unlocking_Engineers_Quickly&oldid=1397
  - https://forums.frontier.co.uk/threads/professor-palin-chloe-sedesi.544312/
- **Verdict**: CONFIRMED for the gating requirement, but INCOMPLETE. The full unlock path for Professor Palin is:
  1. Achieve Grade 3 access + 1/3 toward Grade 4 with **Marco Qwent** (discovery requirement)
  2. Travel at least **5,000 LY** from career start (meeting requirement)
  3. Donate **25 Sensor Fragments** (from Thargoid crash sites, e.g., HIP 17403 A 4 A)
  
  The wiki table only lists the Qwent access as the condition, missing the 5,000 LY travel and Sensor Fragment requirements.
- **Action**: Add missing requirements. Suggested: "与Marco Qwent有G3-4改造关系 + 距起始星系5000ly以上旅行 + 25个Sensor Fragments"

---

### Claim 30: Chloe Sedesi: G3-4 access with Marco Qwent
- **English search**: "Elite Dangerous Chloe Sedesi thruster grade 5 grade 3 engineering" → CONFIRMED (with correction on grade capability, but partially incomplete)
- **Chinese search**: "精英危险 Chloe Sedesi 工程师 解锁条件 推进器" → CONFIRMED
- **Sources**:
  - https://elite-dangerous.fandom.com/wiki/Chloe_Sedesi
  - https://www.roguey.co.uk/elite-dangerous/engineers/browse/chloe-sedesi/
  - https://elite-dangerous.fandom.com/zh/wiki/Chloe_Sedesi
  - https://forums.frontier.co.uk/threads/professor-palin-chloe-sedesi.544312/
- **Verdict**: CONFIRMED for the gating condition, but INCOMPLETE (same pattern as Palin). Full unlock:
  1. Achieve Grade 3 access + 1/3 toward Grade 4 with **Marco Qwent**
  2. Travel at least **5,000 LY** from career start
  3. Donate **25 Sensor Fragments**
  
  As for her engineering capability: Chloe Sedesi offers **Thrusters up to Grade 5** (all recipes including Dirty Drives, Clean Drives, Drive Strengthening) and FSD up to Grade 3. The wiki table correctly lists her as "推进器(G5)" — this part is accurate.
  
  She is located at Cinder Dock in the Witch Head Sector DL-Y d17 (Shenve) system, ~850+ LY from Sol — much farther than Palin in Arque. Most players unlock Palin as the primary G5 thruster engineer and only unlock Sedesi to pin a second blueprint.
- **Action**: Add missing requirements. Suggested: "与Marco Qwent有G3-4改造关系 + 距起始星系5000ly以上旅行 + 25个Sensor Fragments"

---

## Summary of Findings

### Confirmed (no action needed): 23 claims
Claims 1, 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 25, 27.

### Needs Correction: 7 claims

| # | Claim | Issue | Severity |
|---|-------|-------|----------|
| 2 | Each grade consumes different material types | Misleading — implies each grade maps to one material type; actually, all three categories span across grades | MEDIUM |
| 4 | Upgrade results have random ranges | **OUTDATED** — August 2024 overhaul removed all RNG; each grade now has fixed, deterministic rolls | HIGH |
| 7 | Mass Manager "reduces fuel use, heat dispersal" | **FACTUAL ERROR** — Mass Manager does NOT reduce fuel consumption (it increases optimised mass without extra fuel cost) and has nothing to do with heat dispersal | HIGH |
| 20 | Exchange ratio "5:1" | **FACTUAL ERROR** — actual ratio is 6:1 for same-category upgrade | HIGH |
| 24 | Elvira Martuuk: only 300ly travel listed | **INCOMPLETE** — missing 3 Soontill Relics unlock cost | LOW |
| 26 | The Dweller: "sell 5+ items" | **INACCURATE** — must be 5 different black markets, not just 5 items at any black market | MEDIUM |
| 28 | Hera Tani: only Imperial rank listed | **INCOMPLETE** — missing Liz Ryder prerequisite and Kamitra Cigars unlock cost | HIGH |
| 29 | Professor Palin: only Qwent access listed | **INCOMPLETE** — missing 5,000 LY travel and Sensor Fragments requirements | HIGH |
| 30 | Chloe Sedesi: only Qwent access listed | **INCOMPLETE** — missing 5,000 LY travel and Sensor Fragments requirements | HIGH |

### Critical Changes Required
1. **Remove the "random rolls" claim** (Claim 4) — completely obsolete after August 2024 overhaul
2. **Fix Mass Manager description** (Claim 7) — it does not reduce fuel, and heat dispersal is unrelated
3. **Fix exchange ratio** (Claim 20) — change 5:1 to 6:1
4. **Fix The Dweller requirement** (Claim 26) — 5 different black markets, not 5 items
5. **Complete incomplete engineer unlock conditions** (Claims 28, 29, 30) — add commodity costs and missing prerequisites

---
tags: [entity, fleet-carrier, ships, transport]
type: entity
---

# 舰队航母（Fleet Carrier）

## 概述

**Drake-Class Carrier**（Fleet Carrier，舰队航母），由 Brewer Corporation 制造，是玩家可拥有的最大飞船。可跨越 500 光年携带整个舰队和 25,000 吨货物——本质上是一个**可移动的空间站**。

| 属性 | 数值 |
|------|------|
| 购买价格 | **50亿 Cr** |
| 停机坪 | 16个 (8大/4中/4小) |
| 货舱容量 | 25,000 吨 |
| Tritium 油箱 | 1,000 吨 |
| 最大跳跃距离 | 500 光年/跳 |
| Tritium 消耗 | ~0.25 吨/光年（随航母质量——已装服务和货物——变化） |
| 跳跃机制 | 15分钟 FSD 充能倒计时 + 5分钟冷却；**倒计时开始后只有前约 5 分钟能取消**（T-10:00 起跳跃锁定，无法取消），取消入口在航母导航面板的 `Cancel Carrier Jump` |
| 最低维护费 | ~500万 Cr/周（仅核心服务） |
| 全配维护费 | ~3335万 Cr/周（11项可选服务全部激活） |
| 退役条件 | 欠费 >2.5亿 Cr → 自动退役（退还50亿 - 费用。低于1.5亿欠费=全额退还） |
| 推荐存款 | **60-70亿 Cr**（50亿购买 + 服务安装 + Tritium + 维护缓冲。部分指挥官推荐7-10亿） |
| 购买地点 | 舰队航母 Vendor 站点（Kepler Gateway/Kruger 60、Macdonald Settlement/Alcor、Jaques Station/Colonia等） |

---

## 核心服务（始终激活）

航母自带三项核心服务，由 500万 Cr/周的基础维护费覆盖：

| 服务 | 负责人 | 功能 |
|------|--------|------|
| **Bridge Crew** | Deck Officer | 运营航母 |
| **Commodity Trading** | Commodity Trader | 买卖商品；设置含中介费(Finder's Fee)的采购订单 |
| **Tritium Depot** | Tritium Dealer | 管理 Tritium 燃料库存；访客可捐赠燃料 |

---

## 可选服务完整列表

| 服务 | 大厅NPC | 安装费 (Cr) | 激活维护(周) | 暂停维护(周) | 占用货舱 |
|------|---------|------------|------------|------------|---------|
| **Refuel Station** | Fuel Supervisor | 4,000万 | 150万 | 75万 | 500 t |
| **Repair Crews** | Head Mechanic | 5,000万 | 150万 | 75万 | 180 t |
| **Armoury** | Chief Armourer | 9,500万 | 150万 | 75万 | 250 t |
| **兑换办公室（Redemption Office）** | Office Liaison | 1.5亿 | 185万 | 85万 | 100 t |
| **Shipyard** | Shipyard Manager | 2.5亿 | 650万 | 180万 | 3,000 t |
| **Outfitting** | Outfitting Manager | 2.5亿 | 500万 | 150万 | 1,750 t |
| **安全仓库（Secure Warehouse）** | Fence | 1.65亿 | 200万 | 125万 | 250 t |
| **寰宇制图（Universal Cartographics）** | Stellar Cartographer | 1.5亿 | 185万 | 70万 | 120 t |
| **Concourse Bar** | Bartender | 2亿 | 175万 | 125万 | 250 t |
| **Vista Genomics** | Exobiologist | 1.5亿 | 150万 | 70万 | 120 t |
| **Pioneer Supplies** | Equipment Trader | 2.5亿 | 500万 | 150万 | 200 t |

### 服务功能详解

**Advanced Maintenance（补给/维修/弹药）** — 几乎必装的三件套：
- **Refuel Station**：为停靠飞船补充燃料
- **Repair Crews**：维修停靠飞船的船体
- **Armoury**：补充弹药 + 购买 Limpets

**兑换办公室**：兑现**战斗债券、赏金券、贸易红利、势力玩法薪资和 Codex 凭证**。25% 手续费（Office Liaison 与航母银行各分）。

**Shipyard**：访客可**买卖/存储/转移飞船**。船主本人**无需此服务**即可存储/转移自己的船。通过主题**飞船包**(Ship Packs) 备货——已备飞船占用等于其质量的货舱空间。安装 Shipyard 同时在大厅添加 **Inter Astra** 柜台。

**Outfitting**：访客可买卖/存储/转移模块。船主本人**无需此服务**即可管理自己的模块。通过**模块包**(Module Packs) 备货。

**安全仓库**：通过 Fence 买卖**被盗/非法商品**。25% 手续费。

**寰宇制图（Universal Cartographics）**：出售**探索/星系扫描数据**。25% 手续费。UC 和Vista 基因学**不使用关税系统**（Odyssey Update 11 起可单独设置）。

**Concourse Bar (Bartender)**：买卖 **Odyssey 材料**（套装/武器工程材料）。

**Vista 基因学（Vista Genomics，Exobiologist）**：登记和兑现用基因采样器收集的**外星生物学基因样本**。

**Pioneer Supplies**：购买/出售/升级**手持武器、套装和消耗品**。

---

## 航母大厅 (Concourse)

Odyssey Update 11（2022年3月）添加了可步行进入的航母内部空间：

- 主大厅和机库走廊
- **指挥甲板(Command Deck)**——舰主/Wing 专属区域
- **座位区**——跳跃期间安全停留
- 可选供应商柜台：Bar、Vista 基因学、Pioneer Supplies、Inter Astra (随Shipyard)
- 可通过 舰队航母 Livery 自定义**大厅主题**

---

## 运营管理

### 服务管理
- 安装/卸载/暂停服务须在 **舰队航母 Administration** 星系进行（Inara 搜索）
- **暂停**减少维护但船员仍留舰（保留费降低）；彻底取消维护只能**卸载**
- **卸载退款**：手动**卸载（Uninstall）**可选服务可退还**全额安装费（100%）**，但**不含此前已付的维护费**；想再用需按现价重装。**暂停（Suspend）不退款**，只降低周维护费。准备退役航母前应先在服务管理星系卸载服务并清空库存——社区多次实测不卸载就拿不回服务费用。
- 服务占用航母的 25,000 吨货舱容量

### 航母计算工具（维护费 / 氚耗 / 购买成本）

| 工具 | 网址 | 功能 |
|:---|:---|:---|
| **NEWP Fleet Carrier Calculator** | https://newp.io/fc-calculator | 选服务（激活/暂停/关闭）、每周跳跃次数与距离、货舱货物与油箱氚量 → 购买成本、周维护费、每跳氚耗、航母存款可撑多久；纯前端计算、可分享链接。氚耗估算公式 `5 + 距离 × (25,000 + 货物 + 油箱氚) ÷ 200,000`（向上取整），服务即使暂停仍计入质量。服务数值于 2026-10-21 核对 |
| **Wanderer's Toolbox Fleet Carrier Calculator** | https://wanderer-toolbox.com/useful-tools/fleet-carrier-calculator | 个人/中队航母，服务三态 + 每周跳跃，含月/年/3 年/5 年长期维护预算 |
| **PTN Carrier Calculator** | https://pilotstradenetwork.com/tools/carrier-calculator | 个人/中队航母总价、周/月/年维护费与跳跃成本 |
| **cmdralexxxa Fleet Carrier Calculator** | https://cmdralexxxa.github.io/carriercostcalc | 简洁版：服务三态、总价/周维护/剩余货舱 |
| **Spansh Fleet Carrier Router** | https://spansh.co.uk/fleet-carrier | 整条航线的逐跳氚耗与沿途补给规划，不是成本计算器 |
| **游戏内 Codex** | Commander → Stats → Fleet Carriers | 真实周账单（核心 + 可选服务 + 跳跃费），以游戏内数值为准 |

> **注意**：CMDRs Toolbox（原含 FCC 航母计算器）已发布关停公告，其工具多数早已失效，不再作为推荐。第三方计算器只是估算，实际扣费看游戏内 Codex；维护费按上次维护到现在的服务状态按比例计，卸载/暂停时机不同会影响当周账单。

### 航母自动驾驶（CATS）

上面这些工具只**算**，不执行。真要长距离搬航母，社区常用 **CATS（Carrier Administration and Traversal System）**：自动规划跳跃并**自动跳**，支持个人与中队航母、氚自动补给、Discord 进度通知、从 Spansh 航母航线规划器导入路线；附带的多航母管理面板通过 Frontier API 只读查看各账号航母状态。

- **要求**：仅 Windows、仅 Odyssey、主显示器全屏、**默认键位**（自定义键位/HOTAS 先备份再重置），官方分辨率支持 1920×1080。
- **风险（务必先读）**：① **封号**——自动跳是模拟键鼠的自动化操作，技术上违反 Frontier TOS；目前无公开的航母自动跳封号案例，但条款有效、执法频率不固定，作者不担责，只有管理面板读 API 无风险。② **误操作**——焦点被弹窗/通知抢走时脚本会对着错误界面继续按键，可能误卖模块、误转货物、误卸载服务或 plot 到错误星系；`Tritium slot` 填错会搬到别的商品；跳跃倒计时只有前约 5 分钟能取消（T-10:00 锁定），自动化会接着跑下一跳，发现错时往往已过窗口；AFK 跑长途最危险。
- 完整功能、补给设置步骤与 CTS 分支见 [[tools-and-resources#航母自动驾驶：CATS]]。

### Tritium 燃料
- 油箱容量 1,000 吨；新航母自带 ~500 吨
- 可在空间站购买（~45,000-50,000 Cr/吨）、从冰环开采、或存储在货舱中自行转移至油箱
- Tritium **仅可在停靠航母时**转移入油箱
- 跳跃消耗：~0.25 吨/ly。满载全配~66-133 吨/500ly
- 规划工具：**Spansh Fleet Carrier Router**（整条航线氚耗与补给点）、**NEWP / Wanderer's Toolbox / PTN 航母计算器**（购买成本、周维护、每跳氚耗）；**CMDRs Toolbox（含 FCC）已正式关停**，不要再引用

### 关税设置
- 船主可**按服务单独设置关税**（UC 和Vista 基因学除外——固定 25%）
- 停靠权限：全体/中队/好友/禁止 + 恶名度玩家访问控制

---

## 航母 vs 空间站停靠对比

| | 舰队航母 | 空间站 |
|------|---------|------|
| 移动能力 | 500 ly/跳（可远程指挥） | 固定 |
| 停机坪 | 16个 (8L/4M/4S) | 因类型而异 |
| 服务 | 可选安装 | 取决于经济/政府/状态 |
| 探索数据/外星生物学 | 可出售（25%手续费） | 可出售 |
| 材料交易 | Bartender (Odyssey材料) | Material Trader (飞船材料) |
| 恶名度 | 船主可选择是否允许 | 无政府主义站点唯一可选 |

> ⚠️ **关键限制**：玩家殖民地**无飞船材料商人**（Raw/Manufactured/Encoded），航母也无。Odyssey 材料可通过酒保（Bartender）交换。
> ⚠️ **要塞航母（Stronghold Carrier）不是玩家航母**：PP 势力专属 NPC 母舰，**只允许对该势力宣誓的指挥官停靠**，船坞/配船库存更好；且玩家实测**大型船无法通过 Shipyard 转移过去**（报 "exceeds dock size"），需自己飞抵。详见 [[powerplay]]。

---

## 相关页面

- [[ships]] — 飞船配置推荐
- [[trade-optimization]] — 航母运输技巧与承包商系统
- [[colonization]] — 航母在殖民物流中的角色
- [[engineering]] — 工程材料获取
- [[powerplay]] — 要塞航母（Stronghold Carrier） (势力航母) 与玩家航母的区别
- [[tools-and-resources]] — 航母计算器与 CATS 自动驾驶工具
- [[new-player-guide]] — 新手入门

## 来源

- `raw/engineering-manifest-2-optional-internal.md` — 工程改造数据
- Inara.cz 舰队航母 数据
- PTN 舰队航母 Owner's Guide — https://pilotstradenetwork.com/
- CATS（Carrier Administration and Traversal System）README — https://github.com/mck-9061/CATS （2026-12-16 读取：功能列表、Windows/Odyssey/全屏/默认键位限制、TOS 免责声明、氚补给设置步骤）

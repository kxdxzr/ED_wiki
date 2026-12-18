---
tags: [entity, modules, outfitting, optional]
type: entity
---

# 可选内部模块 (Optional Internals)

[[modules]] · [[modules-core]] · [[modules-optional]] · [[modules-weapons]] · [[modules-utility]]

## 概述

可选内部模块占用内部槽位，用于护盾、货舱、燃料、维修、无人机、客舱、车库与机库等。内部槽位数量与级别因船体而异，是配装时最主要的取舍空间。

本页共收录 **465 个变体 / 27 个类型**。数值为 EDSY stock 数据，工程改造后数值请用 EDSY 配船器计算；DSS 段另附常规工程与预改 V1/Merc 的对照。

> **使用场景**：燃料勺、FSD 拦截器与 DSS 只能**在超巡中使用**；无人机（limpet）只能在**常规空间**发射，无法在超巡中部署。DSS 还需处于**分析模式**，并减速到低/最低超巡速度后才能发射探针。

## 护盾生成器（Shield Generator，isg）— 55 个变体

> **PD 消耗口径**：本表“PD 消耗 (SYS, MW)”是护盾生成器从 **SYS 电容**取用的 Distributor Draw（EDSY `genpwr`，每恢复 1 护盾单位），全系 stock 均为 **0.60 MW**。它与武器消耗 WEP 电容的 Distributor Draw 不是同一路电容，也不是发电机 Power Draw。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | PD 消耗 (SYS, MW) | 最优质量 (t) | 最优护盾 (%) | 动能抗性 | 热能抗性 | 爆炸抗性 |
|------|------|------|------|------|------|------|------|------|------|------|------|
| Shield Generator | 1 | E | 300 | 1.3 | 0.72 | 0.60 | 25.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 1 | D | 1,240 | 0.5 | 0.96 | 0.60 | 25.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 1 | C | 5,140 | 1.3 | 1.20 | 0.60 | 25.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 1 | C | 7,710 | 1.3 | 1.20 | 0.60 | 25.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 1 | A | 88,075 | 1.3 | 1.68 | 0.60 | 25.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 1 | A | 132,200 | 2.6 | 2.52 | 0.60 | 25.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 2 | E | 1,980 | 2.5 | 0.90 | 0.60 | 55.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 2 | D | 5,930 | 1.0 | 1.20 | 0.60 | 55.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 2 | C | 17,800 | 2.5 | 1.50 | 0.60 | 55.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 2 | C | 26,710 | 2.5 | 1.50 | 0.60 | 55.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 2 | B | 53,410 | 4.0 | 1.80 | 0.60 | 55.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 2 | A | 160,220 | 2.5 | 2.10 | 0.60 | 55.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 2 | A | 240,340 | 5.0 | 3.15 | 0.60 | 55.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 3 | E | 6,270 | 5.0 | 1.08 | 0.60 | 165.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 3 | D | 18,810 | 2.0 | 1.44 | 0.60 | 165.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 3 | C | 56,440 | 5.0 | 1.80 | 0.60 | 165.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 3 | C | 84,650 | 5.0 | 1.80 | 0.60 | 165.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 3 | B | 169,300 | 8.0 | 2.16 | 0.60 | 165.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 3 | A | 507,910 | 5.0 | 2.52 | 0.60 | 165.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 3 | A | 761,870 | 10.0 | 3.78 | 0.60 | 165.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 4 | E | 19,880 | 10.0 | 1.32 | 0.60 | 285.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 4 | D | 59,630 | 4.0 | 1.76 | 0.60 | 285.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 4 | C | 178,900 | 10.0 | 2.20 | 0.60 | 285.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 4 | C | 268,350 | 10.0 | 2.20 | 0.60 | 285.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 4 | B | 536,690 | 16.0 | 2.64 | 0.60 | 285.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 4 | A | 1,610,080 | 10.0 | 3.08 | 0.60 | 285.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 4 | A | 2,415,120 | 20.0 | 4.62 | 0.60 | 285.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 5 | E | 63,010 | 20.0 | 1.56 | 0.60 | 405.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 5 | D | 189,040 | 8.0 | 2.08 | 0.60 | 405.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 5 | C | 567,110 | 20.0 | 2.60 | 0.60 | 405.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 5 | C | 850,660 | 20.0 | 2.60 | 0.60 | 405.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 5 | B | 1,701,320 | 32.0 | 3.12 | 0.60 | 405.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 5 | A | 5,103,950 | 20.0 | 3.64 | 0.60 | 405.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 5 | A | 7,655,930 | 40.0 | 5.46 | 0.60 | 405.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 6 | E | 199,750 | 40.0 | 1.86 | 0.60 | 540.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 6 | D | 599,240 | 16.0 | 2.48 | 0.60 | 540.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 6 | C | 1,797,730 | 40.0 | 3.10 | 0.60 | 540.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 6 | C | 2,696,590 | 40.0 | 3.10 | 0.60 | 540.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 6 | B | 5,393,180 | 64.0 | 3.72 | 0.60 | 540.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 6 | A | 16,179,530 | 40.0 | 4.34 | 0.60 | 540.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 6 | A | 24,269,300 | 80.0 | 6.51 | 0.60 | 540.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 7 | E | 633,200 | 80.0 | 2.10 | 0.60 | 1,060.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 7 | D | 1,899,600 | 32.0 | 2.80 | 0.60 | 1,060.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 7 | C | 5,698,790 | 80.0 | 3.50 | 0.60 | 1,060.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 7 | C | 8,548,190 | 80.0 | 3.50 | 0.60 | 1,060.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 7 | B | 17,096,370 | 128.0 | 4.20 | 0.60 | 1,060.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 7 | A | 51,289,110 | 80.0 | 4.90 | 0.60 | 1,060.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 7 | A | 76,933,670 | 160.0 | 7.35 | 0.60 | 1,060.0 | 150.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 8 | E | 2,007,240 | 160.0 | 2.40 | 0.60 | 1,800.0 | 80.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 8 | D | 6,021,720 | 64.0 | 3.20 | 0.60 | 1,800.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 8 | C | 18,065,170 | 160.0 | 4.00 | 0.60 | 1,800.0 | 100.0% | 40.0% | -20.0% | 50.0% |
| Bi-Weave Shield Generator | 8 | C | 27,097,750 | 160.0 | 4.00 | 0.60 | 1,800.0 | 90.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 8 | B | 54,195,500 | 256.0 | 4.80 | 0.60 | 1,800.0 | 110.0% | 40.0% | -20.0% | 50.0% |
| Shield Generator | 8 | A | 162,586,490 | 160.0 | 5.60 | 0.60 | 1,800.0 | 120.0% | 40.0% | -20.0% | 50.0% |
| Prismatic Shield Generator | 8 | A | 243,879,730 | 320.0 | 8.40 | 0.60 | 1,800.0 | 150.0% | 40.0% | -20.0% | 50.0% |

## 护盾电池库（Shield Cell Bank，iscb）— 40 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 护盾恢复/秒 | 持续 (s) | 总弹药 |
|------|------|------|------|------|------|------|------|------|
| Shield Cell Bank | 1 | E | 520 | 1.3 | 0.41 | 12.0 | 1.0 | 3 |
| Shield Cell Bank | 1 | D | 1,290 | 0.5 | 0.55 | 16.0 | 1.0 | 1 |
| Shield Cell Bank | 1 | C | 3,230 | 1.3 | 0.69 | 20.0 | 1.0 | 2 |
| Shield Cell Bank | 1 | B | 8,080 | 2.0 | 0.83 | 24.0 | 1.0 | 3 |
| Shield Cell Bank | 1 | A | 20,200 | 1.3 | 0.97 | 28.0 | 1.0 | 2 |
| Shield Cell Bank | 2 | E | 1,450 | 2.5 | 0.50 | 14.0 | 1.5 | 4 |
| Shield Cell Bank | 2 | D | 3,620 | 1.0 | 0.67 | 18.0 | 1.5 | 2 |
| Shield Cell Bank | 2 | C | 9,050 | 2.5 | 0.84 | 23.0 | 1.5 | 3 |
| Shield Cell Bank | 2 | B | 22,620 | 4.0 | 1.01 | 28.0 | 1.5 | 4 |
| Shield Cell Bank | 2 | A | 56,550 | 2.5 | 1.18 | 32.0 | 1.5 | 3 |
| Shield Cell Bank | 3 | E | 4,050 | 5.0 | 0.61 | 17.0 | 2.3 | 4 |
| Shield Cell Bank | 3 | D | 10,130 | 2.0 | 0.82 | 23.0 | 2.3 | 2 |
| Shield Cell Bank | 3 | C | 25,330 | 5.0 | 1.02 | 29.0 | 2.3 | 3 |
| Shield Cell Bank | 3 | B | 63,330 | 8.0 | 1.22 | 35.0 | 2.3 | 4 |
| Shield Cell Bank | 3 | A | 158,330 | 5.0 | 1.43 | 41.0 | 2.3 | 3 |
| Shield Cell Bank | 4 | E | 11,350 | 10.0 | 0.74 | 20.0 | 3.4 | 4 |
| Shield Cell Bank | 4 | D | 28,370 | 4.0 | 0.98 | 26.0 | 3.4 | 2 |
| Shield Cell Bank | 4 | C | 70,930 | 10.0 | 1.23 | 33.0 | 3.4 | 3 |
| Shield Cell Bank | 4 | B | 177,330 | 16.0 | 1.48 | 39.0 | 3.4 | 4 |
| Shield Cell Bank | 4 | A | 443,330 | 10.0 | 1.72 | 46.0 | 3.4 | 3 |
| Shield Cell Bank | 5 | E | 31,780 | 20.0 | 0.90 | 21.0 | 5.1 | 4 |
| Shield Cell Bank | 5 | D | 79,440 | 8.0 | 1.20 | 28.0 | 5.1 | 2 |
| Shield Cell Bank | 5 | C | 198,610 | 20.0 | 1.50 | 35.0 | 5.1 | 3 |
| Shield Cell Bank | 5 | B | 496,530 | 32.0 | 1.80 | 41.0 | 5.1 | 4 |
| Shield Cell Bank | 5 | A | 1,241,320 | 20.0 | 2.10 | 48.0 | 5.1 | 3 |
| Shield Cell Bank | 6 | E | 88,980 | 40.0 | 1.06 | 20.0 | 7.6 | 5 |
| Shield Cell Bank | 6 | D | 222,440 | 16.0 | 1.42 | 26.0 | 7.6 | 3 |
| Shield Cell Bank | 6 | C | 556,110 | 40.0 | 1.77 | 33.0 | 7.6 | 4 |
| Shield Cell Bank | 6 | B | 1,390,280 | 64.0 | 2.12 | 39.0 | 7.6 | 5 |
| Shield Cell Bank | 6 | A | 3,475,690 | 40.0 | 2.48 | 46.0 | 7.6 | 4 |
| Shield Cell Bank | 7 | E | 249,140 | 80.0 | 1.24 | 24.0 | 11.4 | 5 |
| Shield Cell Bank | 7 | D | 622,840 | 32.0 | 1.66 | 32.0 | 11.4 | 3 |
| Shield Cell Bank | 7 | C | 1,557,110 | 80.0 | 2.07 | 41.0 | 11.4 | 4 |
| Shield Cell Bank | 7 | B | 3,892,770 | 128.0 | 2.48 | 49.0 | 11.4 | 5 |
| Shield Cell Bank | 7 | A | 9,731,930 | 80.0 | 2.90 | 57.0 | 11.4 | 4 |
| Shield Cell Bank | 8 | E | 697,580 | 160.0 | 1.44 | 28.0 | 17.1 | 5 |
| Shield Cell Bank | 8 | D | 1,743,960 | 64.0 | 1.92 | 37.0 | 17.1 | 3 |
| Shield Cell Bank | 8 | C | 4,359,900 | 160.0 | 2.40 | 47.0 | 17.1 | 4 |
| Shield Cell Bank | 8 | B | 10,899,760 | 256.0 | 2.88 | 56.0 | 17.1 | 5 |
| Shield Cell Bank | 8 | A | 27,249,390 | 160.0 | 3.36 | 65.0 | 17.1 | 4 |

## 自动现场维修单元（Auto Field-Maintenance Unit，iafmu）— 40 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 功耗 (MW) | 维修容量 | 维修速率 |
|------|------|------|------|------|------|------|
| Auto Field-Maintenance Unit | 1 | E | 10,000 | 0.54 | 1,000 | 0.012 |
| Auto Field-Maintenance Unit | 1 | D | 30,000 | 0.72 | 900 | 0.016 |
| Auto Field-Maintenance Unit | 1 | C | 90,000 | 0.90 | 1,000 | 0.020 |
| Auto Field-Maintenance Unit | 1 | B | 270,000 | 1.04 | 1,200 | 0.023 |
| Auto Field-Maintenance Unit | 1 | A | 810,000 | 1.26 | 1,100 | 0.028 |
| Auto Field-Maintenance Unit | 2 | E | 18,000 | 0.68 | 2,300 | 0.012 |
| Auto Field-Maintenance Unit | 2 | D | 54,000 | 0.90 | 2,100 | 0.016 |
| Auto Field-Maintenance Unit | 2 | C | 162,000 | 1.13 | 2,300 | 0.020 |
| Auto Field-Maintenance Unit | 2 | B | 486,000 | 1.29 | 2,800 | 0.023 |
| Auto Field-Maintenance Unit | 2 | A | 1,458,000 | 1.58 | 2,500 | 0.028 |
| Auto Field-Maintenance Unit | 3 | E | 32,400 | 0.81 | 3,600 | 0.012 |
| Auto Field-Maintenance Unit | 3 | D | 97,200 | 1.08 | 3,200 | 0.016 |
| Auto Field-Maintenance Unit | 3 | C | 291,600 | 1.35 | 3,600 | 0.020 |
| Auto Field-Maintenance Unit | 3 | B | 874,800 | 1.55 | 4,300 | 0.023 |
| Auto Field-Maintenance Unit | 3 | A | 2,624,400 | 1.89 | 4,000 | 0.028 |
| Auto Field-Maintenance Unit | 4 | E | 58,320 | 0.99 | 4,900 | 0.012 |
| Auto Field-Maintenance Unit | 4 | D | 174,960 | 1.32 | 4,400 | 0.016 |
| Auto Field-Maintenance Unit | 4 | C | 524,880 | 1.65 | 4,900 | 0.020 |
| Auto Field-Maintenance Unit | 4 | B | 1,574,640 | 1.90 | 5,900 | 0.023 |
| Auto Field-Maintenance Unit | 4 | A | 4,723,920 | 2.31 | 5,400 | 0.028 |
| Auto Field-Maintenance Unit | 5 | E | 104,980 | 1.17 | 6,100 | 0.012 |
| Auto Field-Maintenance Unit | 5 | D | 314,930 | 1.56 | 5,500 | 0.016 |
| Auto Field-Maintenance Unit | 5 | C | 944,780 | 1.95 | 6,100 | 0.020 |
| Auto Field-Maintenance Unit | 5 | B | 2,834,350 | 2.24 | 7,300 | 0.023 |
| Auto Field-Maintenance Unit | 5 | A | 8,503,060 | 2.73 | 6,700 | 0.028 |
| Auto Field-Maintenance Unit | 6 | E | 188,960 | 1.40 | 7,400 | 0.012 |
| Auto Field-Maintenance Unit | 6 | D | 566,870 | 1.86 | 6,700 | 0.016 |
| Auto Field-Maintenance Unit | 6 | C | 1,700,610 | 2.33 | 7,400 | 0.020 |
| Auto Field-Maintenance Unit | 6 | B | 5,101,830 | 2.67 | 8,900 | 0.023 |
| Auto Field-Maintenance Unit | 6 | A | 15,305,500 | 3.26 | 8,100 | 0.028 |
| Auto Field-Maintenance Unit | 7 | E | 340,120 | 1.58 | 8,700 | 0.012 |
| Auto Field-Maintenance Unit | 7 | D | 1,020,370 | 2.10 | 7,800 | 0.016 |
| Auto Field-Maintenance Unit | 7 | C | 3,061,100 | 2.63 | 8,700 | 0.020 |
| Auto Field-Maintenance Unit | 7 | B | 9,183,300 | 3.02 | 10,400 | 0.023 |
| Auto Field-Maintenance Unit | 7 | A | 27,549,900 | 3.68 | 9,600 | 0.028 |
| Auto Field-Maintenance Unit | 8 | E | 612,220 | 1.80 | 10,000 | 0.012 |
| Auto Field-Maintenance Unit | 8 | D | 1,836,660 | 2.40 | 9,000 | 0.016 |
| Auto Field-Maintenance Unit | 8 | C | 5,509,980 | 3.00 | 10,000 | 0.020 |
| Auto Field-Maintenance Unit | 8 | B | 16,529,940 | 3.45 | 12,000 | 0.023 |
| Auto Field-Maintenance Unit | 8 | A | 49,589,820 | 4.20 | 11,000 | 0.028 |

**工程与预改**

AFMU 只有一条蓝图——通用 Shielded（`misc_sh`）：G5 完整性 +300%，代价是**功耗翻倍**（8A 从 4.20 → 8.40 MW）。AFMU 极少被直接打坏，完整性收益很小，功耗翻倍反而挤占发电余量——**通常不改**；真要保 AFMU，优先靠 MRP 而不是工程。

## 守护者护盾增强（Guardian Shield Reinforcement，isrp）— 10 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 护盾强化 |
|------|------|------|------|------|------|------|
| Guardian Shield Reinforcement Package | 1 | E | 10,000 | 2.0 | 0.35 | 44.0 |
| Guardian Shield Reinforcement Package | 1 | D | 30,000 | 1.0 | 0.46 | 61.0 |
| Guardian Shield Reinforcement Package | 2 | E | 24,000 | 4.0 | 0.56 | 83.0 |
| Guardian Shield Reinforcement Package | 2 | D | 72,000 | 2.0 | 0.67 | 105.0 |
| Guardian Shield Reinforcement Package | 3 | E | 57,600 | 8.0 | 0.74 | 127.0 |
| Guardian Shield Reinforcement Package | 3 | D | 172,800 | 4.0 | 0.84 | 143.0 |
| Guardian Shield Reinforcement Package | 4 | E | 138,240 | 16.0 | 0.95 | 165.0 |
| Guardian Shield Reinforcement Package | 4 | D | 414,720 | 8.0 | 1.05 | 182.0 |
| Guardian Shield Reinforcement Package | 5 | E | 331,780 | 32.0 | 1.16 | 198.0 |
| Guardian Shield Reinforcement Package | 5 | D | 995,330 | 16.0 | 1.26 | 215.0 |

## 船体增强套件（Hull Reinforcement Package，ihrp）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 船体强化 | 动能抗性 | 热能抗性 | 爆炸抗性 |
|------|------|------|------|------|------|------|------|------|
| Hull Reinforcement Package | 1 | E | 5,000 | 2.0 | 80.0 | 0.5% | 0.5% | 0.5% |
| Guardian Hull Reinforcement Package | 1 | E | 10,000 | 2.0 | 100.0 | — | 2.0% | — |
| Hull Reinforcement Package | 1 | D | 15,000 | 1.0 | 110.0 | 0.5% | 0.5% | 0.5% |
| Guardian Hull Reinforcement Package | 1 | D | 30,000 | 1.0 | 138.0 | — | 2.0% | — |
| Hull Reinforcement Package | 2 | E | 12,000 | 4.0 | 150.0 | 1.0% | 1.0% | 1.0% |
| Guardian Hull Reinforcement Package | 2 | E | 24,000 | 4.0 | 188.0 | — | 2.0% | — |
| Hull Reinforcement Package | 2 | D | 36,000 | 2.0 | 190.0 | 1.0% | 1.0% | 1.0% |
| Guardian Hull Reinforcement Package | 2 | D | 72,000 | 2.0 | 238.0 | — | 2.0% | — |
| Hull Reinforcement Package | 3 | E | 28,000 | 8.0 | 230.0 | 1.5% | 1.5% | 1.5% |
| Guardian Hull Reinforcement Package | 3 | E | 57,600 | 8.0 | 288.0 | — | 2.0% | — |
| Hull Reinforcement Package | 3 | D | 84,000 | 4.0 | 260.0 | 1.5% | 1.5% | 1.5% |
| Guardian Hull Reinforcement Package | 3 | D | 172,800 | 4.0 | 325.0 | — | 2.0% | — |
| Hull Reinforcement Package | 4 | E | 65,000 | 16.0 | 300.0 | 2.0% | 2.0% | 2.0% |
| Guardian Hull Reinforcement Package | 4 | E | 138,240 | 16.0 | 375.0 | — | 2.0% | — |
| Hull Reinforcement Package | 4 | D | 195,000 | 8.0 | 330.0 | 2.0% | 2.0% | 2.0% |
| Guardian Hull Reinforcement Package | 4 | D | 414,720 | 8.0 | 413.0 | — | 2.0% | — |
| Hull Reinforcement Package | 5 | E | 150,000 | 32.0 | 360.0 | 2.5% | 2.5% | 2.5% |
| Guardian Hull Reinforcement Package | 5 | E | 331,780 | 32.0 | 450.0 | — | 2.0% | — |
| Hull Reinforcement Package | 5 | D | 450,000 | 16.0 | 390.0 | 2.5% | 2.5% | 2.5% |
| Guardian Hull Reinforcement Package | 5 | D | 995,330 | 16.0 | 488.0 | — | 2.0% | — |

## 模块加固套件（Module Reinforcement Package，imrp）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 模块保护 (%) |
|------|------|------|------|------|------|
| Module Reinforcement Package | 1 | E | 5,000 | 2.0 | 30.0% |
| Guardian Module Reinforcement Package | 1 | E | 10,000 | 2.0 | 30.0% |
| Module Reinforcement Package | 1 | D | 15,000 | 1.0 | 60.0% |
| Guardian Module Reinforcement Package | 1 | D | 30,000 | 1.0 | 60.0% |
| Module Reinforcement Package | 2 | E | 12,000 | 4.0 | 30.0% |
| Guardian Module Reinforcement Package | 2 | E | 24,000 | 4.0 | 30.0% |
| Module Reinforcement Package | 2 | D | 36,000 | 2.0 | 60.0% |
| Guardian Module Reinforcement Package | 2 | D | 72,000 | 2.0 | 60.0% |
| Module Reinforcement Package | 3 | E | 28,000 | 8.0 | 30.0% |
| Guardian Module Reinforcement Package | 3 | E | 57,600 | 8.0 | 30.0% |
| Module Reinforcement Package | 3 | D | 84,000 | 4.0 | 60.0% |
| Guardian Module Reinforcement Package | 3 | D | 172,800 | 4.0 | 60.0% |
| Module Reinforcement Package | 4 | E | 65,000 | 16.0 | 30.0% |
| Guardian Module Reinforcement Package | 4 | E | 138,240 | 16.0 | 30.0% |
| Module Reinforcement Package | 4 | D | 195,000 | 8.0 | 60.0% |
| Guardian Module Reinforcement Package | 4 | D | 414,720 | 8.0 | 60.0% |
| Module Reinforcement Package | 5 | E | 150,000 | 32.0 | 30.0% |
| Guardian Module Reinforcement Package | 5 | E | 331,780 | 32.0 | 30.0% |
| Module Reinforcement Package | 5 | D | 450,000 | 16.0 | 60.0% |
| Guardian Module Reinforcement Package | 5 | D | 995,330 | 16.0 | 60.0% |

> **机制澄清（"模块保护"不是护盾）**：内部模块本身**没有护盾**，也没有"来自所在槽护盾"的加成。MRP 的「模块保护 %」是**伤害重定向比例**：武器穿透船体命中模块时，该比例的内部模块伤害被导入 MRP 自身的**完整度池**（如普通 5D 为 350），MRP 完整度耗尽即烧毁失效，可用 AFMU 或站点维修恢复。它不会自动回充，也不提供船体或护盾强度加成。**不能阻抗过热造成的模块伤害**——热量导致的模块损坏不进入 MRP 的伤害重定向，只能靠降温和散热管理预防。多个 MRP 叠加但收益递减（余率累乘）：1 个 D 级 60%、2 个 84%、3 个 **93.6%（≈94%）**（NEWP 配装指南与 AX 手册口径）；对**外部模块**的减免只有内部模块的一半；守护者 MRP 还额外抵御八角拦截机的 HUD 干扰与强制模块重启。若见到"为所在槽的护盾提供额外模块保护"的说法，那是把 MRP 与**守护者护盾增强包（GSRP，提升护盾总强度）**混淆，或只是"像护盾一样保护模块"的比喻。来源：NEWP Shipyard & Outfitting 指南、Fandom 游戏内描述（2026-12-02 核对）。

### 红币 Heavy Duty MRP（MercGear，满级推算值）

> EDSY 的 stock 模块表只收录普通与 Guardian MRP，**没有独立的红币模块条目**。红币 **Heavy Duty Module Reinforcement Package**（5D，450 红币）本质是"普通 5D MRP + 预改造"。EDSY 的 G5 百分比是**相对 stock 的累计值**（已含 G1–G4），所以满级实际值 = 普通 5D MRP stock（质量 16 t / 完整度 350 / 防护 60%）× (1 + G5%) = 质量 ×2、完整度 ×1.25、防护 ×1.25。以下是**推算值**，非官方独立数值，以游戏内为准。其他红币装备的满级实际值见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]。

| 名称 | 级别 | 评级 | 购买价 | 质量 (t) | 完整度 | 模块防护 (%) |
|------|------|------|--------|------|------|------|
| Heavy Duty Module Reinforcement Package（G1 买入） | 5 | D | 450 红币 | 20.0 | 358.75 | 61.5% |
| Heavy Duty Module Reinforcement Package（G5 满级） | 5 | D | +190 红币魔改 | **32.0** | **437.5** | **75.0%** |

> 注：G1 买入状态 stock × (1+G1%) = 20 t / 358.75 / 61.5%；G5 满级 stock × (1+G5%) = 32 t / 437.5 / 75%（**不是**在 G1 基础上再乘 G5，之前版本那样算会重复叠加，已修正）。

## 元合金船体增强（Meta-Alloy Hull Reinforcement，imahrp）— 10 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 船体强化 | 腐蚀抗性 |
|------|------|------|------|------|------|------|
| Meta Alloy Hull Reinforcement Package | 1 | E | 7,500 | 2.0 | 72.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 1 | D | 22,500 | 1.0 | 99.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 2 | E | 18,000 | 4.0 | 135.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 2 | D | 54,000 | 2.0 | 171.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 3 | E | 42,000 | 8.0 | 207.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 3 | D | 126,000 | 4.0 | 234.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 4 | E | 97,500 | 16.0 | 270.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 4 | D | 292,500 | 8.0 | 297.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 5 | E | 225,000 | 32.0 | 324.0 | 3.0% |
| Meta Alloy Hull Reinforcement Package | 5 | D | 675,000 | 16.0 | 351.0 | 3.0% |

## Fuel Scoop（ifs，油勺）— 40 个变体

> **使用场景**：只能在**超巡**中工作；靠近可舀燃料的恒星（KGBFOAM 光谱型）时自动汲取。常规空间、停靠或着陆状态下不工作。

| 名称 | 级别 | 评级 | 价格 (Cr) | 功耗 (MW) | 汲取速率 (t/s) |
|------|------|------|------|------|------|
| Fuel Scoop | 1 | E | 310 | 0.14 | 0.018 |
| Fuel Scoop | 1 | D | 1,290 | 0.18 | 0.024 |
| Fuel Scoop | 1 | C | 5,140 | 0.23 | 0.030 |
| Fuel Scoop | 1 | B | 20,570 | 0.28 | 0.036 |
| Fuel Scoop | 1 | A | 82,270 | 0.32 | 0.042 |
| Fuel Scoop | 2 | E | 1,070 | 0.17 | 0.032 |
| Fuel Scoop | 2 | D | 4,450 | 0.22 | 0.043 |
| Fuel Scoop | 2 | C | 17,800 | 0.28 | 0.054 |
| Fuel Scoop | 2 | B | 71,210 | 0.34 | 0.065 |
| Fuel Scoop | 2 | A | 284,840 | 0.39 | 0.075 |
| Fuel Scoop | 3 | E | 3,390 | 0.20 | 0.075 |
| Fuel Scoop | 3 | D | 14,110 | 0.27 | 0.100 |
| Fuel Scoop | 3 | C | 56,440 | 0.34 | 0.126 |
| Fuel Scoop | 3 | B | 225,740 | 0.41 | 0.151 |
| Fuel Scoop | 3 | A | 902,950 | 0.48 | 0.176 |
| Fuel Scoop | 4 | E | 10,730 | 0.25 | 0.147 |
| Fuel Scoop | 4 | D | 44,720 | 0.33 | 0.196 |
| Fuel Scoop | 4 | C | 178,900 | 0.41 | 0.245 |
| Fuel Scoop | 4 | B | 715,590 | 0.49 | 0.294 |
| Fuel Scoop | 4 | A | 2,862,360 | 0.57 | 0.342 |
| Fuel Scoop | 5 | E | 34,030 | 0.30 | 0.247 |
| Fuel Scoop | 5 | D | 141,780 | 0.40 | 0.330 |
| Fuel Scoop | 5 | C | 567,110 | 0.50 | 0.412 |
| Fuel Scoop | 5 | B | 2,268,420 | 0.60 | 0.494 |
| Fuel Scoop | 5 | A | 9,073,690 | 0.70 | 0.577 |
| Fuel Scoop | 6 | E | 107,860 | 0.35 | 0.376 |
| Fuel Scoop | 6 | D | 449,430 | 0.47 | 0.502 |
| Fuel Scoop | 6 | C | 1,797,730 | 0.59 | 0.627 |
| Fuel Scoop | 6 | B | 7,190,900 | 0.71 | 0.752 |
| Fuel Scoop | 6 | A | 28,763,610 | 0.83 | 0.878 |
| Fuel Scoop | 7 | E | 341,930 | 0.41 | 0.534 |
| Fuel Scoop | 7 | D | 1,424,700 | 0.55 | 0.712 |
| Fuel Scoop | 7 | C | 5,698,790 | 0.69 | 0.890 |
| Fuel Scoop | 7 | B | 22,795,160 | 0.83 | 1.068 |
| Fuel Scoop | 7 | A | 91,180,640 | 0.97 | 1.245 |
| Fuel Scoop | 8 | E | 1,083,910 | 0.48 | 0.720 |
| Fuel Scoop | 8 | D | 4,516,290 | 0.64 | 0.960 |
| Fuel Scoop | 8 | C | 18,065,170 | 0.80 | 1.200 |
| Fuel Scoop | 8 | B | 72,260,660 | 0.96 | 1.440 |
| Fuel Scoop | 8 | A | 289,042,640 | 1.12 | 1.680 |

**工程与预改**

燃料勺（油勺）没有值得做的常规工程，可选项都很边缘：

- **Shielded（`misc_sh`，常规）**：G5 完整性 +300%，代价是**功耗翻倍**。燃料勺极少受损，完整性收益基本为零，纯亏——**不要改**。
- **Scoop Rate Enhanced（`ifs_sre`）**：可直接应用于普通燃料勺，不存在需要另购的 Merc 燃料勺模块（用户更正）；改造需要 Merc Coins。G5 汲取速率 **+50%**、功耗 +15%，按需选择。

**结论**：普通燃料勺可不改；很在意加油速度且愿意花 Merc Coins 时，可直接考虑 Scoop Rate Enhanced。逐级数值见 [[engineering-blueprints#Merc 与预改造装备（满级实际属性）]]。

## 守护者FSD增强器（Guardian FSD Booster，ifsdb）— 5 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 跳跃加成 (ly) |
|------|------|------|------|------|------|------|
| Guardian Frame Shift Drive Booster | 1 | H | 405,020 | 1.3 | 0.75 | 4.0 |
| Guardian Frame Shift Drive Booster | 2 | H | 810,520 | 1.3 | 0.98 | 6.0 |
| Guardian Frame Shift Drive Booster | 3 | H | 1,620,430 | 1.3 | 1.27 | 7.8 |
| Guardian Frame Shift Drive Booster | 4 | H | 3,245,010 | 1.3 | 1.65 | 9.3 |
| Guardian Frame Shift Drive Booster | 5 | H | 6,483,100 | 1.3 | 2.14 | 10.5 |

## 详细表面扫描仪（Detailed Surface Scanner，iss）— 1 个变体

> **使用场景**：只能在**超巡**中使用，且必须处于**分析模式**；接近目标天体后减速到低/最低超巡速度（30 km/s），再对准目标发射探针。常规空间无法发射探针（3.3 之后的 DSS）。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 探针半径 | 弹夹（探针） |
|------|------|------|------|------|------|------|------|
| Detailed Surface Scanner | 1 | I | 250,000 | 0 | 0 | 20（+20%） | 3 |

**探针半径口径**：游戏内显示为 **+20%**（EDSY 记作 20）。工程/预改的百分比均以 stock 20 为基数：+50% → 30，+100% → 40。若在游戏内看到 G5 DSS 显示 40，说明它的实际效果相当于两次 G5 叠加（预改 V1 就是 40）；常规单次 G5 新改只有 30。

### 工程与预改

DSS 只有一条常规蓝图（Expanded Probe Scanning Radius），改造选择很直接：

- **常规 G5（`iss_er`）**：探针半径 **+50% → 30**；逐级为 +10/+20/+30/+40/+50%（22/24/26/28/30）。同时功耗 +50%、质量 +100%，但 DSS 基础值都是 0，实际无代价。G5 常找 Lei Cheung、Hera Tani、Juri Ishmaak、Bill Turner、Lori Jameson；Felicity Farseer / Tiana Fortune 最高 G3。材料见 [[engineering-blueprints#Expanded Radius（扩大半径）]]。
- **预改 V1（推荐）**：Engineered Detailed Surface Scanner V1，人类 Technology Broker **按次兑换**（不是一次性解锁），固定两次 G5，探针半径 **40（相对 stock +100%）**。兑换材料 24 Niobium、28 Mechanical Components、22 Germanium、26 Mechanical Scrap；每交一次材料得 1 个模块进本地舾装存储，可重复兑换。预改的两条改造不能再改，追加其它工程会顶掉第二条。
- **Merc Long Range（不推荐）**：4.4 MercGear，Merc Coins 购买，`iss_lrd` 仅适用于 Merc 模块；买入是基础级，要逐级升到 G5，升满探针半径同为 **40**，但更贵——**直接买 V1，不要买 Merc 版**。

**结论**：DSS 装 1 个即可，优先 **V1（最终 40）**；没有 V1 时自改 G5（+50% → 30）；Merc 版没有额外收益。DSS 也是外星生物学找生物信号蓝区的前提，见 [[exobiology]]。

## 货架（Cargo Rack，icr）— 17 个变体

> 注：下表 Anti-Corrosion Cargo Rack (Cap: 4) 为隐藏 / 未发售变体（`raw/module/README.md:7`），不计入 EDSY 现行 17 个变体；此处保留供识别旧资料。

### 耐腐蚀货舱 / 抗腐蚀货架

**耐腐蚀货舱 / 抗腐蚀货架**（Corrosion Resistant Cargo Rack，EDSY 数据名称 Anti-Corrosion Cargo Rack）是一类特殊货架，用于安全运输 Thargoid Sensor、Probe、Titan Drive Component 等腐蚀性货物；不是普通扩容货舱或工程蓝图。旧术语资料记载可通过科技经纪商限量获得，具体型号、获取条件与当前供应需以游戏内为准。下表是 EDSY 模块记录，并非购买渠道或当前库存证明。

| 名称 | 级别 | 评级 | 价格 (Cr) | 容量 (t) |
|------|------|------|------|------|
| Cargo Rack (Cap: 2) | 1 | E | 1,000 | 2 |
| Anti-Corrosion Cargo Rack (Cap: 1) | 1 | E | 6,250 | 1 |
| Anti-Corrosion Cargo Rack (Cap: 2) | 1 | F | 12,560 | 2 |
| Anti-Corrosion Cargo Rack (Cap: 4) | 2 | E | — | 4 |
| Cargo Rack (Cap: 4) | 2 | E | 3,250 | 4 |
| Cargo Rack (Cap: 8) | 3 | E | 10,560 | 8 |
| Cargo Rack (Cap: 16) | 4 | E | 34,330 | 16 |
| Anti-Corrosion Cargo Rack (Cap: 16) | 4 | E | 94,330 | 16 |
| Anti-Corrosion Cargo Rack (Cap: 32) | 5 | E | 0 | 32 |
| Cargo Rack (Cap: 32) | 5 | E | 111,570 | 32 |
| Mk II Cargo Rack (Cap: 48) | 5 | D | 190,000 | 48 |
| Anti-Corrosion Cargo Rack (Cap: 64) | 6 | E | 0 | 64 |
| Cargo Rack (Cap: 64) | 6 | E | 362,590 | 64 |
| Mk II Cargo Rack (Cap: 96) | 6 | D | 587,400 | 96 |
| Cargo Rack (Cap: 128) | 7 | E | 1,178,420 | 128 |
| Mk II Cargo Rack (Cap: 192) | 7 | D | 1,958,680 | 192 |
| Cargo Rack (Cap: 256) | 8 | E | 3,829,870 | 256 |
| Mk II Cargo Rack (Cap: 384) | 8 | D | 4,929,320 | 384 |

## 精炼厂（Refinery，ir）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 功耗 (MW) | 精炼仓位数 |
|------|------|------|------|------|------|
| Refinery | 1 | E | 6,000 | 0.14 | 1 |
| Refinery | 1 | D | 18,000 | 0.18 | 1 |
| Refinery | 1 | C | 54,000 | 0.23 | 2 |
| Refinery | 1 | B | 162,000 | 0.28 | 3 |
| Refinery | 1 | A | 486,000 | 0.32 | 4 |
| Refinery | 2 | E | 12,600 | 0.17 | 2 |
| Refinery | 2 | D | 37,800 | 0.22 | 3 |
| Refinery | 2 | C | 113,400 | 0.28 | 4 |
| Refinery | 2 | B | 340,200 | 0.34 | 5 |
| Refinery | 2 | A | 1,020,600 | 0.39 | 6 |
| Refinery | 3 | E | 26,460 | 0.20 | 3 |
| Refinery | 3 | D | 79,380 | 0.27 | 4 |
| Refinery | 3 | C | 238,140 | 0.34 | 6 |
| Refinery | 3 | B | 714,420 | 0.41 | 7 |
| Refinery | 3 | A | 2,143,260 | 0.48 | 8 |
| Refinery | 4 | E | 55,570 | 0.25 | 4 |
| Refinery | 4 | D | 166,700 | 0.33 | 5 |
| Refinery | 4 | C | 500,090 | 0.41 | 7 |
| Refinery | 4 | B | 1,500,280 | 0.49 | 9 |
| Refinery | 4 | A | 4,500,850 | 0.57 | 10 |

**工程与预改**

精炼厂同样只有通用 Shielded（`misc_sh`）：G5 完整性 +300%、功耗 +100%。精炼厂几乎不会被打坏，多出来的完整性没有实战价值，反而占电——**不改**。

## FSD拦截器（Frame Shift Drive Interdictor，ifsdi）— 20 个变体

> **使用场景**：只能在**超巡**中拦截同样处于超巡的目标；无法在常规空间使用。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 拦截距离 (km) | 角度限制 (°) |
|------|------|------|------|------|------|------|------|
| Frame Shift Drive Interdictor | 1 | E | 12,000 | 1.3 | 0.14 | 3.0 | 50 |
| Frame Shift Drive Interdictor | 1 | D | 36,000 | 0.5 | 0.18 | 4.0 | 50 |
| Frame Shift Drive Interdictor | 1 | C | 108,000 | 1.3 | 0.23 | 5.0 | 50 |
| Frame Shift Drive Interdictor | 1 | B | 324,000 | 2.0 | 0.28 | 6.0 | 50 |
| Frame Shift Drive Interdictor | 1 | A | 972,000 | 1.3 | 0.32 | 7.0 | 50 |
| Frame Shift Drive Interdictor | 2 | E | 33,600 | 2.5 | 0.17 | 6.0 | 50 |
| Frame Shift Drive Interdictor | 2 | D | 100,800 | 1.0 | 0.22 | 7.0 | 50 |
| Frame Shift Drive Interdictor | 2 | C | 302,400 | 2.5 | 0.28 | 8.0 | 50 |
| Frame Shift Drive Interdictor | 2 | B | 907,200 | 4.0 | 0.34 | 9.0 | 50 |
| Frame Shift Drive Interdictor | 2 | A | 2,721,600 | 2.5 | 0.39 | 10.0 | 50 |
| Frame Shift Drive Interdictor | 3 | E | 94,080 | 5.0 | 0.20 | 9.0 | 50 |
| Frame Shift Drive Interdictor | 3 | D | 282,240 | 2.0 | 0.27 | 10.0 | 50 |
| Frame Shift Drive Interdictor | 3 | C | 846,720 | 5.0 | 0.34 | 11.0 | 50 |
| Frame Shift Drive Interdictor | 3 | B | 2,540,160 | 8.0 | 0.41 | 12.0 | 50 |
| Frame Shift Drive Interdictor | 3 | A | 7,620,480 | 5.0 | 0.48 | 13.0 | 50 |
| Frame Shift Drive Interdictor | 4 | E | 263,420 | 10.0 | 0.25 | 12.0 | 50 |
| Frame Shift Drive Interdictor | 4 | D | 790,270 | 4.0 | 0.33 | 13.0 | 50 |
| Frame Shift Drive Interdictor | 4 | C | 2,370,820 | 10.0 | 0.41 | 14.0 | 50 |
| Frame Shift Drive Interdictor | 4 | B | 7,112,450 | 16.0 | 0.49 | 15.0 | 50 |
| Frame Shift Drive Interdictor | 4 | A | 21,337,340 | 10.0 | 0.57 | 16.0 | 50 |

## 实验武器稳定器 / 热排放稳定器（Experimental Weapon Stabiliser / Emissions Sink Stabiliser，iex）— 3 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 稳定上限 |
|------|------|------|------|------|------|------|
| Emissions Sink Stabiliser | 2 | F | 1,345,300 | 0.00 | 0.90 | `srshield` 50 / `srspeed` 75 |
| Experimental Weapon Stabiliser | 3 | F | 2,000,000 | 8.0 | 0.00 | 1 |
| Experimental Weapon Stabiliser | 5 | F | 4,000,000 | 20.0 | 0.00 | 2 |

## 无人机控制器功能总览

> 无人机（limpet）是占用货舱的消耗品，由控制器编程后发射；**class 决定同时控制数量，rating 影响控制距离与寿命**，可在空间站补充或用合成制作。**无人机无法在超巡中发射或工作，必须先退出超巡进入常规空间**。以下为各控制器的用途，具体级别/评级数值见后续小节。

| 控制器 | 功能 | 典型用途 |
|--------|------|----------|
| Collector（收集） | 回收货舱外的货物、材料与舷外物品；targeted 模式取一件后自毁，non-targeted 模式持续收集 | 采矿、打捞、捡材料 |
| Prospector（勘探） | 对小行星发射探针，显示成分与含量，并按评级提升碎片产出（1.0–3.5×） | 采矿必备 |
| Repair（维修） | 修复目标飞船的船体，是空间站外唯一的船体修复手段 | 深空自修、编队支援、AX 战后修船体 |
| Fuel Transfer（燃料传输） | 把自身燃料转给目标飞船 | 救援、编队支援 |
| Hatch Breaker（货舱破解） | 附着目标货舱门，强制抛出货物 | 海盗、打捞 |
| Decontamination（去污） | 清除目标船体的 caustic 腐蚀 | 反异形（AX） |
| Recon（侦察） | 黑入巨型船与设施的数据点 | 数据、任务 |
| Research（研究） | 从 Thargoid 或太空生物身上提取样本 | 反异形、外星生物学 |
| Multi（多用途） | 一个模块集成多种功能，组合见 Multi Limpet Controller 一节 | 节省槽位 |

## 收集型无人机控制器（Collector Limpet Controller，iclc）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 多目标速度 (m/s) |
|------|------|------|------|------|------|------|------|------|------|------|
| Collector Limpet Controller | 1 | E | 600 | 0.5 | 0.14 | 1 | 800 | 300 | 200 | 60 |
| Collector Limpet Controller | 1 | D | 1,200 | 0.5 | 0.18 | 1 | 600 | 600 | 200 | 60 |
| Collector Limpet Controller | 1 | C | 2,400 | 1.3 | 0.23 | 1 | 1,000 | 510 | 200 | 60 |
| Collector Limpet Controller | 1 | B | 4,800 | 2.0 | 0.28 | 1 | 1,400 | 420 | 200 | 60 |
| Collector Limpet Controller | 1 | A | 9,600 | 2.0 | 0.32 | 1 | 1,200 | 720 | 200 | 60 |
| Collector Limpet Controller | 3 | E | 5,400 | 2.0 | 0.20 | 2 | 880 | 300 | 200 | 60 |
| Collector Limpet Controller | 3 | D | 10,800 | 2.0 | 0.27 | 2 | 660 | 600 | 200 | 60 |
| Collector Limpet Controller | 3 | C | 21,600 | 5.0 | 0.34 | 2 | 1,100 | 510 | 200 | 60 |
| Collector Limpet Controller | 3 | B | 43,200 | 8.0 | 0.41 | 2 | 1,540 | 420 | 200 | 60 |
| Collector Limpet Controller | 3 | A | 86,400 | 8.0 | 0.48 | 2 | 1,320 | 720 | 200 | 60 |
| Collector Limpet Controller | 5 | E | 48,600 | 8.0 | 0.30 | 3 | 1,040 | 300 | 200 | 60 |
| Collector Limpet Controller | 5 | D | 97,200 | 8.0 | 0.40 | 3 | 780 | 600 | 200 | 60 |
| Collector Limpet Controller | 5 | C | 194,400 | 20.0 | 0.50 | 3 | 1,300 | 510 | 200 | 60 |
| Collector Limpet Controller | 5 | B | 388,800 | 32.0 | 0.60 | 3 | 1,820 | 420 | 200 | 60 |
| Collector Limpet Controller | 5 | A | 777,600 | 32.0 | 0.70 | 3 | 1,560 | 720 | 200 | 60 |
| Collector Limpet Controller | 7 | E | 437,400 | 32.0 | 0.41 | 4 | 1,360 | 300 | 200 | 60 |
| Collector Limpet Controller | 7 | D | 874,800 | 32.0 | 0.55 | 4 | 1,020 | 600 | 200 | 60 |
| Collector Limpet Controller | 7 | C | 1,749,600 | 80.0 | 0.69 | 4 | 1,700 | 510 | 200 | 60 |
| Collector Limpet Controller | 7 | B | 3,499,200 | 128.0 | 0.83 | 4 | 2,380 | 420 | 200 | 60 |
| Collector Limpet Controller | 7 | A | 6,998,400 | 128.0 | 0.97 | 4 | 2,040 | 720 | 200 | 60 |

## 探矿型无人机控制器（Prospector Limpet Controller，iplc）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 最大速度 (m/s) | 采矿加成 (x) |
|------|------|------|------|------|------|------|------|------|------|
| Prospector Limpet Controller | 1 | E | 600 | 1.3 | 0.18 | 1 | 3,000 | 200 | 1.0 |
| Prospector Limpet Controller | 1 | D | 1,200 | 0.5 | 0.14 | 1 | 4,000 | 200 | 2.0 |
| Prospector Limpet Controller | 1 | C | 2,400 | 1.3 | 0.23 | 1 | 5,000 | 200 | 2.5 |
| Prospector Limpet Controller | 1 | B | 4,800 | 2.0 | 0.32 | 1 | 6,000 | 200 | 3.0 |
| Prospector Limpet Controller | 1 | A | 9,600 | 1.3 | 0.28 | 1 | 7,000 | 200 | 3.5 |
| Prospector Limpet Controller | 3 | E | 5,400 | 5.0 | 0.27 | 2 | 3,300 | 200 | 1.0 |
| Prospector Limpet Controller | 3 | D | 10,800 | 2.0 | 0.20 | 2 | 4,400 | 200 | 2.0 |
| Prospector Limpet Controller | 3 | C | 21,600 | 5.0 | 0.34 | 2 | 5,500 | 200 | 2.5 |
| Prospector Limpet Controller | 3 | B | 43,200 | 8.0 | 0.48 | 2 | 6,600 | 200 | 3.0 |
| Prospector Limpet Controller | 3 | A | 86,400 | 5.0 | 0.41 | 2 | 7,700 | 200 | 3.5 |
| Prospector Limpet Controller | 5 | E | 48,600 | 20.0 | 0.40 | 4 | 3,900 | 200 | 1.0 |
| Prospector Limpet Controller | 5 | D | 97,200 | 8.0 | 0.30 | 4 | 5,200 | 200 | 2.0 |
| Prospector Limpet Controller | 5 | C | 194,400 | 20.0 | 0.50 | 4 | 6,500 | 200 | 2.5 |
| Prospector Limpet Controller | 5 | B | 388,800 | 32.0 | 0.72 | 4 | 7,800 | 200 | 3.0 |
| Prospector Limpet Controller | 5 | A | 777,600 | 20.0 | 0.60 | 4 | 9,100 | 200 | 3.5 |
| Prospector Limpet Controller | 7 | E | 437,400 | 80.0 | 0.55 | 8 | 5,100 | 200 | 1.0 |
| Prospector Limpet Controller | 7 | D | 874,800 | 32.0 | 0.41 | 8 | 6,800 | 200 | 2.0 |
| Prospector Limpet Controller | 7 | C | 1,749,600 | 80.0 | 0.69 | 8 | 8,500 | 200 | 2.5 |
| Prospector Limpet Controller | 7 | B | 3,499,200 | 128.0 | 0.97 | 8 | 10,200 | 200 | 3.0 |
| Prospector Limpet Controller | 7 | A | 6,998,400 | 80.0 | 0.83 | 8 | 11,900 | 200 | 3.5 |

## 维修型无人机控制器（Repair Limpet Controller，irlc）— 20 个变体

> **AX 用途**：反异形战斗后船体常残留腐蚀，先用 Decontamination 清除、再用 Repair 补船体；编队中也可互相维修。参见 [[anti-xeno]]。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 维修容量 |
|------|------|------|------|------|------|------|------|------|------|------|
| Repair Limpet Controller | 1 | E | 600 | 1.3 | 0.18 | 1 | 600 | 300 | 200 | 60 |
| Repair Limpet Controller | 1 | D | 1,200 | 0.5 | 0.14 | 1 | 800 | 300 | 200 | 60 |
| Repair Limpet Controller | 1 | C | 2,400 | 1.3 | 0.23 | 1 | 1,000 | 300 | 200 | 60 |
| Repair Limpet Controller | 1 | B | 4,800 | 2.0 | 0.32 | 1 | 1,200 | 300 | 200 | 60 |
| Repair Limpet Controller | 1 | A | 9,600 | 1.3 | 0.28 | 1 | 1,400 | 300 | 200 | 60 |
| Repair Limpet Controller | 3 | E | 5,400 | 5.0 | 0.27 | 2 | 660 | 300 | 200 | 180 |
| Repair Limpet Controller | 3 | D | 10,800 | 2.0 | 0.20 | 2 | 880 | 300 | 200 | 180 |
| Repair Limpet Controller | 3 | C | 21,600 | 5.0 | 0.34 | 2 | 1,100 | 300 | 200 | 180 |
| Repair Limpet Controller | 3 | B | 43,200 | 8.0 | 0.48 | 2 | 1,320 | 300 | 200 | 180 |
| Repair Limpet Controller | 3 | A | 86,400 | 5.0 | 0.41 | 2 | 1,540 | 300 | 200 | 180 |
| Repair Limpet Controller | 5 | E | 48,600 | 20.0 | 0.40 | 3 | 780 | 300 | 200 | 310 |
| Repair Limpet Controller | 5 | D | 97,200 | 8.0 | 0.30 | 3 | 1,040 | 300 | 200 | 310 |
| Repair Limpet Controller | 5 | C | 194,400 | 20.0 | 0.50 | 3 | 1,300 | 300 | 200 | 310 |
| Repair Limpet Controller | 5 | B | 388,800 | 32.0 | 0.72 | 3 | 1,560 | 300 | 200 | 310 |
| Repair Limpet Controller | 5 | A | 777,600 | 20.0 | 0.60 | 3 | 1,820 | 300 | 200 | 310 |
| Repair Limpet Controller | 7 | E | 437,400 | 80.0 | 0.55 | 4 | 1,020 | 300 | 200 | 450 |
| Repair Limpet Controller | 7 | D | 874,800 | 32.0 | 0.41 | 4 | 1,360 | 300 | 200 | 450 |
| Repair Limpet Controller | 7 | C | 1,749,600 | 80.0 | 0.69 | 4 | 1,700 | 300 | 200 | 450 |
| Repair Limpet Controller | 7 | B | 3,499,200 | 128.0 | 0.97 | 4 | 2,040 | 300 | 200 | 450 |
| Repair Limpet Controller | 7 | A | 6,998,400 | 80.0 | 0.83 | 4 | 2,380 | 300 | 200 | 450 |

> **维修容量 = 单架无人机一次投放能修复的船体总量**，只随控制器**级别（尺寸）**提高：1 级 60 → 3 级 180 → 5 级 310 → 7 级 450。同级内 E→A 的维修量完全相同，评级只影响活动范围（同级别 E 最短、A 最远）、质量与功耗（D 级最轻、功耗最低）；级别同时决定可同时活动的无人机数（1/2/3/4）与可携带数量，因此高级别控制器的总维修量也更高。长时间 AX 或救援优先选高级别；1 级只适合槽位紧张时的应急。

## 燃料传输无人机控制器（Fuel Transfer Limpet Controller，iftlc）— 20 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 燃料传输 (t) |
|------|------|------|------|------|------|------|------|------|------|------|
| Fuel Transfer Limpet Controller | 1 | E | 600 | 1.3 | 0.18 | 1 | 600 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 1 | D | 1,200 | 0.5 | 0.14 | 1 | 800 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 1 | C | 2,400 | 1.3 | 0.23 | 1 | 1,000 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 1 | B | 4,800 | 2.0 | 0.32 | 1 | 1,200 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 1 | A | 9,600 | 1.3 | 0.28 | 1 | 1,400 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 3 | E | 5,400 | 5.0 | 0.27 | 2 | 660 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 3 | D | 10,800 | 2.0 | 0.20 | 2 | 880 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 3 | C | 21,600 | 5.0 | 0.34 | 2 | 1,100 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 3 | B | 43,200 | 8.0 | 0.48 | 2 | 1,320 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 3 | A | 86,400 | 5.0 | 0.41 | 2 | 1,540 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 5 | E | 48,600 | 20.0 | 0.40 | 4 | 780 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 5 | D | 97,200 | 8.0 | 0.30 | 4 | 1,040 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 5 | C | 194,400 | 20.0 | 0.50 | 4 | 1,300 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 5 | B | 388,800 | 32.0 | 0.72 | 4 | 1,560 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 5 | A | 777,600 | 20.0 | 0.60 | 4 | 1,820 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 7 | E | 437,400 | 80.0 | 0.55 | 8 | 1,020 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 7 | D | 874,800 | 32.0 | 0.41 | 8 | 1,360 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 7 | C | 1,749,600 | 80.0 | 0.69 | 8 | 1,700 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 7 | B | 3,499,200 | 128.0 | 0.97 | 8 | 2,040 | 60 | 200 | 1 |
| Fuel Transfer Limpet Controller | 7 | A | 6,998,400 | 80.0 | 0.83 | 8 | 2,380 | 60 | 200 | 1 |

## 破舱型无人机控制器（Hatch Breaker Limpet Controller，ihblc）— 21 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 破解时间 (s) | 目标距离 (m) |
|------|------|------|------|------|------|------|------|------|------|------|------|
| Hatch Breaker Limpet Controller | 1 | E | 600 | 1.3 | 0.12 | 2 | 1,600 | 120 | 500 | 22 | 1,500 |
| Hatch Breaker Limpet Controller | 1 | D | 1,200 | 0.5 | 0.16 | 1 | 2,100 | 120 | 500 | 19 | 2,000 |
| Hatch Breaker Limpet Controller | 1 | C | 2,400 | 1.3 | 0.20 | 1 | 2,600 | 120 | 500 | 16 | 2,500 |
| Hatch Breaker Limpet Controller | 1 | B | 4,800 | 2.0 | 0.24 | 2 | 3,100 | 120 | 500 | 13 | 3,000 |
| Hatch Breaker Limpet Controller | 1 | A | 9,600 | 1.3 | 0.28 | 1 | 3,600 | 120 | 500 | 10 | 3,500 |
| Limpet Control | 1 | I | 18,040 | — | 0.40 | 2 | 1,000 | 60 | 200 | 5 | — |
| Hatch Breaker Limpet Controller | 3 | E | 5,400 | 5.0 | 0.18 | 4 | 1,720 | 120 | 500 | 17 | 1,620 |
| Hatch Breaker Limpet Controller | 3 | D | 10,800 | 2.0 | 0.24 | 3 | 2,260 | 120 | 500 | 14 | 2,160 |
| Hatch Breaker Limpet Controller | 3 | C | 21,600 | 5.0 | 0.30 | 3 | 2,800 | 120 | 500 | 12 | 2,700 |
| Hatch Breaker Limpet Controller | 3 | B | 43,200 | 8.0 | 0.36 | 4 | 3,340 | 120 | 500 | 10 | 3,240 |
| Hatch Breaker Limpet Controller | 3 | A | 86,400 | 5.0 | 0.42 | 3 | 3,870 | 120 | 500 | 7 | 3,780 |
| Hatch Breaker Limpet Controller | 5 | E | 48,600 | 20.0 | 0.30 | 9 | 2,080 | 120 | 500 | 11 | 1,980 |
| Hatch Breaker Limpet Controller | 5 | D | 97,200 | 8.0 | 0.40 | 6 | 2,740 | 120 | 500 | 10 | 2,640 |
| Hatch Breaker Limpet Controller | 5 | C | 194,400 | 20.0 | 0.50 | 7 | 3,400 | 120 | 500 | 8 | 3,300 |
| Hatch Breaker Limpet Controller | 5 | B | 388,800 | 32.0 | 0.60 | 9 | 4,060 | 120 | 500 | 6 | 3,960 |
| Hatch Breaker Limpet Controller | 5 | A | 777,600 | 20.0 | 0.70 | 6 | 4,720 | 120 | 500 | 5 | 4,620 |
| Hatch Breaker Limpet Controller | 7 | E | 437,400 | 80.0 | 0.42 | 18 | 2,680 | 120 | 500 | 6 | 2,580 |
| Hatch Breaker Limpet Controller | 7 | D | 874,800 | 32.0 | 0.56 | 12 | 3,540 | 120 | 500 | 5 | 3,440 |
| Hatch Breaker Limpet Controller | 7 | C | 1,749,600 | 80.0 | 0.70 | 15 | 4,400 | 120 | 500 | 4 | 4,300 |
| Hatch Breaker Limpet Controller | 7 | B | 3,499,200 | 128.0 | 0.84 | 18 | 5,260 | 120 | 500 | 3 | 5,160 |
| Hatch Breaker Limpet Controller | 7 | A | 6,998,400 | 80.0 | 0.98 | 12 | 6,120 | 120 | 500 | 2 | 6,020 |

## 去污型无人机控制器（Decontamination Limpet Controller，idlc）— 4 个变体

> **AX 腐蚀强度**：Scout 腐蚀飞弹的腐蚀较弱，八角爆炸后的腐蚀云极强，可能需要**不止一个**清洗无人机；吸附期间还能小幅修复船体。详见 [[thargoid-combat-mechanics]]。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 维修容量 |
|------|------|------|------|------|------|------|------|------|------|------|
| Decontamination Limpet Controller | 1 | E | 3,600 | 1.3 | 0.18 | 1 | 600 | 300 | 200 | 30 |
| Decontamination Limpet Controller | 3 | E | 16,200 | 2.0 | 0.20 | 2 | 880 | 300 | 200 | 70 |
| Decontamination Limpet Controller | 5 | E | 145,800 | 20.0 | 0.50 | 3 | 1,300 | 300 | 200 | 120 |
| Decontamination Limpet Controller | 7 | E | 1,312,200 | 128.0 | 0.97 | 4 | 2,040 | 300 | 200 | 180 |

## 侦察型无人机控制器（Recon Limpet Controller，inlc）— 4 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 最大速度 (m/s) | 破解时间 (s) |
|------|------|------|------|------|------|------|------|------|------|
| Recon Limpet Controller | 1 | E | 2,600 | 1.3 | 0.18 | 1 | 1,200 | 100 | 22 |
| Recon Limpet Controller | 3 | E | 8,200 | 2.0 | 0.20 | 1 | 1,400 | 100 | 17 |
| Recon Limpet Controller | 5 | E | 75,800 | 20.0 | 0.50 | 1 | 1,700 | 100 | 13 |
| Recon Limpet Controller | 7 | E | 612,200 | 128.0 | 0.97 | 1 | 2,000 | 100 | 10 |

## 研究型无人机控制器（Research Limpet Controller，islc）— 1 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) |
|------|------|------|------|------|------|------|------|------|------|
| Research Limpet Controller | 1 | E | 1,749,600 | 1.3 | 0.40 | 1 | 5,000 | 300 | 200 |

## 多用途无人机控制器（Multi Limpet Controller，imlc）— 11 个变体

> Odyssey Update 9（2021-12-09）加入 **Mining / Operations / Rescue / Universal / Xeno** 五个系列；Mk II Mining 是 Type-11 Prospector 的专属强化采矿版。多用途控制器在**普通舾装用 credits 出售**，不需要 Tech Broker 解锁；**全部不能工程改造**（没有 Lightweight / Reinforced / Shielded，只有 Collector / Prospector / Fuel Transfer / Hatch Breaker 四种基础控制器可改）。

### 功能矩阵

| 系列 | 支持的功能 | 同时活动上限 | 典型场景 |
|------|------------|--------------|----------|
| Mining | Collector + Prospector | C3：4；Mk II C5：14 | 采矿：一台模块同时补收集与勘探 |
| Operations | Collector + Hatch Breaker + Recon | 4 | Odyssey 行动/据点：捡货、开舱、黑数据点 |
| Rescue | Fuel Transfer + Hatch Breaker + Repair | 4 | 救援：输油、修船体、顺手开舱 |
| Xeno | Decontamination + Repair + Research | 4 | AX：去污、修船体、取样本 |
| Universal | 全部 8 种（上述所有功能） | 8 | 一槽通吃，但单项性能并非全部最强 |

### 工作机制

- **每次发射前选功能**：把模块绑到射击组后，可在射击组里切换或分别绑定它支持的吸附式无人机类型；**每架吸附式无人机只执行一种功能**，发射后不能中途改职。
- **共享活动上限**：`最大无人机` 是该模块所有功能合计的在飞数量。例：Mk II Mining 的 14 架包含所有 Prospector；Operations 的 4 架由 Collector / Hatch Breaker / Recon 共用。
- **共用一套飞行参数**：活动范围、寿命、速度由模块决定；维修容量、燃料传输量、破解时间等功能参数另列。表中 `—` 表示该列不适用于此功能或数据未提供。
- **启动 6 秒**：所有多用途控制器的 boot time 均为 6 s；被击毁或断电后重新上电需要等待。
- **不能改**：无工程改造；需要单项极限性能时仍应选专用控制器。

### 选型建议

- **T11 采矿**：Mk II Mining（5A，14 架，9,100 m）是专属槽位的默认答案；14 架要同时分给勘探与收集，不要全压收集。
- **通用大型船**：Universal C7 A 一台覆盖 8 种功能，适合探索/救援/多角色船；维修容量 310（专用 C7 A Repair 为 450）、燃料 1 t、破解 5 s（比专用 C3 A 的 7 s 更快），用一槽换覆盖面。
- **Odyssey 行动**：Operations C3 的 4 架共享，Collector / Hatch / Recon 要按任务阶段分配；C 级破解 16 s，B 级范围更大（3,100 m）但破解更慢（22 s）、寿命更短（420 s vs 510 s）。
- **AX 支援**：Xeno 提供去污 + 维修 + 研究，维修容量 70；需要更强维修时带专用 Repair。
- **纯采矿**：Mining C3 的 4 架与“C3 专用 Collector + C3 专用 Prospector”总数相同，但只占一个槽；代价是不能工程改造，活动范围/寿命也按模块固定。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 最大无人机 | 活动范围 (m) | 寿命 (s) | 最大速度 (m/s) | 多目标速度 (m/s) | 维修容量 | 燃料传输 (t) | 破解时间 (s) | 多用途类型 |
|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| Mining Multi-Limpet Controller | 3 | E | 15,000 | 12.0 | 0.50 | 4 | 3,300 | — | 200 | 60 | — | — | — | 采矿 |
| Rescue Limpet Controller | 3 | D | 30,000 | 8.0 | 0.40 | 4 | 2,100 | 300 | 500 | — | 60 | 1 | 19 | 救援 |
| Mining Multi-Limpet Controller | 3 | C | 50,000 | 10.0 | 0.35 | 4 | 5,000 | — | 200 | 60 | — | — | — | 采矿 |
| Operations Limpet Controller | 3 | C | 50,000 | 10.0 | 0.35 | 4 | 2,600 | 510 | 500 | 60 | — | — | 16 | 行动 |
| Rescue Limpet Controller | 3 | C | 50,000 | 10.0 | 0.35 | 4 | 2,600 | 300 | 500 | — | 60 | 1 | 16 | 救援 |
| Xeno Limpet Controller | 3 | C | 50,000 | 10.0 | 0.35 | 4 | 5,000 | 300 | 200 | — | 70 | — | — | 异形 |
| Operations Limpet Controller | 3 | B | 80,000 | 15.0 | 0.30 | 4 | 3,100 | 420 | 500 | 60 | — | — | 22 | 行动 |
| Xeno Limpet Controller | 3 | B | 80,000 | 15.0 | 0.30 | 4 | 5,000 | 300 | 200 | — | 70 | — | — | 异形 |
| Mk II Mining Multi-Limpet Controller | 5 | A | 2,332,800 | 64.0 | 1.40 | 14 | 9,100 | — | 200 | 176 | — | — | — | 采矿 |
| Universal Multi-Limpet Controller | 7 | C | 4,000,000 | 125.0 | 0.80 | 8 | 6,500 | — | 500 | 60 | 310 | 1 | 8 | 通用 |
| Universal Multi-Limpet Controller | 7 | A | 8,000,000 | 140.0 | 1.10 | 8 | 9,100 | — | 500 | 60 | 310 | 1 | 5 | 通用 |

> 表中数值为 EDSY 2026-10-21 的 `imlc` 数据；所有型号启动时间 6 s、均无工程改造。Mk II Mining 的 `reserved` 槽位只允许 Type-11 Prospector，其他船不能安装。

## 客舱（Passenger Cabin，ipc）— 23 个变体

> 客舱用于 [[missions#客运合同 (Passenger Contracts)]] 的 VIP/散客合同；Luxury 客舱只能装在 Beluga Liner、Dolphin、Orca 上。

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 客舱容量 | 客舱等级 |
|------|------|------|------|------|------|------|
| Economy Class Passenger Cabin | 2 | E | 4,320 | 2.5 | 2 | E |
| Mk II Economy Class Passenger Cabin | 2 | D | 5,750 | 2.5 | 3 | E |
| Economy Class Passenger Cabin | 3 | E | 8,670 | 5.0 | 4 | E |
| Mk II Economy Class Passenger Cabin | 3 | D | 11,540 | 5.0 | 6 | E |
| Business Class Passenger Cabin | 3 | D | 26,720 | 5.0 | 3 | B |
| Mk II Business Class Passenger Cabin | 3 | C | 35,610 | 5.0 | 4 | B |
| Economy Class Passenger Cabin | 4 | E | 18,960 | 10.0 | 8 | E |
| Mk II Economy Class Passenger Cabin | 4 | D | 25,270 | 10.0 | 12 | E |
| Business Class Passenger Cabin | 4 | D | 56,870 | 10.0 | 6 | B |
| Mk II Business Class Passenger Cabin | 4 | C | 75,820 | 10.0 | 9 | B |
| First Class Passenger Cabin | 4 | C | 170,600 | 10.0 | 3 | F |
| Economy Class Passenger Cabin | 5 | E | 34,960 | 20.0 | 16 | E |
| Mk II Economy Class Passenger Cabin | 5 | D | 46,610 | 20.0 | 24 | E |
| Business Class Passenger Cabin | 5 | D | 92,370 | 20.0 | 10 | B |
| Mk II Business Class Passenger Cabin | 5 | C | 123,150 | 20.0 | 15 | B |
| First Class Passenger Cabin | 5 | C | 340,540 | 20.0 | 6 | F |
| Luxury Class Passenger Cabin | 5 | B | 1,658,100 | 20.0 | 4 | L |
| Economy Class Passenger Cabin | 6 | E | 61,420 | 40.0 | 32 | E |
| Mk II Economy Class Passenger Cabin | 6 | D | 81,880 | 40.0 | 48 | E |
| Business Class Passenger Cabin | 6 | D | 184,240 | 40.0 | 16 | B |
| Mk II Business Class Passenger Cabin | 6 | C | 245,640 | 40.0 | 24 | B |
| First Class Passenger Cabin | 6 | C | 552,700 | 40.0 | 12 | F |
| Luxury Class Passenger Cabin | 6 | B | 4,974,300 | 40.0 | 8 | L |

## 行星车辆机库（Planetary Vehicle Hangar，ipvh）— 18 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 车库数 |
|------|------|------|------|------|------|------|
| Large Planetary Vehicle Hangar | 2 | F | 0 | 12.0 | 0.75 | 1 |
| Mk II Large Planetary Vehicle Hangar | 2 | F | 0 | 9.0 | 0.50 | 1 |
| Large Planetary Vehicle Hangar | 2 | F | 32,400 | 12.0 | 0.75 | 1 |
| Mk II Large Planetary Vehicle Hangar | 2 | F | 32,400 | 9.0 | 0.50 | 1 |
| Planetary Vehicle Hangar | 2 | G | 21,600 | 6.0 | 0.75 | 1 |
| Planetary Vehicle Hangar | 2 | H | 18,000 | 12.0 | 0.25 | 1 |
| Large Planetary Vehicle Hangar | 4 | F | 0 | 20.0 | 1.20 | 1 |
| Mk II Large Planetary Vehicle Hangar | 4 | F | 0 | 15.0 | 0.80 | 1 |
| Large Planetary Vehicle Hangar | 4 | F | 129,600 | 20.0 | 1.20 | 1 |
| Mk II Large Planetary Vehicle Hangar | 4 | F | 129,600 | 15.0 | 0.80 | 1 |
| Planetary Vehicle Hangar | 4 | G | 86,400 | 10.0 | 1.20 | 1 |
| Planetary Vehicle Hangar | 4 | H | 72,000 | 20.0 | 0.40 | 1 |
| Large Planetary Vehicle Hangar | 6 | F | 0 | 34.0 | 1.80 | 1 |
| Mk II Large Planetary Vehicle Hangar | 6 | F | 0 | 25.5 | 1.20 | 1 |
| Large Planetary Vehicle Hangar | 6 | F | 1,036,800 | 34.0 | 1.80 | 1 |
| Mk II Large Planetary Vehicle Hangar | 6 | F | 1,036,800 | 25.5 | 1.20 | 1 |
| Planetary Vehicle Hangar | 6 | G | 691,200 | 17.0 | 1.80 | 1 |
| Planetary Vehicle Hangar | 6 | H | 576,000 | 34.0 | 0.60 | 1 |

## 舰载机库（Vessel Hangar，ifh）— 12 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 质量 (t) | 功耗 (MW) | 机库位 | 总补充次数 |
|------|------|------|------|------|------|------|------|
| Vessel Hangar | 5 | D | 0 | 20.0 | 0.25 | 1 | 6 |
| Mk II Vessel Hangar | 5 | D | 0 | 10.0 | 0.25 | 1 | 6 |
| Vessel Hangar | 5 | D | 575,650 | 20.0 | 0.25 | 1 | 6 |
| Mk II Vessel Hangar | 5 | D | 794,390 | 10.0 | 0.25 | 1 | 6 |
| Vessel Hangar | 6 | D | 0 | 40.0 | 0.35 | 2 | 16 |
| Mk II Vessel Hangar | 6 | D | 0 | 20.0 | 0.35 | 2 | 16 |
| Vessel Hangar | 6 | D | 1,869,340 | 40.0 | 0.35 | 2 | 16 |
| Mk II Vessel Hangar | 6 | D | 2,579,690 | 20.0 | 0.35 | 2 | 16 |
| Vessel Hangar | 7 | D | 0 | 60.0 | 0.35 | 2 | 30 |
| Mk II Vessel Hangar | 7 | D | 0 | 30.0 | 0.35 | 2 | 30 |
| Vessel Hangar | 7 | D | 2,369,320 | 60.0 | 0.35 | 2 | 30 |
| Mk II Vessel Hangar | 7 | D | 3,269,660 | 30.0 | 0.35 | 2 | 30 |

> **机库位**是可同时存放/部署的机库数；**总补充次数**是两库合计可 3D 打印的架数（C6 = 8×2，C7 = 15×2）。每架被击毁后需 **80 秒** 重新打印；回站 **Restock** 以 **1,030 Cr/架** 补满次数。Mk II 版本质量为普通版一半、容量相同。Vessel Hangar 同时搭载 SLF 与 SLV（Nomad），Guardian 战斗机也用普通 Vessel Hangar。部署规则见 [[ship-operations#组队、共乘与舰载机]]。

## 停靠电脑 / 超巡辅助（Docking Computer / Supercruise Assist，ifa）— 3 个变体

| 名称 | 级别 | 评级 | 价格 (Cr) | 功耗 (MW) |
|------|------|------|------|------|
| Standard Docking Computer | 1 | E | 4,500 | 0.39 |
| Supercruise Assist | 1 | E | 9,120 | 0.30 |
| Advanced Docking Computer | 1 | E | 13,510 | 0.45 |

## 4.5.0.0 新增可选内部（Law & Disorder）

- **热排放稳定器（Emissions Sink Stabiliser）**：2 级，Copperhead 专属。静默飞行时护盾不再关闭（约 50% 上限），但降低武器 / 系统电容容量与回充、极速与 Boost。完整新模块清单见 [[modules]]。

## 机制补充

以下为 Fandom ED Wiki 对应模块页的使用机制（2026-11-12 抓取），补充表格之外的行为差异。

- **Shield Generator**：每船只能装一个；class 决定最小/最优/最大船体质量区间，rating 决定护盾强度（每级约 +7.5%，Fandom 观察值）。受击后回充会暂停，护盾破碎后按更慢的 broken regen 重建；SYS 电容负责供能，PD 的 SYS 充能率影响恢复速度。
- **Bi-Weave / Prismatic Shield Generator**：Bi-Weave 护盾容量较低但回充更快，适合持续战斗；Prismatic 容量更高但回充更慢、质量与功耗更大，适合护盾坦。两者都遵循同一 class/rating 质量区间规则。
- **Shield Cell Bank**：瞬间回复护盾，但不能恢复已经破碎的护盾；多台同时只有一台会激活，可做成 cascade（用完一台再开下一台）。从关闭状态开机需 25 s 才能使用第一发；激活有 spin-up，期间可被 Feedback Cascade 打断；使用会产生大量热。
- **AFMU**：只能修模块，不能修船体、发电机或自身；被修模块必须先关闭，修完需手动重新开启；消耗专用维修弹药。装两台 AFMU 可以互相维修。
- **HRP / MRP**：HRP 增加船体耐久与三系抗性，不增加护盾；MRP 吸收打到模块的伤害，保护内部模块，但对武器等外部模块只有约一半效果，且没有常规工程改造选项。
- **Guardian Shield Reinforcement（GSRP，社区也简称 SRP）**：可选内部模块，舾装归在 **Hull Reinforcements** 分类；提供固定护盾 MJ（1E 44 → 5D 215），多个可叠加，不随船体质量缩放，需守护者科技经纪商解锁一次后购买。**人类没有对应型号**——Shield Booster 是功能挂载、SCB 是瞬间回盾，别混为一种东西。
- **Meta-Alloy HRP**：只提供腐蚀抗性，不提供动能/热能/爆炸抗性，用于 Thargoid 武器或 Enzyme Missile 环境。
- **Fuel Scoop**：只在超巡中靠近可 scoop 的恒星时工作；scoop 率随级别/评级提高，同时受飞船散热能力限制。
- **FSD Interdictor**：只能在超巡使用；tether 最大时长 3–16 s（随 class/rating），有效距离 = 时长 × 速度；默认有效角度 50°。目标逃脱或遇到天体遮挡会中断。
- **Limpet Controller**：class 决定同时控制的吸附式无人机数量，rating 影响控制距离与寿命；吸附式无人机是占用货舱的消耗品，可在空间站补充或合成。工程改造只适用于 **Collector / Prospector / Fuel Transfer / Hatch Breaker** 四种基础控制器；Repair、Decontamination、Recon、Research 与所有 Multi（含 Universal、Mk II Mining）都没有改造选项。多用途控制器每次发射前选功能，所有功能共享同一个在飞上限。各类型功能见上文“无人机控制器功能总览”与“Multi Limpet Controller”一节。
- **Passenger Cabin**：Economy / Business / First / Luxury 四档；VIP 占整间客舱，普通乘客按座位；Luxury 只能装在 Dolphin、Orca、Beluga Liner；客舱不能装 Military 槽。
- **Planetary Vehicle Hangar**：只提供车库，不包含 SRV；需在行星表面或 Surface Port 部署。
- **Vessel Hangar**：仅部分舰船可装，搭载 SLF/SLV；**购买机库不含舰载机，SLF/SLV 需在 Outfitting 单独购买**；被击落的舰载机可在战斗中自动补充（80 秒/架，受总补充次数限制），回站 Restock 以 1,030 Cr/架补满次数。
- **Docking Computer / Supercruise Assist**：Standard Docking Computer 只自动 docking，Advanced 还自动起飞；SCA 部分自动化超巡航行。
- **Detailed Surface Scanner**：发射无限量探针，扫描行星/环带获取详细地图与成分。
- **Refinery**：把采集的碎片精炼为商品；bin 数量决定可同时处理的矿物种类。
- **Cargo Rack**：普通货舱；Corrosion Resistant 型才能安全运输 Thargoid Sensor 等腐蚀性货物。
- **Experimental Weapon Stabiliser**：提高可装实验/AX 武器数量（C3 为 5、C5 为 6），每船只能装一个。
- **守护者FSD增强器（Guardian FSD Booster）**：提供固定 ly 跳跃加成，需科技经纪商解锁，不能做常规工程改造。

## 数据说明

- 本页只列 stock 数值；工程改造、实验效果与材料见 [[engineering]]。
- 名称保留游戏内英文；类型名提供中英对照。
- 原始数据：`raw/module/`；字段说明见 `raw/module/README.md`。
- 与游戏内当前版本冲突时，以游戏内 outfitting 界面为准。

## 相关页面

- [[modules]] — 模块目录总览
- [[ships]] — 飞船属性与槽位
- [[engineering]] — 工程改造

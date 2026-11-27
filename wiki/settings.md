---
tags: [entity, settings]
type: entity
---

# 游戏设置 (Game Settings)

## 概述

设置入口在主选单 **Options**（选项）→ Graphics / Audio / Gameplay / Controls。设置因版本（Horizons / Odyssey）、平台与硬件差异很大，**没有统一的最优值**；下面只给出调整方向与常见注意点。控制键位见 [[ship-operations#推荐按键绑定]]。

## 画面（Graphics）

- **预设**：Low / Medium / High / Ultra / Custom。先用预设再逐项调；Odyssey 的地面场景（定居点、行星地表）比纯太空更吃性能。
- **分辨率与显示模式**：全屏/无边框窗口、渲染分辨率、垂直同步与帧率上限。高分辨率 + 高抗锯齿通常是最大性能开销。
- **常见高成本项**：阴影质量、地形/地表细节、环境光遮蔽、抗锯齿（FXAA / SSAA）、Bloom、粒子效果。帧数不足时优先降这些，而不是先降材质。
- **HDR / 色彩**：若显示器支持 HDR，需在系统和游戏内同时开启；否则用 SDR 避免过曝。
- **VR**：若使用 VR，注意 ASW/重投影与 HUD 缩放，单独保存一套画面预设。

## HUD 与可读性

- **HUD 缩放**：Odyssey 的步行/驾驶 HUD 可单独调大小；高分辨率屏幕上适当放大可读性更好。
- **色盲模式**：Options 中提供多种色盲辅助（针对红绿/蓝黄区分），战斗和信号识别都有帮助。
- **字幕**：可开关字幕、调整字幕大小与背景；语音语言与文字语言可分别设置。
- **雷达/指南针**：大小与透明度可按个人习惯调整；探索时常用方向指示与书签旗标。

## 音效（Audio）

- **音量分层**：主音量、音乐、音效（SFX）、语音/通讯各自独立；战斗时通常把音乐压低、SFX 与语音提高。
- **输出设备**：可指定系统默认之外的音频设备；用 VoiceAttack / EDDI 时，把 TTS 输出选到不影响游戏提示的通道，见 [[tools-and-resources]]。
- **声道**：按设备选 Stereo / 5.1 / 7.1；耳机用户用立体声 + 虚拟环绕即可。
- **语音语言**：飞船 AI 语音可换语言包；与界面文字语言分开。

## 语言（Language）

- 界面文字、语音、字幕语言可分别设置；部分旧版资料或活动页面只有英文。
- 中文社区术语对照见 [[abbreviations]] 与 `raw/glossary-zh-en.md`。

## 控制（Controls）

- 默认键位被社区普遍认为不顺手，强烈建议自定义；必改项（75% 油门、超巡/超空间分离、Plot Next System、FA Toggle）见 [[ship-operations#推荐按键绑定]]。
- 自定义绑定文件路径：`C:\Users\[用户]\AppData\Local\Frontier Developments\Elite Dangerous\Options\Bindings\`；**更新前备份该文件夹**。
- PvP / 逃生专用绑定与键位建议见 [[pvp]] 与 [[ship-operations#推荐按键绑定]]。

## 外部摄影机与自由视角

- **开启**：默认 `Ctrl + Alt + Space`；此时操作信息极少，不适合作为主视角，仅用于拍照。
- **外部摄影机**：`←/→` 切换固定机位；`左 Ctrl` 隐藏 UI；下方说明之外的按键仍可操作飞船。
- **自由视角**：在外部摄影机下按小键盘 `0`，进入后左上显示 `CAMERA CONTROL`，操作完全切换为镜头控制（`Q/E` 翻滚、`R/F` 上下、`A/S/D/W` 平移）。`SHIP CONTROLS` 切回飞船操作；`DETACH CAMERA` 让镜头脱离飞船固定在某处；`Backspace` 回外部摄影机；再按 `Ctrl + Alt + Space` 完全关闭。
- **自定义**：Options → Controls → General Controls 中的 **Camera Suite / Free Camera** 可改键位。

## 注意

- 设置随版本、平台与硬件变化；本页只给方向，不列“最佳数值”。
- 修改画面后建议先在空间站或低风险星系测试帧数，再出远门。
- 声音与 HUD 设置会影响战斗感知，进 Open 前先确认提示音与字幕可见，见 [[pvp]]。

## 相关页面

- [[new-player-guide]] — 新手入门与基础工具
- [[ship-operations]] — 推荐按键绑定、战斗与逃生操作
- [[pvp]] — PvP 逃生与约架规则
- [[tools-and-resources]] — VoiceAttack、EDDI、EDHM UI 等工具

## 来源

- [[source-ed-steam-beginner-guide]] 第一部分“入门与设置”（第 1–10 章）
- 游戏内 Options 界面的通用选项（2026-11-27 整理）

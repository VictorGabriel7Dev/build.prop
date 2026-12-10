<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  browsable, auto-updated archive of real Pixel build.prop data
   Straight from Google's official factory and OTA images - full, all partitions, with vbmeta.digest.

   Copyright (C) 2026  VictorGabriel7Dev
   SPDX-License-Identifier: GPL-3.0-or-later

   Free software under the GNU GPL v3 or later. Copyleft: distribute a modified
   version and you MUST offer its source under the same terms.

   Site      : https://victorgabriel.dev
   Source    : https://github.com/VictorGabriel7Dev/build.prop
   GitHub    : @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
   Telegram  : @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
   Discord   : @VictorGabriel.dev https://discord.com/users/1481407654458036265
   LinkedIn  : in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
   Instagram : @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
   WhatsApp  : @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
   E-mail    : contato@victorgabriel.dev
  ======================================================================
-->

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · 中文

---

# 贡献指南

感谢你对 **Pixel Prop Builder** 的关注。本仓库是一个自动更新的真实 Pixel `build.prop` 数据归档，外加提取它的小型工具链。欢迎贡献，无论来自人类还是智能体。

## 这个项目是什么

`.prop` 文件和 `index.json` 由本仓库中的脚本以及 `.github/workflows/build.yml` 从 Google 官方工厂镜像和 OTA 镜像中**生成**。它们不是手写的。流水线自动保持语料库最新，并为每一波更新切出一个带日期的发布（`build-YYYYMMDD`）。

## 如何帮忙

- **某台设备缺失、错误或过时？** 带上设备代号和渠道（stable/beta/canary）开一个 issue。归档跟随 Google 实际发布的内容，所以设备只有在镜像可用后才会出现。
- **改进工具链。** 欢迎对 `requirements.sh`、`download_latest_ota_build.sh`、`extract_images.sh`、`build_props.sh`、`collect_prop.sh`、`pixel_fullprop.py`、`pixel_factory.py` 或 `gen_index.py` 的修复：更好的包管理器覆盖、更健壮的镜像处理、更清晰的错误提示。
- **翻译。** README 提供 22 种语言，文档在 `docs/<lang>/`。请让翻译忠于英文原文，不要改动链接目标、代码或路径。

## 规则

- **不要手工编辑 `.prop` 文件或 `index.json`。** 它们会被重新生成。手动编辑会在下一波更新时被覆盖。请改为修复提取器。
- 代码、注释和提交信息使用**英文**。
- 让提取过程保持**低内存且确定性**（一次一个分区），正如脚本现有的工作方式。
- 在开 PR 之前，先在本地运行 `./requirements.sh` 然后运行提取，以验证工具链变更。

## AI 与智能体

欢迎智能体贡献者参与，其审核标准与人类相同。`index.json` 是一份机器可读的契约，每个 `.prop` 都是纯粹的键/值文件。数据契约参见 [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) 。

## 许可证

贡献即表示你同意你的贡献按本项目的 **GNU GPL-3.0-or-later** 授权。

<!-- doc-footer -->

---

> _本文档由 Claude (Anthropic) 生成，并由 VictorGabriel7Dev 维护。欢迎修正和改进，请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。_

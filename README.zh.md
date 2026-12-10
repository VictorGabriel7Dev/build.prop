<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  可浏览、自动更新的真实 Pixel build.prop 数据归档
   直接来自 Google 官方工厂镜像和 OTA 镜像 - 完整、涵盖所有分区、带 vbmeta.digest。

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · 中文

# Pixel Prop Builder

*一个可浏览、自动更新的真实 Pixel `build.prop` 数据归档，直接来自 Google 的官方镜像*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

一个按版本归档的仓库，收录每台近期 Pixel **每个渠道的最近 4 个版本**（stable、beta 和 canary），直接从 Google 官方工厂镜像和 OTA 镜像中提取。每条记录都是**完整的** `build.prop`，跨**所有分区**（system、system_ext、product、vendor、odm 以及 `_dlkm` 镜像）合并而成，并带有 **`ro.boot.vbmeta.digest`**（verified boot 哈希）。所有内容都存储在仓库中，索引在机器可读的 `index.json` 里，并作为发布资源发布。无需任何工具。

## 获取数据

三种方式，无需任何设置：

- **浏览仓库**：打开 [`<codename>/`](.) 并选择一个文件。按渠道命名：
  - `<codename>_<incremental>.prop` - stable
  - `<codename>_beta_<incremental>.prop` - beta
  - `<codename>_canary_<incremental>.prop` - canary
- **`index.json`**：一份机器可读的清单，将每台设备、渠道和最新版本映射起来，包含 `model`、`soc`、`first_api_level`、`security_patch`、`android`、`build`、`incremental` 和 `vbmeta_digest`。非常适合自动化和工具链。
- **Releases**：每个 `.prop` 都作为单独的附件（外加 `index.json`）附加到最新的[发布](https://github.com/VictorGabriel7Dev/build.prop/releases)（标记为 `build-YYYYMMDD`）。

每个 `.prop` 都是该确切设备和构建的完整、有序的属性集合 - 包含所有分区，外加 `ro.boot.vbmeta.digest`。

## 内容概览

- **每台近期 Pixel 设备**（Pixel 6 及更新机型）。
- **每台设备三个渠道** - stable、beta 和 canary，各自的最新构建（取决于 Google 实际发布的内容；部分全新设备在 canary 上仍然只有一两个构建）。
- **完整的 `build.prop`**，每个构建约 300-390 个属性，从所有分区合并而来。
- **`vbmeta.digest`**（verified boot 哈希）与属性一同存储。

## 自己构建一个

要在本地提取单个 `.prop` 而不是下载它，你需要一个类 Unix 环境（带 Bash 的 Linux 或 macOS），外加 `p7zip-full`、`e2fsprogs`、`erofs-utils`、`lz4`、`cpio`、`dos2unix`、`aria2`、`curl`、`xxd`、`jq`，以及 Python ≥3.8 和 `payload_dumper`。`requirements.sh` 可在大多数包管理器上安装这些依赖（apt、pacman、dnf、yum、zypper、apk、xbps、brew、Termux）。

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  cubs grizzly_beta
./extract_images.sh                                              # -> <codename>/<codename>_<build_id>.prop
```

支持的设备是 [Google Android Images](https://developers.google.com/android/images) 以及 [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota) 上的工厂镜像和 OTA 镜像。提取过程逐个读取每个 payload 分区（低内存占用），并处理 EROFS、ext4、sparse 以及 boot/init_boot 镜像。

## 自动化

归档会自动保持最新：当 Google 发布新构建时，它们会被提取（完整、所有分区、带 `vbmeta.digest`），新的 `.prop` 会被提交到 `<codename>/` 下，`index.json` 会被刷新，并切出一个带日期的发布（`build-YYYYMMDD`），以便关注者在每一波更新时都收到通知。

还提供一个通用的、按需触发的 `.github/workflows/build.yml`（`workflow_dispatch`），作为手动构建某台设备最新 `.prop` 的后备方案。

## AI 智能体

本语料库的构建目标是供程序和智能体使用，而不仅仅是供人阅读。`index.json` 是一份机器可读的契约（设备、渠道、最新构建，以及关键指纹字段），每个 `.prop` 都是纯粹的键/值文件，带日期的发布则单独附上每个 `.prop`。欢迎智能体和自动化贡献者参与，其审核标准与人类相同。关于数据契约以及如何使用它，参见 [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) 。

## 文档

完整文档位于 [Wiki](../../wiki) ，每种语言一个页面。它涵盖数据格式、语料库的文件结构以及智能体契约。

- [AI 智能体](docs/AI-AGENTS.md)：面向程序和智能体的数据契约。
- [数据格式](docs/DATA-FORMAT.md)：每个 `.prop` 和 `index.json` 字段的含义。
- [文件结构](docs/FILE-STRUCTURE.md)：语料库和仓库的布局方式。

## 致谢

本项目是 **[@T3SL4](https://github.com/0x11DFE)** 的 **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** 的 fork，后者开创了从 OTA 到 prop 的提取流水线。原始作品的全部功劳归其作者所有。

## 另见

- [**mtproto-store**](https://github.com/VictorGabriel7Dev/mtproto-store)：通过一个小巧的 Go CLI 把 Telegram 当作对象存储。
- [**telegram-antispam-bot**](https://github.com/VictorGabriel7Dev/telegram-antispam-bot)：用于 Telegram 群组的反垃圾信息审核机器人。

## 联系方式

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## 商标

Android、Pixel 和 Google 是 Google LLC 的商标。本项目是一个独立的公开数据归档，与 Google 没有关联，也未获得 Google 的认可或赞助。

## 许可证

**GNU GPL-3.0-or-later** - 参见 [LICENSE](LICENSE)。Copyleft：任何分发修改版本的人都必须在相同条款下提供其源代码。

## 标签

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

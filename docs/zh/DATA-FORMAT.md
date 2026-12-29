<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  browsable, auto-updated archive of real Pixel build.prop data
   Straight from Google's official factory and OTA images: full, all partitions, with vbmeta.digest.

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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · 中文

---

# 数据格式

语料库的每个组成部分的含义。

## `.prop` 文件

每个 `<codename>/<codename>[_<channel>]_<incremental>.prop` 都是某一确切设备和构建的**完整** `build.prop`，采用标准的 Android 属性格式：

- `key=value`，每行一个属性。
- 以 `#` 开头的行是注释（仅头部横幅）。
- 属性**跨所有分区合并**：system、system_ext、product、vendor、odm 以及 `_dlkm` 镜像。真实设备会从所有这些分区组合出 `build.prop`。语料库重现了这个组合后的视图。
- verified boot 哈希以 **`ro.boot.vbmeta.digest`**（设备 `vbmeta` 的小写十六进制 SHA-256）的形式包含在属性旁边。每个完整构建都有该值。
- 每个构建的属性数量通常约为 300-390 个。缺少某个分区或属性少于 250 个的文件属于不完整的提取，会保留在仓库中，但不会列入 `index.json`。

渠道编码在文件名中：无中缀 = stable（即 `index.json` 中的 `release` 渠道），`_beta_` = beta，`_canary_` = canary。`<incremental>` 是 Google 的构建 incremental 编号。

## `index.json`

位于仓库根目录的一份机器可读清单。两个顶层字段：`generated` 是生成该清单时的 UTC 时间戳（`YYYY-MM-DDTHH:MM:SSZ`），`devices` 是以代号为键的对象（代号已排序）。每个代号携带硬件元数据（`model`、`soc`、`first_api_level`、`vbmeta_public_key_digest`）以及一个 `channels` 映射。每个渠道（`release`、`beta`、`canary`）描述其最新构建并列出近期的构建：

| 字段 | 含义 |
|---|---|
| `model` | 营销名称（例如 `Pixel 8a`）。设备级。 |
| `soc` | 片上系统。设备级。 |
| `first_api_level` | `ro.product.first_api_level`（设备出厂时搭载的 API）。设备级。 |
| `vbmeta_public_key_digest` | 用于验证设备 `vbmeta` 的公钥的 SHA-256，在所有渠道中都相同。从 Android 16 起，引导加载程序以 `ro.boot.vbmeta.public_key_digest` 的形式提供该摘要，因此它不在 `.prop` 文件中。设备级。 |
| `latest` | 渠道最新 `.prop` 的仓库相对路径。等于 `builds[0].prop`。 |
| `build` | 最新构建的构建 ID（例如 `BP31.250610.004`）。 |
| `incremental` | 最新构建的构建 incremental 编号。 |
| `security_patch` | 最新构建的 `ro.build.version.security_patch`。 |
| `android` | 最新构建的 Android 版本。 |
| `vbmeta_digest` | 最新构建的 `ro.boot.vbmeta.digest`。 |
| `source` | 生成已提交语料的流水线（`ci` 或 `seed`）。 |
| `builds` | 渠道的近期构建，最新在前（最多 8 个）。每个条目：`prop`（`.prop` 的仓库相对路径）、`build`、`incremental`、`security_patch`、`android`、`vbmeta_digest`。 |
| `archive` | 该渠道中仍保留在仓库里的较旧完整构建的 incremental 编号，从新到旧。仅在存在此类构建时出现。设备加 incremental 可唯一确定某个渠道中的一个构建，因此请在此处或 `builds` 中查找构建，不要推断其渠道。 |

现有字段名是稳定的。可能会新增字段，但不会重命名任何字段。源构建中没有值的字段会被省略，因此除 `prop` 和 `incremental` 外，构建的所有字段都应视为可选。

## 发布

每一波数据都是一个标记为 `build-YYYYMMDD` 的发布（同一天的第二波会加上 `.2`），单独附上该波的 `.prop` 文件，外加 `index.json`。如需整个归档的固定快照，请使用该发布的标签。如需始终最新的数据，请使用 `main` 分支的 `raw`。

## 签名

`index.json` 及其 `builds` 中列出的每个 `.prop` 旁边都有一个位于 `<path>.sig` 的分离签名：一行，`fp-victorgabriel7dev-buildprop-v1:<base64>`，其中 base64 是对该文件字节的小写 hex SHA-256 的 Ed25519 签名。公钥以原始形式（32 字节）发布在 `keyring/fp-victorgabriel7dev-buildprop-v1.pub`，因此 feed 可以独立验证：重新计算文件的 SHA-256 hex，将 `.sig` 从 base64 解码，并用任意 Ed25519 验证器对照该密钥进行校验。强制校验签名的消费方会在每个文件旁获取 `<path>.sig`，并在不匹配或缺少签名时拒绝。仅列在 `archive` 中的构建可能没有签名，发布资源也不附带 `.sig`。每次数据更新后，新签名会稍后发布到 `main`：如果在那里遇到尚未更新或缺失的签名，请稍后重试，不要在未验证的情况下接受文件。发布的标签在新签名之前创建，并且永远不会改变：其中的 `index.json` 无法通过验证，而从标签获取的 `.prop` 应对照 `main` 上对应的 `.sig` 进行校验。如果因文件后来被更正而导致该校验失败，请使用 `main` 上的文件。

## 事实来源

所有内容都从 Google 官方工厂镜像和 OTA 镜像中提取（[Google Android Images](https://developers.google.com/android/images)、[Beta OTA 页面](https://developer.android.com/about/versions/18/download-ota)）。没有任何内容是手写的。布局方式参见 [FILE-STRUCTURE](FILE-STRUCTURE.md)，使用契约参见 [AI-AGENTS](AI-AGENTS.md)。

<!-- doc-footer -->

---

> _本文档由 Claude (Anthropic) 生成，并由 VictorGabriel7Dev 维护。欢迎修正和改进，请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。_

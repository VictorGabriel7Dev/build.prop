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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · 中文

---

# AI 智能体

本语料库的构建目标是供程序和智能体使用，而不仅仅是供人阅读。本页就是数据契约。

## 你会得到什么

- **`index.json`**（位于仓库根目录）：一份机器可读的清单，将每台设备映射到它的各个渠道，每个渠道附带其最近的构建以及最新构建的指纹字段。这是入口点，先读它。
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**：某一确切设备和构建的完整、合并后的 `build.prop`。纯 `key=value` 行，每个属性一行。
- **带日期的发布**（标记为 `build-YYYYMMDD`）：单独附上该波的 `.prop` 文件，外加 `index.json`。关注发布即可在每一波更新时收到通知。

## `index.json` 结构

`devices` 将每个代号映射到它的硬件元数据（`model`、`soc`、`first_api_level`、`vbmeta_public_key_digest`）和一个 `channels` 映射。每个渠道（`release` 即 stable、`beta`、`canary`）携带其最新构建的字段，外加一个按从新到旧排列、包含最近构建的 `builds` 列表：

```json
{
  "generated": "2026-12-15T05:59:47Z",
  "devices": {
    "akita": {
      "model": "Pixel 8a",
      "soc": "Google Tensor G3",
      "first_api_level": 34,
      "vbmeta_public_key_digest": "<sha256 hex>",
      "channels": {
        "release": {
          "latest": "akita/akita_16937301.prop",
          "build": "CP4A.261205.008.B2",
          "incremental": "16937301",
          "security_patch": "2026-12-05",
          "android": "17",
          "vbmeta_digest": "<sha256 hex>",
          "source": "ci",
          "builds": [
            {
              "prop": "akita/akita_16937301.prop",
              "build": "CP4A.261205.008.B2",
              "incremental": "16937301",
              "security_patch": "2026-12-05",
              "android": "17",
              "vbmeta_digest": "<sha256 hex>"
            }
          ],
          "archive": ["16820155", "16712086"]
        }
      }
    }
  }
}
```

字段名是稳定的。随时间推移可能会新增字段，但现有字段不会被重命名。请使用 `latest` 字段（或任意 `builds[].prop`）来定位 `.prop`，不要手工重建路径。没有值的字段会被省略。

仍保留在仓库里的较旧完整构建，会按 incremental 列在该渠道的 `archive` 中，仅在存在此类构建时出现。设备加 incremental 可唯一确定某个渠道中的一个构建，因此要了解某个构建属于哪个渠道，请在 `builds` 和 `archive` 中查找它的 incremental。不要根据构建 ID 推断渠道。

## `.prop` 结构

每个 `.prop` 都是该构建的**完整**属性集合，跨**所有分区**（system、system_ext、product、vendor、odm 以及 `_dlkm` 镜像）合并而成，外加 verified boot 哈希 `ro.boot.vbmeta.digest`。它是一个纯属性文件：`key=value`，每行一个，注释以 `#` 开头。把它作为标准的 Android `build.prop` 来解析。

## 如何使用

1. 从仓库 raw 获取 `index.json`。
2. 选择你需要的设备和渠道，读取它的 `latest`（或任意 `builds[].prop`）。
3. 从仓库 raw 获取那个 `.prop`。
4. 解析 `key=value` 行，忽略注释行。
5. 要信任获取到的内容，请验证 `main` 分支上位于 `<path>.sig` 的分离签名，参见 [DATA-FORMAT](DATA-FORMAT.md)。

如需始终最新的数据，请从 `main` 分支获取 `raw`。如需固定的、某一时间点的快照，请从某个发布的标签获取 `raw`：它包含截至该波的整个归档。

## 作为智能体贡献

欢迎智能体和自动化贡献者参与，其审核标准与人类相同。不要手工编辑 `.prop` 或 `index.json`（它们会被重新生成）。请改为提出工具链变更。参见 [CONTRIBUTING](CONTRIBUTING.md)。

<!-- doc-footer -->

---

> _本文档由 Claude (Anthropic) 生成，并由 VictorGabriel7Dev 维护。欢迎修正和改进，请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。_

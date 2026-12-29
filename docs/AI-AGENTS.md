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

> **Languages:** English · [العربية](ar/AI-AGENTS.md) · [Čeština](cs/AI-AGENTS.md) · [Deutsch](de/AI-AGENTS.md) · [Español](es/AI-AGENTS.md) · [فارسی](fa/AI-AGENTS.md) · [Français](fr/AI-AGENTS.md) · [हिन्दी](hi/AI-AGENTS.md) · [Bahasa Indonesia](id/AI-AGENTS.md) · [Italiano](it/AI-AGENTS.md) · [日本語](ja/AI-AGENTS.md) · [한국어](ko/AI-AGENTS.md) · [Nederlands](nl/AI-AGENTS.md) · [Polski](pl/AI-AGENTS.md) · [Português](pt/AI-AGENTS.md) · [Русский](ru/AI-AGENTS.md) · [Svenska](sv/AI-AGENTS.md) · [ไทย](th/AI-AGENTS.md) · [Türkçe](tr/AI-AGENTS.md) · [Українська](uk/AI-AGENTS.md) · [Tiếng Việt](vi/AI-AGENTS.md) · [中文](zh/AI-AGENTS.md)

---

# AI agents

This corpus is built to be consumed by programs and agents, not only read by people. This page is the data contract.

## What you get

- **`index.json`** at the repository root: a machine-readable manifest mapping every device to its channels, each with its recent builds and the fingerprint fields of the latest. This is the entry point, read it first.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: the full, merged `build.prop` for one exact device and build. Plain `key=value` lines, one per property.
- **Dated releases** tagged `build-YYYYMMDD`: the `.prop` files of that wave attached individually, plus `index.json`. Watch the releases to be notified of each wave.

## `index.json` shape

`devices` maps each codename to its hardware metadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) and a `channels` map. Each channel (`release` for stable, `beta`, `canary`) carries its newest build's fields plus a `builds` list of the recent builds, newest first:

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

Field names are stable. New fields may be added over time but existing ones are not renamed. Use the `latest` field (or any `builds[].prop`) to locate a `.prop`, do not reconstruct the path by hand. Fields with no value are omitted.

Older complete builds that are still in the repository are listed by incremental in the channel's `archive`, present only when there are any. A device plus an incremental identifies one build in one channel, so to learn which channel a build belongs to, look its incremental up in `builds` and `archive`. Do not infer the channel from the build ID.

## `.prop` shape

Each `.prop` is the **full** property set for that build, merged across **every partition** (system, system_ext, product, vendor, odm and the `_dlkm` images), plus the verified-boot hash `ro.boot.vbmeta.digest`. It is a plain properties file: `key=value`, one per line, comments start with `#`. Parse it as a standard Android `build.prop`.

## How to consume

1. Fetch `index.json` raw from the repo.
2. Pick the device and channel you need, read its `latest` (or any `builds[].prop`).
3. Fetch that `.prop` raw from the repo.
4. Parse `key=value` lines, ignore comment lines.
5. To trust what you fetched, verify its detached signature at `<path>.sig` on the `main` branch, see [DATA-FORMAT](DATA-FORMAT.md).

For always-latest data, fetch `raw` from the `main` branch. For a pinned, point-in-time snapshot, fetch `raw` from the tag of a release: it holds the whole archive as of that wave.

## Contributing as an agent

Agent and automation contributors are welcome, held to the same review bar as humans. Do not hand-edit `.prop` or `index.json` (they are regenerated). Propose toolchain changes instead. See [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](../CONTRIBUTING.md)._

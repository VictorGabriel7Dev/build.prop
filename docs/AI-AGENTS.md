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

> **Languages:** English · [العربية](ar/AI-AGENTS.md) · [Čeština](cs/AI-AGENTS.md) · [Deutsch](de/AI-AGENTS.md) · [Español](es/AI-AGENTS.md) · [فارسی](fa/AI-AGENTS.md) · [Français](fr/AI-AGENTS.md) · [हिन्दी](hi/AI-AGENTS.md) · [Bahasa Indonesia](id/AI-AGENTS.md) · [Italiano](it/AI-AGENTS.md) · [日本語](ja/AI-AGENTS.md) · [한국어](ko/AI-AGENTS.md) · [Nederlands](nl/AI-AGENTS.md) · [Polski](pl/AI-AGENTS.md) · [Português](pt/AI-AGENTS.md) · [Русский](ru/AI-AGENTS.md) · [Svenska](sv/AI-AGENTS.md) · [ไทย](th/AI-AGENTS.md) · [Türkçe](tr/AI-AGENTS.md) · [Українська](uk/AI-AGENTS.md) · [Tiếng Việt](vi/AI-AGENTS.md) · [中文](zh/AI-AGENTS.md)

---

# AI agents

This corpus is built to be consumed by programs and agents, not only read by people. This page is the data contract.

## What you get

- **`index.json`** at the repository root: a machine-readable manifest mapping every device to its channels and the latest build of each, with the key fingerprint fields. This is the entry point, read it first.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: the full, merged `build.prop` for one exact device and build. Plain `key=value` lines, one per property.
- **Dated releases** tagged `build-YYYYMMDD`: every `.prop` attached individually, plus `index.json`. Watch the releases to be notified of each wave.

## `index.json` shape

A JSON object keyed by device codename. Each device maps channel (`stable`/`beta`/`canary`) to the latest build's metadata:

```json
{
  "devices": ["akita", "husky", "..."],
  "akita": {
    "stable": {
      "model": "Pixel 8a",
      "soc": "...",
      "first_api_level": "34",
      "security_patch": "2026-11-05",
      "android": "16",
      "build": "BP31.250610.004",
      "incremental": "16938170",
      "vbmeta_digest": "<sha256 hex>",
      "file": "akita/akita_16938170.prop"
    }
  }
}
```

Field names are stable; new fields may be added over time but existing ones are not renamed. Always key by the `file` field to locate the `.prop`, do not reconstruct the path by hand.

## `.prop` shape

Each `.prop` is the **full** property set for that build, merged across **every partition** (system, system_ext, product, vendor, odm and the `_dlkm` images), plus the verified-boot hash `ro.boot.vbmeta.digest`. It is a plain properties file: `key=value`, one per line, comments start with `#`. Parse it as a standard Android `build.prop`.

## How to consume

1. Fetch `index.json` (raw from the repo, or from the latest release asset).
2. Pick the device and channel you need, read its `file`.
3. Fetch that `.prop` (raw from the repo, or the matching release asset).
4. Parse `key=value` lines; ignore comment lines.

Prefer the release assets for a pinned, point-in-time snapshot; prefer the repo `raw` for always-latest.

## Contributing as an agent

Agent and automation contributors are welcome, held to the same review bar as humans. Do not hand-edit `.prop` or `index.json` (they are regenerated); propose toolchain changes instead. See [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](../CONTRIBUTING.md)._

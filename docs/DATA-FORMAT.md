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

> **Languages:** English · [العربية](ar/DATA-FORMAT.md) · [Čeština](cs/DATA-FORMAT.md) · [Deutsch](de/DATA-FORMAT.md) · [Español](es/DATA-FORMAT.md) · [فارسی](fa/DATA-FORMAT.md) · [Français](fr/DATA-FORMAT.md) · [हिन्दी](hi/DATA-FORMAT.md) · [Bahasa Indonesia](id/DATA-FORMAT.md) · [Italiano](it/DATA-FORMAT.md) · [日本語](ja/DATA-FORMAT.md) · [한국어](ko/DATA-FORMAT.md) · [Nederlands](nl/DATA-FORMAT.md) · [Polski](pl/DATA-FORMAT.md) · [Português](pt/DATA-FORMAT.md) · [Русский](ru/DATA-FORMAT.md) · [Svenska](sv/DATA-FORMAT.md) · [ไทย](th/DATA-FORMAT.md) · [Türkçe](tr/DATA-FORMAT.md) · [Українська](uk/DATA-FORMAT.md) · [Tiếng Việt](vi/DATA-FORMAT.md) · [中文](zh/DATA-FORMAT.md)

---

# Data format

What each piece of the corpus means.

## The `.prop` files

Each `<codename>/<codename>[_<channel>]_<incremental>.prop` is the **full** `build.prop` for one exact device and build, in standard Android properties format:

- `key=value`, one property per line.
- Lines starting with `#` are comments (header banner only).
- Properties are **merged across every partition**: system, system_ext, product, vendor, odm and the `_dlkm` images. A real device composes `build.prop` from all of these. The corpus reproduces that composed view.
- The verified-boot hash is included as **`ro.boot.vbmeta.digest`** (lowercase hex SHA-256 of the device's `vbmeta`), alongside the properties. Some older builds lack it.
- Count is typically ~300-390 properties per build.

Channel is encoded in the filename: no infix = stable, `_beta_` = beta, `_canary_` = canary. The `<incremental>` is Google's build incremental number.

## `index.json`

A machine-readable manifest at the repository root. Two top-level fields: `generated`, the UTC timestamp the manifest was built (`YYYY-MM-DDTHH:MM:SSZ`), and `devices`, an object keyed by codename (codenames sorted). Each codename carries hardware metadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) and a `channels` map. Each channel (`release`, `beta`, `canary`) describes its newest build and lists the recent ones:

| Field | Meaning |
|---|---|
| `model` | Marketing name (e.g. `Pixel 8a`). Device level. |
| `soc` | System-on-chip. Device level. |
| `first_api_level` | `ro.product.first_api_level` (the API the device launched on). Device level. |
| `vbmeta_public_key_digest` | SHA-256 of the public key that signs the device's `vbmeta`, the same in every channel. From Android 16 on, the bootloader exposes it as `ro.boot.vbmeta.public_key_digest`, so it is not part of the `.prop` files. Device level. |
| `latest` | Repo-relative path to the newest `.prop` of the channel. Equals `builds[0].prop`. |
| `build` | Build ID of the newest build (e.g. `BP31.250610.004`). |
| `incremental` | Build incremental number of the newest build. |
| `security_patch` | `ro.build.version.security_patch` of the newest build. |
| `android` | Android version of the newest build. |
| `vbmeta_digest` | The `ro.boot.vbmeta.digest` of the newest build. |
| `source` | Pipeline that produced the committed corpus (`ci` or `seed`). |
| `builds` | Recent builds of the channel, newest first (up to 8). Each entry: `prop` (repo-relative `.prop` path), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Incrementals of the older builds of the channel that are still in the repository, newest first. Present only when there are any. Device plus incremental identifies one build in one channel, so look a build up here or in `builds` instead of inferring its channel. |

Existing field names are stable. New fields may be added, none are renamed. A field with no value in the source build is omitted, so treat every field of a build except `prop` and `incremental` as optional.

## Releases

Each data wave is a release tagged `build-YYYYMMDD`, with every `.prop` attached individually plus `index.json`. Use a release for a pinned snapshot, or the repo `raw` for always-latest.

## Signatures

`index.json` and every `.prop` it lists have a detached signature beside them at `<path>.sig`: one line, `fp-victorgabriel7dev-buildprop-v1:<base64>`, where the base64 is an Ed25519 signature over the lowercase-hex SHA-256 of the file's bytes. The public key is published raw (32 bytes) at `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, so the feed verifies on its own: recompute the file's SHA-256 hex, base64-decode the `.sig`, and check it against that key with any Ed25519 verifier. A consumer that enforces signatures fetches `<path>.sig` next to each file and rejects on a mismatch or a missing signature. Older archived builds outside `index.json` may have no signature, and release assets ship without `.sig` files. After a data wave the new signatures follow shortly, so on a stale signature retry later instead of accepting the file unverified.

## Source of truth

Everything is extracted from Google's official factory and OTA images ([Google Android Images](https://developers.google.com/android/images), [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota)). Nothing is hand-written. See [FILE-STRUCTURE](FILE-STRUCTURE.md) for how it is laid out and [AI-AGENTS](AI-AGENTS.md) for the consumption contract.

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](../CONTRIBUTING.md)._

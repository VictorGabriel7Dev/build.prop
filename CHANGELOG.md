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

# Changelog

All notable changes to this project are documented here. Dated data releases are tagged `build-YYYYMMDD` and are cut automatically as Google publishes new builds. This file tracks changes to the project itself (tooling, structure, documentation), not every data wave.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Full project documentation set under `docs/` (AI agents data contract, data format, file structure), one page per language, mirrored to the Wiki.
- Governance: `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`.
- README banner, `AI agents`, `Documentation`, `Trademarks` and `Tags` sections.
- Detached Ed25519 signatures beside every `.prop` and `index.json` (`<path>.sig`), verifiable against the public key published under `keyring/`, so the feed can be checked without any external key.
- `index.json` now lists the recent builds of each channel (`builds`, newest first) alongside the latest, so a consumer can pick an earlier build.

### Changed
- README `Contact` section renamed to `Contacts`.
- Prose clause separators normalized.

### Security
- Hardened the extraction workflow against shell injection by passing dispatch inputs through the environment instead of inline interpolation, and pinned the checkout action to a fixed major version.

## Earlier

The corpus has been maintained and auto-updated since 2026. Each data wave is a dated release (`build-YYYYMMDD`) with every `.prop` attached individually plus `index.json`. See the [releases](https://github.com/VictorGabriel7Dev/build.prop/releases) for the full history of data updates.

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md)._

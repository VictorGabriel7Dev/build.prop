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
- Detached Ed25519 signatures beside `index.json` and every `.prop` it lists (`<path>.sig`), verifiable against the public key published under `keyring/`, so the feed can be checked without any external key.
- `index.json` now lists the recent builds of each channel (`builds`, newest first) alongside the latest, so a consumer can pick an earlier build.
- `index.json` lists the older builds still in the repository (`archive`), so device plus incremental resolves the channel of every build. The generator refuses to write an index where a build sits in two channels.
- `index.json` carries `vbmeta_public_key_digest` per device, the SHA-256 of the key that verifies its `vbmeta`, recorded in `<codename>/vbmeta_public_key.sha256` and checked on every extraction.

### Changed
- README `Contact` section renamed to `Contacts`.
- Prose clause separators normalized.
- `download_latest_ota_build.sh` downloads over a single connection and looks up Android 18 betas by default.
- The README teaches local extraction with `pixel_fullprop.py`, the extractor the pipeline uses. `requirements.sh` installs `payload_dumper` in `./.venv` and checks every command the extraction needs.
- A second wave on the same day gets its own release (`build-YYYYMMDD.2`), so a tag always holds the whole archive as of its wave.
- Translations reviewed in full against the English pages, in all 21 languages.
- Artifact and checkout actions updated to their current major versions.
- The agent data contract documents `archive` and signature verification, and the file-structure page lists the bundled tools.

### Fixed
- `index.json`, `.sig` and the public key keep their exact bytes on every checkout, so signatures also verify on Windows clones.
- Documentation of the data contract: which files are signed, which fields are optional, and how the pipeline is triggered.
- A failed artifact download now fails the run instead of being reported as a run with nothing new.
- `VENDORED.md` states the correct license and checksum for `lpunpack.py`.
- An extraction that fails or comes out incomplete now fails the run and is never published, instead of ending as a quiet run.
- The Wiki home pages show the project description again, in every language, instead of a banner rule.
- A failed build no longer holds back the other builds of the same device in that run.
- A data wave is applied to the current branch tip and the index regenerated on it, so a commit that lands during the run neither rejects the wave nor leaves the index behind.
- A wave with only a new device is published, and re-running a run whose release upload failed completes that release.
- An empty answer from Google is reported as an error instead of a run with nothing new. When Google only stops serving one device in one source, that is a warning.
- `blazer`, `frankel` and `mustang` beta 16708287, which lacked the product partition, are complete, and 22 older stable builds gained `ro.boot.vbmeta.digest`.
- The manual scripts run as documented: they are executable, name beta builds correctly, merge every partition, keep the download when extraction fails and return an error when no `.prop` is written.
- Four older builds that only had a partial property set (`raven`, `bluejay` and `oriole` 15435411, `tokay` beta 16451184) are now complete, with `ro.boot.vbmeta.digest`.
- `index.json` lists complete builds only: every partition present, not just a minimum number of properties. CI fails on a partial `.prop` without a complete copy and on a manifest out of step with the files.
- `collect_prop.sh` never replaces a fuller `.prop` with a smaller one.
- The extractor names `payload_dumper` as the cause when that tool fails.
- The index generator refuses a build listed twice for the same device and replaces `index.json` atomically.

### Security
- Hardened the extraction workflow against shell injection by passing dispatch inputs through the environment instead of inline interpolation.

## Earlier

The corpus has been maintained and auto-updated since 2026. Each data wave is a dated release (`build-YYYYMMDD`) with the `.prop` files of that wave attached individually plus `index.json`. See the [releases](https://github.com/VictorGabriel7Dev/build.prop/releases) for the full history of data updates.

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md)._

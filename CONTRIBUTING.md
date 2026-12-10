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

> **Languages:** English · [العربية](docs/ar/CONTRIBUTING.md) · [Čeština](docs/cs/CONTRIBUTING.md) · [Deutsch](docs/de/CONTRIBUTING.md) · [Español](docs/es/CONTRIBUTING.md) · [فارسی](docs/fa/CONTRIBUTING.md) · [Français](docs/fr/CONTRIBUTING.md) · [हिन्दी](docs/hi/CONTRIBUTING.md) · [Bahasa Indonesia](docs/id/CONTRIBUTING.md) · [Italiano](docs/it/CONTRIBUTING.md) · [日本語](docs/ja/CONTRIBUTING.md) · [한국어](docs/ko/CONTRIBUTING.md) · [Nederlands](docs/nl/CONTRIBUTING.md) · [Polski](docs/pl/CONTRIBUTING.md) · [Português](docs/pt/CONTRIBUTING.md) · [Русский](docs/ru/CONTRIBUTING.md) · [Svenska](docs/sv/CONTRIBUTING.md) · [ไทย](docs/th/CONTRIBUTING.md) · [Türkçe](docs/tr/CONTRIBUTING.md) · [Українська](docs/uk/CONTRIBUTING.md) · [Tiếng Việt](docs/vi/CONTRIBUTING.md) · [中文](docs/zh/CONTRIBUTING.md)

---

# Contributing

Thanks for your interest in **Pixel Prop Builder**. This repository is an auto-updated archive of real Pixel `build.prop` data plus the small toolchain that extracts it. Contributions are welcome, from people and from agents alike.

## What this project is

The `.prop` files and `index.json` are **generated** from Google's official factory and OTA images by the scripts in this repository and by `.github/workflows/build.yml`. They are not hand-written. The pipeline keeps the corpus current automatically and cuts a dated release (`build-YYYYMMDD`) for every wave.

## How to help

- **A device is missing, wrong or stale?** Open an issue with the device codename and the channel (stable/beta/canary). The archive follows what Google actually publishes, so a device only appears once an image is available.
- **Improve the toolchain.** Fixes to `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` or `gen_index.py` are welcome: better package-manager coverage, more robust image handling, clearer errors.
- **Translations.** The README ships in 22 languages and the docs in `docs/<lang>/`. Keep a translation faithful to the English source and do not touch link targets, code or paths.

## Rules

- **Do not hand-edit `.prop` files or `index.json`.** They are regenerated; a manual edit is overwritten on the next wave. Fix the extractor instead.
- **English** for code, comments and commit messages.
- Keep the extraction **low-memory and deterministic** (one partition at a time), the way the scripts already work.
- Run `./requirements.sh` then the extraction locally to verify a toolchain change before opening a PR.

## AI and agents

Agent contributors are welcome, held to the same review bar as humans. `index.json` is a machine-readable contract and each `.prop` is a plain key/value file. See [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) for the data contract.

## License

By contributing you agree that your contribution is licensed under the project's **GNU GPL-3.0-or-later**.

<!-- doc-footer -->

---

> _This documentation was generated with Claude (Anthropic) and is maintained by VictorGabriel7Dev. Corrections and improvements are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md)._

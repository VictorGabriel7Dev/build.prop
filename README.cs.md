<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  procházitelný, automaticky aktualizovaný archiv skutečných dat build.prop pro Pixel
   Přímo z oficiálních továrních a OTA obrazů Googlu: kompletní, všechny oddíly, s vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · Čeština · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Procházitelný, automaticky aktualizovaný archiv skutečných dat `build.prop` pro Pixel, přímo z oficiálních obrazů Googlu*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Verzovaný archiv **nejnovějších sestavení z každého kanálu** (stable, beta a canary) pro každý současný Pixel, extrahovaný přímo z oficiálních továrních a OTA obrazů Googlu. Každá položka je **kompletní** `build.prop`, sloučený napříč **všemi oddíly** (system, system_ext, product, vendor, odm a obrazy `_dlkm`), a obsahuje **`ro.boot.vbmeta.digest`** (hash verified boot). Vše je uloženo v repozitáři, indexováno ve strojově čitelném `index.json` a publikováno jako přílohy vydání. Nejsou potřeba žádné nástroje.

## Získat data

Tři způsoby, bez nutnosti nastavení:

- **Procházet repozitář**, otevřete [`<codename>/`](.) a vyberte soubor. Pojmenování podle kanálu:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, strojově čitelný manifest mapující každé zařízení, kanál a nejnovější sestavení, s `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` a `vbmeta_digest`. Ideální pro automatizaci a nástroje.
- **Vydání**, každý soubor `.prop` je přiložen samostatně (plus `index.json`) k nejnovějšímu [vydání](https://github.com/VictorGabriel7Dev/build.prop/releases) (se značkou `build-YYYYMMDD`).

**Ověřit:** `index.json` a každý `.prop`, který uvádí, je dodáván s odpojeným podpisem Ed25519 (`<path>.sig`), ověřitelným proti veřejnému klíči v `keyring/`, takže data se ověří sama.

Každý `.prop` je kompletní, uspořádaná sada vlastností pro přesně dané zařízení a sestavení, všechny oddíly, plus `ro.boot.vbmeta.digest`.

## Co je uvnitř

- **Každé současné zařízení Pixel** (Pixel 6 a novější).
- **Tři kanály na zařízení**, stable, beta a canary, nejnovější sestavení každého z nich (podle toho, co Google skutečně publikuje. Některá zcela nová zařízení mají zatím jen jedno nebo dvě sestavení na canary).
- **Kompletní `build.prop`** na každé sestavení (~300-390 vlastností), sloučený ze všech oddílů.
- **`vbmeta.digest`** (hash verified boot) uložený spolu s vlastnostmi.

## Sestavit svépomocí

Chcete-li extrahovat jeden `.prop` lokálně místo jeho stažení, potřebujete prostředí podobné Unixu (Linux nebo macOS s Bash) plus `p7zip-full`, `e2fsprogs`, `erofs-utils`, `lz4`, `cpio`, `dos2unix`, `aria2`, `curl`, `xxd`, `jq` a Python ≥3.8 s `payload_dumper`. `requirements.sh` nainstaluje závislosti ve většině správců balíčků (apt, pacman, dnf, yum, zypper, apk, xbps, brew, Termux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

Podporovaná zařízení jsou tovární a OTA obrazy na [Google Android Images](https://developers.google.com/android/images) a [stránkách Beta OTA](https://developer.android.com/about/versions/17/download-ota). Extrakce čte každý oddíl payloadu po jednom (nízká spotřeba paměti) a zpracovává obrazy EROFS, ext4, sparse a boot/init_boot.

## Automatizace

Archiv se automaticky udržuje aktuální: jakmile Google publikuje nová sestavení, jsou extrahována (kompletně, všechny oddíly, s `vbmeta.digest`), nové `.prop` jsou commitovány do `<codename>/`, `index.json` je obnoven a je vytvořeno datované vydání (`build-YYYYMMDD`), aby byli sledující upozorněni na každou vlnu.

Celý proces běží v `.github/workflows/build.yml`. Lze jej také spustit na vyžádání (`workflow_dispatch`) pro vybraná zařízení a kanály.

## AI agenti

Korpus je vytvořen tak, aby jej konzumovaly programy a agenti, nejen aby jej četli lidé. `index.json` je strojově čitelný kontrakt (zařízení, kanál, nejnovější sestavení, s klíčovými poli otisku), každý `.prop` je prostý soubor klíč/hodnota a datovaná vydání přikládají každý `.prop` samostatně. Přispěvatelé z řad agentů a automatizace jsou vítáni, platí pro ně stejná laťka recenze jako pro lidi. Datový kontrakt a způsob, jak jej konzumovat, najdete v [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md).

## Dokumentace

Kompletní dokumentace žije na [Wiki](../../wiki), jedna stránka na jazyk. Pokrývá datový formát, strukturu souborů korpusu a kontrakt pro agenty.

- [AI agenti](docs/AI-AGENTS.md), datový kontrakt pro programy a agenty.
- [Datový formát](docs/DATA-FORMAT.md), co znamená každé pole `.prop` a `index.json`.
- [Struktura souborů](docs/FILE-STRUCTURE.md), jak jsou korpus a repozitář uspořádány.

## Poděkování

Tento projekt je fork **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** od **[@T3SL4](https://github.com/0x11DFE)**, který jako první vytvořil pipeline pro extrakci prop z OTA. Veškeré uznání za původní práci patří jejímu autorovi.

## Viz také

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: použijte Telegram jako úložiště objektů z drobného Go CLI.

## Kontakty

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Ochranné známky

Android, Pixel a Google jsou ochranné známky společnosti Google LLC. Tento projekt je nezávislý archiv veřejně dostupných dat a není spojen se společností Google, ani jí není schvalován či sponzorován.

## Licence

**GNU GPL-3.0-or-later**, viz [LICENSE](LICENSE). Copyleft: každý, kdo distribuuje upravenou verzi, musí nabídnout její zdrojový kód za stejných podmínek.

## Štítky

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

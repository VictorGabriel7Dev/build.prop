<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  bläddringsbart, automatiskt uppdaterat arkiv med riktiga Pixel-build.prop-data
   Direkt från Googles officiella factory- och OTA-avbilder: fullständigt, alla partitioner, med vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · Svenska · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Ett bläddringsbart, automatiskt uppdaterat arkiv med riktiga Pixel-`build.prop`-data, direkt från Googles officiella avbilder*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Ett versionshanterat arkiv med **de senaste byggena i varje kanal** (stable, beta och canary) för varje modern Pixel, extraherat direkt från Googles officiella fabriks- och OTA-avbilder. Varje post är den **fullständiga** `build.prop`, sammanslagen över **varje partition** (system, system_ext, product, vendor, odm och `_dlkm`-avbilderna), och innehåller **`ro.boot.vbmeta.digest`** (verified boot-hash). Allt lagras i förvaret, indexeras i en maskinläsbar `index.json` och publiceras som release-tillgångar. Inga verktyg krävs.

## Hämta data

Tre sätt, ingen konfiguration behövs:

- **Bläddra i förvaret**, öppna [`<codename>/`](.) och välj en fil. Namngivning per kanal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, ett maskinläsbart manifest som kopplar varje enhet och kanal till dess senaste bygge, med `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` och `vbmeta_digest`. Perfekt för automatisering och verktyg.
- **Releaser**, varje datavåg är en [release](https://github.com/VictorGabriel7Dev/build.prop/releases) taggad `build-YYYYMMDD`, med den vågens `.prop`-filer bifogade individuellt, plus `index.json`.

**Verifiera:** i förvaret har `index.json` och varje `.prop` som listas i dess `builds` en fristående Ed25519-signatur (`<path>.sig`), verifierbar mot den publika nyckeln i `keyring/`, så att datan kan verifieras på egen hand.

Varje `.prop` är den fullständiga, organiserade uppsättningen egenskaper för exakt den enheten och det bygget, alla partitioner, plus `ro.boot.vbmeta.digest`.

## Vad som finns inuti

- **Varje modern Pixel-enhet** (Pixel 6 och nyare).
- **Tre kanaler per enhet**, stable, beta och canary, de senaste byggena av var och en, beroende på vad Google faktiskt publicerar. Vissa helt nya enheter har hittills bara ett bygge eller två på canary.
- **Fullständig `build.prop`** per bygge (~300-390 egenskaper), sammanslagen från alla partitioner.
- **`vbmeta.digest`** (verified boot-hashen) lagrad tillsammans med egenskaperna.

## Bygg en själv

För att extrahera en `.prop` lokalt i stället för att ladda ner den behöver du Linux med Bash och Python 3.9 eller senare. `requirements.sh` installerar allt annat (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` och några vanliga verktyg) med din distributions pakethanterare.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` tar ett eller flera kodnamn avgränsade med kommatecken, `--tracks` valfria av `stable`, `beta` och `canary`, och `--per-track` anger hur många av de senaste byggena av varje. Enheter som stöds är de som har fabriks- eller OTA-avbilder på [Google Android Images](https://developers.google.com/android/images) och [Beta OTA-sidorna](https://developer.android.com/about/versions/18/download-ota). Varje bygge innebär en nedladdning på några gigabyte. EROFS-, ext4-, sparse- och `super.img`-avbilder hanteras.

## Automatisering

Arkivet hålls automatiskt aktuellt: när Google publicerar nya byggen extraheras de (fullständigt, alla partitioner, med `vbmeta.digest`), de nya `.prop` committas under `<codename>/`, `index.json` uppdateras och en daterad release (`build-YYYYMMDD`) skapas så att de som bevakar förvaret aviseras om varje våg.

Pipelinen är `.github/workflows/build.yml`. Den kan också köras på begäran (`workflow_dispatch`) för valda enheter och kanaler.

## AI-agenter

Korpusen är byggd för att konsumeras av program och agenter, inte bara läsas av människor. `index.json` är ett maskinläsbart kontrakt (enhet, kanal, senaste bygge, med de viktigaste fingeravtrycksfälten), varje `.prop` är en vanlig nyckel/värde-fil, och varje daterad release bifogar sin vågs `.prop`-filer individuellt. Agent- och automatiseringsbidrag är välkomna, med samma granskningskrav som för människor. Se [`docs/AI-AGENTS.md`](docs/sv/AI-AGENTS.md) för datakontraktet och hur du konsumerar det.

## Dokumentation

Fullständig dokumentation finns i [Wikin](../../wiki), en sida per språk. Den täcker dataformatet, korpusens filstruktur och agentkontraktet.

- [AI-agenter](docs/sv/AI-AGENTS.md), datakontraktet för program och agenter.
- [Dataformat](docs/sv/DATA-FORMAT.md), vad varje `.prop`- och `index.json`-fält betyder.
- [Filstruktur](docs/sv/FILE-STRUCTURE.md), hur korpusen och förvaret är upplagda.

## Tack

Det här projektet är en fork av **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** av **[@T3SL4](https://github.com/0x11DFE)**, som var först med OTA-till-prop-extraktionspipelinen. All heder för det ursprungliga arbetet går till dess upphovsman.

## Se även

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: använd Telegram som ett objektlager från ett litet Go-CLI.

## Kontakter

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Varumärken

Android, Pixel och Google är varumärken som tillhör Google LLC. Det här projektet är ett oberoende arkiv av offentligt tillgängliga data och är inte anslutet till, godkänt av eller sponsrat av Google.

## Licens

**GNU GPL-3.0-or-later**, se [LICENSE](LICENSE). Copyleft: den som distribuerar en modifierad version måste erbjuda dess källkod under samma villkor.

## Taggar

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

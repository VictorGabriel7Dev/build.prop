<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  doorzoekbaar, automatisch bijgewerkt archief van echte Pixel build.prop-gegevens
   Rechtstreeks uit Googles officiële factory- en OTA-images: volledig, alle partities, met vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · Nederlands · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Een doorzoekbaar, automatisch bijgewerkt archief van echte Pixel-`build.prop`-gegevens, rechtstreeks uit Googles officiële images*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Een geversioneerd archief van de **recente builds van elk kanaal** (stable, beta en canary) voor elke recente Pixel, rechtstreeks uit Googles officiële factory- en OTA-images geëxtraheerd. Elk item is de **volledige** `build.prop`, samengevoegd uit **alle partities** (system, system_ext, product, vendor, odm en de `_dlkm`-images), en bevat de **`ro.boot.vbmeta.digest`** (verified-boot-hash). Alles wordt in de repository opgeslagen, geïndexeerd in een machineleesbare `index.json` en gepubliceerd als release-assets. Geen tools nodig.

## Gegevens ophalen

Drie manieren, geen installatie nodig:

- **Doorzoek de repository**, open [`<codename>/`](.) en kies een bestand. Naamgeving per kanaal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, een machineleesbaar manifest dat elk apparaat en kanaal aan de nieuwste build ervan koppelt, met `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` en `vbmeta_digest`. Ideaal voor automatisering en tooling.
- **Releases**, elke datagolf is een [release](https://github.com/VictorGabriel7Dev/build.prop/releases), getagd met `build-YYYYMMDD`, met de `.prop`-bestanden van die golf afzonderlijk bijgevoegd, plus `index.json`.

**Verifieer:** in de repository hebben `index.json` en elke `.prop` die in de `builds` ervan staat een losstaande Ed25519-handtekening (`<path>.sig`), controleerbaar met de publieke sleutel in `keyring/`, zodat de gegevens onafhankelijk te verifiëren zijn.

Elke `.prop` is de volledige, geordende set eigenschappen voor precies dat apparaat en die build, alle partities, plus `ro.boot.vbmeta.digest`.

## Wat zit erin

- **Elk recent Pixel-apparaat** (Pixel 6 en nieuwer).
- **Drie kanalen per apparaat**, stable, beta en canary, de nieuwste builds van elk, afhankelijk van wat Google daadwerkelijk publiceert. Sommige gloednieuwe apparaten hebben voorlopig pas een build of twee op canary.
- **Volledige `build.prop`** per build (~300-390 eigenschappen), samengevoegd uit alle partities.
- **`vbmeta.digest`** (de verified-boot-hash) opgeslagen naast de eigenschappen.

## Zelf bouwen

Om een `.prop` lokaal te extraheren in plaats van hem te downloaden, heb je Linux met Bash en Python 3.9 of nieuwer nodig. `requirements.sh` installeert al het andere (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` en een paar gangbare tools) met de pakketbeheerder van je distributie.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` accepteert een of meer codenames, gescheiden door komma's, `--tracks` een willekeurige keuze uit `stable`, `beta` en `canary`, en `--per-track` het aantal recente builds van elk. Ondersteunde apparaten zijn die met factory- of OTA-images op [Google Android Images](https://developers.google.com/android/images) en de [Beta-OTA-pagina's](https://developer.android.com/about/versions/18/download-ota). Elke build is een download van enkele gigabytes. EROFS-, ext4-, sparse- en `super.img`-images worden verwerkt.

## Automatisering

Het archief blijft automatisch actueel: zodra Google nieuwe builds publiceert, worden ze geëxtraheerd (volledig, alle partities, met `vbmeta.digest`), de nieuwe `.prop` worden vastgelegd onder `<codename>/`, `index.json` wordt vernieuwd en er wordt een gedateerde release (`build-YYYYMMDD`) uitgebracht, zodat volgers van elke golf op de hoogte worden gebracht.

De pipeline is `.github/workflows/build.yml`. Je kunt die ook op aanvraag (`workflow_dispatch`) draaien voor gekozen apparaten en kanalen.

## AI-agents

Het corpus is gebouwd om door programma's en agents gebruikt te worden, niet alleen door mensen gelezen te worden. `index.json` is een machineleesbaar contract (apparaat, kanaal, nieuwste build, met de belangrijkste fingerprint-velden), elke `.prop` is een eenvoudig key/value-bestand en elke gedateerde release bevat de `.prop`-bestanden van zijn golf als afzonderlijke bijlagen. Bijdragers die agents of automatisering zijn, zijn welkom en worden bij reviews langs dezelfde lat gelegd als mensen. Zie [`docs/AI-AGENTS.md`](docs/nl/AI-AGENTS.md) voor het datacontract en hoe je het gebruikt.

## Documentatie

De volledige documentatie staat in de [Wiki](../../wiki), één pagina per taal. Die behandelt het dataformaat, de bestandsstructuur van het corpus en het agent-contract.

- [AI-agents](docs/nl/AI-AGENTS.md), het datacontract voor programma's en agents.
- [Dataformaat](docs/nl/DATA-FORMAT.md), wat elk `.prop`- en `index.json`-veld betekent.
- [Bestandsstructuur](docs/nl/FILE-STRUCTURE.md), hoe het corpus en de repository zijn opgebouwd.

## Dankbetuigingen

Dit project is een fork van **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** door **[@T3SL4](https://github.com/0x11DFE)**, die de OTA-naar-prop-extractiepipeline als eerste ontwikkelde. Alle erkenning voor het oorspronkelijke werk gaat naar de auteur ervan.

## Zie ook

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: gebruik Telegram als objectopslag vanuit een kleine Go-CLI.

## Contactgegevens

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Handelsmerken

Android, Pixel en Google zijn handelsmerken van Google LLC. Dit project is een onafhankelijk archief van publiek beschikbare gegevens en is niet verbonden met, onderschreven door of gesponsord door Google.

## Licentie

**GNU GPL-3.0-or-later**, zie [LICENSE](LICENSE). Copyleft: wie een gewijzigde versie verspreidt, moet de broncode ervan onder dezelfde voorwaarden aanbieden.

## Labels

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

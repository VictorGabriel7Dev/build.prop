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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · Nederlands · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Beveiligingsbeleid

## Reikwijdte

**Pixel Prop Builder** is een archief van **publieke** gegevens, de `build.prop`-eigenschappen die Google publiceert in zijn officiële factory- en OTA-images, plus de toolchain die ze extraheert. De repository bevat geen geheimen, inloggegevens of privégegevens, en de `.prop`-bestanden bevatten alleen publiek beschikbare apparaateigenschappen.

Beveiligingsrelevante kwesties zijn daarom beperkt tot de **toolchain** (de extractiescripts en de workflow), bijvoorbeeld:

- een afhankelijkheid of image-verwerkingsstap die tijdens de extractie niet-vertrouwde code zou kunnen uitvoeren
- een verkeerd geconfigureerde workflow die een token zou kunnen lekken of iets onbedoelds zou kunnen publiceren
- een supply-chain-probleem in `requirements.sh` of de submodule(s)
- een ondertekend bestand (`index.json` of een `.prop`) waarvan de handtekening niet klopt met de sleutel in `keyring/`

## Melden

Meld het alsjeblieft privé in plaats van een publiek issue te openen:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Vermeld wat je hebt gevonden, hoe het te reproduceren is en de impact. Je krijgt een bevestiging en, zodra het is aangepakt, vermelding in de changelog als je dat wilt.

## Buiten de reikwijdte

- De inhoud van de `.prop`-gegevens zelf (het zijn publieke Google-gegevens).
- Apparaten die ontbreken of verouderd zijn, dat is een normaal issue, geen beveiligingsmelding.

<!-- doc-footer -->

---

> _Deze documentatie is gegenereerd met Claude (Anthropic) en wordt onderhouden door VictorGabriel7Dev. Correcties en verbeteringen zijn welkom, zie [CONTRIBUTING.md](CONTRIBUTING.md)._

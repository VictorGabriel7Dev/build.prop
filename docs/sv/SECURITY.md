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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · Svenska · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Säkerhetspolicy

## Omfattning

**Pixel Prop Builder** är ett arkiv med **offentliga** data, `build.prop`-egenskaperna som Google publicerar i sina officiella factory- och OTA-avbilder, plus verktygskedjan som extraherar dem. Förvaret innehåller inga hemligheter, autentiseringsuppgifter eller privata data, och `.prop`-filerna innehåller endast offentligt tillgängliga enhetsegenskaper.

Säkerhetsrelevanta problem är därför begränsade till **verktygskedjan** (extraktionsskripten och arbetsflödet), till exempel:

- ett beroende eller ett avbildshanteringssteg som skulle kunna köra opålitlig kod under extraktionen
- en felkonfiguration av arbetsflödet som skulle kunna läcka en token eller publicera något oavsiktligt
- ett leveranskedjeproblem i `requirements.sh` eller submodulen/submodulerna
- en signerad fil (`index.json` eller en `.prop`) vars signatur inte går att verifiera mot nyckeln i `keyring/`

## Rapportering

Rapportera privat i stället för att öppna ett offentligt issue:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Inkludera vad du hittade, hur det kan reproduceras och vilken påverkan det har. Du får en bekräftelse och, när det är åtgärdat, erkännande i ändringsloggen om du vill.

## Inte inom omfattningen

- Innehållet i själva `.prop`-datan (det är offentliga Google-data).
- Enheter som saknas eller är inaktuella, det är ett vanligt issue, inte en säkerhetsrapport.

<!-- doc-footer -->

---

> _Denna dokumentation genererades med Claude (Anthropic) och underhålls av VictorGabriel7Dev. Rättelser och förbättringar välkomnas, se [CONTRIBUTING.md](CONTRIBUTING.md)._

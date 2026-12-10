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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · Svenska · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Bidra

Tack för ditt intresse för **Pixel Prop Builder**. Det här förvaret är ett automatiskt uppdaterat arkiv med riktiga Pixel-`build.prop`-data plus den lilla verktygskedjan som extraherar dem. Bidrag är välkomna, från både människor och agenter.

## Vad det här projektet är

`.prop`-filerna och `index.json` **genereras** från Googles officiella factory- och OTA-avbilder av skripten i det här förvaret och av `.github/workflows/build.yml`. De är inte handskrivna. Pipelinen håller korpusen aktuell automatiskt och skapar en daterad release (`build-YYYYMMDD`) för varje våg.

## Hur du kan hjälpa till

- **Saknas en enhet, är den fel eller inaktuell?** Öppna ett issue med enhetens kodnamn och kanalen (stable/beta/canary). Arkivet följer vad Google faktiskt publicerar, så en enhet dyker bara upp när en avbild är tillgänglig.
- **Förbättra verktygskedjan.** Rättningar i `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` eller `gen_index.py` är välkomna: bättre täckning av pakethanterare, robustare avbildshantering, tydligare fel.
- **Översättningar.** README levereras på 22 språk och dokumentationen i `docs/<lang>/`. Håll en översättning trogen den engelska källan och rör inte länkmål, kod eller sökvägar.

## Regler

- **Handredigera inte `.prop`-filer eller `index.json`.** De regenereras; en manuell ändring skrivs över vid nästa våg. Rätta extraktorn i stället.
- **Engelska** för kod, kommentarer och commit-meddelanden.
- Håll extraktionen **lågminnes och deterministisk** (en partition i taget), så som skripten redan fungerar.
- Kör `./requirements.sh` och sedan extraktionen lokalt för att verifiera en ändring i verktygskedjan innan du öppnar en PR.

## AI och agenter

Agentbidrag är välkomna, med samma granskningskrav som för människor. `index.json` är ett maskinläsbart kontrakt och varje `.prop` är en vanlig nyckel/värde-fil. Se [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) för datakontraktet.

## Licens

Genom att bidra godkänner du att ditt bidrag licensieras under projektets **GNU GPL-3.0-or-later**.

<!-- doc-footer -->

---

> _Denna dokumentation genererades med Claude (Anthropic) och underhålls av VictorGabriel7Dev. Rättelser och förbättringar välkomnas, se [CONTRIBUTING.md](CONTRIBUTING.md)._

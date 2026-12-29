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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · Svenska · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI-agenter

Den här korpusen är byggd för att konsumeras av program och agenter, inte bara läsas av människor. Den här sidan är datakontraktet.

## Vad du får

- **`index.json`** i förvarets rot: ett maskinläsbart manifest som kopplar varje enhet till dess kanaler, var och en med sina senaste byggen och fingeravtrycksfälten för det nyaste. Detta är ingången, läs den först.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: den fullständiga, sammanslagna `build.prop` för exakt en enhet och ett bygge. Vanliga `key=value`-rader, en per egenskap.
- **Daterade releaser** taggade `build-YYYYMMDD`: den vågens `.prop`-filer bifogade individuellt, plus `index.json`. Bevaka releaserna för att aviseras om varje våg.

## Strukturen i `index.json`

`devices` kopplar varje kodnamn till dess hårdvarumetadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) och en `channels`-mappning. Varje kanal (`release` för stable, `beta`, `canary`) innehåller fälten för sitt nyaste bygge plus en `builds`-lista med de senaste byggena, nyast först:

```json
{
  "generated": "2026-12-15T05:59:47Z",
  "devices": {
    "akita": {
      "model": "Pixel 8a",
      "soc": "Google Tensor G3",
      "first_api_level": 34,
      "vbmeta_public_key_digest": "<sha256 hex>",
      "channels": {
        "release": {
          "latest": "akita/akita_16937301.prop",
          "build": "CP4A.261205.008.B2",
          "incremental": "16937301",
          "security_patch": "2026-12-05",
          "android": "17",
          "vbmeta_digest": "<sha256 hex>",
          "source": "ci",
          "builds": [
            {
              "prop": "akita/akita_16937301.prop",
              "build": "CP4A.261205.008.B2",
              "incremental": "16937301",
              "security_patch": "2026-12-05",
              "android": "17",
              "vbmeta_digest": "<sha256 hex>"
            }
          ],
          "archive": ["16820155", "16712086"]
        }
      }
    }
  }
}
```

Fältnamnen är stabila. Nya fält kan läggas till med tiden, men befintliga byter inte namn. Använd `latest`-fältet (eller valfri `builds[].prop`) för att lokalisera en `.prop`, konstruera inte sökvägen för hand. Fält utan värde utelämnas.

Äldre kompletta byggen som finns kvar i förvaret listas per incremental i kanalens `archive`, som bara finns när det finns sådana. Enhet och incremental pekar ut ett enda bygge i en enda kanal, så för att ta reda på vilken kanal ett bygge tillhör slår du upp dess incremental i `builds` och `archive`. Gissa inte kanalen utifrån Build-ID.

## Strukturen i `.prop`

Varje `.prop` är den **fullständiga** uppsättningen egenskaper för det bygget, sammanslagen över **varje partition** (system, system_ext, product, vendor, odm och `_dlkm`-avbilderna), plus verified-boot-hashen `ro.boot.vbmeta.digest`. Det är en vanlig egenskapsfil: `key=value`, en per rad, kommentarer börjar med `#`. Tolka den som en vanlig Android-`build.prop`.

## Hur du konsumerar

1. Hämta `index.json` (raw från förvaret).
2. Välj den enhet och kanal du behöver, läs dess `latest` (eller valfri `builds[].prop`).
3. Hämta den `.prop` (raw från förvaret).
4. Tolka `key=value`-rader, ignorera kommentarsrader.
5. För att kunna lita på det du har hämtat verifierar du dess fristående signatur i `<path>.sig` på grenen `main`, se [DATA-FORMAT](DATA-FORMAT.md).

För att alltid få de senaste uppgifterna hämtar du `raw` från grenen `main`. För en låst ögonblicksbild vid en viss tidpunkt hämtar du `raw` från en releases tagg: den innehåller hela arkivet så som det såg ut vid den vågen.

## Bidra som en agent

Agent- och automatiseringsbidrag är välkomna, med samma granskningskrav som för människor. Handredigera inte `.prop` eller `index.json` (de regenereras). Föreslå ändringar i verktygskedjan i stället. Se [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Denna dokumentation genererades med Claude (Anthropic) och underhålls av VictorGabriel7Dev. Rättelser och förbättringar välkomnas, se [CONTRIBUTING.md](CONTRIBUTING.md)._

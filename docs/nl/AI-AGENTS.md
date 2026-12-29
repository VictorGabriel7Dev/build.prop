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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · Nederlands · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI-agents

Dit corpus is gebouwd om door programma's en agents gebruikt te worden, niet alleen door mensen gelezen te worden. Deze pagina is het datacontract.

## Wat je krijgt

- **`index.json`** in de root van de repository: een machineleesbaar manifest dat elk apparaat koppelt aan zijn kanalen, elk met zijn recente builds en de fingerprint-velden van de nieuwste. Dit is het startpunt, lees het eerst.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: de volledige, samengevoegde `build.prop` voor één exact apparaat en build. Eenvoudige `key=value`-regels, één per eigenschap.
- **Gedateerde releases** getagd `build-YYYYMMDD`: de `.prop`-bestanden van die golf afzonderlijk bijgevoegd, plus `index.json`. Volg de releases om bij elke golf op de hoogte te worden gebracht.

## Vorm van `index.json`

`devices` koppelt elke codename aan zijn hardware-metadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) en een `channels`-map. Elk kanaal (`release` voor stable, `beta`, `canary`) draagt de velden van zijn nieuwste build plus een `builds`-lijst van de recente builds, nieuwste eerst:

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

Veldnamen zijn stabiel. Na verloop van tijd kunnen er nieuwe velden worden toegevoegd, maar bestaande worden niet hernoemd. Gebruik het `latest`-veld (of een willekeurige `builds[].prop`) om een `.prop` te vinden, bouw het pad niet met de hand na. Velden zonder waarde worden weggelaten.

Oudere volledige builds die nog in de repository staan, worden op incremental vermeld in het `archive` van het kanaal, dat alleen aanwezig is als die er zijn. Apparaat en incremental wijzen één build in één kanaal aan, dus om te weten bij welk kanaal een build hoort, zoek je de incremental ervan op in `builds` en `archive`. Leid het kanaal niet af uit de Build-ID.

## Vorm van `.prop`

Elke `.prop` is de **volledige** set eigenschappen voor die build, samengevoegd uit **alle partities** (system, system_ext, product, vendor, odm en de `_dlkm`-images), plus de verified-boot-hash `ro.boot.vbmeta.digest`. Het is een eenvoudig eigenschappenbestand: `key=value`, één per regel, commentaren beginnen met `#`. Parseer het als een standaard Android-`build.prop`.

## Hoe je het gebruikt

1. Haal `index.json` raw uit de repo op.
2. Kies het apparaat en kanaal dat je nodig hebt, lees zijn `latest` (of een willekeurige `builds[].prop`).
3. Haal die `.prop` raw uit de repo op.
4. Parseer `key=value`-regels, negeer commentaarregels.
5. Om te vertrouwen op wat je hebt opgehaald, verifieer je de losstaande handtekening in `<path>.sig` op de branch `main`, zie [DATA-FORMAT](DATA-FORMAT.md).

Haal `raw` op uit de branch `main` om altijd de nieuwste gegevens te hebben. Haal voor een vastgezette momentopname `raw` op uit de tag van een release: die bevat het hele archief zoals het bij die golf was.

## Bijdragen als agent

Bijdragers die agents of automatisering zijn, zijn welkom en worden bij reviews langs dezelfde lat gelegd als mensen. Bewerk `.prop` of `index.json` niet met de hand (ze worden opnieuw gegenereerd). Stel in plaats daarvan wijzigingen aan de toolchain voor. Zie [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Deze documentatie is gegenereerd met Claude (Anthropic) en wordt onderhouden door VictorGabriel7Dev. Correcties en verbeteringen zijn welkom, zie [CONTRIBUTING.md](CONTRIBUTING.md)._

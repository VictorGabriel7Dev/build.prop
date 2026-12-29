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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · Nederlands · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Dataformaat

Wat elk onderdeel van het corpus betekent.

## De `.prop`-bestanden

Elke `<codename>/<codename>[_<channel>]_<incremental>.prop` is de **volledige** `build.prop` voor één exact apparaat en build, in de standaard Android-eigenschappenindeling:

- `key=value`, één eigenschap per regel.
- Regels die met `#` beginnen zijn commentaren (alleen de header-banner).
- Eigenschappen zijn **samengevoegd uit alle partities**: system, system_ext, product, vendor, odm en de `_dlkm`-images. Een echt apparaat stelt zijn `build.prop` uit al deze samen. Het corpus reproduceert die samengestelde weergave.
- De verified-boot-hash is opgenomen als **`ro.boot.vbmeta.digest`** (SHA-256 van de `vbmeta` van het apparaat in kleine-letter-hex), naast de eigenschappen. Elke volledige build heeft deze.
- Het aantal is doorgaans ~300-390 eigenschappen per build. Een bestand waarin een partitie ontbreekt of dat minder dan 250 eigenschappen heeft, is een onvolledige extractie, die in de repository blijft maar niet in `index.json` wordt vermeld.

Het kanaal is in de bestandsnaam gecodeerd: geen infix = stable (het kanaal `release` in `index.json`), `_beta_` = beta, `_canary_` = canary. De `<incremental>` is Googles incremental-nummer van de build.

## `index.json`

Een machineleesbaar manifest in de root van de repository. Twee velden op het hoogste niveau: `generated`, de UTC-tijdstempel waarop het manifest is gebouwd (`YYYY-MM-DDTHH:MM:SSZ`), en `devices`, een object met de codename als sleutel (codenames gesorteerd). Elke codename draagt hardware-metadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) en een `channels`-map. Elk kanaal (`release`, `beta`, `canary`) beschrijft zijn nieuwste build en somt de recente op:

| Veld | Betekenis |
|---|---|
| `model` | Marketingnaam (bijv. `Pixel 8a`). Apparaatniveau. |
| `soc` | System-on-chip. Apparaatniveau. |
| `first_api_level` | `ro.product.first_api_level` (de API waarop het apparaat is gelanceerd). Apparaatniveau. |
| `vbmeta_public_key_digest` | SHA-256 van de publieke sleutel waarmee de `vbmeta` van het apparaat wordt geverifieerd, in elk kanaal dezelfde. Vanaf Android 16 maakt de bootloader deze digest beschikbaar als `ro.boot.vbmeta.public_key_digest`, daarom staat hij niet in de `.prop`-bestanden. Apparaatniveau. |
| `latest` | Pad naar de nieuwste `.prop` van het kanaal, relatief aan de repo. Gelijk aan `builds[0].prop`. |
| `build` | Build-ID van de nieuwste build (bijv. `BP31.250610.004`). |
| `incremental` | Incremental-nummer van de nieuwste build. |
| `security_patch` | `ro.build.version.security_patch` van de nieuwste build. |
| `android` | Android-versie van de nieuwste build. |
| `vbmeta_digest` | De `ro.boot.vbmeta.digest` van de nieuwste build. |
| `source` | Pipeline die het vastgelegde corpus heeft geproduceerd (`ci` of `seed`). |
| `builds` | Recente builds van het kanaal, nieuwste eerst (tot 8). Elk item: `prop` (pad naar `.prop` relatief aan de repo), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Incremental-nummers van de oudere volledige builds van het kanaal die nog in de repository staan, nieuwste eerst. Alleen aanwezig als die er zijn. Apparaat en incremental wijzen één build in één kanaal aan, dus zoek een build hier of in `builds` op in plaats van het kanaal af te leiden. |

Bestaande veldnamen zijn stabiel. Er kunnen nieuwe velden worden toegevoegd, geen enkele wordt hernoemd. Een veld zonder waarde in de bronbuild wordt weggelaten, dus beschouw alle velden van een build behalve `prop` en `incremental` als optioneel.

## Releases

Elke datagolf is een release getagd `build-YYYYMMDD` (een tweede golf op dezelfde dag krijgt `.2`), met de `.prop`-bestanden van die golf afzonderlijk bijgevoegd plus `index.json`. Gebruik voor een vastgezette momentopname van het hele archief de tag van de release. Gebruik `raw` uit de branch `main` om altijd de nieuwste gegevens te hebben.

## Handtekeningen

`index.json` en elke `.prop` die in de `builds` ervan staat hebben ernaast een losstaande handtekening in `<path>.sig`: één regel, `fp-victorgabriel7dev-buildprop-v1:<base64>`, waarbij de base64 een Ed25519-handtekening is over de SHA-256 in kleine-letter-hex van de bytes van het bestand. De publieke sleutel wordt in ruwe vorm (32 bytes) gepubliceerd in `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, zodat de feed onafhankelijk te verifiëren is: herbereken de SHA-256 hex van het bestand, decodeer de `.sig` vanuit base64 en controleer die tegen die sleutel met een willekeurige Ed25519-verifier. Een consument die handtekeningen afdwingt, haalt `<path>.sig` naast elk bestand op en wijst het af bij een afwijking of een ontbrekende handtekening. Builds die alleen in `archive` staan, hebben mogelijk geen handtekening, en bij de release-assets zitten geen `.sig`-bestanden. Na elke datagolf volgen de nieuwe handtekeningen kort daarna op `main`: is een handtekening daar verouderd of ontbreekt die, probeer het dan later opnieuw in plaats van het bestand ongecontroleerd te accepteren. De tag van een release wordt vóór die handtekeningen gemaakt en verandert nooit: de `index.json` daarin doorstaat de verificatie niet, en een `.prop` die eruit komt, wordt gecontroleerd met zijn `.sig` op `main`. Mislukt die controle omdat het bestand later is gecorrigeerd, gebruik dan de kopie op `main`.

## Bron van waarheid

Alles wordt geëxtraheerd uit Googles officiële factory- en OTA-images ([Google Android Images](https://developers.google.com/android/images), [Beta-OTA-pagina's](https://developer.android.com/about/versions/18/download-ota)). Niets is met de hand geschreven. Zie [FILE-STRUCTURE](FILE-STRUCTURE.md) voor hoe het is opgebouwd en [AI-AGENTS](AI-AGENTS.md) voor het gebruikscontract.

<!-- doc-footer -->

---

> _Deze documentatie is gegenereerd met Claude (Anthropic) en wordt onderhouden door VictorGabriel7Dev. Correcties en verbeteringen zijn welkom, zie [CONTRIBUTING.md](CONTRIBUTING.md)._

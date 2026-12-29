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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · Svenska · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Dataformat

Vad varje del av korpusen betyder.

## `.prop`-filerna

Varje `<codename>/<codename>[_<channel>]_<incremental>.prop` är den **fullständiga** `build.prop` för exakt en enhet och ett bygge, i Androids standardformat för egenskaper:

- `key=value`, en egenskap per rad.
- Rader som börjar med `#` är kommentarer (endast bannern i filhuvudet).
- Egenskaper är **sammanslagna över varje partition**: system, system_ext, product, vendor, odm och `_dlkm`-avbilderna. En riktig enhet sätter samman `build.prop` från alla dessa. Korpusen återskapar den sammansatta vyn.
- Verified-boot-hashen inkluderas som **`ro.boot.vbmeta.digest`** (gemen hex-SHA-256 av enhetens `vbmeta`), tillsammans med egenskaperna. Alla kompletta byggen har den.
- Antalet är vanligtvis ~300-390 egenskaper per bygge. En fil som saknar en partition eller har färre än 250 egenskaper är en ofullständig extraktion, som behålls i förvaret men inte listas i `index.json`.

Kanalen är kodad i filnamnet: inget infix = stable (kanalen `release` i `index.json`), `_beta_` = beta, `_canary_` = canary. `<incremental>` är Googles build-incremental-nummer.

## `index.json`

Ett maskinläsbart manifest i förvarets rot. Två fält på översta nivån: `generated`, UTC-tidsstämpeln då manifestet byggdes (`YYYY-MM-DDTHH:MM:SSZ`), och `devices`, ett objekt med kodnamn som nyckel (kodnamn sorterade). Varje kodnamn innehåller hårdvarumetadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) och en `channels`-mappning. Varje kanal (`release`, `beta`, `canary`) beskriver sitt nyaste bygge och listar de senaste:

| Fält | Betydelse |
|---|---|
| `model` | Marknadsföringsnamn (t.ex. `Pixel 8a`). Enhetsnivå. |
| `soc` | System-on-chip. Enhetsnivå. |
| `first_api_level` | `ro.product.first_api_level` (den API-nivå som enheten lanserades med). Enhetsnivå. |
| `vbmeta_public_key_digest` | SHA-256 för den publika nyckel som verifierar enhetens `vbmeta`, samma i alla kanaler. Från Android 16 exponerar bootloadern denna digest som `ro.boot.vbmeta.public_key_digest`, så den ingår inte i `.prop`-filerna. Enhetsnivå. |
| `latest` | Förvarsrelativ sökväg till kanalens senaste `.prop`. Lika med `builds[0].prop`. |
| `build` | Build-ID för det senaste bygget (t.ex. `BP31.250610.004`). |
| `incremental` | Build-incremental-nummer för det senaste bygget. |
| `security_patch` | `ro.build.version.security_patch` för det senaste bygget. |
| `android` | Android-version för det senaste bygget. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` för det senaste bygget. |
| `source` | Pipeline som producerade den committade korpusen (`ci` eller `seed`). |
| `builds` | De senaste byggena för kanalen, nyast först (upp till 8). Varje post: `prop` (förvarsrelativ `.prop`-sökväg), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Incremental-nummer för kanalens äldre kompletta byggen som finns kvar i förvaret, nyast först. Finns bara när det finns sådana. Enhet och incremental pekar ut ett enda bygge i en enda kanal, så slå upp bygget här eller i `builds` i stället för att gissa kanalen. |

Befintliga fältnamn är stabila. Nya fält kan läggas till, inga byter namn. Ett fält utan värde i källbygget utelämnas, så behandla alla fält i ett bygge utom `prop` och `incremental` som valfria.

## Releaser

Varje datavåg är en release taggad `build-YYYYMMDD` (en andra våg samma dag får `.2`), med den vågens `.prop`-filer bifogade individuellt plus `index.json`. För en låst ögonblicksbild av hela arkivet använder du releasens tagg. För att alltid få de senaste uppgifterna använder du `raw` från grenen `main`.

## Signaturer

`index.json` och varje `.prop` som listas i dess `builds` har bredvid sig en fristående signatur i `<path>.sig`: en rad, `fp-victorgabriel7dev-buildprop-v1:<base64>`, där base64 är en Ed25519-signatur över filbytenas SHA-256 i gemen hex. Den publika nyckeln publiceras rå (32 byte) i `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, så att datan kan verifieras på egen hand: räkna om filens SHA-256 i hex, avkoda `.sig` från base64 och kontrollera den mot den nyckeln med valfri Ed25519-verifierare. En konsument som framtvingar signaturer hämtar `<path>.sig` bredvid varje fil och avvisar den vid en avvikelse eller en saknad signatur. Byggen som bara listas i `archive` kan sakna signatur, och release-tillgångarna levereras utan `.sig`-filer. Efter varje datavåg följer de nya signaturerna kort därefter på `main`: om en signatur är inaktuell eller saknas där försöker du igen senare i stället för att godta filen overifierad. En releases tagg skapas före dessa signaturer och ändras aldrig: `index.json` i den går inte att verifiera, och en `.prop` som hämtas från den kontrolleras mot sin `.sig` på `main`. Om den kontrollen misslyckas för att filen har rättats senare använder du kopian på `main`.

## Sanningskälla

Allt extraheras från Googles officiella fabriks- och OTA-avbilder ([Google Android Images](https://developers.google.com/android/images), [Beta OTA-sidorna](https://developer.android.com/about/versions/18/download-ota)). Inget är handskrivet. Se [FILE-STRUCTURE](FILE-STRUCTURE.md) för hur det är upplagt och [AI-AGENTS](AI-AGENTS.md) för konsumtionskontraktet.

<!-- doc-footer -->

---

> _Denna dokumentation genererades med Claude (Anthropic) och underhålls av VictorGabriel7Dev. Rättelser och förbättringar välkomnas, se [CONTRIBUTING.md](CONTRIBUTING.md)._

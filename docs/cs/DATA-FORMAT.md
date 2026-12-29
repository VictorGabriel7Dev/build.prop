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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · Čeština · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Datový formát

Co znamená každá část korpusu.

## Soubory `.prop`

Každý `<codename>/<codename>[_<channel>]_<incremental>.prop` je **kompletní** `build.prop` pro jedno konkrétní zařízení a sestavení, ve standardním formátu vlastností Androidu:

- `key=value`, jedna vlastnost na řádek.
- Řádky začínající `#` jsou komentáře (pouze hlavičkový banner).
- Vlastnosti jsou **sloučeny napříč všemi oddíly**: system, system_ext, product, vendor, odm a obrazy `_dlkm`. Skutečné zařízení skládá `build.prop` z nich všech. Korpus reprodukuje tento složený pohled.
- Hash verified boot je zahrnut jako **`ro.boot.vbmeta.digest`** (SHA-256 z `vbmeta` zařízení, zapsaný v hex malými písmeny), spolu s vlastnostmi. Obsahuje jej každé kompletní sestavení.
- Počet je obvykle ~300-390 vlastností na sestavení. Soubor, kterému chybí některý oddíl nebo který má méně než 250 vlastností, je neúplná extrakce: zůstává v repozitáři, ale není uveden v `index.json`.

Kanál je zakódován v názvu souboru: žádný infix = stable (kanál `release` v `index.json`), `_beta_` = beta, `_canary_` = canary. `<incremental>` je inkrementální číslo sestavení od Googlu.

## `index.json`

Strojově čitelný manifest v kořeni repozitáře. Dvě pole nejvyšší úrovně: `generated`, časové razítko sestavení manifestu v UTC (`YYYY-MM-DDTHH:MM:SSZ`), a `devices`, objekt, jehož klíči jsou kódové názvy (seřazené). Každý kódový název obsahuje metadata hardwaru (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) a mapu `channels`. Každý kanál (`release`, `beta`, `canary`) popisuje své nejnovější sestavení a uvádí ta nedávná:

| Pole | Význam |
|---|---|
| `model` | Marketingový název (např. `Pixel 8a`). Na úrovni zařízení. |
| `soc` | System-on-chip. Na úrovni zařízení. |
| `first_api_level` | `ro.product.first_api_level` (API, se kterým zařízení vyšlo). Na úrovni zařízení. |
| `vbmeta_public_key_digest` | SHA-256 veřejného klíče, kterým se ověřuje `vbmeta` zařízení, stejný ve všech kanálech. Od Androidu 16 bootloader tento digest zpřístupňuje jako `ro.boot.vbmeta.public_key_digest`, proto není součástí souborů `.prop`. Na úrovni zařízení. |
| `latest` | Cesta k nejnovějšímu `.prop` kanálu relativní k repozitáři. Rovná se `builds[0].prop`. |
| `build` | ID nejnovějšího sestavení (např. `BP31.250610.004`). |
| `incremental` | Inkrementální číslo nejnovějšího sestavení. |
| `security_patch` | `ro.build.version.security_patch` nejnovějšího sestavení. |
| `android` | Verze Androidu nejnovějšího sestavení. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` nejnovějšího sestavení. |
| `source` | Pipeline, která vytvořila commitovaný korpus (`ci` nebo `seed`). |
| `builds` | Nedávná sestavení kanálu, nejnovější první (až 8). Každá položka: `prop` (cesta k `.prop` relativní k repozitáři), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Čísla incremental starších kompletních sestavení kanálu, která jsou stále v repozitáři, od nejnovějšího. Uvádí se, jen pokud nějaká existují. Zařízení a incremental určují jedno sestavení v jednom kanálu, proto sestavení vyhledejte zde nebo v `builds` a kanál neodvozujte. |

Existující názvy polí jsou stabilní. Nová pole mohou být přidána, žádné se nepřejmenovává. Pole, které ve zdrojovém sestavení nemá hodnotu, se vynechá, proto považujte všechna pole sestavení kromě `prop` a `incremental` za nepovinná.

## Vydání

Každá datová vlna je vydání se značkou `build-YYYYMMDD` (druhá vlna v tentýž den dostane `.2`), k němuž jsou samostatně přiloženy soubory `.prop` dané vlny, plus `index.json`. Pro připnutý snímek celého archivu použijte značku vydání. Pro vždy nejnovější data použijte `raw` z větve `main`.

## Podpisy

`index.json` a každý `.prop` uvedený v jeho seznamech `builds` mají vedle sebe oddělený podpis v `<path>.sig`: jeden řádek, `fp-victorgabriel7dev-buildprop-v1:<base64>`, kde base64 je podpis Ed25519 nad SHA-256 bajtů souboru, zapsaným v hex malými písmeny. Veřejný klíč je publikován v surové podobě (32 bajtů) v `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, takže data lze ověřit samostatně: znovu vypočítejte hex SHA-256 souboru, dekódujte `.sig` z base64 a ověřte jej proti tomuto klíči libovolným ověřovačem Ed25519. Konzument, který podpisy vynucuje, stáhne `<path>.sig` vedle každého souboru a odmítne jej při neshodě nebo chybějícím podpisu. Sestavení uvedená pouze v `archive` podpis mít nemusí a přílohy vydání se publikují bez souborů `.sig`. Po každé vlně dat následují nové podpisy ve větvi `main` s krátkým zpožděním: pokud je tam podpis zastaralý nebo chybí, zkuste to později znovu a soubor bez ověření nepřijímejte. Značka vydání vzniká před těmito podpisy a nikdy se nemění: `index.json` v ní ověřením neprojde a `.prop` z ní převzatý se ověřuje proti svému `.sig` ve větvi `main`. Pokud toto ověření selže, protože byl soubor později opraven, použijte kopii z větve `main`.

## Zdroj pravdy

Vše je extrahováno z oficiálních továrních a OTA obrazů Googlu ([Google Android Images](https://developers.google.com/android/images), [stránky Beta OTA](https://developer.android.com/about/versions/18/download-ota)). Nic není psáno ručně. Uspořádání popisuje [FILE-STRUCTURE](FILE-STRUCTURE.md) a kontrakt pro konzumaci [AI-AGENTS](AI-AGENTS.md).

<!-- doc-footer -->

---

> _Tato dokumentace byla vytvořena pomocí Claude (Anthropic) a spravuje ji VictorGabriel7Dev. Opravy a vylepšení jsou vítány, viz [CONTRIBUTING.md](CONTRIBUTING.md)._

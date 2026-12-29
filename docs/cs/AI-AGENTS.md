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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · Čeština · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI agenti

Tento korpus je vytvořen tak, aby jej konzumovaly programy a agenti, nejen aby jej četli lidé. Tato stránka je datový kontrakt.

## Co dostanete

- **`index.json`** v kořeni repozitáře: strojově čitelný manifest, který každé zařízení mapuje na jeho kanály, každý s jeho nedávnými sestaveními a poli otisku toho nejnovějšího. Toto je vstupní bod, přečtěte si jej jako první.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: kompletní, sloučený `build.prop` pro jedno konkrétní zařízení a sestavení. Prosté řádky `key=value`, jeden na vlastnost.
- **Datovaná vydání** se značkou `build-YYYYMMDD`: soubory `.prop` dané vlny přiložené samostatně, plus `index.json`. Sledujte vydání, abyste byli upozorněni na každou vlnu.

## Podoba `index.json`

`devices` mapuje každý kódový název na jeho hardwarová metadata (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) a mapu `channels`. Každý kanál (`release` pro stable, `beta`, `canary`) obsahuje pole svého nejnovějšího sestavení plus seznam `builds` s nedávnými sestaveními, od nejnovějšího:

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

Názvy polí jsou stabilní. Časem mohou být přidána nová pole, ale existující nejsou přejmenovávána. K nalezení `.prop` použijte pole `latest` (nebo libovolné `builds[].prop`), neskládejte cestu ručně. Pole bez hodnoty se vynechávají.

Starší kompletní sestavení, která jsou stále v repozitáři, jsou uvedena podle čísla incremental v poli `archive` daného kanálu, které se uvádí, jen pokud nějaká existují. Zařízení a incremental určují jedno sestavení v jednom kanálu, takže pokud chcete zjistit, ke kterému kanálu sestavení patří, vyhledejte jeho incremental v `builds` a `archive`. Kanál neodvozujte z ID sestavení.

## Podoba `.prop`

Každý `.prop` je **kompletní** sada vlastností pro dané sestavení, sloučená napříč **všemi oddíly** (system, system_ext, product, vendor, odm a obrazy `_dlkm`), plus hash verified boot `ro.boot.vbmeta.digest`. Je to prostý soubor vlastností: `key=value`, jeden na řádek, komentáře začínají `#`. Analyzujte jej jako standardní Android `build.prop`.

## Jak jej konzumovat

1. Stáhněte `index.json` (raw z repozitáře).
2. Vyberte zařízení a kanál, který potřebujete, přečtěte jeho `latest` (nebo libovolné `builds[].prop`).
3. Stáhněte daný `.prop` (raw z repozitáře).
4. Analyzujte řádky `key=value`, ignorujte řádky s komentáři.
5. Chcete-li staženým datům důvěřovat, ověřte jejich oddělený podpis v `<path>.sig` ve větvi `main`, viz [DATA-FORMAT](DATA-FORMAT.md).

Pro vždy nejnovější data stahujte `raw` z větve `main`. Pro připnutý snímek k danému okamžiku stahujte `raw` ze značky vydání: obsahuje celý archiv ve stavu k dané vlně.

## Přispívání jako agent

Přispěvatelé z řad agentů a automatizace jsou vítáni, platí pro ně stejné nároky při revizi jako pro lidi. Neupravujte `.prop` ani `index.json` ručně (jsou generovány). Navrhujte místo toho změny v nástrojích. Viz [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Tato dokumentace byla vytvořena pomocí Claude (Anthropic) a spravuje ji VictorGabriel7Dev. Opravy a vylepšení jsou vítány, viz [CONTRIBUTING.md](CONTRIBUTING.md)._

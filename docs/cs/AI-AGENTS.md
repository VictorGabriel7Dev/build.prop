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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · Čeština · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI agenti

Tento korpus je vytvořen tak, aby jej konzumovaly programy a agenti, nejen aby jej četli lidé. Tato stránka je datový kontrakt.

## Co dostanete

- **`index.json`** v kořeni repozitáře: strojově čitelný manifest, který každé zařízení mapuje na jeho kanály a nejnovější sestavení každého z nich, s klíčovými poli otisku. Toto je vstupní bod, přečtěte si jej jako první.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: kompletní, sloučený `build.prop` pro jedno přesné zařízení a sestavení. Prosté řádky `key=value`, jeden na vlastnost.
- **Datovaná vydání** se značkou `build-YYYYMMDD`: každý `.prop` přiložen samostatně, plus `index.json`. Sledujte vydání, abyste byli upozorněni na každou vlnu.

## Podoba `index.json`

Objekt JSON klíčovaný kódovým názvem zařízení. Každé zařízení mapuje kanál (`stable`/`beta`/`canary`) na metadata nejnovějšího sestavení:

```json
{
  "devices": ["akita", "husky", "..."],
  "akita": {
    "stable": {
      "model": "Pixel 8a",
      "soc": "...",
      "first_api_level": "34",
      "security_patch": "2026-11-05",
      "android": "16",
      "build": "BP31.250610.004",
      "incremental": "16938170",
      "vbmeta_digest": "<sha256 hex>",
      "file": "akita/akita_16938170.prop"
    }
  }
}
```

Názvy polí jsou stabilní; časem mohou být přidána nová pole, ale existující nejsou přejmenovávána. K nalezení `.prop` vždy použijte pole `file`, neskládejte cestu ručně.

## Podoba `.prop`

Každý `.prop` je **kompletní** sada vlastností pro dané sestavení, sloučená napříč **všemi oddíly** (system, system_ext, product, vendor, odm a obrazy `_dlkm`), plus hash verified boot `ro.boot.vbmeta.digest`. Je to prostý soubor vlastností: `key=value`, jeden na řádek, komentáře začínají `#`. Analyzujte jej jako standardní Android `build.prop`.

## Jak jej konzumovat

1. Stáhněte `index.json` (raw z repozitáře nebo z přílohy nejnovějšího vydání).
2. Vyberte zařízení a kanál, který potřebujete, přečtěte jeho `file`.
3. Stáhněte daný `.prop` (raw z repozitáře nebo odpovídající příloha vydání).
4. Analyzujte řádky `key=value`; ignorujte řádky s komentáři.

Pro připnutý snímek k danému okamžiku preferujte přílohy vydání; pro vždy nejnovější preferujte `raw` z repozitáře.

## Přispívání jako agent

Přispěvatelé z řad agentů a automatizace jsou vítáni, platí pro ně stejná laťka recenze jako pro lidi. Neupravujte `.prop` ani `index.json` ručně (jsou generovány); navrhujte místo toho změny v nástrojích. Viz [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Tato dokumentace byla vytvořena pomocí Claude (Anthropic) a spravuje ji VictorGabriel7Dev. Opravy a vylepšení jsou vítány, viz [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · Čeština · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Přispívání

Děkujeme za váš zájem o **Pixel Prop Builder**. Tento repozitář je automaticky aktualizovaný archiv skutečných dat `build.prop` pro Pixel plus malá sada nástrojů, která je extrahuje. Příspěvky jsou vítány, od lidí i od agentů.

## Co tento projekt je

Soubory `.prop` a `index.json` jsou **generovány** z oficiálních továrních a OTA obrazů Googlu skripty v tomto repozitáři a pomocí `.github/workflows/build.yml`. Nejsou psány ručně. Pipeline automaticky udržuje korpus aktuální a pro každou vlnu vytváří datované vydání (`build-YYYYMMDD`).

## Jak pomoci

- **Chybí zařízení, je chybné nebo zastaralé?** Založte issue s kódovým názvem zařízení a kanálem (stable/beta/canary). Archiv sleduje to, co Google skutečně publikuje, takže zařízení se objeví až poté, co je obraz k dispozici.
- **Vylepšete sadu nástrojů.** Opravy `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` nebo `gen_index.py` jsou vítány: lepší pokrytí správců balíčků, robustnější zpracování obrazů, srozumitelnější chyby.
- **Překlady.** README je dodáváno ve 22 jazycích a dokumentace v `docs/<lang>/`. Udržujte překlad věrný anglickému zdroji a nesahejte na cíle odkazů, kód ani cesty.

## Pravidla

- **Neupravujte soubory `.prop` ani `index.json` ručně.** Jsou generovány. Ruční úprava je při další vlně přepsána. Opravte místo toho extraktor.
- **Angličtina** pro kód, komentáře a commit zprávy.
- Udržujte extrakci **paměťově nenáročnou a deterministickou** (jeden oddíl po druhém), tak jak skripty již fungují.
- Před otevřením PR spusťte lokálně `./requirements.sh` a poté extrakci, abyste ověřili změnu v sadě nástrojů.

## AI a agenti

Přispěvatelé z řad agentů jsou vítáni, platí pro ně stejné nároky při revizi jako pro lidi. `index.json` je strojově čitelný kontrakt a každý `.prop` je prostý soubor klíč/hodnota. Datový kontrakt najdete v [`AI-AGENTS.md`](AI-AGENTS.md).

## Licence

Přispěním souhlasíte s tím, že váš příspěvek je licencován pod licencí projektu **GNU GPL-3.0-or-later**.

<!-- doc-footer -->

---

> _Tato dokumentace byla vytvořena pomocí Claude (Anthropic) a spravuje ji VictorGabriel7Dev. Opravy a vylepšení jsou vítány, viz [CONTRIBUTING.md](CONTRIBUTING.md)._

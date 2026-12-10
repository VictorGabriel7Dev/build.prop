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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · Polski · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agenci AI

Ten korpus jest zbudowany tak, aby mogły z niego korzystać programy i agenci, a nie tylko czytać go ludzie. Ta strona to kontrakt danych.

## Co otrzymujesz

- **`index.json`** w katalogu głównym repozytorium: maszynowo czytelny manifest mapujący każde urządzenie na jego kanały i najnowszą kompilację każdego z nich, wraz z kluczowymi polami odcisku. To punkt wejścia, przeczytaj go najpierw.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: pełny, scalony `build.prop` dla jednego dokładnego urządzenia i kompilacji. Zwykłe wiersze `key=value`, po jednym na właściwość.
- **Datowane wydania** oznaczone tagiem `build-YYYYMMDD`: każdy `.prop` dołączony osobno, plus `index.json`. Obserwuj wydania, aby otrzymywać powiadomienia o każdej fali.

## Kształt `index.json`

Obiekt JSON kluczowany nazwą kodową urządzenia. Każde urządzenie mapuje kanał (`stable`/`beta`/`canary`) na metadane najnowszej kompilacji:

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

Nazwy pól są stabilne; z czasem mogą pojawić się nowe pola, ale istniejące nie są zmieniane. Zawsze kluczuj po polu `file`, aby zlokalizować `.prop`, nie odtwarzaj ścieżki ręcznie.

## Kształt `.prop`

Każdy `.prop` to **pełny** zestaw właściwości dla tej kompilacji, scalony ze **wszystkich partycji** (system, system_ext, product, vendor, odm oraz obrazów `_dlkm`), plus hasz verified boot `ro.boot.vbmeta.digest`. To zwykły plik właściwości: `key=value`, po jednym na wiersz, komentarze zaczynają się od `#`. Parsuj go jak standardowy `build.prop` Androida.

## Jak korzystać

1. Pobierz `index.json` (surowy z repozytorium lub z zasobu najnowszego wydania).
2. Wybierz potrzebne urządzenie i kanał, odczytaj jego `file`.
3. Pobierz ten `.prop` (surowy z repozytorium lub pasujący zasób wydania).
4. Parsuj wiersze `key=value`; ignoruj wiersze komentarzy.

Preferuj zasoby wydania dla przypiętego, punktowego w czasie zrzutu; preferuj `raw` z repozytorium dla zawsze najnowszego.

## Współtworzenie jako agent

Współtwórcy będący agentami i automatyzacją są mile widziani, obowiązuje ich ten sam próg przeglądu co ludzi. Nie edytuj ręcznie `.prop` ani `index.json` (są one regenerowane); zamiast tego proponuj zmiany w łańcuchu narzędzi. Zobacz [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Ta dokumentacja została wygenerowana za pomocą Claude (Anthropic) i jest utrzymywana przez VictorGabriel7Dev. Poprawki i ulepszenia są mile widziane, zobacz [CONTRIBUTING.md](CONTRIBUTING.md)._

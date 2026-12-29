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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · Polski · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agenci AI

Ten korpus jest zbudowany tak, aby mogły z niego korzystać programy i agenci, a nie tylko czytać go ludzie. Ta strona to kontrakt danych.

## Co otrzymujesz

- **`index.json`** w katalogu głównym repozytorium: maszynowo czytelny manifest mapujący każde urządzenie na jego kanały, każdy z jego ostatnimi kompilacjami i polami odcisku najnowszej. To punkt wejścia, przeczytaj go najpierw.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: pełny, scalony `build.prop` dla jednego konkretnego urządzenia i kompilacji. Zwykłe wiersze `key=value`, po jednym na właściwość.
- **Datowane wydania** oznaczone tagiem `build-YYYYMMDD`: pliki `.prop` tej fali dołączone osobno, plus `index.json`. Obserwuj wydania, aby otrzymywać powiadomienia o każdej fali.

## Struktura `index.json`

`devices` mapuje każdą nazwę kodową na jej metadane sprzętowe (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) oraz mapę `channels`. Każdy kanał (`release` dla stable, `beta`, `canary`) zawiera pola swojej najnowszej kompilacji oraz listę `builds` z ostatnimi kompilacjami, od najnowszej:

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

Nazwy pól są stabilne. Z czasem mogą pojawić się nowe pola, ale nazwy istniejących się nie zmieniają. Użyj pola `latest` (lub dowolnego `builds[].prop`), aby zlokalizować `.prop`, nie odtwarzaj ścieżki ręcznie. Pola bez wartości są pomijane.

Starsze kompletne kompilacje, które nadal są w repozytorium, są wymienione według numeru incremental w polu `archive` kanału, które występuje tylko wtedy, gdy takie istnieją. Urządzenie i incremental wskazują jedną kompilację w jednym kanale, więc aby ustalić, do którego kanału należy kompilacja, wyszukaj jej incremental w `builds` i `archive`. Nie zgaduj kanału na podstawie Build ID.

## Struktura `.prop`

Każdy `.prop` to **pełny** zestaw właściwości dla tej kompilacji, scalony ze **wszystkich partycji** (system, system_ext, product, vendor, odm oraz obrazów `_dlkm`), plus hasz verified boot `ro.boot.vbmeta.digest`. To zwykły plik właściwości: `key=value`, po jednym na wiersz, komentarze zaczynają się od `#`. Parsuj go jak standardowy `build.prop` Androida.

## Jak korzystać

1. Pobierz `index.json` (surowy z repozytorium).
2. Wybierz potrzebne urządzenie i kanał, odczytaj jego `latest` (lub dowolne `builds[].prop`).
3. Pobierz ten `.prop` (surowy z repozytorium).
4. Parsuj wiersze `key=value`, ignoruj wiersze komentarzy.
5. Aby zaufać pobranym danym, zweryfikuj ich oddzielony podpis w `<path>.sig` w gałęzi `main`, zobacz [DATA-FORMAT](DATA-FORMAT.md).

Aby mieć zawsze najnowsze dane, pobieraj `raw` z gałęzi `main`. Aby uzyskać przypięty zrzut z określonego momentu, pobieraj `raw` z tagu wydania: zawiera on całe archiwum według stanu na tę falę.

## Współtworzenie jako agent

Współtwórcy będący agentami i automatyzacją są mile widziani, obowiązują ich te same wymagania przy przeglądzie co ludzi. Nie edytuj ręcznie `.prop` ani `index.json` (są one regenerowane). Zamiast tego proponuj zmiany w łańcuchu narzędzi. Zobacz [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Ta dokumentacja została wygenerowana za pomocą Claude (Anthropic) i jest utrzymywana przez VictorGabriel7Dev. Poprawki i ulepszenia są mile widziane, zobacz [CONTRIBUTING.md](CONTRIBUTING.md)._

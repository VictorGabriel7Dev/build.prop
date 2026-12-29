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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · Polski · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Współtworzenie

Dziękujemy za zainteresowanie projektem **Pixel Prop Builder**. To repozytorium to automatycznie aktualizowane archiwum prawdziwych danych `build.prop` Pixela oraz niewielki łańcuch narzędzi, który je wyodrębnia. Wkład jest mile widziany, zarówno od ludzi, jak i od agentów.

## Czym jest ten projekt

Pliki `.prop` oraz `index.json` są **generowane** z oficjalnych obrazów fabrycznych i OTA Google przez skrypty w tym repozytorium oraz przez `.github/workflows/build.yml`. Nie są pisane ręcznie. Potok automatycznie dba o aktualność korpusu i tworzy datowane wydanie (`build-YYYYMMDD`) dla każdej fali.

## Jak pomóc

- **Brakuje urządzenia, jest błędne lub nieaktualne?** Otwórz zgłoszenie z nazwą kodową urządzenia i kanałem (stable/beta/canary). Archiwum podąża za tym, co Google faktycznie publikuje, więc urządzenie pojawia się dopiero, gdy obraz jest dostępny.
- **Ulepsz łańcuch narzędzi.** Poprawki do `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` lub `gen_index.py` są mile widziane: lepsze pokrycie menedżerów pakietów, solidniejsza obsługa obrazów, czytelniejsze błędy.
- **Tłumaczenia.** README jest dostarczane w 22 językach, a dokumentacja w `docs/<lang>/`. Dbaj o wierność tłumaczenia wobec angielskiego źródła i nie zmieniaj celów linków, kodu ani ścieżek.

## Zasady

- **Nie edytuj ręcznie plików `.prop` ani `index.json`.** Są one regenerowane. Ręczna edycja zostanie nadpisana przy następnej fali. Zamiast tego popraw ekstraktor.
- **Angielski** dla kodu, komentarzy i komunikatów commitów.
- Ekstrakcja ma pozostać **oszczędna pamięciowo i deterministyczna** (po jednej partycji naraz), tak jak skrypty już działają.
- Uruchom `./requirements.sh`, a następnie ekstrakcję lokalnie, aby zweryfikować zmianę w łańcuchu narzędzi przed otwarciem PR.

## AI i agenci

Współtwórcy będący agentami są mile widziani, obowiązują ich te same wymagania przy przeglądzie co ludzi. `index.json` to maszynowo czytelny kontrakt, a każdy `.prop` to zwykły plik klucz/wartość. Zobacz [`AI-AGENTS.md`](AI-AGENTS.md), aby poznać kontrakt danych.

## Licencja

Współtworząc, zgadzasz się, że Twój wkład jest licencjonowany na warunkach **GNU GPL-3.0-or-later** projektu.

<!-- doc-footer -->

---

> _Ta dokumentacja została wygenerowana za pomocą Claude (Anthropic) i jest utrzymywana przez VictorGabriel7Dev. Poprawki i ulepszenia są mile widziane, zobacz [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · Polski · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Format danych

Co oznacza każdy element korpusu.

## Pliki `.prop`

Każdy `<codename>/<codename>[_<channel>]_<incremental>.prop` to **pełny** `build.prop` dla jednego dokładnego urządzenia i kompilacji, w standardowym formacie właściwości Androida:

- `key=value`, po jednej właściwości na wiersz.
- Wiersze zaczynające się od `#` to komentarze (tylko baner nagłówka).
- Właściwości są **scalone ze wszystkich partycji**: system, system_ext, product, vendor, odm oraz obrazów `_dlkm`. Prawdziwe urządzenie składa `build.prop` z nich wszystkich. Korpus odtwarza ten złożony widok.
- Hasz verified boot jest dołączony jako **`ro.boot.vbmeta.digest`** (SHA-256 w małych literach hex z `vbmeta` urządzenia), obok właściwości. Niektóre starsze kompilacje go nie mają.
- Liczba to zwykle ~300-390 właściwości na kompilację.

Kanał jest zakodowany w nazwie pliku: brak wrostka = stable, `_beta_` = beta, `_canary_` = canary. `<incremental>` to numer inkrementalny kompilacji Google.

## `index.json`

Maszynowo czytelny manifest w katalogu głównym repozytorium. Dwa pola najwyższego poziomu: `generated`, znacznik czasu UTC, w którym zbudowano manifest (`YYYY-MM-DDTHH:MM:SSZ`), oraz `devices`, obiekt kluczowany nazwą kodową (nazwy kodowe posortowane). Każda nazwa kodowa niesie metadane sprzętu (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) oraz mapę `channels`. Każdy kanał (`release`, `beta`, `canary`) opisuje swoją najnowszą kompilację i wymienia niedawne:

| Pole | Znaczenie |
|---|---|
| `model` | Nazwa handlowa (np. `Pixel 8a`). Poziom urządzenia. |
| `soc` | System-on-chip. Poziom urządzenia. |
| `first_api_level` | `ro.product.first_api_level` (API, z którym urządzenie zadebiutowało). Poziom urządzenia. |
| `vbmeta_public_key_digest` | SHA-256 klucza publicznego, którym podpisany jest `vbmeta` urządzenia, taki sam w każdym kanale. Od Androida 16 bootloader udostępnia go jako `ro.boot.vbmeta.public_key_digest`, dlatego nie jest częścią plików `.prop`. Poziom urządzenia. |
| `latest` | Ścieżka względem repozytorium do najnowszego `.prop` kanału. Równa się `builds[0].prop`. |
| `build` | Build ID najnowszej kompilacji (np. `BP31.250610.004`). |
| `incremental` | Numer inkrementalny najnowszej kompilacji. |
| `security_patch` | `ro.build.version.security_patch` najnowszej kompilacji. |
| `android` | Wersja Androida najnowszej kompilacji. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` najnowszej kompilacji. |
| `source` | Pipeline, który wyprodukował zatwierdzony korpus (`ci` lub `seed`). |
| `builds` | Niedawne kompilacje kanału, od najnowszej (do 8). Każdy wpis: `prop` (ścieżka do `.prop` względem repozytorium), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Numery incremental starszych kompilacji kanału, które nadal są w repozytorium, od najnowszej. Pole występuje tylko wtedy, gdy takie istnieją. Urządzenie i incremental wskazują jedną kompilację w jednym kanale, więc wyszukaj ją tutaj lub w `builds`, zamiast zgadywać kanał. |

Istniejące nazwy pól są stabilne. Mogą pojawić się nowe pola, żadne nie jest zmieniane. Pole bez wartości w kompilacji źródłowej jest pomijane, dlatego wszystkie pola kompilacji poza `prop` i `incremental` traktuj jako opcjonalne.

## Wydania

Każda fala danych to wydanie oznaczone tagiem `build-YYYYMMDD`, z każdym `.prop` dołączonym osobno plus `index.json`. Użyj wydania dla przypiętego zrzutu lub `raw` z repozytorium dla zawsze najnowszego.

## Podpisy

`index.json` i każdy wymieniony w nim `.prop` ma obok siebie oddzielony podpis w `<path>.sig`: jedna linia, `fp-victorgabriel7dev-buildprop-v1:<base64>`, gdzie base64 to podpis Ed25519 nad SHA-256 w hex małymi literami z bajtów pliku. Klucz publiczny jest publikowany w surowej postaci (32 bajty) w `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, więc feed weryfikuje się sam: ponownie oblicz SHA-256 w hex pliku, zdekoduj `.sig` z base64 i sprawdź go względem tego klucza dowolnym weryfikatorem Ed25519. Konsument, który wymusza podpisy, pobiera `<path>.sig` obok każdego pliku i odrzuca go przy niezgodności lub braku podpisu. Starsze zarchiwizowane kompilacje spoza `index.json` mogą nie mieć podpisu, a pliki w wydaniach nie zawierają `.sig`. Po każdej fali danych nowe podpisy pojawiają się z niewielkim opóźnieniem, więc przy nieaktualnym podpisie spróbuj ponownie później, zamiast przyjmować plik bez weryfikacji.

## Źródło prawdy

Wszystko jest wyodrębniane z oficjalnych obrazów factory i OTA Google ([Google Android Images](https://developers.google.com/android/images), [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota)). Nic nie jest pisane ręcznie. Zobacz [FILE-STRUCTURE](FILE-STRUCTURE.md), aby dowiedzieć się, jak to jest ułożone, oraz [AI-AGENTS](AI-AGENTS.md) dla kontraktu korzystania.

<!-- doc-footer -->

---

> _Ta dokumentacja została wygenerowana za pomocą Claude (Anthropic) i jest utrzymywana przez VictorGabriel7Dev. Poprawki i ulepszenia są mile widziane, zobacz [CONTRIBUTING.md](CONTRIBUTING.md)._

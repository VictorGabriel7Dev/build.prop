<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  przeglądalne, automatycznie aktualizowane archiwum prawdziwych danych build.prop Pixela
   Prosto z oficjalnych obrazów factory i OTA Google: pełne, wszystkie partycje, z vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · Polski · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Przeglądalne, automatycznie aktualizowane archiwum prawdziwych danych `build.prop` dla Pixela, prosto z oficjalnych obrazów Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Wersjonowane archiwum **najnowszych kompilacji z każdego kanału** (stable, beta i canary) dla każdego współczesnego Pixela, wyodrębnione bezpośrednio z oficjalnych obrazów factory i OTA Google. Każdy wpis to **pełny** `build.prop`, scalony ze **wszystkich partycji** (system, system_ext, product, vendor, odm oraz obrazów `_dlkm`), i zawiera **`ro.boot.vbmeta.digest`** (hasz verified boot). Wszystko jest przechowywane w repozytorium, zindeksowane w maszynowo czytelnym `index.json` i publikowane jako zasoby wydania. Nie są wymagane żadne narzędzia.

## Pobierz dane

Trzy sposoby, bez konfiguracji:

- **Przeglądaj repozytorium**, otwórz [`<codename>/`](.) i wybierz plik. Nazewnictwo według kanału:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, maszynowo czytelny manifest mapujący każde urządzenie → kanał → najnowszą kompilację, z `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` i `vbmeta_digest`. Idealny do automatyzacji i narzędzi.
- **Releases**, każdy plik `.prop` jest dołączany osobno (plus `index.json`) do najnowszego [release](https://github.com/VictorGabriel7Dev/build.prop/releases) (oznaczonego tagiem `build-YYYYMMDD`).

**Zweryfikuj:** `index.json` i każdy wymieniony w nim `.prop` jest dostarczany z osobnym podpisem Ed25519 (`<path>.sig`), weryfikowalnym względem klucza publicznego w `keyring/`, więc dane weryfikują się same.

Każdy `.prop` to pełny, uporządkowany zestaw właściwości dla dokładnie tego urządzenia i tej kompilacji, wszystkie partycje, plus `ro.boot.vbmeta.digest`.

## Co zawiera

- **Każde współczesne urządzenie Pixel** (Pixel 6 i nowsze).
- **Trzy kanały na urządzenie**, stable, beta i canary, najnowsze kompilacje każdego z nich (zależnie od tego, co Google faktycznie publikuje. Niektóre zupełnie nowe urządzenia mają na razie tylko jedną lub dwie kompilacje na canary).
- **Pełny `build.prop`** na każdą kompilację (~300-390 właściwości), scalony ze wszystkich partycji.
- **`vbmeta.digest`** (hasz verified boot) przechowywany obok właściwości.

## Zbuduj samodzielnie

Aby wyodrębnić pojedynczy `.prop` lokalnie, zamiast go pobierać, potrzebujesz środowiska uniksopodobnego (Linux lub macOS z Bash) oraz `p7zip-full`, `e2fsprogs`, `erofs-utils`, `lz4`, `cpio`, `dos2unix`, `aria2`, `curl`, `xxd`, `jq` i Pythona ≥3.8 z `payload_dumper`. `requirements.sh` instaluje zależności w większości menedżerów pakietów (apt, pacman, dnf, yum, zypper, apk, xbps, brew, Termux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

Obsługiwane urządzenia to obrazy factory i OTA z [Google Android Images](https://developers.google.com/android/images) oraz [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota). Wyodrębnianie odczytuje każdą partycję payload po kolei (niskie zużycie pamięci) i obsługuje obrazy EROFS, ext4, sparse oraz boot/init_boot.

## Automatyzacja

Archiwum jest automatycznie utrzymywane w aktualności: gdy Google publikuje nowe kompilacje, są one wyodrębniane (w całości, wszystkie partycje, z `vbmeta.digest`), nowe `.prop` są zatwierdzane pod `<codename>/`, `index.json` jest odświeżany, a datowane wydanie (`build-YYYYMMDD`) jest tworzone, aby obserwujący byli powiadamiani o każdej fali.

Cały proces realizuje `.github/workflows/build.yml`. Można go też uruchomić na żądanie (`workflow_dispatch`) dla wybranych urządzeń i kanałów.

## Agenci AI

Korpus jest zbudowany tak, aby mogły z niego korzystać programy i agenci, a nie tylko czytać go ludzie. `index.json` to maszynowo czytelny kontrakt (urządzenie, kanał, najnowsza kompilacja, wraz z kluczowymi polami odcisku), każdy `.prop` to zwykły plik klucz/wartość, a datowane wydania dołączają każdy `.prop` osobno. Współtwórcy będący agentami i automatyzacją są mile widziani, obowiązuje ich ten sam próg przeglądu co ludzi. Zobacz [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md), aby poznać kontrakt danych i sposób korzystania z niego.

## Dokumentacja

Pełna dokumentacja znajduje się w [Wiki](../../wiki), po jednej stronie na język. Obejmuje format danych, strukturę plików korpusu oraz kontrakt dla agentów.

- [Agenci AI](docs/AI-AGENTS.md), kontrakt danych dla programów i agentów.
- [Format danych](docs/DATA-FORMAT.md), co oznacza każde pole `.prop` i `index.json`.
- [Struktura plików](docs/FILE-STRUCTURE.md), jak ułożony jest korpus i repozytorium.

## Podziękowania

Ten projekt jest forkiem **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** autorstwa **[@T3SL4](https://github.com/0x11DFE)**, który jako pierwszy opracował potok wyodrębniania OTA-do-prop. Pełne uznanie za oryginalną pracę należy się jej autorowi.

## Zobacz także

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: używaj Telegrama jako magazynu obiektów z małego Go CLI.

## Kontakt

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Znaki towarowe

Android, Pixel i Google są znakami towarowymi Google LLC. Ten projekt jest niezależnym archiwum publicznie dostępnych danych i nie jest powiązany z Google, wspierany ani sponsorowany przez Google.

## Licencja

**GNU GPL-3.0-or-later**, zobacz [LICENSE](LICENSE). Copyleft: każdy, kto rozpowszechnia zmodyfikowaną wersję, musi udostępnić jej kod źródłowy na tych samych warunkach.

## Tagi

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

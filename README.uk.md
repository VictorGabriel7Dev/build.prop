<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  зручний для перегляду, автоматично оновлюваний архів реальних даних build.prop пристроїв Pixel
   Напряму з офіційних заводських (factory) та OTA образів Google: повний, усі розділи, з vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · Українська · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Зручний для перегляду, автоматично оновлюваний архів реальних даних `build.prop` пристроїв Pixel, напряму з офіційних образів Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Версійований архів **останніх складань кожного каналу** (stable, beta та canary) для кожного сучасного Pixel, витягнутих напряму з офіційних заводських (factory) та OTA образів Google. Кожен запис є **повним** `build.prop`, об'єднаним з **усіх розділів** (system, system_ext, product, vendor, odm та образів `_dlkm`), і містить **`ro.boot.vbmeta.digest`** (хеш перевіреного завантаження). Усе зберігається в репозиторії, індексується у машиночитаному `index.json` і публікується як ресурси релізів. Жодних інструментів не потрібно.

## Отримати дані

Три способи, без жодного налаштування:

- **Перегляд репозиторію**, відкрийте [`<codename>/`](.) і виберіть файл. Іменування за каналом:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, машиночитаний маніфест, що зіставляє кожен пристрій, канал та останнє складання, з полями `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` та `vbmeta_digest`. Ідеально для автоматизації та інструментів.
- **Релізи**, кожен `.prop` додається окремо (разом з `index.json`) до останнього [релізу](https://github.com/VictorGabriel7Dev/build.prop/releases) (з тегом `build-YYYYMMDD`).

**Перевірка:** `index.json` і кожен зазначений у ньому `.prop` постачається з окремим підписом Ed25519 (`<path>.sig`), який можна перевірити за відкритим ключем у `keyring/`, тож дані перевіряються самі собою.

Кожен `.prop` є повним, упорядкованим набором властивостей для цього конкретного пристрою та складання, усі розділи, плюс `ro.boot.vbmeta.digest`.

## Що всередині

- **Кожен сучасний пристрій Pixel** (Pixel 6 і новіші).
- **Три канали на пристрій**, stable, beta та canary, останні складання кожного (залежно від того, що Google фактично публікує. Деякі зовсім нові пристрої мають лише одне-два складання на canary).
- **Повний `build.prop`** на складання (~300-390 властивостей), об'єднаний з усіх розділів.
- **`vbmeta.digest`** (хеш перевіреного завантаження) зберігається поряд із властивостями.

## Зібрати самостійно

Щоб витягти один `.prop` локально замість завантаження, потрібне Unix-подібне середовище (Linux або macOS з Bash), а також `p7zip-full`, `e2fsprogs`, `erofs-utils`, `lz4`, `cpio`, `dos2unix`, `aria2`, `curl`, `xxd`, `jq` і Python ≥3.8 з `payload_dumper`. `requirements.sh` встановлює залежності для більшості пакетних менеджерів (apt, pacman, dnf, yum, zypper, apk, xbps, brew, Termux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

Підтримувані пристрої є заводськими та OTA образами на [Google Android Images](https://developers.google.com/android/images) та [сторінках Beta OTA](https://developer.android.com/about/versions/17/download-ota). Витягування читає кожен розділ payload по черзі (низьке споживання пам'яті) та обробляє образи EROFS, ext4, sparse і boot/init_boot.

## Автоматизація

Архів оновлюється автоматично: щойно Google публікує нові складання, вони витягуються (повністю, усі розділи, з `vbmeta.digest`), нові `.prop` комітяться в `<codename>/`, `index.json` оновлюється, і створюється датований реліз (`build-YYYYMMDD`), щоб спостерігачі отримували сповіщення про кожну хвилю.

Увесь конвеєр міститься в `.github/workflows/build.yml`. Його також можна запустити на вимогу (`workflow_dispatch`) для вибраних пристроїв і каналів.

## AI агенти

Корпус створено для споживання програмами та агентами, а не лише для читання людьми. `index.json` є машиночитаним контрактом (пристрій, канал, останнє складання, з ключовими полями відбитка), кожен `.prop` є звичайним файлом ключ/значення, а датовані релізи додають кожен `.prop` окремо. Контриб'ютори-агенти та автоматизація вітаються і тримаються того самого рівня перевірки, що й люди. Див. [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) щодо контракту даних і способу його споживання.

## Документація

Повна документація знаходиться у [Wiki](../../wiki), по одній сторінці на мову. Вона охоплює формат даних, файлову структуру корпусу та контракт агента.

- [AI агенти](docs/AI-AGENTS.md), контракт даних для програм та агентів.
- [Формат даних](docs/DATA-FORMAT.md), що означає кожне поле `.prop` та `index.json`.
- [Файлова структура](docs/FILE-STRUCTURE.md), як організовано корпус і репозиторій.

## Подяки

Цей проєкт є форком **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** від **[@T3SL4](https://github.com/0x11DFE)**, який започаткував конвеєр витягування OTA-to-prop. Уся заслуга за оригінальну роботу належить її автору.

## Дивіться також

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: використовуйте Telegram як сховище об'єктів із крихітного Go CLI.

## Контакти

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Торгові марки

Android, Pixel та Google є торговими марками Google LLC. Цей проєкт є незалежним архівом загальнодоступних даних і не пов'язаний із Google, не схвалений і не спонсорований ним.

## Ліцензія

**GNU GPL-3.0-or-later**, див. [LICENSE](LICENSE). Copyleft: кожен, хто розповсюджує змінену версію, повинен надати її вихідний код на тих самих умовах.

## Теги

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

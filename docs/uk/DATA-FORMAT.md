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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · Українська · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Формат даних

Що означає кожна частина корпусу.

## Файли `.prop`

Кожен `<codename>/<codename>[_<channel>]_<incremental>.prop` є **повним** `build.prop` для одного конкретного пристрою та складання, у стандартному форматі властивостей Android:

- `key=value`, по одній властивості на рядок.
- Рядки, що починаються з `#`, є коментарями (лише банер заголовка).
- Властивості **об'єднані з усіх розділів**: system, system_ext, product, vendor, odm та образів `_dlkm`. Реальний пристрій складає `build.prop` з усіх цих джерел. Корпус відтворює цей складений вигляд.
- Хеш перевіреного завантаження включено як **`ro.boot.vbmeta.digest`** (SHA-256 у нижньому регістрі hex від `vbmeta` пристрою), поряд із властивостями. У деяких старіших збірках його немає.
- Кількість зазвичай ~300-390 властивостей на складання.

Канал закодовано в імені файлу: без інфікса = stable, `_beta_` = beta, `_canary_` = canary. `<incremental>` є інкрементним номером складання Google.

## `index.json`

Машиночитаний маніфест у корені репозиторію. Два поля верхнього рівня: `generated`, позначка часу в UTC, коли було зібрано маніфест (`YYYY-MM-DDTHH:MM:SSZ`), і `devices`, об'єкт із ключем за кодовим іменем (кодові імена відсортовані). Кожне кодове ім'я несе апаратні метадані (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) і карту `channels`. Кожен канал (`release`, `beta`, `canary`) описує своє найновіше складання та перелічує недавні:

| Поле | Значення |
|---|---|
| `model` | Маркетингова назва (напр. `Pixel 8a`). Рівень пристрою. |
| `soc` | System-on-chip. Рівень пристрою. |
| `first_api_level` | `ro.product.first_api_level` (API, з яким пристрій вийшов). Рівень пристрою. |
| `vbmeta_public_key_digest` | SHA-256 відкритого ключа, яким підписано `vbmeta` пристрою, однаковий у всіх каналах. Починаючи з Android 16 завантажувач надає його як `ro.boot.vbmeta.public_key_digest`, тому до файлів `.prop` він не входить. Рівень пристрою. |
| `latest` | Шлях до найновішого `.prop` каналу відносно репозиторію. Дорівнює `builds[0].prop`. |
| `build` | Build ID найновішого складання (напр. `BP31.250610.004`). |
| `incremental` | Інкрементний номер найновішого складання. |
| `security_patch` | `ro.build.version.security_patch` найновішого складання. |
| `android` | Версія Android найновішого складання. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` найновішого складання. |
| `source` | Конвеєр, що створив закомічений корпус (`ci` або `seed`). |
| `builds` | Недавні складання каналу, від найновішого (до 8). Кожен запис: `prop` (шлях до `.prop` відносно репозиторію), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Номери incremental старіших збірок каналу, які ще є в репозиторії, від новіших до старіших. Поле присутнє, лише якщо такі збірки є. Пристрій та incremental однозначно визначають одну збірку в одному каналі, тому шукайте збірку тут або в `builds`, а не вгадуйте канал. |

Наявні імена полів стабільні. Можуть додаватися нові поля, жодне не перейменовується. Поле без значення у вихідній збірці пропускається, тому вважайте всі поля збірки, крім `prop` і `incremental`, необов'язковими.

## Релізи

Кожна хвиля даних є релізом із тегом `build-YYYYMMDD`, де кожен `.prop` додано окремо плюс `index.json`. Використовуйте реліз для закріпленого знімка або `raw` репозиторію для завжди-останнього.

## Підписи

Біля `index.json` і кожного зазначеного в ньому `.prop` лежить відокремлений підпис у `<path>.sig`: один рядок, `fp-victorgabriel7dev-buildprop-v1:<base64>`, де base64 є підписом Ed25519 над SHA-256 у hex нижнього регістру від байтів файлу. Відкритий ключ публікується у сирому вигляді (32 байти) у `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, тож feed перевіряється сам: перерахуйте SHA-256 у hex для файлу, декодуйте `.sig` з base64 та звірте його з цим ключем будь-яким верифікатором Ed25519. Споживач, який вимагає підписи, завантажує `<path>.sig` поряд із кожним файлом і відхиляє його за невідповідності або відсутнього підпису. Старіші архівні збірки поза `index.json` можуть не мати підпису, а файли релізів публікуються без `.sig`. Після кожної хвилі даних нові підписи з'являються з невеликою затримкою, тож за застарілого підпису повторіть спробу пізніше, а не приймайте файл без перевірки.

## Джерело істини

Усе витягується з офіційних заводських та OTA образів Google ([Google Android Images](https://developers.google.com/android/images), [сторінки Beta OTA](https://developer.android.com/about/versions/17/download-ota)). Нічого не написано вручну. Див. [FILE-STRUCTURE](FILE-STRUCTURE.md) щодо того, як це організовано, та [AI-AGENTS](AI-AGENTS.md) щодо контракту споживання.

<!-- doc-footer -->

---

> _Ця документація створена за допомогою Claude (Anthropic) і підтримується VictorGabriel7Dev. Виправлення та покращення вітаються, див. [CONTRIBUTING.md](CONTRIBUTING.md)._

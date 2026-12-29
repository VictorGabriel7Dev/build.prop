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

Кожен `<codename>/<codename>[_<channel>]_<incremental>.prop` є **повним** `build.prop` для одного конкретного пристрою та збірки, у стандартному форматі властивостей Android:

- `key=value`, по одній властивості на рядок.
- Рядки, що починаються з `#`, є коментарями (лише банер заголовка).
- Властивості **об'єднані з усіх розділів**: system, system_ext, product, vendor, odm та образів `_dlkm`. Реальний пристрій складає `build.prop` з усіх цих джерел. Корпус відтворює цей складений вигляд.
- Хеш перевіреного завантаження включено як **`ro.boot.vbmeta.digest`** (SHA-256 від `vbmeta` пристрою в hex у нижньому регістрі), поряд із властивостями. Він є в кожній повній збірці.
- Кількість зазвичай ~300-390 властивостей на збірку. Файл, у якому бракує розділу або менше ніж 250 властивостей, є результатом неповного витягування: він зберігається в репозиторії, але не зазначений в `index.json`.

Канал закодовано в імені файлу: без інфікса = stable (канал `release` в `index.json`), `_beta_` = beta, `_canary_` = canary. `<incremental>` є інкрементним номером збірки Google.

## `index.json`

Машиночитаний маніфест у корені репозиторію. Два поля верхнього рівня: `generated`, позначка часу створення маніфесту в UTC (`YYYY-MM-DDTHH:MM:SSZ`), і `devices`, об'єкт, ключами якого є кодові імена (вони відсортовані). Кожне кодове ім'я містить апаратні метадані (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) і словник `channels`. Кожен канал (`release`, `beta`, `canary`) описує свою найновішу збірку та перелічує нещодавні:

| Поле | Значення |
|---|---|
| `model` | Маркетингова назва (напр. `Pixel 8a`). Рівень пристрою. |
| `soc` | System-on-chip. Рівень пристрою. |
| `first_api_level` | `ro.product.first_api_level` (API, з яким пристрій вийшов). Рівень пристрою. |
| `vbmeta_public_key_digest` | SHA-256 відкритого ключа, яким перевіряється `vbmeta` пристрою, однаковий у всіх каналах. Починаючи з Android 16 завантажувач надає цей дайджест як `ro.boot.vbmeta.public_key_digest`, тому до файлів `.prop` він не входить. Рівень пристрою. |
| `latest` | Шлях до найновішого `.prop` каналу відносно репозиторію. Дорівнює `builds[0].prop`. |
| `build` | Build ID найновішої збірки (напр. `BP31.250610.004`). |
| `incremental` | Інкрементний номер найновішої збірки. |
| `security_patch` | `ro.build.version.security_patch` найновішої збірки. |
| `android` | Версія Android найновішої збірки. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` найновішої збірки. |
| `source` | Конвеєр, що створив закомічений корпус (`ci` або `seed`). |
| `builds` | Нещодавні збірки каналу, від найновішої (до 8). Кожен запис: `prop` (шлях до `.prop` відносно репозиторію), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Номери incremental старіших повних збірок каналу, які ще є в репозиторії, від новіших до старіших. Поле присутнє, лише якщо такі збірки є. Пристрій та incremental однозначно визначають одну збірку в одному каналі, тому шукайте збірку тут або в `builds`, а не вгадуйте канал. |

Наявні імена полів стабільні. Можуть додаватися нові поля, жодне не перейменовується. Поле без значення у вихідній збірці пропускається, тому вважайте всі поля збірки, крім `prop` і `incremental`, необов'язковими.

## Релізи

Кожна хвиля даних є релізом із тегом `build-YYYYMMDD` (друга хвиля того самого дня отримує `.2`), до якого окремо додано файли `.prop` цієї хвилі, а також `index.json`. Для закріпленого знімка всього архіву використовуйте тег релізу. Для завжди актуальних даних використовуйте `raw` з гілки `main`.

## Підписи

Біля `index.json` і кожного `.prop`, зазначеного в його списках `builds`, лежить відокремлений підпис у `<path>.sig`: один рядок, `fp-victorgabriel7dev-buildprop-v1:<base64>`, де base64 є підписом Ed25519 над SHA-256 байтів файлу, записаним у hex у нижньому регістрі. Відкритий ключ публікується у сирому вигляді (32 байти) у `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, тож дані можна перевірити автономно: заново обчисліть SHA-256 у hex для файлу, декодуйте `.sig` з base64 та перевірте підпис за цим ключем будь-яким верифікатором Ed25519. Споживач, який вимагає підписи, завантажує `<path>.sig` поряд із кожним файлом і відхиляє його за невідповідності або відсутності підпису. Збірки, зазначені лише в `archive`, можуть не мати підпису, а ресурси релізів публікуються без файлів `.sig`. Після кожної хвилі даних нові підписи з'являються в `main` з невеликою затримкою: якщо підпис там застарілий або відсутній, повторіть спробу пізніше, а не приймайте файл без перевірки. Тег релізу створюється до цих підписів і ніколи не змінюється: `index.json` у ньому не проходить перевірку, а взятий з нього `.prop` перевіряється за його `.sig` у `main`. Якщо ця перевірка не проходить, бо файл пізніше було виправлено, використовуйте копію з `main`.

## Джерело істини

Усе витягується з офіційних заводських та OTA-образів Google ([Google Android Images](https://developers.google.com/android/images), [сторінки Beta OTA](https://developer.android.com/about/versions/18/download-ota)). Нічого не написано вручну. Див. [FILE-STRUCTURE](FILE-STRUCTURE.md) щодо того, як це організовано, та [AI-AGENTS](AI-AGENTS.md) щодо контракту споживання.

<!-- doc-footer -->

---

> _Ця документація створена за допомогою Claude (Anthropic) і підтримується VictorGabriel7Dev. Виправлення та покращення вітаються, див. [CONTRIBUTING.md](CONTRIBUTING.md)._

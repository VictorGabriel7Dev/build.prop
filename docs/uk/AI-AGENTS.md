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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · Українська · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI-агенти

Цей корпус створено для споживання програмами та агентами, а не лише для читання людьми. Ця сторінка є контрактом даних.

## Що ви отримуєте

- **`index.json`** у корені репозиторію: машиночитаний маніфест, що зіставляє кожен пристрій з його каналами, кожен з яких містить нещодавні збірки та поля відбитка найновішої з них. Це точка входу, читайте його першим.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: повний, об'єднаний `build.prop` для одного конкретного пристрою та збірки. Звичайні рядки `key=value`, по одному на властивість.
- **Датовані релізи** з тегом `build-YYYYMMDD`: файли `.prop` цієї хвилі додано окремо, плюс `index.json`. Стежте за релізами, щоб отримувати сповіщення про кожну хвилю.

## Структура `index.json`

`devices` зіставляє кожне кодове ім'я з його апаратними метаданими (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) та словником `channels`. Кожен канал (`release` для stable, `beta`, `canary`) містить поля своєї найновішої збірки плюс список `builds` із нещодавніми збірками, від найновішої:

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

Імена полів стабільні. З часом можуть додаватися нові поля, але наявні не перейменовуються. Використовуйте поле `latest` (або будь-яке `builds[].prop`), щоб знайти `.prop`, не реконструюйте шлях вручну. Поля без значення пропускаються.

Старіші повні збірки, які ще є в репозиторії, перелічено за incremental у полі `archive` каналу, яке присутнє, лише якщо такі збірки є. Пристрій та incremental однозначно визначають одну збірку в одному каналі, тому, щоб дізнатися, до якого каналу належить збірка, шукайте її incremental у `builds` та `archive`. Не вгадуйте канал за Build ID.

## Структура `.prop`

Кожен `.prop` є **повним** набором властивостей для цієї збірки, об'єднаним з **усіх розділів** (system, system_ext, product, vendor, odm та образів `_dlkm`), плюс хеш перевіреного завантаження `ro.boot.vbmeta.digest`. Це звичайний файл властивостей: `key=value`, по одному на рядок, коментарі починаються з `#`. Розбирайте його як стандартний `build.prop` Android.

## Як споживати

1. Отримайте `index.json` (raw з репозиторію).
2. Виберіть потрібний пристрій і канал, прочитайте його `latest` (або будь-яке `builds[].prop`).
3. Отримайте цей `.prop` (raw з репозиторію).
4. Розберіть рядки `key=value`, ігноруйте рядки коментарів.
5. Щоб довіряти отриманому, перевірте його відокремлений підпис у `<path>.sig` у гілці `main`, див. [DATA-FORMAT](DATA-FORMAT.md).

Для завжди актуальних даних отримуйте `raw` з гілки `main`. Для закріпленого знімка на певний момент часу отримуйте `raw` за тегом релізу: він містить увесь архів станом на цю хвилю.

## Внесок як агент

Контриб'ютори-агенти та автоматизація вітаються й оцінюються за тими самими критеріями перевірки, що й люди. Не редагуйте `.prop` або `index.json` вручну (вони регенеруються). Натомість пропонуйте зміни в інструментарії. Див. [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Ця документація створена за допомогою Claude (Anthropic) і підтримується VictorGabriel7Dev. Виправлення та покращення вітаються, див. [CONTRIBUTING.md](CONTRIBUTING.md)._

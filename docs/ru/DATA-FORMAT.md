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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · Русский · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Формат данных

Что означает каждая часть корпуса.

## Файлы `.prop`

Каждый `<codename>/<codename>[_<channel>]_<incremental>.prop` представляет собой **полный** `build.prop` для одного конкретного устройства и сборки, в стандартном формате свойств Android:

- `key=value`, одно свойство на строку.
- Строки, начинающиеся с `#`, являются комментариями (только баннер заголовка).
- Свойства **объединены по всем разделам**: system, system_ext, product, vendor, odm и образы `_dlkm`. Реальное устройство составляет `build.prop` из всех них. Корпус воспроизводит этот составной вид.
- Хеш verified boot включён как **`ro.boot.vbmeta.digest`** (SHA-256 от `vbmeta` устройства в шестнадцатеричном виде, в нижнем регистре), рядом со свойствами. Он есть в каждой полной сборке.
- Количество обычно составляет ~300-390 свойств на сборку. Файл, в котором отсутствует раздел или меньше 250 свойств, является результатом неполного извлечения: он хранится в репозитории, но не указан в `index.json`.

Канал кодируется в имени файла: без инфикса = stable (канал `release` в `index.json`), `_beta_` = beta, `_canary_` = canary. `<incremental>` представляет собой инкрементальный номер сборки Google.

## `index.json`

Машиночитаемый манифест в корне репозитория. Два поля верхнего уровня: `generated`, временная метка сборки манифеста в UTC (`YYYY-MM-DDTHH:MM:SSZ`), и `devices`, объект, ключами которого служат кодовые имена (они отсортированы). Каждое кодовое имя содержит аппаратные метаданные (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) и словарь `channels`. Каждый канал (`release`, `beta`, `canary`) описывает свою новейшую сборку и перечисляет недавние:

| Поле | Значение |
|---|---|
| `model` | Маркетинговое название (напр. `Pixel 8a`). Уровень устройства. |
| `soc` | Система на кристалле. Уровень устройства. |
| `first_api_level` | `ro.product.first_api_level` (API, на котором устройство вышло). Уровень устройства. |
| `vbmeta_public_key_digest` | SHA-256 открытого ключа, которым проверяется `vbmeta` устройства, одинаковый во всех каналах. Начиная с Android 16 загрузчик предоставляет этот дайджест как `ro.boot.vbmeta.public_key_digest`, поэтому в файлы `.prop` он не входит. Уровень устройства. |
| `latest` | Путь к новейшему `.prop` канала относительно репозитория. Равен `builds[0].prop`. |
| `build` | Идентификатор новейшей сборки (напр. `BP31.250610.004`). |
| `incremental` | Инкрементальный номер новейшей сборки. |
| `security_patch` | `ro.build.version.security_patch` новейшей сборки. |
| `android` | Версия Android новейшей сборки. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` новейшей сборки. |
| `source` | Конвейер, создавший закоммиченный корпус (`ci` или `seed`). |
| `builds` | Недавние сборки канала, от новейшей (до 8). Каждая запись: `prop` (путь к `.prop` относительно репозитория), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Номера incremental более старых полных сборок канала, которые ещё есть в репозитории, от новых к старым. Поле присутствует, только если такие сборки есть. Устройство и incremental однозначно определяют одну сборку в одном канале, поэтому ищите сборку здесь или в `builds`, а не угадывайте канал. |

Существующие имена полей стабильны. Новые поля могут добавляться, ни одно не переименовывается. Поле без значения в исходной сборке опускается, поэтому считайте все поля сборки, кроме `prop` и `incremental`, необязательными.

## Релизы

Каждая волна данных представляет собой релиз с тегом `build-YYYYMMDD` (вторая волна в тот же день получает `.2`), к которому отдельно прикреплены файлы `.prop` этой волны, плюс `index.json`. Для закреплённого снимка всего архива используйте тег релиза. Для всегда актуальных данных используйте `raw` из ветки `main`.

## Подписи

У `index.json` и каждого `.prop`, указанного в его списках `builds`, рядом лежит отсоединённая подпись в `<path>.sig`: одна строка, `fp-victorgabriel7dev-buildprop-v1:<base64>`, где base64 является подписью Ed25519 над SHA-256 байтов файла, записанным в hex в нижнем регистре. Открытый ключ публикуется в сыром виде (32 байта) в `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, поэтому данные можно проверить автономно: заново вычислите SHA-256 в hex для файла, декодируйте `.sig` из base64 и проверьте подпись по этому ключу любым верификатором Ed25519. Потребитель, который требует подписи, запрашивает `<path>.sig` рядом с каждым файлом и отклоняет его при несоответствии или отсутствии подписи. У сборок, указанных только в `archive`, подписи может не быть, а ресурсы релизов публикуются без файлов `.sig`. После каждой волны данных новые подписи появляются в `main` с небольшой задержкой: если подпись там устарела или отсутствует, повторите попытку позже, а не принимайте файл без проверки. Тег релиза создаётся до этих подписей и никогда не меняется: `index.json` в нём не проходит проверку, а взятый из него `.prop` проверяется по его `.sig` в `main`. Если эта проверка не проходит, потому что файл позже был исправлен, используйте копию из `main`.

## Источник истины

Всё извлекается из официальных заводских и OTA-образов Google ([Google Android Images](https://developers.google.com/android/images), [страницы Beta OTA](https://developer.android.com/about/versions/18/download-ota)). Ничто не пишется вручную. О том, как это устроено, см. [FILE-STRUCTURE](FILE-STRUCTURE.md), а о контракте потребления см. [AI-AGENTS](AI-AGENTS.md).

<!-- doc-footer -->

---

> _Эта документация создана с помощью Claude (Anthropic) и поддерживается VictorGabriel7Dev. Исправления и улучшения приветствуются, см. [CONTRIBUTING.md](CONTRIBUTING.md)._

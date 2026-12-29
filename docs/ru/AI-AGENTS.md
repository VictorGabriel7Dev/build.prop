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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · Русский · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# ИИ-агенты

Этот корпус создан для потребления программами и агентами, а не только для чтения людьми. Эта страница представляет собой контракт данных.

## Что вы получаете

- **`index.json`** в корне репозитория: машиночитаемый манифест, сопоставляющий каждое устройство с его каналами, каждый из которых содержит недавние сборки и поля отпечатка самой новой из них. Это точка входа, читайте его первым.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: полный, объединённый `build.prop` для одного конкретного устройства и сборки. Обычные строки `key=value`, по одной на свойство.
- **Датированные релизы** с тегом `build-YYYYMMDD`: файлы `.prop` этой волны прикреплены отдельно, плюс `index.json`. Следите за релизами, чтобы получать уведомления о каждой волне.

## Структура `index.json`

`devices` сопоставляет каждое кодовое имя с его аппаратными метаданными (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) и словарём `channels`. Каждый канал (`release` для stable, `beta`, `canary`) содержит поля своей самой новой сборки плюс список `builds` с недавними сборками, от самой новой:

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

Имена полей стабильны. Со временем могут добавляться новые поля, но существующие не переименовываются. Используйте поле `latest` (или любое `builds[].prop`), чтобы найти `.prop`, не восстанавливайте путь вручную. Поля без значения опускаются.

Более старые полные сборки, которые ещё есть в репозитории, перечислены по incremental в поле `archive` канала, которое присутствует, только если такие сборки есть. Устройство и incremental однозначно определяют одну сборку в одном канале, поэтому, чтобы узнать, к какому каналу относится сборка, ищите её incremental в `builds` и `archive`. Не угадывайте канал по идентификатору сборки.

## Структура `.prop`

Каждый `.prop` представляет собой **полный** набор свойств для этой сборки, объединённый по **всем разделам** (system, system_ext, product, vendor, odm и образы `_dlkm`), плюс хеш verified boot `ro.boot.vbmeta.digest`. Это обычный файл свойств: `key=value`, по одному на строку, комментарии начинаются с `#`. Разбирайте его как стандартный Android `build.prop`.

## Как потреблять

1. Получите `index.json` (raw из репозитория).
2. Выберите нужные устройство и канал, прочитайте его `latest` (или любое `builds[].prop`).
3. Получите этот `.prop` (raw из репозитория).
4. Разберите строки `key=value`, игнорируйте строки комментариев.
5. Чтобы доверять полученному, проверьте его отсоединённую подпись в `<path>.sig` в ветке `main`, см. [DATA-FORMAT](DATA-FORMAT.md).

Для всегда актуальных данных получайте `raw` из ветки `main`. Для закреплённого снимка на определённый момент времени получайте `raw` по тегу релиза: он содержит весь архив по состоянию на эту волну.

## Участие в качестве агента

Участники-агенты и авторы автоматизации приветствуются и оцениваются по тем же критериям проверки, что и люди. Не редактируйте вручную `.prop` или `index.json` (они регенерируются). Вместо этого предлагайте изменения в инструментарии. См. [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Эта документация создана с помощью Claude (Anthropic) и поддерживается VictorGabriel7Dev. Исправления и улучшения приветствуются, см. [CONTRIBUTING.md](CONTRIBUTING.md)._

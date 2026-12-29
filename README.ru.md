<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  просматриваемый, автоматически обновляемый архив реальных данных build.prop для Pixel
   Прямо из официальных заводских и OTA-образов Google: полный, все разделы, с vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · Русский · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Просматриваемый, автоматически обновляемый архив реальных данных `build.prop` для Pixel, прямо из официальных образов Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Версионированный архив **последних сборок каждого канала** (stable, beta и canary) для каждого современного Pixel, извлечённый напрямую из официальных заводских и OTA-образов Google. Каждая запись представляет собой **полный** `build.prop`, объединённый по **всем разделам** (system, system_ext, product, vendor, odm и образы `_dlkm`), и содержит **`ro.boot.vbmeta.digest`** (хеш verified boot). Всё хранится в репозитории, индексируется в машиночитаемом `index.json` и публикуется как ресурсы релиза. Инструменты не требуются.

## Получить данные

Три способа, настройка не требуется:

- **Просмотр репозитория**, откройте [`<codename>/`](.) и выберите файл. Именование по каналам:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, машиночитаемый манифест, сопоставляющий каждому устройству и каналу его последнюю сборку, с `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` и `vbmeta_digest`. Идеально для автоматизации и инструментов.
- **Релизы**, каждая волна данных представляет собой [релиз](https://github.com/VictorGabriel7Dev/build.prop/releases) с тегом `build-YYYYMMDD`, к которому отдельно прикреплены файлы `.prop` этой волны, плюс `index.json`.

**Проверка:** в репозитории у `index.json` и каждого `.prop`, указанного в его списках `builds`, есть отсоединённая подпись Ed25519 (`<path>.sig`), которую можно проверить по открытому ключу в `keyring/`, так что данные можно проверить автономно.

Каждый `.prop` представляет собой полный, организованный набор свойств для этого конкретного устройства и сборки, все разделы, плюс `ro.boot.vbmeta.digest`.

## Что внутри

- **Каждое современное устройство Pixel** (Pixel 6 и новее).
- **Три канала на устройство**, stable, beta и canary, последние сборки каждого, в зависимости от того, что Google фактически публикует. У некоторых совсем новых устройств пока есть лишь одна-две сборки на canary.
- **Полный `build.prop`** на каждую сборку (~300-390 свойств), объединённый из всех разделов.
- **`vbmeta.digest`** (хеш verified boot) хранится рядом со свойствами.

## Собрать самостоятельно

Чтобы извлечь `.prop` локально вместо его загрузки, вам понадобится Linux с Bash и Python 3.9 или новее. `requirements.sh` устанавливает всё остальное (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` и несколько распространённых инструментов) с помощью менеджера пакетов вашего дистрибутива.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` принимает одно или несколько кодовых имён через запятую, `--tracks` любые из `stable`, `beta` и `canary`, а `--per-track` задаёт, сколько недавних сборок каждого канала брать. Поддерживаются устройства, для которых есть заводские или OTA-образы на [Google Android Images](https://developers.google.com/android/images) и [страницах Beta OTA](https://developer.android.com/about/versions/18/download-ota). Для каждой сборки загружается несколько гигабайт. Обрабатываются образы EROFS, ext4, sparse и `super.img`.

## Автоматизация

Архив автоматически поддерживается в актуальном состоянии: по мере публикации Google новых сборок они извлекаются (полностью, все разделы, с `vbmeta.digest`), новые `.prop` коммитятся в `<codename>/`, `index.json` обновляется, и выпускается датированный релиз (`build-YYYYMMDD`), чтобы наблюдатели получали уведомление о каждой волне.

Весь конвейер находится в `.github/workflows/build.yml`. Его можно запустить и по требованию (`workflow_dispatch`) для выбранных устройств и каналов.

## ИИ-агенты

Корпус создан для потребления программами и агентами, а не только для чтения людьми. `index.json` представляет собой машиночитаемый контракт (устройство, канал, последняя сборка, с основными полями отпечатка), каждый `.prop` является обычным файлом ключ/значение, а к каждому датированному релизу отдельно прикреплены файлы `.prop` его волны. Участники-агенты и авторы автоматизации приветствуются и оцениваются по тем же критериям проверки, что и люди. Контракт данных и способ его потребления описаны в [`docs/AI-AGENTS.md`](docs/ru/AI-AGENTS.md).

## Документация

Полная документация находится в [Wiki](../../wiki), по одной странице на язык. Она охватывает формат данных, файловую структуру корпуса и контракт для агентов.

- [ИИ-агенты](docs/ru/AI-AGENTS.md), контракт данных для программ и агентов.
- [Формат данных](docs/ru/DATA-FORMAT.md), что означает каждое поле `.prop` и `index.json`.
- [Файловая структура](docs/ru/FILE-STRUCTURE.md), как устроены корпус и репозиторий.

## Благодарности

Этот проект является форком **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** от **[@T3SL4](https://github.com/0x11DFE)**, который впервые реализовал конвейер извлечения prop из OTA. Все заслуги за оригинальную работу принадлежат её автору.

## Смотрите также

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: используйте Telegram как объектное хранилище из крошечного Go CLI.

## Контакты

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Товарные знаки

Android, Pixel и Google являются товарными знаками Google LLC. Этот проект представляет собой независимый архив общедоступных данных и не связан с Google, не одобрен и не спонсируется им.

## Лицензия

**GNU GPL-3.0-or-later**, см. [LICENSE](LICENSE). Copyleft: каждый, кто распространяет изменённую версию, обязан предоставить её исходный код на тех же условиях.

## Теги

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · Русский · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# Файловая структура

Как устроены корпус и репозиторий.

## Верхний уровень

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build in the builds lists of index.json)
│   └── vbmeta_public_key.sha256
├── index.json                  # machine-readable manifest (device -> channel -> latest + recent builds), signed by index.json.sig
├── keyring/                    # raw ed25519 public key for the detached .prop / index.json signatures
├── README.md + README.<lang>.md # 22 languages
├── docs/                       # documentation, mirrored to the Wiki
│   ├── AI-AGENTS.md  DATA-FORMAT.md  FILE-STRUCTURE.md
│   └── <lang>/                 # translations, one directory per language
├── CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  CHANGELOG.md  LICENSE
├── requirements.sh             # install extraction dependencies (apt/pacman/dnf/...)
├── download_latest_ota_build.sh
├── extract_images.sh
├── build_props.sh  collect_prop.sh  util_functions.sh
├── pixel_fullprop.py  pixel_factory.py  gen_index.py  lpunpack.py
├── avbtool  payload_dumper/  VENDORED.md
└── .github/
    ├── workflows/              # build.yml (extract+release), ci.yml, wiki-sync.yml
    └── scripts/                # gen-doc-nav.py, gen_wiki.sh, i18n-accents.sh, wiki.conf
```

## Каталоги данных

У каждого устройства есть один каталог, названный по его кодовому имени (напр. `akita/`, `husky/`). Внутри находятся файлы `.prop` каждого канала, недавние сборки и более старые:

- `<codename>_<incremental>.prop`, stable
- `<codename>_beta_<incremental>.prop`, beta
- `<codename>_canary_<incremental>.prop`, canary

Сохраняются последние сборки каждого канала (архив пополняется). О том, что содержит `.prop`, см. [DATA-FORMAT](DATA-FORMAT.md).

## Инструментарий

`pixel_fullprop.py` загружает официальные образы Google и извлекает полные файлы `.prop`, по одной сборке за раз, обрабатывая образы EROFS, ext4, sparse и `super.img`. `requirements.sh` устанавливает его зависимости. `gen_index.py` перестраивает `index.json`. Конвейер запускается автоматически в `.github/workflows/build.yml`. Остальные shell-скрипты представляют собой исходный ручной путь: `download_latest_ota_build.sh` загружает образ в `dl/`, а `extract_images.sh` превращает его в `.prop`, без `ro.boot.vbmeta.digest`.

## Документация

`docs/` представляет собой источник истины для Wiki: английские страницы находятся в `docs/*.md`, их переводы в `docs/<lang>/`, а навигационный заголовок плюс нижний колонтитул с атрибуцией генерируются скриптом `.github/scripts/gen-doc-nav.py`. Wiki создаётся из `docs/` с помощью `.github/scripts/gen_wiki.sh` и синхронизируется с помощью `.github/workflows/wiki-sync.yml`.

<!-- doc-footer -->

---

> _Эта документация создана с помощью Claude (Anthropic) и поддерживается VictorGabriel7Dev. Исправления и улучшения приветствуются, см. [CONTRIBUTING.md](CONTRIBUTING.md)._

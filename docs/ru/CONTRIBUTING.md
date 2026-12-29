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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · Русский · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Участие в проекте

Спасибо за ваш интерес к **Pixel Prop Builder**. Этот репозиторий представляет собой автоматически обновляемый архив реальных данных `build.prop` для Pixel, плюс небольшой инструментарий, который их извлекает. Вклад приветствуется, как от людей, так и от агентов.

## Что представляет собой этот проект

Файлы `.prop` и `index.json` **генерируются** из официальных заводских и OTA-образов Google скриптами в этом репозитории и `.github/workflows/build.yml`. Они не пишутся вручную. Конвейер автоматически поддерживает корпус в актуальном состоянии и выпускает датированный релиз (`build-YYYYMMDD`) для каждой волны.

## Как помочь

- **Устройство отсутствует, указано неверно или устарело?** Откройте issue с кодовым именем устройства и каналом (stable/beta/canary). Архив следует за тем, что Google фактически публикует, поэтому устройство появляется только после того, как образ становится доступным.
- **Улучшите инструментарий.** Исправления для `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` или `gen_index.py` приветствуются: лучшее покрытие менеджеров пакетов, более надёжная обработка образов, более понятные ошибки.
- **Переводы.** README поставляется на 22 языках, а документация в `docs/<lang>/`. Сохраняйте верность перевода английскому оригиналу и не трогайте адреса ссылок, код или пути.

## Правила

- **Не редактируйте вручную файлы `.prop` или `index.json`.** Они регенерируются. Ручное изменение перезаписывается на следующей волне. Вместо этого исправляйте экстрактор.
- **Английский** для кода, комментариев и сообщений коммитов.
- Извлечение должно оставаться **нетребовательным к памяти и детерминированным** (по одному разделу за раз), так, как уже работают скрипты.
- Запустите `./requirements.sh`, затем извлечение локально, чтобы проверить изменение инструментария перед открытием PR.

## ИИ и агенты

Участники-агенты приветствуются и оцениваются по тем же критериям проверки, что и люди. `index.json` представляет собой машиночитаемый контракт, а каждый `.prop` является обычным файлом ключ/значение. Контракт данных описан в [`AI-AGENTS.md`](AI-AGENTS.md).

## Лицензия

Внося вклад, вы соглашаетесь с тем, что ваш вклад лицензируется в соответствии с **GNU GPL-3.0-or-later** проекта.

<!-- doc-footer -->

---

> _Эта документация создана с помощью Claude (Anthropic) и поддерживается VictorGabriel7Dev. Исправления и улучшения приветствуются, см. [CONTRIBUTING.md](CONTRIBUTING.md)._

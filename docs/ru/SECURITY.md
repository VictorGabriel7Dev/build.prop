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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · Русский · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Политика безопасности

## Область действия

**Pixel Prop Builder** представляет собой архив **общедоступных** данных, свойств `build.prop`, публикуемых Google в его официальных заводских и OTA-образах, плюс инструментарий, который их извлекает. Репозиторий не содержит секретов, учётных данных или приватных данных, а файлы `.prop` содержат только общедоступные свойства устройств.

Поэтому проблемы, связанные с безопасностью, ограничены **инструментарием** (скриптами извлечения и рабочим процессом), например:

- зависимость или шаг обработки образа, который мог бы запустить недоверенный код во время извлечения
- неправильная конфигурация рабочего процесса, которая могла бы раскрыть токен или опубликовать что-то не предназначенное для публикации
- проблема цепочки поставок в `requirements.sh` или подмодуле(ях)
- подписанный файл (`index.json` или `.prop`), подпись которого не проходит проверку по ключу из `keyring/`

## Сообщение о проблемах

Пожалуйста, сообщайте приватно, а не открывайте публичный issue:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Укажите, что вы обнаружили, как это воспроизвести и каково воздействие. Вы получите подтверждение и, после устранения, упоминание в журнале изменений, если пожелаете.

## Вне области действия

- Содержимое самих данных `.prop` (это общедоступные данные Google).
- Отсутствующие или устаревшие устройства представляют собой обычный issue, а не отчёт о безопасности.

<!-- doc-footer -->

---

> _Эта документация создана с помощью Claude (Anthropic) и поддерживается VictorGabriel7Dev. Исправления и улучшения приветствуются, см. [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · Українська · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Внесок

Дякуємо за інтерес до **Pixel Prop Builder**. Цей репозиторій є автоматично оновлюваним архівом реальних даних `build.prop` пристроїв Pixel та невеликим інструментарієм, що їх витягує. Внески вітаються, як від людей, так і від агентів.

## Чим є цей проєкт

Файли `.prop` та `index.json` **генеруються** з офіційних заводських та OTA-образів Google скриптами в цьому репозиторії та `.github/workflows/build.yml`. Вони не пишуться вручну. Конвеєр автоматично підтримує корпус актуальним і створює датований реліз (`build-YYYYMMDD`) для кожної хвилі.

## Як допомогти

- **Пристрою немає, він неправильний або застарілий?** Відкрийте issue з кодовим ім'ям пристрою та каналом (stable/beta/canary). Архів відповідає тому, що Google фактично публікує, тож пристрій з'являється лише тоді, коли образ стає доступним.
- **Покращіть інструментарій.** Виправлення для `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` або `gen_index.py` вітаються: краще покриття пакетних менеджерів, надійніша обробка образів, зрозуміліші помилки.
- **Переклади.** README постачається 22 мовами, а документація в `docs/<lang>/`. Зберігайте точність перекладу щодо англійського оригіналу і не чіпайте адреси посилань, код чи шляхи.

## Правила

- **Не редагуйте файли `.prop` або `index.json` вручну.** Вони регенеруються. Ручне редагування перезаписується на наступній хвилі. Натомість виправляйте екстрактор.
- **Англійська** для коду, коментарів та повідомлень комітів.
- Витягування має залишатися **ощадним щодо пам'яті та детермінованим** (по одному розділу за раз), так, як скрипти вже працюють.
- Запустіть `./requirements.sh`, а потім витягування локально, щоб перевірити зміну в інструментарії перед відкриттям PR.

## AI та агенти

Контриб'ютори-агенти вітаються й оцінюються за тими самими критеріями перевірки, що й люди. `index.json` є машиночитаним контрактом, а кожен `.prop` є звичайним файлом ключ/значення. Див. [`AI-AGENTS.md`](AI-AGENTS.md) щодо контракту даних.

## Ліцензія

Роблячи внесок, ви погоджуєтеся, що ваш внесок ліцензовано згідно з **GNU GPL-3.0-or-later** проєкту.

<!-- doc-footer -->

---

> _Ця документація створена за допомогою Claude (Anthropic) і підтримується VictorGabriel7Dev. Виправлення та покращення вітаються, див. [CONTRIBUTING.md](CONTRIBUTING.md)._

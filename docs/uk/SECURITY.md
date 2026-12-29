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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · Українська · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Політика безпеки

## Обсяг

**Pixel Prop Builder** є архівом **публічних** даних, властивостей `build.prop`, опублікованих Google у його офіційних заводських та OTA-образах, та інструментарієм, що їх витягує. Репозиторій не містить секретів, облікових даних чи приватних даних, а файли `.prop` містять лише загальнодоступні властивості пристроїв.

Тому проблеми, пов'язані з безпекою, обмежуються **інструментарієм** (скрипти витягування та воркфлоу), наприклад:

- залежність або крок обробки образу, що міг би виконати недовірений код під час витягування
- неправильна конфігурація воркфлоу, що могла б призвести до витоку токена або публікації чогось непередбаченого
- проблема ланцюга постачання в `requirements.sh` або сабмодулі(-ях)
- підписаний файл (`index.json` або `.prop`), підпис якого не проходить перевірку за ключем із `keyring/`

## Повідомлення про проблеми

Будь ласка, повідомляйте приватно, а не відкривайте публічний issue:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Вкажіть, що ви знайшли, як це відтворити та який вплив. Ви отримаєте підтвердження і, після усунення, згадку в журналі змін, якщо забажаєте.

## Поза обсягом

- Вміст самих даних `.prop` (це публічні дані Google).
- Пристрої, яких немає або які застаріли, це звичайний issue, а не звіт про безпеку.

<!-- doc-footer -->

---

> _Ця документація створена за допомогою Claude (Anthropic) і підтримується VictorGabriel7Dev. Виправлення та покращення вітаються, див. [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · فارسی · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# سیاست امنیتی

## دامنه

**Pixel Prop Builder** آرشیوی از داده‌های **عمومی** است، یعنی ویژگی‌های `build.prop` که گوگل در ایمیج‌های رسمی factory و OTA خود منتشر می‌کند، به‌همراه زنجیره‌ی ابزاری که آن را استخراج می‌کند. این مخزن هیچ راز، اعتبارنامه یا داده‌ی خصوصی ندارد، و فایل‌های `.prop` فقط شامل ویژگی‌های در دسترس عموم دستگاه هستند.

بنابراین مسائل مرتبط با امنیت محدود به **زنجیره‌ی ابزار** می‌شوند (اسکریپت‌های استخراج و workflow)، برای مثال:

- یک وابستگی یا مرحله‌ی مدیریت ایمیج که می‌تواند در حین استخراج کد نامطمئن را اجرا کند
- پیکربندی نادرست یک workflow که می‌تواند یک توکن را افشا کند یا چیزی ناخواسته را منتشر کند
- یک نگرانی زنجیره‌ی تأمین در `requirements.sh` یا زیرماژول(ها)
- یک فایل امضاشده (`index.json` یا یک `.prop`) که امضای آن با کلید موجود در `keyring/` راستی‌آزمایی نمی‌شود

## گزارش‌دهی

لطفاً به‌جای باز کردن یک issue عمومی، به‌صورت خصوصی گزارش دهید:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

آنچه یافته‌اید، نحوه‌ی بازتولید آن و تأثیر آن را بگنجانید. یک اعلام وصول دریافت خواهید کرد و، پس از رسیدگی، در صورت تمایل در changelog به شما اعتبار داده می‌شود.

## خارج از دامنه

- محتوای خودِ داده‌ی `.prop` (این داده‌ی عمومی گوگل است).
- دستگاه‌هایی که غایب یا قدیمی هستند، این یک issue عادی است، نه یک گزارش امنیتی.

<!-- doc-footer -->

---

> _این مستندات با Claude (Anthropic) تولید شده و توسط VictorGabriel7Dev نگهداری می‌شود. اصلاحات و بهبودها خوش‌آمد است، به [CONTRIBUTING.md](CONTRIBUTING.md) مراجعه کنید._

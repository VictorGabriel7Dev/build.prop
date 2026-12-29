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

> **Languages:** [English](../../SECURITY.md) · العربية · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# سياسة الأمان

## النطاق

**Pixel Prop Builder** أرشيف لبيانات **عامة**، أي خصائص `build.prop` التي تنشرها Google في صور factory وOTA الرسمية، بالإضافة إلى سلسلة الأدوات التي تستخرجها. لا يحتوي المستودع على أي أسرار أو بيانات اعتماد أو بيانات خاصة، وتحتوي ملفات `.prop` على خصائص أجهزة متاحة للعموم فقط.

لذلك تقتصر المشكلات ذات الصلة بالأمان على **سلسلة الأدوات** (سكربتات الاستخراج وسير العمل)، على سبيل المثال:

- تبعية أو خطوة معالجة صور قد تُشغِّل شِفرة غير موثوقة أثناء الاستخراج
- سوء إعداد لسير العمل قد يُسرِّب رمزاً (token) أو ينشر شيئاً غير مقصود
- شأن متعلق بسلسلة التوريد في `requirements.sh` أو الوحدات الفرعية (submodules)
- ملف موقَّع (`index.json` أو أحد ملفات `.prop`) لا ينجح التحقق من توقيعه مقابل المفتاح الموجود في `keyring/`

## الإبلاغ

يُرجى الإبلاغ بشكل خاص بدلاً من فتح issue عام:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

أدرِج ما وجدته، وكيفية إعادة إنتاجه، والأثر. ستتلقى إشعاراً بالاستلام، وبعد المعالجة، تنويهاً باسمك في سجل التغييرات (changelog) إن رغبت.

## خارج النطاق

- محتوى بيانات `.prop` نفسها (فهي بيانات Google عامة).
- الأجهزة المفقودة أو القديمة، فذلك issue عادي وليس تقرير أمان.

<!-- doc-footer -->

---

> _تم إنشاء هذا التوثيق باستخدام Claude (Anthropic) ويتولى صيانته VictorGabriel7Dev. التصحيحات والتحسينات مرحّب بها، راجع [CONTRIBUTING.md](CONTRIBUTING.md)._

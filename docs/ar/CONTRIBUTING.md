<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  browsable, auto-updated archive of real Pixel build.prop data
   Straight from Google's official factory and OTA images - full, all partitions, with vbmeta.digest.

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

> **Languages:** [English](../../CONTRIBUTING.md) · العربية · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# المساهمة

شكراً لاهتمامك بـ **Pixel Prop Builder**. هذا المستودع أرشيف يُحدَّث تلقائياً لبيانات `build.prop` الحقيقية لأجهزة Pixel، بالإضافة إلى سلسلة الأدوات الصغيرة التي تستخرجها. المساهمات مُرحَّب بها، من البشر ومن الوكلاء على حد سواء.

## ما هو هذا المشروع

ملفات `.prop` و`index.json` **مُولَّدة** من صور factory وOTA الرسمية من Google بواسطة السكربتات في هذا المستودع وبواسطة `.github/workflows/build.yml`. وهي ليست مكتوبة يدوياً. يُبقي خط الأنابيب المجموعة محدَّثة تلقائياً ويُنشئ release مؤرَّخاً (`build-YYYYMMDD`) لكل موجة.

## كيف تساعد

- **هل هناك جهاز مفقود أو خاطئ أو قديم؟** افتح issue تذكر فيه الاسم الرمزي للجهاز والقناة (stable/beta/canary). يتبع الأرشيف ما تنشره Google فعلياً، لذا لا يظهر جهاز إلا بعد أن تتوفر صورة له.
- **حسِّن سلسلة الأدوات.** الإصلاحات لـ `requirements.sh` أو `download_latest_ota_build.sh` أو `extract_images.sh` أو `build_props.sh` أو `collect_prop.sh` أو `pixel_fullprop.py` أو `pixel_factory.py` أو `gen_index.py` مُرحَّب بها: تغطية أفضل لمديري الحزم، ومعالجة أكثر متانة للصور، ورسائل خطأ أوضح.
- **الترجمات.** يأتي ملف README بـ 22 لغة والتوثيق في `docs/<lang>/`. حافظ على أمانة الترجمة للمصدر الإنجليزي، ولا تمسّ أهداف الروابط أو الشِفرة أو المسارات.

## القواعد

- **لا تُحرِّر ملفات `.prop` أو `index.json` يدوياً.** فهي يُعاد توليدها. وأي تعديل يدوي يُكتب فوقه في الموجة التالية. أصلح المُستخرِج بدلاً من ذلك.
- **الإنجليزية** للشِفرة والتعليقات ورسائل الـ commit.
- أبقِ الاستخراج **منخفض الذاكرة وحتمياً** (قسم واحد في كل مرة)، كما تعمل السكربتات أصلاً.
- شغِّل `./requirements.sh` ثم الاستخراج محلياً للتحقق من تغيير في سلسلة الأدوات قبل فتح PR.

## الذكاء الاصطناعي والوكلاء

المساهمون من الوكلاء مُرحَّب بهم، ويخضعون لمعيار المراجعة ذاته المطبَّق على البشر. ملف `index.json` هو عقد قابل للقراءة آلياً وكل ملف `.prop` هو ملف مفاتيح/قيم بسيط. راجع [`docs/AI-AGENTS.md`](AI-AGENTS.md) لمعرفة عقد البيانات.

## الترخيص

بمساهمتك فإنك توافق على أن مساهمتك مُرخَّصة بموجب **GNU GPL-3.0-or-later** الخاص بالمشروع.

<!-- doc-footer -->

---

> _تم إنشاء هذا التوثيق باستخدام Claude (Anthropic) ويتولى صيانته VictorGabriel7Dev. التصحيحات والتحسينات مرحّب بها، راجع [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../AI-AGENTS.md) · العربية · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# وكلاء الذكاء الاصطناعي

صُمِّمت هذه المجموعة (corpus) لتستهلكها البرامج والوكلاء، لا ليقرأها البشر فحسب. هذه الصفحة هي عقد البيانات.

## ما الذي تحصل عليه

- **`index.json`** في جذر المستودع: بيان قابل للقراءة آلياً يربط كل جهاز بقنواته، كل قناة مع آخر بناءاتها وحقول بصمة أحدثها. هذه هي نقطة الدخول، اقرأها أولاً.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: ملف `build.prop` الكامل والمدموج لجهاز واحد وبناء واحد بالتحديد. أسطر `key=value` بسيطة، سطر واحد لكل خاصية.
- **الإصدارات المؤرَّخة** الموسومة بـ `build-YYYYMMDD`: ملفات `.prop` الخاصة بتلك الموجة مُرفَقة كلٌّ على حِدة، بالإضافة إلى `index.json`. تابع الإصدارات لتُخطَر بكل موجة.

## بنية `index.json`

يربط `devices` كل اسم رمزي (codename) ببياناته الوصفية العتادية (`model` و`soc` و`first_api_level` و`vbmeta_public_key_digest`) وبخريطة `channels`. تحمل كل قناة (`release` للقناة المستقرة stable، و`beta` و`canary`) حقول أحدث بناء لها بالإضافة إلى قائمة `builds` بآخر البناءات، الأحدث أولاً:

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

أسماء الحقول ثابتة. قد تُضاف حقول جديدة مع مرور الوقت، لكن الموجودة منها لا تُعاد تسميتها. استخدم حقل `latest` (أو أي `builds[].prop`) لتحديد موقع ملف `.prop`، ولا تُعِد بناء المسار يدوياً. تُحذف الحقول التي لا قيمة لها.

البناءات الكاملة الأقدم التي ما زالت في المستودع تُدرَج بأرقام incremental في `archive` الخاص بالقناة، ويظهر هذا الحقل فقط عند وجودها. الجهاز ورقم incremental معاً يحددان بناءً واحداً في قناة واحدة، لذا لمعرفة القناة التي ينتمي إليها بناء ما، ابحث عن رقم الـ incremental الخاص به في `builds` و`archive`. لا تستنتج القناة من مُعرِّف البناء (Build ID).

## بنية `.prop`

كل ملف `.prop` هو مجموعة الخصائص **الكاملة** لذلك البناء، مدموجة عبر **كل الأقسام** (system وsystem_ext وproduct وvendor وodm وصور `_dlkm`)، بالإضافة إلى قيمة تجزئة verified boot وهي `ro.boot.vbmeta.digest`. إنه ملف خصائص بسيط: `key=value`، سطر واحد لكل خاصية، وتبدأ التعليقات بـ `#`. حلِّله كملف `build.prop` قياسي في Android.

## كيفية الاستهلاك

1. اجلب `index.json` خاماً من المستودع.
2. اختر الجهاز والقناة اللذين تحتاجهما، واقرأ حقل `latest` (أو أي `builds[].prop`) الخاص بهما.
3. اجلب ملف `.prop` ذاك خاماً من المستودع.
4. حلِّل أسطر `key=value`، وتجاهل أسطر التعليق.
5. للوثوق بما جلبته، تحقق من توقيعه المنفصل في `<path>.sig` على الفرع `main`، انظر [DATA-FORMAT](DATA-FORMAT.md).

للحصول على أحدث البيانات دائماً، اجلب `raw` من الفرع `main`. وللحصول على لقطة مثبَّتة في لحظة زمنية محددة، اجلب `raw` من وسم أحد الإصدارات: فهو يضم الأرشيف كاملاً كما كان عند تلك الموجة.

## المساهمة كوكيل

المساهمون من الوكلاء وأنظمة الأتمتة مُرحَّب بهم، ويخضعون لمعيار المراجعة ذاته المطبَّق على البشر. لا تُحرِّر ملفات `.prop` أو `index.json` يدوياً (فهي يُعاد توليدها). اقترح تغييرات على سلسلة الأدوات بدلاً من ذلك. راجع [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _تم إنشاء هذا التوثيق باستخدام Claude (Anthropic) ويتولى صيانته VictorGabriel7Dev. التصحيحات والتحسينات مرحّب بها، راجع [CONTRIBUTING.md](CONTRIBUTING.md)._

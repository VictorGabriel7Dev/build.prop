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

> **Languages:** [English](../DATA-FORMAT.md) · العربية · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# تنسيق البيانات

ماذا يعني كل جزء من المجموعة.

## ملفات `.prop`

كل ملف `<codename>/<codename>[_<channel>]_<incremental>.prop` هو `build.prop` **الكامل** لجهاز واحد وبناء واحد بالتحديد، بتنسيق خصائص Android القياسي:

- `key=value`، خاصية واحدة لكل سطر.
- الأسطر التي تبدأ بـ `#` هي تعليقات (شريط الترويسة فقط).
- الخصائص **مدموجة عبر كل الأقسام**: system وsystem_ext وproduct وvendor وodm وصور `_dlkm`. الجهاز الحقيقي يُركِّب `build.prop` من كل هذه. وتُعيد المجموعة إنتاج هذا العرض المُركَّب.
- تُضمَّن قيمة تجزئة verified boot بوصفها **`ro.boot.vbmeta.digest`** (قيمة SHA-256 بالنظام الست عشري بأحرف صغيرة لـ `vbmeta` الخاص بالجهاز)، جنباً إلى جنب مع الخصائص. كل بناء كامل يتضمنها.
- العدد عادةً نحو 300-390 خاصية لكل بناء. الملف الذي ينقصه قسم أو يحتوي على أقل من 250 خاصية هو استخراج غير مكتمل، يُحتفظ به في المستودع لكنه غير مدرج في `index.json`.

تُرمَّز القناة في اسم الملف: بلا مقطع أوسط = stable (قناة `release` في `index.json`)، و`_beta_` = beta، و`_canary_` = canary. والـ `<incremental>` هو رقم الـ incremental للبناء من Google.

## `index.json`

بيان قابل للقراءة آلياً في جذر المستودع. حقلان في المستوى الأعلى: `generated`، وهو الطابع الزمني بتوقيت UTC الذي بُني فيه البيان (`YYYY-MM-DDTHH:MM:SSZ`)، و`devices`، وهو كائن مفهرس بالاسم الرمزي (الأسماء الرمزية مرتَّبة). وكل اسم رمزي يحمل بياناتٍ وصفية للعتاد (`model` و`soc` و`first_api_level` و`vbmeta_public_key_digest`) وخريطة `channels`. كل قناة (`release` و`beta` و`canary`) تصف أحدث بناء لديها وتسرد البناءات الأخيرة:

| الحقل | المعنى |
|---|---|
| `model` | الاسم التسويقي (مثل `Pixel 8a`). على مستوى الجهاز. |
| `soc` | نظام على شريحة (System-on-chip). على مستوى الجهاز. |
| `first_api_level` | `ro.product.first_api_level` (مستوى الـ API الذي أُطلِق به الجهاز). على مستوى الجهاز. |
| `vbmeta_public_key_digest` | بصمة SHA-256 للمفتاح العام الذي يُتحقَّق به من `vbmeta` الخاص بالجهاز، وهي نفسها في كل القنوات. بدءاً من Android 16 يعرض محمِّل الإقلاع هذه البصمة باسم `ro.boot.vbmeta.public_key_digest`، لذلك ليست جزءاً من ملفات `.prop`. على مستوى الجهاز. |
| `latest` | المسار النسبي داخل المستودع لأحدث ملف `.prop` في القناة. يساوي `builds[0].prop`. |
| `build` | مُعرِّف البناء (Build ID) لأحدث بناء (مثل `BP31.250610.004`). |
| `incremental` | رقم الـ incremental لأحدث بناء. |
| `security_patch` | `ro.build.version.security_patch` لأحدث بناء. |
| `android` | إصدار Android لأحدث بناء. |
| `vbmeta_digest` | قيمة `ro.boot.vbmeta.digest` لأحدث بناء. |
| `source` | خط الأنابيب الذي أنتج المجموعة المودعة (`ci` أو `seed`). |
| `builds` | آخر بناءات القناة، الأحدث أولاً (حتى 8). كل مُدخَل: `prop` (المسار النسبي لملف `.prop` داخل المستودع)، `build`، `incremental`، `security_patch`، `android`، `vbmeta_digest`. |
| `archive` | أرقام incremental للبناءات الكاملة الأقدم في القناة التي ما زالت في المستودع، من الأحدث إلى الأقدم. يظهر فقط عند وجودها. الجهاز ورقم incremental معاً يحددان بناءً واحداً في قناة واحدة، لذا ابحث عن البناء هنا أو في `builds` بدلاً من استنتاج قناته. |

أسماء الحقول الموجودة ثابتة. قد تُضاف حقول جديدة، ولا تُعاد تسمية أي منها. يُحذف أي حقل لا قيمة له في البناء المصدر، لذا اعتبر كل حقول البناء اختيارية ما عدا `prop` و`incremental`.

## الإصدارات

كل موجة بيانات هي إصدار موسوم بـ `build-YYYYMMDD` (وتحصل الموجة الثانية في اليوم نفسه على `.2`)، مع إرفاق ملفات `.prop` الخاصة بتلك الموجة كلٌّ على حِدة بالإضافة إلى `index.json`. للحصول على لقطة مثبَّتة من الأرشيف كاملاً، استخدم وسم الإصدار. وللحصول على أحدث البيانات دائماً، استخدم `raw` من الفرع `main`.

## التوقيعات

لملف `index.json` ولكل `.prop` مدرج في قوائم `builds` فيه توقيع منفصل بجانبه في `<path>.sig`: سطر واحد، `fp-victorgabriel7dev-buildprop-v1:<base64>`، حيث يكون base64 توقيع Ed25519 على SHA-256 بصيغة hex بأحرف صغيرة لبايتات الملف. يُنشَر المفتاح العام خاماً (32 بايت) في `keyring/fp-victorgabriel7dev-buildprop-v1.pub`، لذا يمكن التحقق من الـ feed بشكل مستقل: أعد حساب SHA-256 بصيغة hex للملف، وفك ترميز base64 للـ `.sig`، وتحقق منه مقابل ذلك المفتاح بأي أداة تحقق Ed25519. المستهلك الذي يفرض التوقيعات يجلب `<path>.sig` بجانب كل ملف ويرفضه عند عدم التطابق أو عند غياب التوقيع. قد لا تملك البناءات المدرجة في `archive` فقط توقيعاً، ولا تتضمن أصول الإصدارات ملفات `.sig`. عقب كل موجة بيانات بوقت قصير تُنشر التوقيعات الجديدة على `main`: إذا كان التوقيع هناك قديماً أو مفقوداً، فأعد المحاولة لاحقاً بدلاً من قبول الملف دون تحقق. يُنشأ وسم الإصدار قبلها ولا يتغير أبداً: ملف `index.json` فيه لا ينجح التحقق منه، أما ملف `.prop` المأخوذ منه فيُتحقَّق منه مقابل ملف `.sig` الخاص به على `main`. إذا فشل هذا التحقق لأن الملف صُحِّح لاحقاً، فاستخدم النسخة الموجودة على `main`.

## مصدر الحقيقة

كل شيء مُستخرَج من صور factory وOTA الرسمية من Google ([Google Android Images](https://developers.google.com/android/images) و[صفحات Beta OTA](https://developer.android.com/about/versions/18/download-ota)). لا شيء مكتوب يدوياً. راجع [FILE-STRUCTURE](FILE-STRUCTURE.md) لمعرفة كيفية تنظيمه و[AI-AGENTS](AI-AGENTS.md) لمعرفة عقد الاستهلاك.

<!-- doc-footer -->

---

> _تم إنشاء هذا التوثيق باستخدام Claude (Anthropic) ويتولى صيانته VictorGabriel7Dev. التصحيحات والتحسينات مرحّب بها، راجع [CONTRIBUTING.md](CONTRIBUTING.md)._

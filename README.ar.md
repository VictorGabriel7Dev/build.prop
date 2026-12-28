<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  أرشيف قابل للتصفح ويُحدَّث تلقائياً لبيانات build.prop الحقيقية لأجهزة Pixel
   مأخوذة مباشرة من صور factory وOTA الرسمية من Google: كاملة، كل الأقسام، مع vbmeta.digest.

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

> **Languages:** [English](README.md) · العربية · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*أرشيف قابل للتصفح ويُحدَّث تلقائياً لبيانات `build.prop` الحقيقية لأجهزة Pixel، مأخوذة مباشرة من صور Google الرسمية*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

أرشيف مُصدَّر يضم **أحدث الإصدارات (builds) من كل قناة** (stable وbeta وcanary) لكل جهاز Pixel حديث، مُستخرَج مباشرة من صور factory وOTA الرسمية من Google. كل مُدخَل هو `build.prop` **الكامل**، مدموج عبر **كل الأقسام** (system وsystem_ext وproduct وvendor وodm وصور `_dlkm`)، ويحمل **`ro.boot.vbmeta.digest`** (قيمة تجزئة verified boot). كل شيء مُخزَّن في المستودع، ومُفهرَس في ملف `index.json` قابل للقراءة آلياً، ومنشور كأصول ضمن release. لا حاجة إلى أي أدوات.

## احصل على البيانات

ثلاث طرق، دون الحاجة إلى أي إعداد:

- **تصفَّح المستودع**: افتح [`<codename>/`](.) واختر ملفاً. التسمية بحسب القناة:
  - `<codename>_<incremental>.prop`، stable
  - `<codename>_beta_<incremental>.prop`، beta
  - `<codename>_canary_<incremental>.prop`، canary
- **`index.json`**: بيان قابل للقراءة آلياً يربط كل جهاز → قناة → أحدث build، مع `model` و`soc` و`first_api_level` و`vbmeta_public_key_digest` و`security_patch` و`android` و`build` و`incremental` و`vbmeta_digest`. مثالي للأتمتة والأدوات.
- **Releases**: يُرفَق كل `.prop` على حِدة (بالإضافة إلى `index.json`) بأحدث [release](https://github.com/VictorGabriel7Dev/build.prop/releases) (الموسوم بـ `build-YYYYMMDD`).

**تحقَّق**: ملف `index.json` وكل `.prop` يدرجه يأتي مع توقيع Ed25519 منفصل (`<path>.sig`)، يمكن التحقق منه مقابل المفتاح العام في `keyring/`، فتتحقق البيانات من نفسها.

كل ملف `.prop` هو المجموعة الكاملة والمنظَّمة من الخصائص لذلك الجهاز وذلك الإصدار بالتحديد، كل الأقسام، بالإضافة إلى `ro.boot.vbmeta.digest`.

## ما الذي يحتويه

- **كل جهاز Pixel حديث** (Pixel 6 وما بعده).
- **ثلاث قنوات لكل جهاز**، stable وbeta وcanary، أحدث إصدار من كل منها (رهناً بما تنشره Google فعلياً. بعض الأجهزة الجديدة تماماً لا تزال تحتوي على إصدار أو اثنين فقط على canary).
- **`build.prop` الكامل** لكل build (نحو 300-390 خاصية)، مدموج من كل الأقسام.
- **`vbmeta.digest`** (قيمة تجزئة verified boot) مُخزَّن جنباً إلى جنب مع الخصائص.

## ابنِ نسخة بنفسك

لاستخراج ملف `.prop` واحد محلياً بدلاً من تنزيله، تحتاج إلى بيئة شبيهة بـ Unix (Linux أو macOS مع Bash) بالإضافة إلى `p7zip-full` و`e2fsprogs` و`erofs-utils` و`lz4` و`cpio` و`dos2unix` و`aria2` و`curl` و`xxd` و`jq`، وPython ≥3.8 مع `payload_dumper`. يقوم `requirements.sh` بتثبيت التبعيات عبر معظم مديري الحزم (apt وpacman وdnf وyum وzypper وapk وxbps وbrew وTermux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

الأجهزة المدعومة هي صور factory وOTA الموجودة على [Google Android Images](https://developers.google.com/android/images) و[صفحات Beta OTA](https://developer.android.com/about/versions/17/download-ota). يقرأ الاستخراج كل قسم payload واحداً تلو الآخر (ذاكرة منخفضة) ويتعامل مع صور EROFS وext4 وsparse وboot/init_boot.

## الأتمتة

يبقى الأرشيف محدَّثاً تلقائياً: ما إن تنشر Google إصدارات جديدة حتى تُستخرَج (كاملة، كل الأقسام، مع `vbmeta.digest`)، وتُودَع ملفات `.prop` الجديدة ضمن `<codename>/`، ويُحدَّث `index.json`، ويُنشأ release مؤرَّخ (`build-YYYYMMDD`) كي يُخطَر المتابعون بكل موجة.

خط المعالجة هو `.github/workflows/build.yml`. ويمكن أيضاً تشغيله عند الطلب (`workflow_dispatch`) لأجهزة وقنوات محددة.

## وكلاء الذكاء الاصطناعي

صُمِّمت هذه المجموعة (corpus) لتستهلكها البرامج والوكلاء، لا ليقرأها البشر فحسب. ملف `index.json` هو عقد قابل للقراءة آلياً (الجهاز، القناة، أحدث build، مع حقول البصمة الرئيسية)، وكل ملف `.prop` هو ملف مفاتيح/قيم بسيط، وتُرفِق الإصدارات المؤرَّخة كل ملف `.prop` على حِدة. المساهمون من الوكلاء وأنظمة الأتمتة مُرحَّب بهم، ويخضعون لمعيار المراجعة ذاته المطبَّق على البشر. راجع [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) لمعرفة عقد البيانات وكيفية استهلاكه.

## التوثيق

يوجد التوثيق الكامل في [الويكي](../../wiki)، صفحة واحدة لكل لغة. يغطي تنسيق البيانات وبنية ملفات المجموعة وعقد الوكلاء.

- [وكلاء الذكاء الاصطناعي](docs/AI-AGENTS.md): عقد البيانات للبرامج والوكلاء.
- [تنسيق البيانات](docs/DATA-FORMAT.md): معنى كل حقل في `.prop` و`index.json`.
- [بنية الملفات](docs/FILE-STRUCTURE.md): كيفية تنظيم المجموعة والمستودع.

## شكر وتقدير

هذا المشروع هو نسخة متفرعة من **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** من إعداد **[@T3SL4](https://github.com/0x11DFE)**، الذي كان رائداً في خط أنابيب الاستخراج من OTA إلى prop. كل الفضل في العمل الأصلي يعود إلى مؤلفه.

## انظر أيضاً

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: استخدم Telegram كمخزن كائنات من خلال أداة Go CLI صغيرة.

## جهات الاتصال

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## العلامات التجارية

Android وPixel وGoogle علامات تجارية لشركة Google LLC. هذا المشروع أرشيف مستقل لبيانات متاحة للعموم، وهو غير تابع لـ Google ولا مُعتمَد منها ولا مموَّل منها.

## الترخيص

**GNU GPL-3.0-or-later**، راجع [LICENSE](LICENSE). كوبي‌لفت: على كل من يوزّع نسخة معدَّلة أن يُتيح شفرتها المصدرية وفق الشروط ذاتها.

## الوسوم

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

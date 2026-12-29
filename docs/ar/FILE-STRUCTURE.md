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

> **Languages:** [English](../FILE-STRUCTURE.md) · العربية · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# بنية الملفات

كيفية تنظيم المجموعة والمستودع.

## المستوى الأعلى

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build in the builds lists of index.json)
│   └── vbmeta_public_key.sha256
├── index.json                  # machine-readable manifest (device -> channel -> latest + recent builds), signed by index.json.sig
├── keyring/                    # raw ed25519 public key for the detached .prop / index.json signatures
├── README.md + README.<lang>.md # 22 languages
├── docs/                       # documentation, mirrored to the Wiki
│   ├── AI-AGENTS.md  DATA-FORMAT.md  FILE-STRUCTURE.md
│   └── <lang>/                 # translations, one directory per language
├── CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  CHANGELOG.md  LICENSE
├── requirements.sh             # install extraction dependencies (apt/pacman/dnf/...)
├── download_latest_ota_build.sh
├── extract_images.sh
├── build_props.sh  collect_prop.sh  util_functions.sh
├── pixel_fullprop.py  pixel_factory.py  gen_index.py  lpunpack.py
├── avbtool  payload_dumper/  VENDORED.md
└── .github/
    ├── workflows/              # build.yml (extract+release), ci.yml, wiki-sync.yml
    └── scripts/                # gen-doc-nav.py, gen_wiki.sh, i18n-accents.sh, wiki.conf
```

## أدلة البيانات

لكل جهاز دليل واحد مُسمّى باسمه الرمزي (مثل `akita/` و`husky/`). وبداخله ملفات `.prop` لكل قناة، من البناءات الأخيرة والأقدم:

- `<codename>_<incremental>.prop`، stable
- `<codename>_beta_<incremental>.prop`، beta
- `<codename>_canary_<incremental>.prop`، canary

يُحتفظ بالبناءات الأخيرة لكل قناة (الأرشيف يتراكم). راجع [DATA-FORMAT](DATA-FORMAT.md) لمعرفة ما يحتويه ملف `.prop`.

## سلسلة الأدوات

ينزِّل `pixel_fullprop.py` صور Google الرسمية ويستخرج ملفات `.prop` كاملة، بناءً واحداً في كل مرة، ويتعامل مع صور EROFS وext4 وsparse و`super.img`. يثبِّت `requirements.sh` تبعياته. ويُعيد `gen_index.py` بناء `index.json`. يعمل خط الأنابيب تلقائياً في `.github/workflows/build.yml`. أما سكربتات shell الأخرى فهي المسار اليدوي الأصلي: يجلب `download_latest_ota_build.sh` صورة إلى `dl/`، ويحوِّلها `extract_images.sh` إلى ملف `.prop`، دون `ro.boot.vbmeta.digest`.

## التوثيق

`docs/` هو مصدر الحقيقة للويكي: تقع الصفحات الإنجليزية في `docs/*.md`، وترجماتها في `docs/<lang>/`، وتُولَّد ترويسة التنقل بالإضافة إلى تذييل العزو بواسطة `.github/scripts/gen-doc-nav.py`. يُنتَج الويكي من `docs/` بواسطة `.github/scripts/gen_wiki.sh`، ويُبقى متزامناً بواسطة `.github/workflows/wiki-sync.yml`.

<!-- doc-footer -->

---

> _تم إنشاء هذا التوثيق باستخدام Claude (Anthropic) ويتولى صيانته VictorGabriel7Dev. التصحيحات والتحسينات مرحّب بها، راجع [CONTRIBUTING.md](CONTRIBUTING.md)._

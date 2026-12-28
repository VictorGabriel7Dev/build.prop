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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · فارسی · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# ساختار فایل

نحوه‌ی چیدمان مجموعه و مخزن.

## سطح بالا

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build index.json lists)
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

## دایرکتوری‌های داده

هر دستگاه یک دایرکتوری دارد که با نام‌رمز آن نام‌گذاری شده است (مثلاً `akita/`، `husky/`). درون آن، فایل‌های `.prop` برای آخرین build‌های هر کانال قرار دارند:

- `<codename>_<incremental>.prop`، stable
- `<codename>_beta_<incremental>.prop`، beta
- `<codename>_canary_<incremental>.prop`، canary

build‌های اخیر هر کانال نگه‌داری می‌شوند (آرشیو انباشته می‌شود). برای اینکه یک `.prop` شامل چه چیزی است [DATA-FORMAT](DATA-FORMAT.md) را ببینید.

## زنجیره‌ی ابزار

اسکریپت‌ها یک `.prop` را از ایمیج‌های رسمی گوگل استخراج می‌کنند، هر بار یک پارتیشن payload (مصرف حافظه‌ی کم)، و ایمیج‌های EROFS، ext4، sparse و boot/init_boot را مدیریت می‌کنند. `requirements.sh` وابستگی‌ها را نصب می‌کند. `download_latest_ota_build.sh` یک ایمیج را دریافت می‌کند. `extract_images.sh` فایل `.prop` را تولید می‌کند. `gen_index.py` فایل `index.json` را بازسازی می‌کند. این خط‌لوله به‌صورت خودکار در `.github/workflows/build.yml` اجرا می‌شود.

## مستندات

`docs/` منبع حقیقت برای ویکی است: صفحات انگلیسی در `docs/*.md` قرار دارند، ترجمه‌های آن‌ها در `docs/<lang>/`، و سرآیند ناوبری به‌همراه پاورقی انتساب توسط `.github/scripts/gen-doc-nav.py` تولید می‌شوند. ویکی از `docs/` توسط `.github/scripts/gen_wiki.sh` تولید و توسط `.github/workflows/wiki-sync.yml` هم‌گام نگه داشته می‌شود.

<!-- doc-footer -->

---

> _این مستندات با Claude (Anthropic) تولید شده و توسط VictorGabriel7Dev نگهداری می‌شود. اصلاحات و بهبودها خوش‌آمد است، به [CONTRIBUTING.md](CONTRIBUTING.md) مراجعه کنید._

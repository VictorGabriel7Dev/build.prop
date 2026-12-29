<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  آرشیو قابل مرور و به‌روزرسانی‌شونده‌ی خودکار از داده‌های واقعی build.prop دستگاه‌های Pixel
   مستقیماً از ایمیج‌های رسمی factory و OTA گوگل: کامل، همه‌ی پارتیشن‌ها، با vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · فارسی · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*یک آرشیو قابل مرور و به‌روزرسانی‌شونده‌ی خودکار از داده‌های واقعی `build.prop` دستگاه‌های Pixel، مستقیماً از ایمیج‌های رسمی گوگل*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

یک آرشیو نسخه‌بندی‌شده از **build‌های اخیر هر کانال** (stable، beta و canary) برای هر Pixel اخیر، که مستقیماً از ایمیج‌های رسمی factory و OTA گوگل استخراج شده است. هر مدخل، `build.prop` **کامل** است که از **همه‌ی پارتیشن‌ها** (system، system_ext، product، vendor، odm و ایمیج‌های `_dlkm`) ادغام شده و **`ro.boot.vbmeta.digest`** (هش verified boot) را به همراه دارد. همه‌چیز در مخزن ذخیره می‌شود، در یک `index.json` قابل‌خواندن توسط ماشین نمایه می‌گردد و به‌عنوان دارایی‌های release منتشر می‌شود. به هیچ ابزاری نیاز نیست.

## دریافت داده‌ها

سه راه، بدون نیاز به هیچ راه‌اندازی:

- **مرور مخزن**: [`<codename>/`](.) را باز کنید و یک فایل انتخاب کنید. نام‌گذاری بر اساس کانال:
  - `<codename>_<incremental>.prop`، stable
  - `<codename>_beta_<incremental>.prop`، beta
  - `<codename>_canary_<incremental>.prop`، canary
- **`index.json`**: یک مانیفست قابل‌خواندن توسط ماشین که هر دستگاه و کانال را به آخرین build آن نگاشت می‌کند و شامل `model`، `soc`، `first_api_level`، `vbmeta_public_key_digest`، `security_patch`، `android`، `build`، `incremental` و `vbmeta_digest` است. برای اتوماسیون و ابزارسازی ایده‌آل است.
- **Releases**: هر موج داده یک [release](https://github.com/VictorGabriel7Dev/build.prop/releases) با تگ `build-YYYYMMDD` است که فایل‌های `.prop` همان موج به‌صورت جداگانه، به‌همراه `index.json`، به آن پیوست می‌شوند.

**راستی‌آزمایی**: در مخزن، `index.json` و هر `.prop` فهرست‌شده در `builds` آن یک امضای جدای Ed25519 (`<path>.sig`) دارد که می‌توان آن را در برابر کلید عمومی موجود در `keyring/` بررسی کرد، بنابراین می‌توان داده‌ها را به‌طور مستقل راستی‌آزمایی کرد.

هر `.prop` مجموعه‌ی کامل و سازمان‌یافته‌ی ویژگی‌ها برای همان دستگاه و build دقیق است، همه‌ی پارتیشن‌ها، به‌علاوه‌ی `ro.boot.vbmeta.digest`.

## محتویات آن

- **هر دستگاه Pixel اخیر** (Pixel 6 و جدیدتر).
- **سه کانال برای هر دستگاه**، stable، beta و canary، آخرین build‌های هر کدام، بسته به آنچه گوگل واقعاً منتشر می‌کند. برخی دستگاه‌های کاملاً جدید هنوز فقط یکی دو build روی canary دارند.
- **`build.prop` کامل** برای هر build (حدود ۳۰۰-۳۹۰ ویژگی)، ادغام‌شده از همه‌ی پارتیشن‌ها.
- **`vbmeta.digest`** (هش verified boot) در کنار ویژگی‌ها ذخیره می‌شود.

## خودتان بسازید

برای استخراج یک `.prop` به‌صورت محلی به‌جای دانلود آن، به لینوکس با Bash و Python 3.9 یا جدیدتر نیاز دارید. `requirements.sh` بقیه‌ی موارد (7-Zip، `erofs-utils`، `simg2img`، `payload_dumper` و چند ابزار رایج) را با مدیر بسته‌ی توزیع شما نصب می‌کند.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` یک یا چند نام‌رمز جداشده با کاما می‌گیرد، `--tracks` هر یک از `stable`، `beta` و `canary` را می‌پذیرد و `--per-track` تعداد build‌های اخیر از هر کدام را تعیین می‌کند. دستگاه‌های پشتیبانی‌شده آن‌هایی هستند که ایمیج factory یا OTA در [Google Android Images](https://developers.google.com/android/images) و [صفحات Beta OTA](https://developer.android.com/about/versions/18/download-ota) دارند. هر build یک دانلود چند گیگابایتی است. ایمیج‌های EROFS، ext4، sparse و `super.img` مدیریت می‌شوند.

## اتوماسیون

آرشیو به‌صورت خودکار به‌روز می‌ماند. به‌محض اینکه گوگل build‌های جدید را منتشر کند، آن‌ها استخراج می‌شوند (کامل، همه‌ی پارتیشن‌ها، با `vbmeta.digest`)، فایل‌های `.prop` جدید زیر `<codename>/` کامیت می‌شوند، `index.json` تازه‌سازی می‌شود و یک release تاریخ‌دار (`build-YYYYMMDD`) ساخته می‌شود تا دنبال‌کنندگان از هر موج مطلع شوند.

خط‌لوله همان `.github/workflows/build.yml` است. می‌توان آن را به‌صورت درخواستی (`workflow_dispatch`) نیز برای دستگاه‌ها و کانال‌های دلخواه اجرا کرد.

## عامل‌های هوش مصنوعی

این مجموعه برای مصرف توسط برنامه‌ها و عامل‌ها ساخته شده است، نه فقط برای خواندن توسط انسان‌ها. `index.json` یک قرارداد قابل‌خواندن توسط ماشین است (دستگاه، کانال، آخرین build، به‌همراه فیلدهای کلیدی اثرانگشت)، هر `.prop` یک فایل ساده‌ی کلید/مقدار است و هر release تاریخ‌دار فایل‌های `.prop` موج خود را به‌صورت جداگانه پیوست می‌کند. مشارکت‌کنندگان عامل و اتوماسیون پذیرفته می‌شوند و با همان معیار بازبینیِ انسان‌ها سنجیده می‌شوند. برای قرارداد داده و نحوه‌ی مصرف آن [`docs/AI-AGENTS.md`](docs/fa/AI-AGENTS.md) را ببینید.

## مستندات

مستندات کامل در [ویکی](../../wiki) قرار دارد، یک صفحه برای هر زبان. این مستندات قالب داده، ساختار فایل‌های مجموعه و قرارداد عامل را پوشش می‌دهد.

- [عامل‌های هوش مصنوعی](docs/fa/AI-AGENTS.md): قرارداد داده برای برنامه‌ها و عامل‌ها.
- [قالب داده](docs/fa/DATA-FORMAT.md): معنای هر فیلد `.prop` و `index.json`.
- [ساختار فایل](docs/fa/FILE-STRUCTURE.md): نحوه‌ی چیدمان مجموعه و مخزن.

## قدردانی‌ها

این پروژه یک فورک از **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** ساخته‌ی **[@T3SL4](https://github.com/0x11DFE)** است، که خط‌لوله‌ی استخراج OTA-به-prop را پایه‌گذاری کرد. تمام اعتبار کار اصلی به نویسنده‌ی آن تعلق دارد.

## همچنین ببینید

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: از Telegram به‌عنوان یک انباره اشیا از طریق یک Go CLI کوچک استفاده کنید.

## راه‌های ارتباطی

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## علائم تجاری

Android، Pixel و Google علائم تجاری Google LLC هستند. این پروژه یک آرشیو مستقل از داده‌های در دسترس عموم است و هیچ وابستگی، تأیید یا حمایتی از سوی گوگل ندارد.

## مجوز

**GNU GPL-3.0-or-later**، به [LICENSE](LICENSE) مراجعه کنید. کپی‌لفت: هر کسی که نسخه‌ای تغییریافته را توزیع می‌کند باید سورس آن را تحت همان شرایط ارائه دهد.

## برچسب‌ها

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

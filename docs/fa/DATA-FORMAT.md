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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · فارسی · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# قالب داده

معنای هر بخش از مجموعه.

## فایل‌های `.prop`

هر `<codename>/<codename>[_<channel>]_<incremental>.prop` همان `build.prop` **کامل** برای یک دستگاه و build دقیق است، در قالب استاندارد properties اندروید:

- `key=value`، یک ویژگی در هر خط.
- خطوطی که با `#` شروع می‌شوند کامنت هستند (فقط بنر سرآیند).
- ویژگی‌ها از **همه‌ی پارتیشن‌ها** ادغام می‌شوند: system، system_ext، product، vendor، odm و ایمیج‌های `_dlkm`. یک دستگاه واقعی `build.prop` را از همه‌ی این‌ها می‌سازد. این مجموعه همان نمای ترکیب‌شده را بازتولید می‌کند.
- هش verified-boot به‌صورت **`ro.boot.vbmeta.digest`** گنجانده شده است (SHA-256 از `vbmeta` دستگاه به‌صورت hex با حروف کوچک)، در کنار ویژگی‌ها. هر build کامل آن را دارد.
- تعداد معمولاً حدود ۳۰۰-۳۹۰ ویژگی برای هر build است. فایلی که یک پارتیشن را کم داشته باشد یا کمتر از ۲۵۰ ویژگی داشته باشد، استخراجی ناقص است که در مخزن نگه داشته می‌شود اما در `index.json` فهرست نمی‌شود.

کانال در نام فایل کدگذاری شده است: بدون میان‌وند = stable (کانال `release` در `index.json`)، `_beta_` = beta، `_canary_` = canary. مقدار `<incremental>` شماره‌ی incremental build گوگل است.

## `index.json`

یک مانیفست قابل‌خواندن توسط ماشین در ریشه‌ی مخزن. دو فیلد در سطح بالا: `generated`، مُهر زمانی UTC که مانیفست در آن ساخته شده است (`YYYY-MM-DDTHH:MM:SSZ`)، و `devices`، یک شیء که کلید آن نام‌رمز است (نام‌رمزها مرتب‌شده). هر نام‌رمز فراداده‌ی سخت‌افزاری (`model` و `soc` و `first_api_level` و `vbmeta_public_key_digest`) و یک نگاشت `channels` دارد. هر کانال (`release` و `beta` و `canary`) جدیدترین build خود را توصیف می‌کند و build‌های اخیر را فهرست می‌کند:

| فیلد | معنا |
|---|---|
| `model` | نام تجاری (مثلاً `Pixel 8a`). در سطح دستگاه. |
| `soc` | سیستم-روی-تراشه. در سطح دستگاه. |
| `first_api_level` | `ro.product.first_api_level` (APIای که دستگاه با آن عرضه شد). در سطح دستگاه. |
| `vbmeta_public_key_digest` | مقدار SHA-256 کلید عمومی‌ای که `vbmeta` دستگاه با آن راستی‌آزمایی می‌شود و در همه‌ی کانال‌ها یکسان است. از Android 16 به بعد، بوت‌لودر این مقدار SHA-256 را با نام `ro.boot.vbmeta.public_key_digest` در دسترس می‌گذارد، بنابراین بخشی از فایل‌های `.prop` نیست. در سطح دستگاه. |
| `latest` | مسیر نسبی به مخزن تا جدیدترین `.prop` کانال. برابر با `builds[0].prop`. |
| `build` | شناسه‌ی build (Build ID) در جدیدترین build (مثلاً `BP31.250610.004`). |
| `incremental` | شماره‌ی incremental جدیدترین build. |
| `security_patch` | `ro.build.version.security_patch` جدیدترین build. |
| `android` | نسخه‌ی اندروید جدیدترین build. |
| `vbmeta_digest` | مقدار `ro.boot.vbmeta.digest` جدیدترین build. |
| `source` | خط‌لوله‌ای که مجموعه‌ی کامیت‌شده را تولید کرد (`ci` یا `seed`). |
| `builds` | build‌های اخیر کانال، جدیدترین اول (تا ۸). هر مدخل: `prop` (مسیر نسبی به مخزن تا `.prop`)، `build`، `incremental`، `security_patch`، `android`، `vbmeta_digest`. |
| `archive` | شماره‌های incremental مربوط به build‌های کامل قدیمی‌تر کانال که هنوز در مخزن هستند، از جدید به قدیم. فقط در صورت وجود درج می‌شود. دستگاه به‌همراه incremental یک build را در یک کانال مشخص می‌کند، پس به‌جای حدس زدن کانال، build را اینجا یا در `builds` پیدا کنید. |

نام فیلدهای موجود پایدار است. ممکن است فیلدهای جدیدی اضافه شوند، اما هیچ‌کدام تغییر نام نمی‌دهند. فیلدی که در build مبدأ مقداری نداشته باشد حذف می‌شود، بنابراین همه‌ی فیلدهای یک build به‌جز `prop` و `incremental` را اختیاری در نظر بگیرید.

## Release‌ها

هر موج داده یک release با تگ `build-YYYYMMDD` است (موج دوم در همان روز `.2` می‌گیرد)، که فایل‌های `.prop` همان موج به‌صورت جداگانه به‌همراه `index.json` به آن پیوست می‌شوند. برای یک عکس‌لحظه‌ای ثابت از کل آرشیو، از تگ release استفاده کنید. برای دسترسی همیشگی به آخرین داده‌ها، از `raw` شاخه‌ی `main` استفاده کنید.

## امضاها

`index.json` و هر `.prop` فهرست‌شده در `builds` آن کنار خود یک امضای جدا در `<path>.sig` دارد: یک خط، `fp-victorgabriel7dev-buildprop-v1:<base64>`، که در آن base64 یک امضای Ed25519 روی SHA-256 به‌صورت hex با حروف کوچک از بایت‌های فایل است. کلید عمومی به‌صورت خام (۳۲ بایت) در `keyring/fp-victorgabriel7dev-buildprop-v1.pub` منتشر می‌شود، بنابراین می‌توان feed را به‌طور مستقل راستی‌آزمایی کرد: SHA-256 فایل را به‌صورت hex دوباره محاسبه کنید، `.sig` را از base64 رمزگشایی کنید و آن را با هر تأییدکننده‌ی Ed25519 در برابر آن کلید بررسی کنید. مصرف‌کننده‌ای که امضاها را الزامی می‌کند `<path>.sig` را کنار هر فایل دریافت می‌کند و در صورت عدم تطابق یا نبودِ امضا آن را رد می‌کند. build‌هایی که فقط در `archive` فهرست شده‌اند ممکن است امضا نداشته باشند و دارایی‌های release نیز بدون فایل‌های `.sig` منتشر می‌شوند. پس از هر موج داده، امضاهای جدید کمی بعد در `main` منتشر می‌شوند: اگر امضا در آنجا قدیمی بود یا وجود نداشت، به‌جای پذیرفتن فایل بدون تأیید، بعداً دوباره تلاش کنید. تگ release پیش از آن‌ها ساخته می‌شود و هرگز تغییر نمی‌کند: `index.json` موجود در آن راستی‌آزمایی نمی‌شود و `.prop` گرفته‌شده از آن با `.sig` خودش در `main` بررسی می‌شود. اگر این بررسی به این دلیل ناموفق بود که فایل بعداً اصلاح شده است، از نسخه‌ی موجود در `main` استفاده کنید.

## منبع حقیقت

همه‌چیز از ایمیج‌های رسمی factory و OTA گوگل استخراج می‌شود ([Google Android Images](https://developers.google.com/android/images)، [صفحات Beta OTA](https://developer.android.com/about/versions/18/download-ota)). هیچ‌چیز به‌صورت دستی نوشته نمی‌شود. برای نحوه‌ی چیدمان [FILE-STRUCTURE](FILE-STRUCTURE.md) و برای قرارداد مصرف [AI-AGENTS](AI-AGENTS.md) را ببینید.

<!-- doc-footer -->

---

> _این مستندات با Claude (Anthropic) تولید شده و توسط VictorGabriel7Dev نگهداری می‌شود. اصلاحات و بهبودها خوش‌آمد است، به [CONTRIBUTING.md](CONTRIBUTING.md) مراجعه کنید._

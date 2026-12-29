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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · فارسی · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# عامل‌های هوش مصنوعی

این مجموعه برای مصرف توسط برنامه‌ها و عامل‌ها ساخته شده است، نه فقط برای خواندن توسط انسان‌ها. این صفحه قرارداد داده است.

## آنچه دریافت می‌کنید

- **`index.json`** در ریشه‌ی مخزن: یک مانیفست قابل‌خواندن توسط ماشین که هر دستگاه را به کانال‌هایش نگاشت می‌کند، هر کانال به‌همراه build‌های اخیرش و فیلدهای اثرانگشت جدیدترین آن‌ها. این نقطه‌ی ورود است، ابتدا آن را بخوانید.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: `build.prop` کامل و ادغام‌شده برای یک دستگاه و build دقیق. خطوط ساده‌ی `key=value`، یکی برای هر ویژگی.
- **release‌های تاریخ‌دار** با تگ `build-YYYYMMDD`: فایل‌های `.prop` همان موج به‌صورت جداگانه پیوست می‌شوند، به‌همراه `index.json`. برای مطلع‌شدن از هر موج، release‌ها را دنبال کنید.

## ساختار `index.json`

`devices` هر نام‌رمز (codename) را به فراداده‌ی سخت‌افزاری‌اش (`model` و `soc` و `first_api_level` و `vbmeta_public_key_digest`) و یک نگاشت `channels` مرتبط می‌کند. هر کانال (`release` برای stable، `beta` و `canary`) فیلدهای جدیدترین build خود را به‌همراه یک فهرست `builds` از build‌های اخیر، جدیدترین ابتدا، در بر دارد:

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

نام فیلدها پایدار است. ممکن است با گذشت زمان فیلدهای جدیدی اضافه شوند اما فیلدهای موجود تغییر نام نمی‌دهند. برای یافتن یک `.prop` از فیلد `latest` (یا هر `builds[].prop`) استفاده کنید، مسیر را به‌صورت دستی بازسازی نکنید. فیلدهای بدون مقدار حذف می‌شوند.

build‌های کامل قدیمی‌تری که هنوز در مخزن هستند با شماره‌ی incremental در `archive` کانال فهرست می‌شوند و این فیلد فقط در صورت وجود آن‌ها درج می‌شود. دستگاه به‌همراه incremental یک build را در یک کانال مشخص می‌کند، پس برای اینکه بدانید یک build به کدام کانال تعلق دارد، incremental آن را در `builds` و `archive` جست‌وجو کنید. کانال را از روی شناسه‌ی build حدس نزنید.

## ساختار `.prop`

هر `.prop` مجموعه‌ی **کامل** ویژگی‌ها برای آن build است که از **همه‌ی پارتیشن‌ها** (system، system_ext، product، vendor، odm و ایمیج‌های `_dlkm`) ادغام شده است، به‌علاوه‌ی هش verified-boot یعنی `ro.boot.vbmeta.digest`. این یک فایل ساده‌ی properties است: `key=value`، یکی در هر خط، کامنت‌ها با `#` شروع می‌شوند. آن را مانند یک `build.prop` استاندارد اندروید تجزیه کنید.

## نحوه‌ی مصرف

1. `index.json` را به‌صورت خام از مخزن دریافت کنید.
2. دستگاه و کانال موردنیازتان را انتخاب کنید، فیلد `latest` (یا هر `builds[].prop`) آن را بخوانید.
3. آن `.prop` را به‌صورت خام از مخزن دریافت کنید.
4. خطوط `key=value` را تجزیه کنید، خطوط کامنت را نادیده بگیرید.
5. برای اطمینان از آنچه دریافت کرده‌اید، امضای جدای آن را در `<path>.sig` در شاخه‌ی `main` راستی‌آزمایی کنید، [DATA-FORMAT](DATA-FORMAT.md) را ببینید.

برای دسترسی همیشگی به آخرین داده‌ها، `raw` را از شاخه‌ی `main` دریافت کنید. برای یک عکس‌لحظه‌ای ثابت و مربوط به یک نقطه‌ی زمانی، `raw` را از تگ یک release دریافت کنید: این تگ کل آرشیو را تا آن موج در بر دارد.

## مشارکت به‌عنوان یک عامل

مشارکت‌کنندگان عامل و اتوماسیون پذیرفته می‌شوند و با همان معیار بازبینیِ انسان‌ها سنجیده می‌شوند. `.prop` یا `index.json` را به‌صورت دستی ویرایش نکنید (آن‌ها بازتولید می‌شوند). در عوض تغییرات زنجیره‌ی ابزار را پیشنهاد دهید. [CONTRIBUTING](CONTRIBUTING.md) را ببینید.

<!-- doc-footer -->

---

> _این مستندات با Claude (Anthropic) تولید شده و توسط VictorGabriel7Dev نگهداری می‌شود. اصلاحات و بهبودها خوش‌آمد است، به [CONTRIBUTING.md](CONTRIBUTING.md) مراجعه کنید._

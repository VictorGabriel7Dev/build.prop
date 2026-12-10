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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · فارسی · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# مشارکت

از علاقه‌ی شما به **Pixel Prop Builder** سپاسگزاریم. این مخزن یک آرشیو به‌روزرسانی‌شونده‌ی خودکار از داده‌های واقعی `build.prop` دستگاه‌های Pixel به‌همراه زنجیره‌ی ابزار کوچکی است که آن را استخراج می‌کند. مشارکت‌ها پذیرفته می‌شوند، چه از سوی افراد و چه از سوی عامل‌ها.

## این پروژه چیست

فایل‌های `.prop` و `index.json` از ایمیج‌های رسمی factory و OTA گوگل توسط اسکریپت‌های این مخزن و توسط `.github/workflows/build.yml` **تولید** می‌شوند. آن‌ها به‌صورت دستی نوشته نمی‌شوند. این خط‌لوله مجموعه را به‌صورت خودکار به‌روز نگه می‌دارد و برای هر موج یک release تاریخ‌دار (`build-YYYYMMDD`) می‌سازد.

## چگونه کمک کنید

- **دستگاهی غایب، نادرست یا کهنه است؟** یک issue با نام‌رمز دستگاه و کانال (stable/beta/canary) باز کنید. آرشیو از آنچه گوگل واقعاً منتشر می‌کند پیروی می‌کند، بنابراین یک دستگاه فقط زمانی ظاهر می‌شود که یک ایمیج در دسترس باشد.
- **زنجیره‌ی ابزار را بهبود دهید.** رفع‌ها برای `requirements.sh`، `download_latest_ota_build.sh`، `extract_images.sh`، `build_props.sh`، `collect_prop.sh`، `pixel_fullprop.py`، `pixel_factory.py` یا `gen_index.py` پذیرفته می‌شوند: پوشش بهتر مدیران بسته، مدیریت مقاوم‌تر ایمیج، خطاهای روشن‌تر.
- **ترجمه‌ها.** README در ۲۲ زبان و مستندات در `docs/<lang>/` عرضه می‌شوند. یک ترجمه را وفادار به منبع انگلیسی نگه دارید و مقصد لینک‌ها، کد یا مسیرها را دست نزنید.

## قواعد

- **فایل‌های `.prop` یا `index.json` را به‌صورت دستی ویرایش نکنید.** آن‌ها بازتولید می‌شوند. یک ویرایش دستی در موج بعدی بازنویسی می‌شود. در عوض استخراج‌کننده را اصلاح کنید.
- **انگلیسی** برای کد، کامنت‌ها و پیام‌های کامیت.
- استخراج را **کم‌حافظه و قطعی** نگه دارید (هر بار یک پارتیشن)، همان‌طور که اسکریپت‌ها هم‌اکنون کار می‌کنند.
- پیش از باز کردن یک PR، برای تأیید یک تغییر در زنجیره‌ی ابزار، `./requirements.sh` و سپس استخراج را به‌صورت محلی اجرا کنید.

## هوش مصنوعی و عامل‌ها

مشارکت‌کنندگان عامل پذیرفته می‌شوند و به همان معیار بازبینیِ انسان‌ها پایبندند. `index.json` یک قرارداد قابل‌خواندن توسط ماشین است و هر `.prop` یک فایل ساده‌ی کلید/مقدار است. برای قرارداد داده [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) را ببینید.

## مجوز

با مشارکت، شما می‌پذیرید که مشارکت‌تان تحت **GNU GPL-3.0-or-later** پروژه مجوز داده می‌شود.

<!-- doc-footer -->

---

> _این مستندات با Claude (Anthropic) تولید شده و توسط VictorGabriel7Dev نگهداری می‌شود. اصلاحات و بهبودها خوش‌آمد است؛ به [CONTRIBUTING.md](CONTRIBUTING.md) مراجعه کنید._

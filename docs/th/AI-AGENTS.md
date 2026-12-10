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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · ไทย · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# เอเจนต์ AI

คอร์ปัสนี้ถูกสร้างขึ้นเพื่อให้โปรแกรมและเอเจนต์นำไปใช้ ไม่ใช่เพียงให้คนอ่านเท่านั้น หน้านี้คือสัญญาข้อมูล

## สิ่งที่คุณจะได้รับ

- **`index.json`** ที่รากของที่เก็บโค้ด: ไฟล์ manifest ที่เครื่องอ่านได้ ซึ่งจับคู่อุปกรณ์ทุกเครื่องเข้ากับ channel ต่าง ๆ และ build ล่าสุดของแต่ละอัน พร้อมฟิลด์ลายนิ้วมือสำคัญ ๆ นี่คือจุดเริ่มต้น อ่านมันก่อน
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: `build.prop` ฉบับเต็มที่รวมแล้วสำหรับอุปกรณ์และ build หนึ่งเครื่องโดยเฉพาะ เป็นบรรทัด `key=value` ธรรมดา หนึ่งบรรทัดต่อหนึ่งคุณสมบัติ
- **Release ที่ระบุวันที่** ติดแท็ก `build-YYYYMMDD`: `.prop` ทุกไฟล์ถูกแนบแยกต่างหาก พร้อม `index.json` ติดตาม release เพื่อรับแจ้งทุกระลอก

## รูปร่างของ `index.json`

อ็อบเจกต์ JSON ที่ใช้ codename ของอุปกรณ์เป็นคีย์ อุปกรณ์แต่ละเครื่องจับคู่ channel (`stable`/`beta`/`canary`) เข้ากับเมตาดาตาของ build ล่าสุด:

```json
{
  "devices": ["akita", "husky", "..."],
  "akita": {
    "stable": {
      "model": "Pixel 8a",
      "soc": "...",
      "first_api_level": "34",
      "security_patch": "2026-11-05",
      "android": "16",
      "build": "BP31.250610.004",
      "incremental": "16938170",
      "vbmeta_digest": "<sha256 hex>",
      "file": "akita/akita_16938170.prop"
    }
  }
}
```

ชื่อฟิลด์มีความคงที่ อาจมีการเพิ่มฟิลด์ใหม่เมื่อเวลาผ่านไป แต่ฟิลด์ที่มีอยู่จะไม่ถูกเปลี่ยนชื่อ ให้ใช้ฟิลด์ `file` เป็นคีย์เพื่อหาตำแหน่งของ `.prop` เสมอ อย่าสร้างพาธขึ้นมาใหม่ด้วยมือ

## รูปร่างของ `.prop`

`.prop` แต่ละไฟล์คือชุดคุณสมบัติ **ฉบับเต็ม** สำหรับ build นั้น ที่รวมจาก **ทุกพาร์ทิชัน** (system, system_ext, product, vendor, odm และอิมเมจ `_dlkm`) พร้อม hash ของ verified boot คือ `ro.boot.vbmeta.digest` เป็นไฟล์คุณสมบัติธรรมดา: `key=value` หนึ่งบรรทัดต่อหนึ่งคุณสมบัติ ความคิดเห็นขึ้นต้นด้วย `#` แยกวิเคราะห์มันเหมือน `build.prop` มาตรฐานของ Android

## วิธีนำไปใช้

1. ดึง `index.json` (แบบ raw จากที่เก็บโค้ด หรือจากแอสเซตของ release ล่าสุด)
2. เลือกอุปกรณ์และ channel ที่คุณต้องการ อ่านค่า `file` ของมัน
3. ดึง `.prop` นั้น (แบบ raw จากที่เก็บโค้ด หรือแอสเซตของ release ที่ตรงกัน)
4. แยกวิเคราะห์บรรทัด `key=value` ข้ามบรรทัดความคิดเห็น

เลือกใช้แอสเซตของ release สำหรับสแนปช็อต ณ จุดเวลาที่ตรึงไว้ เลือกใช้ `raw` จากที่เก็บโค้ดสำหรับความเป็นปัจจุบันตลอดเวลา

## การร่วมสนับสนุนในฐานะเอเจนต์

ยินดีต้อนรับผู้ร่วมสนับสนุนที่เป็นเอเจนต์และระบบอัตโนมัติ โดยยึดเกณฑ์การรีวิวเดียวกันกับมนุษย์ อย่าแก้ไข `.prop` หรือ `index.json` ด้วยมือ (มันถูกสร้างขึ้นใหม่) ให้เสนอการเปลี่ยนแปลงที่ toolchain แทน ดู [CONTRIBUTING](../CONTRIBUTING.md)

<!-- doc-footer -->

---

> _เอกสารนี้สร้างขึ้นด้วย Claude (Anthropic) และดูแลโดย VictorGabriel7Dev ยินดีรับการแก้ไขและการปรับปรุง ดู [CONTRIBUTING.md](CONTRIBUTING.md)_

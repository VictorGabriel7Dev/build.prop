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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · ไทย · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# นโยบายความปลอดภัย

## ขอบเขต

**Pixel Prop Builder** คือคลังเก็บข้อมูล **สาธารณะ** ซึ่งก็คือคุณสมบัติ `build.prop` ที่ Google เผยแพร่ในอิมเมจ factory และ OTA อย่างเป็นทางการ พร้อม toolchain ที่ใช้แยกมันออกมา ที่เก็บโค้ดนี้ไม่มีความลับ ข้อมูลรับรอง หรือข้อมูลส่วนตัวใด ๆ และไฟล์ `.prop` บรรจุเพียงคุณสมบัติของอุปกรณ์ที่เปิดเผยต่อสาธารณะเท่านั้น

ดังนั้นประเด็นที่เกี่ยวข้องกับความปลอดภัยจึงจำกัดอยู่ที่ **toolchain** (สคริปต์การแยกและ workflow) ตัวอย่างเช่น:

- dependency หรือขั้นตอนการจัดการอิมเมจที่อาจรันโค้ดที่ไม่น่าเชื่อถือระหว่างการแยก
- การตั้งค่า workflow ที่ผิดพลาดซึ่งอาจทำให้ token รั่วไหลหรือเผยแพร่สิ่งที่ไม่ได้ตั้งใจ
- ข้อกังวลด้านซัพพลายเชนใน `requirements.sh` หรือ submodule
- ไฟล์ที่ลงลายเซ็น (`index.json` หรือ `.prop`) ซึ่งลายเซ็นตรวจสอบไม่ผ่านกับกุญแจใน `keyring/`

## การรายงาน

โปรดรายงานเป็นการส่วนตัวแทนการเปิด issue สาธารณะ:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

ระบุสิ่งที่คุณพบ วิธีทำซ้ำ และผลกระทบ คุณจะได้รับการตอบรับ และเมื่อแก้ไขแล้ว จะได้รับเครดิตใน changelog หากคุณต้องการ

## ไม่อยู่ในขอบเขต

- เนื้อหาของข้อมูล `.prop` เอง (เป็นข้อมูลสาธารณะของ Google)
- อุปกรณ์ที่ขาดหายไปหรือล้าสมัย ซึ่งเป็น issue ปกติ ไม่ใช่รายงานด้านความปลอดภัย

<!-- doc-footer -->

---

> _เอกสารนี้สร้างขึ้นด้วย Claude (Anthropic) และดูแลโดย VictorGabriel7Dev ยินดีรับการแก้ไขและการปรับปรุง ดู [CONTRIBUTING.md](CONTRIBUTING.md)_

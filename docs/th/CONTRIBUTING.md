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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · ไทย · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# การร่วมสนับสนุน

ขอบคุณที่สนใจ **Pixel Prop Builder** ที่เก็บโค้ดนี้คือคลังข้อมูล `build.prop` จริงของ Pixel ที่อัปเดตอัตโนมัติ พร้อม toolchain ขนาดเล็กที่ใช้แยกมันออกมา ยินดีต้อนรับการร่วมสนับสนุน ทั้งจากผู้คนและจากเอเจนต์

## โปรเจกต์นี้คืออะไร

ไฟล์ `.prop` และ `index.json` ถูก **สร้างขึ้น** จากอิมเมจ factory และ OTA อย่างเป็นทางการของ Google โดยสคริปต์ในที่เก็บโค้ดนี้และโดย `.github/workflows/build.yml` มันไม่ได้ถูกเขียนด้วยมือ ไปป์ไลน์คงความเป็นปัจจุบันของคอร์ปัสไว้โดยอัตโนมัติ และสร้าง release ที่ระบุวันที่ (`build-YYYYMMDD`) สำหรับทุกระลอก

## วิธีช่วยเหลือ

- **อุปกรณ์ขาดหายไป ผิด หรือเก่าล้าสมัยหรือไม่?** เปิด issue พร้อม codename ของอุปกรณ์และ channel (stable/beta/canary) คลังเก็บจะติดตามสิ่งที่ Google เผยแพร่จริง ดังนั้นอุปกรณ์จะปรากฏก็ต่อเมื่อมีอิมเมจพร้อมใช้งานแล้ว
- **ปรับปรุง toolchain** ยินดีรับการแก้ไข `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` หรือ `gen_index.py`: การรองรับตัวจัดการแพ็กเกจที่ดีขึ้น การจัดการอิมเมจที่ทนทานขึ้น ข้อความ error ที่ชัดเจนขึ้น
- **การแปล** README มีให้ใน 22 ภาษา และเอกสารอยู่ใน `docs/<lang>/` รักษาคำแปลให้ซื่อตรงต่อต้นฉบับภาษาอังกฤษ และอย่าแตะต้องเป้าหมายของลิงก์ โค้ด หรือพาธ

## กฎ

- **อย่าแก้ไขไฟล์ `.prop` หรือ `index.json` ด้วยมือ** มันถูกสร้างขึ้นใหม่ การแก้ไขด้วยมือจะถูกเขียนทับในระลอกถัดไป ให้แก้ที่ตัวแยก (extractor) แทน
- ใช้ **ภาษาอังกฤษ** สำหรับโค้ด ความคิดเห็น และข้อความ commit
- รักษาการแยกให้ **ใช้หน่วยความจำต่ำและกำหนดผลลัพธ์ได้แน่นอน** (ทีละพาร์ทิชัน) ตามที่สคริปต์ทำงานอยู่แล้ว
- รัน `./requirements.sh` แล้วตามด้วยการแยกในเครื่อง เพื่อตรวจสอบการเปลี่ยนแปลง toolchain ก่อนเปิด PR

## AI และเอเจนต์

ยินดีต้อนรับผู้ร่วมสนับสนุนที่เป็นเอเจนต์ โดยยึดเกณฑ์การรีวิวเดียวกันกับมนุษย์ `index.json` คือสัญญาที่เครื่องอ่านได้ และ `.prop` แต่ละไฟล์เป็นไฟล์ key/value ธรรมดา ดู [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) สำหรับสัญญาข้อมูล

## สัญญาอนุญาต

การร่วมสนับสนุนหมายความว่าคุณยอมรับว่าการมีส่วนร่วมของคุณได้รับอนุญาตภายใต้ **GNU GPL-3.0-or-later** ของโปรเจกต์

<!-- doc-footer -->

---

> _เอกสารนี้สร้างขึ้นด้วย Claude (Anthropic) และดูแลโดย VictorGabriel7Dev ยินดีรับการแก้ไขและการปรับปรุง ดู [CONTRIBUTING.md](CONTRIBUTING.md)_

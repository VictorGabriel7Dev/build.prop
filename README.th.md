<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  คลังข้อมูล build.prop จริงของ Pixel ที่เรียกดูได้และอัปเดตอัตโนมัติ
   ตรงจากอิมเมจ factory และ OTA อย่างเป็นทางการของ Google: ฉบับเต็ม ทุกพาร์ทิชัน พร้อม vbmeta.digest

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · ไทย · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*คลังข้อมูล `build.prop` จริงของ Pixel ที่เรียกดูได้และอัปเดตอัตโนมัติ ตรงจากอิมเมจอย่างเป็นทางการของ Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

คลังเก็บแบบมีเวอร์ชันของ **build ล่าสุด ๆ ของแต่ละ channel** (stable, beta และ canary) สำหรับ Pixel รุ่นใหม่ ๆ ทุกเครื่อง ซึ่งดึงมาโดยตรงจากอิมเมจ factory และ OTA อย่างเป็นทางการของ Google แต่ละรายการคือ `build.prop` **ฉบับเต็ม** ที่รวมจาก **ทุกพาร์ทิชัน** (system, system_ext, product, vendor, odm และอิมเมจ `_dlkm`) และมี **`ro.boot.vbmeta.digest`** (hash ของ verified boot) ทุกอย่างถูกเก็บไว้ในที่เก็บโค้ด จัดทำดัชนีไว้ใน `index.json` ที่เครื่องอ่านได้ และเผยแพร่เป็นแอสเซตของ release โดยไม่ต้องใช้เครื่องมือใด ๆ

## รับข้อมูล

สามวิธี ไม่ต้องตั้งค่าใด ๆ:

- **เรียกดูที่เก็บโค้ด** เปิด [`<codename>/`](.) แล้วเลือกไฟล์ การตั้งชื่อตาม channel:
  - `<codename>_<incremental>.prop` stable
  - `<codename>_beta_<incremental>.prop` beta
  - `<codename>_canary_<incremental>.prop` canary
- **`index.json`** ไฟล์ manifest ที่เครื่องอ่านได้ ซึ่งจับคู่แต่ละอุปกรณ์และ channel เข้ากับ build ล่าสุดของมัน พร้อม `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` และ `vbmeta_digest` เหมาะอย่างยิ่งสำหรับงานอัตโนมัติและเครื่องมือต่าง ๆ
- **Releases** ข้อมูลแต่ละระลอกคือ [release](https://github.com/VictorGabriel7Dev/build.prop/releases) ที่ติดแท็ก `build-YYYYMMDD` โดยมีไฟล์ `.prop` ของระลอกนั้นแนบแยกต่างหาก พร้อม `index.json`

**ตรวจสอบ:** ในที่เก็บโค้ด `index.json` และทุกไฟล์ `.prop` ที่ระบุไว้ใน `builds` ของมันมีลายเซ็น Ed25519 แบบแยก (`<path>.sig`) ซึ่งตรวจสอบได้กับกุญแจสาธารณะใน `keyring/` ดังนั้นจึงตรวจสอบข้อมูลได้อย่างอิสระ

`.prop` แต่ละไฟล์คือชุดคุณสมบัติฉบับเต็มที่จัดระเบียบแล้วสำหรับอุปกรณ์และ build นั้นโดยเฉพาะ ทุกพาร์ทิชัน พร้อม `ro.boot.vbmeta.digest`

## มีอะไรอยู่ข้างใน

- **อุปกรณ์ Pixel รุ่นใหม่ทุกเครื่อง** (Pixel 6 ขึ้นไป)
- **สาม channel ต่ออุปกรณ์** stable, beta และ canary ซึ่งเป็น build ล่าสุดของแต่ละอัน โดยขึ้นอยู่กับสิ่งที่ Google เผยแพร่จริง อุปกรณ์ใหม่เอี่ยมบางเครื่องยังมีเพียงหนึ่งหรือสอง build บน canary
- **`build.prop` ฉบับเต็ม** ต่อ build (~300-390 คุณสมบัติ) รวมจากทุกพาร์ทิชัน
- **`vbmeta.digest`** (hash ของ verified boot) ถูกเก็บไว้ข้างคุณสมบัติ

## สร้างเองสักไฟล์

หากต้องการแยกไฟล์ `.prop` ในเครื่องเองแทนการดาวน์โหลด คุณต้องมี Linux พร้อม Bash และ Python 3.9 ขึ้นไป โดย `requirements.sh` จะติดตั้งส่วนที่เหลือทั้งหมด (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` และเครื่องมือทั่วไปอีกเล็กน้อย) ด้วยตัวจัดการแพ็กเกจของดิสทริบิวชันที่คุณใช้

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` รับ codename หนึ่งรายการขึ้นไปโดยคั่นด้วยเครื่องหมายจุลภาค `--tracks` รับค่าใดก็ได้ตั้งแต่หนึ่งค่าขึ้นไปจาก `stable`, `beta` และ `canary` ส่วน `--per-track` คือจำนวน build ล่าสุด ๆ ของแต่ละ channel อุปกรณ์ที่รองรับคืออุปกรณ์ที่มีอิมเมจ factory หรือ OTA อยู่บน [Google Android Images](https://developers.google.com/android/images) และ [หน้า Beta OTA](https://developer.android.com/about/versions/18/download-ota) แต่ละ build ต้องดาวน์โหลดหลายกิกะไบต์ รองรับอิมเมจแบบ EROFS, ext4, sparse และ `super.img`

## ระบบอัตโนมัติ

คลังเก็บจะเป็นปัจจุบันโดยอัตโนมัติ เมื่อ Google เผยแพร่ build ใหม่ build เหล่านั้นจะถูกแยกออกมา (ฉบับเต็ม ทุกพาร์ทิชัน พร้อม `vbmeta.digest`) ไฟล์ `.prop` ใหม่จะถูก commit ไว้ภายใต้ `<codename>/` ส่วน `index.json` จะถูกรีเฟรช และมีการสร้าง release ที่ระบุวันที่ (`build-YYYYMMDD`) เพื่อให้ผู้ติดตามได้รับแจ้งทุกระลอก

ไปป์ไลน์คือ `.github/workflows/build.yml` และยังสั่งรันตามต้องการ (`workflow_dispatch`) สำหรับอุปกรณ์และ channel ที่เลือกได้ด้วย

## เอเจนต์ AI

คอร์ปัสนี้ถูกสร้างขึ้นเพื่อให้โปรแกรมและเอเจนต์นำไปใช้ ไม่ใช่เพียงให้คนอ่านเท่านั้น `index.json` คือสัญญาที่เครื่องอ่านได้ (อุปกรณ์, channel, build ล่าสุด พร้อมฟิลด์ลายนิ้วมือหลัก) `.prop` แต่ละไฟล์เป็นไฟล์ key/value ธรรมดา และ release ที่ระบุวันที่แต่ละรายการจะแนบไฟล์ `.prop` ของระลอกนั้นแยกต่างหาก ยินดีต้อนรับผู้ร่วมสนับสนุนที่เป็นเอเจนต์และระบบอัตโนมัติ โดยยึดเกณฑ์การรีวิวเดียวกันกับมนุษย์ ดู [`docs/AI-AGENTS.md`](docs/th/AI-AGENTS.md) สำหรับสัญญาข้อมูลและวิธีนำไปใช้

## เอกสาร

เอกสารฉบับเต็มอยู่ใน [Wiki](../../wiki) หนึ่งหน้าต่อหนึ่งภาษา ครอบคลุมรูปแบบข้อมูล โครงสร้างไฟล์ของคอร์ปัส และสัญญาของเอเจนต์

- [เอเจนต์ AI](docs/th/AI-AGENTS.md) สัญญาข้อมูลสำหรับโปรแกรมและเอเจนต์
- [รูปแบบข้อมูล](docs/th/DATA-FORMAT.md) ความหมายของแต่ละฟิลด์ใน `.prop` และ `index.json`
- [โครงสร้างไฟล์](docs/th/FILE-STRUCTURE.md) การจัดวางของคอร์ปัสและที่เก็บโค้ด

## กิตติกรรมประกาศ

โปรเจกต์นี้เป็น fork ของ **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** โดย **[@T3SL4](https://github.com/0x11DFE)** ผู้บุกเบิกไปป์ไลน์การแยกจาก OTA ไปเป็น prop เครดิตทั้งหมดของงานต้นฉบับเป็นของผู้เขียน

## ดูเพิ่มเติม

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: ใช้ Telegram เป็นที่เก็บอ็อบเจกต์จาก Go CLI ขนาดเล็ก

## ติดต่อ

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## เครื่องหมายการค้า

Android, Pixel และ Google เป็นเครื่องหมายการค้าของ Google LLC โปรเจกต์นี้เป็นคลังเก็บอิสระของข้อมูลที่เปิดเผยต่อสาธารณะ และไม่ได้มีความเกี่ยวข้อง ได้รับการรับรอง หรือได้รับการสนับสนุนจาก Google

## สัญญาอนุญาต

**GNU GPL-3.0-or-later** ดู [LICENSE](LICENSE) แบบ copyleft: ผู้ใดก็ตามที่แจกจ่ายเวอร์ชันที่ดัดแปลงต้องเสนอซอร์สของมันภายใต้เงื่อนไขเดียวกัน

## แท็ก

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

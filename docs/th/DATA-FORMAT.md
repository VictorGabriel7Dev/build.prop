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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · ไทย · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# รูปแบบข้อมูล

ความหมายของแต่ละส่วนในคอร์ปัส

## ไฟล์ `.prop`

`<codename>/<codename>[_<channel>]_<incremental>.prop` แต่ละไฟล์คือ `build.prop` **ฉบับเต็ม** สำหรับอุปกรณ์และ build หนึ่งเครื่องโดยเฉพาะ ในรูปแบบคุณสมบัติมาตรฐานของ Android:

- `key=value` หนึ่งคุณสมบัติต่อหนึ่งบรรทัด
- บรรทัดที่ขึ้นต้นด้วย `#` เป็นความคิดเห็น (แบนเนอร์ส่วนหัวเท่านั้น)
- คุณสมบัติถูก **รวมจากทุกพาร์ทิชัน**: system, system_ext, product, vendor, odm และอิมเมจ `_dlkm` อุปกรณ์จริงจะประกอบ `build.prop` จากทั้งหมดนี้ คอร์ปัสจำลองมุมมองที่ประกอบแล้วนั้น
- hash ของ verified boot ถูกรวมไว้เป็น **`ro.boot.vbmeta.digest`** (SHA-256 แบบเลขฐานสิบหกตัวพิมพ์เล็กของ `vbmeta` ของอุปกรณ์) อยู่ข้างคุณสมบัติ build เก่าบางรายการไม่มีค่านี้
- โดยทั่วไปมีจำนวนราว ~300-390 คุณสมบัติต่อ build

Channel ถูกเข้ารหัสไว้ในชื่อไฟล์: ไม่มีส่วนแทรก = stable, `_beta_` = beta, `_canary_` = canary ส่วน `<incremental>` คือหมายเลข incremental ของ build จาก Google

## `index.json`

ไฟล์ manifest ที่เครื่องอ่านได้ที่รากของที่เก็บโค้ด ฟิลด์ระดับบนสุดมีสองฟิลด์: `generated` คือ UTC timestamp ที่สร้าง manifest ขึ้น (`YYYY-MM-DDTHH:MM:SSZ`) และ `devices` คืออ็อบเจกต์ที่ใช้ codename เป็นคีย์ (codename เรียงลำดับแล้ว) แต่ละ codename มีเมตาดาตาฮาร์ดแวร์ (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) และ map `channels` แต่ละ channel (`release`, `beta`, `canary`) อธิบาย build ล่าสุดของตนและแสดงรายการ build ล่าสุด:

| ฟิลด์ | ความหมาย |
|---|---|
| `model` | ชื่อทางการตลาด (เช่น `Pixel 8a`) ระดับอุปกรณ์ |
| `soc` | System-on-chip ระดับอุปกรณ์ |
| `first_api_level` | `ro.product.first_api_level` (API ที่อุปกรณ์เปิดตัวมาด้วย) ระดับอุปกรณ์ |
| `vbmeta_public_key_digest` | SHA-256 ของกุญแจสาธารณะที่ใช้ลงลายเซ็น `vbmeta` ของอุปกรณ์ เหมือนกันในทุก channel ตั้งแต่ Android 16 เป็นต้นไป bootloader จะเปิดเผยค่านี้เป็น `ro.boot.vbmeta.public_key_digest` จึงไม่อยู่ในไฟล์ `.prop` ระดับอุปกรณ์ |
| `latest` | พาธสัมพัทธ์กับที่เก็บโค้ดไปยัง `.prop` ล่าสุดของ channel เท่ากับ `builds[0].prop` |
| `build` | Build ID ของ build ล่าสุด (เช่น `BP31.250610.004`) |
| `incremental` | หมายเลข incremental ของ build ล่าสุด |
| `security_patch` | `ro.build.version.security_patch` ของ build ล่าสุด |
| `android` | เวอร์ชัน Android ของ build ล่าสุด |
| `vbmeta_digest` | ค่า `ro.boot.vbmeta.digest` ของ build ล่าสุด |
| `source` | ไปป์ไลน์ที่สร้าง corpus ที่คอมมิต (`ci` หรือ `seed`) |
| `builds` | build ล่าสุดของ channel เรียงใหม่สุดก่อน (สูงสุด 8) แต่ละรายการ: `prop` (พาธ `.prop` สัมพัทธ์กับที่เก็บโค้ด), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest` |
| `archive` | หมายเลข incremental ของ build เก่าใน channel ที่ยังอยู่ในที่เก็บโค้ด เรียงจากใหม่ไปเก่า มีเฉพาะเมื่อมี build ดังกล่าว อุปกรณ์กับ incremental ระบุ build เดียวใน channel เดียว ดังนั้นให้ค้นหา build ที่นี่หรือใน `builds` แทนการเดา channel |

ชื่อฟิลด์ที่มีอยู่มีความคงที่ อาจมีการเพิ่มฟิลด์ใหม่ แต่จะไม่มีการเปลี่ยนชื่อฟิลด์ใด ฟิลด์ที่ไม่มีค่าใน build ต้นทางจะถูกละไว้ ดังนั้นให้ถือว่าทุกฟิลด์ของ build เป็นทางเลือก ยกเว้น `prop` และ `incremental`

## Releases

ข้อมูลแต่ละระลอกคือ release ที่ติดแท็ก `build-YYYYMMDD` โดยมี `.prop` ทุกไฟล์แนบแยกต่างหากพร้อม `index.json` ใช้ release สำหรับสแนปช็อตที่ตรึงไว้ หรือใช้ `raw` จากที่เก็บโค้ดสำหรับความเป็นปัจจุบันตลอดเวลา

## ลายเซ็น

`index.json` และทุก `.prop` ที่ระบุไว้ในนั้นมีลายเซ็นแบบแยกอยู่ข้าง ๆ ที่ `<path>.sig`: หนึ่งบรรทัด `fp-victorgabriel7dev-buildprop-v1:<base64>` โดยที่ base64 คือลายเซ็น Ed25519 บน SHA-256 แบบ hex ตัวพิมพ์เล็กของไบต์ในไฟล์ กุญแจสาธารณะเผยแพร่แบบ raw (32 ไบต์) ที่ `keyring/fp-victorgabriel7dev-buildprop-v1.pub` ดังนั้น feed จึงตรวจสอบตัวเองได้: คำนวณ SHA-256 hex ของไฟล์ใหม่ ถอดรหัส `.sig` จาก base64 แล้วตรวจกับกุญแจนั้นด้วยตัวตรวจสอบ Ed25519 ใด ๆ ผู้บริโภคที่บังคับใช้ลายเซ็นจะดึง `<path>.sig` ข้างแต่ละไฟล์และปฏิเสธเมื่อไม่ตรงกันหรือไม่มีลายเซ็น build เก่าที่เก็บถาวรและไม่อยู่ใน `index.json` อาจไม่มีลายเซ็น และไฟล์ในรีลีสไม่มี `.sig` แนบมาด้วย หลังการอัปเดตข้อมูลแต่ละรอบ ลายเซ็นใหม่จะตามมาในไม่ช้า ดังนั้นหากพบลายเซ็นที่ล้าสมัย ให้ลองใหม่ภายหลังแทนที่จะยอมรับไฟล์โดยไม่ตรวจสอบ

## แหล่งความจริง

ทุกอย่างถูกแยกออกมาจากอิมเมจ factory และ OTA อย่างเป็นทางการของ Google ([Google Android Images](https://developers.google.com/android/images), [หน้า Beta OTA](https://developer.android.com/about/versions/17/download-ota)) ไม่มีสิ่งใดถูกเขียนด้วยมือ ดู [FILE-STRUCTURE](FILE-STRUCTURE.md) สำหรับการจัดวาง และ [AI-AGENTS](AI-AGENTS.md) สำหรับสัญญาการนำไปใช้

<!-- doc-footer -->

---

> _เอกสารนี้สร้างขึ้นด้วย Claude (Anthropic) และดูแลโดย VictorGabriel7Dev ยินดีรับการแก้ไขและการปรับปรุง ดู [CONTRIBUTING.md](CONTRIBUTING.md)_

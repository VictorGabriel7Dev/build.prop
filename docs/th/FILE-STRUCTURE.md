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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · ไทย · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# โครงสร้างไฟล์

การจัดวางของคอร์ปัสและที่เก็บโค้ด

## ระดับบนสุด

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build in the builds lists of index.json)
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

## ไดเรกทอรีข้อมูล

อุปกรณ์แต่ละเครื่องมีไดเรกทอรีหนึ่งอันที่ตั้งชื่อตาม codename ของมัน (เช่น `akita/`, `husky/`) ภายในคือไฟล์ `.prop` ของแต่ละ channel ทั้ง build ล่าสุด ๆ และ build ที่เก่ากว่า:

- `<codename>_<incremental>.prop` stable
- `<codename>_beta_<incremental>.prop` beta
- `<codename>_canary_<incremental>.prop` canary

จะเก็บ build ล่าสุด ๆ ของแต่ละ channel ไว้ (คลังเก็บจะสะสมเพิ่มขึ้นเรื่อย ๆ) ดู [DATA-FORMAT](DATA-FORMAT.md) สำหรับสิ่งที่ `.prop` บรรจุอยู่

## Toolchain

`pixel_fullprop.py` ดาวน์โหลดอิมเมจอย่างเป็นทางการของ Google และแยกไฟล์ `.prop` ที่สมบูรณ์ออกมาทีละ build โดยรองรับอิมเมจแบบ EROFS, ext4, sparse และ `super.img` ส่วน `requirements.sh` ติดตั้ง dependency ของสคริปต์นี้ และ `gen_index.py` สร้าง `index.json` ขึ้นใหม่ ไปป์ไลน์นี้ทำงานโดยอัตโนมัติใน `.github/workflows/build.yml` เชลล์สคริปต์อื่น ๆ เป็นวิธีแบบทำเองดั้งเดิม: `download_latest_ota_build.sh` ดึงอิมเมจมาไว้ใน `dl/` และ `extract_images.sh` แปลงอิมเมจนั้นเป็น `.prop` โดยไม่มี `ro.boot.vbmeta.digest`

## เอกสาร

`docs/` คือแหล่งข้อมูลอ้างอิงหลักของ Wiki: หน้าภาษาอังกฤษอยู่ที่ `docs/*.md` คำแปลอยู่ที่ `docs/<lang>/` และส่วนหัวนำทางพร้อมส่วนท้ายเครดิตถูกสร้างโดย `.github/scripts/gen-doc-nav.py` Wiki ถูกสร้างจาก `docs/` โดย `.github/scripts/gen_wiki.sh` และคงความสอดคล้องไว้โดย `.github/workflows/wiki-sync.yml`

<!-- doc-footer -->

---

> _เอกสารนี้สร้างขึ้นด้วย Claude (Anthropic) และดูแลโดย VictorGabriel7Dev ยินดีรับการแก้ไขและการปรับปรุง ดู [CONTRIBUTING.md](CONTRIBUTING.md)_

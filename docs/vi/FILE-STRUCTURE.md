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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · Tiếng Việt · [中文](../zh/FILE-STRUCTURE.md)

---

# Cấu trúc tệp

Cách corpus và kho được bố trí.

## Cấp cao nhất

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

## Các thư mục dữ liệu

Mỗi thiết bị có một thư mục được đặt tên theo codename của nó (ví dụ `akita/`, `husky/`). Bên trong là các tệp `.prop` của mỗi kênh, gồm các bản build gần đây và các bản cũ hơn:

- `<codename>_<incremental>.prop`, stable
- `<codename>_beta_<incremental>.prop`, beta
- `<codename>_canary_<incremental>.prop`, canary

Các bản build gần đây của mỗi kênh được giữ lại (kho lưu trữ tích lũy dần). Xem [DATA-FORMAT](DATA-FORMAT.md) để biết một `.prop` chứa những gì.

## Chuỗi công cụ

`pixel_fullprop.py` tải xuống các ảnh chính thức của Google và trích xuất các tệp `.prop` đầy đủ, mỗi lần một bản build, xử lý các ảnh EROFS, ext4, sparse và `super.img`. `requirements.sh` cài đặt các phụ thuộc của nó. `gen_index.py` dựng lại `index.json`. Pipeline chạy tự động trong `.github/workflows/build.yml`. Các shell script còn lại là cách làm thủ công ban đầu: `download_latest_ota_build.sh` lấy một ảnh vào `dl/` và `extract_images.sh` chuyển nó thành một `.prop`, không có `ro.boot.vbmeta.digest`.

## Tài liệu

`docs/` là nguồn dữ liệu chuẩn cho Wiki: các trang tiếng Anh nằm tại `docs/*.md`, các bản dịch của chúng tại `docs/<lang>/`, và tiêu đề điều hướng cộng với footer ghi nhận được tạo bởi `.github/scripts/gen-doc-nav.py`. Wiki được tạo từ `docs/` bởi `.github/scripts/gen_wiki.sh` và được giữ đồng bộ bởi `.github/workflows/wiki-sync.yml`.

<!-- doc-footer -->

---

> _Tài liệu này được tạo bằng Claude (Anthropic) và được duy trì bởi VictorGabriel7Dev. Chúng tôi hoan nghênh các chỉnh sửa và cải tiến, xem [CONTRIBUTING.md](CONTRIBUTING.md)._

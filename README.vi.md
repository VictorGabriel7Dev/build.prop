<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  kho lưu trữ có thể duyệt, tự động cập nhật dữ liệu build.prop Pixel thật
   Lấy thẳng từ các ảnh factory và OTA chính thức của Google: đầy đủ, mọi phân vùng, kèm vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · Tiếng Việt · [中文](README.zh.md)

# Pixel Prop Builder

*Một kho lưu trữ có thể duyệt, tự động cập nhật dữ liệu `build.prop` Pixel thật, lấy thẳng từ các ảnh chính thức của Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Một kho lưu trữ theo phiên bản gồm **các bản build gần đây của mỗi kênh** (stable, beta và canary) cho mọi máy Pixel gần đây, được trích xuất trực tiếp từ các ảnh factory và OTA chính thức của Google. Mỗi mục là tệp `build.prop` **đầy đủ**, được gộp từ **mọi phân vùng** (system, system_ext, product, vendor, odm và các ảnh `_dlkm`), và mang theo **`ro.boot.vbmeta.digest`** (hash verified boot). Mọi thứ được lưu trong kho, được lập chỉ mục trong một `index.json` mà máy đọc được, và được phát hành dưới dạng tài nguyên release. Không cần công cụ nào.

## Lấy dữ liệu

Ba cách, không cần thiết lập gì:

- **Duyệt kho**, mở [`<codename>/`](.) và chọn một tệp. Đặt tên theo kênh:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, một manifest mà máy đọc được, ánh xạ mỗi thiết bị và kênh tới bản build mới nhất tương ứng, với `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` và `vbmeta_digest`. Lý tưởng cho tự động hóa và công cụ.
- **Releases**, mỗi đợt dữ liệu là một [release](https://github.com/VictorGabriel7Dev/build.prop/releases) được gắn thẻ `build-YYYYMMDD`, với các tệp `.prop` của đợt đó được đính kèm riêng lẻ, cộng với `index.json`.

**Xác minh:** trong kho, `index.json` và mỗi `.prop` được liệt kê trong `builds` của nó đều có một chữ ký Ed25519 tách rời (`<path>.sig`), có thể kiểm tra đối chiếu với khóa công khai trong `keyring/`, nên dữ liệu có thể được xác minh một cách độc lập.

Mỗi `.prop` là tập hợp đầy đủ và được sắp xếp các thuộc tính cho đúng thiết bị và bản build đó, tất cả phân vùng, cộng với `ro.boot.vbmeta.digest`.

## Bên trong có gì

- **Mọi thiết bị Pixel gần đây** (Pixel 6 trở lên).
- **Ba kênh cho mỗi thiết bị**, stable, beta và canary, các bản build mới nhất của mỗi kênh, tùy theo những gì Google thực sự phát hành. Một số thiết bị hoàn toàn mới vẫn chỉ có một hoặc hai bản build trên canary.
- **`build.prop` đầy đủ** cho mỗi bản build (~300-390 thuộc tính), được gộp từ tất cả phân vùng.
- **`vbmeta.digest`** (hash verified boot) được lưu cùng với các thuộc tính.

## Tự build một bản

Để trích xuất một `.prop` cục bộ thay vì tải xuống, bạn cần Linux có Bash và Python 3.9 trở lên. `requirements.sh` cài đặt mọi thứ còn lại (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` và một vài công cụ phổ biến) bằng trình quản lý gói của bản phân phối bạn dùng.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` nhận một hoặc nhiều codename phân tách bằng dấu phẩy, `--tracks` nhận một hoặc nhiều giá trị trong số `stable`, `beta` và `canary`, còn `--per-track` là số bản build gần đây của mỗi kênh. Các thiết bị được hỗ trợ là những thiết bị có ảnh factory hoặc OTA trên [Google Android Images](https://developers.google.com/android/images) và các [trang Beta OTA](https://developer.android.com/about/versions/18/download-ota). Mỗi bản build cần tải xuống vài gigabyte. Các ảnh EROFS, ext4, sparse và `super.img` đều được xử lý.

## Tự động hóa

Kho lưu trữ tự động được giữ cập nhật. Khi Google phát hành các bản build mới, chúng được trích xuất (đầy đủ, tất cả phân vùng, kèm `vbmeta.digest`), các tệp `.prop` mới được commit vào `<codename>/`, `index.json` được làm mới, và một release có ngày tháng (`build-YYYYMMDD`) được tạo để những người theo dõi được thông báo về mỗi đợt.

Pipeline nằm trong `.github/workflows/build.yml`. Bạn cũng có thể chạy theo yêu cầu (`workflow_dispatch`) cho các thiết bị và kênh đã chọn.

## Tác nhân AI

Corpus được xây dựng để được tiêu thụ bởi các chương trình và tác nhân, không chỉ để con người đọc. `index.json` là một hợp đồng mà máy đọc được (thiết bị, kênh, bản build mới nhất, kèm các trường dấu vân tay chính), mỗi `.prop` là một tệp key/value thuần, và mỗi release có ngày tháng đính kèm riêng lẻ các tệp `.prop` của đợt đó. Những người đóng góp là tác nhân và tự động hóa được chào đón, với cùng tiêu chuẩn xét duyệt như con người. Xem [`docs/AI-AGENTS.md`](docs/vi/AI-AGENTS.md) để biết hợp đồng dữ liệu và cách tiêu thụ nó.

## Tài liệu

Tài liệu đầy đủ nằm trong [Wiki](../../wiki), một trang cho mỗi ngôn ngữ. Nó bao gồm định dạng dữ liệu, cấu trúc tệp của corpus và hợp đồng tác nhân.

- [Tác nhân AI](docs/vi/AI-AGENTS.md), hợp đồng dữ liệu cho các chương trình và tác nhân.
- [Định dạng dữ liệu](docs/vi/DATA-FORMAT.md), ý nghĩa của mỗi trường trong `.prop` và `index.json`.
- [Cấu trúc tệp](docs/vi/FILE-STRUCTURE.md), cách corpus và kho được bố trí.

## Ghi nhận

Dự án này là một fork của **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** của **[@T3SL4](https://github.com/0x11DFE)**, người đã tiên phong tạo ra pipeline trích xuất từ OTA sang prop. Toàn bộ công lao cho công trình gốc thuộc về tác giả của nó.

## Xem thêm

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: dùng Telegram như một kho lưu trữ đối tượng từ một Go CLI nhỏ gọn.

## Liên hệ

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Thương hiệu

Android, Pixel và Google là các thương hiệu của Google LLC. Dự án này là một kho lưu trữ độc lập của dữ liệu công khai sẵn có và không liên kết, không được chứng thực hay tài trợ bởi Google.

## Giấy phép

**GNU GPL-3.0-or-later**, xem [LICENSE](LICENSE). Copyleft: bất kỳ ai phân phối một phiên bản đã sửa đổi đều phải cung cấp mã nguồn của nó theo cùng các điều khoản.

## Thẻ

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

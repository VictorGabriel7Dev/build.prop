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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · Tiếng Việt · [中文](../zh/CONTRIBUTING.md)

---

# Đóng góp

Cảm ơn bạn đã quan tâm tới **Pixel Prop Builder**. Kho này là một kho lưu trữ tự động cập nhật dữ liệu `build.prop` Pixel thật cộng với chuỗi công cụ nhỏ trích xuất nó. Các đóng góp được chào đón, từ con người cũng như từ tác nhân.

## Dự án này là gì

Các tệp `.prop` và `index.json` được **tạo ra** từ các ảnh factory và OTA chính thức của Google bởi các script trong kho này và bởi `.github/workflows/build.yml`. Chúng không được viết bằng tay. Pipeline tự động giữ corpus luôn cập nhật và tạo một release có ngày tháng (`build-YYYYMMDD`) cho mỗi đợt.

## Cách giúp đỡ

- **Một thiết bị bị thiếu, sai hoặc cũ?** Mở một issue với codename của thiết bị và kênh (stable/beta/canary). Kho lưu trữ theo những gì Google thực sự phát hành, nên một thiết bị chỉ xuất hiện khi có một ảnh sẵn có.
- **Cải thiện chuỗi công cụ.** Các bản sửa cho `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` hoặc `gen_index.py` được chào đón: phủ sóng trình quản lý gói tốt hơn, xử lý ảnh bền hơn, thông báo lỗi rõ ràng hơn.
- **Bản dịch.** README được phát hành ở 22 ngôn ngữ và tài liệu ở `docs/<lang>/`. Hãy giữ bản dịch trung thực với nguồn tiếng Anh và đừng chạm vào đích của liên kết, mã hay đường dẫn.

## Quy tắc

- **Đừng sửa các tệp `.prop` hay `index.json` bằng tay.** Chúng được tạo lại; một sửa đổi thủ công sẽ bị ghi đè ở đợt tiếp theo. Hãy sửa trình trích xuất thay vào đó.
- **Tiếng Anh** cho mã, chú thích và thông điệp commit.
- Giữ việc trích xuất **ít bộ nhớ và tất định** (mỗi lần một phân vùng), theo cách các script đã hoạt động.
- Chạy `./requirements.sh` rồi chạy trích xuất cục bộ để xác minh một thay đổi chuỗi công cụ trước khi mở PR.

## AI và tác nhân

Những người đóng góp là tác nhân được chào đón, giữ ở cùng mức xét duyệt như con người. `index.json` là một hợp đồng mà máy đọc được và mỗi `.prop` là một tệp key/value thuần. Xem [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) để biết hợp đồng dữ liệu.

## Giấy phép

Bằng việc đóng góp, bạn đồng ý rằng đóng góp của bạn được cấp phép theo **GNU GPL-3.0-or-later** của dự án.

<!-- doc-footer -->

---

> _Tài liệu này được tạo bằng Claude (Anthropic) và được duy trì bởi VictorGabriel7Dev. Chúng tôi hoan nghênh các chỉnh sửa và cải tiến, xem [CONTRIBUTING.md](CONTRIBUTING.md)._

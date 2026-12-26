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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · Tiếng Việt · [中文](../zh/SECURITY.md)

---

# Chính sách bảo mật

## Phạm vi

**Pixel Prop Builder** là một kho lưu trữ dữ liệu **công khai**, các thuộc tính `build.prop` được Google phát hành trong các ảnh factory và OTA chính thức của mình, cộng với chuỗi công cụ trích xuất nó. Kho không chứa bí mật, thông tin xác thực hay dữ liệu riêng tư nào, và các tệp `.prop` chỉ chứa các thuộc tính thiết bị công khai sẵn có.

Do đó, các vấn đề liên quan tới bảo mật chỉ giới hạn ở **chuỗi công cụ** (các script trích xuất và workflow), ví dụ:

- một phụ thuộc hoặc bước xử lý ảnh có thể chạy mã không tin cậy trong lúc trích xuất
- một cấu hình sai của workflow có thể làm rò rỉ một token hoặc phát hành thứ gì đó ngoài ý muốn
- một mối lo về chuỗi cung ứng trong `requirements.sh` hoặc (các) submodule
- một tệp đã ký (`index.json` hoặc một `.prop`) có chữ ký không xác minh được với khóa trong `keyring/`

## Báo cáo

Vui lòng báo cáo một cách riêng tư thay vì mở một issue công khai:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Hãy bao gồm những gì bạn tìm thấy, cách tái hiện nó, và tác động. Bạn sẽ nhận được một xác nhận và, khi đã được xử lý, được ghi nhận trong changelog nếu bạn muốn.

## Ngoài phạm vi

- Nội dung của chính dữ liệu `.prop` (đó là dữ liệu công khai của Google).
- Các thiết bị bị thiếu hoặc lỗi thời, đó là một issue bình thường, không phải báo cáo bảo mật.

<!-- doc-footer -->

---

> _Tài liệu này được tạo bằng Claude (Anthropic) và được duy trì bởi VictorGabriel7Dev. Chúng tôi hoan nghênh các chỉnh sửa và cải tiến, xem [CONTRIBUTING.md](CONTRIBUTING.md)._

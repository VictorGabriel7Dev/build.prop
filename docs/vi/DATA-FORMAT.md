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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · Tiếng Việt · [中文](../zh/DATA-FORMAT.md)

---

# Định dạng dữ liệu

Ý nghĩa của mỗi phần trong corpus.

## Các tệp `.prop`

Mỗi `<codename>/<codename>[_<channel>]_<incremental>.prop` là tệp `build.prop` **đầy đủ** cho đúng một thiết bị và bản build, ở định dạng properties Android tiêu chuẩn:

- `key=value`, mỗi dòng một thuộc tính.
- Các dòng bắt đầu bằng `#` là chú thích (chỉ banner tiêu đề).
- Các thuộc tính được **gộp từ mọi phân vùng**: system, system_ext, product, vendor, odm và các ảnh `_dlkm`. Một thiết bị thật tạo `build.prop` từ tất cả các phân vùng này. Corpus tái hiện lại chế độ xem đã gộp đó.
- Hash verified boot được bao gồm dưới dạng **`ro.boot.vbmeta.digest`** (SHA-256 dạng hex chữ thường của `vbmeta` của thiết bị), cùng với các thuộc tính. Một số bản build cũ không có giá trị này.
- Số lượng thường là ~300-390 thuộc tính cho mỗi bản build.

Kênh được mã hóa trong tên tệp: không có infix = stable, `_beta_` = beta, `_canary_` = canary. `<incremental>` là số incremental của bản build từ Google.

## `index.json`

Một manifest mà máy đọc được tại gốc kho. Hai trường ở cấp cao nhất: `generated`, dấu thời gian UTC khi manifest được tạo (`YYYY-MM-DDTHH:MM:SSZ`), và `devices`, một đối tượng được khóa theo codename (codename đã được sắp xếp). Mỗi codename mang siêu dữ liệu phần cứng (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) và một map `channels`. Mỗi kênh (`release`, `beta`, `canary`) mô tả bản build mới nhất của nó và liệt kê các bản gần đây:

| Trường | Ý nghĩa |
|---|---|
| `model` | Tên tiếp thị (ví dụ `Pixel 8a`). Cấp thiết bị. |
| `soc` | System-on-chip. Cấp thiết bị. |
| `first_api_level` | `ro.product.first_api_level` (API mà thiết bị ra mắt). Cấp thiết bị. |
| `vbmeta_public_key_digest` | SHA-256 của khóa công khai dùng để ký `vbmeta` của thiết bị, giống nhau ở mọi kênh. Từ Android 16, bootloader cung cấp giá trị này dưới tên `ro.boot.vbmeta.public_key_digest`, vì vậy nó không nằm trong các tệp `.prop`. Cấp thiết bị. |
| `latest` | Đường dẫn tương đối với kho tới `.prop` mới nhất của kênh. Bằng `builds[0].prop`. |
| `build` | Build ID của bản build mới nhất (ví dụ `BP31.250610.004`). |
| `incremental` | Số incremental của bản build mới nhất. |
| `security_patch` | `ro.build.version.security_patch` của bản build mới nhất. |
| `android` | Phiên bản Android của bản build mới nhất. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` của bản build mới nhất. |
| `source` | Pipeline đã tạo ra corpus được commit (`ci` hoặc `seed`). |
| `builds` | Các bản build gần đây của kênh, mới nhất trước (tối đa 8). Mỗi mục: `prop` (đường dẫn `.prop` tương đối với kho), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Số incremental của các bản build cũ hơn trong kênh vẫn còn trong kho, mới nhất trước. Chỉ xuất hiện khi có. Thiết bị cùng với incremental xác định một bản build duy nhất trong một kênh duy nhất, vì vậy hãy tra bản build tại đây hoặc trong `builds` thay vì suy đoán kênh. |

Tên các trường hiện có là ổn định. Các trường mới có thể được thêm vào, không có trường nào bị đổi tên. Trường không có giá trị trong bản build nguồn sẽ bị lược bỏ, vì vậy hãy coi mọi trường của một bản build là tùy chọn, trừ `prop` và `incremental`.

## Releases

Mỗi đợt dữ liệu là một release được gắn thẻ `build-YYYYMMDD`, với mỗi `.prop` được đính kèm riêng lẻ cộng với `index.json`. Dùng một release cho một ảnh chụp được ghim, hoặc `raw` của kho cho bản luôn mới nhất.

## Chữ ký

`index.json` và mỗi `.prop` mà nó liệt kê có một chữ ký tách rời nằm cạnh nó tại `<path>.sig`: một dòng, `fp-victorgabriel7dev-buildprop-v1:<base64>`, trong đó base64 là chữ ký Ed25519 trên SHA-256 dạng hex chữ thường của các byte của tệp. Khóa công khai được công bố ở dạng thô (32 byte) tại `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, nên feed tự xác minh chính nó: tính lại SHA-256 hex của tệp, giải mã `.sig` từ base64, và kiểm tra nó với khóa đó bằng bất kỳ trình xác minh Ed25519 nào. Một bên tiêu thụ thực thi chữ ký sẽ lấy `<path>.sig` cạnh mỗi tệp và từ chối khi có sự không khớp hoặc thiếu chữ ký. Các bản build lưu trữ cũ nằm ngoài `index.json` có thể không có chữ ký, và các tệp trong bản phát hành không kèm `.sig`. Sau mỗi đợt dữ liệu, chữ ký mới sẽ được đăng ngay sau đó ít lâu, nên khi gặp chữ ký đã cũ, hãy thử lại sau thay vì chấp nhận tệp chưa được xác minh.

## Nguồn của sự thật

Mọi thứ được trích xuất từ các ảnh factory và OTA chính thức của Google ([Google Android Images](https://developers.google.com/android/images), [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota)). Không có gì được viết bằng tay. Xem [FILE-STRUCTURE](FILE-STRUCTURE.md) để biết cách nó được bố trí và [AI-AGENTS](AI-AGENTS.md) để biết hợp đồng tiêu thụ.

<!-- doc-footer -->

---

> _Tài liệu này được tạo bằng Claude (Anthropic) và được duy trì bởi VictorGabriel7Dev. Chúng tôi hoan nghênh các chỉnh sửa và cải tiến, xem [CONTRIBUTING.md](CONTRIBUTING.md)._

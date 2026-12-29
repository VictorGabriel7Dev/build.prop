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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · Tiếng Việt · [中文](../zh/AI-AGENTS.md)

---

# Tác nhân AI

Corpus này được xây dựng để được tiêu thụ bởi các chương trình và tác nhân, không chỉ để con người đọc. Trang này là hợp đồng dữ liệu.

## Bạn nhận được gì

- **`index.json`** tại gốc kho: một manifest mà máy đọc được, ánh xạ mỗi thiết bị tới các kênh của nó, mỗi kênh kèm các bản build gần đây và các trường dấu vân tay của bản mới nhất. Đây là điểm vào, hãy đọc nó trước.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: tệp `build.prop` đầy đủ, đã được gộp cho đúng một thiết bị và bản build. Các dòng `key=value` thuần, mỗi dòng một thuộc tính.
- **Các release có ngày tháng** được gắn thẻ `build-YYYYMMDD`: các tệp `.prop` của đợt đó được đính kèm riêng lẻ, kèm `index.json`. Hãy theo dõi các release để được thông báo về mỗi đợt.

## Cấu trúc của `index.json`

`devices` ánh xạ mỗi codename tới siêu dữ liệu phần cứng của nó (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) và một map `channels`. Mỗi kênh (`release` cho stable, `beta`, `canary`) mang theo các trường của bản build mới nhất của nó, cộng với một danh sách `builds` gồm các bản build gần đây, mới nhất trước:

```json
{
  "generated": "2026-12-15T05:59:47Z",
  "devices": {
    "akita": {
      "model": "Pixel 8a",
      "soc": "Google Tensor G3",
      "first_api_level": 34,
      "vbmeta_public_key_digest": "<sha256 hex>",
      "channels": {
        "release": {
          "latest": "akita/akita_16937301.prop",
          "build": "CP4A.261205.008.B2",
          "incremental": "16937301",
          "security_patch": "2026-12-05",
          "android": "17",
          "vbmeta_digest": "<sha256 hex>",
          "source": "ci",
          "builds": [
            {
              "prop": "akita/akita_16937301.prop",
              "build": "CP4A.261205.008.B2",
              "incremental": "16937301",
              "security_patch": "2026-12-05",
              "android": "17",
              "vbmeta_digest": "<sha256 hex>"
            }
          ],
          "archive": ["16820155", "16712086"]
        }
      }
    }
  }
}
```

Tên các trường là ổn định. Các trường mới có thể được thêm vào theo thời gian nhưng các trường hiện có không bị đổi tên. Dùng trường `latest` (hoặc bất kỳ `builds[].prop` nào) để định vị một `.prop`, đừng tự dựng lại đường dẫn bằng tay. Các trường không có giá trị sẽ bị lược bỏ.

Các bản build đầy đủ cũ hơn vẫn còn trong kho được liệt kê theo incremental trong `archive` của kênh, trường này chỉ xuất hiện khi có. Thiết bị cùng với incremental xác định một bản build duy nhất trong một kênh duy nhất, vì vậy để biết một bản build thuộc kênh nào, hãy tra incremental của nó trong `builds` và `archive`. Đừng suy đoán kênh từ Build ID.

## Cấu trúc của `.prop`

Mỗi `.prop` là tập hợp thuộc tính **đầy đủ** cho bản build đó, được gộp từ **mọi phân vùng** (system, system_ext, product, vendor, odm và các ảnh `_dlkm`), cộng với hash verified boot `ro.boot.vbmeta.digest`. Nó là một tệp properties thuần: `key=value`, mỗi dòng một thuộc tính, chú thích bắt đầu bằng `#`. Hãy phân tích nó như một `build.prop` Android tiêu chuẩn.

## Cách tiêu thụ

1. Lấy `index.json` ở dạng raw từ kho.
2. Chọn thiết bị và kênh bạn cần, đọc `latest` (hoặc bất kỳ `builds[].prop` nào) của nó.
3. Lấy `.prop` đó ở dạng raw từ kho.
4. Phân tích các dòng `key=value`, bỏ qua các dòng chú thích.
5. Để tin tưởng những gì bạn đã lấy về, hãy xác minh chữ ký tách rời của nó tại `<path>.sig` trên nhánh `main`, xem [DATA-FORMAT](DATA-FORMAT.md).

Để có dữ liệu luôn mới nhất, hãy lấy `raw` từ nhánh `main`. Để có một ảnh chụp tại một thời điểm, được ghim, hãy lấy `raw` từ thẻ của một release: thẻ đó chứa toàn bộ kho lưu trữ tính đến đợt đó.

## Đóng góp với tư cách tác nhân

Những người đóng góp là tác nhân và tự động hóa được chào đón, với cùng tiêu chuẩn xét duyệt như con người. Đừng sửa `.prop` hay `index.json` bằng tay (chúng được tạo lại). Thay vào đó hãy đề xuất thay đổi cho chuỗi công cụ. Xem [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Tài liệu này được tạo bằng Claude (Anthropic) và được duy trì bởi VictorGabriel7Dev. Chúng tôi hoan nghênh các chỉnh sửa và cải tiến, xem [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · Türkçe · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Yapay zeka ajanları

Bu külliyat, yalnızca insanlar tarafından okunmak için değil, programlar ve ajanlar tarafından tüketilmek üzere oluşturulmuştur. Bu sayfa veri sözleşmesidir.

## Ne elde edersiniz

- Depo kökünde **`index.json`**: her cihazı kanallarına eşleyen, her kanalın son derlemeleri ve en yenisinin parmak izi alanlarıyla birlikte makine tarafından okunabilir bir manifest. Bu, giriş noktasıdır. Önce bunu okuyun.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: tam olarak bir cihaz ve derleme için tam, birleştirilmiş `build.prop`. Düz `key=value` satırları, özellik başına bir satır.
- `build-YYYYMMDD` etiketli **tarihli sürümler**: o dalganın `.prop` dosyaları ayrı ayrı eklenmiş, artı `index.json`. Her dalgadan haberdar olmak için sürümleri izleyin.

## `index.json` yapısı

`devices`, her kod adını donanım meta verilerine (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) ve bir `channels` eşlemesine eşler. Her kanal (stable için `release`, `beta`, `canary`), en yeni derlemesinin alanlarını ve son derlemeleri en yeniden başlayarak içeren bir `builds` listesini taşır:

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

Alan adları kararlıdır. Zaman içinde yeni alanlar eklenebilir, ancak mevcut olanlar yeniden adlandırılmaz. Bir `.prop` dosyasını bulmak için `latest` alanını (veya herhangi bir `builds[].prop`) kullanın, yolu elle yeniden oluşturmayın. Değeri olmayan alanlar atlanır.

Hâlâ depoda bulunan eski tam derlemeler, kanalın `archive` alanında incremental numarasıyla listelenir ve bu alan yalnızca böyle derlemeler varsa bulunur. Cihaz ve incremental tek bir kanaldaki tek bir derlemeyi belirler, bu yüzden bir derlemenin hangi kanala ait olduğunu öğrenmek için incremental değerini `builds` ve `archive` içinde arayın. Kanalı derleme kimliğinden tahmin etmeyin.

## `.prop` yapısı

Her `.prop`, o derleme için **her bölümden** (system, system_ext, product, vendor, odm ve `_dlkm` imajları) birleştirilmiş **tam** özellik kümesidir, artı verified-boot hash'i `ro.boot.vbmeta.digest`. Düz bir özellikler dosyasıdır: `key=value`, satır başına bir tane, yorumlar `#` ile başlar. Standart bir Android `build.prop` olarak ayrıştırın.

## Nasıl tüketilir

1. `index.json` dosyasını depodan raw olarak getirin.
2. İhtiyaç duyduğunuz cihaz ve kanalı seçin, `latest` (veya herhangi bir `builds[].prop`) değerini okuyun.
3. O `.prop` dosyasını depodan raw olarak getirin.
4. `key=value` satırlarını ayrıştırın, yorum satırlarını yok sayın.
5. Getirdiğiniz içeriğe güvenmek için `main` dalındaki `<path>.sig` konumundaki ayrık imzasını doğrulayın, bkz. [DATA-FORMAT](DATA-FORMAT.md).

Her zaman en güncel veriler için `raw` içeriği `main` dalından getirin. Sabitlenmiş, belirli bir zamandaki anlık görüntü için `raw` içeriği bir sürümün etiketinden getirin: bu etiket, o dalga itibarıyla arşivin tamamını içerir.

## Ajan olarak katkıda bulunmak

Ajan ve otomasyon katkıcıları, memnuniyetle karşılanır ve insanlarla aynı inceleme ölçütüne tabidir. `.prop` veya `index.json` dosyalarını elle düzenlemeyin (bunlar yeniden oluşturulur). Bunun yerine araç zinciri değişiklikleri önerin. Bkz. [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Bu belgeler Claude (Anthropic) ile oluşturulmuş olup VictorGabriel7Dev tarafından yürütülmektedir. Düzeltmeler ve iyileştirmeler memnuniyetle karşılanır, bkz. [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · Türkçe · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Güvenlik Politikası

## Kapsam

**Pixel Prop Builder**, **herkese açık** verilerin, yani Google'ın resmi fabrika ve OTA imajlarında yayımladığı `build.prop` özelliklerinin bir arşividir ve bunları çıkaran araç zincirini de içerir. Depo hiçbir gizli bilgi, kimlik bilgisi veya özel veri içermez ve `.prop` dosyaları yalnızca herkese açık cihaz özelliklerini içerir.

Bu nedenle güvenlikle ilgili sorunlar **araç zinciri** (çıkarma betikleri ve iş akışı) ile sınırlıdır, örneğin:

- çıkarma sırasında güvenilmeyen kod çalıştırabilecek bir bağımlılık veya imaj işleme adımı
- bir token sızdırabilecek veya istenmeyen bir şey yayımlayabilecek bir iş akışı yanlış yapılandırması
- `requirements.sh` veya alt modül(ler)deki bir tedarik zinciri sorunu
- imzası `keyring/` içindeki anahtarla doğrulanamayan imzalı bir dosya (`index.json` veya bir `.prop`)

## Bildirme

Lütfen herkese açık bir issue açmak yerine özel olarak bildirin:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Ne bulduğunuzu, nasıl yeniden üretileceğini ve etkisini ekleyin. Bir onay alacaksınız ve sorun giderildikten sonra, isterseniz değişiklik günlüğünde adınıza yer verilecektir.

## Kapsam dışı

- `.prop` verisinin kendi içeriği (bu, herkese açık Google verisidir).
- Eksik veya güncelliğini yitirmiş cihazlar, bu normal bir issue'dur, güvenlik raporu değil.

<!-- doc-footer -->

---

> _Bu belgeler Claude (Anthropic) ile oluşturulmuş olup VictorGabriel7Dev tarafından yürütülmektedir. Düzeltmeler ve iyileştirmeler memnuniyetle karşılanır, bkz. [CONTRIBUTING.md](CONTRIBUTING.md)._

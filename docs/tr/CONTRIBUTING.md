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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · Türkçe · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Katkıda bulunma

**Pixel Prop Builder** projesine gösterdiğiniz ilgi için teşekkürler. Bu depo, gerçek Pixel `build.prop` verilerinin otomatik güncellenen bir arşividir, artı bunu çıkaran küçük araç zinciri. Katkılar, hem insanlardan hem de ajanlardan memnuniyetle karşılanır.

## Bu proje nedir

`.prop` dosyaları ve `index.json`, bu depodaki betikler ve `.github/workflows/build.yml` tarafından Google'ın resmi fabrika ve OTA imajlarından **oluşturulur**. Elle yazılmazlar. Ardışık düzen, külliyatı otomatik olarak güncel tutar ve her dalga için tarihli bir sürüm (`build-YYYYMMDD`) oluşturur.

## Nasıl yardımcı olunur

- **Bir cihaz eksik, yanlış veya eski mi?** Cihaz kod adı ve kanalı (stable/beta/canary) ile bir issue açın. Arşiv, Google'ın gerçekte yayımladıklarını izler, bu nedenle bir cihaz yalnızca bir imaj mevcut olduğunda görünür.
- **Araç zincirini geliştirin.** `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` veya `gen_index.py` dosyalarına yapılan düzeltmeler memnuniyetle karşılanır: daha iyi paket yöneticisi kapsamı, daha sağlam imaj işleme, daha anlaşılır hatalar.
- **Çeviriler.** README 22 dilde ve belgeler `docs/<lang>/` içinde gelir. Bir çeviriyi İngilizce kaynağa sadık tutun ve bağlantı hedeflerine, koda veya yollara dokunmayın.

## Kurallar

- **`.prop` dosyalarını veya `index.json` dosyasını elle düzenlemeyin.** Bunlar yeniden oluşturulur. Elle yapılan bir düzenleme bir sonraki dalgada üzerine yazılır. Bunun yerine çıkarıcıyı düzeltin.
- Kod, yorumlar ve commit mesajları için **İngilizce**.
- Betiklerin zaten çalıştığı şekilde, çıkarmayı **düşük bellekli ve deterministik** tutun (her seferinde bir bölüm).
- Bir araç zinciri değişikliğini bir PR açmadan önce doğrulamak için `./requirements.sh` çalıştırın, ardından çıkarmayı yerel olarak yapın.

## Yapay zeka ve ajanlar

Ajan katkıcıları, insanlarla aynı inceleme ölçütüne tabi tutularak memnuniyetle karşılanır. `index.json` makine tarafından okunabilir bir sözleşmedir ve her `.prop` düz bir anahtar/değer dosyasıdır. Veri sözleşmesi için [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) dosyasına bakın.

## Lisans

Katkıda bulunarak, katkınızın projenin **GNU GPL-3.0-or-later** lisansı altında lisanslandığını kabul edersiniz.

<!-- doc-footer -->

---

> _Bu belgeler Claude (Anthropic) ile oluşturulmuş olup VictorGabriel7Dev tarafından yürütülmektedir. Düzeltmeler ve iyileştirmeler memnuniyetle karşılanır, bkz. [CONTRIBUTING.md](CONTRIBUTING.md)._

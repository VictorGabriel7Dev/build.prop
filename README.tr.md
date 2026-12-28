<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  gerçek Pixel build.prop verilerinin göz atılabilir, otomatik güncellenen arşivi
   Doğrudan Google'ın resmi fabrika ve OTA imajlarından: tam, tüm bölümler, vbmeta.digest ile.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · Türkçe · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Google'ın resmi imajlarından doğrudan alınan, gerçek Pixel `build.prop` verilerinin göz atılabilir, otomatik güncellenen bir arşivi*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Her yeni Pixel için **her kanalın son derlemelerinin** (stable, beta ve canary) sürümlenmiş bir arşivi. Doğrudan Google'ın resmi fabrika ve OTA imajlarından çıkarılır. Her girdi, **her bölümden** (system, system_ext, product, vendor, odm ve `_dlkm` imajları) birleştirilmiş **tam** `build.prop` dosyasıdır ve **`ro.boot.vbmeta.digest`** (verified boot hash) değerini taşır. Her şey depoda saklanır, makine tarafından okunabilir bir `index.json` içinde indekslenir ve sürüm varlıkları olarak yayımlanır. Hiçbir araç gerekmez.

## Verileri edinin

Üç yol, kuruluma gerek yok:

- **Depoya göz atın**, [`<codename>/`](.) dizinini açın ve bir dosya seçin. Kanala göre adlandırma:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, her cihazı, kanalı ve en son derlemeyi eşleyen, makine tarafından okunabilir bir manifesto, `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` ve `vbmeta_digest` ile. Otomasyon ve araçlar için idealdir.
- **Releases**, her `.prop` en son [sürüme](https://github.com/VictorGabriel7Dev/build.prop/releases) ayrı ayrı eklenir (artı `index.json`) (`build-YYYYMMDD` etiketli).

**Doğrulayın:** `index.json` ve listelediği her `.prop` ayrı bir Ed25519 imzasıyla (`<path>.sig`) birlikte gelir, `keyring/` içindeki açık anahtara karşı doğrulanabilir, böylece veriler kendi kendini doğrular.

Her `.prop`, tam olarak o cihaz ve derleme için eksiksiz, düzenlenmiş özellikler kümesidir, tüm bölümler, artı `ro.boot.vbmeta.digest`.

## İçeriği

- **Her yeni Pixel cihazı** (Pixel 6 ve sonrası).
- **Cihaz başına üç kanal**, stable, beta ve canary, her birinin en son derlemeleri (Google'ın gerçekte yayımladıklarına bağlıdır. Bazı yepyeni cihazlarda canary'de hâlâ yalnızca bir veya iki derleme bulunur).
- **Tam `build.prop`** her derleme için (~300-390 özellik), tüm bölümlerden birleştirilmiş.
- **`vbmeta.digest`** (verified boot hash) özelliklerin yanında saklanır.

## Kendiniz derleyin

Bir `.prop` dosyasını indirmek yerine yerel olarak çıkarmak için, Unix benzeri bir ortama (Bash ile Linux veya macOS) ve ayrıca `p7zip-full`, `e2fsprogs`, `erofs-utils`, `lz4`, `cpio`, `dos2unix`, `aria2`, `curl`, `xxd`, `jq` ve `payload_dumper` ile Python ≥3.8 sürümüne ihtiyacınız vardır. `requirements.sh` bağımlılıkları çoğu paket yöneticisinde kurar (apt, pacman, dnf, yum, zypper, apk, xbps, brew, Termux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

Desteklenen cihazlar, [Google Android Images](https://developers.google.com/android/images) ve [Beta OTA sayfalarındaki](https://developer.android.com/about/versions/17/download-ota) fabrika ve OTA imajlarıdır. Çıkarma işlemi her payload bölümünü teker teker okur (düşük bellek) ve EROFS, ext4, sparse ve boot/init_boot imajlarını işler.

## Otomasyon

Arşiv otomatik olarak güncel kalır: Google yeni derlemeler yayımladıkça bunlar çıkarılır (tam, tüm bölümler, `vbmeta.digest` ile), yeni `.prop` dosyaları `<codename>/` altına commit edilir, `index.json` yenilenir ve tarihli bir sürüm (`build-YYYYMMDD`) oluşturulur. Böylece izleyiciler her dalgadan haberdar edilir.

İşlem hattı `.github/workflows/build.yml` dosyasıdır. Seçilen cihazlar ve kanallar için istek üzerine de (`workflow_dispatch`) çalıştırılabilir.

## Yapay zeka ajanları

Bu külliyat, yalnızca insanlar tarafından okunmak için değil, programlar ve ajanlar tarafından tüketilmek üzere oluşturulmuştur. `index.json`, makine tarafından okunabilir bir sözleşmedir (cihaz, kanal, en son derleme, anahtar parmak izi alanlarıyla), her `.prop` düz bir anahtar/değer dosyasıdır ve tarihli sürümler her `.prop` dosyasını ayrı ayrı ekler. Ajan ve otomasyon katkıcıları, insanlarla aynı inceleme ölçütüne tabi tutularak memnuniyetle karşılanır. Veri sözleşmesi ve bunu nasıl tüketeceğiniz için [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) dosyasına bakın.

## Belgeler

Tüm belgeler, her dil için bir sayfa olmak üzere [Wiki](../../wiki) içinde yer alır. Veri biçimini, külliyatın dosya yapısını ve ajan sözleşmesini kapsar.

- [Yapay zeka ajanları](docs/AI-AGENTS.md), programlar ve ajanlar için veri sözleşmesi.
- [Veri biçimi](docs/DATA-FORMAT.md), her `.prop` ve `index.json` alanının ne anlama geldiği.
- [Dosya yapısı](docs/FILE-STRUCTURE.md), külliyatın ve deponun nasıl düzenlendiği.

## Teşekkürler

Bu proje, OTA'dan prop'a çıkarma ardışık düzenine öncülük eden **[@T3SL4](https://github.com/0x11DFE)** tarafından geliştirilen **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** projesinin bir çatalıdır. Orijinal çalışmanın tüm övgüsü yazarına aittir.

## Ayrıca bakınız

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: Telegram'ı küçük bir Go CLI üzerinden nesne deposu olarak kullanın.

## İletişim

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Ticari markalar

Android, Pixel ve Google, Google LLC'nin ticari markalarıdır. Bu proje, herkese açık verilerin bağımsız bir arşividir ve Google ile bağlantılı değildir, Google tarafından onaylanmamış veya desteklenmemiştir.

## Lisans

**GNU GPL-3.0-or-later**, bkz. [LICENSE](LICENSE). Copyleft: değiştirilmiş bir sürümü dağıtan herkes, kaynağını aynı koşullar altında sunmak zorundadır.

## Etiketler

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

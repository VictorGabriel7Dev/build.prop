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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · Türkçe · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Veri biçimi

Külliyatın her parçasının ne anlama geldiği.

## `.prop` dosyaları

Her `<codename>/<codename>[_<channel>]_<incremental>.prop`, tam olarak bir cihaz ve derleme için standart Android özellikler biçiminde **tam** `build.prop` dosyasıdır:

- `key=value`, satır başına bir özellik.
- `#` ile başlayan satırlar yorumdur (yalnızca başlık afişi).
- Özellikler **her bölümden birleştirilir**: system, system_ext, product, vendor, odm ve `_dlkm` imajları. Gerçek bir cihaz `build.prop` dosyasını bunların hepsinden oluşturur. Külliyat bu oluşturulmuş görünümü yeniden üretir.
- Verified-boot hash'i, özelliklerin yanında **`ro.boot.vbmeta.digest`** olarak dahil edilir (cihazın `vbmeta` değerinin küçük harfli onaltılık SHA-256 değeri). Her tam derlemede bulunur.
- Sayı tipik olarak derleme başına ~300-390 özelliktir. Bir bölümü eksik olan veya 250'den az özellik içeren dosya, eksik bir çıkarma işleminin sonucudur: depoda tutulur ancak `index.json` içinde listelenmez.

Kanal dosya adında kodlanmıştır: ek yok = stable (`index.json` içindeki `release` kanalı), `_beta_` = beta, `_canary_` = canary. `<incremental>`, Google'ın derleme incremental numarasıdır.

## `index.json`

Depo kökünde makine tarafından okunabilir bir manifest. İki üst düzey alan: `generated`, manifestin oluşturulduğu UTC zaman damgası (`YYYY-MM-DDTHH:MM:SSZ`) ve `devices`, anahtarları kod adları olan bir nesne (kod adları sıralı). Her kod adı donanım meta verilerini (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) ve bir `channels` eşlemesi taşır. Her kanal (`release`, `beta`, `canary`) en yeni derlemesini tanımlar ve son derlemeleri listeler:

| Alan | Anlamı |
|---|---|
| `model` | Pazarlama adı (ör. `Pixel 8a`). Cihaz düzeyi. |
| `soc` | Yonga üzerinde sistem. Cihaz düzeyi. |
| `first_api_level` | `ro.product.first_api_level` (cihazın piyasaya çıktığı API). Cihaz düzeyi. |
| `vbmeta_public_key_digest` | Cihazın `vbmeta` imajını doğrulayan genel anahtarın SHA-256 değeri, tüm kanallarda aynıdır. Android 16'dan itibaren bootloader bu özeti `ro.boot.vbmeta.public_key_digest` olarak sunar, bu yüzden `.prop` dosyalarında yer almaz. Cihaz düzeyi. |
| `latest` | Kanalın en yeni `.prop` dosyasının depoya göreli yolu. `builds[0].prop` ile aynıdır. |
| `build` | En yeni derlemenin derleme kimliği (ör. `BP31.250610.004`). |
| `incremental` | En yeni derlemenin incremental numarası. |
| `security_patch` | En yeni derlemenin `ro.build.version.security_patch` değeri. |
| `android` | En yeni derlemenin Android sürümü. |
| `vbmeta_digest` | En yeni derlemenin `ro.boot.vbmeta.digest` değeri. |
| `source` | Commit edilen külliyatı üreten işlem hattı (`ci` veya `seed`). |
| `builds` | Kanalın son derlemeleri, en yenisi önce (en fazla 8). Her giriş: `prop` (depoya göreli `.prop` yolu), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Kanalın hâlâ depoda bulunan eski tam derlemelerinin incremental numaraları, en yeniden eskiye. Yalnızca böyle derlemeler varsa bulunur. Cihaz ve incremental tek bir kanaldaki tek bir derlemeyi belirler, bu yüzden kanalı tahmin etmek yerine derlemeyi burada veya `builds` içinde arayın. |

Mevcut alan adları kararlıdır. Yeni alanlar eklenebilir, hiçbiri yeniden adlandırılmaz. Kaynak derlemede değeri olmayan alan atlanır, bu nedenle `prop` ve `incremental` dışındaki tüm derleme alanlarını isteğe bağlı kabul edin.

## Sürümler

Her veri dalgası, `build-YYYYMMDD` (aynı gündeki ikinci dalga `.2` alır) etiketli bir sürümdür. O dalganın `.prop` dosyaları ayrı ayrı eklenir, artı `index.json`. Tüm arşivin sabitlenmiş bir anlık görüntüsü için sürümün etiketini kullanın. Her zaman en güncel veriler için `main` dalındaki `raw` içeriği kullanın.

## İmzalar

`index.json` dosyasının ve onun `builds` listelerinde yer alan her `.prop` dosyasının yanında `<path>.sig` konumunda ayrık bir imza bulunur: tek satır, `fp-victorgabriel7dev-buildprop-v1:<base64>`. Buradaki base64, dosyanın baytları üzerindeki küçük harfli hex SHA-256 değerine ait bir Ed25519 imzasıdır. Genel anahtar ham olarak (32 bayt) `keyring/fp-victorgabriel7dev-buildprop-v1.pub` konumunda yayımlanır, böylece veriler bağımsız olarak doğrulanabilir: dosyanın SHA-256 hex değerini yeniden hesaplayın, `.sig` değerini base64'ten çözün ve herhangi bir Ed25519 doğrulayıcısıyla o anahtara karşı denetleyin. İmzaları zorunlu kılan bir tüketici, her dosyanın yanındaki `<path>.sig` dosyasını alır ve bir uyumsuzlukta veya eksik imzada dosyayı reddeder. Yalnızca `archive` içinde listelenen derlemelerin imzası olmayabilir ve sürüm varlıkları `.sig` dosyaları olmadan yayımlanır. Her veri dalgasından sonra yeni imzalar kısa süre içinde `main` dalında yayımlanır: oradaki bir imza güncel değilse veya eksikse dosyayı doğrulamadan kabul etmek yerine daha sonra yeniden deneyin. Sürümün etiketi bu imzalardan önce oluşturulur ve hiçbir zaman değişmez: oradaki `index.json` doğrulanmaz, oradan alınan bir `.prop` ise `main` dalındaki `.sig` dosyasına karşı denetlenir. Dosya sonradan düzeltildiği için bu denetim başarısız olursa `main` dalındaki kopyayı kullanın.

## Doğruluk kaynağı

Her şey Google'ın resmi fabrika ve OTA imajlarından çıkarılır ([Google Android Images](https://developers.google.com/android/images), [Beta OTA sayfaları](https://developer.android.com/about/versions/18/download-ota)). Hiçbir şey elle yazılmaz. Nasıl düzenlendiği için [FILE-STRUCTURE](FILE-STRUCTURE.md) ve tüketim sözleşmesi için [AI-AGENTS](AI-AGENTS.md) dosyalarına bakın.

<!-- doc-footer -->

---

> _Bu belgeler Claude (Anthropic) ile oluşturulmuş olup VictorGabriel7Dev tarafından yürütülmektedir. Düzeltmeler ve iyileştirmeler memnuniyetle karşılanır, bkz. [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · Bahasa Indonesia · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Format data

Arti setiap bagian dari korpus.

## File `.prop`

Setiap `<codename>/<codename>[_<channel>]_<incremental>.prop` adalah `build.prop` **lengkap** untuk satu perangkat dan build yang persis, dalam format properti Android standar:

- `key=value`, satu properti per baris.
- Baris yang diawali dengan `#` adalah komentar (hanya banner header).
- Properti **digabungkan dari setiap partisi**: system, system_ext, product, vendor, odm dan image `_dlkm`. Perangkat nyata menyusun `build.prop` dari semua ini. Korpus mereproduksi tampilan tergabung tersebut.
- Hash verified-boot disertakan sebagai **`ro.boot.vbmeta.digest`** (SHA-256 heksadesimal huruf kecil dari `vbmeta` perangkat), bersama dengan properti. Setiap build lengkap memilikinya.
- Jumlahnya biasanya ~300-390 properti per build. File yang kekurangan sebuah partisi atau memiliki kurang dari 250 properti adalah ekstraksi yang tidak lengkap, disimpan di repositori tetapi tidak dicantumkan dalam `index.json`.

Channel dikodekan dalam nama file: tanpa infix = stable (channel `release` di `index.json`), `_beta_` = beta, `_canary_` = canary. `<incremental>` adalah nomor build incremental dari Google.

## `index.json`

Manifes yang dapat dibaca mesin di root repositori. Dua field tingkat atas: `generated`, stempel waktu UTC saat manifes dibuat (`YYYY-MM-DDTHH:MM:SSZ`), dan `devices`, sebuah objek dengan codename sebagai kunci (codename terurut). Setiap codename membawa metadata perangkat keras (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) dan sebuah map `channels`. Setiap channel (`release`, `beta`, `canary`) mendeskripsikan build terbarunya dan mencantumkan build terkini:

| Field | Arti |
|---|---|
| `model` | Nama pemasaran (mis. `Pixel 8a`). Tingkat perangkat. |
| `soc` | System-on-chip. Tingkat perangkat. |
| `first_api_level` | `ro.product.first_api_level` (API saat perangkat diluncurkan). Tingkat perangkat. |
| `vbmeta_public_key_digest` | SHA-256 dari kunci publik yang memverifikasi `vbmeta` perangkat, sama di semua channel. Mulai Android 16, bootloader menampilkan digest ini sebagai `ro.boot.vbmeta.public_key_digest`, jadi nilai ini bukan bagian dari file `.prop`. Tingkat perangkat. |
| `latest` | Path relatif-repo ke `.prop` terbaru dari channel. Sama dengan `builds[0].prop`. |
| `build` | Build ID dari build terbaru (mis. `BP31.250610.004`). |
| `incremental` | Nomor build incremental dari build terbaru. |
| `security_patch` | `ro.build.version.security_patch` dari build terbaru. |
| `android` | Versi Android dari build terbaru. |
| `vbmeta_digest` | `ro.boot.vbmeta.digest` dari build terbaru. |
| `source` | Pipeline yang menghasilkan korpus yang di-commit (`ci` atau `seed`). |
| `builds` | Build terkini dari channel, terbaru lebih dulu (hingga 8). Setiap entri: `prop` (path `.prop` relatif-repo), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Nomor incremental dari build lengkap yang lebih lama di channel yang masih ada di repositori, dari yang terbaru. Hanya ada jika memang tersedia. Perangkat dan incremental menunjuk tepat satu build di satu channel, jadi cari build di sini atau di `builds`, jangan menebak channel-nya. |

Nama field yang ada stabil. Field baru mungkin ditambahkan, tidak ada yang diganti namanya. Field yang tidak memiliki nilai di build sumber dihilangkan, jadi anggap semua field sebuah build opsional kecuali `prop` dan `incremental`.

## Rilis

Setiap gelombang data adalah rilis dengan tag `build-YYYYMMDD` (gelombang kedua pada hari yang sama mendapat `.2`), dengan file `.prop` dari gelombang tersebut dilampirkan secara individual plus `index.json`. Untuk snapshot tersemat dari seluruh arsip, gunakan tag rilis. Untuk data yang selalu terbaru, gunakan `raw` dari branch `main`.

## Tanda tangan

`index.json` dan setiap `.prop` yang tercantum dalam `builds`-nya memiliki tanda tangan terpisah di sampingnya pada `<path>.sig`: satu baris, `fp-victorgabriel7dev-buildprop-v1:<base64>`, di mana base64 adalah tanda tangan Ed25519 atas SHA-256 hex huruf kecil dari byte file. Kunci publik dipublikasikan mentah (32 byte) di `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, sehingga feed dapat diverifikasi secara independen: hitung ulang SHA-256 hex file, dekode `.sig` dari base64, dan periksa terhadap kunci tersebut dengan verifier Ed25519 apa pun. Konsumen yang menegakkan tanda tangan mengambil `<path>.sig` di samping setiap file dan menolaknya saat terjadi ketidakcocokan atau tanda tangan yang hilang. Build yang hanya tercantum di `archive` mungkin tidak memiliki tanda tangan, dan aset rilis tidak disertai file `.sig`. Setelah setiap gelombang data, tanda tangan baru menyusul tidak lama kemudian di `main`: jika tanda tangan di sana usang atau tidak ada, coba lagi nanti dan jangan menerima file tanpa verifikasi. Tag rilis dibuat sebelum tanda tangan tersebut dan tidak pernah berubah: `index.json` di sana tidak lolos verifikasi, dan `.prop` yang diambil dari tag itu diperiksa terhadap `.sig`-nya di `main`. Jika pemeriksaan itu gagal karena file tersebut dikoreksi kemudian, gunakan salinan di `main`.

## Sumber kebenaran

Semuanya diekstrak dari image factory dan OTA resmi Google ([Google Android Images](https://developers.google.com/android/images), [halaman Beta OTA](https://developer.android.com/about/versions/18/download-ota)). Tidak ada yang ditulis tangan. Lihat [FILE-STRUCTURE](FILE-STRUCTURE.md) untuk cara penataannya dan [AI-AGENTS](AI-AGENTS.md) untuk kontrak konsumsinya.

<!-- doc-footer -->

---

> _Dokumentasi ini dibuat dengan Claude (Anthropic) dan dikelola oleh VictorGabriel7Dev. Koreksi dan perbaikan dipersilakan, lihat [CONTRIBUTING.md](CONTRIBUTING.md)._

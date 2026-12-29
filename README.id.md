<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  arsip data build.prop Pixel asli yang dapat dijelajahi dan diperbarui otomatis
   Langsung dari image factory dan OTA resmi Google: lengkap, semua partisi, dengan vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · Bahasa Indonesia · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Arsip data `build.prop` Pixel asli yang dapat dijelajahi dan diperbarui otomatis, langsung dari image resmi Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Arsip berversi dari **build terbaru setiap channel** (stable, beta dan canary) untuk setiap Pixel terbaru, diekstrak langsung dari image factory dan OTA resmi Google. Setiap entri adalah `build.prop` **lengkap**, digabungkan dari **setiap partisi** (system, system_ext, product, vendor, odm dan image `_dlkm`), serta memuat **`ro.boot.vbmeta.digest`** (verified boot hash). Semuanya disimpan di repositori, diindeks dalam `index.json` yang dapat dibaca mesin, dan dipublikasikan sebagai aset rilis. Tanpa perlu alat apa pun.

## Dapatkan data

Tiga cara, tanpa pengaturan:

- **Jelajahi repositori**, buka [`<codename>/`](.) dan pilih sebuah file. Penamaan menurut channel:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, manifes yang dapat dibaca mesin yang memetakan setiap perangkat dan channel ke build terbarunya, dengan `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` dan `vbmeta_digest`. Ideal untuk otomatisasi dan perkakas.
- **Releases**, setiap gelombang data adalah [rilis](https://github.com/VictorGabriel7Dev/build.prop/releases) dengan tag `build-YYYYMMDD`, dengan file `.prop` dari gelombang tersebut dilampirkan secara individual, plus `index.json`.

**Verifikasi:** di repositori, `index.json` dan setiap `.prop` yang tercantum dalam `builds`-nya memiliki tanda tangan Ed25519 terpisah (`<path>.sig`), yang dapat diperiksa terhadap kunci publik di `keyring/`, sehingga data dapat diverifikasi secara independen.

Setiap `.prop` adalah kumpulan properti yang lengkap dan terorganisir untuk perangkat dan build persis tersebut, semua partisi, plus `ro.boot.vbmeta.digest`.

## Apa isinya

- **Setiap perangkat Pixel terbaru** (Pixel 6 dan yang lebih baru).
- **Tiga channel per perangkat**, stable, beta dan canary, build terbaru dari masing-masing, bergantung pada apa yang benar-benar dipublikasikan Google. Beberapa perangkat yang sangat baru masih hanya memiliki satu atau dua build di canary.
- **`build.prop` lengkap** per build (~300-390 properti), digabungkan dari semua partisi.
- **`vbmeta.digest`** (verified boot hash) disimpan bersama properti.

## Bangun sendiri

Untuk mengekstrak sebuah `.prop` secara lokal alih-alih mengunduhnya, Anda memerlukan Linux dengan Bash dan Python 3.9 atau yang lebih baru. `requirements.sh` memasang semua yang lain (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` dan beberapa alat umum) dengan manajer paket distribusi Anda.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` menerima satu atau beberapa codename yang dipisahkan koma, `--tracks` menerima `stable`, `beta` dan `canary` dalam kombinasi apa pun, dan `--per-track` menentukan berapa banyak build terkini dari masing-masing. Perangkat yang didukung adalah yang memiliki image factory atau OTA di [Google Android Images](https://developers.google.com/android/images) dan [halaman Beta OTA](https://developer.android.com/about/versions/18/download-ota). Setiap build adalah unduhan beberapa gigabita. Image EROFS, ext4, sparse dan `super.img` ditangani.

## Otomatisasi

Arsip tetap mutakhir secara otomatis. Saat Google mempublikasikan build baru, build tersebut diekstrak (lengkap, semua partisi, dengan `vbmeta.digest`), `.prop` baru di-commit di bawah `<codename>/`, `index.json` diperbarui, dan sebuah rilis bertanggal (`build-YYYYMMDD`) dibuat sehingga para pemantau diberi tahu tentang setiap gelombang.

Pipeline-nya adalah `.github/workflows/build.yml`. Pipeline ini juga dapat dijalankan sesuai permintaan (`workflow_dispatch`) untuk perangkat dan channel tertentu.

## Agen AI

Korpus ini dibangun untuk dikonsumsi oleh program dan agen, bukan hanya dibaca oleh manusia. `index.json` adalah kontrak yang dapat dibaca mesin (perangkat, channel, build terbaru, dengan field sidik jari utamanya), setiap `.prop` adalah file key/value biasa, dan setiap rilis bertanggal melampirkan file `.prop` dari gelombangnya secara individual. Kontributor agen dan otomatisasi diterima, dengan standar tinjauan yang sama seperti manusia. Lihat [`docs/AI-AGENTS.md`](docs/id/AI-AGENTS.md) untuk kontrak data dan cara mengonsumsinya.

## Dokumentasi

Dokumentasi lengkap tersedia di [Wiki](../../wiki), satu halaman per bahasa. Mencakup format data, struktur file korpus dan kontrak agen.

- [Agen AI](docs/id/AI-AGENTS.md), kontrak data untuk program dan agen.
- [Format data](docs/id/DATA-FORMAT.md), arti setiap field `.prop` dan `index.json`.
- [Struktur file](docs/id/FILE-STRUCTURE.md), bagaimana korpus dan repositori ditata.

## Ucapan Terima Kasih

Proyek ini adalah fork dari **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** oleh **[@T3SL4](https://github.com/0x11DFE)**, yang memelopori pipeline ekstraksi OTA-ke-prop. Seluruh penghargaan atas karya aslinya diberikan kepada penulisnya.

## Lihat juga

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: gunakan Telegram sebagai penyimpanan objek dari sebuah Go CLI mungil.

## Kontak

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Merek Dagang

Android, Pixel dan Google adalah merek dagang dari Google LLC. Proyek ini adalah arsip independen atas data yang tersedia untuk umum dan tidak berafiliasi dengan, didukung oleh, atau disponsori oleh Google.

## Lisensi

**GNU GPL-3.0-or-later**, lihat [LICENSE](LICENSE). Copyleft: siapa pun yang mendistribusikan versi yang dimodifikasi harus menawarkan sumbernya dengan ketentuan yang sama.

## Tag

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

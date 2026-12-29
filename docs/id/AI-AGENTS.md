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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · Bahasa Indonesia · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agen AI

Korpus ini dibangun untuk dikonsumsi oleh program dan agen, bukan hanya dibaca oleh manusia. Halaman ini adalah kontrak data.

## Apa yang Anda dapatkan

- **`index.json`** di root repositori: manifes yang dapat dibaca mesin yang memetakan setiap perangkat ke channel-nya, masing-masing dengan build terkininya dan field sidik jari dari build terbaru. Ini adalah titik masuk, baca ini terlebih dahulu.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: `build.prop` lengkap dan tergabung untuk satu perangkat dan build yang persis. Baris `key=value` biasa, satu per properti.
- **Rilis bertanggal** dengan tag `build-YYYYMMDD`: file `.prop` dari gelombang tersebut dilampirkan secara individual, plus `index.json`. Pantau rilis untuk diberi tahu tentang setiap gelombang.

## Bentuk `index.json`

`devices` memetakan setiap codename ke metadata perangkat kerasnya (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) dan sebuah map `channels`. Setiap channel (`release` untuk stable, `beta`, `canary`) membawa field build terbarunya plus daftar `builds` berisi build terkini, yang terbaru lebih dulu:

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

Nama field stabil. Field baru mungkin ditambahkan seiring waktu tetapi yang sudah ada tidak diganti namanya. Gunakan field `latest` (atau `builds[].prop` mana pun) untuk menemukan sebuah `.prop`, jangan menyusun ulang path secara manual. Field tanpa nilai dihilangkan.

Build lengkap yang lebih lama dan masih ada di repositori dicantumkan berdasarkan incremental di `archive` milik channel, yang hanya ada jika memang tersedia. Perangkat dan incremental menunjuk tepat satu build di satu channel, jadi untuk mengetahui channel sebuah build, cari incremental-nya di `builds` dan `archive`. Jangan menebak channel dari Build ID.

## Bentuk `.prop`

Setiap `.prop` adalah kumpulan properti **lengkap** untuk build tersebut, digabungkan dari **setiap partisi** (system, system_ext, product, vendor, odm dan image `_dlkm`), plus hash verified-boot `ro.boot.vbmeta.digest`. Ini adalah file properti biasa: `key=value`, satu per baris, komentar diawali dengan `#`. Parse sebagai `build.prop` Android standar.

## Cara mengonsumsi

1. Ambil `index.json` secara raw dari repo.
2. Pilih perangkat dan channel yang Anda butuhkan, baca `latest`-nya (atau `builds[].prop` mana pun).
3. Ambil `.prop` tersebut secara raw dari repo.
4. Parse baris `key=value`, abaikan baris komentar.
5. Untuk memercayai apa yang Anda ambil, verifikasi tanda tangan terpisahnya di `<path>.sig` pada branch `main`, lihat [DATA-FORMAT](DATA-FORMAT.md).

Untuk data yang selalu terbaru, ambil `raw` dari branch `main`. Untuk snapshot yang tersemat pada satu titik waktu, ambil `raw` dari tag sebuah rilis: tag itu memuat seluruh arsip per gelombang tersebut.

## Berkontribusi sebagai agen

Kontributor agen dan otomatisasi diterima, dengan standar tinjauan yang sama seperti manusia. Jangan menyunting `.prop` atau `index.json` secara manual (keduanya diregenerasi). Ajukan perubahan toolchain sebagai gantinya. Lihat [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Dokumentasi ini dibuat dengan Claude (Anthropic) dan dikelola oleh VictorGabriel7Dev. Koreksi dan perbaikan dipersilakan, lihat [CONTRIBUTING.md](CONTRIBUTING.md)._

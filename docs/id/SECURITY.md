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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · Bahasa Indonesia · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Kebijakan Keamanan

## Cakupan

**Pixel Prop Builder** adalah arsip data **publik**, yaitu properti `build.prop` yang dipublikasikan oleh Google dalam image factory dan OTA resminya, ditambah toolchain yang mengekstraknya. Repositori ini tidak menyimpan rahasia, kredensial atau data pribadi, dan file `.prop` hanya berisi properti perangkat yang tersedia untuk umum.

Oleh karena itu, masalah yang relevan dengan keamanan terbatas pada **toolchain** (skrip ekstraksi dan workflow), misalnya:

- sebuah dependensi atau langkah penanganan image yang dapat menjalankan kode tidak tepercaya selama ekstraksi
- kesalahan konfigurasi workflow yang dapat membocorkan token atau mempublikasikan sesuatu yang tidak diinginkan
- kekhawatiran supply-chain pada `requirements.sh` atau submodule
- file bertanda tangan (`index.json` atau sebuah `.prop`) yang tanda tangannya gagal diverifikasi dengan kunci di `keyring/`

## Pelaporan

Harap laporkan secara privat alih-alih membuka issue publik:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Sertakan apa yang Anda temukan, cara mereproduksinya, dan dampaknya. Anda akan mendapatkan konfirmasi penerimaan dan, setelah ditangani, kredit dalam changelog jika Anda menginginkannya.

## Di luar cakupan

- Isi dari data `.prop` itu sendiri (ini adalah data publik Google).
- Perangkat yang hilang atau usang, itu adalah issue biasa, bukan laporan keamanan.

<!-- doc-footer -->

---

> _Dokumentasi ini dibuat dengan Claude (Anthropic) dan dikelola oleh VictorGabriel7Dev. Koreksi dan perbaikan dipersilakan, lihat [CONTRIBUTING.md](CONTRIBUTING.md)._

<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  archivio navigabile e aggiornato automaticamente di dati reali di Pixel build.prop
   Direttamente dalle immagini ufficiali di fabbrica e OTA di Google: completo, tutte le partizioni, con vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · Italiano · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Un archivio navigabile e aggiornato automaticamente di dati reali di `build.prop` di Pixel, direttamente dalle immagini ufficiali di Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Un archivio versionato dei **build recenti di ogni canale** (stable, beta e canary) di ogni Pixel recente, estratto direttamente dalle immagini ufficiali di fabbrica e OTA di Google. Ogni voce è il `build.prop` **completo**, unito da **tutte le partizioni** (system, system_ext, product, vendor, odm e le immagini `_dlkm`), e porta con sé il **`ro.boot.vbmeta.digest`** (hash del verified boot). Tutto è conservato nel repository, indicizzato in un `index.json` leggibile dalla macchina e pubblicato come asset di release. Nessuno strumento necessario.

## Ottieni i dati

Tre modi, senza alcuna configurazione:

- **Sfoglia il repository**, apri [`<codename>/`](.) e scegli un file. Nomenclatura per canale:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, un manifest leggibile dalla macchina che associa ogni dispositivo e canale al suo build più recente, con `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` e `vbmeta_digest`. Ideale per automazione e strumenti.
- **Releases**, ogni ondata di dati è una [release](https://github.com/VictorGabriel7Dev/build.prop/releases) con il tag `build-YYYYMMDD`, con i file `.prop` di quell'ondata allegati individualmente, più l'`index.json`.

**Verifica:** nel repository, `index.json` e ogni `.prop` elencato nei suoi `builds` hanno una firma Ed25519 separata (`<path>.sig`), verificabile rispetto alla chiave pubblica in `keyring/`, così i dati possono essere verificati in modo indipendente.

Ogni `.prop` è l'insieme completo e organizzato delle proprietà per quel preciso dispositivo e build, tutte le partizioni, più il `ro.boot.vbmeta.digest`.

## Cosa contiene

- **Ogni dispositivo Pixel recente** (Pixel 6 e successivi).
- **Tre canali per dispositivo**, stable, beta e canary, i build più recenti di ciascuno, in base a ciò che Google pubblica effettivamente. Alcuni dispositivi appena usciti hanno ancora solo uno o due build su canary.
- **`build.prop` completo** per build (~300-390 proprietà), unito da tutte le partizioni.
- **`vbmeta.digest`** (l'hash del verified boot) conservato accanto alle proprietà.

## Generane uno da solo

Per estrarre un `.prop` localmente invece di scaricarlo, ti servono Linux con Bash e Python 3.9 o più recente. `requirements.sh` installa tutto il resto (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` e alcuni strumenti comuni) con il gestore di pacchetti della tua distribuzione.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` accetta uno o più codename separati da virgole, `--tracks` uno o più tra `stable`, `beta` e `canary`, e `--per-track` quanti build recenti di ciascuno. I dispositivi supportati sono quelli con immagini di fabbrica o OTA su [Google Android Images](https://developers.google.com/android/images) e sulle [pagine OTA Beta](https://developer.android.com/about/versions/18/download-ota). Ogni build è un download di alcuni gigabyte. Sono gestite immagini EROFS, ext4, sparse e `super.img`.

## Automazione

L'archivio resta aggiornato automaticamente: man mano che Google pubblica nuovi build, questi vengono estratti (completi, tutte le partizioni, con `vbmeta.digest`), i nuovi `.prop` vengono committati sotto `<codename>/`, l'`index.json` viene aggiornato e viene creata una release datata (`build-YYYYMMDD`) così che i watcher siano avvisati a ogni ondata.

La pipeline è `.github/workflows/build.yml`. Può anche essere avviata su richiesta (`workflow_dispatch`) per i dispositivi e i canali scelti.

## Agenti AI

Il corpus è costruito per essere consumato da programmi e agenti, non solo letto dalle persone. `index.json` è un contratto leggibile dalla macchina (dispositivo, canale, build più recente, con i principali campi del fingerprint), ogni `.prop` è un semplice file chiave/valore e ogni release datata allega individualmente i file `.prop` della sua ondata. I contributori agenti e di automazione sono i benvenuti, soggetti allo stesso standard di revisione degli esseri umani. Vedi [`docs/AI-AGENTS.md`](docs/it/AI-AGENTS.md) per il contratto sui dati e come consumarlo.

## Documentazione

La documentazione completa risiede nella [Wiki](../../wiki), una pagina per lingua. Copre il formato dei dati, la struttura dei file del corpus e il contratto per gli agenti.

- [Agenti AI](docs/it/AI-AGENTS.md), il contratto sui dati per programmi e agenti.
- [Formato dei dati](docs/it/DATA-FORMAT.md), cosa significa ogni campo di `.prop` e `index.json`.
- [Struttura dei file](docs/it/FILE-STRUCTURE.md), come sono organizzati il corpus e il repository.

## Ringraziamenti

Questo progetto è un fork di **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** di **[@T3SL4](https://github.com/0x11DFE)**, che ha dato il via alla pipeline di estrazione da OTA a prop. Tutto il merito del lavoro originale va al suo autore.

## Vedi anche

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: usa Telegram come archivio di oggetti da un piccolo CLI Go.

## Contatti

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Marchi

Android, Pixel e Google sono marchi di Google LLC. Questo progetto è un archivio indipendente di dati pubblicamente disponibili e non è affiliato a Google, né approvato o sponsorizzato da Google.

## Licenza

**GNU GPL-3.0-or-later**, vedi [LICENSE](LICENSE). Copyleft: chiunque distribuisca una versione modificata deve offrirne il codice sorgente agli stessi termini.

## Tag

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

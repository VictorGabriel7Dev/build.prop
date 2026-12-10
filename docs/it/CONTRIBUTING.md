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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · Italiano · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Contribuire

Grazie per il tuo interesse in **Pixel Prop Builder**. Questo repository è un archivio aggiornato automaticamente di dati reali di `build.prop` di Pixel, più la piccola toolchain che li estrae. I contributi sono benvenuti, sia dalle persone sia dagli agenti.

## Cos'è questo progetto

I file `.prop` e `index.json` sono **generati** dalle immagini ufficiali di fabbrica e OTA di Google tramite gli script in questo repository e tramite `.github/workflows/build.yml`. Non sono scritti a mano. La pipeline mantiene il corpus aggiornato automaticamente e crea una release datata (`build-YYYYMMDD`) per ogni ondata.

## Come aiutare

- **Un dispositivo manca, è sbagliato o obsoleto?** Apri una issue con il codename del dispositivo e il canale (stable/beta/canary). L'archivio segue ciò che Google pubblica effettivamente, quindi un dispositivo compare solo una volta che un'immagine è disponibile.
- **Migliora la toolchain.** Correzioni a `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` o `gen_index.py` sono benvenute: migliore copertura dei gestori di pacchetti, gestione delle immagini più robusta, errori più chiari.
- **Traduzioni.** Il README è distribuito in 22 lingue e la documentazione in `docs/<lang>/`. Mantieni una traduzione fedele alla fonte in inglese e non toccare i target dei link, il codice o i percorsi.

## Regole

- **Non modificare a mano i file `.prop` o `index.json`.** Vengono rigenerati; una modifica manuale viene sovrascritta alla successiva ondata. Correggi invece l'estrattore.
- **Inglese** per codice, commenti e messaggi di commit.
- Mantieni l'estrazione **a basso consumo di memoria e deterministica** (una partizione alla volta), così come già funzionano gli script.
- Esegui `./requirements.sh` e poi l'estrazione localmente per verificare una modifica alla toolchain prima di aprire una PR.

## AI e agenti

I contributori agenti sono i benvenuti, soggetti allo stesso standard di revisione degli esseri umani. `index.json` è un contratto leggibile dalla macchina e ogni `.prop` è un semplice file chiave/valore. Vedi [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) per il contratto sui dati.

## Licenza

Contribuendo accetti che il tuo contributo sia rilasciato sotto la **GNU GPL-3.0-or-later** del progetto.

<!-- doc-footer -->

---

> _Questa documentazione è stata generata con Claude (Anthropic) ed è gestita da VictorGabriel7Dev. Correzioni e miglioramenti sono benvenuti, vedi [CONTRIBUTING.md](CONTRIBUTING.md)._

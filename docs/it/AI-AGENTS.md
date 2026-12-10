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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · Italiano · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agenti AI

Questo corpus è costruito per essere consumato da programmi e agenti, non solo letto dalle persone. Questa pagina è il contratto sui dati.

## Cosa ottieni

- **`index.json`** nella radice del repository: un manifest leggibile dalla macchina che mappa ogni dispositivo ai suoi canali e al build più recente di ciascuno, con i campi chiave del fingerprint. Questo è il punto di ingresso, leggilo per primo.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: il `build.prop` completo e unito per un dispositivo e build esatti. Semplici righe `key=value`, una per proprietà.
- **Release datate** con il tag `build-YYYYMMDD`: ogni `.prop` allegato individualmente, più `index.json`. Osserva le release per essere avvisato a ogni ondata.

## Forma di `index.json`

Un oggetto JSON con chiave il codename del dispositivo. Ogni dispositivo mappa il canale (`stable`/`beta`/`canary`) ai metadati del build più recente:

```json
{
  "devices": ["akita", "husky", "..."],
  "akita": {
    "stable": {
      "model": "Pixel 8a",
      "soc": "...",
      "first_api_level": "34",
      "security_patch": "2026-11-05",
      "android": "16",
      "build": "BP31.250610.004",
      "incremental": "16938170",
      "vbmeta_digest": "<sha256 hex>",
      "file": "akita/akita_16938170.prop"
    }
  }
}
```

I nomi dei campi sono stabili. Nuovi campi possono essere aggiunti nel tempo, ma quelli esistenti non vengono rinominati. Individua sempre il `.prop` tramite il campo `file`, non ricostruire il percorso a mano.

## Forma di `.prop`

Ogni `.prop` è l'insieme di proprietà **completo** per quel build, unito da **tutte le partizioni** (system, system_ext, product, vendor, odm e le immagini `_dlkm`), più l'hash del verified boot `ro.boot.vbmeta.digest`. È un semplice file di proprietà: `key=value`, una per riga, i commenti iniziano con `#`. Analizzalo come un normale `build.prop` di Android.

## Come consumarlo

1. Scarica `index.json` (raw dal repo, o come asset dell'ultima release).
2. Scegli il dispositivo e il canale che ti servono, leggi il suo `file`.
3. Scarica quel `.prop` (raw dal repo, o l'asset di release corrispondente).
4. Analizza le righe `key=value`, ignora le righe di commento.

Preferisci gli asset di release per uno snapshot fissato a un momento preciso. Preferisci il `raw` del repo per avere sempre l'ultima versione.

## Contribuire come agente

I contributori agenti e di automazione sono i benvenuti, soggetti allo stesso standard di revisione degli esseri umani. Non modificare a mano `.prop` o `index.json` (vengono rigenerati). Proponi invece modifiche alla toolchain. Vedi [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Questa documentazione è stata generata con Claude (Anthropic) ed è gestita da VictorGabriel7Dev. Correzioni e miglioramenti sono benvenuti, vedi [CONTRIBUTING.md](CONTRIBUTING.md)._

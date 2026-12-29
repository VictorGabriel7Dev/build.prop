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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · Italiano · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agenti AI

Questo corpus è costruito per essere consumato da programmi e agenti, non solo letto dalle persone. Questa pagina è il contratto sui dati.

## Cosa ottieni

- **`index.json`** nella radice del repository: un manifest leggibile dalla macchina che mappa ogni dispositivo ai suoi canali, ciascuno con i suoi build recenti e i campi del fingerprint del più recente. Questo è il punto di ingresso, leggilo per primo.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: il `build.prop` completo e unito per un dispositivo e build esatti. Semplici righe `key=value`, una per proprietà.
- **Release datate** con il tag `build-YYYYMMDD`: i file `.prop` di quell'ondata allegati individualmente, più `index.json`. Osserva le release per essere avvisato a ogni ondata.

## Forma di `index.json`

`devices` mappa ogni codename ai suoi metadati hardware (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) e a una mappa `channels`. Ogni canale (`release` per stable, `beta`, `canary`) porta i campi del suo build più recente più un elenco `builds` dei build recenti, dal più recente:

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

I nomi dei campi sono stabili. Nuovi campi possono essere aggiunti nel tempo, ma quelli esistenti non vengono rinominati. Usa il campo `latest` (o un qualsiasi `builds[].prop`) per individuare un `.prop`, non ricostruire il percorso a mano. I campi senza valore vengono omessi.

I build completi più vecchi ancora presenti nel repository sono elencati per incremental nell'`archive` del canale, presente solo se ce ne sono. Dispositivo e incremental identificano un solo build in un solo canale, quindi per sapere a quale canale appartiene un build cerca il suo incremental in `builds` e `archive`. Non dedurre il canale dal Build ID.

## Forma di `.prop`

Ogni `.prop` è l'insieme di proprietà **completo** per quel build, unito da **tutte le partizioni** (system, system_ext, product, vendor, odm e le immagini `_dlkm`), più l'hash del verified boot `ro.boot.vbmeta.digest`. È un semplice file di proprietà: `key=value`, una per riga, i commenti iniziano con `#`. Analizzalo come un normale `build.prop` di Android.

## Come consumarlo

1. Scarica `index.json` (raw dal repo).
2. Scegli il dispositivo e il canale che ti servono, leggi il suo `latest` (o un qualsiasi `builds[].prop`).
3. Scarica quel `.prop` (raw dal repo).
4. Analizza le righe `key=value`, ignora le righe di commento.
5. Per fidarti di ciò che hai scaricato, verifica la sua firma separata in `<path>.sig` sul branch `main`, vedi [DATA-FORMAT](DATA-FORMAT.md).

Per avere sempre i dati più recenti, scarica il `raw` dal branch `main`. Per uno snapshot fissato a un momento preciso, scarica il `raw` dal tag di una release: contiene l'intero archivio com'era a quell'ondata.

## Contribuire come agente

I contributori agenti e di automazione sono i benvenuti, soggetti allo stesso standard di revisione degli esseri umani. Non modificare a mano `.prop` o `index.json` (vengono rigenerati). Proponi invece modifiche alla toolchain. Vedi [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Questa documentazione è stata generata con Claude (Anthropic) ed è gestita da VictorGabriel7Dev. Correzioni e miglioramenti sono benvenuti, vedi [CONTRIBUTING.md](CONTRIBUTING.md)._

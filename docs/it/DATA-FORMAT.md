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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · Italiano · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Formato dei dati

Cosa significa ogni parte del corpus.

## I file `.prop`

Ogni `<codename>/<codename>[_<channel>]_<incremental>.prop` è il `build.prop` **completo** per un dispositivo e build esatti, nel formato standard delle proprietà di Android:

- `key=value`, una proprietà per riga.
- Le righe che iniziano con `#` sono commenti (solo il banner di intestazione).
- Le proprietà sono **unite da tutte le partizioni**: system, system_ext, product, vendor, odm e le immagini `_dlkm`. Un dispositivo reale compone `build.prop` a partire da tutte queste. Il corpus riproduce quella vista composta.
- L'hash del verified boot è incluso come **`ro.boot.vbmeta.digest`** (SHA-256 esadecimale minuscolo del `vbmeta` del dispositivo), accanto alle proprietà. Tutti i build completi lo hanno.
- Il conteggio è tipicamente di ~300-390 proprietà per build. Un file a cui manca una partizione o che ha meno di 250 proprietà è un'estrazione incompleta, conservata nel repository ma non elencata in `index.json`.

Il canale è codificato nel nome del file: nessun infisso = stable (il canale `release` in `index.json`), `_beta_` = beta, `_canary_` = canary. L'`<incremental>` è il numero incrementale di build di Google.

## `index.json`

Un manifest leggibile dalla macchina nella radice del repository. Due campi di primo livello: `generated`, il timestamp UTC in cui è stato costruito il manifest (`YYYY-MM-DDTHH:MM:SSZ`), e `devices`, un oggetto con chiave il codename (codename ordinati). Ogni codename porta metadati hardware (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) e una mappa `channels`. Ogni canale (`release`, `beta`, `canary`) descrive il suo build più recente ed elenca quelli recenti:

| Campo | Significato |
|---|---|
| `model` | Nome commerciale (es. `Pixel 8a`). Livello dispositivo. |
| `soc` | System-on-chip. Livello dispositivo. |
| `first_api_level` | `ro.product.first_api_level` (l'API con cui il dispositivo è stato lanciato). Livello dispositivo. |
| `vbmeta_public_key_digest` | SHA-256 della chiave pubblica che verifica il `vbmeta` del dispositivo, la stessa in ogni canale. Da Android 16 il bootloader espone questo digest come `ro.boot.vbmeta.public_key_digest`, quindi non fa parte dei file `.prop`. Livello dispositivo. |
| `latest` | Percorso relativo al repo del `.prop` più recente del canale. Equivale a `builds[0].prop`. |
| `build` | Build ID del build più recente (es. `BP31.250610.004`). |
| `incremental` | Numero incrementale del build più recente. |
| `security_patch` | `ro.build.version.security_patch` del build più recente. |
| `android` | Versione di Android del build più recente. |
| `vbmeta_digest` | Il `ro.boot.vbmeta.digest` del build più recente. |
| `source` | Pipeline che ha prodotto il corpus committato (`ci` o `seed`). |
| `builds` | Build recenti del canale, il più recente per primo (fino a 8). Ogni voce: `prop` (percorso `.prop` relativo al repo), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Numeri incrementali dei build completi più vecchi del canale ancora presenti nel repository, dal più recente. Presente solo se ce ne sono. Dispositivo e incremental identificano un solo build in un solo canale, quindi cercalo qui o in `builds` invece di dedurne il canale. |

I nomi dei campi esistenti sono stabili. Nuovi campi possono essere aggiunti, nessuno viene rinominato. Un campo senza valore nel build di origine viene omesso, quindi considera facoltativi tutti i campi di un build tranne `prop` e `incremental`.

## Release

Ogni ondata di dati è una release con il tag `build-YYYYMMDD` (una seconda ondata nello stesso giorno riceve `.2`), con i file `.prop` di quell'ondata allegati individualmente più `index.json`. Per uno snapshot fissato dell'intero archivio, usa il tag della release. Per avere sempre i dati più recenti, usa il `raw` del branch `main`.

## Firme

`index.json` e ogni `.prop` elencato nei suoi `builds` hanno accanto una firma separata in `<path>.sig`: una riga, `fp-victorgabriel7dev-buildprop-v1:<base64>`, dove il base64 è una firma Ed25519 sullo SHA-256 in hex minuscolo dei byte del file. La chiave pubblica è pubblicata grezza (32 byte) in `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, così il feed può essere verificato in modo indipendente: ricalcola lo SHA-256 in hex del file, decodifica il `.sig` da base64 e verificalo contro quella chiave con un qualsiasi verificatore Ed25519. Un consumatore che impone le firme recupera `<path>.sig` accanto a ogni file e lo rifiuta in caso di discrepanza o di firma mancante. I build elencati solo in `archive` possono essere privi di firma, e gli asset di release non includono file `.sig`. Dopo ogni ondata di dati le nuove firme arrivano poco dopo su `main`: se lì una firma non è aggiornata o manca, riprova più tardi invece di accettare il file senza verifica. Il tag di una release viene creato prima di esse e non cambia mai: l'`index.json` che contiene non supera la verifica, e un `.prop` preso da lì si verifica con il suo `.sig` su `main`. Se questa verifica non riesce perché il file è stato corretto in seguito, usa la copia su `main`.

## Fonte di verità

Tutto è estratto dalle immagini ufficiali di fabbrica e OTA di Google ([Google Android Images](https://developers.google.com/android/images), [pagine OTA Beta](https://developer.android.com/about/versions/18/download-ota)). Nulla è scritto a mano. Vedi [FILE-STRUCTURE](FILE-STRUCTURE.md) per come è organizzato e [AI-AGENTS](AI-AGENTS.md) per il contratto di consumo.

<!-- doc-footer -->

---

> _Questa documentazione è stata generata con Claude (Anthropic) ed è gestita da VictorGabriel7Dev. Correzioni e miglioramenti sono benvenuti, vedi [CONTRIBUTING.md](CONTRIBUTING.md)._

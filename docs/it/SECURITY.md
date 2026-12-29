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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · Italiano · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Politica di sicurezza

## Ambito

**Pixel Prop Builder** è un archivio di dati **pubblici**, le proprietà `build.prop` pubblicate da Google nelle sue immagini ufficiali di fabbrica e OTA, più la toolchain che le estrae. Il repository non contiene segreti, credenziali o dati privati, e i file `.prop` contengono solo proprietà dei dispositivi pubblicamente disponibili.

I problemi rilevanti per la sicurezza sono quindi limitati alla **toolchain** (gli script di estrazione e il workflow), per esempio:

- una dipendenza o un passaggio di gestione delle immagini che potrebbe eseguire codice non attendibile durante l'estrazione
- una configurazione errata del workflow che potrebbe far trapelare un token o pubblicare qualcosa di involontario
- un problema di supply chain in `requirements.sh` o nel/nei sottomodulo/i
- un file firmato (`index.json` o un `.prop`) la cui firma non risulta valida rispetto alla chiave in `keyring/`

## Segnalazione

Ti preghiamo di segnalare privatamente anziché aprire una issue pubblica:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Includi ciò che hai trovato, come riprodurlo e l'impatto. Riceverai una conferma e, una volta risolto, il credito nel changelog se lo desideri.

## Fuori ambito

- Il contenuto dei dati `.prop` stessi (sono dati pubblici di Google).
- Dispositivi mancanti o obsoleti, che sono una normale issue, non una segnalazione di sicurezza.

<!-- doc-footer -->

---

> _Questa documentazione è stata generata con Claude (Anthropic) ed è gestita da VictorGabriel7Dev. Correzioni e miglioramenti sono benvenuti, vedi [CONTRIBUTING.md](CONTRIBUTING.md)._

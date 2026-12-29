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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · Deutsch · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Mitwirken

Danke für dein Interesse an **Pixel Prop Builder**. Dieses Repository ist ein automatisch aktualisiertes Archiv echter Pixel-`build.prop`-Daten plus die kleine Toolchain, die sie extrahiert. Beiträge sind willkommen, von Menschen wie von Agenten gleichermaßen.

## Was dieses Projekt ist

Die `.prop`-Dateien und `index.json` werden aus Googles offiziellen Factory- und OTA-Images **generiert**, durch die Skripte in diesem Repository und durch `.github/workflows/build.yml`. Sie sind nicht von Hand geschrieben. Die Pipeline hält den Korpus automatisch aktuell und erstellt für jede Welle ein datiertes Release (`build-YYYYMMDD`).

## Wie man hilft

- **Ein Gerät fehlt, ist falsch oder veraltet?** Öffne ein Issue mit dem Gerätecodenamen und dem Kanal (stable/beta/canary). Das Archiv folgt dem, was Google tatsächlich veröffentlicht, ein Gerät erscheint also erst, sobald ein Image verfügbar ist.
- **Verbessere die Toolchain.** Fixes an `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` oder `gen_index.py` sind willkommen: bessere Abdeckung von Paketmanagern, robustere Image-Verarbeitung, klarere Fehler.
- **Übersetzungen.** Das README gibt es in 22 Sprachen und die Dokumentation in `docs/<lang>/`. Halte eine Übersetzung nah an der englischen Quelle und ändere Linkziele, Code oder Pfade nicht.

## Regeln

- **Bearbeite `.prop`-Dateien oder `index.json` nicht von Hand.** Sie werden neu generiert. Eine manuelle Änderung wird bei der nächsten Welle überschrieben. Korrigiere stattdessen den Extraktor.
- **Englisch** für Code, Kommentare und Commit-Nachrichten.
- Halte die Extraktion **speicherarm und deterministisch** (eine Partition nach der anderen), so wie die Skripte bereits funktionieren.
- Führe `./requirements.sh` und dann die Extraktion lokal aus, um eine Änderung an der Toolchain zu verifizieren, bevor du einen PR öffnest.

## KI und Agenten

Agenten sind als Beitragende willkommen, für sie gelten dieselben Review-Maßstäbe wie für Menschen. `index.json` ist ein maschinenlesbarer Vertrag und jede `.prop` ist eine einfache Schlüssel/Wert-Datei. Siehe [`AI-AGENTS.md`](AI-AGENTS.md) für den Datenvertrag.

## Lizenz

Mit deinem Beitrag stimmst du zu, dass dein Beitrag unter der **GNU GPL-3.0-or-later** des Projekts lizenziert ist.

<!-- doc-footer -->

---

> _Diese Dokumentation wurde mit Claude (Anthropic) erstellt und wird von VictorGabriel7Dev gepflegt. Korrekturen und Verbesserungen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md)._

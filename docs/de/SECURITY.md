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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · Deutsch · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Sicherheitsrichtlinie

## Geltungsbereich

**Pixel Prop Builder** ist ein Archiv **öffentlicher** Daten, der `build.prop`-Eigenschaften, die Google in seinen offiziellen Factory- und OTA-Images veröffentlicht, plus die Toolchain, die sie extrahiert. Das Repository enthält keine Geheimnisse, Anmeldedaten oder privaten Daten, und die `.prop`-Dateien enthalten nur öffentlich verfügbare Geräteeigenschaften.

Sicherheitsrelevante Probleme beschränken sich daher auf die **Toolchain** (die Extraktionsskripte und den Workflow), zum Beispiel:

- eine Abhängigkeit oder ein Image-Verarbeitungsschritt, der während der Extraktion nicht vertrauenswürdigen Code ausführen könnte
- eine Fehlkonfiguration des Workflows, die ein Token leaken oder etwas Unbeabsichtigtes veröffentlichen könnte
- ein Supply-Chain-Problem in `requirements.sh` oder dem/den Submodul(en)
- eine signierte Datei (`index.json` oder eine `.prop`), deren Signatur sich nicht gegen den Schlüssel in `keyring/` verifizieren lässt

## Melden

Bitte melde privat, statt ein öffentliches Issue zu öffnen:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Gib an, was du gefunden hast, wie es sich reproduzieren lässt und welche Auswirkung es hat. Du erhältst eine Bestätigung und, sobald es behoben ist, auf Wunsch eine Erwähnung im Changelog.

## Nicht im Geltungsbereich

- Der Inhalt der `.prop`-Daten selbst (es sind öffentliche Google-Daten).
- Geräte, die fehlen oder veraltet sind, das ist ein normales Issue, kein Sicherheitsbericht.

<!-- doc-footer -->

---

> _Diese Dokumentation wurde mit Claude (Anthropic) erstellt und wird von VictorGabriel7Dev gepflegt. Korrekturen und Verbesserungen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md)._

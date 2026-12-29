<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  durchsuchbares, automatisch aktualisiertes Archiv echter Pixel-build.prop-Daten
   Direkt aus Googles offiziellen Factory- und OTA-Images: vollständig, alle Partitionen, mit vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · Deutsch · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Ein durchsuchbares, automatisch aktualisiertes Archiv echter Pixel-`build.prop`-Daten, direkt aus Googles offiziellen Images*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Ein versioniertes Archiv der **jüngsten Builds jedes Kanals** (stable, beta und canary) für jedes aktuelle Pixel, direkt aus Googles offiziellen Factory- und OTA-Images extrahiert. Jeder Eintrag ist die **vollständige** `build.prop`, zusammengeführt aus **allen Partitionen** (system, system_ext, product, vendor, odm und den `_dlkm`-Images), und trägt den **`ro.boot.vbmeta.digest`** (Verified-Boot-Hash). Alles wird im Repository gespeichert, in einer maschinenlesbaren `index.json` indexiert und als Release-Assets veröffentlicht. Keine Werkzeuge erforderlich.

## Die Daten holen

Drei Wege, keine Einrichtung nötig:

- **Das Repository durchsuchen**, öffne [`<codename>/`](.) und wähle eine Datei. Benennung nach Kanal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, ein maschinenlesbares Manifest, das jedem Gerät und Kanal den jeweils neuesten Build zuordnet, mit `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` und `vbmeta_digest`. Ideal für Automatisierung und Werkzeuge.
- **Releases**, jede Datenwelle ist ein [Release](https://github.com/VictorGabriel7Dev/build.prop/releases), getaggt mit `build-YYYYMMDD`, mit den `.prop`-Dateien dieser Welle einzeln angehängt, plus `index.json`.

**Prüfen:** Im Repository haben `index.json` und jede in dessen `builds` aufgeführte `.prop` eine abgetrennte Ed25519-Signatur (`<path>.sig`), prüfbar gegen den öffentlichen Schlüssel in `keyring/`, sodass sich die Daten unabhängig verifizieren lassen.

Jede `.prop` ist der vollständige, organisierte Satz der Eigenschaften für genau dieses Gerät und diesen Build, alle Partitionen, plus `ro.boot.vbmeta.digest`.

## Was enthalten ist

- **Jedes aktuelle Pixel-Gerät** (Pixel 6 und neuer).
- **Drei Kanäle pro Gerät**, stable, beta und canary, jeweils die neuesten Builds, abhängig davon, was Google tatsächlich veröffentlicht. Manche brandneuen Geräte haben auf canary noch nur ein oder zwei Builds.
- **Vollständige `build.prop`** pro Build (~300-390 Eigenschaften), aus allen Partitionen zusammengeführt.
- **`vbmeta.digest`** (der Verified-Boot-Hash) neben den Eigenschaften gespeichert.

## Selbst bauen

Um eine `.prop` lokal zu extrahieren, statt sie herunterzuladen, brauchst du Linux mit Bash und Python 3.9 oder neuer. `requirements.sh` installiert alles Weitere (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` und einige gängige Werkzeuge) mit dem Paketmanager deiner Distribution.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` nimmt einen oder mehrere durch Kommas getrennte Codenamen entgegen, `--tracks` eine beliebige Auswahl aus `stable`, `beta` und `canary`, und `--per-track` die Anzahl der jüngsten Builds je Kanal. Unterstützt werden Geräte mit Factory- oder OTA-Images auf [Google Android Images](https://developers.google.com/android/images) und den [Beta-OTA-Seiten](https://developer.android.com/about/versions/18/download-ota). Jeder Build ist ein Download von einigen Gigabyte. Verarbeitet werden EROFS-, ext4-, sparse- und `super.img`-Images.

## Automatisierung

Das Archiv bleibt automatisch aktuell: Sobald Google neue Builds veröffentlicht, werden sie extrahiert (vollständig, alle Partitionen, mit `vbmeta.digest`), die neuen `.prop` werden unter `<codename>/` committet, die `index.json` wird aktualisiert und ein datiertes Release (`build-YYYYMMDD`) wird erstellt, sodass Watcher bei jeder Welle benachrichtigt werden.

Die Pipeline ist `.github/workflows/build.yml`. Sie lässt sich auch bei Bedarf (`workflow_dispatch`) für ausgewählte Geräte und Kanäle starten.

## KI-Agenten

Der Korpus ist dafür gebaut, von Programmen und Agenten konsumiert und nicht nur von Menschen gelesen zu werden. `index.json` ist ein maschinenlesbarer Vertrag (Gerät, Kanal, neuester Build, mit den wichtigsten Fingerprint-Feldern), jede `.prop` ist eine einfache Schlüssel/Wert-Datei, und jedes datierte Release enthält die `.prop`-Dateien seiner Welle als einzelne Anhänge. Agenten und Automatisierungen sind als Beitragende willkommen, für sie gelten dieselben Review-Maßstäbe wie für Menschen. Siehe [`docs/AI-AGENTS.md`](docs/de/AI-AGENTS.md) für den Datenvertrag und wie man ihn konsumiert.

## Dokumentation

Die vollständige Dokumentation liegt im [Wiki](../../wiki), eine Seite pro Sprache. Sie behandelt das Datenformat, die Dateistruktur des Korpus und den Agenten-Vertrag.

- [KI-Agenten](docs/de/AI-AGENTS.md), der Datenvertrag für Programme und Agenten.
- [Datenformat](docs/de/DATA-FORMAT.md), was jedes Feld von `.prop` und `index.json` bedeutet.
- [Dateistruktur](docs/de/FILE-STRUCTURE.md), wie der Korpus und das Repository aufgebaut sind.

## Danksagungen

Dieses Projekt ist ein Fork von **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** von **[@T3SL4](https://github.com/0x11DFE)**, das die OTA-zu-prop-Extraktionspipeline begründet hat. Die volle Anerkennung für die ursprüngliche Arbeit gebührt ihrem Autor.

## Siehe auch

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: Telegram als Objektspeicher nutzen, über ein winziges Go-CLI.

## Kontakte

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Marken

Android, Pixel und Google sind Marken von Google LLC. Dieses Projekt ist ein unabhängiges Archiv öffentlich verfügbarer Daten und steht in keiner Verbindung zu Google und wird von Google weder unterstützt noch gesponsert.

## Lizenz

**GNU GPL-3.0-or-later**, siehe [LICENSE](LICENSE). Copyleft: Wer eine modifizierte Version verteilt, muss deren Quellcode zu denselben Bedingungen anbieten.

## Schlagwörter

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

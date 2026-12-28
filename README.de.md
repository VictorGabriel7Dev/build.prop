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

Ein versioniertes Archiv der **aktuellen Builds jedes Kanals** (stable, beta und canary) für jedes aktuelle Pixel, direkt aus Googles offiziellen Factory- und OTA-Images extrahiert. Jeder Eintrag ist die **vollständige** `build.prop`, zusammengeführt aus **allen Partitionen** (system, system_ext, product, vendor, odm und den `_dlkm`-Images), und trägt den **`ro.boot.vbmeta.digest`** (Verified-Boot-Hash). Alles wird im Repository gespeichert, in einer maschinenlesbaren `index.json` indexiert und als Release-Assets veröffentlicht. Keine Werkzeuge erforderlich.

## Die Daten holen

Drei Wege, keine Einrichtung nötig:

- **Das Repository durchsuchen**, öffne [`<codename>/`](.) und wähle eine Datei. Benennung nach Kanal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, ein maschinenlesbares Manifest, das jedes Gerät, jeden Kanal und den neuesten Build abbildet, mit `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` und `vbmeta_digest`. Ideal für Automatisierung und Werkzeuge.
- **Releases**, jede `.prop` wird einzeln (plus `index.json`) an das neueste [release](https://github.com/VictorGabriel7Dev/build.prop/releases) angehängt (getaggt mit `build-YYYYMMDD`).

**Prüfen:** `index.json` und jede darin aufgeführte `.prop` wird mit einer separaten Ed25519-Signatur (`<path>.sig`) ausgeliefert, prüfbar gegen den öffentlichen Schlüssel in `keyring/`, sodass sich die Daten selbst verifizieren.

Jede `.prop` ist der vollständige, organisierte Satz der Eigenschaften für genau dieses Gerät und diesen Build, alle Partitionen, plus `ro.boot.vbmeta.digest`.

## Was enthalten ist

- **Jedes aktuelle Pixel-Gerät** (Pixel 6 und neuer).
- **Drei Kanäle pro Gerät**, stable, beta und canary, jeweils die neuesten Builds (abhängig davon, was Google tatsächlich veröffentlicht. Manche brandneuen Geräte haben auf canary noch nur ein oder zwei Builds).
- **Vollständige `build.prop`** pro Build (~300-390 Eigenschaften), aus allen Partitionen zusammengeführt.
- **`vbmeta.digest`** (der Verified-Boot-Hash) neben den Eigenschaften gespeichert.

## Selbst bauen

Um eine einzelne `.prop` lokal zu extrahieren, statt sie herunterzuladen, brauchst du eine Unix-ähnliche Umgebung (Linux oder macOS mit Bash) sowie `p7zip-full`, `e2fsprogs`, `erofs-utils`, `lz4`, `cpio`, `dos2unix`, `aria2`, `curl`, `xxd`, `jq` und Python ≥3.8 mit `payload_dumper`. `requirements.sh` installiert die Abhängigkeiten über die meisten Paketmanager hinweg (apt, pacman, dnf, yum, zypper, apk, xbps, brew, Termux).

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
./download_latest_ota_build.sh <device_name> [device_name ...]   # e.g. husky  |  husky_beta17
./extract_images.sh                                              # -> <codename>/<codename>[_<channel>]_<incremental>.prop
```

Unterstützte Geräte sind die Factory- und OTA-Images auf [Google Android Images](https://developers.google.com/android/images) und den [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota). Die Extraktion liest jede Payload-Partition einzeln nacheinander (geringer Speicherbedarf) und verarbeitet EROFS-, ext4-, sparse- und boot/init_boot-Images.

## Automatisierung

Das Archiv bleibt automatisch aktuell: sobald Google neue Builds veröffentlicht, werden sie extrahiert (vollständig, alle Partitionen, mit `vbmeta.digest`), die neuen `.prop` werden unter `<codename>/` committet, die `index.json` wird aktualisiert und ein datiertes Release (`build-YYYYMMDD`) wird erstellt, sodass Watcher bei jeder Welle benachrichtigt werden.

Die Pipeline ist `.github/workflows/build.yml`. Sie lässt sich auch bei Bedarf (`workflow_dispatch`) für ausgewählte Geräte und Kanäle starten.

## KI-Agenten

Der Korpus ist dafür gebaut, von Programmen und Agenten konsumiert und nicht nur von Menschen gelesen zu werden. `index.json` ist ein maschinenlesbarer Vertrag (Gerät, Kanal, neuester Build, mit den wichtigsten Fingerprint-Feldern), jede `.prop` ist eine einfache Schlüssel/Wert-Datei, und die datierten Releases hängen jede `.prop` einzeln an. Beitragende aus Agenten und Automatisierung sind willkommen, gemessen an derselben Review-Latte wie Menschen. Siehe [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) für den Datenvertrag und wie man ihn konsumiert.

## Dokumentation

Die vollständige Dokumentation liegt im [Wiki](../../wiki), eine Seite pro Sprache. Sie behandelt das Datenformat, die Dateistruktur des Korpus und den Agenten-Vertrag.

- [AI agents](docs/AI-AGENTS.md), der Datenvertrag für Programme und Agenten.
- [Data format](docs/DATA-FORMAT.md), was jedes Feld von `.prop` und `index.json` bedeutet.
- [File structure](docs/FILE-STRUCTURE.md), wie der Korpus und das Repository aufgebaut sind.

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

Android, Pixel und Google sind Marken von Google LLC. Dieses Projekt ist ein unabhängiges Archiv öffentlich verfügbarer Daten und steht in keiner Verbindung zu Google, wird von Google weder unterstützt noch gesponsert.

## Lizenz

**GNU GPL-3.0-or-later**, siehe [LICENSE](LICENSE). Copyleft: Wer eine modifizierte Version verteilt, muss deren Quellcode zu denselben Bedingungen anbieten.

## Schlagwörter

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

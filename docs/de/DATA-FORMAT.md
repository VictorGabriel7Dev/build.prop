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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · Deutsch · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Datenformat

Was jeder Teil des Korpus bedeutet.

## Die `.prop`-Dateien

Jede `<codename>/<codename>[_<channel>]_<incremental>.prop` ist die **vollständige** `build.prop` für genau ein Gerät und einen Build, im standardmäßigen Android-Properties-Format:

- `key=value`, eine Eigenschaft pro Zeile.
- Zeilen, die mit `#` beginnen, sind Kommentare (nur das Header-Banner).
- Eigenschaften werden **über alle Partitionen zusammengeführt**: system, system_ext, product, vendor, odm und die `_dlkm`-Images. Ein echtes Gerät setzt `build.prop` aus all diesen zusammen. Der Korpus reproduziert diese zusammengesetzte Sicht.
- Der Verified-Boot-Hash ist als **`ro.boot.vbmeta.digest`** enthalten (Kleinbuchstaben-Hex-SHA-256 des `vbmeta` des Geräts), neben den Eigenschaften. Jeder vollständige Build hat ihn.
- Die Anzahl liegt typischerweise bei ~300-390 Eigenschaften pro Build. Eine Datei, der eine Partition fehlt oder die weniger als 250 Eigenschaften hat, ist eine unvollständige Extraktion, die im Repository bleibt, aber nicht in `index.json` aufgeführt wird.

Der Kanal wird im Dateinamen kodiert: kein Infix = stable (der Kanal `release` in `index.json`), `_beta_` = beta, `_canary_` = canary. Das `<incremental>` ist Googles Build-Incremental-Nummer.

## `index.json`

Ein maschinenlesbares Manifest im Repository-Stammverzeichnis. Zwei Felder der obersten Ebene: `generated`, der UTC-Zeitstempel, zu dem das Manifest erstellt wurde (`YYYY-MM-DDTHH:MM:SSZ`), und `devices`, ein Objekt mit dem Codenamen als Schlüssel (Codenamen sortiert). Jeder Codename trägt Hardware-Metadaten (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) und eine `channels`-Map. Jeder Kanal (`release`, `beta`, `canary`) beschreibt seinen neuesten Build und listet die jüngsten auf:

| Feld | Bedeutung |
|---|---|
| `model` | Marketingname (z. B. `Pixel 8a`). Geräteebene. |
| `soc` | System-on-Chip. Geräteebene. |
| `first_api_level` | `ro.product.first_api_level` (das API-Level, mit dem das Gerät eingeführt wurde). Geräteebene. |
| `vbmeta_public_key_digest` | SHA-256 des öffentlichen Schlüssels, mit dem das `vbmeta` des Geräts verifiziert wird, in jedem Kanal gleich. Ab Android 16 stellt der Bootloader diesen Digest als `ro.boot.vbmeta.public_key_digest` bereit, daher ist er nicht Teil der `.prop`-Dateien. Geräteebene. |
| `latest` | Repo-relativer Pfad zur neuesten `.prop` des Kanals. Entspricht `builds[0].prop`. |
| `build` | Build-ID des neuesten Builds (z. B. `BP31.250610.004`). |
| `incremental` | Build-Incremental-Nummer des neuesten Builds. |
| `security_patch` | `ro.build.version.security_patch` des neuesten Builds. |
| `android` | Android-Version des neuesten Builds. |
| `vbmeta_digest` | Der `ro.boot.vbmeta.digest` des neuesten Builds. |
| `source` | Pipeline, die den committeten Korpus erzeugt hat (`ci` oder `seed`). |
| `builds` | Jüngste Builds des Kanals, neueste zuerst (bis zu 8). Jeder Eintrag: `prop` (Repo-relativer `.prop`-Pfad), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Incremental-Nummern der älteren vollständigen Builds des Kanals, die noch im Repository liegen, neueste zuerst. Nur vorhanden, wenn es welche gibt. Gerät und Incremental bestimmen genau einen Build in einem Kanal, schlage einen Build daher hier oder in `builds` nach, statt seinen Kanal abzuleiten. |

Bestehende Feldnamen sind stabil. Neue Felder können hinzukommen, keines wird umbenannt. Ein Feld ohne Wert im Quell-Build wird weggelassen, behandle daher alle Felder eines Builds außer `prop` und `incremental` als optional.

## Releases

Jede Datenwelle ist ein Release, getaggt mit `build-YYYYMMDD` (eine zweite Welle am selben Tag erhält `.2`), mit den `.prop`-Dateien dieser Welle einzeln angehängt plus `index.json`. Für einen gepinnten Snapshot des gesamten Archivs verwende den Tag des Releases. Für stets aktuelle Daten verwende `raw` aus dem Branch `main`.

## Signaturen

`index.json` und jede in dessen `builds` aufgeführte `.prop` haben daneben eine abgetrennte Signatur unter `<path>.sig`: eine Zeile, `fp-victorgabriel7dev-buildprop-v1:<base64>`, wobei das base64 eine Ed25519-Signatur über das kleingeschriebene Hex-SHA-256 der Dateibytes ist. Der öffentliche Schlüssel wird roh (32 Bytes) unter `keyring/fp-victorgabriel7dev-buildprop-v1.pub` veröffentlicht, sodass sich der Feed unabhängig verifizieren lässt: Berechne das Hex-SHA-256 der Datei neu, dekodiere die `.sig` aus base64 und prüfe sie mit einem beliebigen Ed25519-Verifizierer gegen diesen Schlüssel. Ein Consumer, der Signaturen erzwingt, holt `<path>.sig` neben jeder Datei und lehnt sie bei einer Abweichung oder einer fehlenden Signatur ab. Builds, die nur in `archive` aufgeführt sind, haben möglicherweise keine Signatur, und den Release-Assets liegen keine `.sig`-Dateien bei. Nach einer Datenwelle folgen die neuen Signaturen kurz darauf auf `main`: Ist eine Signatur dort veraltet oder fehlt sie, versuche es später erneut, statt die Datei ungeprüft zu akzeptieren. Der Tag eines Releases wird vor ihnen erstellt und ändert sich nie: Die dortige `index.json` lässt sich nicht verifizieren, und eine daraus entnommene `.prop` wird gegen ihre `.sig` auf `main` geprüft. Schlägt diese Prüfung fehl, weil die Datei später korrigiert wurde, verwende die Kopie auf `main`.

## Quelle der Wahrheit

Alles wird aus Googles offiziellen Factory- und OTA-Images extrahiert ([Google Android Images](https://developers.google.com/android/images), [Beta-OTA-Seiten](https://developer.android.com/about/versions/18/download-ota)). Nichts ist von Hand geschrieben. Siehe [FILE-STRUCTURE](FILE-STRUCTURE.md) für den Aufbau und [AI-AGENTS](AI-AGENTS.md) für den Konsum-Vertrag.

<!-- doc-footer -->

---

> _Diese Dokumentation wurde mit Claude (Anthropic) erstellt und wird von VictorGabriel7Dev gepflegt. Korrekturen und Verbesserungen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md)._

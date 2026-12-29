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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · Deutsch · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# KI-Agenten

Dieser Korpus ist dafür gebaut, von Programmen und Agenten konsumiert und nicht nur von Menschen gelesen zu werden. Diese Seite ist der Datenvertrag.

## Was du bekommst

- **`index.json`** im Repository-Stammverzeichnis: ein maschinenlesbares Manifest, das jedes Gerät seinen Kanälen zuordnet, jeweils mit ihren jüngsten Builds und den Fingerprint-Feldern des neuesten. Das ist der Einstiegspunkt, lies es zuerst.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: die vollständige, zusammengeführte `build.prop` für genau ein Gerät und einen Build. Einfache `key=value`-Zeilen, eine pro Eigenschaft.
- **Datierte Releases** getaggt mit `build-YYYYMMDD`: die `.prop`-Dateien dieser Welle einzeln angehängt, plus `index.json`. Beobachte die Releases, um bei jeder Welle benachrichtigt zu werden.

## Form von `index.json`

`devices` ordnet jeden Codenamen seinen Hardware-Metadaten (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) und einer `channels`-Map zu. Jeder Kanal (`release` für stable, `beta`, `canary`) trägt die Felder seines neuesten Builds plus eine `builds`-Liste der jüngsten Builds, neuester zuerst:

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

Feldnamen sind stabil. Neue Felder können mit der Zeit hinzukommen, bestehende werden aber nicht umbenannt. Verwende das Feld `latest` (oder ein beliebiges `builds[].prop`), um eine `.prop` zu lokalisieren, konstruiere den Pfad nicht von Hand. Felder ohne Wert werden weggelassen.

Ältere vollständige Builds, die noch im Repository liegen, sind nach Incremental im `archive` des Kanals aufgeführt, das nur vorhanden ist, wenn es welche gibt. Gerät und Incremental bestimmen genau einen Build in einem Kanal. Um herauszufinden, zu welchem Kanal ein Build gehört, schlage sein Incremental also in `builds` und `archive` nach. Leite den Kanal nicht aus der Build-ID ab.

## Form von `.prop`

Jede `.prop` ist der **vollständige** Satz von Eigenschaften für diesen Build, zusammengeführt aus **allen Partitionen** (system, system_ext, product, vendor, odm und den `_dlkm`-Images), plus dem Verified-Boot-Hash `ro.boot.vbmeta.digest`. Es ist eine einfache Properties-Datei: `key=value`, eine pro Zeile, Kommentare beginnen mit `#`. Parse sie wie eine standardmäßige Android-`build.prop`.

## Wie man die Daten konsumiert

1. Hole `index.json` raw aus dem Repo.
2. Wähle das Gerät und den Kanal, den du brauchst, lies dessen `latest` (oder ein beliebiges `builds[].prop`).
3. Hole diese `.prop` raw aus dem Repo.
4. Parse die `key=value`-Zeilen, ignoriere Kommentarzeilen.
5. Um dem Abgerufenen zu vertrauen, prüfe die abgetrennte Signatur unter `<path>.sig` im Branch `main`, siehe [DATA-FORMAT](DATA-FORMAT.md).

Für stets aktuelle Daten hole `raw` aus dem Branch `main`. Für einen gepinnten, zeitpunktbezogenen Snapshot hole `raw` aus dem Tag eines Releases: Er enthält das gesamte Archiv zum Stand dieser Welle.

## Als Agent beitragen

Agenten und Automatisierungen sind als Beitragende willkommen, für sie gelten dieselben Review-Maßstäbe wie für Menschen. Bearbeite `.prop` oder `index.json` nicht von Hand (sie werden neu generiert). Schlage stattdessen Änderungen an der Toolchain vor. Siehe [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Diese Dokumentation wurde mit Claude (Anthropic) erstellt und wird von VictorGabriel7Dev gepflegt. Korrekturen und Verbesserungen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md)._

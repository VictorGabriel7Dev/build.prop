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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · Français · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Format des données

Ce que signifie chaque élément du corpus.

## Les fichiers `.prop`

Chaque `<codename>/<codename>[_<channel>]_<incremental>.prop` est le `build.prop` **complet** pour un appareil et un build précis, au format de propriétés Android standard :

- `key=value`, une propriété par ligne.
- Les lignes commençant par `#` sont des commentaires (seulement la bannière d'en-tête).
- Les propriétés sont **fusionnées depuis toutes les partitions** : system, system_ext, product, vendor, odm et les images `_dlkm`. Un vrai appareil compose son `build.prop` à partir de toutes celles-ci. Le corpus reproduit cette vue composée.
- Le hash du verified boot est inclus sous **`ro.boot.vbmeta.digest`** (SHA-256 en hexadécimal minuscule du `vbmeta` de l'appareil), aux côtés des propriétés. Certains builds plus anciens ne l'ont pas.
- Le décompte est typiquement d'environ 300-390 propriétés par build.

Le canal est encodé dans le nom de fichier : pas d'infixe = stable, `_beta_` = beta, `_canary_` = canary. L'`<incremental>` est le numéro de build incrémental de Google.

## `index.json`

Un manifeste lisible par machine à la racine du dépôt. Deux champs de premier niveau : `generated`, l'horodatage UTC auquel le manifeste a été construit (`YYYY-MM-DDTHH:MM:SSZ`), et `devices`, un objet indexé par codename (codenames triés). Chaque codename porte des métadonnées matérielles (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) et une map `channels`. Chaque canal (`release`, `beta`, `canary`) décrit son build le plus récent et liste les récents :

| Champ | Signification |
|---|---|
| `model` | Nom commercial (p. ex. `Pixel 8a`). Niveau appareil. |
| `soc` | System-on-chip. Niveau appareil. |
| `first_api_level` | `ro.product.first_api_level` (l'API avec laquelle l'appareil a été lancé). Niveau appareil. |
| `vbmeta_public_key_digest` | SHA-256 de la clé publique qui signe le `vbmeta` de l'appareil, la même dans tous les canaux. À partir d'Android 16, le bootloader l'expose sous `ro.boot.vbmeta.public_key_digest`, elle ne fait donc pas partie des fichiers `.prop`. Niveau appareil. |
| `latest` | Chemin relatif au dépôt vers le `.prop` le plus récent du canal. Équivaut à `builds[0].prop`. |
| `build` | ID du build le plus récent (p. ex. `BP31.250610.004`). |
| `incremental` | Numéro de build incrémental du build le plus récent. |
| `security_patch` | `ro.build.version.security_patch` du build le plus récent. |
| `android` | Version d'Android du build le plus récent. |
| `vbmeta_digest` | Le `ro.boot.vbmeta.digest` du build le plus récent. |
| `source` | Pipeline qui a produit le corpus validé (`ci` ou `seed`). |
| `builds` | Builds récents du canal, le plus récent d'abord (jusqu'à 8). Chaque entrée : `prop` (chemin `.prop` relatif au dépôt), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Numéros incremental des builds plus anciens du canal encore présents dans le dépôt, du plus récent au plus ancien. Présent seulement s'il y en a. L'appareil et l'incremental identifient un seul build dans un seul canal, cherchez-le donc ici ou dans `builds` au lieu d'en déduire le canal. |

Les noms de champs existants sont stables. De nouveaux champs peuvent être ajoutés, aucun n'est renommé. Un champ sans valeur dans le build source est omis, considérez donc tous les champs d'un build comme facultatifs, sauf `prop` et `incremental`.

## Releases

Chaque vague de données est une release taguée `build-YYYYMMDD`, avec chaque `.prop` joint individuellement plus l'`index.json`. Utilisez une release pour un instantané figé, ou le `raw` du dépôt pour toujours le plus récent.

## Signatures

`index.json` et chaque `.prop` qu'il répertorie possèdent une signature détachée à côté d'eux dans `<path>.sig` : une ligne, `fp-victorgabriel7dev-buildprop-v1:<base64>`, où le base64 est une signature Ed25519 sur le SHA-256 en hex minuscule des octets du fichier. La clé publique est publiée en brut (32 octets) dans `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, de sorte que le feed se vérifie de lui-même : recalculez le SHA-256 en hex du fichier, décodez le `.sig` depuis le base64 et vérifiez-le contre cette clé avec n'importe quel vérificateur Ed25519. Un consommateur qui impose les signatures récupère `<path>.sig` à côté de chaque fichier et rejette en cas de non-correspondance ou de signature manquante. Les anciens builds archivés absents de `index.json` peuvent ne pas avoir de signature, et les fichiers des releases sont fournis sans `.sig`. Après chaque vague de données, les nouvelles signatures suivent peu après. Face à une signature périmée, réessayez plus tard au lieu d'accepter le fichier sans vérification.

## Source de vérité

Tout est extrait des images officielles d'usine et OTA de Google ([Google Android Images](https://developers.google.com/android/images), [pages OTA Beta](https://developer.android.com/about/versions/17/download-ota)). Rien n'est écrit à la main. Voir [FILE-STRUCTURE](FILE-STRUCTURE.md) pour la façon dont c'est organisé et [AI-AGENTS](AI-AGENTS.md) pour le contrat de consommation.

<!-- doc-footer -->

---

> _Cette documentation a été générée avec Claude (Anthropic) et est maintenue par VictorGabriel7Dev. Les corrections et améliorations sont les bienvenues, voir [CONTRIBUTING.md](CONTRIBUTING.md)._

<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  archive navigable et mise à jour automatiquement de données réelles de build.prop de Pixel
   Directement issue des images officielles d'usine et OTA de Google : complète, toutes les partitions, avec vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · Français · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Une archive navigable et mise à jour automatiquement de données réelles de `build.prop` de Pixel, directement issues des images officielles de Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Une archive versionnée des **builds récents de chaque canal** (stable, beta et canary) de chaque Pixel récent, extraite directement des images officielles d'usine et OTA de Google. Chaque entrée est le `build.prop` **complet**, fusionné depuis **toutes les partitions** (system, system_ext, product, vendor, odm et les images `_dlkm`), et porte le **`ro.boot.vbmeta.digest`** (hash du verified boot). Tout est stocké dans le dépôt, indexé dans un `index.json` lisible par machine et publié comme assets de release. Aucun outil requis.

## Obtenir les données

Trois façons, sans aucune configuration :

- **Parcourez le dépôt**, ouvrez [`<codename>/`](.) et choisissez un fichier. Nommage par canal :
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, un manifeste lisible par machine qui associe chaque appareil et canal à son build le plus récent, avec `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` et `vbmeta_digest`. Idéal pour l'automatisation et l'outillage.
- **Releases**, chaque vague de données est une [release](https://github.com/VictorGabriel7Dev/build.prop/releases) taguée `build-YYYYMMDD`, avec les fichiers `.prop` de cette vague joints individuellement, plus l'`index.json`.

**Vérifier :** dans le dépôt, `index.json` et chaque `.prop` répertorié dans ses `builds` ont une signature Ed25519 détachée (`<path>.sig`), vérifiable avec la clé publique dans `keyring/`, de sorte que les données peuvent être vérifiées de manière indépendante.

Chaque `.prop` est l'ensemble complet et organisé des propriétés pour cet appareil et ce build précis, toutes les partitions, plus le `ro.boot.vbmeta.digest`.

## Ce qu'elle contient

- **Chaque appareil Pixel récent** (Pixel 6 et plus récents).
- **Trois canaux par appareil**, stable, beta et canary, les builds les plus récents de chacun, selon ce que Google publie réellement. Certains appareils tout nouveaux n'ont encore qu'un build ou deux sur canary.
- **`build.prop` complet** par build (~300-390 propriétés), fusionné depuis toutes les partitions.
- **`vbmeta.digest`** (le hash du verified boot) stocké aux côtés des propriétés.

## Générez-en un vous-même

Pour extraire un `.prop` localement au lieu de le télécharger, il vous faut Linux avec Bash et Python 3.9 ou plus récent. `requirements.sh` installe tout le reste (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` et quelques outils courants) avec le gestionnaire de paquets de votre distribution.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` accepte un ou plusieurs codenames séparés par des virgules, `--tracks` n'importe lesquels parmi `stable`, `beta` et `canary`, et `--per-track` le nombre de builds récents de chacun. Les appareils pris en charge sont ceux qui disposent d'images d'usine ou OTA sur [Google Android Images](https://developers.google.com/android/images) et les [pages OTA Beta](https://developer.android.com/about/versions/18/download-ota). Chaque build représente un téléchargement de quelques gigaoctets. Les images EROFS, ext4, sparse et `super.img` sont prises en charge.

## Automatisation

L'archive reste à jour automatiquement : à mesure que Google publie de nouveaux builds, ils sont extraits (complets, toutes les partitions, avec `vbmeta.digest`), les nouveaux `.prop` sont committés sous `<codename>/`, l'`index.json` est actualisé et une release datée (`build-YYYYMMDD`) est créée afin que les watchers soient notifiés à chaque vague.

Le pipeline est `.github/workflows/build.yml`. Il peut aussi être lancé à la demande (`workflow_dispatch`) pour les appareils et canaux choisis.

## Agents IA

Le corpus est conçu pour être consommé par des programmes et des agents, pas seulement lu par des personnes. `index.json` est un contrat lisible par machine (appareil, canal, build le plus récent, avec les principaux champs d'empreinte), chaque `.prop` est un simple fichier clé/valeur, et chaque release datée joint individuellement les fichiers `.prop` de sa vague. Les contributeurs agents et d'automatisation sont les bienvenus, soumis au même niveau d'exigence de revue que les humains. Voir [`docs/AI-AGENTS.md`](docs/fr/AI-AGENTS.md) pour le contrat de données et la façon de le consommer.

## Documentation

La documentation complète réside dans le [Wiki](../../wiki), une page par langue. Elle couvre le format des données, la structure des fichiers du corpus et le contrat des agents.

- [Agents IA](docs/fr/AI-AGENTS.md), le contrat de données pour les programmes et les agents.
- [Format des données](docs/fr/DATA-FORMAT.md), ce que signifie chaque champ de `.prop` et d'`index.json`.
- [Structure des fichiers](docs/fr/FILE-STRUCTURE.md), comment le corpus et le dépôt sont organisés.

## Remerciements

Ce projet est un fork de **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** par **[@T3SL4](https://github.com/0x11DFE)**, qui a été le pionnier du pipeline d'extraction d'OTA vers prop. Tout le crédit du travail original revient à son auteur.

## Voir aussi

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: utilisez Telegram comme stockage d'objets depuis un petit CLI Go.

## Contacts

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Marques déposées

Android, Pixel et Google sont des marques déposées de Google LLC. Ce projet est une archive indépendante de données publiquement disponibles et n'est ni affilié à Google, ni approuvé ou sponsorisé par lui.

## Licence

**GNU GPL-3.0-or-later**, voir [LICENSE](LICENSE). Copyleft : quiconque distribue une version modifiée doit en proposer le code source selon les mêmes termes.

## Étiquettes

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

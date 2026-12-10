<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  browsable, auto-updated archive of real Pixel build.prop data
   Straight from Google's official factory and OTA images - full, all partitions, with vbmeta.digest.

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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · Français · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Contribuer

Merci de votre intérêt pour **Pixel Prop Builder**. Ce dépôt est une archive mise à jour automatiquement de données réelles de `build.prop` de Pixel, plus la petite chaîne d'outils qui les extrait. Les contributions sont les bienvenues, de la part des personnes comme des agents.

## Ce qu'est ce projet

Les fichiers `.prop` et `index.json` sont **générés** à partir des images officielles d'usine et OTA de Google par les scripts de ce dépôt et par `.github/workflows/build.yml`. Ils ne sont pas écrits à la main. Le pipeline maintient le corpus à jour automatiquement et crée une release datée (`build-YYYYMMDD`) pour chaque vague.

## Comment aider

- **Un appareil manque, est erroné ou obsolète ?** Ouvrez une issue avec le codename de l'appareil et le canal (stable/beta/canary). L'archive suit ce que Google publie réellement, un appareil n'apparaît donc qu'une fois qu'une image est disponible.
- **Améliorez la chaîne d'outils.** Les correctifs à `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` ou `gen_index.py` sont les bienvenus : meilleure couverture des gestionnaires de paquets, gestion d'images plus robuste, erreurs plus claires.
- **Traductions.** Le README est livré en 22 langues et les docs dans `docs/<lang>/`. Gardez une traduction fidèle à la source anglaise et ne touchez pas aux cibles de liens, au code ou aux chemins.

## Règles

- **N'éditez pas à la main les fichiers `.prop` ou `index.json`.** Ils sont régénérés ; une édition manuelle est écrasée à la vague suivante. Corrigez plutôt l'extracteur.
- **Anglais** pour le code, les commentaires et les messages de commit.
- Gardez l'extraction **à faible consommation de mémoire et déterministe** (une partition à la fois), comme les scripts fonctionnent déjà.
- Exécutez `./requirements.sh` puis l'extraction localement pour vérifier une modification de la chaîne d'outils avant d'ouvrir une PR.

## IA et agents

Les contributeurs agents sont les bienvenus, soumis au même niveau d'exigence de revue que les humains. `index.json` est un contrat lisible par machine et chaque `.prop` est un simple fichier clé/valeur. Voir [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) pour le contrat de données.

## Licence

En contribuant, vous acceptez que votre contribution soit sous licence **GNU GPL-3.0-or-later** du projet.

<!-- doc-footer -->

---

> _Cette documentation a été générée avec Claude (Anthropic) et est maintenue par VictorGabriel7Dev. Les corrections et améliorations sont les bienvenues, voir [CONTRIBUTING.md](CONTRIBUTING.md)._

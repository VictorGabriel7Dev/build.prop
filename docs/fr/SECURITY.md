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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · Français · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Politique de sécurité

## Portée

**Pixel Prop Builder** est une archive de données **publiques**, les propriétés `build.prop` publiées par Google dans ses images officielles d'usine et OTA, plus la chaîne d'outils qui les extrait. Le dépôt ne contient aucun secret, identifiant ou donnée privée, et les fichiers `.prop` ne contiennent que des propriétés d'appareil publiquement disponibles.

Les problèmes de sécurité pertinents se limitent donc à la **chaîne d'outils** (les scripts d'extraction et le workflow), par exemple :

- une dépendance ou une étape de gestion d'image qui pourrait exécuter du code non fiable pendant l'extraction 
- une mauvaise configuration du workflow qui pourrait divulguer un token ou publier quelque chose d'involontaire 
- une préoccupation de chaîne d'approvisionnement dans `requirements.sh` ou le(s) sous-module(s)
- un fichier signé (`index.json` ou un `.prop`) dont la signature n'est pas validée par la clé présente dans `keyring/`

## Signalement

Veuillez signaler en privé plutôt que d'ouvrir une issue publique :

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Indiquez ce que vous avez trouvé, comment le reproduire et l'impact. Vous recevrez un accusé de réception et, une fois le problème traité, un crédit dans le changelog si vous le souhaitez.

## Hors portée

- Le contenu des données `.prop` elles-mêmes (ce sont des données publiques de Google).
- Les appareils manquants ou obsolètes, c'est une issue normale, pas un rapport de sécurité.

<!-- doc-footer -->

---

> _Cette documentation a été générée avec Claude (Anthropic) et est maintenue par VictorGabriel7Dev. Les corrections et améliorations sont les bienvenues, voir [CONTRIBUTING.md](CONTRIBUTING.md)._

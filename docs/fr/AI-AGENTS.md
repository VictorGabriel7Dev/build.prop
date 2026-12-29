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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · Français · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agents IA

Ce corpus est conçu pour être consommé par des programmes et des agents, pas seulement lu par des personnes. Cette page est le contrat de données.

## Ce que vous obtenez

- **`index.json`** à la racine du dépôt : un manifeste lisible par machine qui associe chaque appareil à ses canaux, chacun avec ses builds récents et les champs d'empreinte du plus récent. C'est le point d'entrée, lisez-le en premier.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`** : le `build.prop` complet et fusionné pour un appareil et un build précis. De simples lignes `key=value`, une par propriété.
- **Releases datées** taguées `build-YYYYMMDD` : les fichiers `.prop` de cette vague joints individuellement, plus l'`index.json`. Surveillez les releases pour être notifié de chaque vague.

## Forme d'`index.json`

`devices` associe chaque codename à ses métadonnées matérielles (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) et à une map `channels`. Chaque canal (`release` pour stable, `beta`, `canary`) porte les champs de son build le plus récent, plus une liste `builds` des builds récents, du plus récent au plus ancien :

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

Les noms de champs sont stables. De nouveaux champs peuvent être ajoutés au fil du temps mais les champs existants ne sont pas renommés. Utilisez le champ `latest` (ou n'importe quel `builds[].prop`) pour localiser un `.prop`, ne reconstruisez pas le chemin à la main. Les champs sans valeur sont omis.

Les builds complets plus anciens encore présents dans le dépôt sont répertoriés par incremental dans le champ `archive` du canal, présent seulement s'il y en a. L'appareil et l'incremental identifient un seul build dans un seul canal. Pour savoir à quel canal appartient un build, cherchez donc son incremental dans `builds` et `archive`. Ne déduisez pas le canal à partir de l'ID du build.

## Forme de `.prop`

Chaque `.prop` est l'ensemble **complet** des propriétés de ce build, fusionné depuis **toutes les partitions** (system, system_ext, product, vendor, odm et les images `_dlkm`), plus le hash du verified boot `ro.boot.vbmeta.digest`. C'est un simple fichier de propriétés : `key=value`, une par ligne, les commentaires commencent par `#`. Analysez-le comme un `build.prop` Android standard.

## Comment le consommer

1. Récupérez `index.json` en raw depuis le dépôt.
2. Choisissez l'appareil et le canal dont vous avez besoin, lisez son `latest` (ou n'importe quel `builds[].prop`).
3. Récupérez ce `.prop` en raw depuis le dépôt.
4. Analysez les lignes `key=value`, ignorez les lignes de commentaire.
5. Pour vous fier à ce que vous avez récupéré, vérifiez sa signature détachée dans `<path>.sig` sur la branche `main`, voir [DATA-FORMAT](DATA-FORMAT.md).

Pour avoir toujours les données les plus récentes, récupérez le `raw` de la branche `main`. Pour un instantané figé à un moment précis, récupérez le `raw` du tag d'une release : il contient toute l'archive telle qu'elle était à cette vague.

## Contribuer en tant qu'agent

Les contributeurs agents et d'automatisation sont les bienvenus, soumis au même niveau d'exigence de revue que les humains. N'éditez pas `.prop` ou `index.json` à la main (ils sont régénérés). Proposez plutôt des modifications de la chaîne d'outils. Voir [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Cette documentation a été générée avec Claude (Anthropic) et est maintenue par VictorGabriel7Dev. Les corrections et améliorations sont les bienvenues, voir [CONTRIBUTING.md](CONTRIBUTING.md)._

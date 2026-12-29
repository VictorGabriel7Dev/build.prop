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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · Español · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# Estructura de archivos

Cómo se disponen el corpus y el repositorio.

## Nivel superior

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build in the builds lists of index.json)
│   └── vbmeta_public_key.sha256
├── index.json                  # machine-readable manifest (device -> channel -> latest + recent builds), signed by index.json.sig
├── keyring/                    # raw ed25519 public key for the detached .prop / index.json signatures
├── README.md + README.<lang>.md # 22 languages
├── docs/                       # documentation, mirrored to the Wiki
│   ├── AI-AGENTS.md  DATA-FORMAT.md  FILE-STRUCTURE.md
│   └── <lang>/                 # translations, one directory per language
├── CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  CHANGELOG.md  LICENSE
├── requirements.sh             # install extraction dependencies (apt/pacman/dnf/...)
├── download_latest_ota_build.sh
├── extract_images.sh
├── build_props.sh  collect_prop.sh  util_functions.sh
├── pixel_fullprop.py  pixel_factory.py  gen_index.py  lpunpack.py
├── avbtool  payload_dumper/  VENDORED.md
└── .github/
    ├── workflows/              # build.yml (extract+release), ci.yml, wiki-sync.yml
    └── scripts/                # gen-doc-nav.py, gen_wiki.sh, i18n-accents.sh, wiki.conf
```

## Los directorios de datos

Cada dispositivo tiene un directorio nombrado por su codename (p. ej. `akita/`, `husky/`). Dentro están los archivos `.prop` de cada canal, tanto los builds recientes como los más antiguos:

- `<codename>_<incremental>.prop`, stable
- `<codename>_beta_<incremental>.prop`, beta
- `<codename>_canary_<incremental>.prop`, canary

Se conservan los builds recientes de cada canal (el archivo es acumulativo). Consulta [DATA-FORMAT](DATA-FORMAT.md) para ver qué contiene un `.prop`.

## El toolchain

`pixel_fullprop.py` descarga las imágenes oficiales de Google y extrae archivos `.prop` completos, un build a la vez, manejando imágenes EROFS, ext4, sparse y `super.img`. `requirements.sh` instala sus dependencias. `gen_index.py` reconstruye `index.json`. El pipeline se ejecuta automáticamente en `.github/workflows/build.yml`. Los demás scripts de shell son la vía manual original: `download_latest_ota_build.sh` obtiene una imagen en `dl/` y `extract_images.sh` la convierte en un `.prop`, sin `ro.boot.vbmeta.digest`.

## Documentación

`docs/` es la fuente de verdad de la Wiki: las páginas en inglés viven en `docs/*.md`, sus traducciones en `docs/<lang>/`, y la cabecera de navegación más el pie de atribución los genera `.github/scripts/gen-doc-nav.py`. La Wiki se produce a partir de `docs/` mediante `.github/scripts/gen_wiki.sh` y se mantiene sincronizada por `.github/workflows/wiki-sync.yml`.

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

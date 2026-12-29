<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  archivo navegable y actualizado automáticamente de datos reales de build.prop de Pixel
   Directo desde las imágenes oficiales de fábrica y OTA de Google: completo, todas las particiones, con vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · Español · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Un archivo navegable y actualizado automáticamente de datos reales de `build.prop` de Pixel, directo desde las imágenes oficiales de Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Un archivo versionado de los **builds recientes de cada canal** (stable, beta y canary) de cada Pixel reciente, extraído directamente de las imágenes oficiales de fábrica y OTA de Google. Cada entrada es el `build.prop` **completo**, fusionado desde **todas las particiones** (system, system_ext, product, vendor, odm y las imágenes `_dlkm`), y lleva el **`ro.boot.vbmeta.digest`** (hash del verified boot). Todo se guarda en el repositorio, se indexa en un `index.json` legible por máquina y se publica como assets de release. No se necesita ninguna herramienta.

## Consigue los datos

Tres maneras, sin configuración necesaria:

- **Navega por el repositorio**, abre [`<codename>/`](.) y elige un archivo. Nomenclatura por canal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, un manifiesto legible por máquina que asigna a cada dispositivo y canal su build más reciente, con `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` y `vbmeta_digest`. Ideal para automatización y herramientas.
- **Releases**, cada oleada de datos es una [release](https://github.com/VictorGabriel7Dev/build.prop/releases) con la etiqueta `build-YYYYMMDD`, con los archivos `.prop` de esa oleada adjuntos individualmente, más el `index.json`.

**Verifica:** en el repositorio, `index.json` y cada `.prop` listado en sus `builds` tienen una firma Ed25519 separada (`<path>.sig`), comprobable contra la clave pública en `keyring/`, de modo que los datos se pueden verificar de forma independiente.

Cada `.prop` es el conjunto completo y organizado de propiedades de ese dispositivo y build exactos, todas las particiones, más el `ro.boot.vbmeta.digest`.

## Qué contiene

- **Todo dispositivo Pixel reciente** (Pixel 6 y posteriores).
- **Tres canales por dispositivo**, stable, beta y canary, los builds más recientes de cada uno, sujeto a lo que Google publica realmente. Algunos dispositivos recién lanzados aún tienen solo uno o dos builds en canary.
- **`build.prop` completo** por build (~300-390 propiedades), fusionado desde todas las particiones.
- **`vbmeta.digest`** (el hash del verified boot) guardado junto a las propiedades.

## Genera uno tú mismo

Para extraer un `.prop` localmente en vez de descargarlo, necesitas Linux con Bash y Python 3.9 o posterior. `requirements.sh` instala todo lo demás (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` y algunas herramientas comunes) con el gestor de paquetes de tu distribución.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` acepta uno o varios codenames separados por comas, `--tracks` uno o varios de `stable`, `beta` y `canary`, y `--per-track` cuántos builds recientes de cada uno. Los dispositivos compatibles son los que tienen imágenes de fábrica u OTA en [Google Android Images](https://developers.google.com/android/images) y en las [páginas de OTA Beta](https://developer.android.com/about/versions/18/download-ota). Cada build es una descarga de unos cuantos gigabytes. Se admiten imágenes EROFS, ext4, sparse y `super.img`.

## Automatización

El archivo se mantiene al día de forma automática: a medida que Google publica nuevos builds, se extraen (completos, todas las particiones, con `vbmeta.digest`), los nuevos `.prop` se commitean en `<codename>/`, el `index.json` se actualiza y se crea una release con fecha (`build-YYYYMMDD`) para que los watchers sean notificados en cada oleada.

El pipeline es `.github/workflows/build.yml`. También puede ejecutarse bajo demanda (`workflow_dispatch`) para los dispositivos y canales elegidos.

## Agentes de IA

El corpus está construido para ser consumido por programas y agentes, no solo leído por personas. `index.json` es un contrato legible por máquina (dispositivo, canal, build más reciente, con los principales campos de huella), cada `.prop` es un archivo de clave/valor plano, y cada release con fecha adjunta individualmente los archivos `.prop` de su oleada. Los contribuidores agentes y de automatización son bienvenidos, sujetos al mismo nivel de revisión que las personas. Consulta [`docs/AI-AGENTS.md`](docs/es/AI-AGENTS.md) para el contrato de datos y cómo consumirlo.

## Documentación

La documentación completa vive en la [Wiki](../../wiki), una página por idioma. Cubre el formato de datos, la estructura de archivos del corpus y el contrato de agentes.

- [Agentes de IA](docs/es/AI-AGENTS.md), el contrato de datos para programas y agentes.
- [Formato de datos](docs/es/DATA-FORMAT.md), qué significa cada campo de `.prop` e `index.json`.
- [Estructura de archivos](docs/es/FILE-STRUCTURE.md), cómo se disponen el corpus y el repositorio.

## Agradecimientos

Este proyecto es un fork de **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** de **[@T3SL4](https://github.com/0x11DFE)**, que fue pionero en el pipeline de extracción de OTA a prop. Todo el crédito por el trabajo original es de su autor.

## Véase también

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: usa Telegram como almacén de objetos desde una pequeña CLI de Go.

## Contactos

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Marcas comerciales

Android, Pixel y Google son marcas comerciales de Google LLC. Este proyecto es un archivo independiente de datos disponibles públicamente y no está afiliado a Google, ni respaldado ni patrocinado por Google.

## Licencia

**GNU GPL-3.0-or-later**, consulta [LICENSE](LICENSE). Copyleft: cualquiera que distribuya una versión modificada debe ofrecer su código fuente bajo los mismos términos.

## Etiquetas

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

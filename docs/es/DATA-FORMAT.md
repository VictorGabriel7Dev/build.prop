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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · Español · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Formato de datos

Qué significa cada pieza del corpus.

## Los archivos `.prop`

Cada `<codename>/<codename>[_<channel>]_<incremental>.prop` es el `build.prop` **completo** de un dispositivo y build exactos, en el formato estándar de propiedades de Android:

- `key=value`, una propiedad por línea.
- Las líneas que empiezan con `#` son comentarios (solo el banner de cabecera).
- Las propiedades están **fusionadas desde todas las particiones**: system, system_ext, product, vendor, odm y las imágenes `_dlkm`. Un dispositivo real compone `build.prop` a partir de todas ellas. El corpus reproduce esa vista compuesta.
- El hash de verified boot se incluye como **`ro.boot.vbmeta.digest`** (SHA-256 en hexadecimal minúsculo del `vbmeta` del dispositivo), junto a las propiedades.
- El recuento suele ser de ~300-390 propiedades por build.

El canal se codifica en el nombre del archivo: sin infijo = stable, `_beta_` = beta, `_canary_` = canary. El `<incremental>` es el número incremental de build de Google.

## `index.json`

Un manifiesto legible por máquina en la raíz del repositorio. El `devices` de nivel superior es la lista ordenada de codenames. Cada codename mapea el canal a los metadatos del build más reciente:

| Campo | Significado |
|---|---|
| `model` | Nombre comercial (p. ej. `Pixel 8a`). |
| `soc` | System-on-chip. |
| `first_api_level` | `ro.product.first_api_level` (la API con la que se lanzó el dispositivo). |
| `security_patch` | `ro.build.version.security_patch`. |
| `android` | Versión de Android. |
| `build` | ID de build (p. ej. `BP31.250610.004`). |
| `incremental` | Número incremental de build. |
| `vbmeta_digest` | El `ro.boot.vbmeta.digest` de este build. |
| `file` | Ruta relativa al repo del `.prop`. Úsala para localizar el archivo. |

Los nombres de los campos existentes son estables. Pueden añadirse nuevos campos, ninguno se renombra.

## Releases

Cada oleada de datos es una release etiquetada `build-YYYYMMDD`, con cada `.prop` adjunto individualmente más `index.json`. Usa una release para una instantánea fija, o el `raw` del repo para siempre lo más reciente.

## Fuente de verdad

Todo se extrae de las imágenes oficiales de fábrica y OTA de Google ([Google Android Images](https://developers.google.com/android/images), [páginas de OTA Beta](https://developer.android.com/about/versions/17/download-ota)). Nada se escribe a mano. Consulta [FILE-STRUCTURE](FILE-STRUCTURE.md) para ver cómo se dispone y [AI-AGENTS](AI-AGENTS.md) para el contrato de consumo.

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

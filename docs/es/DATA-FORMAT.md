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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · Español · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Formato de datos

Qué significa cada pieza del corpus.

## Los archivos `.prop`

Cada `<codename>/<codename>[_<channel>]_<incremental>.prop` es el `build.prop` **completo** de un dispositivo y build exactos, en el formato estándar de propiedades de Android:

- `key=value`, una propiedad por línea.
- Las líneas que empiezan con `#` son comentarios (solo el banner de cabecera).
- Las propiedades están **fusionadas desde todas las particiones**: system, system_ext, product, vendor, odm y las imágenes `_dlkm`. Un dispositivo real compone `build.prop` a partir de todas ellas. El corpus reproduce esa vista compuesta.
- El hash de verified boot se incluye como **`ro.boot.vbmeta.digest`** (SHA-256 en hexadecimal minúsculo del `vbmeta` del dispositivo), junto a las propiedades. Todos los builds completos lo incluyen.
- El recuento suele ser de ~300-390 propiedades por build. Un archivo al que le falta una partición o que tiene menos de 250 propiedades es una extracción incompleta, que se conserva en el repositorio pero no se lista en `index.json`.

El canal se codifica en el nombre del archivo: sin infijo = stable (el canal `release` en `index.json`), `_beta_` = beta, `_canary_` = canary. El `<incremental>` es el número incremental de build de Google.

## `index.json`

Un manifiesto legible por máquina en la raíz del repositorio. Dos campos de nivel superior: `generated`, la marca de tiempo UTC en que se construyó el manifiesto (`YYYY-MM-DDTHH:MM:SSZ`), y `devices`, un objeto indexado por codename (codenames ordenados). Cada codename lleva metadatos de hardware (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) y un mapa `channels`. Cada canal (`release`, `beta`, `canary`) describe su build más reciente y lista los recientes:

| Campo | Significado |
|---|---|
| `model` | Nombre comercial (p. ej. `Pixel 8a`). Nivel de dispositivo. |
| `soc` | System-on-chip. Nivel de dispositivo. |
| `first_api_level` | `ro.product.first_api_level` (la API con la que se lanzó el dispositivo). Nivel de dispositivo. |
| `vbmeta_public_key_digest` | SHA-256 de la clave pública que verifica el `vbmeta` del dispositivo, la misma en todos los canales. Desde Android 16, el bootloader expone este digest como `ro.boot.vbmeta.public_key_digest`, por eso no forma parte de los archivos `.prop`. Nivel de dispositivo. |
| `latest` | Ruta relativa al repo del `.prop` más reciente del canal. Equivale a `builds[0].prop`. |
| `build` | ID del build más reciente (p. ej. `BP31.250610.004`). |
| `incremental` | Número incremental del build más reciente. |
| `security_patch` | `ro.build.version.security_patch` del build más reciente. |
| `android` | Versión de Android del build más reciente. |
| `vbmeta_digest` | El `ro.boot.vbmeta.digest` del build más reciente. |
| `source` | Pipeline que produjo el corpus commiteado (`ci` o `seed`). |
| `builds` | Builds recientes del canal, el más reciente primero (hasta 8). Cada entrada: `prop` (ruta relativa al repo del `.prop`), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Números incrementales de los builds completos más antiguos del canal que siguen en el repositorio, del más reciente al más antiguo. Solo aparece si hay alguno. Dispositivo e incremental identifican un único build en un único canal, así que busca el build aquí o en `builds` en lugar de deducir su canal. |

Los nombres de los campos existentes son estables. Pueden añadirse nuevos campos, ninguno se renombra. Un campo sin valor en el build de origen se omite, así que considera opcionales todos los campos de un build excepto `prop` e `incremental`.

## Releases

Cada oleada de datos es una release etiquetada `build-YYYYMMDD` (una segunda oleada en el mismo día recibe `.2`), con los archivos `.prop` de esa oleada adjuntos individualmente más `index.json`. Para una instantánea fija de todo el archivo, usa el tag de la release. Para tener siempre los datos más recientes, usa el `raw` de la rama `main`.

## Firmas

`index.json` y cada `.prop` listado en sus `builds` tienen al lado una firma separada en `<path>.sig`: una línea, `fp-victorgabriel7dev-buildprop-v1:<base64>`, donde el base64 es una firma Ed25519 sobre el SHA-256 en hex en minúsculas de los bytes del archivo. La clave pública se publica en bruto (32 bytes) en `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, de modo que el feed se puede verificar de forma independiente: recalcula el SHA-256 en hex del archivo, decodifica el `.sig` desde base64 y compruébalo contra esa clave con cualquier verificador Ed25519. Un consumidor que exige firmas obtiene `<path>.sig` junto a cada archivo y lo rechaza ante una discrepancia o una firma ausente. Los builds que solo figuran en `archive` pueden no tener firma, y los assets de release no incluyen archivos `.sig`. Tras cada oleada de datos, las nuevas firmas llegan poco después a `main`: si allí una firma está desactualizada o falta, vuelve a intentarlo más tarde en lugar de aceptar el archivo sin verificar. El tag de una release se crea antes que ellas y nunca cambia: el `index.json` que contiene no pasa la verificación, y un `.prop` tomado de él se comprueba con su `.sig` de `main`. Si esa comprobación falla porque el archivo se corrigió más tarde, usa la copia de `main`.

## Fuente de verdad

Todo se extrae de las imágenes oficiales de fábrica y OTA de Google ([Google Android Images](https://developers.google.com/android/images), [páginas de OTA Beta](https://developer.android.com/about/versions/18/download-ota)). Nada se escribe a mano. Consulta [FILE-STRUCTURE](FILE-STRUCTURE.md) para ver cómo se dispone y [AI-AGENTS](AI-AGENTS.md) para el contrato de consumo.

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

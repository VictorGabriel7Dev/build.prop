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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · Español · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Política de seguridad

## Alcance

**Pixel Prop Builder** es un archivo de datos **públicos**, las propiedades de `build.prop` publicadas por Google en sus imágenes oficiales de fábrica y OTA, más el toolchain que las extrae. El repositorio no contiene secretos, credenciales ni datos privados, y los archivos `.prop` contienen solo propiedades de dispositivo disponibles públicamente.

Por tanto, los problemas relevantes para la seguridad se limitan al **toolchain** (los scripts de extracción y el workflow), por ejemplo:

- una dependencia o un paso de manejo de imágenes que podría ejecutar código no confiable durante la extracción
- una mala configuración del workflow que podría filtrar un token o publicar algo no deseado
- una preocupación de cadena de suministro en `requirements.sh` o los submódulos
- un archivo firmado (`index.json` o un `.prop`) cuya firma no se verifica con la clave de `keyring/`

## Reporte

Por favor, reporta de forma privada en lugar de abrir un issue público:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Incluye qué encontraste, cómo reproducirlo y el impacto. Recibirás un acuse de recibo y, una vez resuelto, crédito en el changelog si lo deseas.

## Fuera de alcance

- El contenido de los datos `.prop` en sí (son datos públicos de Google).
- Los dispositivos que faltan o están desactualizados, eso es un issue normal, no un reporte de seguridad.

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

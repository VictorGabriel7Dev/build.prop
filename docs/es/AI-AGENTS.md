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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · Español · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agentes de IA

Este corpus está construido para ser consumido por programas y agentes, no solo leído por personas. Esta página es el contrato de datos.

## Qué obtienes

- **`index.json`** en la raíz del repositorio: un manifiesto legible por máquina que mapea cada dispositivo a sus canales y al build más reciente de cada uno, con los campos clave de huella. Este es el punto de entrada, léelo primero.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: el `build.prop` completo y fusionado de un dispositivo y build exactos. Líneas planas `key=value`, una por propiedad.
- **Releases con fecha** etiquetadas `build-YYYYMMDD`: cada `.prop` adjunto individualmente, más `index.json`. Observa las releases para ser notificado de cada oleada.

## Forma de `index.json`

Un objeto JSON indexado por el codename del dispositivo. Cada dispositivo mapea el canal (`stable`/`beta`/`canary`) a los metadatos del build más reciente:

```json
{
  "devices": ["akita", "husky", "..."],
  "akita": {
    "stable": {
      "model": "Pixel 8a",
      "soc": "...",
      "first_api_level": "34",
      "security_patch": "2026-11-05",
      "android": "16",
      "build": "BP31.250610.004",
      "incremental": "16938170",
      "vbmeta_digest": "<sha256 hex>",
      "file": "akita/akita_16938170.prop"
    }
  }
}
```

Los nombres de los campos son estables; con el tiempo pueden añadirse nuevos campos, pero los existentes no se renombran. Localiza siempre el `.prop` mediante el campo `file`, no reconstruyas la ruta a mano.

## Forma de `.prop`

Cada `.prop` es el conjunto **completo** de propiedades de ese build, fusionado desde **todas las particiones** (system, system_ext, product, vendor, odm y las imágenes `_dlkm`), más el hash de verified boot `ro.boot.vbmeta.digest`. Es un archivo de propiedades plano: `key=value`, uno por línea, los comentarios empiezan con `#`. Analízalo como un `build.prop` estándar de Android.

## Cómo consumirlo

1. Obtén `index.json` (en bruto desde el repo, o desde el asset de la release más reciente).
2. Elige el dispositivo y el canal que necesitas, lee su `file`.
3. Obtén ese `.prop` (en bruto desde el repo, o el asset de release correspondiente).
4. Analiza las líneas `key=value`; ignora las líneas de comentario.

Prefiere los assets de release para una instantánea fija y puntual; prefiere el `raw` del repo para siempre lo más reciente.

## Contribuir como agente

Los contribuidores agentes y de automatización son bienvenidos, sujetos al mismo nivel de revisión que las personas. No edites a mano los `.prop` ni `index.json` (se regeneran); en su lugar, propón cambios en el toolchain. Consulta [CONTRIBUTING](../CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

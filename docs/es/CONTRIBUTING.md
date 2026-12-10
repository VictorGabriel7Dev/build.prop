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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · Español · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# Contribuir

Gracias por tu interés en **Pixel Prop Builder**. Este repositorio es un archivo actualizado automáticamente de datos reales de `build.prop` de Pixel más el pequeño toolchain que los extrae. Las contribuciones son bienvenidas, tanto de personas como de agentes.

## Qué es este proyecto

Los archivos `.prop` e `index.json` se **generan** a partir de las imágenes oficiales de fábrica y OTA de Google mediante los scripts de este repositorio y `.github/workflows/build.yml`. No se escriben a mano. El pipeline mantiene el corpus al día de forma automática y crea una release con fecha (`build-YYYYMMDD`) para cada oleada.

## Cómo ayudar

- **¿Falta un dispositivo, está mal o está obsoleto?** Abre un issue con el codename del dispositivo y el canal (stable/beta/canary). El archivo sigue lo que Google publica realmente, así que un dispositivo solo aparece una vez que hay una imagen disponible.
- **Mejora el toolchain.** Las correcciones a `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` o `gen_index.py` son bienvenidas: mejor cobertura de gestores de paquetes, manejo de imágenes más robusto, errores más claros.
- **Traducciones.** El README se distribuye en 22 idiomas y los docs en `docs/<lang>/`. Mantén una traducción fiel a la fuente en inglés y no toques los destinos de los enlaces, el código ni las rutas.

## Reglas

- **No edites a mano los archivos `.prop` ni `index.json`.** Se regeneran. Una edición manual se sobrescribe en la siguiente oleada. Corrige el extractor en su lugar.
- **Inglés** para el código, los comentarios y los mensajes de commit.
- Mantén la extracción **de bajo consumo de memoria y determinista** (una partición a la vez), tal como ya funcionan los scripts.
- Ejecuta `./requirements.sh` y luego la extracción localmente para verificar un cambio en el toolchain antes de abrir un PR.

## IA y agentes

Los contribuidores agentes son bienvenidos, sujetos al mismo nivel de revisión que las personas. `index.json` es un contrato legible por máquina y cada `.prop` es un archivo de clave/valor plano. Consulta [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) para el contrato de datos.

## Licencia

Al contribuir aceptas que tu contribución se licencia bajo la **GNU GPL-3.0-or-later** del proyecto.

<!-- doc-footer -->

---

> _Esta documentación se generó con Claude (Anthropic) y la mantiene VictorGabriel7Dev. Las correcciones y mejoras son bienvenidas, consulta [CONTRIBUTING.md](CONTRIBUTING.md)._

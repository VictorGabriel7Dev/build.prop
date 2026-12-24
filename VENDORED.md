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

# Vendored tools

The extractor runs on stock runners and on any clone. These helper tools are bundled so no
out-of-band host is needed. Each is third-party. `lpunpack.py` carries a
three-line provenance header on top of the upstream file, the rest is unmodified.

| File | Origin | License | sha256 |
|------|--------|---------|--------|
| `avbtool` | Android Open Source Project (`external/avb/avbtool`) | Apache-2.0 / MIT (see header) | `02aa3572eb00ff994761e9222ce8dbb1c73dc5cffa2733383498e18414bc7a5b` |
| `lpunpack.py` | Python port of AOSP `lpunpack` ([unix3dgforce/lpunpack](https://github.com/unix3dgforce/lpunpack)) | LGPL-3.0 | `150f200f63b2c386b6a459a39e5840b76f173bfd1d41aa4b028671c2aeedefb1` |
| `payload_dumper/` | git submodule `github.com/5ec1cff/payload-dumper` | see submodule | pinned by submodule commit |

Own code (GPL-3.0-or-later, VictorGabriel7Dev): `pixel_fullprop.py` (extractor), `pixel_factory.py`
(flashstation client + HTTP-range reader), `gen_index.py` (index generator).

Verify: `sha256sum avbtool lpunpack.py`.

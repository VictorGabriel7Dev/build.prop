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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · हिन्दी · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · [日本語](../ja/FILE-STRUCTURE.md) · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# फ़ाइल संरचना

कॉर्पस और रिपॉज़िटरी किस तरह व्यवस्थित हैं।

## शीर्ष स्तर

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

## डेटा डायरेक्टरियाँ

प्रत्येक डिवाइस की एक डायरेक्टरी होती है जिसका नाम उसके codename पर होता है (जैसे `akita/`, `husky/`)। अंदर प्रत्येक channel की `.prop` फ़ाइलें होती हैं, हाल के builds और पुराने builds दोनों की:

- `<codename>_<incremental>.prop`, stable
- `<codename>_beta_<incremental>.prop`, beta
- `<codename>_canary_<incremental>.prop`, canary

प्रत्येक channel के हाल के builds रखे जाते हैं (संग्रह बढ़ता जाता है)। `.prop` में क्या होता है इसके लिए [DATA-FORMAT](DATA-FORMAT.md) देखें।

## Toolchain

`pixel_fullprop.py` Google की आधिकारिक इमेज डाउनलोड करता है और पूर्ण `.prop` फ़ाइलें निकालता है, एक बार में एक build, EROFS, ext4, sparse और `super.img` इमेज को संभालते हुए। `requirements.sh` उसकी निर्भरताएँ स्थापित करता है। `gen_index.py` `index.json` को फिर से बनाता है। पाइपलाइन `.github/workflows/build.yml` में स्वचालित रूप से चलती है। अन्य shell स्क्रिप्ट मूल मैन्युअल तरीका हैं: `download_latest_ota_build.sh` एक इमेज को `dl/` में प्राप्त करता है और `extract_images.sh` उसे `.prop` में बदलता है, `ro.boot.vbmeta.digest` के बिना।

## दस्तावेज़ीकरण

`docs/` Wiki के लिए सत्य का स्रोत है: अंग्रेज़ी पृष्ठ `docs/*.md` में हैं, उनके अनुवाद `docs/<lang>/` में, और नेविगेशन हेडर तथा श्रेय फ़ुटर `.github/scripts/gen-doc-nav.py` द्वारा उत्पन्न किए जाते हैं। Wiki को `docs/` से `.github/scripts/gen_wiki.sh` द्वारा बनाया जाता है और `.github/workflows/wiki-sync.yml` द्वारा सिंक में रखा जाता है।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

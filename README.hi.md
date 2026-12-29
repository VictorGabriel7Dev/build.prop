<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  असली Pixel build.prop डेटा का ब्राउज़ करने योग्य, स्वतः-अपडेट होने वाला संग्रह
   सीधे Google की आधिकारिक factory और OTA इमेज से: पूर्ण, सभी पार्टीशन, vbmeta.digest के साथ।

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · हिन्दी · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*असली Pixel `build.prop` डेटा का एक ब्राउज़ करने योग्य, स्वतः-अपडेट होने वाला संग्रह, सीधे Google की आधिकारिक इमेज से*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

हर हालिया Pixel के लिए **प्रत्येक channel के हाल के builds** (stable, beta और canary) का एक संस्करणबद्ध संग्रह, जो सीधे Google की आधिकारिक factory और OTA इमेज से निकाला जाता है। प्रत्येक प्रविष्टि **पूर्ण** `build.prop` है, जो **हर पार्टीशन** (system, system_ext, product, vendor, odm और `_dlkm` इमेज) से विलय किया गया है, और **`ro.boot.vbmeta.digest`** (verified boot hash) रखता है। सब कुछ रिपॉज़िटरी में संग्रहीत होता है, मशीन-पठनीय `index.json` में अनुक्रमित होता है, और release एसेट के रूप में प्रकाशित किया जाता है। किसी टूलिंग की आवश्यकता नहीं।

## डेटा प्राप्त करें

तीन तरीके, किसी सेटअप की आवश्यकता नहीं:

- **रिपॉज़िटरी ब्राउज़ करें**, [`<codename>/`](.) खोलें और एक फ़ाइल चुनें। channel के अनुसार नामकरण:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, एक मशीन-पठनीय मेनिफ़ेस्ट जो प्रत्येक डिवाइस और channel को उसके नवीनतम build से मैप करता है, जिसमें `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` और `vbmeta_digest` होते हैं। स्वचालन और टूलिंग के लिए आदर्श।
- **Releases**, प्रत्येक डेटा लहर एक [release](https://github.com/VictorGabriel7Dev/build.prop/releases) है जिसका टैग `build-YYYYMMDD` है, जिसमें उस लहर की `.prop` फ़ाइलें अलग-अलग संलग्न होती हैं, साथ में `index.json`।

**सत्यापित करें:** रिपॉज़िटरी में `index.json` और उसके `builds` में सूचीबद्ध प्रत्येक `.prop` का एक अलग Ed25519 हस्ताक्षर (`<path>.sig`) होता है, जिसे `keyring/` में मौजूद सार्वजनिक कुंजी के विरुद्ध जाँचा जा सकता है, इसलिए डेटा को स्वतंत्र रूप से सत्यापित किया जा सकता है।

प्रत्येक `.prop` उस सटीक डिवाइस और build के लिए प्रॉपर्टीज़ का पूर्ण, व्यवस्थित सेट है, सभी पार्टीशन, साथ में `ro.boot.vbmeta.digest`।

## इसमें क्या है

- **हर हालिया Pixel डिवाइस** (Pixel 6 और नया)।
- **प्रति डिवाइस तीन channel**, stable, beta और canary, प्रत्येक के नवीनतम builds, यह इस पर निर्भर करता है कि Google वास्तव में क्या प्रकाशित करता है। कुछ बिल्कुल नए डिवाइस के पास canary पर अभी भी केवल एक या दो build होते हैं।
- **पूर्ण `build.prop`** प्रति build (~300-390 प्रॉपर्टीज़), सभी पार्टीशन से विलय किया गया।
- **`vbmeta.digest`** (verified boot hash) प्रॉपर्टीज़ के साथ संग्रहीत।

## स्वयं एक बनाएँ

किसी `.prop` को डाउनलोड करने के बजाय स्थानीय रूप से निकालने के लिए, आपको Bash के साथ Linux और Python 3.9 या नया संस्करण चाहिए। `requirements.sh` बाकी सब कुछ (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` और कुछ सामान्य टूल) आपके डिस्ट्रिब्यूशन के पैकेज मैनेजर से स्थापित करता है।

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` अल्पविराम से अलग किए गए एक या अधिक codenames लेता है, `--tracks` `stable`, `beta` और `canary` में से कोई भी, और `--per-track` यह कि प्रत्येक के कितने हाल के builds चाहिए। समर्थित डिवाइस वे हैं जिनकी factory या OTA इमेज [Google Android Images](https://developers.google.com/android/images) और [Beta OTA पृष्ठों](https://developer.android.com/about/versions/18/download-ota) पर उपलब्ध हैं। प्रत्येक build कुछ गीगाबाइट का डाउनलोड है। EROFS, ext4, sparse और `super.img` इमेज संभाली जाती हैं।

## स्वचालन

संग्रह स्वचालित रूप से अद्यतन रहता है। जैसे ही Google नए builds प्रकाशित करता है, उन्हें निकाला जाता है (पूर्ण, सभी पार्टीशन, `vbmeta.digest` के साथ), नई `.prop` फ़ाइलें `<codename>/` के अंतर्गत कमिट की जाती हैं, `index.json` को ताज़ा किया जाता है, और एक दिनांकित release (`build-YYYYMMDD`) बनाई जाती है ताकि प्रत्येक लहर की सूचना वॉचर्स को मिल जाए।

पाइपलाइन `.github/workflows/build.yml` है। इसे चुने हुए डिवाइस और channels के लिए मांग पर (`workflow_dispatch`) भी चलाया जा सकता है।

## AI एजेंट

यह कॉर्पस प्रोग्रामों और एजेंटों द्वारा उपभोग किए जाने के लिए बनाया गया है, केवल लोगों द्वारा पढ़े जाने के लिए नहीं। `index.json` एक मशीन-पठनीय अनुबंध है (डिवाइस, channel, नवीनतम build, मुख्य fingerprint फ़ील्ड के साथ), प्रत्येक `.prop` एक सादी key/value फ़ाइल है, और प्रत्येक दिनांकित release अपनी लहर की `.prop` फ़ाइलों को अलग-अलग संलग्न करती है। एजेंट और स्वचालन योगदानकर्ताओं का स्वागत है, जिन्हें मनुष्यों के समान ही समीक्षा मानक पर रखा जाता है। डेटा अनुबंध और इसे कैसे उपभोग करें, इसके लिए [`docs/AI-AGENTS.md`](docs/hi/AI-AGENTS.md) देखें।

## दस्तावेज़ीकरण

पूर्ण दस्तावेज़ीकरण [Wiki](../../wiki) में उपलब्ध है, प्रति भाषा एक पृष्ठ। यह डेटा प्रारूप, कॉर्पस की फ़ाइल संरचना और एजेंट अनुबंध को कवर करता है।

- [AI एजेंट](docs/hi/AI-AGENTS.md), प्रोग्रामों और एजेंटों के लिए डेटा अनुबंध।
- [डेटा प्रारूप](docs/hi/DATA-FORMAT.md), प्रत्येक `.prop` और `index.json` फ़ील्ड का क्या अर्थ है।
- [फ़ाइल संरचना](docs/hi/FILE-STRUCTURE.md), कॉर्पस और रिपॉज़िटरी किस तरह व्यवस्थित हैं।

## आभार

यह परियोजना **[@T3SL4](https://github.com/0x11DFE)** द्वारा बनाई गई **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** का एक फ़ोर्क है, जिसने OTA-से-prop निष्कर्षण पाइपलाइन की शुरुआत की। मूल कार्य का पूरा श्रेय उसके लेखक को जाता है।

## यह भी देखें

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: एक छोटे Go CLI से Telegram को ऑब्जेक्ट स्टोर के रूप में उपयोग करें।

## संपर्क

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## ट्रेडमार्क

Android, Pixel और Google, Google LLC के ट्रेडमार्क हैं। यह परियोजना सार्वजनिक रूप से उपलब्ध डेटा का एक स्वतंत्र संग्रह है और Google से संबद्ध, समर्थित या प्रायोजित नहीं है।

## लाइसेंस

**GNU GPL-3.0-or-later**, [LICENSE](LICENSE) देखें। कॉपीलेफ्ट: जो कोई भी संशोधित संस्करण वितरित करता है, उसे उसका स्रोत समान शर्तों के तहत उपलब्ध कराना होगा।

## टैग

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · हिन्दी · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# डेटा प्रारूप

कॉर्पस के प्रत्येक हिस्से का क्या अर्थ है।

## `.prop` फ़ाइलें

प्रत्येक `<codename>/<codename>[_<channel>]_<incremental>.prop` एक सटीक डिवाइस और build के लिए **पूर्ण** `build.prop` है, मानक Android प्रॉपर्टीज़ प्रारूप में:

- `key=value`, प्रति पंक्ति एक प्रॉपर्टी।
- `#` से शुरू होने वाली पंक्तियाँ टिप्पणियाँ हैं (केवल हेडर बैनर)।
- प्रॉपर्टीज़ **हर पार्टीशन से विलय की जाती हैं**: system, system_ext, product, vendor, odm और `_dlkm` इमेज। एक असली डिवाइस `build.prop` को इन सबसे संयोजित करता है। कॉर्पस उस संयोजित दृश्य को पुनरुत्पादित करता है।
- verified-boot hash को **`ro.boot.vbmeta.digest`** के रूप में शामिल किया गया है (डिवाइस के `vbmeta` का लोअरकेस hex SHA-256), प्रॉपर्टीज़ के साथ।
- गिनती आमतौर पर प्रति build ~300-390 प्रॉपर्टीज़ होती है।

Channel को फ़ाइल नाम में एन्कोड किया जाता है: कोई infix नहीं = stable, `_beta_` = beta, `_canary_` = canary। `<incremental>` Google का build incremental नंबर है।

## `index.json`

रिपॉज़िटरी रूट पर एक मशीन-पठनीय मेनिफ़ेस्ट। शीर्ष-स्तरीय `devices` codenames की क्रमबद्ध सूची है। प्रत्येक codename channel को नवीनतम build के मेटाडेटा से मैप करता है:

| फ़ील्ड | अर्थ |
|---|---|
| `model` | मार्केटिंग नाम (जैसे `Pixel 8a`)। |
| `soc` | System-on-chip। |
| `first_api_level` | `ro.product.first_api_level` (वह API जिस पर डिवाइस लॉन्च हुआ)। |
| `security_patch` | `ro.build.version.security_patch`। |
| `android` | Android संस्करण। |
| `build` | Build ID (जैसे `BP31.250610.004`)। |
| `incremental` | Build incremental नंबर। |
| `vbmeta_digest` | इस build के लिए `ro.boot.vbmeta.digest`। |
| `file` | `.prop` का रिपॉज़िटरी-सापेक्ष पथ। फ़ाइल का पता लगाने के लिए इसका उपयोग करें। |

मौजूदा फ़ील्ड नाम स्थिर हैं। नए फ़ील्ड जोड़े जा सकते हैं, किसी का नाम नहीं बदला जाता।

## Releases

प्रत्येक डेटा लहर एक release है जिसका टैग `build-YYYYMMDD` है, जिसमें प्रत्येक `.prop` अलग-अलग संलग्न होता है साथ में `index.json`। पिन किए गए स्नैपशॉट के लिए एक release का उपयोग करें, या हमेशा-नवीनतम के लिए रिपॉज़िटरी `raw` का।

## सत्य का स्रोत

सब कुछ Google की आधिकारिक factory और OTA इमेज से निकाला जाता है ([Google Android Images](https://developers.google.com/android/images), [Beta OTA pages](https://developer.android.com/about/versions/17/download-ota))। कुछ भी हाथ से नहीं लिखा जाता। यह कैसे व्यवस्थित है इसके लिए [FILE-STRUCTURE](FILE-STRUCTURE.md) और उपभोग अनुबंध के लिए [AI-AGENTS](AI-AGENTS.md) देखें।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

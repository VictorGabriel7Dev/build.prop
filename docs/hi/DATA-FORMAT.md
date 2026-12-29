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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · हिन्दी · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# डेटा प्रारूप

कॉर्पस के प्रत्येक हिस्से का क्या अर्थ है।

## `.prop` फ़ाइलें

प्रत्येक `<codename>/<codename>[_<channel>]_<incremental>.prop` एक सटीक डिवाइस और build के लिए **पूर्ण** `build.prop` है, मानक Android प्रॉपर्टीज़ प्रारूप में:

- `key=value`, प्रति पंक्ति एक प्रॉपर्टी।
- `#` से शुरू होने वाली पंक्तियाँ टिप्पणियाँ हैं (केवल हेडर बैनर)।
- प्रॉपर्टीज़ **हर पार्टीशन से विलय की जाती हैं**: system, system_ext, product, vendor, odm और `_dlkm` इमेज। एक असली डिवाइस `build.prop` को इन सबसे संयोजित करता है। कॉर्पस उस संयोजित दृश्य को पुनरुत्पादित करता है।
- verified-boot hash को **`ro.boot.vbmeta.digest`** के रूप में शामिल किया गया है (डिवाइस के `vbmeta` का लोअरकेस hex SHA-256), प्रॉपर्टीज़ के साथ। प्रत्येक पूर्ण build में यह होता है।
- गिनती आमतौर पर प्रति build ~300-390 प्रॉपर्टीज़ होती है। जिस फ़ाइल में कोई पार्टीशन न हो या 250 से कम प्रॉपर्टीज़ हों, वह अधूरा निष्कर्षण है, जिसे रिपॉज़िटरी में रखा जाता है पर `index.json` में सूचीबद्ध नहीं किया जाता।

Channel को फ़ाइल नाम में एन्कोड किया जाता है: कोई infix नहीं = stable (`index.json` में `release` channel), `_beta_` = beta, `_canary_` = canary। `<incremental>` Google का build incremental नंबर है।

## `index.json`

रिपॉज़िटरी रूट पर एक मशीन-पठनीय मेनिफ़ेस्ट। दो शीर्ष-स्तरीय फ़ील्ड: `generated`, वह UTC टाइमस्टैम्प जिस पर मेनिफ़ेस्ट बनाया गया (`YYYY-MM-DDTHH:MM:SSZ`), और `devices`, codename द्वारा कुंजीबद्ध एक ऑब्जेक्ट (codenames क्रमबद्ध)। प्रत्येक codename हार्डवेयर मेटाडेटा (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) और एक `channels` मैप रखता है। प्रत्येक channel (`release`, `beta`, `canary`) अपने नवीनतम build का वर्णन करता है और हाल के builds को सूचीबद्ध करता है:

| फ़ील्ड | अर्थ |
|---|---|
| `model` | मार्केटिंग नाम (जैसे `Pixel 8a`)। डिवाइस स्तर। |
| `soc` | System-on-chip। डिवाइस स्तर। |
| `first_api_level` | `ro.product.first_api_level` (वह API जिस पर डिवाइस लॉन्च हुआ)। डिवाइस स्तर। |
| `vbmeta_public_key_digest` | उस सार्वजनिक कुंजी का SHA-256 जो डिवाइस के `vbmeta` को सत्यापित करती है, हर channel में एक ही। Android 16 से बूटलोडर इस digest को `ro.boot.vbmeta.public_key_digest` के रूप में उपलब्ध कराता है, इसलिए यह `.prop` फ़ाइलों का हिस्सा नहीं है। डिवाइस स्तर। |
| `latest` | channel के नवीनतम `.prop` का रिपॉज़िटरी-सापेक्ष पथ। `builds[0].prop` के बराबर। |
| `build` | नवीनतम build की Build ID (जैसे `BP31.250610.004`)। |
| `incremental` | नवीनतम build का build incremental नंबर। |
| `security_patch` | नवीनतम build का `ro.build.version.security_patch`। |
| `android` | नवीनतम build का Android संस्करण। |
| `vbmeta_digest` | नवीनतम build का `ro.boot.vbmeta.digest`। |
| `source` | वह पाइपलाइन जिसने कमिट किए गए कॉर्पस को बनाया (`ci` या `seed`)। |
| `builds` | channel के हाल के builds, नवीनतम पहले (अधिकतम 8)। प्रत्येक प्रविष्टि: `prop` (रिपॉज़िटरी-सापेक्ष `.prop` पथ), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`। |
| `archive` | channel के उन पुराने पूर्ण builds के incremental नंबर जो अब भी रिपॉज़िटरी में हैं, नवीनतम पहले। केवल तब मौजूद जब ऐसे builds हों। डिवाइस और incremental मिलकर एक channel में एक ही build की पहचान करते हैं, इसलिए channel का अनुमान लगाने के बजाय build को यहाँ या `builds` में खोजें। |

मौजूदा फ़ील्ड नाम स्थिर हैं। नए फ़ील्ड जोड़े जा सकते हैं, किसी का नाम नहीं बदला जाता। जिस फ़ील्ड का स्रोत build में कोई मान नहीं होता उसे छोड़ दिया जाता है, इसलिए `prop` और `incremental` को छोड़कर build के सभी फ़ील्ड को वैकल्पिक मानें।

## Releases

प्रत्येक डेटा लहर एक release है जिसका टैग `build-YYYYMMDD` है (उसी दिन की दूसरी लहर को `.2` मिलता है), जिसमें उस लहर की `.prop` फ़ाइलें अलग-अलग संलग्न होती हैं, साथ में `index.json`। पूरे संग्रह के पिन किए गए स्नैपशॉट के लिए release के टैग का उपयोग करें। हमेशा-नवीनतम डेटा के लिए `main` ब्रांच से `raw` का उपयोग करें।

## हस्ताक्षर

`index.json` और उसके `builds` में सूचीबद्ध प्रत्येक `.prop` के बगल में `<path>.sig` पर एक अलग हस्ताक्षर होता है: एक पंक्ति, `fp-victorgabriel7dev-buildprop-v1:<base64>`, जहाँ base64 फ़ाइल के बाइट्स के लोअरकेस hex SHA-256 पर एक Ed25519 हस्ताक्षर है। सार्वजनिक कुंजी raw (32 बाइट) रूप में `keyring/fp-victorgabriel7dev-buildprop-v1.pub` पर प्रकाशित है, इसलिए feed को स्वतंत्र रूप से सत्यापित किया जा सकता है: फ़ाइल का SHA-256 hex फिर से गणना करें, `.sig` को base64 से डिकोड करें, और किसी भी Ed25519 सत्यापक से उसे उस कुंजी के विरुद्ध जाँचें। हस्ताक्षर लागू करने वाला उपभोक्ता प्रत्येक फ़ाइल के बगल में `<path>.sig` प्राप्त करता है और बेमेल या अनुपस्थित हस्ताक्षर पर अस्वीकार कर देता है। केवल `archive` में सूचीबद्ध builds में हस्ताक्षर नहीं भी हो सकता है, और release एसेट के साथ `.sig` फ़ाइलें नहीं आतीं। हर डेटा लहर के थोड़ी देर बाद नए हस्ताक्षर `main` पर प्रकाशित होते हैं: वहाँ हस्ताक्षर पुराना या अनुपस्थित मिलने पर फ़ाइल को बिना सत्यापन स्वीकार करने के बजाय बाद में फिर कोशिश करें। release का टैग उनसे पहले बनाया जाता है और कभी नहीं बदलता: वहाँ का `index.json` सत्यापित नहीं होता, और उससे ली गई `.prop` को `main` पर मौजूद उसके `.sig` के विरुद्ध जाँचा जाता है। यदि यह जाँच इसलिए विफल हो कि फ़ाइल को बाद में सुधारा गया था, तो `main` पर मौजूद प्रति का उपयोग करें।

## सत्य का स्रोत

सब कुछ Google की आधिकारिक factory और OTA इमेज से निकाला जाता है ([Google Android Images](https://developers.google.com/android/images), [Beta OTA पृष्ठ](https://developer.android.com/about/versions/18/download-ota))। कुछ भी हाथ से नहीं लिखा जाता। यह कैसे व्यवस्थित है इसके लिए [FILE-STRUCTURE](FILE-STRUCTURE.md) और उपभोग अनुबंध के लिए [AI-AGENTS](AI-AGENTS.md) देखें।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

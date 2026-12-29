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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · हिन्दी · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI एजेंट

यह कॉर्पस प्रोग्रामों और एजेंटों द्वारा उपभोग किए जाने के लिए बनाया गया है, केवल लोगों द्वारा पढ़े जाने के लिए नहीं। यह पृष्ठ डेटा अनुबंध है।

## आपको क्या मिलता है

- **`index.json`** रिपॉज़िटरी रूट पर: एक मशीन-पठनीय मेनिफ़ेस्ट जो प्रत्येक डिवाइस को उसके channels से मैप करता है, प्रत्येक channel अपने हालिया builds और नवीनतम के fingerprint फ़ील्ड के साथ। यह प्रवेश बिंदु है, इसे पहले पढ़ें।
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: एक सटीक डिवाइस और build के लिए पूर्ण, विलय किया गया `build.prop`। सादी `key=value` पंक्तियाँ, प्रति प्रॉपर्टी एक।
- **दिनांकित releases** जिनका टैग `build-YYYYMMDD` है: उस लहर की `.prop` फ़ाइलें अलग-अलग संलग्न, साथ में `index.json`। प्रत्येक लहर की सूचना पाने के लिए releases को वॉच करें।

## `index.json` की संरचना

`devices` प्रत्येक codename को उसके हार्डवेयर मेटाडेटा (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) और एक `channels` मैप से मैप करता है। प्रत्येक channel (stable के लिए `release`, `beta`, `canary`) अपने नवीनतम build के फ़ील्ड रखता है, साथ ही हालिया builds की एक `builds` सूची, नवीनतम पहले:

```json
{
  "generated": "2026-12-15T05:59:47Z",
  "devices": {
    "akita": {
      "model": "Pixel 8a",
      "soc": "Google Tensor G3",
      "first_api_level": 34,
      "vbmeta_public_key_digest": "<sha256 hex>",
      "channels": {
        "release": {
          "latest": "akita/akita_16937301.prop",
          "build": "CP4A.261205.008.B2",
          "incremental": "16937301",
          "security_patch": "2026-12-05",
          "android": "17",
          "vbmeta_digest": "<sha256 hex>",
          "source": "ci",
          "builds": [
            {
              "prop": "akita/akita_16937301.prop",
              "build": "CP4A.261205.008.B2",
              "incremental": "16937301",
              "security_patch": "2026-12-05",
              "android": "17",
              "vbmeta_digest": "<sha256 hex>"
            }
          ],
          "archive": ["16820155", "16712086"]
        }
      }
    }
  }
}
```

फ़ील्ड नाम स्थिर हैं। समय के साथ नए फ़ील्ड जोड़े जा सकते हैं पर मौजूदा का नाम नहीं बदला जाता। किसी `.prop` का पता लगाने के लिए `latest` फ़ील्ड (या कोई भी `builds[].prop`) का उपयोग करें, पथ को हाथ से पुनर्निर्मित न करें। बिना मान वाले फ़ील्ड छोड़ दिए जाते हैं।

जो पुराने पूर्ण builds अब भी रिपॉज़िटरी में हैं, वे channel के `archive` में incremental के अनुसार सूचीबद्ध हैं, और यह फ़ील्ड केवल तब मौजूद होता है जब ऐसे builds हों। डिवाइस और incremental मिलकर एक channel में एक ही build की पहचान करते हैं, इसलिए कोई build किस channel का है यह जानने के लिए उसका incremental `builds` और `archive` में खोजें। Build ID से channel का अनुमान न लगाएँ।

## `.prop` की संरचना

प्रत्येक `.prop` उस build के लिए **पूर्ण** प्रॉपर्टी सेट है, जो **हर पार्टीशन** (system, system_ext, product, vendor, odm और `_dlkm` इमेज) से विलय किया गया है, साथ में verified-boot hash `ro.boot.vbmeta.digest`। यह एक सादी प्रॉपर्टीज़ फ़ाइल है: `key=value`, प्रति पंक्ति एक, टिप्पणियाँ `#` से शुरू होती हैं। इसे एक मानक Android `build.prop` के रूप में पार्स करें।

## कैसे उपभोग करें

1. `index.json` को रिपॉज़िटरी से raw प्राप्त करें।
2. अपनी ज़रूरत का डिवाइस और channel चुनें, उसका `latest` (या कोई भी `builds[].prop`) पढ़ें।
3. उस `.prop` को रिपॉज़िटरी से raw प्राप्त करें।
4. `key=value` पंक्तियाँ पार्स करें, टिप्पणी पंक्तियों को अनदेखा करें।
5. जो आपने प्राप्त किया है उस पर भरोसा करने के लिए `main` ब्रांच में `<path>.sig` पर मौजूद उसके अलग हस्ताक्षर को सत्यापित करें, देखें [DATA-FORMAT](DATA-FORMAT.md)।

हमेशा-नवीनतम डेटा के लिए `main` ब्रांच से `raw` प्राप्त करें। पिन किए गए, समय-विशिष्ट स्नैपशॉट के लिए किसी release के टैग से `raw` प्राप्त करें: उसमें उस लहर तक का पूरा संग्रह होता है।

## एक एजेंट के रूप में योगदान

एजेंट और स्वचालन योगदानकर्ताओं का स्वागत है, जिन्हें मनुष्यों के समान ही समीक्षा मानक पर रखा जाता है। `.prop` या `index.json` को हाथ से संपादित न करें (वे पुनर्जनित होते हैं)। इसके बजाय toolchain में बदलाव प्रस्तावित करें। देखें [CONTRIBUTING](CONTRIBUTING.md)।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · हिन्दी · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# योगदान

**Pixel Prop Builder** में आपकी रुचि के लिए धन्यवाद। यह रिपॉज़िटरी असली Pixel `build.prop` डेटा का एक स्वतः-अपडेट होने वाला संग्रह है, साथ ही वह छोटी toolchain जो इसे निकालती है। योगदान का स्वागत है, लोगों और एजेंटों दोनों से।

## यह परियोजना क्या है

`.prop` फ़ाइलें और `index.json` इस रिपॉज़िटरी की स्क्रिप्ट और `.github/workflows/build.yml` द्वारा Google की आधिकारिक factory और OTA इमेज से **उत्पन्न** किए जाते हैं। वे हाथ से नहीं लिखे जाते। पाइपलाइन कॉर्पस को स्वचालित रूप से वर्तमान रखती है और प्रत्येक लहर के लिए एक दिनांकित release (`build-YYYYMMDD`) बनाती है।

## कैसे मदद करें

- **कोई डिवाइस गायब, गलत या पुराना है?** डिवाइस codename और channel (stable/beta/canary) के साथ एक issue खोलें। यह संग्रह उसका अनुसरण करता है जो Google वास्तव में प्रकाशित करता है, इसलिए एक डिवाइस तभी दिखाई देता है जब कोई इमेज उपलब्ध हो।
- **Toolchain में सुधार करें।** `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` या `gen_index.py` में सुधार का स्वागत है: बेहतर पैकेज-मैनेजर कवरेज, अधिक मज़बूत इमेज हैंडलिंग, स्पष्ट त्रुटियाँ।
- **अनुवाद।** README 22 भाषाओं में और docs `docs/<lang>/` में आते हैं। अनुवाद को अंग्रेज़ी स्रोत के प्रति निष्ठावान रखें और link targets, code या paths को न छुएँ।

## नियम

- **`.prop` फ़ाइलों या `index.json` को हाथ से संपादित न करें।** वे पुनर्जनित होते हैं। एक मैन्युअल संपादन अगली लहर पर अधिलेखित हो जाता है। इसके बजाय extractor को ठीक करें।
- code, टिप्पणियों और commit संदेशों के लिए **अंग्रेज़ी**।
- निष्कर्षण को **कम-मेमोरी और नियतात्मक** रखें (एक बार में एक पार्टीशन), जैसा कि स्क्रिप्ट पहले से काम करती हैं।
- PR खोलने से पहले किसी toolchain बदलाव को सत्यापित करने के लिए स्थानीय रूप से `./requirements.sh` फिर निष्कर्षण चलाएँ।

## AI और एजेंट

एजेंट योगदानकर्ताओं का स्वागत है, जिन्हें मनुष्यों के समान ही समीक्षा मानक पर रखा जाता है। `index.json` एक मशीन-पठनीय अनुबंध है और प्रत्येक `.prop` एक सादी key/value फ़ाइल है। डेटा अनुबंध के लिए देखें [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md)।

## लाइसेंस

योगदान करके आप सहमत होते हैं कि आपका योगदान परियोजना के **GNU GPL-3.0-or-later** के तहत लाइसेंस्ड है।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · हिन्दी · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# सुरक्षा नीति

## दायरा

**Pixel Prop Builder** **सार्वजनिक** डेटा का एक संग्रह है, यानी वे `build.prop` प्रॉपर्टीज़ जो Google अपनी आधिकारिक factory और OTA इमेज में प्रकाशित करता है, साथ ही वह toolchain जो इसे निकालती है। रिपॉज़िटरी में कोई रहस्य, क्रेडेंशियल या निजी डेटा नहीं है, और `.prop` फ़ाइलों में केवल सार्वजनिक रूप से उपलब्ध डिवाइस प्रॉपर्टीज़ होती हैं।

इसलिए सुरक्षा-संबंधी मुद्दे **toolchain** तक सीमित हैं (निष्कर्षण स्क्रिप्ट और workflow), उदाहरण के लिए:

- कोई निर्भरता या इमेज-हैंडलिंग चरण जो निष्कर्षण के दौरान अविश्वस्त कोड चला सकता है
- workflow का कोई गलत कॉन्फ़िगरेशन जो किसी token को लीक कर सकता है या कुछ अनपेक्षित प्रकाशित कर सकता है
- `requirements.sh` या submodule(s) में कोई supply-chain चिंता
- कोई हस्ताक्षरित फ़ाइल (`index.json` या कोई `.prop`) जिसका हस्ताक्षर `keyring/` में मौजूद कुंजी से सत्यापित नहीं होता

## रिपोर्टिंग

कृपया सार्वजनिक issue खोलने के बजाय निजी तौर पर रिपोर्ट करें:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

आपने जो पाया, उसे कैसे पुनरुत्पादित करें, और उसका प्रभाव शामिल करें। आपको एक पावती मिलेगी और, समाधान हो जाने पर, यदि आप चाहें तो changelog में श्रेय।

## दायरे में नहीं

- स्वयं `.prop` डेटा की सामग्री (यह सार्वजनिक Google डेटा है)।
- गायब या पुराने डिवाइस, यह एक सामान्य issue है, सुरक्षा रिपोर्ट नहीं।

<!-- doc-footer -->

---

> _यह दस्तावेज़ Claude (Anthropic) से तैयार किया गया है और इसे VictorGabriel7Dev द्वारा अनुरक्षित किया जाता है। सुधार और संशोधन का स्वागत है, देखें [CONTRIBUTING.md](CONTRIBUTING.md)।_

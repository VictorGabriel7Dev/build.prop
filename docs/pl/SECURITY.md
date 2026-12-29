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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · Polski · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Polityka bezpieczeństwa

## Zakres

**Pixel Prop Builder** to archiwum danych **publicznych**, właściwości `build.prop` publikowanych przez Google w jego oficjalnych obrazach fabrycznych i OTA, oraz łańcuch narzędzi, który je wyodrębnia. Repozytorium nie przechowuje żadnych sekretów, poświadczeń ani danych prywatnych, a pliki `.prop` zawierają wyłącznie publicznie dostępne właściwości urządzeń.

Kwestie istotne dla bezpieczeństwa ograniczają się zatem do **łańcucha narzędzi** (skryptów wyodrębniających i workflow), na przykład:

- zależność lub krok obsługi obrazu, który mógłby uruchomić niezaufany kod podczas ekstrakcji
- błędna konfiguracja workflow, która mogłaby ujawnić token lub opublikować coś niezamierzonego
- problem z łańcuchem dostaw w `requirements.sh` lub w submodułach
- podpisany plik (`index.json` lub `.prop`), którego podpis nie przechodzi weryfikacji kluczem z `keyring/`

## Zgłaszanie

Prosimy o zgłaszanie prywatnie, zamiast otwierania publicznego zgłoszenia:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Dołącz informację o tym, co udało się znaleźć, jak to odtworzyć oraz jaki jest wpływ. Otrzymasz potwierdzenie, a po rozwiązaniu problemu, jeśli chcesz, wzmiankę w changelogu.

## Poza zakresem

- Treść samych danych `.prop` (to publiczne dane Google).
- Urządzenia, których brakuje lub które są nieaktualne, to zwykłe zgłoszenie, a nie raport bezpieczeństwa.

<!-- doc-footer -->

---

> _Ta dokumentacja została wygenerowana za pomocą Claude (Anthropic) i jest utrzymywana przez VictorGabriel7Dev. Poprawki i ulepszenia są mile widziane, zobacz [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · [한국어](../ko/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · Português · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# Política de segurança

## Escopo

O **Pixel Prop Builder** é um arquivo de dados **públicos**, as propriedades do `build.prop` publicadas pelo Google em suas imagens oficiais de fábrica e OTA, mais a toolchain que as extrai. O repositório não contém segredos, credenciais ou dados privados, e os arquivos `.prop` contêm apenas propriedades de aparelhos publicamente disponíveis.

Questões relevantes para segurança, portanto, limitam-se à **toolchain** (os scripts de extração e o workflow), por exemplo:

- uma dependência ou etapa de tratamento de imagem que possa executar código não confiável durante a extração
- uma má configuração de workflow que possa vazar um token ou publicar algo não intencional
- uma preocupação de cadeia de suprimentos em `requirements.sh` ou no(s) submódulo(s)
- um arquivo assinado (`index.json` ou um `.prop`) cuja assinatura não confere com a chave em `keyring/`

## Como reportar

Por favor, reporte de forma privada em vez de abrir uma issue pública:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

Inclua o que você encontrou, como reproduzir e o impacto. Você receberá uma confirmação e, uma vez tratado, crédito no changelog, se desejar.

## Fora do escopo

- O conteúdo dos dados `.prop` em si (são dados públicos do Google).
- Aparelhos que estejam faltando ou desatualizados, isso é uma issue normal, não um reporte de segurança.

<!-- doc-footer -->

---

> _Esta documentação foi gerada com o Claude (Anthropic) e é mantida por VictorGabriel7Dev. Correções e melhorias são bem-vindas, veja [CONTRIBUTING.md](CONTRIBUTING.md)._

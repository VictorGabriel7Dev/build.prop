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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · Português · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Formato dos dados

O que cada parte do corpus significa.

## Os arquivos `.prop`

Cada `<codename>/<codename>[_<channel>]_<incremental>.prop` é o `build.prop` **completo** de um aparelho e build exatos, no formato padrão de propriedades do Android:

- `key=value`, uma propriedade por linha.
- Linhas começando com `#` são comentários (apenas o banner de cabeçalho).
- As propriedades são **mescladas de todas as partições**: system, system_ext, product, vendor, odm e as imagens `_dlkm`. Um aparelho real compõe o `build.prop` a partir de todas elas; o corpus reproduz essa visão composta.
- O hash do verified boot é incluído como **`ro.boot.vbmeta.digest`** (SHA-256 em hexadecimal minúsculo do `vbmeta` do aparelho), junto das propriedades.
- A contagem costuma ser de ~300-390 propriedades por build.

O canal é codificado no nome do arquivo: sem infixo = stable, `_beta_` = beta, `_canary_` = canary. O `<incremental>` é o número incremental de build do Google.

## `index.json`

Um manifesto legível por máquina na raiz do repositório. O `devices` de nível superior é a lista ordenada de codenames; cada codename mapeia o canal para os metadados do build mais recente:

| Campo | Significado |
|---|---|
| `model` | Nome de marketing (ex.: `Pixel 8a`). |
| `soc` | System-on-chip. |
| `first_api_level` | `ro.product.first_api_level` (a API com que o aparelho foi lançado). |
| `security_patch` | `ro.build.version.security_patch`. |
| `android` | Versão do Android. |
| `build` | Build ID (ex.: `BP31.250610.004`). |
| `incremental` | Número incremental de build. |
| `vbmeta_digest` | O `ro.boot.vbmeta.digest` deste build. |
| `file` | Caminho relativo ao repositório para o `.prop`. Use isto para localizar o arquivo. |

Os nomes de campos existentes são estáveis; novos campos podem ser adicionados, nenhum é renomeado.

## Releases

Cada leva de dados é uma release com a tag `build-YYYYMMDD`, com cada `.prop` anexado individualmente mais o `index.json`. Use uma release para um snapshot fixo, ou o `raw` do repositório para o sempre-mais-recente.

## Fonte da verdade

Tudo é extraído das imagens oficiais de fábrica e OTA do Google ([Google Android Images](https://developers.google.com/android/images), [páginas de OTA Beta](https://developer.android.com/about/versions/17/download-ota)). Nada é escrito à mão; veja [FILE-STRUCTURE](FILE-STRUCTURE.md) para saber como é organizado e [AI-AGENTS](AI-AGENTS.md) para o contrato de consumo.

<!-- doc-footer -->

---

> _Esta documentação foi gerada com o Claude (Anthropic) e é mantida por VictorGabriel7Dev. Correções e melhorias são bem-vindas, veja [CONTRIBUTING.md](CONTRIBUTING.md)._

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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · Português · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# Formato dos dados

O que cada parte do corpus significa.

## Os arquivos `.prop`

Cada `<codename>/<codename>[_<channel>]_<incremental>.prop` é o `build.prop` **completo** de um aparelho e build exatos, no formato padrão de propriedades do Android:

- `key=value`, uma propriedade por linha.
- Linhas começando com `#` são comentários (apenas o banner de cabeçalho).
- As propriedades são **mescladas de todas as partições**: system, system_ext, product, vendor, odm e as imagens `_dlkm`. Um aparelho real compõe o `build.prop` a partir de todas elas. O corpus reproduz essa visão composta.
- O hash do verified boot é incluído como **`ro.boot.vbmeta.digest`** (SHA-256 em hexadecimal minúsculo do `vbmeta` do aparelho), junto das propriedades. Todos os builds completos o têm.
- A contagem costuma ser de ~300-390 propriedades por build. Um arquivo em que falta uma partição ou que tem menos de 250 propriedades é uma extração incompleta, mantida no repositório, mas não listada no `index.json`.

O canal é codificado no nome do arquivo: sem infixo = stable (o canal `release` no `index.json`), `_beta_` = beta, `_canary_` = canary. O `<incremental>` é o número incremental de build do Google.

## `index.json`

Um manifesto legível por máquina na raiz do repositório. Dois campos de nível superior: `generated`, o carimbo de data e hora UTC em que o manifesto foi gerado (`YYYY-MM-DDTHH:MM:SSZ`), e `devices`, um objeto indexado por codename (codenames ordenados). Cada codename carrega metadados de hardware (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) e um mapa `channels`. Cada canal (`release`, `beta`, `canary`) descreve o seu build mais recente e lista os recentes:

| Campo | Significado |
|---|---|
| `model` | Nome de marketing (ex.: `Pixel 8a`). Nível de aparelho. |
| `soc` | System-on-chip. Nível de aparelho. |
| `first_api_level` | `ro.product.first_api_level` (a API com que o aparelho foi lançado). Nível de aparelho. |
| `vbmeta_public_key_digest` | SHA-256 da chave pública que verifica o `vbmeta` do aparelho, a mesma em todos os canais. A partir do Android 16, o bootloader expõe esse digest como `ro.boot.vbmeta.public_key_digest`, por isso ele não faz parte dos arquivos `.prop`. Nível de aparelho. |
| `latest` | Caminho relativo ao repositório para o `.prop` mais recente do canal. Igual a `builds[0].prop`. |
| `build` | Build ID do build mais recente (ex.: `BP31.250610.004`). |
| `incremental` | Número incremental de build do build mais recente. |
| `security_patch` | `ro.build.version.security_patch` do build mais recente. |
| `android` | Versão do Android do build mais recente. |
| `vbmeta_digest` | O `ro.boot.vbmeta.digest` do build mais recente. |
| `source` | Pipeline que produziu o corpus commitado (`ci` ou `seed`). |
| `builds` | Builds recentes do canal, com o mais recente primeiro (até 8). Cada entrada: `prop` (caminho `.prop` relativo ao repositório), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | Números incrementais dos builds completos mais antigos do canal que ainda estão no repositório, do mais novo ao mais antigo. Só aparece quando há algum. Aparelho e incremental identificam um único build em um único canal, então procure o build aqui ou em `builds` em vez de deduzir o canal. |

Os nomes de campos existentes são estáveis. Novos campos podem ser adicionados, nenhum é renomeado. Um campo sem valor no build de origem é omitido, então trate todos os campos de um build como opcionais, exceto `prop` e `incremental`.

## Releases

Cada leva de dados é uma release com a tag `build-YYYYMMDD` (uma segunda leva no mesmo dia recebe `.2`), com os arquivos `.prop` daquela leva anexados individualmente mais o `index.json`. Para um snapshot fixo do acervo inteiro, use a tag da release. Para ter sempre os dados mais recentes, use o `raw` da branch `main`.

## Assinaturas

O `index.json` e cada `.prop` listado em seus `builds` têm ao lado uma assinatura separada em `<path>.sig`: uma linha, `fp-victorgabriel7dev-buildprop-v1:<base64>`, em que o base64 é uma assinatura Ed25519 sobre o SHA-256 em hex minúsculo dos bytes do arquivo. A chave pública é publicada em formato bruto (32 bytes) em `keyring/fp-victorgabriel7dev-buildprop-v1.pub`, então o feed pode ser verificado de forma independente: recalcule o SHA-256 em hex do arquivo, decodifique o `.sig` a partir de base64 e confira-o contra essa chave com qualquer verificador Ed25519. Um consumidor que impõe assinaturas busca `<path>.sig` ao lado de cada arquivo e o rejeita em caso de divergência ou de assinatura ausente. Builds listados apenas em `archive` podem não ter assinatura, e os assets de release não incluem arquivos `.sig`. Depois de cada leva de dados, as novas assinaturas chegam pouco depois à `main`: se lá uma assinatura estiver desatualizada ou ausente, tente de novo mais tarde em vez de aceitar o arquivo sem verificação. A tag de uma release é criada antes delas e nunca muda: o `index.json` contido nela não passa na verificação, e um `.prop` obtido dela é conferido com o seu `.sig` na `main`. Se essa verificação falhar porque o arquivo foi corrigido depois, use a cópia da `main`.

## Fonte da verdade

Tudo é extraído das imagens oficiais de fábrica e OTA do Google ([Google Android Images](https://developers.google.com/android/images), [páginas de OTA Beta](https://developer.android.com/about/versions/18/download-ota)). Nada é escrito à mão. Veja [FILE-STRUCTURE](FILE-STRUCTURE.md) para saber como é organizado e [AI-AGENTS](AI-AGENTS.md) para o contrato de consumo.

<!-- doc-footer -->

---

> _Esta documentação foi gerada com o Claude (Anthropic) e é mantida por VictorGabriel7Dev. Correções e melhorias são bem-vindas, veja [CONTRIBUTING.md](CONTRIBUTING.md)._

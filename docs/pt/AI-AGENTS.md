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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · Português · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# Agentes de IA

Este corpus é feito para ser consumido por programas e agentes, não apenas lido por pessoas. Esta página é o contrato de dados.

## O que você obtém

- **`index.json`** na raiz do repositório: um manifesto legível por máquina que mapeia cada aparelho para seus canais, cada um com seus builds recentes e os campos de fingerprint do mais recente. Este é o ponto de entrada, leia-o primeiro.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: o `build.prop` completo e mesclado de um aparelho e build exatos. Linhas simples `key=value`, uma por propriedade.
- **Releases datadas** com a tag `build-YYYYMMDD`: os arquivos `.prop` daquela leva anexados individualmente, mais o `index.json`. Acompanhe as releases para ser notificado a cada leva.

## Formato do `index.json`

`devices` mapeia cada codename para seus metadados de hardware (`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`) e para um mapa `channels`. Cada canal (`release` para stable, `beta`, `canary`) carrega os campos do seu build mais recente, mais uma lista `builds` dos builds recentes, com o mais recente primeiro:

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

Os nomes dos campos são estáveis. Novos campos podem ser adicionados ao longo do tempo, mas os existentes não são renomeados. Use o campo `latest` (ou qualquer `builds[].prop`) para localizar um `.prop`, não reconstrua o caminho à mão. Campos sem valor são omitidos.

Os builds completos mais antigos que ainda estão no repositório são listados por incremental no `archive` do canal, que só aparece quando há algum. Aparelho e incremental identificam um único build em um único canal, então, para saber a qual canal um build pertence, procure o incremental dele em `builds` e `archive`. Não deduza o canal a partir do Build ID.

## Formato do `.prop`

Cada `.prop` é o conjunto **completo** de propriedades daquele build, mesclado de **todas as partições** (system, system_ext, product, vendor, odm e as imagens `_dlkm`), mais o hash do verified boot `ro.boot.vbmeta.digest`. É um arquivo de propriedades simples: `key=value`, uma por linha, comentários começam com `#`. Faça o parse dele como um `build.prop` padrão do Android.

## Como consumir

1. Baixe o `index.json` (raw do repositório).
2. Escolha o aparelho e o canal que você precisa, leia seu `latest` (ou qualquer `builds[].prop`).
3. Baixe aquele `.prop` (raw do repositório).
4. Faça o parse das linhas `key=value`, ignore as linhas de comentário.
5. Para confiar no que você baixou, verifique a assinatura separada em `<path>.sig` na branch `main`, veja [DATA-FORMAT](DATA-FORMAT.md).

Para ter sempre os dados mais recentes, baixe o `raw` da branch `main`. Para um snapshot fixo e pontual, baixe o `raw` da tag de uma release: ela contém o acervo inteiro como estava naquela leva.

## Contribuindo como agente

Contribuidores que sejam agentes ou automações são bem-vindos, submetidos ao mesmo nível de revisão que os humanos. Não edite `.prop` ou `index.json` à mão (eles são regenerados). Em vez disso, proponha mudanças na toolchain. Veja [CONTRIBUTING](CONTRIBUTING.md).

<!-- doc-footer -->

---

> _Esta documentação foi gerada com o Claude (Anthropic) e é mantida por VictorGabriel7Dev. Correções e melhorias são bem-vindas, veja [CONTRIBUTING.md](CONTRIBUTING.md)._

<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  acervo navegável e atualizado automaticamente de dados reais de build.prop de Pixel
   Direto das imagens oficiais de fábrica e OTA do Google: completo, todas as partições, com vbmeta.digest.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · Português · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Um acervo navegável e atualizado automaticamente de dados reais de `build.prop` de Pixel, direto das imagens oficiais do Google*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

Um acervo versionado dos **builds recentes de cada canal** (stable, beta e canary) de cada Pixel recente, extraído diretamente das imagens oficiais de fábrica e OTA do Google. Cada entrada é o `build.prop` **completo**, mesclado de **todas as partições** (system, system_ext, product, vendor, odm e as imagens `_dlkm`), e traz o **`ro.boot.vbmeta.digest`** (hash do verified boot). Tudo é armazenado no repositório, indexado em um `index.json` legível por máquina e publicado como assets de release. Nenhuma ferramenta necessária.

## Obtenha os dados

Três maneiras, sem configuração necessária:

- **Navegue pelo repositório**, abra [`<codename>/`](.) e escolha um arquivo. Nomenclatura por canal:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**, um manifesto legível por máquina que mapeia cada aparelho e canal para o seu build mais recente, com `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental` e `vbmeta_digest`. Ideal para automação e ferramentas.
- **Releases**, cada leva de dados é uma [release](https://github.com/VictorGabriel7Dev/build.prop/releases) com a tag `build-YYYYMMDD`, com os arquivos `.prop` daquela leva anexados individualmente, mais o `index.json`.

**Verifique:** no repositório, o `index.json` e cada `.prop` listado em seus `builds` têm uma assinatura Ed25519 separada (`<path>.sig`), conferível contra a chave pública em `keyring/`, de modo que os dados podem ser verificados de forma independente.

Cada `.prop` é o conjunto completo e organizado de propriedades daquele aparelho e build exatos, todas as partições, mais o `ro.boot.vbmeta.digest`.

## O que há dentro

- **Todo Pixel recente** (Pixel 6 e mais novos).
- **Três canais por aparelho**, stable, beta e canary, os builds mais recentes de cada, sujeito ao que o Google realmente publica. Alguns aparelhos recém-lançados ainda têm só um ou dois builds no canary.
- **`build.prop` completo** por build (~300-390 propriedades), mesclado de todas as partições.
- **`vbmeta.digest`** (o hash do verified boot) armazenado junto das propriedades.

## Gere um você mesmo

Para extrair um `.prop` localmente em vez de baixá-lo, você precisa de Linux com Bash e Python 3.9 ou mais recente. O `requirements.sh` instala todo o resto (7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` e algumas ferramentas comuns) com o gerenciador de pacotes da sua distribuição.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only` aceita um ou mais codenames separados por vírgulas, `--tracks` um ou mais entre `stable`, `beta` e `canary`, e `--per-track` quantos builds recentes de cada. Os aparelhos suportados são os que têm imagens de fábrica ou OTA em [Google Android Images](https://developers.google.com/android/images) e nas [páginas de OTA Beta](https://developer.android.com/about/versions/18/download-ota). Cada build é um download de alguns gigabytes. Imagens EROFS, ext4, sparse e `super.img` são suportadas.

## Automação

O acervo se mantém atualizado automaticamente: conforme o Google publica novos builds, eles são extraídos (completos, todas as partições, com `vbmeta.digest`), os novos `.prop` são commitados em `<codename>/`, o `index.json` é atualizado e uma release datada (`build-YYYYMMDD`) é criada para que os watchers sejam notificados a cada leva.

O pipeline é o `.github/workflows/build.yml`. Ele também pode ser executado sob demanda (`workflow_dispatch`) para os aparelhos e canais escolhidos.

## Agentes de IA

O corpus é feito para ser consumido por programas e agentes, não apenas lido por pessoas. O `index.json` é um contrato legível por máquina (aparelho, canal, build mais recente, com os principais campos de fingerprint), cada `.prop` é um arquivo simples de chave/valor e cada release datada anexa individualmente os arquivos `.prop` da sua leva. Contribuidores que sejam agentes ou automações são bem-vindos, submetidos ao mesmo nível de revisão que os humanos. Veja [`docs/AI-AGENTS.md`](docs/pt/AI-AGENTS.md) para o contrato de dados e como consumi-lo.

## Documentação

A documentação completa fica na [Wiki](../../wiki), uma página por idioma. Ela cobre o formato dos dados, a estrutura de arquivos do corpus e o contrato dos agentes.

- [Agentes de IA](docs/pt/AI-AGENTS.md), o contrato de dados para programas e agentes.
- [Formato dos dados](docs/pt/DATA-FORMAT.md), o que significa cada campo do `.prop` e do `index.json`.
- [Estrutura de arquivos](docs/pt/FILE-STRUCTURE.md), como o corpus e o repositório são organizados.

## Agradecimentos

Este projeto é um fork de **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)** de **[@T3SL4](https://github.com/0x11DFE)**, que foi pioneiro no pipeline de extração de OTA para prop. Todo o crédito pelo trabalho original é do seu autor.

## Veja também

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: use o Telegram como object store a partir de um CLI Go pequeno.

## Contatos

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## Marcas registradas

Android, Pixel e Google são marcas registradas da Google LLC. Este projeto é um acervo independente de dados publicamente disponíveis e não é afiliado ao Google, nem endossado ou patrocinado por ele.

## Licença

**GNU GPL-3.0-or-later**, veja [LICENSE](LICENSE). Copyleft: quem distribuir uma versão modificada deve oferecer o código-fonte dela sob os mesmos termos.

## Etiquetas

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

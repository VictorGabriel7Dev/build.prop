<!--
  ======================================================================
   PIXEL PROP BUILDER  ::  실제 Pixel build.prop 데이터를 탐색할 수 있고 자동 업데이트되는 아카이브
   Google 공식 팩토리 및 OTA 이미지에서 직접 추출: 전체, 모든 파티션, vbmeta.digest 포함.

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

> **Languages:** [English](README.md) · [العربية](README.ar.md) · [Čeština](README.cs.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [فارسی](README.fa.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · 한국어 · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [Svenska](README.sv.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [中文](README.zh.md)

# Pixel Prop Builder

*Google의 공식 이미지에서 바로 가져온 실제 Pixel `build.prop` 데이터를 탐색할 수 있고 자동으로 업데이트되는 아카이브*

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/VictorGabriel7Dev/build.prop)](https://github.com/VictorGabriel7Dev/build.prop/releases)
[![Languages](https://img.shields.io/badge/languages-22-orange.svg)](README.md)

최근의 모든 Pixel에 대해 **각 채널의 최근 빌드**(stable, beta, canary)를 버전별로 보관하는 아카이브로, Google 공식 팩토리 이미지와 OTA 이미지에서 직접 추출합니다. 각 항목은 **전체** `build.prop`으로, **모든 파티션**(system, system_ext, product, vendor, odm 및 `_dlkm` 이미지)에 걸쳐 병합되며 **`ro.boot.vbmeta.digest`**(verified boot 해시)를 담고 있습니다. 모든 것이 저장소에 보관되고, 머신 판독용 `index.json`에 색인되며, 릴리스 자산으로 게시됩니다. 어떠한 도구도 필요하지 않습니다.

## 데이터 가져오기

설정이 필요 없는 세 가지 방법:

- **저장소 탐색하기**: [`<codename>/`](.)를 열고 파일을 선택하세요. 채널별 명명 규칙:
  - `<codename>_<incremental>.prop`, stable
  - `<codename>_beta_<incremental>.prop`, beta
  - `<codename>_canary_<incremental>.prop`, canary
- **`index.json`**: 각 기기와 채널을 최신 빌드에 매핑하는 머신 판독용 매니페스트로, `model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`, `security_patch`, `android`, `build`, `incremental`, `vbmeta_digest`를 포함합니다. 자동화와 도구 연동에 이상적입니다.
- **Releases**: 각 데이터 업데이트는 `build-YYYYMMDD`로 태그된 [릴리스](https://github.com/VictorGabriel7Dev/build.prop/releases)이며, 해당 업데이트의 `.prop` 파일이 개별적으로 첨부되고 `index.json`도 포함됩니다.

**검증하기**: 저장소에서 `index.json`과 그 `builds`에 나열된 각 `.prop`에는 분리된 Ed25519 서명(`<path>.sig`)이 있으며, `keyring/`에 있는 공개 키와 대조해 확인할 수 있어 데이터를 독립적으로 검증할 수 있습니다.

각 `.prop`은 해당 기기와 빌드에 정확히 대응하는, 완전하고 정리된 속성 집합입니다. 모든 파티션과 함께 `ro.boot.vbmeta.digest`도 포함합니다.

## 무엇이 들어 있나

- **최근의 모든 Pixel 기기**(Pixel 6 및 이후 기종).
- **기기당 세 개의 채널**: stable, beta, canary, 각각의 최신 빌드이며, Google이 실제로 게시하는 내용에 따라 다릅니다. 일부 신규 기기는 canary에 아직 빌드가 한두 개뿐일 수 있습니다.
- **전체 `build.prop`**, 빌드당 약 300-390개의 속성으로, 모든 파티션에서 병합됩니다.
- **`vbmeta.digest`**(verified boot 해시)가 속성과 함께 저장됩니다.

## 직접 빌드하기

다운로드하는 대신 로컬에서 `.prop`을 추출하려면 Bash와 Python 3.9 이상이 있는 Linux가 필요합니다. `requirements.sh`는 나머지 모든 것(7-Zip, `erofs-utils`, `simg2img`, `payload_dumper` 및 몇 가지 일반적인 도구)을 사용 중인 배포판의 패키지 관리자로 설치합니다.

```bash
git clone --recurse-submodules https://github.com/VictorGabriel7Dev/build.prop && cd build.prop
./requirements.sh
python3 pixel_fullprop.py --only husky --tracks stable --per-track 1 --fork output   # -> output/husky/husky_<incremental>.prop
```

`--only`에는 쉼표로 구분한 하나 이상의 코드네임을, `--tracks`에는 `stable`, `beta`, `canary` 중 원하는 것(여러 개 가능)을, `--per-track`에는 각각의 최근 빌드를 몇 개 가져올지 지정합니다. 지원되는 기기는 [Google Android Images](https://developers.google.com/android/images)와 [Beta OTA 페이지](https://developer.android.com/about/versions/18/download-ota)에 팩토리 이미지 또는 OTA 이미지가 있는 기기입니다. 각 빌드의 다운로드 용량은 수 기가바이트입니다. EROFS, ext4, sparse 및 `super.img` 이미지를 처리합니다.

## 자동화

아카이브는 자동으로 최신 상태를 유지합니다. Google이 새 빌드를 게시하면 추출되고(전체, 모든 파티션, `vbmeta.digest` 포함), 새로운 `.prop`이 `<codename>/` 아래에 커밋되며, `index.json`이 갱신되고, 날짜가 붙은 릴리스(`build-YYYYMMDD`)가 생성되어 구독자들이 업데이트마다 알림을 받습니다.

파이프라인은 `.github/workflows/build.yml`입니다. 원하는 기기와 채널을 골라 온디맨드(`workflow_dispatch`)로 실행할 수도 있습니다.

## AI 에이전트

이 코퍼스는 사람이 읽기만 하는 것이 아니라 프로그램과 에이전트가 소비하도록 만들어졌습니다. `index.json`은 머신 판독용 계약(기기, 채널, 최신 빌드와 핵심 지문 필드)이고, 각 `.prop`은 평범한 키/값 파일이며, 날짜가 붙은 각 릴리스에는 해당 업데이트의 `.prop` 파일이 개별적으로 첨부됩니다. 에이전트 및 자동화 기여자를 환영하며, 사람과 동일한 검토 기준이 적용됩니다. 데이터 계약과 소비 방법은 [`docs/AI-AGENTS.md`](docs/ko/AI-AGENTS.md)를 참조하세요.

## 문서

전체 문서는 [Wiki](../../wiki)에 언어별로 한 페이지씩 있습니다. 데이터 형식, 코퍼스의 파일 구조, 에이전트 계약을 다룹니다.

- [AI 에이전트](docs/ko/AI-AGENTS.md): 프로그램과 에이전트를 위한 데이터 계약.
- [데이터 형식](docs/ko/DATA-FORMAT.md): 각 `.prop`과 `index.json` 필드의 의미.
- [파일 구조](docs/ko/FILE-STRUCTURE.md): 코퍼스와 저장소의 구성 방식.

## 감사의 말

이 프로젝트는 OTA에서 prop으로의 추출 파이프라인을 개척한 **[@T3SL4](https://github.com/0x11DFE)**의 **[Pixel-Props/build.prop](https://github.com/Pixel-Props/build.prop)**의 fork입니다. 원작에 대한 모든 공로는 그 저자에게 돌아갑니다.

## 함께 보기

- **[mtproto-store](https://github.com/VictorGabriel7Dev/mtproto-store)**: 작은 Go CLI에서 Telegram을 객체 저장소로 사용하세요.

## 연락처

- https://victorgabriel.dev
- **GitHub:** @VictorGabriel7Dev https://github.com/VictorGabriel7Dev
- **Telegram:** @VictorGabriel_Dev https://t.me/VictorGabriel_Dev
- **Discord:** @VictorGabriel.dev https://discord.com/users/1481407654458036265
- **LinkedIn:** in/victorgabriel-dev https://www.linkedin.com/in/victorgabriel-dev
- **Instagram:** @VictorGabriel_Dev https://www.instagram.com/VictorGabriel_Dev
- **WhatsApp:** @VictorGabriel_Dev https://wa.me/@VictorGabriel_Dev
- **E-mail:** contato@victorgabriel.dev

## 상표

Android, Pixel, Google은 Google LLC의 상표입니다. 이 프로젝트는 공개적으로 이용 가능한 데이터의 독립적인 아카이브이며 Google과 제휴, 보증, 후원 관계가 없습니다.

## 라이선스

**GNU GPL-3.0-or-later**: [LICENSE](LICENSE)를 참조하세요. 카피레프트: 수정된 버전을 배포하는 사람은 누구나 동일한 조건으로 그 소스를 제공해야 합니다.

## 태그

`android` `pixel` `build-prop` `ota` `factory-image` `vbmeta` `system-properties` `build-properties` `automation` `dataset`

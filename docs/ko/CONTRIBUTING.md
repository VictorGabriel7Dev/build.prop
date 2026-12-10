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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · [日本語](../ja/CONTRIBUTING.md) · 한국어 · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# 기여하기

**Pixel Prop Builder**에 관심을 가져 주셔서 감사합니다. 이 저장소는 실제 Pixel `build.prop` 데이터와 그것을 추출하는 작은 툴체인으로 이루어진, 자동으로 업데이트되는 아카이브입니다. 사람과 에이전트 모두의 기여를 환영합니다.

## 이 프로젝트는 무엇인가

`.prop` 파일과 `index.json`은 이 저장소의 스크립트와 `.github/workflows/build.yml`에 의해 Google 공식 팩토리 및 OTA 이미지로부터 **생성**됩니다. 손으로 작성한 것이 아닙니다. 이 파이프라인은 코퍼스를 자동으로 최신 상태로 유지하고, 매 물결마다 날짜가 붙은 릴리스(`build-YYYYMMDD`)를 만듭니다.

## 도움을 주는 방법

- **기기가 누락되었거나, 잘못되었거나, 오래되었나요?** 기기 코드네임과 채널(stable/beta/canary)을 적어 이슈를 열어 주세요. 이 아카이브는 Google이 실제로 게시하는 내용을 따르므로, 이미지가 제공되어야만 기기가 나타납니다.
- **툴체인 개선.** `requirements.sh`, `download_latest_ota_build.sh`, `extract_images.sh`, `build_props.sh`, `collect_prop.sh`, `pixel_fullprop.py`, `pixel_factory.py` 또는 `gen_index.py`에 대한 수정을 환영합니다: 더 나은 패키지 관리자 지원, 더 견고한 이미지 처리, 더 명확한 오류 메시지.
- **번역.** README는 22개 언어로 제공되고 문서는 `docs/<lang>/`에 있습니다. 번역은 영어 원본에 충실하게 유지하고, 링크 대상, 코드, 경로는 건드리지 마세요.

## 규칙

- **`.prop` 파일이나 `index.json`을 손으로 편집하지 마세요.** 재생성되므로, 수동 편집은 다음 물결에서 덮어쓰입니다. 대신 추출기를 고치세요.
- 코드, 주석, 커밋 메시지는 **영어**로.
- 추출은 스크립트가 이미 동작하는 방식 그대로 **저메모리이고 결정적**(한 번에 한 파티션)으로 유지하세요.
- PR을 열기 전에 `./requirements.sh`를 실행한 뒤 추출을 로컬에서 수행하여 툴체인 변경을 검증하세요.

## AI와 에이전트

에이전트 기여자를 환영하며, 사람과 동일한 검토 기준이 적용됩니다. `index.json`은 머신 판독용 계약이고 각 `.prop`은 평범한 키/값 파일입니다. 데이터 계약은 [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md)를 참조하세요.

## 라이선스

기여함으로써, 귀하의 기여가 프로젝트의 **GNU GPL-3.0-or-later**에 따라 라이선스된다는 데 동의하는 것입니다.

<!-- doc-footer -->

---

> _이 문서는 Claude (Anthropic)로 생성되었으며 VictorGabriel7Dev이 유지 관리합니다. 수정 및 개선을 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)를 참조하세요._

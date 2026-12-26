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

> **Languages:** [English](../../SECURITY.md) · [العربية](../ar/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Español](../es/SECURITY.md) · [فارسی](../fa/SECURITY.md) · [Français](../fr/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Italiano](../it/SECURITY.md) · [日本語](../ja/SECURITY.md) · 한국어 · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Português](../pt/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [ไทย](../th/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [中文](../zh/SECURITY.md)

---

# 보안 정책

## 범위

**Pixel Prop Builder**는 **공개** 데이터의 아카이브입니다. Google이 공식 팩토리 및 OTA 이미지에 게시하는 `build.prop` 속성과 그것을 추출하는 툴체인으로 이루어집니다. 저장소에는 비밀, 자격 증명 또는 비공개 데이터가 없으며, `.prop` 파일에는 공개적으로 이용 가능한 기기 속성만 들어 있습니다.

따라서 보안과 관련된 문제는 **툴체인**(추출 스크립트와 워크플로)에 한정됩니다. 예를 들면:

- 추출 중에 신뢰할 수 없는 코드를 실행할 수 있는 의존성 또는 이미지 처리 단계
- 토큰을 유출하거나 의도치 않은 것을 게시할 수 있는 워크플로 구성 오류
- `requirements.sh`나 서브모듈(들)의 공급망 관련 우려
- 서명이 `keyring/`의 키로 검증되지 않는 서명된 파일(`index.json` 또는 `.prop`)

## 신고

공개 이슈를 열기보다 비공개로 신고해 주세요:

- **E-mail:** contato@victorgabriel.dev
- **Telegram:** [@VictorGabriel_Dev](https://t.me/VictorGabriel_Dev)

무엇을 발견했는지, 재현 방법, 그리고 영향을 포함해 주세요. 접수 확인을 받게 되며, 문제가 해결된 뒤에는 원하신다면 체인지로그에 공로를 기재합니다.

## 범위 밖

- `.prop` 데이터 자체의 내용(공개된 Google 데이터입니다).
- 누락되거나 오래된 기기. 이는 일반 이슈이지 보안 신고가 아닙니다.

<!-- doc-footer -->

---

> _이 문서는 Claude (Anthropic)로 생성되었으며 VictorGabriel7Dev이 유지 관리합니다. 수정 및 개선을 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)를 참조하세요._

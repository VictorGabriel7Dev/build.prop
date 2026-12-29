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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · [日本語](../ja/DATA-FORMAT.md) · 한국어 · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# 데이터 형식

코퍼스의 각 부분이 무엇을 의미하는지.

## `.prop` 파일

각 `<codename>/<codename>[_<channel>]_<incremental>.prop`은 정확히 하나의 기기와 빌드에 대한 **전체** `build.prop`으로, 표준 Android 속성 형식입니다:

- `key=value`, 줄당 하나의 속성.
- `#`으로 시작하는 줄은 주석입니다(헤더 배너뿐).
- 속성은 **모든 파티션에 걸쳐 병합**됩니다: system, system_ext, product, vendor, odm 및 `_dlkm` 이미지. 실제 기기는 이 모든 것으로부터 `build.prop`을 구성하며, 코퍼스는 그 합쳐진 모습을 재현합니다.
- verified-boot 해시는 **`ro.boot.vbmeta.digest`**(기기 `vbmeta`의 소문자 16진수 SHA-256)로 속성과 함께 포함됩니다. 완전한 빌드에는 모두 있습니다.
- 개수는 보통 빌드당 약 300-390개의 속성입니다. 파티션이 빠져 있거나 속성이 250개 미만인 파일은 불완전한 추출이며, 저장소에는 보관되지만 `index.json`에는 나열되지 않습니다.

채널은 파일 이름에 인코딩됩니다: 중간 표기 없음 = stable(`index.json`의 `release` 채널), `_beta_` = beta, `_canary_` = canary. `<incremental>`은 Google의 빌드 incremental 번호입니다.

## `index.json`

저장소 루트에 있는 머신 판독용 매니페스트입니다. 최상위 필드는 두 개입니다. `generated`는 매니페스트가 생성된 시점의 UTC 타임스탬프(`YYYY-MM-DDTHH:MM:SSZ`)이고, `devices`는 코드네임을 키로 하는 객체입니다(코드네임은 정렬됨). 각 코드네임은 하드웨어 메타데이터(`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`)와 `channels` 맵을 가지며, 각 채널(`release`, `beta`, `canary`)은 자신의 최신 빌드를 설명하고 최근 빌드들을 나열합니다:

| 필드 | 의미 |
|---|---|
| `model` | 마케팅 이름(예: `Pixel 8a`). 기기 레벨. |
| `soc` | System-on-chip. 기기 레벨. |
| `first_api_level` | `ro.product.first_api_level`(기기가 처음 출시된 API). 기기 레벨. |
| `vbmeta_public_key_digest` | 기기의 `vbmeta`를 검증하는 공개 키의 SHA-256이며 모든 채널에서 동일합니다. Android 16부터 부트로더가 이 다이제스트를 `ro.boot.vbmeta.public_key_digest`로 노출하므로 `.prop` 파일에는 포함되지 않습니다. 기기 레벨. |
| `latest` | 채널의 최신 `.prop`에 대한 저장소 기준 상대 경로. `builds[0].prop`과 같음. |
| `build` | 최신 빌드의 빌드 ID(예: `BP31.250610.004`). |
| `incremental` | 최신 빌드의 빌드 incremental 번호. |
| `security_patch` | 최신 빌드의 `ro.build.version.security_patch`. |
| `android` | 최신 빌드의 Android 버전. |
| `vbmeta_digest` | 최신 빌드의 `ro.boot.vbmeta.digest`. |
| `source` | 커밋된 코퍼스를 생성한 파이프라인(`ci` 또는 `seed`). |
| `builds` | 채널의 최근 빌드, 최신순(최대 8개). 각 항목: `prop`(`.prop`의 저장소 기준 상대 경로), `build`, `incremental`, `security_patch`, `android`, `vbmeta_digest`. |
| `archive` | 저장소에 남아 있는 이 채널의 오래된 완전한 빌드의 incremental 번호이며, 최신순입니다. 해당 빌드가 있을 때만 존재합니다. 기기와 incremental의 조합은 한 채널의 한 빌드를 가리키므로, 채널을 추측하지 말고 여기나 `builds`에서 찾으세요. |

기존 필드 이름은 안정적입니다. 새 필드가 추가될 수 있지만 이름이 바뀌는 것은 없습니다. 원본 빌드에 값이 없는 필드는 생략되므로, `prop`과 `incremental`을 제외한 빌드의 모든 필드는 선택 사항으로 취급하세요.

## 릴리스

각 데이터 업데이트는 `build-YYYYMMDD`로 태그된 릴리스(같은 날의 두 번째 업데이트에는 `.2`가 붙음)이며, 해당 업데이트의 `.prop` 파일이 개별적으로 첨부되고 `index.json`도 포함됩니다. 전체 아카이브의 고정된 스냅샷에는 릴리스의 태그를 사용하세요. 항상 최신 데이터에는 `main` 브랜치의 `raw`를 사용하세요.

## 서명

`index.json`과 그 `builds`에 나열된 모든 `.prop`에는 그 옆 `<path>.sig`에 분리된 서명이 있습니다. 한 줄로 `fp-victorgabriel7dev-buildprop-v1:<base64>` 형식이며, 여기서 base64는 파일 바이트의 소문자 hex SHA-256에 대한 Ed25519 서명입니다. 공개 키는 raw(32바이트)로 `keyring/fp-victorgabriel7dev-buildprop-v1.pub`에 게시되므로 피드를 독립적으로 검증할 수 있습니다. 파일의 SHA-256 hex를 다시 계산하고, `.sig`를 base64에서 디코딩한 뒤, 임의의 Ed25519 검증기로 그 키에 대해 확인하세요. 서명을 강제하는 소비자는 각 파일 옆의 `<path>.sig`를 가져오고, 불일치하거나 서명이 없으면 거부합니다. `archive`에만 나열된 빌드에는 서명이 없을 수 있으며, 릴리스 자산에는 `.sig`가 포함되지 않습니다. 데이터 업데이트마다 새 서명은 조금 뒤에 `main`에 게시됩니다. 그곳에서 서명이 오래되었거나 없으면 검증 없이 파일을 받아들이지 말고 나중에 다시 시도하세요. 릴리스의 태그는 새 서명보다 먼저 만들어지며 절대 바뀌지 않습니다. 따라서 태그에 있는 `index.json`은 검증되지 않으며, 태그에서 가져온 `.prop`은 `main`에 있는 해당 `.sig`와 대조해 확인합니다. 나중에 파일이 수정되어 이 확인이 실패하면 `main`에 있는 파일을 사용하세요.

## 신뢰할 수 있는 원본

모든 것은 Google 공식 팩토리 및 OTA 이미지([Google Android Images](https://developers.google.com/android/images), [Beta OTA 페이지](https://developer.android.com/about/versions/18/download-ota))에서 추출됩니다. 손으로 작성한 것은 없습니다. 구성 방식은 [FILE-STRUCTURE](FILE-STRUCTURE.md)를, 소비 계약은 [AI-AGENTS](AI-AGENTS.md)를 참조하세요.

<!-- doc-footer -->

---

> _이 문서는 Claude (Anthropic)로 생성되었으며 VictorGabriel7Dev이 유지 관리합니다. 수정 및 개선을 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)를 참조하세요._

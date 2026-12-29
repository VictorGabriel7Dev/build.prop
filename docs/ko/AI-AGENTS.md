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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · [日本語](../ja/AI-AGENTS.md) · 한국어 · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI 에이전트

이 코퍼스는 사람이 읽기만 하는 것이 아니라 프로그램과 에이전트가 소비하도록 만들어졌습니다. 이 페이지는 데이터 계약입니다.

## 무엇을 얻게 되나

- **`index.json`**(저장소 루트): 모든 기기를 해당 채널에 매핑하는 머신 판독용 매니페스트로, 각 채널에는 최근 빌드들과 그중 최신 빌드의 지문 필드가 포함됩니다. 이것이 진입점이니 먼저 읽으세요.
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**: 정확히 하나의 기기와 빌드에 대한 전체 병합 `build.prop`입니다. 속성당 한 줄씩, 평범한 `key=value` 형식입니다.
- **날짜가 붙은 릴리스**(`build-YYYYMMDD` 태그): 해당 업데이트의 `.prop` 파일이 개별적으로 첨부되며 `index.json`도 포함됩니다. 릴리스를 watch하면 업데이트마다 알림을 받습니다.

## `index.json` 형태

`devices`는 각 코드네임을 해당 하드웨어 메타데이터(`model`, `soc`, `first_api_level`, `vbmeta_public_key_digest`)와 `channels` 맵에 매핑합니다. 각 채널(stable에 해당하는 `release`, `beta`, `canary`)은 최신 빌드의 필드와 함께 최근 빌드를 최신순으로 담은 `builds` 목록을 가집니다:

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

필드 이름은 안정적입니다. 시간이 지나면서 새 필드가 추가될 수 있지만 기존 필드의 이름은 바뀌지 않습니다. `.prop`의 위치를 찾을 때는 `latest` 필드(또는 임의의 `builds[].prop`)를 사용하고, 경로를 손으로 재구성하지 마세요. 값이 없는 필드는 생략됩니다.

저장소에 남아 있는 오래된 완전한 빌드는 채널의 `archive`에 incremental로 나열되며, 이 필드는 해당 빌드가 있을 때만 존재합니다. 기기와 incremental의 조합은 한 채널의 한 빌드를 가리키므로, 빌드가 어느 채널에 속하는지 알려면 그 incremental을 `builds`와 `archive`에서 찾으세요. 빌드 ID로 채널을 추측하지 마세요.

## `.prop` 형태

각 `.prop`은 해당 빌드의 **전체** 속성 집합으로, **모든 파티션**(system, system_ext, product, vendor, odm 및 `_dlkm` 이미지)에 걸쳐 병합되며 verified-boot 해시 `ro.boot.vbmeta.digest`를 포함합니다. 평범한 속성 파일입니다: 줄당 하나씩 `key=value`이고, 주석은 `#`으로 시작합니다. 표준 Android `build.prop`으로 파싱하세요.

## 소비 방법

1. `index.json`을 저장소의 raw에서 가져옵니다.
2. 필요한 기기와 채널을 고르고, 그 `latest`(또는 임의의 `builds[].prop`)를 읽습니다.
3. 해당 `.prop`을 저장소의 raw에서 가져옵니다.
4. `key=value` 줄을 파싱하고 주석 줄은 무시합니다.
5. 가져온 내용을 신뢰하려면 `main` 브랜치의 `<path>.sig`에 있는 분리된 서명을 검증합니다. [DATA-FORMAT](DATA-FORMAT.md)을 참조하세요.

항상 최신 데이터가 필요하면 `main` 브랜치에서 `raw`를 가져오세요. 고정된 시점 스냅샷이 필요하면 릴리스의 태그에서 `raw`를 가져오세요. 태그에는 해당 업데이트 시점의 전체 아카이브가 들어 있습니다.

## 에이전트로서 기여하기

에이전트 및 자동화 기여자를 환영하며, 사람과 동일한 검토 기준이 적용됩니다. `.prop`이나 `index.json`을 손으로 편집하지 마세요(재생성됩니다). 대신 툴체인 변경을 제안하세요. [CONTRIBUTING](CONTRIBUTING.md)을 참조하세요.

<!-- doc-footer -->

---

> _이 문서는 Claude (Anthropic)로 생성되었으며 VictorGabriel7Dev이 유지 관리합니다. 수정 및 개선을 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)를 참조하세요._

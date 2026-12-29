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

> **Languages:** [English](../AI-AGENTS.md) · [العربية](../ar/AI-AGENTS.md) · [Čeština](../cs/AI-AGENTS.md) · [Deutsch](../de/AI-AGENTS.md) · [Español](../es/AI-AGENTS.md) · [فارسی](../fa/AI-AGENTS.md) · [Français](../fr/AI-AGENTS.md) · [हिन्दी](../hi/AI-AGENTS.md) · [Bahasa Indonesia](../id/AI-AGENTS.md) · [Italiano](../it/AI-AGENTS.md) · 日本語 · [한국어](../ko/AI-AGENTS.md) · [Nederlands](../nl/AI-AGENTS.md) · [Polski](../pl/AI-AGENTS.md) · [Português](../pt/AI-AGENTS.md) · [Русский](../ru/AI-AGENTS.md) · [Svenska](../sv/AI-AGENTS.md) · [ไทย](../th/AI-AGENTS.md) · [Türkçe](../tr/AI-AGENTS.md) · [Українська](../uk/AI-AGENTS.md) · [Tiếng Việt](../vi/AI-AGENTS.md) · [中文](../zh/AI-AGENTS.md)

---

# AI エージェント

このコーパスは、人が読むためだけでなく、プログラムやエージェントが利用することを前提に構築されています。このページはそのデータコントラクトです。

## 得られるもの

- **`index.json`**（リポジトリのルート）：すべてのデバイスを、その各チャンネルに対応づける機械可読のマニフェストで、各チャンネルには最近のビルド群と最新ビルドのフィンガープリントフィールドが含まれます。これがエントリポイントであり、最初に読むべきものです。
- **`<codename>/<codename>[_<channel>]_<incremental>.prop`**：ある正確なデバイスとビルドの、完全でマージ済みの `build.prop`。プレーンな `key=value` 行で、1 プロパティにつき 1 行です。
- **`build-YYYYMMDD` でタグ付けされた日付入りリリース**：その更新の `.prop` ファイルが個別に添付され、`index.json` も付きます。更新のたびに通知を受け取るには、リリースをウォッチしてください。

## `index.json` の構造

`devices` は、各コードネームをそのハードウェアメタデータ（`model`、`soc`、`first_api_level`、`vbmeta_public_key_digest`）と `channels` マップに対応づけます。各チャンネル（stable を表す `release`、`beta`、`canary`）は、その最新ビルドのフィールドに加えて、最近のビルドを新しい順に並べた `builds` リストを保持します：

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

フィールド名は安定しています。時間とともに新しいフィールドが追加される可能性はありますが、既存のものはリネームされません。`.prop` を特定するには `latest` フィールド（または任意の `builds[].prop`）を使い、パスを手作業で組み立てないでください。値のないフィールドは省略されます。

リポジトリに残っている古い完全なビルドは、チャンネルの `archive` に incremental で列挙されます。このフィールドは該当するビルドがある場合のみ存在します。デバイスと incremental の組み合わせで、1 つのチャンネルの 1 つのビルドが特定できます。そのため、ビルドがどのチャンネルに属するかを知るには、その incremental を `builds` と `archive` で検索してください。ビルド ID からチャンネルを推測しないでください。

## `.prop` の構造

各 `.prop` は、そのビルドの**完全な**プロパティセットで、**すべてのパーティション**（system、system_ext、product、vendor、odm、および `_dlkm` イメージ）を横断してマージされ、verified-boot ハッシュ `ro.boot.vbmeta.digest` を含みます。プレーンなプロパティファイルであり、`key=value` を 1 行ずつ、コメントは `#` で始まります。標準的な Android の `build.prop` としてパースしてください。

## 利用方法

1. `index.json` をリポジトリの raw から取得します。
2. 必要なデバイスとチャンネルを選び、その `latest`（または任意の `builds[].prop`）を読みます。
3. その `.prop` をリポジトリの raw から取得します。
4. `key=value` 行をパースし、コメント行は無視します。
5. 取得したものを信頼するには、`main` ブランチの `<path>.sig` にある分離署名を検証します。[DATA-FORMAT](DATA-FORMAT.md) を参照してください。

常に最新のデータが欲しい場合は、`main` ブランチから `raw` を取得してください。ピン留めされた特定時点のスナップショットが欲しい場合は、リリースのタグから `raw` を取得してください。タグには、その更新時点のアーカイブ全体が含まれます。

## エージェントとしての貢献

エージェントや自動化による貢献も歓迎しており、人間と同じレビュー基準で扱われます。`.prop` や `index.json` を手作業で編集しないでください（これらは再生成されます）。代わりにツールチェーンの変更を提案してください。[CONTRIBUTING](CONTRIBUTING.md) を参照してください。

<!-- doc-footer -->

---

> _このドキュメントは Claude (Anthropic) で生成され、VictorGabriel7Dev によって保守されています。修正や改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。_

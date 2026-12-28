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

> **Languages:** [English](../DATA-FORMAT.md) · [العربية](../ar/DATA-FORMAT.md) · [Čeština](../cs/DATA-FORMAT.md) · [Deutsch](../de/DATA-FORMAT.md) · [Español](../es/DATA-FORMAT.md) · [فارسی](../fa/DATA-FORMAT.md) · [Français](../fr/DATA-FORMAT.md) · [हिन्दी](../hi/DATA-FORMAT.md) · [Bahasa Indonesia](../id/DATA-FORMAT.md) · [Italiano](../it/DATA-FORMAT.md) · 日本語 · [한국어](../ko/DATA-FORMAT.md) · [Nederlands](../nl/DATA-FORMAT.md) · [Polski](../pl/DATA-FORMAT.md) · [Português](../pt/DATA-FORMAT.md) · [Русский](../ru/DATA-FORMAT.md) · [Svenska](../sv/DATA-FORMAT.md) · [ไทย](../th/DATA-FORMAT.md) · [Türkçe](../tr/DATA-FORMAT.md) · [Українська](../uk/DATA-FORMAT.md) · [Tiếng Việt](../vi/DATA-FORMAT.md) · [中文](../zh/DATA-FORMAT.md)

---

# データ形式

コーパスの各要素が意味するもの。

## `.prop` ファイル

各 `<codename>/<codename>[_<channel>]_<incremental>.prop` は、ある正確なデバイスとビルドの**完全な** `build.prop` であり、標準的な Android のプロパティ形式です：

- `key=value`、1 行につき 1 プロパティ。
- `#` で始まる行はコメントです（ヘッダーバナーのみ）。
- プロパティは**すべてのパーティションを横断してマージ**されます：system、system_ext、product、vendor、odm、および `_dlkm` イメージ。実機は `build.prop` をこれらすべてから合成します。コーパスはその合成されたビューを再現します。
- verified-boot ハッシュは **`ro.boot.vbmeta.digest`**（デバイスの `vbmeta` の小文字 16 進 SHA-256）として、プロパティと並んで含まれます。一部の古いビルドには含まれていません。
- 件数は通常、ビルドごとに約 300-390 プロパティです。

チャンネルはファイル名にエンコードされます：中置なし = stable、`_beta_` = beta、`_canary_` = canary。`<incremental>` は Google のビルドインクリメンタル番号です。

## `index.json`

リポジトリのルートにある機械可読のマニフェストです。トップレベルのフィールドは2つです。`generated` はマニフェストがビルドされた UTC タイムスタンプ（`YYYY-MM-DDTHH:MM:SSZ`）で、`devices` はコードネームをキーとするオブジェクトです（コードネームはソート済み）。各コードネームはハードウェアのメタデータ（`model`、`soc`、`first_api_level`、`vbmeta_public_key_digest`）と `channels` マップを保持し、各チャンネル（`release`、`beta`、`canary`）はその最新ビルドを記述し、最近のビルドを列挙します：

| フィールド | 意味 |
|---|---|
| `model` | マーケティング名（例：`Pixel 8a`）。デバイスレベル。 |
| `soc` | System-on-chip。デバイスレベル。 |
| `first_api_level` | `ro.product.first_api_level`（デバイスが発売時に採用した API）。デバイスレベル。 |
| `vbmeta_public_key_digest` | デバイスの `vbmeta` に署名する公開鍵の SHA-256。全チャンネルで同じ値です。Android 16 以降はブートローダーが `ro.boot.vbmeta.public_key_digest` として公開するため、`.prop` ファイルには含まれません。デバイスレベル。 |
| `latest` | チャンネルの最新 `.prop` へのリポジトリ相対パス。`builds[0].prop` に等しい。 |
| `build` | 最新ビルドのビルド ID（例：`BP31.250610.004`）。 |
| `incremental` | 最新ビルドのビルドインクリメンタル番号。 |
| `security_patch` | 最新ビルドの `ro.build.version.security_patch`。 |
| `android` | 最新ビルドの Android バージョン。 |
| `vbmeta_digest` | 最新ビルドの `ro.boot.vbmeta.digest`。 |
| `source` | コミットされたコーパスを生成したパイプライン（`ci` または `seed`）。 |
| `builds` | チャンネルの最近のビルド。最新が先頭（最大 8 件）。各エントリ：`prop`（`.prop` のリポジトリ相対パス）、`build`、`incremental`、`security_patch`、`android`、`vbmeta_digest`。 |
| `archive` | リポジトリに残っている、このチャンネルの古いビルドの incremental 番号（新しい順）。該当するビルドがある場合のみ存在します。デバイスと incremental の組み合わせで、1 つのチャンネルの 1 つのビルドが特定できます。チャンネルを推測せず、ここか `builds` で検索してください。 |

既存のフィールド名は安定しています。新しいフィールドが追加される可能性はありますが、リネームされるものはありません。元のビルドに値がないフィールドは省略されるため、`prop` と `incremental` 以外のビルドのフィールドはすべて省略可能として扱ってください。

## リリース

各データ更新は `build-YYYYMMDD` でタグ付けされたリリースであり、各 `.prop` が個別に添付され、`index.json` も付きます。ピン留めされたスナップショットにはリリースを、常に最新にはリポジトリの `raw` を使ってください。

## 署名

`index.json` とそこに記載された各 `.prop` には、その隣の `<path>.sig` に分離署名があります。1 行で `fp-victorgabriel7dev-buildprop-v1:<base64>` となっており、この base64 はファイルのバイト列の小文字 hex の SHA-256 に対する Ed25519 署名です。公開鍵は raw（32 バイト）で `keyring/fp-victorgabriel7dev-buildprop-v1.pub` に公開されているため、feed はそれ自身で検証できます。ファイルの SHA-256 hex を再計算し、`.sig` を base64 からデコードし、任意の Ed25519 検証器でその鍵に対して照合します。署名を強制するコンシューマーは各ファイルの隣の `<path>.sig` を取得し、不一致または署名の欠落があれば拒否します。`index.json` に載っていない古いアーカイブ済みビルドには署名がない場合があり、リリースのファイルには `.sig` が付属しません。データ更新のたびに新しい署名は少し遅れて公開されるため、古い署名に当たった場合は、未検証のまま受け入れず、後で再試行してください。

## 真実の出所

すべては Google 公式のファクトリーイメージと OTA イメージ（[Google Android Images](https://developers.google.com/android/images)、[Beta OTA pages](https://developer.android.com/about/versions/17/download-ota)）から抽出されています。手書きのものは一切ありません。レイアウトについては [FILE-STRUCTURE](FILE-STRUCTURE.md) を、利用コントラクトについては [AI-AGENTS](AI-AGENTS.md) を参照してください。

<!-- doc-footer -->

---

> _このドキュメントは Claude (Anthropic) で生成され、VictorGabriel7Dev によって保守されています。修正や改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。_

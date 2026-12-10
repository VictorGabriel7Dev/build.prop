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

> **Languages:** [English](../../CONTRIBUTING.md) · [العربية](../ar/CONTRIBUTING.md) · [Čeština](../cs/CONTRIBUTING.md) · [Deutsch](../de/CONTRIBUTING.md) · [Español](../es/CONTRIBUTING.md) · [فارسی](../fa/CONTRIBUTING.md) · [Français](../fr/CONTRIBUTING.md) · [हिन्दी](../hi/CONTRIBUTING.md) · [Bahasa Indonesia](../id/CONTRIBUTING.md) · [Italiano](../it/CONTRIBUTING.md) · 日本語 · [한국어](../ko/CONTRIBUTING.md) · [Nederlands](../nl/CONTRIBUTING.md) · [Polski](../pl/CONTRIBUTING.md) · [Português](../pt/CONTRIBUTING.md) · [Русский](../ru/CONTRIBUTING.md) · [Svenska](../sv/CONTRIBUTING.md) · [ไทย](../th/CONTRIBUTING.md) · [Türkçe](../tr/CONTRIBUTING.md) · [Українська](../uk/CONTRIBUTING.md) · [Tiếng Việt](../vi/CONTRIBUTING.md) · [中文](../zh/CONTRIBUTING.md)

---

# コントリビュート

**Pixel Prop Builder** に関心をお寄せいただきありがとうございます。このリポジトリは、本物の Pixel `build.prop` データを自動更新するアーカイブと、それを抽出する小さなツールチェーンです。人からもエージェントからも、貢献を歓迎します。

## このプロジェクトとは

`.prop` ファイルと `index.json` は、このリポジトリのスクリプトと `.github/workflows/build.yml` によって、Google 公式のファクトリーイメージと OTA イメージから**生成**されます。手書きではありません。このパイプラインはコーパスを自動的に最新に保ち、更新のたびに日付入りのリリース（`build-YYYYMMDD`）を作成します。

## 手伝い方

- **デバイスが欠けている、誤っている、または古い場合は？** デバイスのコードネームとチャンネル（stable/beta/canary）を添えて issue を立ててください。アーカイブは Google が実際に公開しているものに従うため、イメージが入手可能になって初めてデバイスが登場します。
- **ツールチェーンを改善する。** `requirements.sh`、`download_latest_ota_build.sh`、`extract_images.sh`、`build_props.sh`、`collect_prop.sh`、`pixel_fullprop.py`、`pixel_factory.py`、`gen_index.py` への修正を歓迎します：パッケージマネージャーの対応拡大、より堅牢なイメージ処理、より分かりやすいエラー。
- **翻訳。** README は 22 言語で提供され、ドキュメントは `docs/<lang>/` にあります。翻訳は英語のソースに忠実に保ち、リンク先、コード、パスには手を触れないでください。

## ルール

- **`.prop` ファイルや `index.json` を手作業で編集しないでください。** これらは再生成されるため、手動の編集は次の更新で上書きされます。代わりに抽出処理を直してください。
- コード、コメント、コミットメッセージは**英語**で。
- 抽出は、スクリプトがすでに動作しているとおり、**低メモリかつ決定論的**（一度に 1 パーティション）に保ってください。
- PR を出す前に、`./requirements.sh` を実行してからローカルで抽出を走らせ、ツールチェーンの変更を検証してください。

## AI とエージェント

エージェントによる貢献も歓迎しており、人間と同じレビュー基準で扱われます。`index.json` は機械可読のコントラクトであり、各 `.prop` はプレーンな key/value ファイルです。データコントラクトについては [`docs/AI-AGENTS.md`](docs/AI-AGENTS.md) を参照してください。

## ライセンス

貢献することにより、あなたの貢献がプロジェクトの **GNU GPL-3.0-or-later** の下でライセンスされることに同意するものとします。

<!-- doc-footer -->

---

> _このドキュメントは Claude (Anthropic) で生成され、VictorGabriel7Dev によって保守されています。修正や改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。_

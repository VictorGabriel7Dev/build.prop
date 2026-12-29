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

> **Languages:** [English](../FILE-STRUCTURE.md) · [العربية](../ar/FILE-STRUCTURE.md) · [Čeština](../cs/FILE-STRUCTURE.md) · [Deutsch](../de/FILE-STRUCTURE.md) · [Español](../es/FILE-STRUCTURE.md) · [فارسی](../fa/FILE-STRUCTURE.md) · [Français](../fr/FILE-STRUCTURE.md) · [हिन्दी](../hi/FILE-STRUCTURE.md) · [Bahasa Indonesia](../id/FILE-STRUCTURE.md) · [Italiano](../it/FILE-STRUCTURE.md) · 日本語 · [한국어](../ko/FILE-STRUCTURE.md) · [Nederlands](../nl/FILE-STRUCTURE.md) · [Polski](../pl/FILE-STRUCTURE.md) · [Português](../pt/FILE-STRUCTURE.md) · [Русский](../ru/FILE-STRUCTURE.md) · [Svenska](../sv/FILE-STRUCTURE.md) · [ไทย](../th/FILE-STRUCTURE.md) · [Türkçe](../tr/FILE-STRUCTURE.md) · [Українська](../uk/FILE-STRUCTURE.md) · [Tiếng Việt](../vi/FILE-STRUCTURE.md) · [中文](../zh/FILE-STRUCTURE.md)

---

# ファイル構造

コーパスとリポジトリの構成。

## トップレベル

```
build.prop/
├── <codename>/                 # one directory per Pixel device
│   ├── <codename>[_<channel>]_<incremental>.prop  (plus a .prop.sig for every build in the builds lists of index.json)
│   └── vbmeta_public_key.sha256
├── index.json                  # machine-readable manifest (device -> channel -> latest + recent builds), signed by index.json.sig
├── keyring/                    # raw ed25519 public key for the detached .prop / index.json signatures
├── README.md + README.<lang>.md # 22 languages
├── docs/                       # documentation, mirrored to the Wiki
│   ├── AI-AGENTS.md  DATA-FORMAT.md  FILE-STRUCTURE.md
│   └── <lang>/                 # translations, one directory per language
├── CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  CHANGELOG.md  LICENSE
├── requirements.sh             # install extraction dependencies (apt/pacman/dnf/...)
├── download_latest_ota_build.sh
├── extract_images.sh
├── build_props.sh  collect_prop.sh  util_functions.sh
├── pixel_fullprop.py  pixel_factory.py  gen_index.py  lpunpack.py
├── avbtool  payload_dumper/  VENDORED.md
└── .github/
    ├── workflows/              # build.yml (extract+release), ci.yml, wiki-sync.yml
    └── scripts/                # gen-doc-nav.py, gen_wiki.sh, i18n-accents.sh, wiki.conf
```

## データディレクトリ

各デバイスには、そのコードネームで名付けられたディレクトリが 1 つあります（例：`akita/`、`husky/`）。その中には、各チャンネルの `.prop` ファイル（最近のビルドとそれより古いもの）が入っています：

- `<codename>_<incremental>.prop`：stable
- `<codename>_beta_<incremental>.prop`：beta
- `<codename>_canary_<incremental>.prop`：canary

各チャンネルの最近のビルドが保持されます（アーカイブは蓄積されます）。`.prop` の内容については [DATA-FORMAT](DATA-FORMAT.md) を参照してください。

## ツールチェーン

`pixel_fullprop.py` は Google 公式のイメージをダウンロードし、一度に 1 ビルドずつ完全な `.prop` ファイルを抽出します。EROFS、ext4、sparse、`super.img` イメージを扱います。`requirements.sh` はその依存関係をインストールします。`gen_index.py` は `index.json` を再構築します。このパイプラインは `.github/workflows/build.yml` で自動的に実行されます。その他のシェルスクリプトは従来の手動の手順です。`download_latest_ota_build.sh` はイメージを `dl/` に取得し、`extract_images.sh` はそれを `.prop` に変換しますが、`ro.boot.vbmeta.digest` は含まれません。

## ドキュメント

`docs/` は Wiki の信頼できる情報源です：英語のページは `docs/*.md` に、その翻訳は `docs/<lang>/` に置かれ、ナビゲーションヘッダーと帰属フッターは `.github/scripts/gen-doc-nav.py` によって生成されます。Wiki は `.github/scripts/gen_wiki.sh` によって `docs/` から生成され、`.github/workflows/wiki-sync.yml` によって同期が保たれます。

<!-- doc-footer -->

---

> _このドキュメントは Claude (Anthropic) で生成され、VictorGabriel7Dev によって保守されています。修正や改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。_

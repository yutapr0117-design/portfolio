---
file: .github/scripts/_selftest_reviewed_identity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: .github/scripts/identify_reviewed_text.py / .github/scripts/checks_ci_verify.py (Check489)
---

# .github/scripts/_selftest_reviewed_identity.py

## What

受領本文の版特定CLIを、合成40条件と公開凍結資料12条件で確かめる自己検査。

## Why

一致した版だけ先に返すと、別版の欠けたpinや改変、曖昧な候補集合を見逃す。申告したファイル名から版を選ばず、全pinが健全な時だけ一意のbyte一致を報告することを守る。

## How (usage)

~~~bash
python3 .github/scripts/_selftest_reviewed_identity.py
python3 .github/scripts/_selftest_reviewed_identity.py /path/to/checkout --json
~~~

実CLIの別プロセスを実行し、終了コード・JSON・範囲とhash・入力不変を照らす。合成の一時ディレクトリだけへfixtureを書き、ネットワークやgit履歴は使わない。

## Constraints

- 合成は全文／ヘッダなし本文／誤った入力名、LFとCRLF、末尾LFなし、部分・空白・BOM・binary、草案除外、表の欠落・不正・重複、別版や記述子の改変、未pin本文、symlink、2種類の曖昧さ、入力の欠落・空・上限を含む。
- 公開1.0〜1.4の全文5形とヘッダ除去4形は公開baseから独立に求めたSHAを期待値に持つ。作業中の草案は全文と区切り線以降の本文のどちらも不一致になることを確かめる。
- 残る1条件 `public-catalogue` は全版を対象にする。`LICENSES/ACD-<版>.txt` から期待する全文と区切り線以降の本文を求め、各形を `--file` に渡す。`--check` の一覧も同じ版・パス・範囲・バイト数・SHA-256 と照合し、候補の欠落や重複を検出する。対象の版と形の数は `--json` の同条件に出る。
- 現物を読み取るconsumerをstubへ置き換えない。各合成入力と実公開資料のbyte不変を確認し、実受領文や正式な一度限りの読みを作らない。

## Change impact

Check489 は52条件すべての成功を終了値と出力で要求する。凍結版が増えると集合の照合対象が増える。既存公開版の期待hashを更新して変更を隠さない。

## Audience-specific notes

- **監査人**: 成功行の前に失敗条件が出る。公開資料での同一性と合成の境界検査を区別する。
- **実装者**: `--help` はfixture作成や検査を走らせず終了する。

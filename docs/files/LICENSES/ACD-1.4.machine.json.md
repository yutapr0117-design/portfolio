---
file: LICENSES/ACD-1.4.machine.json
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人, 後任 AI
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.4.txt / LICENSES/ACD-1.4.machine.json
---

# LICENSES/ACD-1.4.machine.json

## What

ACD-1.4 の非規範的な機械可読記述子。`version` は `1.4`、`spdxId` は `ACD-1.4`、`text` は ACD-1.4 の英語本文を指す。適用通知の例は 1.4 §16.1 と対照できる。

## Why

§6.5 が扱う機械による許諾の判断に使えるよう、許諾や留保に対応する条番号を収録している。承認・登録などの `statusAtFixing` は 2026-11-23 時点の記録である。

## How

`permissions` の各項目で `value` と `clause` を読み、1.4 本文の同じ番号を開く。`reservationsAndLimits.textRedistribution` は §16.4 のライセンス文書の頒布を扱い、ソフトウェア自体の配布条件とは区別する。

## Constraints

凍結時の記述子を保存する。後日の承認・登録の有無は、凍結日付の値から推定しない。

## Change impact

本文と食い違えば本文が優先する（`$comment`）。

## Audience-specific notes

- **AI エージェント向け**: 対象版を判定するにはファイル名と `version`・`text` を照合し、許諾の射程は参照先の本文で確かめる。

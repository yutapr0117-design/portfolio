---
file: docs/architecture/acd-1.8-trials/CANDIDATE-1.2-EMBEDDED-TERMS.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-1.2-EMBEDDED-TERMS.md
---

# プログラムに組み込んだライセンス表示用コードと条文を区別する

## What

ACD 1.8 §1.2 の候補（OSD 3・9）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

§10.7 は文書だけに及ぶ。生成したソースに条文を文字列として埋めると、§1.2 の除外が文字列を整形して表示する処理にまで及ぶかが見えにくい。

## How

正本の第1節を単独で試す。同じ About 画面のループだけを変更する例と、表示する条文の義務を削り元の名を使う例を比べる。前者は通常の改変、後者は §10.5 の文書名の問題として扱う。

## Constraints

データと処理が一体のテンプレートでは境界が残る。既存の §10.7 だけで同じ結論なら語を増やす利益は小さい。

## Change impact

第1.2条だけが変わり、条番号と順序は不変。語数差は +14 語、当該条の最長文は 24 → 19 語。468u・468d の目印の新たな欠落は0件。接続詞の混在候補は新規0件。

## Audience-specific notes

本文担当は次の点を別の例でも確認する。表示関数の改変は自由で、許諾文を改変して元の名で再発行する権限までは生まれないか。 開示担当は採否が決まるまで現行版の説明に転記しない。

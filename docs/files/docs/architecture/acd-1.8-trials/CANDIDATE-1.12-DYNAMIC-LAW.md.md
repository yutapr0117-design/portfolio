---
file: docs/architecture/acd-1.8-trials/CANDIDATE-1.12-DYNAMIC-LAW.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-1.12-DYNAMIC-LAW.md
---

# 法令参照で外部規約まで許諾条件に取り込む読みを避ける

## What

ACD 1.8 §1.12 の候補（基準8）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

§1.10 の法令への言及を動的に読むと、将来の標準規約や業界団体のルールまで許諾条件に加わると読まれ得る。

## How

正本の第1節を単独で試す。法改正で留保手段が増えた場合と、民間サイトが独自の手順を公表した場合を比べる。前者は法令参照の更新、後者は §1.10 の事実判断に留める。

## Constraints

本文の完結性を明示できるが、強行法規の作用を排除できると誤読されるなら不利。外部規約が別契約として有効かは判断しない。

## Change impact

語数差 +12、当該条の最長文 23 → 23 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

法改正を追えるまま、参照だけで利用者の契約上の義務が増えないか。 開示担当は採否が決まるまで現行版の説明に転記しない。

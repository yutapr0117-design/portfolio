---
file: .github/scripts/_lib_reliance_wrap.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/measure_clause_overlap.py (external_reliance)
---

# .github/scripts/_lib_reliance_wrap.py

## What

`external_reliance` の単一行の検出へ、通常段落または同じ深さの blockquote 内で折り返された引用を追加する。返り値は元の行番号・引用の種類・文脈。既存の token 正規化と、外した句の強／弱の区別を受け取る。

## Why

`Dedicator grants every Covered Right.` を変更前の条から外したとき、ドシエで `Dedicator grants` と `every Covered Right.` を隣の行へ折り返すだけで、従来の5語一致が1件から0件へ落ちた。blockquote の `>` を付けた同じ折り返しも見落とした。見た目の改行により、提出資料で直すべき依拠の候補が隠れる。

## How (usage)

`measure_clause_overlap.external_reliance` が、従来の行単位の照合の後に `wrapped_reliance` を呼ぶ。複数の元行へまたがる句だけを追加し、元の最初の token がある行を報告する。同じ開始行の既存結果を重ねて出さない。

`python3 .github/scripts/measure_clause_overlap.py --self-test-reliance-wrap` は、実関数と一時文書を使う34対照。Check 489 がこのCLIを呼ぶ。入力の文書と正式記録は変更しない。

## Constraints

- 空行、引用深さの変更、見出し、表、list、字下げcode、code fence、hard breakを越える引用は追加しない。list の lazy continuation も通常段落に繋げない。
- 文の区切りと token 正規化は元の照合と同じ。5語一致を文をまたいで作らない。
- 完全な Markdown parser ではない。pipeを含む行など、構造が曖昧な行は追加の段落照合から外す。blockquote の lazy continuation は対象外。
- 従来の単一行の検出（表・list・code内を含む）、条番号で根拠を指す形、代名詞の言い換え、対象ファイルと強／弱の計算は変更しない。
- 一致は読み直す候補であり、法的効果や提出文書の正否の自動判定ではない。
- `grams` は `external_reliance` が作る「句 → [(条, 強)] の一覧」（同じ句を複数の条が外しうる）。単一行の照合と同じく、条件に当たった最初の条を採る。古い「句 → (条, 強)」の 1 組の形も受ける（2026-12-02 の統合で、main 側が一覧の形に変わっていたため合わせた）。

## Change impact

`--compare` が外した語への依拠を列挙する部分だけを補う。複数条に同じ句がある場合の帰属規則、`END OF TERMS` の本文範囲、本文 parser はこの変更の対象外。

## Audience-specific notes

### For AI agents

折り返された引用の候補は、報告された行から同じ段落を読み、文書が対象とする版と歴史的な記録の区別を確かめる。候補を検出しただけで記録を自動更新しない。

### For human engineers

折り返しの前後で同じ5語一致が残る対照と、構造をまたがない対照を一緒に維持する。

### For third parties / auditors

元の単一行の結果を保持する追加走査。本文の短縮や権利内容の変更を行う道具ではない。

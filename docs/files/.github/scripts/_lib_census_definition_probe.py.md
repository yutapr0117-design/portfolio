---
file: .github/scripts/_lib_census_definition_probe.py
audience: ai, human (新卒), 監査人、第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/census_decision_statements.py / .github/scripts/checks_license_stated_counts.py
---

# .github/scripts/_lib_census_definition_probe.py

## What

候補を計算する実装と、保存した候補一覧の定義の指紋の関係を 19 条件で照らす自己対照。Check 498 (h2) から実行する。

## Why

閾値だけの旧指紋は、通の同一性や会話の切り方が変わって候補が増えても同じ値だった。構文の指紋を足しても、Python 3.12/3.13 で `ast.dump` の表示が変わると、同じ計算を古いと誤判定する。計算の変化と表示だけの変化を区別する契約を CI に残す。

## How (usage)

`candidate_definition_examples()` は `(試した条件数, 失敗した条件名の一覧)` を返す。`npm run verify` の Check 498 から呼ぶ。

コメント・整形・docstring・無関係な関数の追加、到達する helper・定数・正規表現 flags の変更、既知の構文表現、元の doctest を照合する。一時 Git repository と 6 通の架空アーカイブで実 `threads` の重複判定だけを sender/date と Message-ID に替え、候補・既読・未読、保存された印、実 `--pin` の結果を比較する。

## Constraints

実在の候補一覧・既読・AS-OF・固定資料は変更しない。新しい読了や外部取得を作らない。Message-ID の境界全体を検証する道具ではなく、候補を変える実装が定義の指紋を変えるかを検証する。別 module の実装や実行環境の動的な差の検証へ範囲を広げない。

## Change impact

候補の出力契約や重複処理を変更した場合は、対照が同じ問題を再現しているかも確認する。意味の異なる計算を既存 pin と互換にするために基準 hash を変更しない。

## Audience-specific notes

### For AI agents

- 役割タグ: `check-helper`, `license`, `evidence`

### For human engineers (新卒レベル)

同じ入力でも計算が変われば、古い一覧を最新の測定結果として扱えない。反対に表示だけの変更は、計算が変わった根拠にならない。

### For third parties (監査 / 採用 / 研究)

自己対照が扱うのは候補計算と保存印の整合であり、審査者がその会話を読んだことや、承認することの証明ではない。

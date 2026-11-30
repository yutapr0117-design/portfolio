---
file: .github/scripts/measure_legal_uncertainty.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/LEGAL-UNCERTAINTY.md
---

# .github/scripts/measure_legal_uncertainty.py

## What

法的解釈の不確実性の台帳を数える道具。草案の節ごとに、法律家への問い（Q）・実務家への問い（P）・jurisdictions の「確立していないこと」（J）・開いている errata（E）・THIRD の第 18 節 の記録の行（R と ①②③・狭まった）を数え、`LICENSES/LEGAL-UNCERTAINTY.md` の基準線からの増減を出す。

## Why

オーナーの依頼（2026-11-16）「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。5 人で決めた台帳（2f の案に 30 と 50 が重ねた）の、9b の持ち分。

## How

`python3 .github/scripts/measure_legal_uncertainty.py`（表）・`--pin`（同じ入力から数と問いのキー一覧を基準線へ保存）。Q/P/J/E/R の本文は一度読み、数と問い一覧で共有する。第 18 節は行と表の両方の形を読む。

新しく固定する BASELINE-DATA には数値行と `items-v1` の一覧が入り、未 commit の再 pin や、件数が同じまま問いが入れ替わる場合も同じ時点で比べる。従来形式は基準線ブロックが最後に変わった commit を調べ、当時のファイル一覧・errata を読み、Q/P/J/E の件数が合う場合だけ復元する。浅い clone の境界・取得失敗・件数不一致は「増減未算定」と表示し、0 件とは扱わない。

従来形式で件数が変わらない再 pin は履歴に残らないため、遡って特定できない。旧形式の表示はあくまで数値ブロックを変更した commit との比較であり、保存した項目一覧と区別する。

## Constraints

「出典あり」の行の法源の file が無ければ ⚠ を出して終了コード 1。数が減ることは不確実性が減ったことの必要条件で、十分条件ではない（台帳の「establish しないこと」）。

`--pin` は入力エラー、問いのキーと件数の不一致、BASELINE-DATA の欠落・重複・未完結があれば書き込まない。数と一覧は一つのブロックとして原子的に置き換える。既存の実台帳をこの実装修正のためだけに再 pin してはならない。

## Change impact

問いの見出しの形（`## N. … (§…)`）や jurisdictions の「**確立していないこと**」の印を変えると数が変わる。

## Audience-specific notes

- **AI / 後任**: 基準線は 5 人が決めた日だけ `--pin` で書き換える。

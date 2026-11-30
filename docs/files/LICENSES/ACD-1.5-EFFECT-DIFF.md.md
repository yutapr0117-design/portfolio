---
file: LICENSES/ACD-1.5-EFFECT-DIFF.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt / LICENSES/ACD-1.4.txt / LICENSES/ACD-1.5-GATE.md / .github/scripts/prepare_gate_reading.py
---

# LICENSES/ACD-1.5-EFFECT-DIFF.md

## What

1.4 と 1.5 草案の 2 本だけを、ドシエを持たない読み手に読ませて挙げさせた効果の差と、その仕分けの記録。
1〜11 回目の読みの推移、「直す」の一覧、意図した変更として渡した差、LOW、読みの記録の訂正を持つ。

## Why

1.5 は 1.4 を短く述べ直した本文で、過去に問題になった語の回帰だけでは、問題にならなかった許しや限定の落ちが出ない。
この記録の EFFECT-DIFF の印は、候補についての読みの記録を照合するもの。現行の最後の門は別の `ACD-1.5-GATE.md` が持ち、この記録にはまだ EFFECT-DIFF の印が無い。

## How

現行の順は `ACD-1.5-GATE.md` に従う。GATE-PIN で本文・一覧・門の文・指示文を固定して 7 日置き、これまでの読みをしていない 2 席に 1 回だけ読ませる。`prepare_gate_reading.py --check` が印と読める日を照合し、`--out <空の dir>` が読みの材料を出す。

合格した後に限り、この記録へ EFFECT-DIFF の印を書く。`high` は残した HIGH の実数で、GATE-RESULT の `listed-high` と合わせる。`moved_clauses.py --effect-diff` はその印を照合する道具であり、読みや印の書き込みを行わない。印が無い現在の診断を消すために、門の前に結果を作らない。

旧い印の検査にある「10 条を超えれば再読・それ以下なら当て直し」は、現行の門を回し直す許可ではない。読みの後は本文と一覧を動かさず、落ちたら 1.4 のままにする（GATE の 5・6 項）。

## Constraints

- 読み手の報告は判断ではない。仕分けは両方の文に当てて人（または別の session）が行う。
- 意図した変更の一覧に入れた差は、読みで確かめたことにならない。
- 読み手は 1 種類の模型で、法律家ではない。B1 を変えない。

## Change impact

草案・一覧・指示文・門の文を動かす必要が出たら、現行 GATE と合議の条件を先に読む。EFFECT-DIFF の当て直しだけで GATE-PIN の固定期間や「1 回だけ」を満たしたことにはならない。読みの後の本文・一覧の変更は GATE の 5 項が認めない。

## Audience-specific notes

- **監査人**: 「直す」の件数は欠陥の総数ではない。§0 の訂正の段と §3 の表が、確かめていないものを述べる。
- **法律家**: 印が通ることは法的な正しさの主張ではない。

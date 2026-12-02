---
file: .github/scripts/_lib_descriptor_references.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_descriptor_carryover.py / .github/scripts/measure_section4c.py
---

# .github/scripts/_lib_descriptor_references.py

## What

`descriptor_references(data, version)` は JSON として読んだ記述子の版と `clause` の形を検証し、
参照を出現順の list として返す。重複を除かない。

## Why

carryover の厳密な読み取りを、section4c の提出監査にも共有する。非文字列の `clause` を捨てると、
壊れた記述子を「参照0件・本文に無い0件」と表示していた。二つの入口で入力の扱いを揃える。

## How

トップレベルが辞書で、`version` が対象版と一致することを求める。辞書・配列を辿って
`clause` をすべて読み、値は `N.M` の文字列に限る。参照が1件も無ければ失敗する。
読み取りを始める前の JSON 復号と、参照先が本文に在るかは各呼出側が担当する。

## Constraints

- carryover は返された値を従来どおり重複除去・番号順にする。section4c は延べ数に使う。
- すべての JSON schema や記述された事実の意味を検証するものではない。
- ファイルを読み書きせず、本文や記述子を修復・書換しない。

## Change impact

既存の carryover の入力検証を移し、section4c にも適用する。正常な入力の集計単位は変えない。

## Audience-specific notes

- **改修者**: 集計の重複除去は呼出側で決める。共有readerに入れると延べ参照数が変わる。
- **監査人**: 書式を読めることと、参照先や記述内容が正しいことを区別して確認する。

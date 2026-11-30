---
file: .github/scripts/_lib_bottleneck_indexes.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_register_structure.py (Check 491) / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# .github/scripts/_lib_bottleneck_indexes.py

## What

ボトルネックの英語・日本語の索引を、ID・問題・重大度の列見出しから読む。
行の一覧と、読めない行の診断を Check 491 へ渡す。

## Why

従来の正規表現は、英語の重大度が既知の語でなければ行そのものを数えなかった。
既存の15行が対応していれば、重大度をまだ書いていない追加行や、行頭に空白のある追加行が
英語だけにあっても一致したと報告した。逆に、正しい行のIDを太字にしたり、問題のセルに
escaped pipe を入れたりすると、別言語の行や別の列として扱い、誤った不一致を報告した。

## How

`bottleneck_indexes(text)` は英語の `(ID, severity)`、日本語の同じ組、読取エラーの3つを返す。
言語はIDの装飾ではなく表の列見出しで決める。IDと重大度が読めない行、既存の重大度語彙に
ない値を成功した一覧の外へ隠さない。重複IDと日英の差は呼出側が引き続き検査する。

## Constraints

- 対象は既存の索引見出しを持つ表。一般のMarkdown表をすべて解釈する道具ではない。
- バッククォート・チルダの fenced example を除外する。表を分けても対象の表はすべて読む。空行・見出し・引用・リスト・区切り線を表の終端として扱う（[GFM §4.5](https://github.github.com/gfm/#fenced-code-blocks)、[§4.10](https://github.github.com/gfm/#tables-extension-)）。
- pipe の直前の backslash が奇数ならセルの中の文字として扱う。
- 比較するのはIDと重大度。説明の翻訳品質、重大度の判断、他の列の内容は保証しない。
- 実資料・反論・重大度を書き換えない。既存の10件以上という床も変えない。

## Change impact

26条件の合成対照を既存のCheck 491へ接続する。正常な装飾・空白・escaped pipe、未記入、
未知の重大度、別の表、重複行の保持、fenced example を一緒に検査する。

## Audience-specific notes

- **実装者**: 新しい重大度を導入する場合は、日英の対応と本体の語彙を同じ変更で見直す。
- **監査人**: 読取エラーを除外した件数で「一致」と結論しないことが、この読み手の責務である。

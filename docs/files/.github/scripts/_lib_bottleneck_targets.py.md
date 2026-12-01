---
file: .github/scripts/_lib_bottleneck_targets.py
audience: ai, human, auditors
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_references.py / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# .github/scripts/_lib_bottleneck_targets.py

## What

Check 471(b) が使う、ボトルネック一覧の項目 ID の読取口。参照の言及から参照先を作らない。

## Why

旧検査は register 全文の太字の番号を定義としていた。存在しない番号を本文で太字にして
参照すると、その言及だけで解決済みになった。審査者へ渡す根拠の着地点を索引の項目へ限定する。

## How

`bottleneck_targets(text)` は一つの `## 索引` 節の、所定の八つの列見出しを持つ表を読む。
最初のセルの平文または太字の ID を定義とし、集合と問題の一覧を返す。コードフェンスの例と
HTML コメントを除き、本文・他セル・別節・分析の見出しを定義として加えない。
`bottleneck_target_selftest_errors()` の合成対照を通常の Check 471 から実行する。

## Constraints

- 対応する ID は既存索引で用いる二桁までの正の番号。索引は `ID / 問題 / 重大度 / 分類 / status / 人間 / 弁護士 / OSI` の列を持つ。
- 索引見出し・該当表が無いか複数、区切りが不明、項目が空、ID が不正・重複なら部分集合を返さずエラーにする。
- 既存 register の書式を読む。一般の Markdown の全構文を解釈するものではない。分類・状態・他の列の値の正しさは、この読取口の保証ではない。
- ID が実在することと、その項目が記した評価の正しさは別である。資料を生成・変更しない。

## Change impact

canonical な索引の見出し・列・ID の形式を変えるときは、呼出元とこの契約を一緒に更新する。
番号の言及を追加しただけで定義済みの集合が増えてはならない。

## Audience-specific notes

- 実装者: 表の最初のセルだけが定義であることと、重複を集合化前に検出することを保つ。
- 監査人: 実資料の ID 集合と実 Check の正負対照を照合し、例の番号が参照先に混ざらないことを確認する。
- 読み手: 検査が成功しても、リンク先の論証や法的な結論まで確認されたことにはならない。

---
file: .github/scripts/compare_changes_items.py
audience: ai, human, auditors
last-updated: 2026-12-18
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (照らす一覧) / LICENSES/ACD-1.6-CHANGELIST-2.md (議題 96 の決定)
---

# .github/scripts/compare_changes_items.py

## What

英語の変更の一覧（`CHANGES-ACD-*.txt`）を締める前と後で、項（1.5-N / 1.6-N）ごとに突き合わせる。照らすのは 3 つ: 項の番号の集合、項ごとの向きの語（Wider / Narrower / Heavier / Lighter for …・neither・The same in effect —— 並べの *the same*（*draws the same line*）は数えない）、項が名指す条（この版の条と ACD-1.4 の条を区別）。

## Why

議題 96（2026-12-06）で、CHANGES-ACD-1.6.txt が 961 行になり、項を締める（言い換えて縮める）形を採った。条件は「締めた項ごとに効果の記述が前と同じ」。機械が読める最小の照らしとして、向きと条が変わっていないことを見る。

## How

`python3 .github/scripts/compare_changes_items.py BEFORE AFTER` —— 違いを並べ、違いが在れば rc=1。`--self-test` は 10 件（言い換えだけ / 向きの入れ替え / 条の版の取り違え / 項の落とし / 項の切り出し / 向きの明記と効果不変の明記 / 並べの the same を向きと読まない / 空の冊と番号の重複 / 通し番号の項）。

`python3 .github/scripts/compare_changes_items.py --audit-directions LIST.txt [ITEMS.txt ...]` —— 渡した全冊の各項に、向きの語か効果不変の明記（*The same as intended* / *No difference in what is given*）が在るかを見る。要確認の項・読める項の無い冊・冊の内外の番号の重複が在れば rc=1。冒頭の約束 *"Each item states which way its effect goes"* を項ごとに照らす形（議題 132・2026-12-18 Codex #9182）。1.N-M の項が 1 つも無い冊は、通し番号（` 1.`〜`33.`）の項として読む —— ACD-1.0 から測った一覧（CHANGES-ACD-1.6-FROM-1.0.txt）も冒頭で同じ約束をするが、項 0 に読めて「読める項が無い」で止まっていた（2026-12-18 に足した・4 冊で 166 項・要確認 0。項 23 の向きの語を消す対照で拾う）。通し番号は冊ごとに数え、別の冊の「1.」とは重複にしない。対照: 議題 132 の前の main の 3 冊（CHANGES-ACD-1.6・ITEMS-1.5・ITEMS-1.6）で「133 項・要確認 3」（1.6-42・95・96）、PR 9166 の後で 0。

## Constraints

向きの中身（誰に・何について）は読めない。--audit-directions も向きの語が「在る」ことだけを見て、その向きが正しいかは見ない。consistency の Check にはまだしていない（門の読みの後に ADVISORY で出す案・統合 2026-12-18）。向きと条が同じでも、中身が変わった締めは人の比べ読みで拾う。

## Change impact

項の書き方（3 桁の字下げ + 番号 + 「. 」）を変えるなら ITEM を直す。

## Audience-specific notes

- **本文**: 締めた PR の本文に、この道具の出力（違い 0）を貼る。

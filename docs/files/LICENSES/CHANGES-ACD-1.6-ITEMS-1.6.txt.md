---
file: LICENSES/CHANGES-ACD-1.6-ITEMS-1.6.txt
audience: ai, human (提出者), 監査人, 採用検討者
last-updated: 2026-12-17
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (1.4 からの差の一覧・この冊の元) / LICENSES/ACD-1.6-CHANGELIST.md (理由)
---

# LICENSES/CHANGES-ACD-1.6-ITEMS-1.6.txt

## What

1.6 草案と 1.4（提出する版）の効果の差のうち、1.6 草案で新しく入った項の前半（1.6-1〜1.6-50）。1.6-51 から後は元の冊に残り、採用のたびにそちらへ足す。

## Why

2026-12-17 まで CHANGES-ACD-1.6.txt の中ほどだった。議題 123 の採用でその冊が 904 行になり、Check 52 の advisory（900）を越えた。議題 127 で、予算を上げずに byte のまま分けた（議題 107 と同じ型）。採用ごとに 30〜80 行伸びる冊で、950 へ上げても余白は 46 行しか無かったため。移した塊の sha256 は e90d6c32… で前後同じ。名に FROM- を使わない —— 道具は `-FROM-<x.y>` を「x.y を基準にした差の冊」と読む（議題 107）。

## How

元の冊で、`(Items 1.5-1 to 1.5-36 are in …)` の次（空行を 1 つ挟む）に案内の行 `(Items 1.6-1 to 1.6-50 are in LICENSES/CHANGES-ACD-1.6-ITEMS-1.6.txt.)` がある。`_lib_draft_counts.with_changes` と `merge_from_lists` がこの冊の項をその位置へ戻して読むので、冒頭を読む Check と道具（468n・468b・468s・sync_stated_counts）は分ける前と同じ文を読む。分ける前と後の合流の結果は byte で一致した（議題 127 の予行）。確定の日には `merged_lists` がこの冊を名指し、草案ヘッダの一部として付録の冊へ戻し、この冊は pointer になる —— 凍結した版の一覧は 1 本。

## Constraints

- 項の文は変えない（byte のまま）。直すなら、元の冊の項と同じ手順で。
- 新しい項（1.6-98 から）は元の冊に足す。この冊には足さない。
- 2 つの案内の行の間の空行は、あってもなくても合流の文は同じ。議題 127 の予行では、隣り合わせると 1.5-36 と 1.6-1 の間の空行が落ちた。2026-12-17 に `merge_from_lists` を直し、隣り合う案内の行の後に空行を足すようにした。`_lib_draft_counts.py --self-test` がこの 2 つの形を照らす。

## Change impact

道具の直しは要らなかった（案内の行の形 `Items <x>-1 to <x>-<n>` は議題 107 の正規表現が x = 版でも読む）。確定の予行（rehearse_version_freeze）で、確定の直後の RED は分ける前と同じ。

## Audience-specific notes

- **監査人**: 分ける前の項は、この冊を足した commit の親の `CHANGES-ACD-1.6.txt` の 37〜487 行に在る。
- **採用検討者**: 1.4 からの差の一覧は 3 冊（本冊・ITEMS-1.5・この冊）にまたがる。順に読むと 1 本の一覧になる。

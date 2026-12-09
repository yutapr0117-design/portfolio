---
file: LICENSES/CHANGES-ACD-1.6-ITEMS-1.5.txt
audience: ai, human (提出者), 監査人, 採用検討者
last-updated: 2026-12-09
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (1.4 からの差の一覧・この冊の元) / LICENSES/ACD-1.6-CHANGELIST.md (理由)
---

# LICENSES/CHANGES-ACD-1.6-ITEMS-1.5.txt

## What

1.6 草案と 1.4（提出する版）の効果の差のうち、1.5 で入った差の項（1.5-1〜1.5-36）。門で読まれた一覧の述べ直しで、この後は増えない。

## Why

2026-12-09 まで CHANGES-ACD-1.6.txt の前半だった。その冊が議題 104 の採用で 985 行になり、1,000 行（Check 365・BLOCKING）の手前に来たので、議題 107 の甲で byte のまま分けた（移した塊の sha256 は f227d040… で前後同じ）。名に FROM- を使わない —— 道具は `-FROM-<x.y>` を「x.y を基準にした差の冊」と読む（議題 107・機械層）。

## How

元の冊の同じ位置に案内の行 `(Items 1.5-1 to 1.5-36 are in LICENSES/CHANGES-ACD-1.6-ITEMS-1.5.txt.)` があり、`_lib_draft_counts.with_changes` と `merge_from_lists` がこの冊の項をその位置へ戻して読む（議題 107 の道具・PR 8315）。門の読み手に渡る一覧（listed-changes）は、分ける前と byte で同じ。

## Constraints

- 項の文は変えない（議題 107 の条件・byte のまま）。直すなら、門で読まれた一覧の述べ直しとして errata と同じ手順で。
- 1.6-N の項は元の冊に残る。

## Change impact

読む道具（with_changes・merge_from_lists・468ae・確定の伴の冊）の冊の名は機械層の PR 8315 とその追従が持つ。

## Audience-specific notes

- **監査人**: 分ける前の項は、この冊を足した commit の親の `CHANGES-ACD-1.6.txt` の 34〜400 行に在る。

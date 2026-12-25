---
file: LICENSES/CHANGES-ACD-1.7.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.7-DRAFT.txt / LICENSES/ACD-1.4.txt / LICENSES/ACD-1.7-CHANGELIST.md
---

# LICENSES/CHANGES-ACD-1.7.txt

## What

出す版 ACD-1.4 と 1.7 草案の最終の差を、条ごとに書いた英文の一覧。1 項に主の条 1 つと向き 1 つ。末に「変わらない条」「1.4 から消えた条」「条は残ったが消えた 1.4 の語」の段を持つ。

## Why

1.5 と 1.6 の門は、2 回とも条の字でなく一覧の書き方（1 つの変更を 2 つの項が食い違う向きで書く）で落ちた。1.6 の項を持ち越さず、1.4 と 1.7 の条の字から書き直した（議題 173・2026-12-25）。

## How

項の頭の「Section N.M [ACD-1.4 Section …]」で両方の条を引き、向きの語を読む。1.6 からの変更は案内の行が指す `CHANGES-ACD-1.7-FROM-1.6.txt` に在り、`_lib_draft_counts.with_changes()` が草案の冒頭へ組み合わせて読む。

## Constraints

比べる相手は ACD-1.4 だけ。前の草案と比べた語を書かない。1 項に向きの語は 1 つ。1.4 の字を引用符で引くときは、項の頭にその条を挙げる（Check 468b）。

## Change impact

1.7 の門の読み手に渡す一覧である。固定（GATE-PIN）の後は動かさない。確定すると CHANGELIST の付録へ移り、この file は指し先になる。

## Audience-specific notes

- **監査人**: 向きの語は、項が正しいことの証明ではない。両方の本文を原本として当てる。確かめたのは AI で、法律家ではない。

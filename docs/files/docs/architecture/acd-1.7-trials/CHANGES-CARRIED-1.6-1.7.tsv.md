---
file: docs/architecture/acd-1.7-trials/CHANGES-CARRIED-1.6-1.7.tsv
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/CHANGES-ACD-1.7.txt / LICENSES/ACD-1.6-CHANGELIST-APPENDIX.md
---

# docs/architecture/acd-1.7-trials/CHANGES-CARRIED-1.6-1.7.tsv

## What

1.6 の変更の一覧の 133 項（1.5-1〜1.5-36・1.6-1〜1.6-97）が、1.7 の一覧のどの項へ入ったかの対応表。作成: 本文 27cebe（Claude・道具の出力）。

## Why

1.7 の一覧は 1.6 の項を持ち越さずに書き直した（議題 173）。古い項の差が黙って落ちていないことを、後から誰でも辿れるようにする。

## How

1 列目が 1.6 の項、2 列目が行き先。`1.7-N` は項、`=N.M` は「変わらない」の表の条、`#` は末の段、`dropped:` は落とした理由。

## Constraints

行き先が在ることは、項の中のすべての文が移ったことを意味しない（ドシエと採掘が文ごとに当てて、落ちた差を別に見つけた）。

## Change impact

1.7 の一覧の番号を振り直したら、この表も同じ commit で作り直す。

## Audience-specific notes

- **監査人**: 番号の対応だけの表で、効果の向きは両方の一覧と本文で確かめる。

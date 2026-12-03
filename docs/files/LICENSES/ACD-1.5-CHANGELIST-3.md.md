---
file: LICENSES/ACD-1.5-CHANGELIST-3.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-03
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md / LICENSES/ACD-1.5-CHANGELIST-2.md / LICENSES/README.md
---

# LICENSES/ACD-1.5-CHANGELIST-3.md

## What

1.5 の CHANGELIST の 3 冊目。合議の記録のうち議題 0〜30（2026-11-23〜11-25）の決定の行を、元の冊から 1 字も変えずに移した置き場。議題 31 からの行は元の冊に在る。

## Why

元の冊は 2026-12-03 に議題 61・62 の行で byte の advisory（Check 495・140,000）を越えた。合議の記録の節だけで約 108,000 byte あり、付表の置き場（2 冊目）も約 104,000 byte で、前半の約 41,000 byte を受けると 2 冊目が advisory を越える。それで決定の行の前半だけを 3 冊目に分けた（本文の役が賛成）。

## How (usage)

議題を番号で探すときは、0〜30 はこの冊、31 からは元の冊を見る。新しい議題の行は元の冊に足す。この冊の行は書き換えない（決定の記録）。

## Constraints

行の中の「この冊」「上の行」は元の冊で書いた時の語で、読み替えない。Check 464 などが `ACD-*-CHANGELIST.md` の glob で読む面にこの冊は入らない —— 移した行にしか現れない errata の E 番号が無いことを、移した日に確かめた。

## Change impact

元の冊の合議の記録の節の頭がこの冊を名指す。`LICENSES/README.md` の索引に 1 行。

## Audience-specific notes

- **統合**: 合議の記録は元の冊に足し続ける。元の冊がまた advisory を越えたら、次の範囲を同じ形でこの冊の末尾へ移す。

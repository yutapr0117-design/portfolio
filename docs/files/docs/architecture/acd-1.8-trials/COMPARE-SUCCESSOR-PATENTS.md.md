---
file: docs/architecture/acd-1.8-trials/COMPARE-SUCCESSOR-PATENTS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-28
canonical-ref: docs/architecture/acd-1.8-trials/COMPARE-SUCCESSOR-PATENTS.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/COMPARE-SUCCESSOR-PATENTS.md

## What

献呈した会社が合併したとき、相手の会社の特許を 1.8 で「外すと書く・黙る・及ぶと書く・合併の後の出願だけ及ぶ」の 4 つの形で比べる票の材料。場面ごとの答え、試作の字、語数、反例、逆側を並べる。採った字ではない。

## Why

不利な事実 #362 が、1.8 で 3 つの形を比べると約束していた。委員長の McCoy Smith 氏は 2017 年に、後から得る特許を明示して留保する承認済みの本文を知らないと書いている。

## How

Claude Duet が書いた。試作は `measure_trial.py --edits` で 1.8 草案に当てて測り、別の読み手 2 体に草案と試作の字だけを渡して、割れと失う物を挙げさせた。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。D の 2 版目には誰も反例を当てていない。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。A を採るなら 1.8 の開示の 24 項に 2 文を足すかを決める。

## Audience-specific notes

- 審査者: 未確定の作業場。英語の答えは `LICENSES/ACD-1.0.objection-map-reasoning.md` の O107。
- 実装者: 7.2 に合併の句を足す前に、2 回の反例の表を読む。

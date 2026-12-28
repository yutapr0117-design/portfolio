---
file: docs/architecture/acd-1.8-trials/CANDIDATE-10.2-NARROWER-NOTICE.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-28
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-10.2-NARROWER-NOTICE.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/CANDIDATE-10.2-NARROWER-NOTICE.md

## What

1.8 草案 10.2 の、狭い通知の除外の 2 文を書き直す候補。いまの字、候補、4 回の反例、退けた 2 つの形、測り、逆側を並べる。採った字ではない。

## Why

議題 197 で入った *"This holds only for"* の指す先が割れ、後ろの肢だけを指すと読むと、献呈者でない人が後から付けた通知でファイルが許しの外に出る。この条はファイルの許しが丸ごと有るか無いかを決める。

## How

Claude Duet が書いた（issue 21867）。候補の字は `measure_trial.py --edits` で 1.8 草案に当てて測り、別の読み手に前後の字だけを渡して効果の差を挙げさせた。

## Constraints

草案の字は本文の役だけが変える。ここは候補で、採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足し、据え置いたら `KNOWN-LIMITS-DELTA.md` に割れの項を足す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 10.2 を触る前に、退けた 2 つの形と、撤去した古い通知の割れを読む。

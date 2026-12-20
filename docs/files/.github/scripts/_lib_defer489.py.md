---
file: .github/scripts/_lib_defer489.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-20
canonical-ref: .github/scripts/safe_merge.py (呼ぶ側) / ACD-1.6-CHANGELIST.md の合議の記録 (議題 132)
---

# .github/scripts/_lib_defer489.py

## What

safe_merge が、PR を main に重ねて回した consistency の赤を調べる。赤が「Check 489 の道具が 60 秒で終わらない」だけなら、その確かめを PR の head の SHA の CI の 489 に委ねる。env `SAFE_MERGE_DEFER_489_TIMEOUT=1` のときだけ働き、既定では閉じている。委ねたときは、STOP ではなく `DEFERRED-489:` の行を出す。merge の前に、PR へコメントを残す（SHA・run id・時間切れの道具・単独の秒・main の最近の 489）。

## Why

2026-12-20 に手元の Mac が素の CPU で 7〜10 倍遅くなった。CI の 489 は 35〜47 秒で横ばいだったのに、手元の 489 の時間切れだけで統合の列が止まった。議題 132（5/0/0）で、物差しの 60 秒は動かさず、時間切れの帰属を CI に委ねる口を作ると決めた。条件 (a)〜(j) は docstring に書いてある。

## How to verify

`python3 .github/scripts/_lib_defer489.py --self-test`（doctest 20 件・Check 489 の表に登録）。条件ごとの mutation 7 件（他の ERROR・時間切れでない項・本体を触る PR・SHA・success・本数・30 秒の境）は、それぞれ名指しした関数の doctest で落ちる（2026-12-20 に手で当てた）。

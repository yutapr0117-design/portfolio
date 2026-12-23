---
file: .github/scripts/_lib_defer489.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-20
canonical-ref: .github/scripts/safe_merge.py (呼ぶ側) / LICENSES/ACD-1.6-CHANGELIST-4.md の合議の記録 (議題 133)
---

# .github/scripts/_lib_defer489.py

## What

safe_merge が、PR を main に重ねて回した consistency の赤を調べる。赤が「Check 489 の道具が 60 秒で終わらない」だけなら、その確かめを PR の head の SHA の CI の 489 に委ねる。env `SAFE_MERGE_DEFER_489_TIMEOUT=1` のときだけ働き、既定では閉じている。委ねたときは、STOP ではなく `DEFERRED-489:` の行を出す。merge の前に、PR へコメントを残す（SHA・run id・時間切れの道具・単独の秒・main の最近の 489）。

## Why

2026-12-20 に手元の Mac が素の CPU で 7〜10 倍遅くなった。CI の 489 は 35〜47 秒で横ばいだったのに、手元の 489 の時間切れだけで統合の列が止まった。議題 133（5/0/0）で、物差しの 60 秒は動かさず、時間切れの帰属を CI に委ねる口を作ると決めた。条件 (a)〜(j) は docstring に書いてある。

## Constraints

- 口は env `SAFE_MERGE_DEFER_489_TIMEOUT=1` でだけ開く。既定は閉じる（条件 (d)）。開け閉めは統合が行う。
- 489 の 60 秒（`_lib_ci_probe_table.LIMIT_SECONDS`）は読むだけで、動かさない（条件 (c)）。
- `GUARD_FILES` は 489 の本体・表・自己検査（2026-12-23 に `checks_ci_verify.py` から移した `_lib_ci_selftests.py`）。移した 6 本は移す前も本体の中で守られていたので、同じ被覆を保つ。
- 489 の道具・本体・表を触る PR は委ねない（条件 (e)）。この file 自身も表に載る道具なので、この file を直す PR は口を使えない。

## Change impact

- safe_merge の `overlay_check` だけが呼ぶ。env が無ければ、safe_merge の振る舞いは変わらない。
- 判定の文（`DEFERRED-489:`・「委ねない: …」）を変えたら、safe_merge の PR へのコメントの抜き出し（`DEFERRED-489:` と「を単独で」の行）も合わせる。

## Audience-specific notes

- **統合**: Mac が遅い間だけ env を開ける。出力の「単独で N 秒」が 30 を下回ったら外す。
- **機械層**: 489 の ERROR の文（checks_ci_verify.py）か、時間切れの項の文（_lib_ci_probe_table.py）を変えたら、`_ERR`・`_ITEM`・`_OK` の正規表現を同じ PR で直す。直さないと、口は黙って「委ねない」になる（安全側）。

## How to verify

`python3 .github/scripts/_lib_defer489.py --self-test`（doctest 45 件・2026-12-23 に GUARD_FILES の 1 件と、489 の OK の行の括弧の外に重い順の 5 行が続く形を読む 1 件を足した・Check 489 の表に登録）。2026-12-20 に手で当てた mutation 17 件は、それぞれ名指しした関数の doctest で落ちる。内訳は次のとおり。

- 条件: 他の ERROR・時間切れでない項・本体を触る PR・SHA・success・本数・30 秒の境。
- 古い success へ遡る・実行中の run を success と読む（`pick_run`）。
- import を 1 段だけたどる・関数の中の import を読まない・動的 import の名を読まない・`x.py` の文字列を読まない・importlib の無い file でも名を拾う（`import_closure`）。
- import 先を渡さない・委ねないのに通す・CI を聞かない（`try_defer` の配線）。

**(e) の範囲**: 489 の表の道具から推移的にたどった file。数えるものは 3 つある。

- `import` と `from … import`。
- `importlib` か `__import__` を書く file の、script の名に当たる文字列の定数（本文の指摘: `_lib_errata_closure` の自己検査は 8 本の名を `import_module` に掛ける）。
- `"x.py"` の形の文字列の定数（subprocess で回す script）。

12-20 の main で、105 本の道具から 271 file になった（scripts の 273 file のうち・外は `backfill_read_through.py` と `count_b_topics.py`）。ほぼ全部なので、**口が実際に効くのは `.github/scripts/` の `.py` を触らない PR**（LICENSES・docs・tests の PR）。多めに拾う向きで、安全側。

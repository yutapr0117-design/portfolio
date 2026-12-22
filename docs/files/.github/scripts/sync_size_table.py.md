---
file: .github/scripts/sync_size_table.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-06
canonical-ref: docs/architecture/file-size-budget.md (§2 の表) / .github/scripts/checks_size_budget.py (Check 424)
---

# .github/scripts/sync_size_table.py

## What

**`file-size-budget.md` §2 の「実測行数」列のうち、Check 424 が赤くする行だけを実測へ直す道具。** `allowed_drift()` が許す差の定義も持ち、Check 424 と共有する。

## Why

列の行が隣り合うので、別の file を直した PR どうしが git の上で衝突していた（2026-11-06 に 1 日 3 回）。`LICENSES/` の文書は毎日書かれるので ±50 行の幅を許し、幅の中ではこの列に触らない。上限の判定は Check 52 / 365 が実物の行数で行うので、幅は上限を緩めない。

## How

```sh
npm run sync-sizes
```

衝突したら main の表を取り直してから回す。

```sh
git checkout origin/main -- docs/architecture/file-size-budget.md
npm run sync-sizes
```

## Constraints

- 幅を許すのは `LICENSES/` の行だけである。コードと shipped 面の行は `wc -l` と一致させる（main.js の行数は §2 が権威）。
- 表に行を足す道具ではない。ファイル集合の一致は Check 59 が見る。

## Change impact

幅を変えるなら `allowed_drift()` だけを変える。Check 424 はそれを読む。

## Audience-specific notes

- **AI**: 行数の RED が出たら表を手で直さず、これを回す。
- **監査人**: `LICENSES/` の行の値は概数である。正確な値が要るときは `wc -l` で測る。

- **2026-12-23（424d）**: §2 表の「予算（上限）」「予算種別」の列を、§4 の BUDGET-DATA（Check 52 が読む唯一の値）と照らす Check 424d（ADVISORY）と、`sync_size_table.py` がその 2 列を BUDGET-DATA から写す処理を足した。main の 187 行のうち食い違いは 2 行で、`js/apps.js` は表が 650（2026-07-04 に表だけ締めた）・BUDGET-DATA が 1000 → 950（2026-08-23）—— 表を読む人には予算を超えて見え、Check 52 は黙っていた。もう 1 行は `LICENSES/ACD-1.0.review-readings.md` の 989 / 992。対照: 直す前の木で 424d が 2 行を名指し、同期の後は黙り、2 回目の同期は何も変えない。BLOCKING に上げるかは合議にかける。
- **2026-12-23（議題 144・424d を BLOCKING へ）**: 5 人の合議で 424d を BLOCKING に上げ、`js/apps.js` の予算（BUDGET-DATA）を 950 → 700 にした（672 行・advisory のまま）。条件は 3 つ: ERROR 文が `python3 .github/scripts/sync_size_table.py` を名指す・上げる前に表の全 187 行で食い違い 0・424d を足した PR の後の別の PR。424d を名指す mutation（BUDGET-DATA の `js/ai-page.js` 300 → 301）は `"advisory": True` を外し、gate の RED を名指しで数える形にした。逆側: apps.js の余白は 28 行（4%）で、育てば Check 52 がすぐ鳴る。

---
file: .github/scripts/verify_dossier_quotations_selftests.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-02
canonical-ref: docs/files/.github/scripts/verify_dossier_quotations.py.md (本体の doc) / docs/architecture/file-size-budget.md (Check 365 の 1,000 行)
---

# .github/scripts/verify_dossier_quotations_selftests.py

## What
`verify_dossier_quotations.py`（ドシエの逐語引用の照合の道具）の自己検査 5 本（summary_report_selftest / self_test_rounds / source_dates_selftest / long_quotes_selftest / fetch_scope_selftest）を置く module。合成の fixture と一時 dir だけで動き、ネットワークも実アーカイブも読まない。AI-generated implementation。

## Why
2026-12-01 に別の AI の PR 5 本（#5698 不足年・#5744 長い引用・#5807 取得済み 200 月の先・#5812 raw mbox と分冊・#6049 cache の鮮度）がそれぞれ本体に自己検査の関数を足し、本体が 801 → 1,122 行になって Check 365（1 file 1,000 行の BLOCKING）に当たった。本体（照合・取得・記録）と対照（挙動を確かめる関数）は変わる理由が違うので、対照を分けた。関数の中身は、本体の `CACHE` を差し替える `patch.object(sys.modules[__name__], …)` を本体の module を名指す形に替えた 5 か所を除いて元の PR のまま。

## How (usage)
本体の `main()` が `--self-test-summaries` / `--self-test-rounds` / `--self-test-source-dates` / `--self-test-long-quotes` / `--self-test-fetch-scope` の flag でこの module を lazy import して呼ぶ（この module が本体を import するので、本体の冒頭で import すると循環する）。Check 489 が各 flag を CI で回し、出力の文（"… self-test: N passed …"）を照らす。

## Constraints
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 489（各 flag の出力）・Check 108（この doc との対）・Check 52 / 365（行数）。
- 本体の関数名を `from verify_dossier_quotations import (...)` で名指しているので、本体で名を変えたら同じ commit でここも直す。

2026-12-02 の束ね（ec/adopt-rest-B-1202）で `self_test_fetch`（#5811・月途中の cache の取り直しと失敗時の保存）と `normalization_selftest_errors`（#5445・MIME 宣言のある本文だけの復号）もここへ置いた。本体の `--self-test-fetch` / `--self-test-normalization` が lazy import で呼ぶ。`fetch_scope_selftest` の fixture は終わった月（2009〜2025）だけを使う（月途中に取った cache を取り直すようになったので、今月を含むと要求数が暦日で変わる）。

## Change impact
本体 `verify_dossier_quotations.py` の main() の lazy import 行、Check 489 の flag の一覧（`checks_ci_verify.py`）、この doc。自己検査を足すときはこの module へ（本体を 1,000 行に戻さない）。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: self-test module; imports: verify_dossier_quotations; exports: 5 selftest functions returning (count, failures) or printing results; side effects: temp dirs only.

### For human engineers (新卒レベル想定)
本体の道具が正しく動くかを、本物のアーカイブを使わずに小さな作り物で確かめる関数の置き場です。本体の照合の規則を変えたら、ここの対照が落ちないかを `python3 .github/scripts/verify_dossier_quotations.py --self-test-<name>` で確かめます。

### For third parties (監査人 / 採用担当 / 学術研究者)
引用の照合という「審査者が最初に気づく種類の誤り」を止める道具に、対照（期待する挙動の見本）が付いていることの証拠。対照だけを分けたので、本体の差分は照合の規則の変更に限られる。

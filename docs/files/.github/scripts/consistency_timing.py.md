---
file: .github/scripts/consistency_timing.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/check_repository_consistency.py (import する側) / .github/workflows/architecture-validation.yml (CHECK_TIMING を立てる step) / .github/scripts/probe_scope.py (同じ形の import hook)
---

# .github/scripts/consistency_timing.py

## What

consistency の各 `checks_*` module の `run` の所要を測る import hook。環境変数 `CHECK_TIMING` が "1" のときだけ `run` を時間を測る関数で包み、終了時に「consistency の時間 (CHECK_TIMING): 計 N 秒・module の run の計 M 秒・上位 12: 名 秒・…」を 1 行出す。CI では Architecture の validate-level-constraints の consistency の step だけがこの変数を立てる。

## Why

CI の consistency の step は 84〜122 秒（2026-12-23 の main の run 9 本）で、PR ごとの待ちの大半を占める。log に出る時間は Check 489 の道具の行（4 並列・36〜60 秒）だけで、残りの約 50 秒がどの module で使われているかは出なかった。489 の重い行を 2 本速くした（#12097・#12365）が、効きは CPU で約 10 秒・4 並列の壁時計で数秒で、runner の揺れ（同じ木で 36〜60 秒）に埋もれて測れなかった。次に削る所を推測でなく CI の log の数で選ぶために足した（機械層・2026-12-23）。

## How

- `check_repository_consistency.py` が `import probe_scope` の直後に `import consistency_timing` する。**環境変数が無ければ何もしない**ので、ふだんの verify・mutation の probe・道具の出力は変わらない。
- 手元: `CHECK_TIMING=1 python3 .github/scripts/check_repository_consistency.py`（`CHECK_ONLY_MODULE` と一緒でもよい —— 範囲の外の module は 0.0 秒で出る）。
- 自己検査: `python3 .github/scripts/consistency_timing.py --self-test`（doctest 7 例と、一時の dir の `checks_*` module を実際に import して包まれることの 2 つ。Check 489 の表が回す）。

## Constraints

- 測るのは gate 本体からの呼び出し（`ctx.ROOT` がこの repo）だけ。Check 489 などの self-test が一時の木で他の module の `run` を呼ぶ分は数えない（数えると 489 の中の時間を 2 度数える）。
- 他の import hook（`probe_scope` の範囲の絞り）より前に `sys.meta_path` に置かれても、spec は残りの finder に任せてから loader を包むので、絞りの働きは変わらない。
- 出力は終了時（atexit）の 1 行だけ。判定（exit code・ERROR / WARNING の行）は変えない。
- 読んだ `CHECK_TIMING` は環境から消す。consistency の中の道具（Check 489 の行・確定の予行）が子のプロセスで consistency を回しても、子は測らず出力の終わりの行も変わらない。
- 同じ process に 2 つ目の finder が入っても（`CHECK_TIMING=1` の下の `--self-test`）、spec を任せる先から計りの finder を型で除くので互いに呼び合わない（初版は自分だけを除き、Check 489 の行が RecursionError で落ちた）。

## Change impact

- module の命名規則（`checks_*.py`）や、本体が module を import して `run(_ctx)` を呼ぶ形を変えると、この hook は測れなくなる。測れなくても判定は変わらず、出力の行が「(測った run が無い)」になる。
- 計（`計 N 秒`）は import の時点から終了までで、module の run の計との差が本体（monolith）に残る Check と import の時間。

## Audience-specific notes

- **AI**: CI の待ちを縮める増分は、この行の上位から選ぶ。Check 489 の道具の行（`checks_ci_verify` の中）は 4 並列なので、行を速くしても壁時計は 1/4 ほどしか縮まない —— 489 の行の秒は `rows489_sel` 型の直列の測りで別に見る。

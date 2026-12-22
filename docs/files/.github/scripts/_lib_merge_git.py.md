---
file: .github/scripts/_lib_merge_git.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/safe_merge.py
---

# .github/scripts/_lib_merge_git.py

## What

`safe_merge.py` の git の呼び出し（`ROOT`・`run`。fetch だけ 3 回まで間隔を空けて試す）と、その上の巻き戻しの守り。`revert_check` は、PR が main の最近の commit の足した行の半分以上を消し、その commit が消した古い行の半分以上を戻す形を止める（#3915・意図した revert は `--allow-revert`）。`revert_selftest_errors` はその自己検査（Check 507 が回す）。`_diff_lines`・`_sentences`・`_sentence_revert` は守りの部品。

## Why

2026-12-23 に `safe_merge.py`（893 / 900 行・12 月に 14 commit・統合の列が毎日使う）から無改変で移した。巻き戻しの守りは `ROOT` と `run` だけに依る塊で、safe_merge の外の名を使わない（依存の閉包を AST で数えた）。`run` は safe_merge 全体の git の呼び出しなので一緒に移した。統合と時刻を合わせ、列を空けて単独で入れた。

## How

`safe_merge.py` が `ROOT`・`run`・`revert_check`・`revert_selftest_errors` を同じ名前で import し直すので、使い方は変わらない。

```bash
python3 .github/scripts/safe_merge.py <PR> --dry-run
```

## Constraints

- **差し替えの効き方**: safe_merge の main・overlay_check・reland は、呼ぶたびに safe_merge の globals から `run` と `revert_check` を引く。`command_mode_errors`（`patch.dict(globals(), run=…, revert_check=…)`）と `_selftest_writer_arguments`（`patch.object(merge, "revert_check")`）は safe_merge の名を差し替えるので、今までどおり効く。`revert_selftest_errors` は `revert_check.__globals__`（= この module）の `run` を差し替えるので、`run` と `revert_check` は同じ module に置く。
- 移した日に、7 つの文の source が移す前と同じことを確かめた。対照: ここの `revert_check` を常に `[]` を返す形に壊すと、`revert_selftest_errors` が 2 件で気付く。

## Change impact

`run` を変えると、safe_merge のすべての git の呼び出し（fetch の試し直し・merge・worktree）が変わる。巻き戻しの判定の閾値を変えると、統合の列が止める PR が変わる。

## Audience-specific notes

- **ai**: safe_merge の新しい関数から `run` を呼ぶときは、safe_merge の globals の名（import し直した `run`）を使う。ここを直接 import すると、`command_mode_errors` の差し替えが効かない。
- **監査人**: 巻き戻しの守りは「最近の commit の行を戻す」形の発見で、意図の判定ではない。

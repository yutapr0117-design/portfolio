---
file: .github/scripts/_lib_ci_selftests.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_lib_ci_selftests.py

## What

Check 489 が回す自己検査のうち、他の Check や道具の実体を一時の写しへ当てる 6 本。`attribution_wrap_selftest_errors` と `attribution_range_selftest_errors` は実 Check 470 を凍結正文の写しへ当て（折り返し・範囲と列）、`comparison_argument_errors` と `submission_argument_errors` は道具の実 main の引数の解釈を、`reference_context_errors` と `attribution_annotation_errors` は参照の文脈と帰属の注の対照を見る。どれも見つけた誤りの文の list を返す（空なら通る）。

## Why

2026-12-23 に `checks_ci_verify.py`（936 / 975 行・12 月に 166 commit）から無改変で移した。BLOCKING（1,000 行・Check 365）まで 64 行だった。6 本は 489 の `run(ctx)` から名で呼ばれるだけの純関数で、`checks_ci_verify.py` の上の名前には依らない（`__file__` は同じ dir からの相対なので、移しても同じ repo を指す）。

## How

`checks_ci_verify.py` が同じ名前で import し直すので、489 の呼び出しと `checks_ci_verify.X` で読む側はそのまま動く（`checks_ci_verify.X is _lib_ci_selftests.X`）。

```bash
python3 .github/scripts/check_repository_consistency.py   # Check 489 がこの 6 本を回す
```

## Constraints

- 移した日に、6 本の source が移す前と同じ（AST の source の一致）ことと、main と branch で 6 本の返す誤りがともに 0 件であることを確かめた。
- 6 本を的にする mutation は移した日に 0 件（`checks_ci_verify.py` を的にする 3 件はどれも残る側の行）。doctest も 0 件。

## Change impact

489 の自己検査の中身を変えると、470 の引用の照合・道具の引数の解釈・参照の文脈の対照が、CI で確かめられる範囲が変わる。新しい自己検査は、他の Check の実体を写しへ当てるものならここへ、489 の表（道具の flag と期待の出力）なら `_lib_ci_probe_table.py` へ足す。

## Audience-specific notes

- **ai**: 6 本は一時 dir を作って実 Check を当てる。名前を変えるときは `checks_ci_verify.py` の import と 489 の呼び出しを同じ commit で直す。
- **監査人**: 0 件は「その対照で誤りが見えなかった」であって、470 などの Check がすべての入力で正しいことは示さない。

---
file: .github/scripts/checks_self_integrity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/check_repository_consistency.py (dispatch・CHECK_SOURCE_FILES) / docs/architecture/check-repository-consistency-map.md (45・70) / docs/architecture/check-repository-consistency-map-2.md (431)
---

# .github/scripts/checks_self_integrity.py

## What

Check の集まりそのものの自己整合を見る Check 3 つだけを持つ split module。45 = 全 module の docstring の番号の一覧と `# ── N.` の section 見出しが同じ番号の集合で、どちらも 1..N に飛びも重なりも無い。70 = runbook §9 の「consistency Check 総数」と最大番号が実装の最大番号と同じ。431 = `checks_*.py` が実在し、`CHECK_SOURCE_FILES` に登録され、本体で `run(_ctx)` される —— の 3 つの集合が同じ。

## Why

本体 `check_repository_consistency.py` が advisory の手前（942 / 950 行）で、module を 1 本切り出すたびに登録 1 行と呼び出しの節で伸びる。本体に残っていた Check の本文はこの 3 つだけで、どれも file を読んで比べる静的な照合なので、位置に依らずに移せる。2026-12-23 に無改変で移した（行の中身は byte で同じ・`def run(ctx):` の中へ 4 桁字下げしただけ）。本文の "this file" は、移す前の本体を指す。

## How (usage)

```bash
python3 .github/scripts/check_repository_consistency.py
CHECK_ONLY_MODULE=checks_tooling python3 .github/scripts/check_repository_consistency.py   # 45 / 70 / 431 も走る (probe_scope の ALWAYS)
```

## Constraints

- `CHECK_SOURCE_FILES` と `_aggregate_check_numbers` は本体に残り、`ctx.CHECK_SOURCE_FILES` と `ctx.aggregate_check_numbers` で受け取る（Check 105 と同じ形）。本体はこの module を全 module の後で呼ぶ。
- 431 は本体の本文（`run(_ctx)` の呼び出しの行）を file から読む。431 を名指す mutation の的は本体の呼び出しの行のまま（この module ではない）。45 / 70 の mutation の的も他の file（`checks_ci_verify.py`・`checks_version.py`・runbook）で、自分を検証する Check を自分の file に当てる mutation は無い。
- `probe_scope.py` の `ALWAYS` に入っているので、範囲を絞った run でも必ず走る（本体に在った頃と同じ被覆）。

## Change impact

- 本体の `CHECK_SOURCE_FILES` の名前、`_ctx.aggregate_check_numbers` の行、`run(_ctx)` の呼び出しの形を変えると、ここの 3 つの Check が読むものが変わる。
- module を足すときの 3 か所（file・`CHECK_SOURCE_FILES`・`run(_ctx)`）は 431 が照らす。

## Audience-specific notes

- **ai**: 新しい Check を足したら、その module の docstring の一覧と `# ── N.` の見出しと runbook §9 の総数を同じ commit で直す（45 と 70 が照らす）。
- **監査人**: この 3 つが緑でも、各 Check の中身が正しいことは示さない —— 示すのは、一覧・見出し・総数・登録・実行が互いに合っていることだけ。

## 検証範囲の明示

- 検証済み: 移した 106 行と一覧の 28 行が移す前の本体の行と同じ。本体の scoped run と、この branch の scoped run で 45a/45b/45c・70・431 の出力が同じ。
- 未検証: なし（静的な照合だけを持つ）。

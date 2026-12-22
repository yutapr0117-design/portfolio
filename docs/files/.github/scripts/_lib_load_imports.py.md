---
file: .github/scripts/_lib_load_imports.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: .github/scripts/_selftest_topic_wrapping.py
---

# .github/scripts/_lib_load_imports.py

## What

`load_time_closure(names, scripts)` の 1 関数。`scripts` の中の file 名の根から、module の読み込みの時に走る局所 import（先頭の `import x` / `from x import y`、`if`・`try`・`with`・class の本体・`__main__` の分岐の中のものも）を推移的にたどり、同じ dir に在る file 名の集合（根を含む）を返す。関数の中の import は拾わない。

## Why

道具と helper を名の一覧で一時の dir へ写して回す自己検査（`_selftest_topic_wrapping.py`・`_selftest_round_boundary.py`・`moved_clauses.py --command-self-test`）は、写した道具が先頭で import する lib を一覧に持っていないと、一時の木で import に失敗する。2026-12-22 に census のヘッダと本文の切り出しを新しい `_lib_census_mail.py` へ移した PR（#11226）で、2 つの一覧にその名が無く、CI の Check 489 が赤になった —— 出力の file が無いという FileNotFoundError で出たので原因が見えにくかった。一覧を手で直す代わりに、根から数える。

## How

3 本の自己検査が、関数の中で import する lib を名で挙げ（`BASE`・`named`）、それらが読み込みの時に import する lib をこの関数で足す。数えた閉包は、作った日の main では 3 本とも手書きの一覧とちょうど一致した（census の根で 4・add_round と census の根で 7・moved_clauses の根で 5）。census から `_lib_census_mail` の import を外した写しでは閉包が 1 本減る（対照）。doctest 8 件は `run_all_doctests.py` が拾う。

## Constraints

- **多めに拾う `_lib_defer489.import_closure` を写す一覧に使わない**。あちらは関数の中の import と `"x.py"` の文字列も拾い、census と add_round の根から 278 本を返した（489 を委ねるかの判断には安全側でも、写す一覧には広すぎる）。
- 関数の中の import は拾わないので、関数の中で import する lib は各自己検査が名で挙げ続ける。`importlib` や `__import__` の動的な import も拾わない。
- `PYTHONPATH` を repo の scripts へ向けて写さない lib を repo から読ませる自己検査（`_selftest_private_hash_compat.py`）は、この閉包が要らない。

## Change impact

拾う範囲を狭めると、3 本の自己検査が一時の木で import に失敗する（出力の欠落として落ちる）。広げると写す file が増え、写した道具が在ることで振る舞いを変える道具（在れば回す型）が一時の木で動きうる。

## Audience-specific notes

- **監査人**: 閉包が手書きの一覧と一致することと、import を外した対照で 1 本減ることを、作った日に確かめた。3 本の自己検査は 36/36・15/15（original unchanged=True）・26/26。

---
file: .github/scripts/probe_scope.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: .github/scripts/mutation_probe.py (使う側) / .github/scripts/check_repository_consistency.py (import する側) / .github/workflows/mutation-probe.yml (所要の記録)
---

# .github/scripts/probe_scope.py

## What

mutation-probe が consistency gate を「名指した Check の module だけ」で走らせるための import hook。環境変数 `CHECK_ONLY_MODULE` があるときだけ、それ以外の `checks_*` module の `run` を、gate 本体（ctx.ROOT がこの repo）からの呼び出しでは何もしない関数へ差し替える（self-test が一時の木で回す実 Check は動く —— 2026-12-21 まで無条件に空にしていたので、Check 489 が中で回す 476・470・473b の self-test 67 例が scoped の走りで必ず赤になり、489 を名指す mutation は速い経路で何を壊しても caught になっていた・`scoped_out`）（module 自体は import されるので、他 module が使う helper は残る）。値が `__monolith__` なら、すべての module の `run` を空にする。

## Why

probe は mutation 1 件ごとに gate 全体（約 60 module）を走らせていた。2026-11-03 の実 CI で 1 件 10.3 秒・shard あたり 25.7 分となり、timeout 30 分に対する余裕が 1.17 倍まで縮んだ。`mutation-probe.yml` は 2026-09-29 に「余裕が 1.5 倍を切ったら、分割ではなく gate 全体を走らせる構造を見直す」と記録していた（1 件あたりの所要は Check が増えるたびに伸び、分割では止まらない）。帰属は 2026-09-29 から「名指した Check が発火したか」で決まるので、まずその module だけで走らせる。ローカル実測で gate 1 回が 5.81 秒 → 0.23 秒。

## How

- `check_repository_consistency.py` が冒頭で `import probe_scope` する。**環境変数が無ければ何もしない**ので、通常の verify / CI の挙動は不変。
- `mutation_probe.py` の consistency ループは、`module_of_check()` で名指した Check の module を引き、`run_gate(only=…)` で走らせる。名指しどおり捕捉されればそれで決まり、捕捉されなかったときだけ gate 全体で走らせ直して従来どおり分類する（SURVIVED / MISATTRIBUTED / CRASHED の判定は変わらない）。

## Constraints

- 通常の gate で `CHECK_ONLY_MODULE` を設定しないこと（設定すると大半の Check が走らない）。
- 速い経路は「捕捉された」ことにしか使わない。捕捉されないときの結論は必ず gate 全体で出す。
- `ALWAYS`（2026-12-23・`checks_self_integrity`）の module は、範囲を絞っても run を空にしない。自己整合の 45 / 70 / 431 は本体に在った頃、どの `CHECK_ONLY_MODULE` でも本体と一緒に走っていたので、module へ移した後も同じ被覆にした（判定は `scoped_away()`・doctest 4）。

## Change impact

- module の命名規則（`checks_*.py`）や、monolith が module を import して `run(_ctx)` を呼ぶ形を変えると、この hook は効かなくなる。効かなくても速い経路が外れるだけで、判定は gate 全体の走らせ直しで正しく出る。

## Audience-specific notes

- **AI**: probe の所要が timeout に近づいたら、まず速い経路が実際に使われているか（ログの所要）を確かめる。

## 検証範囲の明示

未知の `CHECK_ONLY_MODULE` は全 split Check を省略するのでなく、検査前に非ゼロで停止する。実在する `checks_*.py` と `__monolith__` だけを受け付ける。部分実行には専用の完了文を出し、全 repository の検証済み表示と区別する。`python3 -m doctest .github/scripts/probe_scope.py` で名の正常・不正対照を試せる。

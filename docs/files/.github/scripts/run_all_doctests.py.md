---
file: .github/scripts/run_all_doctests.py
audience: ai, human, auditors
last-updated: 2026-12-21
canonical-ref: .github/scripts/checks_tooling.py (Check 512) / docs/architecture/check-repository-consistency-map-2.md
---

# .github/scripts/run_all_doctests.py

## What

`.github/scripts/*.py` のうち `>>> ` で始まる行を持つ file を名の一覧なしで全部拾い、import して `doctest.testmod` を回す。失敗・import の失敗・`>>> ` を持つのに例を 1 つも集めない module を名指し、最後の行に `doctest-all: M modules / N examples / F failed / Z collected-none` を出す。Check 512 (ADVISORY) の本体。

## Why

doctest は関数の読み方の仕様であることが多いが、どこかが testmod を呼ぶか、Check 489 の表がその道具の self-test を回すときにだけ走る。2026-12-21 に数えると、doctest を持つ 70 本 (1,130 例) のうち 7 本・約 135 例 —— `scan_draft_ambiguity.py` の 91 例 (Check 468ab の型の判定の例) ほか —— が CI のどこでも回っていなかった。壊れても緑のまま main に入る。

## How

`python3 .github/scripts/run_all_doctests.py` —— 全部を 1 つの process で回す (0.3 秒・2026-12-21)。失敗か集めない module が在れば rc=1。`--self-test` は作り物の module (通る・落ちる・docstring の外にだけ `>>> `・`>>> ` なし・循環 import の組) で、拾う数・例の数・名指しを当てる。

**循環 import の組**: 本体と、本体からだけ使う lib (`find_stale_absence.py` と `_lib_stale_absence_evidence.py`) は、lib を先に import すると「partially initialized」で落ちる。名の順の 1 巡目で ImportError になった module は後回しにし、2 巡目で回す (本体の import が lib を `sys.modules` に入れている)。2 巡目でも落ちれば失敗に数える。2026-12-21 に #9306 の後の main で見つけた。

Check 512 は、import した道具の状態が他の Check へ漏れないよう、この道具を別の process で回す。

## Constraints

doctest の無い道具は数に入らない。doctest が正しい仕様かは見ない。`if __name__ == "__main__":` の外で仕事をする道具は import の時に動く（Check 512 が別の process で回すのはそのため）。名の一覧を持たないので、新しい道具の doctest も自動で入る —— 一覧を足して絞らない。

## Change impact

Check 512（ADVISORY）がこの道具の self-test と全数の 2 回を回し、最後の行 `doctest-all: M modules / N examples / 0 failed / 0 collected-none` の形を照らす。出力の最後の行の形を変えるときは Check 512 の正規表現も同じ commit で直す。

## Audience-specific notes

- 道具を書く人: doctest を足したら、この道具で回る（`python3 .github/scripts/run_all_doctests.py`）。落ちたら関数か例のどちらが正しいかを決めて直し、例を消して黙らせない。
- 機械層: BLOCKING へ上げるのは合議（他人の PR を止めうる）。

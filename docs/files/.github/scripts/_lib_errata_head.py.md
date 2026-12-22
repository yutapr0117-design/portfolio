---
file: .github/scripts/_lib_errata_head.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: .github/scripts/checks_license_self_reporting.py (Check 460 の face (l) と (v)) / LICENSES/ACD-1.0.errata.md
---

# .github/scripts/_lib_errata_head.py

## What

`errata.md` の冒頭が自分について述べる 2 つの文を、その下の表と照らす関数 `errata_head_failures(et, num_words, matches)`。face (l) は「N items are recorded」の N と表の行数、face (v) は「N of them (E…) are closed in …」の一覧と、表で閉じたと述べる行・閉じていない行の名指し。返り値は (face (l) の誤り, face (v) の誤り)。

## Why

2026-12-22 に `checks_license_self_reporting.py`（予算 875/875）から無改変で移した（名の置き換えだけ）。冒頭の件数を過少に申告すると「既知の欠陥を小さく言う」最悪の向きになるので、Check 460 の face として BLOCKING で照らしている。

## How

呼び手（Check 460）が `errata_text` で errata の全冊を読み、件数の語の表 `_NUM_WORDS` と `closure_matches` を渡す。返った誤りは、呼び手が face のコメント `# (l)` / `# (v)` の下で `_bad460.append` する。

## Constraints

- append を lib へ移さない: Check 469 (a) は face の区間の `_bad460.append` を AST で数え、`_FaceTagged460` は append を呼んだ行で face を決める。
- `matches` を lib で import しない: `_lib_errata_closure.py --self-test` は呼び手の module の `closure_matches` を旧い意味へ差し替えて face (v) を回す。lib が自分で import すると差し替えが効かず、その対照が黙る。

## Change impact

文の形（"items are recorded" / "of them (…) are closed in"）を変えると、Check 460 の face (l) / (v) と、Check 498 (a)（2 つ目の数）が読む形も変わる。errata の冒頭を書き換える PR は両方を回す。

## Audience-specific notes

- **監査人**: doctest（6 件）が一致・件数の食い違い・一覧の食い違いの 3 つを示す。face の帰属は Check 460 の誤りの頭の「(l)」「(v)」で見る。

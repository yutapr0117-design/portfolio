---
file: .github/scripts/_lib_quotation_faces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_quotation.py (docstring の 470d・506 と `# ── 506.` の区間)
---

# .github/scripts/_lib_quotation_faces.py

## What

`checks_license_quotation.py` の 2 つの本体: **470d**（冒頭で clause-numbers を宣言する文書が外向きの面に在ること・逆側の ADVISORY —— 宣言も面への載りも無く §N.M を 10 以上引く冊）と、**506**（審査者が読む面で判例を引く段落が、rounds/ の写しか URL か「未読」の明示を持つこと）。

## Why

`checks_license_quotation.py` が 549 行で行の advisory（500・Check 52）を越えた（2026-11-30）。今日伸びたのは 470d と 506 の本体なので、判定の文を変えずにここへ移した。docstring の項目・`# ── N.` の見出し・`check` の呼び出しは `checks_license_quotation.py` に残る（Check 45 の三点の一致と、Check 105 の「区間が自分の番号を名指す check 呼び出しを持つ」）—— 506 の本体は check を呼ばずに結果の組を返し、区間が `check` を呼ぶ。

## How (usage)

直接は回さない。`check_repository_consistency.py` が `checks_license_quotation.run` を呼び、その中で `declared_faces_470d(ROOT, check, _OUTWARD470B)` と `case_sources_506(ROOT, _FACES506)` を呼ぶ。面の一覧は呼ぶ側が渡す（循環 import を避ける）。

## Constraints

- 470d の作業記録の名の型（`_RECORD470D`）と理由つきの表（`_NOT_OUTWARD470D`）はここに在る。外向きの冊を増やすときは `checks_license_quotation._OUTWARD470B`、記録を外すときはここの表を直す。
- 470d の front matter は独立した `---` 行の間だけを読む。description・コメント・複数行の値の中の `---` は終端ではない。宣言がその後ろにあっても、未掲載の面を引用照合から外さない。本文の見本や `----` という横線は front matter とみなさない。
- `declaration_boundary_selftest_errors()` は一時資料に実際の 470d を当てる10対照。引用符・コメント・複数行の値・改行形式と、本文だけの宣言・宣言なしを区別し、Check 489 が毎回実行する。正式な文書や面の一覧を書き換えない。

## Change impact

470d・506 の判定が変わる。分けた前と後で、470d・470d (ADVISORY)・506・506 (ADVISORY) の出力の行は 1 字も変わらない（2026-11-30 に比べた）。

## Audience-specific notes

- **新卒**: 判例の型（英米・日・仏・EU・独の番号）を足すときは `_CASE506`。
- **監査人**: 506 の母数は OK の行に出る。
- **エンジニア**: 506 の区間の check 呼び出しを lib へ戻さない（105 が「見出しだけの区間」で止める）。

## Touch points

LICENSES/*.md を読むだけで、書き換えない。

## Related

- `.github/scripts/checks_license_quotation.py`
- `.github/scripts/add_law_snapshot.py`（判例・法令の写しを置く）

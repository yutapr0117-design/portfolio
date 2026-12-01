---
file: .github/scripts/_lib_quotation_faces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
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

- 506 は `rounds/` の参照をローカルの写しとして数える前に、`LICENSES/rounds` 内の実在するファイルへ解決するかを見る。欠落・ディレクトリ・範囲外へのリンクは出典として数えない。別に URL / CELEX / 未読の明示があればその経路を保つ。本文の内容や判例との対応、遠隔 URL の到達性を認定する検査ではない。
- `_selftest_case_local_sources.py` を Check 489 から実行し、実 consumer の正負、既存 Check 471 の射程、および現在の公開資料の全結果を照合する。一時 fixture と公開資料の読み取りだけを使う。

- 470d の作業記録の名の型（`_RECORD470D`）と理由つきの表（`_NOT_OUTWARD470D`）はここに在る。外向きの冊を増やすときは `checks_license_quotation._OUTWARD470B`、記録を外すときはここの表を直す。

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

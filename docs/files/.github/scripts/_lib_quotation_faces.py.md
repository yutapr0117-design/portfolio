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

通常は直接回さない。`check_repository_consistency.py` が `checks_license_quotation.run` を呼び、その中で `declared_faces_470d(ROOT, check, _OUTWARD470B)` と `case_sources_506(ROOT, _FACES506)` を呼ぶ。面の一覧は呼ぶ側が渡す（循環 import を避ける）。

`python3 .github/scripts/_lib_quotation_faces.py --self-test-source-urls` は30条件を実 `case_sources_506` の旧・新の出典判定で各1回検査し、現行資料の結果も照合する（計61対照）。Check 489 から自動実行する。旧判定対照は同じ consumer に従来の `_SRC506.search` を注入したもので、旧 checkout の実行とは区別する。

## Constraints

- 470d の作業記録の名の型（`_RECORD470D`）と理由つきの表（`_NOT_OUTWARD470D`）はここに在る。外向きの冊を増やすときは `checks_license_quotation._OUTWARD470B`、記録を外すときはここの表を直す。
- 470d の front matter は独立した `---` 行の間だけを読む。description・コメント・複数行の値の中の `---` は終端ではない。宣言がその後ろにあっても、未掲載の面を引用照合から外さない。本文の見本や `----` という横線は front matter とみなさない。
- `declaration_boundary_selftest_errors()` は一時資料に実際の 470d を当てる10対照。引用符・コメント・複数行の値・改行形式と、本文だけの宣言・宣言なしを区別し、Check 489 が毎回実行する。正式な文書や面の一覧を書き換えない。

- HTTP(S) の出典は `urlsplit` で空でない host と解析できる port を要求する。`https:///judgment`、host のない query / fragment / port / userinfo、壊れた IPv6・port を出典として数えない。根拠は [RFC 9110 §4.2.1–4.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-4.2.1)。
- URL は1つの token として消費し、その内部の `rounds/…` や `CELEX:…` を別の出典として拾い直さない。同じ段落の独立した有効な出典、明示された未読の扱いは保持する。
- これは HTTP authority の最低条件の照合で、完全なURI構文、DNS、到達性、判決との対応、資料の真偽や法的結論は検証しない。写しと CELEX の既存判定や段落の範囲は変更しない。

## Change impact

切り出した時点では、470d・506 の出力は前後で同一だった。今回の変更は、出典の文字列を発見しても HTTP(S) のホストが無い場合などを成功扱いしない。自己対照は現行資料の結果（ADVISORYを含む）を旧判定と比較し、実資料には書き込まない。

## Audience-specific notes

- **新卒**: 判例の型（英米・日・仏・EU・独の番号）を足すときは `_CASE506`。
- **監査人**: 506 の母数は OK の行に出る。
- **エンジニア**: 506 の区間の check 呼び出しを lib へ戻さない（105 が「見出しだけの区間」で止める）。

## Touch points

LICENSES/*.md を読むだけで、書き換えない。

## Related

- `.github/scripts/checks_license_quotation.py`
- `.github/scripts/add_law_snapshot.py`（判例・法令の写しを置く）

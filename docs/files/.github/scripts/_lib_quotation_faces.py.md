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

通常は `check_repository_consistency.py` が `checks_license_quotation.run` を呼び、その中で `declared_faces_470d(ROOT, check, _OUTWARD470B)` と `case_sources_506(ROOT, _FACES506)` を呼ぶ。面の一覧は呼ぶ側が渡す（循環 import を避ける）。

506 の `paragraphs_506()` は空行と ATX 見出しで段落を切る。見出しは連続する下位の見出しと最初の本文までを同じ文脈として扱い、同格・上位の見出しに切り替われば連結しない。空行なしの見出しも境界にする（[CommonMark 4.2](https://spec.commonmark.org/0.31.2/#atx-headings)）。fenced code 内の `#` は見出しとして切らず、原文の位置を保持して診断の行番号を出す。 英語の未読マーカーは大文字・小文字を区別せず単語単位で照合し、`not ready` / `not readable` を `not read` の明示と取り違えない。

`python3 .github/scripts/_lib_quotation_faces.py --self-test` は一時文書に実際の506を当てる30対照。別節の URL / 未読を借りる形を拒否し、直後の本文の出典と未読の明示は維持する。Check 489 からも実行し、実在する法的説明や写しを書き換えない。

## Constraints

- 470d の作業記録の名の型（`_RECORD470D`）と理由つきの表（`_NOT_OUTWARD470D`）はここに在る。外向きの冊を増やすときは `checks_license_quotation._OUTWARD470B`、記録を外すときはここの表を直す。
- 506 は出典の在りかの記載を検査する。URL が判決そのものか、同じ段落の個々の事件とどの出典が対応するか、法的結論が正しいかは判定しない。空行と ATX 見出しの境界を扱うもので、Markdown の全構造を解析する道具ではない。

## Change impact

切り出した時点では、470d・470d (ADVISORY)・506・506 (ADVISORY) の出力の行は分ける前後で同一だった（2026-11-30）。その後の同日の修正は、別見出しの出典を借りる誤成功を止める。修正時の実資料38冊・引用66件は、両ADVISORYを含む結果の全体が旧実装と一致した。段落の境界を変えるときは30対照と、実際の検査結果を確認する。

## Audience-specific notes

- **新卒**: 判例の型（英米・日・仏・EU・独の番号）を足すときは `_CASE506`。
- **監査人**: 506 の母数は OK の行に出る。
- **エンジニア**: 506 の区間の check 呼び出しを lib へ戻さない（105 が「見出しだけの区間」で止める）。

## Touch points

LICENSES/*.md を読むだけで、書き換えない。

## Related

- `.github/scripts/checks_license_quotation.py`
- `.github/scripts/add_law_snapshot.py`（判例・法令の写しを置く）

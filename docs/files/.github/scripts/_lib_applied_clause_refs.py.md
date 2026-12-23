---
file: .github/scripts/_lib_applied_clause_refs.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_declaration.py (Check 508) / LICENSES/ACD-1.5.clause-reference.md (1.4 → 1.5 の条の対応の列)
---

# .github/scripts/_lib_applied_clause_refs.py

## What

Check 508 の本体。適用の面（LICENSE・llms.txt と写し 3 冊・llms-full.txt・README.md・REUSE.toml・index.html・robots.txt・sitemap.xml）と外向きの冊（Check 444m と同じ面）が「ACD-x.y §N」と書いた条が、その版の本文（凍結版 ACD-x.y.txt、無ければ作業中の草案）に在るかを照らす。

## Why

2026-12-04 の 1.5 の確定で、確定の道具は適用の面の版の文字列だけを ACD-1.4 → ACD-1.5 へ置換し、1.4 の条番号を残した（「ACD-1.5 §11.2」「§13 and §14」「§16.1」ほか 62 か所・1.5 は §1〜§10・52 条）。aio-guardian の照らしも、版の名だけを見る Check 444m も拾わなかった。議題 69（5/0/0）で Check にすると決めた。

## How (usage)

consistency の中で回る（`check_rows(ROOT)`）。単独では `python3 -c "import sys; sys.path.insert(0, '.github/scripts'); import _lib_applied_clause_refs as m; print(m.selftest_errors())"`。

## Constraints

- 適用の面（BLOCKING）: 文の中で版の名がちょうど 1 つなら、その文の § / Section の引用を全部その版に当てる。版の名が 2 つ以上なら、版の名の直後の連なり（「ACD-1.5 §2.2, §3」）だけを当てる。
- 外向きの冊（ADVISORY）: 版の名の直後の連なりだけ。文の単位で当てると、ドシエの節番号（「readings §1.35」）を同じ文の版の名の条と取り違え、26 冊で 138 件の誤検出だった。
- 条が在ることだけを見る。文の中身がその条に合うか（1.4 §10.1 と 1.5 §10.1 は別の条で両方在る）は見ない —— 鍵の語の表（`| 版 | 条 | 鍵の語 |`）は本文が作り、来たら読む口を足す（議題 69 の条件）。
- 版の名の無い文の § は、適用の版について書く面（LICENSE・llms 4 冊・llms-full・README・REUSE・robots）では適用の版に当てる（2026-12-04 に広げた: 確定の直後の LICENSE の「(§10.1, §16.4, §16.6)」を拾う —— 確定の直後の LICENSE を 1.5 として読むと 5 → 7 か所）。index.html と sitemap.xml はコメントが別の文書の節を引くので当てない。文が別の文書（.md・CLAUDE・AI2AI・Session Record・Check N）を名指せば当てない。
- 確かめた対照: 1.5 の確定の直後の LICENSE（1.4 の番号のまま）を 1.5 として読むと 5 か所を拾い、直した後は 0。

## Change impact

`face_numbering`（2026-12-23・議題 146）は Check 472 / 472q が面の版を名乗らない § を照らす版を決める（既定は出す版、`clause-numbers-role: record` の冊は宣言した凍結版）。説明と対照は `docs/files/.github/scripts/checks_license_submission.py.md`。

適用の面の一覧は確定の道具の APPLIED の面と同じものを持つ（別に増えたら両方を足す）。確定の予行の EXPECTED に 508 を載せた（確定の直後に赤くなりうる・対応は人が逐条で引く）。

## Audience-specific notes

- 確定の日: 508 が赤くなったら、適用する版の逐条の「前の版の条」の列で対応を引いて直し、aio-guardian で照らして digest を作り直す。

**2026-12-04（議題 84）**: `declaration_fit` —— 外向きの冊の冒頭の条番号の宣言（*Clause numbers are those of **ACD-x.y*** / `clause-numbers:`）の版で、版を名乗らない § を照らした外れが、ほかの確定した版の最小より明らかに多い（> 2 × 最小 + 5）冊を Check 508 の ADVISORY の枝で出す。1.5 の確定で QFC の宣言だけが 1.5 へ置換され、本文の 455 か所が 1.4 の番号のまま残った型（宣言 1.5 で外れ 158・1.4 なら 29）。法の条文やドシエの節の番号の外れはどの版でも同じ数だけ出るので、版の間の差だけを見る。

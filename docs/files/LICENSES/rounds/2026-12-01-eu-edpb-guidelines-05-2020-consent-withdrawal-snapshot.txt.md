---
file: LICENSES/rounds/2026-12-01-eu-edpb-guidelines-05-2020-consent-withdrawal-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-01-eu-edpb-guidelines-05-2020-consent-withdrawal-snapshot.txt

## What

European Data Protection Board, Guidelines 05/2020 on consent under Regulation 2016/679, Version 1.1 (adopted 4 May 2020) の paragraphs 2, 3, 8, 107, 113, 117, 118, 121, 122, 123 を 2026-12-01 に PDF を pdf_text.py (repo) で手元抽出した結果（portfolio-657c）。バイト単位の写しではない。

## Why

FAQ の個人データの段（ACD の許諾は GDPR の同意を代替しない・同意の撤回は撤回前の処理を違法にしない）の出典。EDPB の指針で、法そのものではない。（当てる条: ACD-1.4 Sections 5.2, 11.4 (ACD-1.5 draft Sections 2.5, 5.1, 5.2, 5.4, 5.5, 5.6, 6.1, 6.4, 6.5, 9.1)）

収録箇所は、同意が撤回されたときにその根拠に依存する処理を止めることと、管理者が後から別の根拠へ単に付け替えることを区別する。ACD の計算利用許諾を個人データ処理の根拠として扱わないよう、該当する処理とその根拠を別に示せる。 [保存した該当箇所](../../../../LICENSES/rounds/2026-12-01-eu-edpb-guidelines-05-2020-consent-withdrawal-snapshot.txt#L19-L24)・[ACD-1.4 §11.4](../../../../LICENSES/ACD-1.4.txt#L519)

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

---
file: LICENSES/rounds/2026-11-30-us-17-usc-205-e-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-us-17-usc-205-e-snapshot.txt

## What

17 U.S.C. (United States Code, Title 17) の §205(e) を 2026-11-30 に WebFetch で取得した結果（portfolio-72）。バイト単位の写しではない。

## Why

Dedicator が献呈の後に著作権を譲渡したとき、§4.1 の非独占の許諾がその譲渡に優先するかの米国の法源（QUESTIONS-FOR-COUNSEL 問 1 (j)・別の AI の PR 5018 の主張を当てるため）。（当てる条: ACD-1.4 Sections 2.2, 2.8, 4.1 (ACD-1.5 draft Sections 2.2, 2.3, 2.4, 7.1, 7.2)）

保存した §205(e) には、権利者または権限のある代理人の署名書面に加え、①移転の実行前の取得、または②移転の記録前に善意かつ移転を知らずに取得、という分岐がある。ACD の通知が付いたコピーをいつ受け取ったか、誰が何に署名したかを別々に確かめると、署名だけで優先関係を断定せずに済む。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-30-us-17-usc-205-e-snapshot.txt#L13-L18)・[ACD-1.4 §4.1](../../../../LICENSES/ACD-1.4.txt#L222)

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

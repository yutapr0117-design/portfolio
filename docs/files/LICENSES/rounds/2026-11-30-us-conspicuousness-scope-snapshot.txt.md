---
file: LICENSES/rounds/2026-11-30-us-conspicuousness-scope-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-us-conspicuousness-scope-snapshot.txt

## What

Washington Revised Code RCW 62A.1-201 の 62A.1-201(b)(10) を 2026-11-30 に 公式ページを web search の open で取得した結果（legal-review）。バイト単位の写しではない。

## Why

免責が大文字であることから法的顕著性の充足を断定していた審査資料を、事情全体の評価と未確認の適用法へ戻す根拠。（当てる条: ACD-1.4 Sections 13.1, 13.2, 14.1, 14.2 (ACD-1.5 draft Sections 8.1, 8.2)）

## How

公式ページの open 応答から短い原文片を置き、注記の言い換えと分けた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

---
file: LICENSES/rounds/2026-12-29-jp-minpo-4-5-121-124-126-minors-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-29-jp-minpo-4-5-121-124-126-minors-e-gov-api-v2-snapshot.txt

## What

民法（明治二十九年法律第八十九号） の 第四条, 第五条, 第百二十一条, 第百二十四条, 第百二十六条 を 2026-12-29 16:27:00 UTC に WebFetch で取得した結果（claude-duet）。この写しは 2026-12-29 に保存した。バイト単位の写しではない。

## Why

未成年の作者・寄与者が出す版 ACD-1.4 の献呈を取り消せるか（issue）の答えが当てる日本の法源。独 BGB 107・108・111 条の写しは在ったが、日本の条の写しが rounds/ に無かった。（当てる条: ACD-1.4 Sections 1.4, 2.2, 2.5, 2.6）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

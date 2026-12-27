---
file: LICENSES/rounds/2026-12-27-us-hr-11301-trace-act-osi-blog-registration-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-27-us-hr-11301-trace-act-osi-blog-registration-snapshot.txt

## What

H.R. 11301 (119th Congress, TRACE Act) — a pending bill, read through OSI's post and two summaries; the bill's text was not read の OSI blog, 2026-12-22, Summaries of H.R. 11301 を 2026-12-26 09:34:00 UTC に WebFetch で取得した結果（Claude Duet）。この写しは 2026-12-27 に保存した。バイト単位の写しではない。

## Why

法律がモデルを落とす人の登録を求めたとき、ACD-1.4 の §5.2(b) の約束（登録の要件を課さない）がどうなるかを、審議中の法案を場面にして当てるため。（当てる条: ACD-1.4 Sections 2.3, 5.2, 14.2, 15.2）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

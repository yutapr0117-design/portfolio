---
file: LICENSES/rounds/2026-12-10-jp-minpo-526-110-112-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-10
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-10-jp-minpo-526-110-112-e-gov-api-v2-snapshot.txt

## What

民法（明治二十九年法律第八十九号） の 第五百二十六条, 第百十条, 第百十二条 を 2026-12-10 06:54:11 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-10 に保存した。バイト単位の写しではない。

## Why

5 回目の法域の読みの席 3 が記憶から引いた民法 526 条（申込者の死亡と申込みの効力・LH-17 の準拠法の行）と 110 条・112 条（表見代理・10.4 の authority）を、e-Gov の法令 API 第 2 版で確かめる。526 条は時点指定で今の文が 2020-04-01 から在ることも確かめた（統合の指摘で作り直した）。（当てる条: ACD-1.6 draft Sections 1.3, 9.3, 10.4）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

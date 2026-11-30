---
file: LICENSES/rounds/2026-11-30-jp-integrity-exceptions-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-jp-integrity-exceptions-snapshot.txt

## What

著作権法（昭和四十五年法律第四十八号） の 第二十条第二項 を 2026-11-30 に 公式 e-Gov API v2 の JSON 応答を直接取得・解析した結果（legal-review）。バイト単位の写しではない。

## Why

B8 の日本のプログラム改変の例外を3号だけとした説明に4号を復元し、機能追加・削除を一律に例外の外とする推論を修正する。（当てる条: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)）

## How

ローカルの Python で、現行施行版の MainProvision 内の Article Num=20、Paragraph Num=2 の柱書き・Item 3・Item 4 の Sentence 文字列を抽出し、`add_law_snapshot.py` で snapshot・mirror・在庫を登録した。ヘッダに取得日 (UTC)・URL・版の ID・原応答と本文それぞれの sha256 を書いてある。

## Constraints

API 応答の JSON を解析した抜粋で、原応答のバイト単位の写しではない。省いた項・号は注記に示す。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

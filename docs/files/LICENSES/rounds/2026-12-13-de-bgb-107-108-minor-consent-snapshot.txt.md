---
file: LICENSES/rounds/2026-12-13-de-bgb-107-108-minor-consent-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-13
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-13-de-bgb-107-108-minor-consent-snapshot.txt

## What

Bürgerliches Gesetzbuch (BGB), gesetze-im-internet.de の § 107, § 108 を 2026-12-13 02:53:59 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-13 に保存した。バイト単位の写しではない。

## Why

外の PR の 4 回目の残り 110 本の振り分け（統合の読む係）が台帳の行の候補とし、統合が先に取ってよいと名指した条: BGB 107 条・108 条（未成年者の意思表示と法定代理人の同意・PR 8700 の LOW の候補）。（当てる条: ACD-1.6 draft Sections 1.3, 10.4）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

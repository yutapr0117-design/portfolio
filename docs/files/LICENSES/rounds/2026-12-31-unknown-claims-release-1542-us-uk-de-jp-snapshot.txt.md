---
file: LICENSES/rounds/2026-12-31-unknown-claims-release-1542-us-uk-de-jp-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-31-unknown-claims-release-1542-us-uk-de-jp-snapshot.txt

## What

Release of unknown claims: California Civil Code §1542 and court decisions from California, England, Germany and Japan の California Civil Code §1542, Casey v. Proctor, Winet v. Price, BCCI v Ali, Bundesgerichtshof, 昭和43年3月15日 を 2026-12-31 02:26:00 UTC に WebFetch で取得した結果（Claude Duet）。この写しは 2026-12-31 に保存した。バイト単位の写しではない。

## Why

ACD-1.4 §5.1 は「知られているか否かを問わない」請求まで主張しないと約束する。知らなかった請求の放棄を狭く読む 4 つの国の法に当てるため。（当てる条: ACD-1.4 Sections 2.5, 4.1, 5.1, 8.6, 12.2, 15.1）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

---
file: LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt

## What

Directive 2001/84/EC of the European Parliament and of the Council of 27 September 2001 on the resale right for the benefit of the author of an original work of art (as adopted; legislation.gov.uk PDF) の Article 1 を 2026-11-30 に pdf_text.py (repo) で PDF から手元で抽出した結果（portfolio-72）。バイト単位の写しではない。

## Why

jurisdictions §6a のフランスの追及権の段で、L122-8 の inaliénable が報酬の事前の放棄も封じるかを、L122-8 が実装する EU 指令の 1 条 1 項の語で確かめるために取った。（当てる条: ACD-1.4 Sections 3.2 (ACD-1.5 draft Sections 2.1)）

資料の第1項は原作品の再販売について著作者の権利と事前放棄を扱い、第4項は売主等の支払責任を扱う。権利者が事前に放棄できるかと、取引に関与した誰が報酬を支払うかは別の問いである。第2項・第3項はこの抜粋には収録されていない。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt#L13-L16)・[ACD-1.4 §3.2](../../../../LICENSES/ACD-1.4.txt#L210)

## How

PDF のテキスト層を pdf_text.py (repo) で手元で取り出し、改行・柱・頁番号を整理した。モデルを通していない。写しの登録は `add_law_snapshot.py`。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

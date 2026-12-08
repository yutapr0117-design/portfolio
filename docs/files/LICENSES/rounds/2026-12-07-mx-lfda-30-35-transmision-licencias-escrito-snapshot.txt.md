---
file: LICENSES/rounds/2026-12-07-mx-lfda-30-35-transmision-licencias-escrito-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-07
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-07-mx-lfda-30-35-transmision-licencias-escrito-snapshot.txt

## What

Ley Federal del Derecho de Autor (México), texto vigente de la Cámara de Diputados, Última Reforma DOF 14-05-2026 の Artículo 30, Artículo 31, Artículo 32, Artículo 33, Artículo 34, Artículo 35 を 2026-12-07 13:49:42 UTC に PDF を pdf_text.py --per-font (repo) で手元抽出した結果（bc76ee）。この写しは 2026-12-07 に保存した。バイト単位の写しではない。

## Why

PR 8220 で束ねた Muse のメキシコの段（30 条 3 段・32 条・34 条）を、下院の頁が ECONNREFUSED で照らせなかったので、WIPO Lex の写し（下院の統合本文の PDF）で照らした —— 一致。30 条 3 段は利用の許諾を書面でなければ当然に無効とし、30 条 2 段・31 条・33 条は財産権の移転を有償・期限つき（報酬の権利は放棄できず、定めが無ければ 5 年）とする。台帳にメキシコの行は無い（ドシエへ）。（当てる条: ACD-1.6 draft Sections 2.1, 2.2, 10.4）

## How

PDF のテキスト層を pdf_text.py --per-font (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

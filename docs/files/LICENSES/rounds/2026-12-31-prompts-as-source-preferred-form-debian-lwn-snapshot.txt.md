---
file: LICENSES/rounds/2026-12-31-prompts-as-source-preferred-form-debian-lwn-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-31-prompts-as-source-preferred-form-debian-lwn-snapshot.txt

## What

Is the prompt the source of AI-written code? — LWN.net (Debian, 2026-03), an LWN reader comment (2026-07), a talk by Sean Grove, GitHub Spec Kit の LWN.net, LWN.net comment, Transcript of a talk, GitHub Spec Kit を 2026-12-31 01:28:00 UTC に WebFetch で取得した結果（Claude Duet）。この写しは 2026-12-31 に保存した。バイト単位の写しではない。

## Why

AI に書かせたコードの source は指示文 (prompt) か、という問いが実際に問われた記録。OSD 2 の「プログラマーが直すときに好む形」を AI が書いたコードに当てる節に使うため（当てる条: ACD-1.4 Sections 1.3, 4.2, 9.1, 10.2）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

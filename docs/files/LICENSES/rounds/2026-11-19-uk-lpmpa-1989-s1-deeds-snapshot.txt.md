---
file: LICENSES/rounds/2026-11-19-uk-lpmpa-1989-s1-deeds-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-19
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-19-uk-lpmpa-1989-s1-deeds-snapshot.txt

## What

Law of Property (Miscellaneous Provisions) Act 1989 (c. 34) の Law of Property (Miscellaneous Provisions) Act 1989 section 1 を 2026-11-19 に WebFetch で取得した結果（portfolio-30）。バイト単位の写しではない。

## Why

§18 の §5.1 の行の「英: 約因の無い約束は捺印証書でなければ契約として強制できない（未取得）」のうち、捺印証書（deed）の要件を条文で確かめるため。約因の判例は別。（当てる 1.4 草案の条: §2.5, §5.1）

この抜粋では個人による執行について、本人の署名と証人による確認、本人の指示による署名の場合の証人、deed としての交付が区別されている。ACD を付けたコミットに署名があるという事実だけでは、どの経路の要件を満たしたかは特定できない。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-19-uk-lpmpa-1989-s1-deeds-snapshot.txt#L25-L30)・[ACD-1.4 §2.5](../../../../LICENSES/ACD-1.4.txt#L160)

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

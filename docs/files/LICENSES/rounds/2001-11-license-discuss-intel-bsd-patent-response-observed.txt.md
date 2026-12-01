---
file: LICENSES/rounds/2001-11-license-discuss-intel-bsd-patent-response-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-09-25
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.against.md #236
---

# LICENSES/rounds/2001-11-license-discuss-intel-bsd-patent-response-observed.txt

## What

**Response to comments on Intel's proposed BSD+Patent license**（`license-discuss`・2001-11）の観測保存（単一）。
**我々宛ではなく、ACD-1.0 についてでもない。**

## Why

上記への提出者 Intel の応答。**「BSD より多くの権利を与えるライセンスが open でないとは論理的でない」**という主張と、その反論。

## How

変更前のコードを単独で動かす場合と、投稿したパッチが組み合わさって初めて侵害する場合を分ける。草案では請求項を誰が支配するかを§1.7、どの組合せに許諾が届くかを§2.3、約束の対象を§2.5(b)で確認する。特許に言及する語数では比較できない。

[ACD-1.5 草案 §1.7](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L94-L98) ／ [ACD-1.5 草案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L152-L170) ／ [ACD-1.5 草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/273994e058e5ae9bd55ae204e2d72de6838e69c6/LICENSES/ACD-1.5-DRAFT.txt#L178-L196) ／ [Apache License 2.0 本文](https://www.apache.org/licenses/LICENSE-2.0)

`https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/` から
**ブラウザ相当の UA** で取得し、**折り返しを畳んだ `Subject:` で厳密に抽出**した
（本文中の語で拾うと別スレッドが混入する —— #235 で実際に踏んだ）。

## Constraints

- **本文は無改変。** byte を変えない（`rounds/` の規約）。
- 分割がある場合は Check 365（1,000 行）のためで、**メッセージ境界**で切ってある。
- **ここに分析を書かない**（規約 2）。読みは `against.md` #236 へ。

## Change impact

この file が動くのは、**取得し直して差分が出たとき**だけ。そのときは書き換えず別 file に置く。

## Audience-specific notes

- **監査人**: 本 file は **387 行**。スレッド全体は複数部に分かれることがある。
- **第三者**: **他人の議論の観測**であって、ACD-1.0 への応答ではない。

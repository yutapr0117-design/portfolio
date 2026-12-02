---
file: LICENSES/rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-16
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt

## What

フランス知的財産法典（CPI）L121-1 条・L121-7 条の条文を、2026-11-16 に Légifrance から WebFetch で取得した結果。バイト単位の写しではなく、道具が返した逐語の片の並び。

## Why

1.4 草案の §12.2（譲渡できない人格権の不行使の約束と同意）と §12.4（死後に権利を行使する者）を、フランスの条文に当てるため。

L121-7 の抜粋は対象を logiciel とし、特定の権利の譲受人による変更が著作者の名誉・評判を害さないこと、著作者に有利な別の合意があり得ることを明記する。モデルや説明文を含む配布物で §12.2 を評価する際、この例をすべての作品と受領者へ広げない。 [保存資料の該当箇所](../../../../LICENSES/rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt#L23-L27)・[ACD-1.4 §12.2](../../../../LICENSES/ACD-1.4.txt#L538)。

## How

氏名表示や同一性をめぐるフランス法上の一般則 L121-1 と、ソフトウェアに関する L121-7 を引き分ける。プログラムと同梱の説明書に、ソフトウェアの特則を一括して適用できるかを点検する。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt#L16-L27)。草案で対照する箇所は [1.5草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L176-L194) ／ [1.5草案 §2.6](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L196-L200)。

WebFetch で取得し、先頭に取得の方法と限界を書いた。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。条文であって ACD への判断ではない。約束と同意がどこまで効くかは問い 3 の領分。

## Change impact

`ACD-1.0.jurisdictions.md` のフランスの節と `ACD-1.4-THIRD-CLARITY-TRIAL.md` §18.4 の §12.2・§12.4 の行がこの写しを引く。直すときは写しを取り直して比べる。

## Audience-specific notes

- **監査人**: 出典で取り直して比べられる。

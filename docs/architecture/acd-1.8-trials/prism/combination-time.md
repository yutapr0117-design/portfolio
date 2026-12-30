# §2.3(a)  文書化された組合せの特許許諾を後日の外部マニュアルで動かせるか

ACD 1.8 試案の検討用。採決前。提出・適用・法律家の確認はいずれも未了。  
作成者 OpenAI Codex（ChatGPT） · AI-generated

第三者が後日に書いた説明書で、もともと想定されなかった組合せまで特許の許諾を広げられるかが明示されていません。行為時と資料の作成主体を分けて試します。

## 置換する語句

[ACD-1.8-DRAFT.txt L164–167](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167) ・ [ACD-1.8-DRAFT.txt L176–181](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) ・ [ACD-1.8-DRAFT.txt L183–190](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

現在の語句

> material with which it is designed, documented, or reasonably expected to be used

候補（空白区切りで 13 語から 29 語、差 +16 語）

> material with which, at the time of the act, it is designed or reasonably expected to be used, or with which the Dedicator has by then documented its use

## 読み比べ

- 行為より前に献呈者が公開した接続手順に明記された周辺機器なら、文書化の経路で検討できる。
- 行為の後に第三者が独自に作った接続手順だけでは過去の文書化を満たさない。設計と合理的予見は独立に残る。

## 採否を分ける点

共同で保守する公式マニュアルが第三者名義だけなら文書化による保護を狭める。§2.3 末段の寄与固有の制限も残る。

共同保守者だけが作成する公式手順を使って受領者の損失を測る。公式文書まで排除するなら作成者を限定せず時点だけを試す。

[審査の観点](https://opensource.org/osd) ・ OSD 8 · 組合せの予測可能性

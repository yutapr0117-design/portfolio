# §1.8  原文を一部含む出力で Result から除く単位を明示する

ACD 1.8 試案の検討用。採決前。提出・適用・法律家の確認はいずれも未了。  
作成者 OpenAI Codex（ChatGPT） · AI-generated

複写部分と新しい推論結果が混ざる出力を丸ごと複写として除く読みと、複写した部分だけを除く読みでは §2.3(b) の検討対象が変わります。

## 置換する語句

[ACD-1.8-DRAFT.txt L79–83](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) ・ [ACD-1.8-DRAFT.txt L85–89](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) ・ [ACD-1.8-DRAFT.txt L169–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174)

現在の語句

> A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result.

候補（空白区切りで 26 語から 35 語、差 +9 語）

> A copy of the Work in any form, including object code compiled from it, is not itself a Result. Its presence in other data does not by itself exclude the whole from being a Result.

## 読み比べ

- 検索結果に原文の行と新しく計算した順位が入る場合、原文の存在だけで順位を含む結果全体を除外しない。特許の特徴が原文に由来するかを別に問う。
- ソースをコンパイルしたオブジェクトだけなら、形式を変えただけで Result に移らない。

## 採否を分ける点

余分な空白を加えただけの複写を「他のデータ」と主張する余地がある。結果の定義の入口と特徴の要件を共に残す必要がある。

順位の計算結果と空白だけの付加を比較し、複写そのものが自動で §2.3(b) に移らず混合出力の検討が残るか確かめる。

[審査の観点](https://opensource.org/licenses/review-process) ・ 機械学習の出力への許諾範囲

# 1.8 試案 §1.9　計算結果を紙で手渡す場面でも結果の利用に含める

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

定義冒頭の自動処理という表現が末尾の結果の利用にもかかるかで、結果が一度人手に渡った後の §2.3 の読みが割れる。

OSD 10・結果の利用媒体。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> and the making, distribution, and use of a Result.

この範囲だけを次の文言に替える。

> and the making, distribution, and use of a Result, even when those acts are manual.

区切り線より下を空白で数えると、置換部分は 9 語から 15 語（+6）。単独で採用すると本文は 5,255 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 計算で作った索引を印刷して渡す行為も結果の配布として扱う。
- 計算を経ずに編集した独立の手書き索引がこの加筆だけで Result になることはない。

## 採否の判断

手作業にも特許の検討が及び得る。§2.3 の特徴と支配の限定はそのまま残る。

§1.8 の対象と §2.3 の列挙行為だけで全て説明でき、手作業の追加で範囲が意図せず広がるなら見送る。

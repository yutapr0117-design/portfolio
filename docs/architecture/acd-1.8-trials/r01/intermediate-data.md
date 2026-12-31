# ACD 1.8 試案　§1.8 処理途中に破棄する中間データも結果の定義に入れる

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L109-L115) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

逐次処理で最後の出力を残さず中間表現だけを次の工程に渡すと、Result が完成品に限られるとの読みが §2.3(b) の範囲を左右します。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -78,8 +78,8 @@

   1.8  "Result" means any model, parameter set, weight, embedding, output, or
-       other data, in each case resulting, directly or indirectly, from
-       automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+       other data, including intermediate data, in each case resulting
+       directly or indirectly from automated processing of the Work. A copy
+       of the Work in any form, including object code compiled from it and a
+       copy contained in a Result, is not itself a Result.

   1.9  "Computational Use" means any automated processing of the Work, including
```

## 採否を分ける例

モデルの中間活性値を別の解析器に渡して直ちに消去する場合と保存する場合を比較する。どちらも由来を満たせば対象候補とし、単なる入力の複製には後文の除外を残す。

## 残る負担・限界

一時的な値を含めると特許保有者が調べる工程が増える。§2.3(b) の特徴の由来はなお必要で、処理した事実だけでは足りない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

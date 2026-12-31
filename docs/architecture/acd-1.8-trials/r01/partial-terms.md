# ACD 1.8 試案　§1.11 投稿先の一部ファイルだけの別条件と投稿全体の置換を分ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L106-L112) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L121-L128) · [新規基準5](https://opensource.org/licenses/review-process)

## 争点

wholly が投稿先の一般規約、投稿一件、個別ファイルのどれに掛かるかで、同梱パッチの扱いが逆になります。§10.2 の狭い通知との分担を明示します。

## 英文案（本文 +2 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -106,9 +106,9 @@
        excluded if it is marked, when sent, in the material or a record
        published with it, as being for discussion only, or is submitted to a
-       repository or forum that puts such submissions wholly under other terms
-       instead. A Section 5.4(d) term alone does not do so. Material that a
-       person marks, when submitted, in the material or a record published with
-       it, as not being a Contribution is excluded as to that person and anyone
-       with whose authority that person marks it.
+       repository or forum that substitutes other terms for this Dedication
+       for the whole submission. A Section 5.4(d) term alone does not do so.
+       Material that a person marks, when submitted, in the material or a
+       record published with it, as not being a Contribution is excluded as
+       to that person and anyone with whose authority that person marks it.

   1.12 The singular includes the plural and the reverse; "person" includes an
```

## 採否を分ける例

一つの投稿に修正と画像があり、画像だけが投稿者の別条件なら §10.2 で切り出す。投稿先がその投稿全体に別条件を代置する場合は §1.11 で除く。

## 残る負担・限界

一件の単位を大きくすると、分割送信時と違う結果になり得る。混在投稿で §10.2 の通知がない場合の危険を残すため、その事例を採否の反例にする。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

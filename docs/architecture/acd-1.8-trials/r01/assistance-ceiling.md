# ACD 1.8 試案　§2.5(b) 旧契約の援助義務が縮小された分まで例外が残る読みを閉じる

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L216-L221) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L435-L443) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

契約の締結時と献呈時だけを見ると、その後の免除で消えた協力まで引き続き例外に入るおそれがあります。現時点の義務と当時の上限を重ねます。

## 英文案（本文 -5 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -214,10 +214,10 @@
             Section 2.3 states, in respect of any such act, or against anyone
             who obtains, directly or indirectly, anything made by an act that
-            Section 2.3 describes, in respect of that thing. Paragraph (b) does
-            not prevent the Dedicator from assisting the owner of a claim of a
-            patent that the Dedicator is entitled to enforce but does not own,
-            to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+            Section 2.3 describes, in respect of that thing. For a claim the
+            Dedicator may enforce but does not own, paragraph (b) allows
+            assistance to its owner in asserting or exercising it only as a
+            pre-existing contract requires. The Dedicator must have made that
+            contract before applying this Dedication. The assistance must be
+            required both then and when given;

        (c)  any Moral Rights in the Work; or
```

## 採否を分ける例

献呈時には資料提供と証言の双方が必須で、現在は資料提供だけが必須なら資料だけを例外にする。後から加えた費用負担には広げない。

## 残る負担・限界

過去と現在の双方を確認する費用が生じる。更新時に独立した新契約へ切り替えた場合、同一契約の要件を満たせず保有者側に負担が残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

# ACD 1.8 試案　§2.5(d) 同じ請求者が譲り受けた請求と自ら持つ請求の範囲を分ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L225-L231) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L296-L304) · [新規基準2](https://opensource.org/licenses/review-process)

## 争点

受託者が献呈者由来の請求権と自前の権利を合わせて行使できる場合、through が相手の地位全体に掛かる読みでは §6.1 の第三者留保が曖昧になります。

## 英文案（本文 +5 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -223,11 +223,12 @@
        (c)  any Moral Rights in the Work; or

-       (d)  any other claim, known or unknown, treating a use of the Work or of
-            any Result, which this Dedication permits or purports to permit, as
-            wrongful, or as without legal basis, by reason of its being such a
-            use or of what the Work contains, including claims under a right of
-            privacy, publicity, or personality. Paragraph (d) reaches only a
-            claim that the Dedicator holds or controls, or that another person
-            holds through the Dedicator.
+       (d)  any other claim, known or unknown, treating a use of the Work or
+            of any Result, which this Dedication permits or purports to
+            permit, as wrongful, or as without legal basis, by reason of its
+            being such a use or of what the Work contains, including claims
+            under a right of privacy, publicity, or personality. Paragraph
+            (d) reaches only claims the Dedicator holds or controls and, to
+            the extent derived from the Dedicator, claims held through the
+            Dedicator by others.

   2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
```

## 採否を分ける例

同じ写真について、受託者が献呈者から得た請求と、自ら被写体として有する独立の請求を並べる。前者だけを由来の要件で判定し、後者は §6.1 に戻す。

## 残る負担・限界

請求の由来を分離できない場合の立証負担は定まらない。献呈者自身が別途支配する請求には前半の規則を残す。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

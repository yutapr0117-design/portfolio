# ACD 1.8 試案　§10.4 代理投稿者の署名から委任権限そのものを推定しない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L569-L580) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) · [新規基準1・6](https://opensource.org/licenses/review-process)

## 争点

§10.4 は複数人の権限による投稿と、実際に送信した人の署名を続けて扱います。署名したという事実だけで共同作者全員の代理権まで示したように見える点を切り分けます。

## 英文案（本文 +10 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -569,14 +569,16 @@
        Contribution or a record published with it, that that person does not
        apply this Dedication to it. For Section 10.4, a statement withholding
-       any part of what this Dedication gives withholds all of it for the person
-       on whose behalf it is made, and does not affect another person's
-       application of this Dedication. The submitter adopts the submission and
-       the notice of the place to which it is submitted as the submitter's
-       signature, to the fullest extent the law permits. A Contribution
-       submitted under an obligation of confidence is, for Section 10.2,
-       submitted when the material it was submitted for inclusion in is first
-       made available by anyone, with it included, as that Section states; the
-       Dedication so applied reaches every right the person held when it was
-       submitted, and Sections 7.2 and 7.5 then apply as from its submission. A
+       any part of what this Dedication gives withholds all of it for the
+       person on whose behalf it is made, and does not affect another
+       person's application of this Dedication. To the fullest extent the law
+       permits, the submitter adopts the submission and the notice of the
+       place to which it is submitted as the submitter's signature. That
+       signature alone establishes no authority to sign for another. A
+       Contribution submitted under an obligation of confidence is, for
+       Section 10.2, submitted when the material it was submitted for
+       inclusion in is first made available by anyone, with it included, as
+       that Section states; the Dedication so applied reaches every right the
+       person held when it was submitted, and Sections 7.2 and 7.5 then apply
+       as from its submission. A
        Dedicator who includes with the Work, or causes to be included with it,
        material as to which a person stated otherwise, or that Section 1.11
```

## 採否を分ける例

二人の共同作者の片方が投稿し、もう一人から委任を受けた場合と受けていない場合を比べる。同じ署名でも本人の権限を別に確認し、書面委任を一律には要求しない。

## 残る負担・限界

署名だけを信頼した受入側には権限確認の負担が残る。代理権を証明する方法を特定せず、実際に委任された範囲の献呈は妨げない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

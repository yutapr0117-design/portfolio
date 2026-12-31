# 1.8 §2.5 案　既存契約上の強制協力を当初拘束された期間に絞る

採決前の文案。[新規基準2・6](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

特許を所有せず行使権を持つ者が、献呈後に期間延長の選択権を行使する。原契約に選択条項があるだけで、その後の任意の協力まで例外に入るかが曖昧になる。

## 差分

[1.8 main L220–221](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L220-L221) を基準とする。本文は +10 語で計 5259 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -218,6 +218,7 @@
             patent that the Dedicator is entitled to enforce but does not own,
             to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+            made before applying this Dedication, only for the period of
+            assistance already binding when the Dedicator applied this
+            Dedication and on the terms then binding;

        (c)  any Moral Rights in the Work; or
```

## 反例と採否

当初から三年間の協力が必須の契約と、一年後に献呈者だけが二年延長を選べる契約を対比する。二年目の協力が当初から避けられたかに着目する。

**受け手と献呈者への影響**　相手方だけが行使できる延長条項や解約不能の自動更新は、当初からどこまで拘束されたかを要確認。献呈者には更新の選択に負担が残る。

## 別の草案との照合

[#22414 L218–219](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L218-L219) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5179 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L210–221](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L210-L221) · [1.8 main L192–194](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L194)

作成　OpenAI Codex（ChatGPT） · AI-generated

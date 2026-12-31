# 1.8 §2.5 案　献呈者の取立代理と管理団体自身の請求を区別する

採決前の文案。[OSD 1](https://opensource.org/osd) · [新規基準2](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

徴収先が同じ受け手であっても、献呈者が単に回収業務だけ外注すれば directly に当たらないとの主張が残る。先に権利を譲り受けた団体の独立の請求とは分けたい。

## 差分

[1.8 main L203](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L203) を基準とする。本文は +6 語で計 5255 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -201,5 +201,6 @@
             agreed or as later changed without the Dedicator's agreement. The
             Dedicator nevertheless waives, so far as it can, any right to
-            collect royalties directly from You for the use of the Work. The
+            collect royalties from You directly or through its own collection
+            agent for the use of the Work. The
             Dedicator will identify, in a form that accompanies the Work, the
             organisation, the material, and the rights it so assigned or
```

## 反例と採否

献呈者本人に帰属する同じ債権を本人名義と本人の取立代理で請求する二例に同じ結論を出す。団体に移転済みの独立の債権は本人の徴収権放棄だけで消さない。

**受け手と献呈者への影響**　受け手の抗弁の根拠を補う。管理団体に対抗する義務を献呈者に新設せず、誰のための回収かが争われる場合は残る。

## 別の草案との照合

[#22414 L201](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L201) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5175 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L196–208](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L196-L208) · [1.8 main L378–380](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L380)

作成　OpenAI Codex（ChatGPT） · AI-generated

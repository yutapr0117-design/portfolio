# §2.5(a)　集中管理の開示を権利と素材の対応表にする

[§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L202-L208) · [§§4.1–4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L280)　|　[OSD 1・新規基準 6](https://opensource.org/osd)

団体名、素材名、権利名を別々に列挙しただけでは、利用者はどの行為で第三者徴収の可能性があるかを判断できません。既存の開示論点を本文に反映する案です。

## 採否を分ける例

Xの複製権とYの送信権だけを同じ団体に委ねた場合、Xの送信権まで委託したと読ませない。共通の範囲は一括記載できること。

**代償と留保**　献呈者が過去の委託契約を突き合わせる費用が増えます。受け手に表の保存や転送を求めず、管理団体を拘束する保証もしません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,253 語（+4、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/15-rights-mapping.md
```

ACD-INK18-15 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -201,11 +201,11 @@
             agreed or as later changed without the Dedicator's agreement. The
             Dedicator nevertheless waives, so far as it can, any right to
             collect royalties directly from You for the use of the Work. The
-            Dedicator will identify, in a form that accompanies the Work, the
-            organisation, the material, and the rights it so assigned or
-            entrusted, when it applies this Dedication to, or includes in the
-            Work, that material, so that a person or an automated system can
-            determine them;
+            Dedicator will identify, in a form that accompanies the Work, for
+            each organisation, which rights in which material it so assigned or
+            entrusted to that organisation, when it applies this Dedication to,
+            or includes in the Work, that material, so that a person or an
+            automated system can determine them;
 
        (b)  any Patent Claim that an act Section 2.3 describes would infringe as
             paragraph (a) or (b) of Section 2.3 states, whether or not the
```

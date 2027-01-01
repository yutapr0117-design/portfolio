# §2.5(b)　契約上必要な援助と任意の上乗せの境界

[§2.5(b)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L216-L221) · [§8.2(c)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L477-L483)　|　[新規基準 2・3](https://opensource.org/licenses/review-process)

事前契約に協力義務が少しでもあれば、任意の追加支援も一括して例外に入るとの主張を抑えます。

## 採否を分ける例

文書一通の提出義務がある例で、義務の履行と任意の訴訟費用負担を区別する。適用後の契約拡張で例外が広がらないこと。

**代償と留保**　包括的協力義務の中身はなお契約解釈に依存します。原契約の開示や秘密保持の解除を受け手に約束しません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,247 語（-2、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/16-assistance-floor.md
```

ACD-INK18-16 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -216,9 +216,9 @@
             Section 2.3 describes, in respect of that thing. Paragraph (b) does
             not prevent the Dedicator from assisting the owner of a claim of a
             patent that the Dedicator is entitled to enforce but does not own,
-            to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+            to assert or exercise it, only to the extent required by a
+            pre-existing contract of the Dedicator as it stood when this
+            Dedication was applied;
 
        (c)  any Moral Rights in the Work; or
 
```

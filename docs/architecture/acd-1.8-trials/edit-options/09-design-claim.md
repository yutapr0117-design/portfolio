# §1.12　複数意匠を含む登録で請求の判定単位を示す

[§1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L116-L119) · [§2.3(a)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L167)　|　[新規基準 3・5](https://opensource.org/licenses/review-process)

登録単位で一括して §2.3 を判定すると、同一登録に収めた別の意匠まで一つの特徴で許諾対象とされる読みが生じます。

## 採否を分ける例

同一登録が二種類のアイコンを保護するという仮定で、一方だけを作品に組み込む。他方についても独自の侵害・関連性の判断が残ること。

**代償と留保**　登録上不可分の一意匠を分割できるとは言えません。分離の法的可否を要確認。共有持分の範囲も広げません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,254 語（+5、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/09-design-claim.md
```

ACD-INK18-09 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -113,10 +113,11 @@
 
   1.12 The singular includes the plural and the reverse; "person" includes an
        entity, and so do "anyone", "everyone", "someone", and "whoever";
-       "patent" includes a utility model and a registered design, and the design
-       that a registered design protects is its claim; "include", "including",
-       and "in particular" are non-exhaustive. Laws include their amended and
-       replacement versions. In this Dedication, use of the Work or of a Result
+       "patent" includes a utility model and a registered design, and each
+       design protected by a registration counts as a separate claim of that
+       registered design; "include", "including", and "in particular" are
+       non-exhaustive. Laws include their amended and replacement versions. In
+       this Dedication, use of the Work or of a Result
        includes every act that Section 2.2 or 2.3 names. A time stated by
        reference to applying this Dedication is, as to any material, the time
        the Dedicator applied it to that material.
```

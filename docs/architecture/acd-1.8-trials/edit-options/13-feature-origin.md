# §2.3(b)　複数の学習元が同じ特徴を教える場合の因果関係

[§2.3(b)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83)　|　[新規基準 3・7](https://opensource.org/licenses/review-process)

複数の教材に同じ手法が含まれると、唯一の起源を証明しなければ保護がないという読みと、単に取り込めば保護されるという読みが競合します。

## 採否を分ける例

二教材から同じ手順を抽出した例と、教材を読み込んだが手順を別途設計した例を分ける。抽出の他に teaches 又は embodies が独立に成立しないかも調べること。

**代償と留保**　証拠の提出義務は新設しません。複数の教材で寄与をどう示すかは依然として未解決です。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,254 語（+5、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/13-feature-origin.md
```

ACD-INK18-13 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -166,12 +166,13 @@
             material with which it is designed, documented, or reasonably
             expected to be used; or
 
-       (b)  as to Computational Use or a Result, where the infringing feature is
-            one that the Work teaches or embodies, that is extracted from its
-            content, or that is learned from its content by processing it alone
-            or with other material, however much or little of the Work was used.
-            A feature is not learned or extracted from the Work merely because
-            the Work was processed, or was the starting point for what was made.
+       (b)  as to Computational Use or a Result, where the infringing feature
+            is one that the Work teaches or embodies, that is extracted from
+            its content, or that is learned from its content by processing it
+            alone or with other material, however much or little of the Work
+            was used. The Work need not be the sole source of the feature.
+            Neither processing the Work nor using it as a starting point
+            suffices by itself to establish learning or extraction.
 
        Where the Dedicator applies this Dedication to a Contribution only as
        Section 10.4 states, the only material in paragraph (a) with which
```

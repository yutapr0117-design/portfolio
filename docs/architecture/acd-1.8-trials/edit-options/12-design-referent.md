# §2.3(a)　想定する組合せの設計対象を特定する

[§2.3(a)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167) · [§2.3 末段](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181)　|　[OSD 8・9](https://opensource.org/osd)

it が Work 全体か、原因となった部分かで、巨大な製品に一部を組み込んだときの組合せ特許の範囲が変わります。

## 採否を分ける例

アプリ全体は印刷対応だが、抽出した辞書モジュールは印刷機を想定しない。辞書と印刷機の組合せは、アプリの仕様だけでは含めない読みを比較すること。

**代償と留保**　製品全体の文書しかない受け手は広い許しを失い得ます。部品単位の判断で切り出し前後の権利が変わるなら見送ります。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,251 語（+2、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/12-design-referent.md
```

ACD-INK18-12 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -163,8 +163,8 @@
 
        (a)  as to the Work or anything derived from it, where the infringement
             is caused by subject matter in the Work, alone or combined with
-            material with which it is designed, documented, or reasonably
-            expected to be used; or
+            material with which that subject matter is designed, documented, or
+            reasonably expected to be used; or
 
        (b)  as to Computational Use or a Result, where the infringing feature is
             one that the Work teaches or embodies, that is extracted from its
```

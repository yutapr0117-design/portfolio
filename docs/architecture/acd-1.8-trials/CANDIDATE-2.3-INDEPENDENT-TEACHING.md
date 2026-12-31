# 1.8 §2.3 案　教示された特徴と実際に学習した特徴の違いを明示する

採決前の文案。[新規基準3・7](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§2.3(b) 末尾は単なる処理から learned と extracted を導くことを禁じる。これを teaches にも及ぼすと、文書に具体的な実装がある場合にも学習経路の立証が必要に見える。

## 差分

[1.8 main L170](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L170) を基準とする。本文は +4 語で計 5253 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -168,5 +168,6 @@

        (b)  as to Computational Use or a Result, where the infringing feature is
-            one that the Work teaches or embodies, that is extracted from its
+            one that the Work teaches or embodies even if independently
+            implemented, that is extracted from its
             content, or that is learned from its content by processing it alone
             or with other material, however much or little of the Work was used.
```

## 反例と採否

Work を処理して生じた Result に、別の教科書から実装した同一の特徴がある。Work がその特徴を具体的に教える場合と、データに無関係な文章しかない場合とを対照する。

**受け手と献呈者への影響**　献呈者には独自実装への許諾が広い読みで固定される。Result なら何でも許す読みは拒む。特徴の教示がなく、学習や抽出もない場合は届かない。

## 別の草案との照合

[#22414 L168](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L168) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5173 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L79–83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [1.8 main L169–174](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174)

作成　OpenAI Codex（ChatGPT） · AI-generated

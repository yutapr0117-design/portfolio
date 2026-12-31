# 1.8 §2.2 案　編集に使う原本を配布可能な形として明示する

採決前の文案。[OSD 2](https://opensource.org/osd) · [新規基準4](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

開発者が編集する文法ファイルから C を生成する場合、source と呼ばれる C だけに言及すると、編集元そのものの配布も許したかが読者に伝わりにくい。

## 差分

[1.8 main L143](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L143) を基準とする。本文は +6 語で計 5255 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -141,5 +141,6 @@

   2.2  Licence. The Dedicator grants You a licence to exercise all Covered
-       Rights for any purpose, in any form (including source and object code),
+       Rights for any purpose, in any form (including source and object code and
+       the preferred form for modification),
        by any present or future means. The licence includes any Computational
        Use of the Work. It includes the right to use, study, reverse engineer,
```

## 反例と採否

同一の献呈に含まれる文法ファイル、生成した C、実行ファイルを区別する。配布できる形は三つとも含み、実際の編集元をどれにするかは開発方法に照らす。

**受け手と献呈者への影響**　§4.2 のソース開示不要は残る。許諾だけでは個別製品のソース提供を証明できない。原本が Work の外なら取り込まない。

## 別の草案との照合

[#22414 L141](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L141) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5175 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L36–38](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [1.8 main L277–280](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L280)

作成　OpenAI Codex（ChatGPT） · AI-generated

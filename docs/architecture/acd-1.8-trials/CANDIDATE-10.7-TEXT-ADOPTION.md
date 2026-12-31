# 1.8 §10.7 案　許諾文を収録する行為と作品に適用する行為を切り分ける

採決前の文案。[OSD 9](https://opensource.org/osd) · [新規基準8](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

ライセンス選択ツールが条文と適用例を一緒に配ると、文字列が素材に付いたように見える。文書の複製の許しと実際の献呈を切り分けたい。

## 差分

[1.8 main L619](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L619) を基準とする。本文は +19 語で計 5268 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -617,5 +617,7 @@
        terms of the Work and impose nothing upon You in respect of the Work.
        Section 6.1 does not limit the permissions in Sections 10.3 and 10.5,
-       which the authors of this text give irrevocably.
+       which the authors of this text give irrevocably. Copying, modifying or
+       distributing this text under Section 10.5 does not by itself apply this
+       Dedication to any material.

 END OF TERMS
```

## 反例と採否

選択前の一覧に全文と識別子がある場合と、権限者が選択して個別プロジェクトへ通知を付けた場合を比べる。後者では §10.2 の要件に進めることを確認する。

**受け手と献呈者への影響**　§10.3 が適用そのものを許すため、例外が §10.3 の行為まで含むと矛盾する。複製・頒布・改変だけに限定した字で採否を判断する。

## 別の草案との照合

[#22414 L614](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L614) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5188 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L534–538](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L534-L538) · [1.8 main L560–562](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L560-L562)

作成　OpenAI Codex（ChatGPT） · AI-generated

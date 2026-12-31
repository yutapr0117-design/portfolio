# 1.8 §1.7 案　地域別の支配と世界向けの許諾の関係を示す

採決前の文案。[OSD 5](https://opensource.org/osd) · [新規基準1・5](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§2.4 の worldwide を、全地域で制約なく許諾できる場合に限って支配がある、と読むと、地域ごとに与えられた権限を一切使えない。

## 差分

[1.8 main L69](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L69) を基準とする。本文は +3 語で計 5252 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -67,5 +67,6 @@
   1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
        or jointly, or controls, when applying this Dedication or at any later
-       time. The Dedicator controls a claim or right if, and only if, at the
+       time. The Dedicator controls a claim or right, territory by territory, if
+       and only if, at the
        time in question, the Dedicator has the right, without breaching an
        obligation to, or incurring a payment to, another person, to license it
```

## 反例と採否

同じ権利について甲地域の再許諾は自由で、乙地域だけ第三者の同意が要るとする。甲の権限まで失わせず、乙の同意をこの文だけで作らない。

**受け手と献呈者への影響**　地域によって受け手の実効的な保護が変わり得る。特許以外の §2.5(d) の支配にも効くので、地域差を新設する読みに対しては §4.2 を優先して再検討する。

## 別の草案との照合

[#22414 L68](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L68) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5172 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L183–187](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L187) · [1.8 main L225–231](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L225-L231) · [#22414 L154–160](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L160)

作成　OpenAI Codex（ChatGPT） · AI-generated

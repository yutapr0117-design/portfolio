# 1.8 §9.2 案　補正後にも義務の担い手を維持する

採決前の文案。[OSD 7](https://opensource.org/osd) · [新規基準5](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

許しをできるだけ保つという規則があっても、履行困難な識別の引受けを受け手の再配布条件へ移すことまで許すかは直接書かれていない。

## 差分

[1.8 main L497–498](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L497-L498) を基準とする。本文は +13 語で計 5262 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -496,5 +496,7 @@
        unenforceable in a jurisdiction is, where lawful, reformed there as
        little as necessary for validity and enforceability while preserving its
-       purpose. Reformation narrows Your permissions only as that jurisdiction
+       purpose. Reformation must not convert a Dedicator's undertaking into a
+       condition on Your permissions. Reformation narrows Your permissions only
+       as that jurisdiction
        requires. If it cannot be reformed, it is treated as severed there only.
        The rest remains fully effective everywhere.
```

## 反例と採否

献呈者が負うべき除外表示を原型のまま求められない場面で、受け手全員が表示しなければ配布不可という補正を許さず、補正できなければ当該部分の分離を検討する。

**受け手と献呈者への影響**　法律が必ず課す義務を消すことはできない。条件への変換を退けた結果、元の保護自体が分離される可能性は残る。

## 別の草案との照合

[#22414 L489–490](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L489-L490) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5182 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L495–500](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500) · [1.8 main L587–590](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L587-L590)

作成　OpenAI Codex（ChatGPT） · AI-generated

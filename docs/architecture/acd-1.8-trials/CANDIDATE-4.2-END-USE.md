# 1.8 §4.2 案　供給先の用途審査を供給者の許諾条件から外す

採決前の文案。[OSD 6](https://opensource.org/osd) · [新規基準2](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

利用者自身の業種や目的に差がなくても、顧客側の用途が異なる販売だけを禁じれば同じ制限を間接的にかけられる。

## 差分

[1.8 main L288–289](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L289) を基準とする。本文は +5 語で計 5254 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -287,5 +287,6 @@
        response that proposes different terms does not end the offer. This
        Dedication limits no permission by field of endeavour, jurisdiction,
-       purpose, scale, or any person's, group's or technology's identity.
+       purpose, end use by a customer, scale, or any person's, group's or
+       technology's identity.

   4.3  You may distribute the Work, and any adaptation or collection containing
```

## 反例と採否

汎用の計算ライブラリを同じ卸が出版社と航空会社へ渡す。顧客の用途の違いだけで卸自身の再配布の許しを変えず、顧客の事前調査も要しない。

**受け手と献呈者への影響**　外部の取引規制や特許の技術的範囲は変えない。customer の例示が無償の提供先を狭めないことを §1.4 と合わせて読む。

## 別の草案との照合

[#22414 L285–286](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L285-L286) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5174 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L47–49](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [1.8 main L277–281](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L281)

作成　OpenAI Codex（ChatGPT） · AI-generated

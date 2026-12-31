# 1.8 §5.4 案　販売回数に応じた再配布許可料を例外から明示的に外す

採決前の文案。[OSD 1](https://opensource.org/osd) · [新規基準3](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§1.12 まで引けば use に配布が入る。ところが代金の例外だけを読む販売担当者には、複製を一枚買うたびに料金を払う場合と、一枚を買った後に自分で百枚売る場合の差が見えにくい。

## 差分

[1.8 main L342–343](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L342-L343) を基準とする。本文は +3 語で計 5252 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -340,6 +340,6 @@

        (c)  a payment You agreed to make for a copy that the Dedicator provides
-            or for a service of the Dedicator, in either case not for permission
-            to use the Work; or
+            or for a service of the Dedicator, in either case excluding payment
+            for permission to use or redistribute the Work; or

        (d)  a term, asked of the person submitting a Contribution, about that
```

## 反例と採否

百枚を献呈者から買う代金は残し、自作の百枚を再販してよいという許可だけに対する百回分の料金は §5.4(c) の外へ置く。

**受け手と献呈者への影響**　再配布者の販売価格を制限しない。動詞を一つ挙げることで他の行為が抜けた印象を与えるなら、§1.12 への参照だけに留める。

## 別の草案との照合

[#22414 L338–339](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L338-L339) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5172 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L119–122](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L119-L122) · [1.8 main L304–308](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)

作成　OpenAI Codex（ChatGPT） · AI-generated

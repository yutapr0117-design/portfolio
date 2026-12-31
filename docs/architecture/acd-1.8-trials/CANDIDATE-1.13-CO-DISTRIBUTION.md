# 1.8 §1.13 案　同じ配布単位に収めただけの他のプログラムを派生物から区別する

採決前の文案。[OSD 9](https://opensource.org/osd) · [新規基準5](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§5.1 は派生物にまで献呈者を拘束する。別製品を一つの媒体に載せただけでこの拘束が広がると、同梱ソフトの条件に影響してしまう。

## 差分

[1.8 main L124–125](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L124-L125) を基準とする。本文は +11 語で計 5260 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -123,5 +123,6 @@

   1.13 "Covered Material" means the Work, anything derived from it, or any
-       Result.
+       Result. Mere distribution together does not make one item derived from
+       another.

 2. DEDICATION, LICENCE, AND COVENANT
```

## 反例と採否

製品 A を先に献呈し、独立に完成した B と同じ媒体に載せる。B の独立した条件は変えず、A を実際に取り込んで改変する場合を共同配布だけで除外しない。

**受け手と献呈者への影響**　別途 B に適用した通知や Result としての該当性は残る。何をもって派生物とするか一般の基準は定めない。

## 別の草案との照合

[#22414 L123–124](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5180 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L304–308](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [1.8 main L349–352](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L352)

作成　OpenAI Codex（ChatGPT） · AI-generated

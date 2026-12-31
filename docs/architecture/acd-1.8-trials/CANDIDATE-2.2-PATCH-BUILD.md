# 1.8 §2.2 案　修正ソースからビルドした実行版の頒布を許諾に含める

採決前の文案。[OSD 4](https://opensource.org/osd) · [新規基準4](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

§1.8 はコンパイルした写しを Result から外す。修正後にだけビルドした実行版について、定義の除外が頒布の除外に見えるおそれがある。

## 差分

[1.8 main L149](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L149) を基準とする。本文は +6 語で計 5255 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -147,5 +147,6 @@
        prepare derivative and collective works of, perform, display, broadcast,
        communicate to the public, publish, distribute, lend, rent, sell, and
-       sublicense the Work and any adaptation of it. The purpose of this
+       sublicense the Work and any adaptation of it, including binaries built
+       from modified source. The purpose of this
        Dedication is to permit every use, known or unknown, as fully as if no
        Covered Right subsisted. As to a Covered Right the Dedicator has under a
```

## 反例と採否

原版にパッチを添える経路と、同じ修正をビルドして実行版だけ配る経路を対照し、後者にも §2.2 の distribute が掛かることを示す。

**受け手と献呈者への影響**　受け手にパッチ同梱の義務は生じない。別の依存物や修正で初めて侵害する特許請求項までを許すものではない。

## 別の草案との照合

[#22414 L147](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L147) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5175 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L79–83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [1.8 main L164–167](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167)

作成　OpenAI Codex（ChatGPT） · AI-generated

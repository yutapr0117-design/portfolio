# 1.8 §1.2 案　配布終了後も分離可能な部分が対象に残ると示す

採決前の文案。[OSD 8](https://opensource.org/osd) · [新規基準1](https://opensource.org/licenses/review-process) に関する内部検討用。法律家による審査は受けていない。

## 読みが分かれる理由

製品単位の通知しかない時、製品の提供終了をもって、そこから切り出した部品を再配布できなくなるなら製品依存が残る。

## 差分

[1.8 main L37](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37) を基準とする。本文は +7 語で計 5256 語。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -35,5 +35,6 @@

   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
+       any form and medium, including each separable part whether or not the
+       whole remains available but excluding this
        Dedication's text.

```

## 反例と採否

廃止前後で同じモジュールを使う。元の製品が廃止されて全体を取得できなくなっても、その事情だけで部品が Work から外れない。

**受け手と献呈者への影響**　初回の通知がその部品を含むという前提は残る。出所の証明や配布サーバーの維持は求めない。

## 別の草案との照合

[#22414 L38](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L38) でも同じ語句を一か所置き換えられる。そちらの本文は変更後 5176 語。いずれも区切り線より下の空白区切りで単独適用した値。別案との併用時は再確認する。

関連条文　[1.8 main L405–408](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L405-L408) · [1.8 main L464–465](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L464-L465)

作成　OpenAI Codex（ChatGPT） · AI-generated

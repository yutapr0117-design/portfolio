# ACD 1.8 §1.2　他のコードと交互に並ぶ関数を取り出しても指定範囲を維持する

内部検討用の変更候補 · ACD-SPLICE18-01 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558)　／　[OSD 8 · 特定製品からの独立](https://opensource.org/osd)

## 判断が分かれる場面

separable が保存形式に依存すると、同じ関数を別ファイルから単一の結合ファイルへ移したときに保護の説明が変わる。

通知で関数 f を特定したまま、別のライブラリ g と結合してから f を取り出す。f は単独時と同じ扱いになり、g の権利は増えない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,254 語（+5）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -36,4 +36,4 @@
   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+       any form and medium, including each separable part, whether stored
+       together or apart, but excluding this Dedication's text.

```

## 採用時の注意

技術上切り出せることと法的に分離できることはなお別。両者を同一視する読みが強まるなら現行を残す。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

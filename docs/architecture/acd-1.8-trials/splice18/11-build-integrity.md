# ACD 1.8 §2.2　改変ソースから作った実行物の頒布をパッチの有無から独立させる

内部検討用の変更候補 · ACD-SPLICE18-11 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391)　／　[OSD 4 · ソースの完全性](https://opensource.org/osd)

## 判断が分かれる場面

改変の許可とバイナリ頒布の許可を別々に捉えると、改変済みの実行物には別の差分ファイルが必要との誤読が残る。

修正をビルド時に注入する場合とソースへ直接書き込む場合を比較する。同一の修正済み実行物をどちらも配布できる。元作者の承認を偽る表示は別に扱う。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,262 語（+13）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -148,3 +148,5 @@
        communicate to the public, publish, distribute, lend, rent, sell, and
-       sublicense the Work and any adaptation of it. The purpose of this
+       sublicense the Work and any adaptation of it. This includes distributing
+       binaries built from modified source, with or without separate patches.
+       The purpose of this
        Dedication is to permit every use, known or unknown, as fully as if no
```

## 採用時の注意

具体例の列挙がスクリプトや中間表現を除く読みにつながらないか確認する。ソースの実際の提供状況はこの文からは分からない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

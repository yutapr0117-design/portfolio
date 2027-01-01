# ACD 1.8 §1.12　継続更新される配布物で旧部分と追加部分の適用時計を分ける

内部検討用の変更候補 · ACD-SPLICE18-09 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558)　／　[新規基準 4 · 明瞭さ](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

更新版の公開日が表示されると、既存部分についてもその日に §2.3 の支配時点がリセットされたように読める。

第1版に含まれた演算器と第2版で初めて同じ人が適用した拡張器を分ける。演算器の適用時点は動かず、拡張器に過去の適用日を遡及させない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,254 語（+5）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -121,3 +121,4 @@
        reference to applying this Dedication is, as to any material, the time
-       the Dedicator applied it to that material.
+       the Dedicator applied it to that material, determined separately for
+       each addition.

```

## 採用時の注意

差分ごとの管理義務と読まないこと。単なる再配布で適用が増えるなら採らない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L121)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

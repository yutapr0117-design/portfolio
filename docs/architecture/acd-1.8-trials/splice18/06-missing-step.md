# ACD 1.8 §1.9　モデルを更新せず途中終了した評価処理の利用目的を守る

内部検討用の変更候補 · ACD-SPLICE18-06 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)　／　[OSD 6 · 利用分野への無差別](https://opensource.org/osd)

## 判断が分かれる場面

成果物を作る工程が列挙されているため、失敗した試験で中間の処理まで対象外に見える余地がある。

評価が最初の一件を読んだ後で停止したケースは既に行った処理を含む。入力を一度も扱わずに終了した待機ジョブは、この文だけでは処理にならない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,253 語（+4）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -84,3 +84,4 @@

-  1.9  "Computational Use" means any automated processing of the Work, including
+  1.9  "Computational Use" means any automated processing of the Work, whether
+       completed or interrupted, including
        reproduction, indexing, retrieval, analysis, text and data mining, and
```

## 採用時の注意

中断を明記すると再開の扱いが気になる。再開後の個々の処理も冒頭の any で判定し、成果の提出を求めない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

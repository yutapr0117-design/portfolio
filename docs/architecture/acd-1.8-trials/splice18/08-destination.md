# ACD 1.8 §1.11　二段階の投稿で掲載先の事後通知を事前通知に数えない

内部検討用の変更候補 · ACD-SPLICE18-08 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592)　／　[新規基準 6 · 遵守可能性](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

非公開の審査箱で収集して後から公開キューに転送する場合、最後の転送前に表示しただけで当初の提出を取り込めるように見える。

審査箱への投入が既に収録のための提出なら、転送時だけの告知では遅い。単なる保存の後に告知を見て別途収録を申し込む場合はその申込みで判定する。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,252 語（+3）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -102,3 +102,4 @@
        those invited to contribute, with a notice, shown, where the material is
-       submitted, to the person submitting it before it is submitted, that
+       submitted, to the person submitting it before that person submits it for
+       inclusion, that
        states that material submitted for inclusion is dedicated under this
```

## 採用時の注意

自動転送と再提出の境界の記録が要る。機械投稿で誰に示すかは改訂側の運用者規則も維持する。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111)では既に対象句が異なる。この差分をそのまま転用せず、次の対照例で改訂案の効果を判定する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

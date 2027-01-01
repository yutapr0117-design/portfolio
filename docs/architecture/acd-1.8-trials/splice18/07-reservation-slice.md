# ACD 1.8 §1.10　学習の特定工程だけを拒む留保を包括的な拒否と同じ定義で扱う

内部検討用の変更候補 · ACD-SPLICE18-07 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.10](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) · [§3.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L259)　／　[新規基準 5 · 全適用形態](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

モデルの開発全体を許しながら一段階だけを拒む表示に §3.1 が届くか、留保の定義で読みが割れ得る。

微調整だけを禁止する権利者の表示は定義に入る。単なる運用予定の告知で権利者が許しを留保していない場合は入らない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,250 語（+1）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -93,3 +93,4 @@
        purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
+       or for any stage of developing a machine learning model. Reservations
+       include
        those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
```

## 採用時の注意

開発と本番運用の境界までは決めない。外部のシステムにアクセスする許可と取り違えられるなら範囲を再検討する。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L95)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

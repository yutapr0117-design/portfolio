# ACD 1.8 §1.4　複数の依頼主が共用する処理系で一社の代理権を他社へ広げない

内部検討用の変更候補 · ACD-SPLICE18-03 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)　／　[OSD 5 · 個人・集団への無差別](https://opensource.org/osd)

## 判断が分かれる場面

it acts for の基準をサービス全体に置くと、同じ機械を予約しただけの別の依頼主まで、個別処理の本人と読まれ得る。

A と B が同じビルド機を予約し、今回は A のためだけに実行する。A と運用者がこの文の対象になる。B も自らの直接許諾は持つ。共同依頼なら双方がこの文にも入る。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,253 語（+4）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -48,3 +48,4 @@
        permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+       extends equally to its operator and each person for whom it performs
+       that act.

```

## 採用時の注意

作業単位を細かく捉えるほど中間業者の事実認定が難しい。直接許諾の条件として依頼記録を求めない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50)では既に対象句が異なる。この差分をそのまま転用せず、次の対照例で改訂案の効果を判定する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

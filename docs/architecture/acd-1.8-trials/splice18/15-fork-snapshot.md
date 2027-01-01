# ACD 1.8 §2.3　本流より先に派生先へ採用された寄与の基準点を限定する

内部検討用の変更候補 · ACD-SPLICE18-15 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592)　／　[新規基準 5 · 全適用形態](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

投稿先から分岐した別プロジェクトがパッチを先に取り込んだ場合に、first inclusion が全プロジェクトを通じた最初を指すように読める。

A 向けの寄与を B が先に採用し、後で A が採用したときは A の採用時を使う。A が最後まで採らなければ A への提出時を使う。対象は §10.4 だけで献呈した場合に限る。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,253 語（+4）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -179,4 +179,4 @@
        Contribution was submitted for inclusion in, taken as it stood at that
-       Contribution's first inclusion in it or, if never included in it, at that
-       Contribution's submission.
+       Contribution's first inclusion in the intended target or, if never
+       included there, at that Contribution's submission to that target.

```

## 採用時の注意

intended が投稿者の内心を問う語に見える。宛先と提出記録で一意に特定できないときの弱点を残す。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

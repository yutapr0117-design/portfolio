# ACD 1.8 §1.6　同じ画面の登録意匠と著作権を別の許諾経路に振り分ける

内部検討用の変更候補 · ACD-SPLICE18-04 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181)　／　[新規基準 3 · 重大な曖昧さ](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

同じアイコンに複数の権利があると、意匠に対する限定的な許諾を著作権の放棄で代替できるように見える。

アイコンの登録意匠を §2.3 の要件で調べ、同じ図柄の著作権は §2.1 と §2.2 で調べる。登録がなくても著作権の経路は変わらない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,255 語（+6）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -60,3 +60,4 @@
        generis database rights, rights against unfair extraction, and any
-       similar right. Covered Rights exclude patent rights, Moral Rights, rights
+       similar right. Covered Rights exclude patent rights (including
+       registered designs under Section 1.12), Moral Rights, rights
        in trademarks and names, and data protection, privacy, publicity and
```

## 採用時の注意

実用新案も §1.12 の対象。意匠だけを挙げることでそれ以外が漏れると読まれないか再確認する。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64)では既に対象句が異なる。この差分をそのまま転用せず、次の対照例で改訂案の効果を判定する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

# ACD 1.8 §2.2　上流の支払義務が一つの地域だけ消えたとき許諾の増分を残す

内部検討用の変更候補 · ACD-SPLICE18-12 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)　／　[新規基準 6 · 遵守可能性](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

上流から借りた権利のうち一地域だけ有料だと、worldwide の一語から全地域の許諾が止まるとの読みが生じる。

東西の二地域で西だけに上流支払があるなら東の許諾を先に残す。後から西の負担が消えた時点で西を再評価する。利用者の住所は判定に使わない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,252 語（+3）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -152,4 +152,5 @@
        licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+       that right or at any later time, the Dedicator may grant, territory by
+       territory, without breaching an obligation to, or incurring a payment
+       to, another person.

```

## 採用時の注意

上流契約で不可分な権利を分割できるとは限らない。地域差を受け手への新しい制限と読む余地があれば文案を戻す。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

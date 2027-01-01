# ACD 1.8 §1.3　一人の適用失敗が他の共同権利者の放棄時期に及ぼす効果を示す

内部検討用の変更候補 · ACD-SPLICE18-02 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [§2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140)　／　[新規基準 1 · 再利用性](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

does not affect だけを読むと、別の共有者が適用していないことを理由に持分の放棄を待つ規則まで無効に見える。

放棄で持分が他の共有者へ移る設定で、B の代理行為だけが無権限だったとする。A の行為は有効でも放棄は留保する。B が有効に適用し他の要件も満たせば留保は解ける。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,259 語（+10）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -42,4 +42,6 @@
        is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
+       operates severally. Failure of one Dedicator's act does not invalidate
+       another's. Section 2.1 separately governs when a co-owner's share is
+       surrendered. Neither succession to a Dedicator nor inclusion in Section
+       7.2
        makes a person a Dedicator.
```

## 採用時の注意

invalidate は affect より狭い。他の効果まで独立させる意図なら第一文を残し、後文だけを追加する。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

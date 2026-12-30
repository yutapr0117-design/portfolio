# §2.3　単体で侵害する寄与に結合先の存在を要求しない

[1.8 試案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L177-L178) · [新規基準 3・7](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

§10.4 経由の寄与の限定文は、結合の相手を絞る一方で必ず結合して評価するようにも読める。単独で動くパッチが不採用でも、単体実施の経路を見失わせたくない。

## Proposed reading

Read the special rule as a limit on the companion material only. A self-contained contribution can satisfy (a) before anyone merges it.

- 現行句　`the only material in paragraph (a) with which subject matter in that Contribution is combined is`
- 候補句　`paragraph (a) still covers that Contribution alone. For combinations involving such a Contribution under paragraph (a), the only other material that counts is`

## 境界をどこに置くか

- 公開の提出要件を満たす関数だけで全要素を実施する場合は、不採用でも単体経路を調べる。
- 別売りの未提出プラグインを追加して初めて全要素が揃う場合は、単体経路からは出ない。§2.3(b) は別に判定する。

**採否に伴う負担と反対理由**　冒頭の alone で既に保護される読みが自然。寄与者は単体を除く狭い抗弁を失う一方、受け手は提出先の時点制限を維持する。支配と侵害の前提は残る。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -175,9 +175,10 @@
 
        Where the Dedicator applies this Dedication to a Contribution only as
-       Section 10.4 states, the only material in paragraph (a) with which
-       subject matter in that Contribution is combined is the material that
-       Contribution was submitted for inclusion in, taken as it stood at that
-       Contribution's first inclusion in it or, if never included in it, at that
-       Contribution's submission.
+       Section 10.4 states, paragraph (a) still covers that Contribution alone.
+       For combinations involving such a Contribution under paragraph (a), the
+       only other material that counts is the material that Contribution was
+       submitted for inclusion in, taken as it stood at that Contribution's
+       first inclusion in it or, if never included in it, at that Contribution's
+       submission.
 
   2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-02]

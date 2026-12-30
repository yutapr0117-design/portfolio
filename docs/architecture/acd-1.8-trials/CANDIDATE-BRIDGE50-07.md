# §1.11　受入口に別条件があるかの判定時を送信時に固定する

[1.8 試案 §1.11 L107–109](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L107-L109) ／ [新規基準 1・5](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

本人が付す印には when sent がある一方、受入口が全面的に別条件を採る場合の時点が明記されない。送信と取り込みの間で規約を変えた管理者の立場が強くなり得る。

## 原文と置換候補

> a repository or forum that puts such submissions wholly under other terms instead.

↓

> a repository or forum that, at the time of submission, puts such submissions wholly under other terms instead.

## 境界を分ける事例

- 寄与送信時はこの献呈だけ、翌日から独自規約なら、翌日の変更だけで昨日の寄与を除外しない。
- 送信時に別条件だけなら、その後管理者が例外を消しても自動的には献呈されない。新たな適用は §10.2 で別に見る。

## 採用の代償と原文を残す理由

受け手は現時点の画面だけで判断できず、当時の規約の証拠が要る。送信時との読みが既に自明なら追加の効果は小さい。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5254 語（+5）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -104,9 +104,10 @@
        states that material submitted for inclusion is dedicated under this
        Dedication and that this includes its patent licence. Material is
        excluded if it is marked, when sent, in the material or a record
-       published with it, as being for discussion only, or is submitted to a
-       repository or forum that puts such submissions wholly under other terms
-       instead. A Section 5.4(d) term alone does not do so. Material that a
+       published with it, as being for discussion only, or is submitted to a
+       repository or forum that, at the time of submission, puts such
+       submissions wholly under other terms instead. A Section 5.4(d) term
+       alone does not do so. Material that a
        person marks, when submitted, in the material or a record published with
        it, as not being a Contribution is excluded as to that person and anyone
        with whose authority that person marks it.
```

OpenAI Codex (ChatGPT) · AI-generated

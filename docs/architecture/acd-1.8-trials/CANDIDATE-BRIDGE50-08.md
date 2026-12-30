# §10.4　部分留保で外れる単位を当該寄与と当該本人に限定する

[1.8 試案 §10.4 L571–572](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L571-L572) ／ [新規基準 1・3](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

all of it の対象は献呈の全内容だが、同じ人物が同日に異なる寄与を提出した場合にどの単位で働くかも示したい。§7.1 と矛盾する遡及的な読みを避ける。

## 原文と置換候補

> withholds all of it for the person on whose behalf it is made,

↓

> withholds all of it for that Contribution for the person on whose behalf the statement is made,

## 境界を分ける事例

- 別々の寄与AとBについて、Bの提出時だけ特許を留保した場合、Bについて全体が外れる。既に成立したAの許諾は動かない。
- 一つの寄与の中の一関数だけで特許を留保しても、当人について当該寄与全体を外す原則は維持する。§10.2 の素材単位の除外は別に読む。

## 採用の代償と原文を残す理由

同じ投稿が一つの寄与か複数かは依然として争える。受け手には一機能だけを除いて残りを救えるとの期待を与えない。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5253 語（+4）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -568,8 +568,9 @@
        another with that person's authority, states at submission, in the
        Contribution or a record published with it, that that person does not
        apply this Dedication to it. For Section 10.4, a statement withholding
-       any part of what this Dedication gives withholds all of it for the person
-       on whose behalf it is made, and does not affect another person's
+       any part of what this Dedication gives withholds all of it for that
+       Contribution for the person on whose behalf the statement is made, and
+       does not affect another person's
        application of this Dedication. The submitter adopts the submission and
        the notice of the place to which it is submitted as the submitter's
        signature, to the fullest extent the law permits. A Contribution
```

OpenAI Codex (ChatGPT) · AI-generated

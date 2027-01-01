# §1.11　招待制の寄与で予告を誰にいつ見せるかを一文から切り出す

1.8 試案の短縮候補 · [§1.11 原文 L98–112](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [新規基準 6](https://opensource.org/licenses/review-process) · 174 → 122 語（-52）

依頼者が招待ページを読んだ後、別人が提出を代行した。予告の表示を提出者について判定することを短文で示せるか。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -97,17 +97,14 @@

-  1.11 "Contribution" means any material intentionally submitted, by or on
-       behalf of a person, for inclusion in the Work of a Dedicator or in
-       material offered with a notice of this Dedication, to a Dedicator,
-       repository, or forum offering that Work or material to the public or to
-       those invited to contribute, with a notice, shown, where the material is
-       submitted, to the person submitting it before it is submitted, that
-       states that material submitted for inclusion is dedicated under this
-       Dedication and that this includes its patent licence. Material is
-       excluded if it is marked, when sent, in the material or a record
-       published with it, as being for discussion only, or is submitted to a
-       repository or forum that puts such submissions wholly under other terms
-       instead. A Section 5.4(d) term alone does not do so. Material that a
-       person marks, when submitted, in the material or a record published with
-       it, as not being a Contribution is excluded as to that person and anyone
-       with whose authority that person marks it.
+  1.11 "Contribution" means material intentionally submitted by or for someone
+       for inclusion in a Dedicator's Work or in material offered with notice of
+       this Dedication, to a Dedicator, repository or forum offering it publicly
+       or to invited contributors. The definition applies only if, before
+       submission, the submitter is shown notice at the point of submission that
+       submissions for inclusion are dedicated under this Dedication, including
+       its patent licence. Exclude material marked for discussion only at
+       submission in the material or a record published with it, and submissions
+       to repositories or forums placing them wholly under other terms instead.
+       A Section 5.4(d) term alone does not suffice. A non-Contribution marking
+       made the same way excludes material for the marker and those authorising
+       it.

```

## 採否を分ける例

同じ代理人が同じ修正を送る。依頼者にしか予告を見せなかった経路では寄与扱いを避ける。実際の提出者にも送る前に示した経路では、次に除外と §10.4 の権限を調べる。

**受け手への影響と見送り条件**　the same way が表示時点まで含まないと、後日付の除外表示で受け手の判断が覆る。その場合は when submitted を繰り返す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/09-submission-route.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,197 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-09

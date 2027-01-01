# §1.12　登録意匠のどの部分が claim に当たるかを短い定義で示す

1.8 試案の短縮候補 · [§1.12 原文 L114–122](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · [新規基準 5](https://opensource.org/licenses/review-process) · 98 → 75 語（-23）

登録意匠を patent に読み替えるだけでは、§2.3 の claim が登録証の記載全体か保護される意匠か決まらない。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -113,11 +113,10 @@

-  1.12 The singular includes the plural and the reverse; "person" includes an
-       entity, and so do "anyone", "everyone", "someone", and "whoever";
-       "patent" includes a utility model and a registered design, and the design
-       that a registered design protects is its claim; "include", "including",
-       and "in particular" are non-exhaustive. Laws include their amended and
-       replacement versions. In this Dedication, use of the Work or of a Result
-       includes every act that Section 2.2 or 2.3 names. A time stated by
-       reference to applying this Dedication is, as to any material, the time
-       the Dedicator applied it to that material.
+  1.12 Singular and plural include each other. "person", "anyone", "everyone",
+       "someone" and "whoever" include entities. "patent" includes utility
+       models and registered designs. A registered design's claim is the design
+       protected. "include", "including" and "in particular" introduce
+       non-exhaustive lists. Laws include amendments and replacements. Use of
+       the Work or a Result includes all acts in Sections 2.2 or 2.3. For each
+       item, the time of application is when the Dedicator applied this
+       Dedication to that item.

```

## 採否を分ける例

同じ製品に画面意匠と別の筐体意匠がある。前者の登録からは前者の保護対象を claim として読む。後者についての許しは独立に調べる。

**受け手への影響と見送り条件**　item が一式の配布単位を意味すると、個々の意匠の追加日が異なる場合に保護開始がずれる。素材ごとの時点を復元できなければ material に戻す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/10-design-claim.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,226 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-10

# §1.7　支払を伴う許諾権限の判定を請求項とその他の権利で分ける

1.8 試案の短縮候補 · [§1.7 原文 L67–77](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [新規基準 3](https://opensource.org/licenses/review-process) · 139 → 83 語（-56）

control の共通定義を縮めると、支払なしで不行使を約束できるだけの者に、特許許諾の権限まであるように読める。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -66,13 +66,9 @@

-  1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
-       or jointly, or controls, when applying this Dedication or at any later
-       time. The Dedicator controls a claim or right if, and only if, at the
-       time in question, the Dedicator has the right, without breaching an
-       obligation to, or incurring a payment to, another person, to license it
-       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
-       remains a Patent Claim after the Dedicator ceases to own it, and a claim
-       of a patent later granted on an application the Dedicator owned or
-       controlled at such a time is a Patent Claim.
+  1.7  "Patent Claims" means claims of patents the Dedicator owns (alone or
+       jointly) or controls at or after application, including formerly so owned
+       claims and claims later granted on applications then owned or controlled.
+       The Dedicator controls a patent claim if and only if entitled to license
+       it as Sections 2.3 and 2.4 provide, and any other right if and only if
+       entitled to give Section 2.5's covenant, in either case without breaching
+       an obligation or owing payment to another by doing so.

```

## 採否を分ける例

特許の再許諾には従量料が発生し、不行使の約束は無料とする。前者で §2.3 の支配を判定する。他の権利では後者を使う。共有による所有の判定は残る。

**受け手への影響と見送り条件**　then が出願保有時を登録時にずらす読み、又は既払の一時金まで除外する読みが生じれば、将来の取得者が頼れる請求項が減るため差し戻す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/05-control-payment.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,193 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-05

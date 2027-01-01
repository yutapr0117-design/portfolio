# §1.6　献呈後に一時だけ得た権利を定義から落とさない

1.8 試案の短縮候補 · [§1.6 原文 L57–65](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · [新規基準 3](https://opensource.org/licenses/review-process) · 92 → 70 語（-22）

適用時にも現在にも保有していない権利を、中間の保有期間だけで拾えるか。取得と処分を同じ時点規則にまとめたい。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -56,11 +56,9 @@

-  1.6  "Covered Rights" means every right in the Work the Dedicator holds or may
-       later hold anywhere, whether or not presently known or subsisting. These
-       include copyright, rights in performances, recordings and broadcasts, sui
-       generis database rights, rights against unfair extraction, and any
-       similar right. Covered Rights exclude patent rights, Moral Rights, rights
-       in trademarks and names, and data protection, privacy, publicity and
-       personality rights. A right that is a Covered Right when the Dedicator
-       applies this Dedication or at any later time remains one after the
-       Dedicator ceases to hold it.
+  1.6  "Covered Rights" means all rights in the Work the Dedicator holds
+       anywhere at or after application, including rights it later ceases to
+       hold, whether now known or subsisting or not. They include copyright,
+       rights in performances, recordings and broadcasts, sui generis database
+       rights, rights against unfair extraction and similar rights. They exclude
+       patent rights, Moral Rights, rights in trademarks and names, and data
+       protection, privacy, publicity and personality rights.

```

## 採否を分ける例

公開の翌月に録音の権利を取得し翌々月に譲渡した。取得した権利は定義に残る。一度も取得しなかった配信局の権利には波及しない。譲受人を拘束できるかは §7.2 の別問。

**受け手への影響と見送り条件**　including が単なる例示に見えて、保有終了後の継続性を明示した原文より弱くなるなら、譲渡後の受け手のために独立した存続文を残す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/04-past-title.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,227 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-04

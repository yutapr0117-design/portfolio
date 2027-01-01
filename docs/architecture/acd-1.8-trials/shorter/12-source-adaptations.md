# §2.2　編集用ソースと改変したバイナリの両方に同じ動詞を掛ける

1.8 試案の短縮候補 · [§2.2 原文 L142–154](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [OSD 2](https://opensource.org/osd) · 147 → 121 語（-26）

一方でソースとオブジェクトを列挙し、他方で改変物を文末に置くと、改変済みのコードを読む・変える・再配布する一連の許しが追いにくい。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -141,15 +141,13 @@

-  2.2  Licence. The Dedicator grants You a licence to exercise all Covered
-       Rights for any purpose, in any form (including source and object code),
-       by any present or future means. The licence includes any Computational
-       Use of the Work. It includes the right to use, study, reverse engineer,
-       reproduce, extract, re-utilise, adapt, modify, translate, arrange,
-       prepare derivative and collective works of, perform, display, broadcast,
-       communicate to the public, publish, distribute, lend, rent, sell, and
-       sublicense the Work and any adaptation of it. The purpose of this
-       Dedication is to permit every use, known or unknown, as fully as if no
-       Covered Right subsisted. As to a Covered Right the Dedicator has under a
-       licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+  2.2  Licence. The Dedicator licenses You to exercise all Covered Rights for
+       any purpose, in any form (including source and object code), by present
+       or future means. This includes all Computational Use of the Work. You may
+       use, study, reverse engineer, reproduce, extract, re-utilise, adapt,
+       modify, translate, arrange, prepare derivative and collective works of,
+       perform, display, broadcast, communicate to the public, publish,
+       distribute, lend, rent, sell and sublicense the Work and its adaptations.
+       Every use, known or unknown, is intended to be as free as if no Covered
+       Right existed. For rights held under licence, this Section reaches only
+       what the Dedicator can grant when it first reaches each right or later
+       without breaching an obligation or incurring payment to another.

```

## 採否を分ける例

同じ差分を適用したソースを配る場合と、それをビルドした実行ファイルを配る場合に distribute を当てる。実際の編集用ソースの入手経路は別途確かめる。

**受け手への影響と見送り条件**　can grant の時点により、後から許諾可能になった分が消えたり、改変者自身の追加分まで対象になったりする読みなら見送る。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/12-source-adaptations.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,223 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-12

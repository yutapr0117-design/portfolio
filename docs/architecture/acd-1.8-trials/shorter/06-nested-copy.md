# §1.8　二重に梱包されたオブジェクトコードの区分を保つ

1.8 試案の短縮候補 · [§1.8 原文 L79–83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [OSD 8](https://opensource.org/osd) · 52 → 42 語（-10）

モデルに埋め込まれた配布用アーカイブから同一コードを取り出した場合、処理結果を経たことだけで Work の複製が Result に変わらないか。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -78,7 +78,6 @@

-  1.8  "Result" means any model, parameter set, weight, embedding, output, or
-       other data, in each case resulting, directly or indirectly, from
-       automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+  1.8  "Result" means any model, parameter set, weight, embedding, output or
+       other data resulting directly or indirectly from automated processing of
+       the Work. Copies of the Work in any form, even compiled object code or
+       copies within Results, are not themselves Results.

```

## 採否を分ける例

学習済みモデルと、その中のアーカイブにあるコンパイル済み Work を分ける。抽出前後で同じ複製は §5.6 の保護対象に残す。モデルの残部を自由に渡せるとは言わない。

**受け手への影響と見送り条件**　even の例示が、出所を問わず全オブジェクトコードを除外する読みを招くなら、生成された別プログラムへの §2.3(b) の検討が抜けるので採らない。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/06-nested-copy.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,239 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-06

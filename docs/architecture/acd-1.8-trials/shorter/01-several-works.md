# §1.3　同一パッケージ内で二者の Work が重ならない場合の独立性を保つ

1.8 試案の短縮候補 · [§1.3 原文 L40–45](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [新規基準 1](https://opensource.org/licenses/review-process) · 60 → 43 語（-17）

二社が同じ配布物の別々のモジュールに適用する。「各人の Work」と「各適用の効力」を短い二文で分けられるか。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,8 +39,7 @@

-  1.3  "Dedicator" means each person who applies this Dedication, personally or
-       through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
-       makes a person a Dedicator.
+  1.3  "Dedicator" means anyone applying this Dedication personally or through
+       an authorised representative. Each Dedicator's Work comprises only the
+       material to which they apply it. One Dedicator's ineffective act leaves
+       others' acts unaffected. Neither succession nor Section 7.2 alone makes
+       anyone a Dedicator.

```

## 採否を分ける例

甲は圧縮器、乙は表示器だけを指定した。甲の代理権が否定されても乙の表示器は残る。乙の有効な行為から圧縮器の権利は引けない。

**受け手への影響と見送り条件**　representative が正式な代理人に限定されると、権限を受けた同僚の公開で受け手が頼れる適用が減る。そう読まれれば原文の through another を残す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/01-several-works.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,232 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-01

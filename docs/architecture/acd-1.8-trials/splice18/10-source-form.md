# ACD 1.8 §2.2　編集用の文法ファイルを生成済みパーサと同じ許諾で渡せるようにする

内部検討用の変更候補 · ACD-SPLICE18-10 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)　／　[OSD 2 · ソースコード](https://opensource.org/osd)

## 判断が分かれる場面

配布した生成済みコードが読めるというだけでは、開発者が編集する形式を渡せるか、実際に入手できるかが分からない。

文法ファイルと生成済みパーサをともに Work に含める。双方の再配布を認める一方、後者しか置かない配布サイトについては前者の実際の入手経路を別に確かめる。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,255 語（+6）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -142,3 +142,4 @@
   2.2  Licence. The Dedicator grants You a licence to exercise all Covered
-       Rights for any purpose, in any form (including source and object code),
+       Rights for any purpose, in any form, including source in the form
+       preferred for modification and object code,
        by any present or future means. The licence includes any Computational
```

## 採用時の注意

preferred は改変者で変わり得る。列挙を限定と読んで中間形式の許諾を落としたり、提供義務を追加したりしない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。

# §6.2　ロゴに重なる図形著作権を標章の不許諾と区別する

[1.8 試案 §6.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L383) · [OSD 4](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

起動画面を含むソースを改変して配るとき、ロゴの著作権まで除かれると丸ごとの再ビルドが難しい。§6.5 の保存規定だけで解けるかを検討する。

## Proposed reading

A graphic can be both expressive content and a badge of origin. Preserve permission over covered artwork without licensing the sign as a mark.

- 現行句　`This Dedication grants no right in a trademark, trade name, logo, or personal name.`
- 候補句　`This Dedication grants no trademark or naming rights in a mark, trade name, logo, or personal name. This does not exclude Covered Rights in the same material.`

## 境界をどこに置くか

- 献呈者が描いて Work に含めた画像の画素を変更する行為は、その図形の Covered Rights から検討する。
- 同じ画像を改造製品の出所標識として使うための商標権は付与しない。第三者制作の画像は §6.1 を調べる。

**採否に伴う負担と反対理由**　権利種別を限定すると、名称等に関する未知の権利まで除外する広い読みが後退する。§1.6 の除外と §6.4 の人格的利益は維持する。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,262 語（+13）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -380,6 +380,7 @@
        makes no representation that the Work is free of such rights.
 
-  6.2  This Dedication grants no right in a trademark, trade name, logo, or
-       personal name. Section 6.2 does not restrict nominative reference,
+  6.2  This Dedication grants no trademark or naming rights in a mark, trade
+       name, logo, or personal name. This does not exclude Covered Rights in the
+       same material. Section 6.2 does not restrict nominative reference,
        including stating truthfully what the Work is, where it came from, and
        who made it.
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-17]

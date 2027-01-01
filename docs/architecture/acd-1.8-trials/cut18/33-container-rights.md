# §5.6　入れ物に独自の権利がある場合の抽出と再利用を守る

[1.8 草案 §5.6・L359–370](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370) · ACD-CUT18-33 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 8・特定製品からの独立](https://opensource.org/osd) / [OSD 9・他のソフトウェア](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

独自のデータセットに Work の一部を収録したとき、上位のデータセットの権利で抽出を阻めば、元の許諾の実益が失われる。

## 提案

独自素材への許諾範囲と、そこから Work を取り出す場合に行使しない権利を別段落にする。§2.5(b) と (d) の両方を保持する。

## 境界事例

A paid index contains a dedicated table. A user extracts that table and rebuilds a local index. The covenant protects the table, not wholesale copying of unrelated paid annotations.

## 採否と受け手への影響

抽出に必要な範囲を超えた上位素材の利用には権利が必要になり得る。サービス外で入手したコピーを扱う #21876 は別の政策判断になる。

## 試作用差分

本文 5,249 → 5,218 語（-31）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -358,14 +358,14 @@

-  5.6  Section 5.5 applies even to Computational Use of that material or
-       service. A copy of any part of the Work in that material remains the
-       Work, and nothing in Section 5.5 lets the terms or measures it names
-       restrict what may be done with that copy. Section 2 grants, surrenders,
-       or covenants nothing as to a right in such material other than a right in
-       the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(b)
-       or 2.5(d) reaches. The Dedicator covenants not to assert rights in that
-       material against extracting or re-utilising what is the Work. The
-       Dedicator waives any power under a law on circumvention to forbid the
-       circumvention of a measure it applies to that material, to the extent the
-       circumvention is done in order to exercise, as to what is the Work, a
-       permission this Dedication gives.
+  5.6  Section 5.5 includes Computational Use of that material or service. Any
+       copy of any part of the Work in that material remains the Work. Nothing
+       in Section 5.5 permits terms or measures restricting what may be done
+       with that copy. As to that material, Section 2 grants, surrenders or
+       covenants nothing beyond rights in the Work, Covered Rights, Patent
+       Claims and claims within Section 2.5(b) or (d).
+
+       The Dedicator covenants not to assert rights in that material against
+       extraction or re-utilisation of the Work and waives any power under
+       circumvention law to forbid circumvention of measures the Dedicator
+       applies to that material to the extent done to exercise permissions here
+       concerning the Work.

```

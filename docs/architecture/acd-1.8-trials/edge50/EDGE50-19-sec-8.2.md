# §8.2　除外素材の識別を怠った場合の損害救済を明示する

[1.8 試案 §8.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L479-L480) · [新規基準 2・6](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

組み入れた未献呈コードを特定しなかった結果、既に配布費を負担した受け手には将来の表示命令だけでは足りない。現行の損害免責の例外列に §10.4 がない。

## Proposed reading

Carve out a specific identification failure, leaving proof of liability and causation open. This is a substantive allocation of risk, not a warranty of title.

- 現行句　`or for a breach of a covenant in Section 3.1, 5.1, or 7.5.`
- 候補句　`or for breach of a covenant in Section 3.1, 5.1, or 7.5 or of the undertaking to identify excluded material under Section 10.4.`

## 境界をどこに置くか

- §10.4 で特定すべき除外部分の表示を欠き、それが損害原因とされる場合は §8.2 の一律免責から外す。
- 必要な表示は完了していたが外部権利者が争っただけなら、新設部分から保証責任は発生しない。

**採否に伴う負担と反対理由**　受け手には救済の余地が増す半面、小規模な献呈者にも損害リスクが増す。責任の成立や因果関係は決めない。履行命令だけに留める選択と比較したい。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,259 語（+10）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -477,6 +477,7 @@
        (c)  liability for asserting a claim or exercising a right, or, other
             than as the law requires, authorising or assisting another person to
-            do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
-            breach of a covenant in Section 3.1, 5.1, or 7.5.
+            do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for
+            breach of a covenant in Section 3.1, 5.1, or 7.5 or of the
+            undertaking to identify excluded material under Section 10.4.
 
        Section 8.2 does not limit an order to perform a covenant or undertaking
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-19]

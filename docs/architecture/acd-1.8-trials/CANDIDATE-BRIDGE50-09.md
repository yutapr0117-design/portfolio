# §2.3(b)　学習元への単なる反応と内容から得た機能を分ける

[1.8 試案 §2.3(b) L174–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L174-L174) ／ [新規基準 3・7](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

特徴を取り出すことと、テスト失敗を契機に独自機能を直すことが learned from its content の下で重なり得る。ソフトウェア試験用のデータにも適用するなら違いが重要になる。

## 原文と置換候補

> or was the starting point for what was made.

↓

> or was the starting point for what was made, or merely because processing it exposed a defect in an independently developed feature.

## 境界を分ける事例

- 数値テストが桁あふれだけを示し、技術者が別に考案した演算器で直す場合、失敗だけで演算器の請求項を拾わない。
- テストの期待値列から具体的な補正方法を復元した場合は除外しない。teaches、embodies と §2.3(a) も独立に検討する。

## 採用の代償と原文を残す理由

受け手の因果関係の立証が難しくなる場合がある。既存の merely because で十分なら、特定の開発手順だけを明示して他を狭める危険を避けたい。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5262 語（+13）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -171,7 +171,9 @@
             content, or that is learned from its content by processing it alone
             or with other material, however much or little of the Work was used.
             A feature is not learned or extracted from the Work merely because
-            the Work was processed, or was the starting point for what was made.
+            the Work was processed, or was the starting point for what was
+            made, or merely because processing it exposed a defect in an
+            independently developed feature.

        Where the Dedicator applies this Dedication to a Contribution only as
        Section 10.4 states, the only material in paragraph (a) with which
```

OpenAI Codex (ChatGPT) · AI-generated

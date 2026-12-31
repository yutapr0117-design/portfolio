# ACD 1.8 試案　§9.2 独立した部分が複数ある条文で切り離す単位を限定する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L609-L614) · [新規基準4](https://opensource.org/licenses/review-process)

## 争点

冒頭で Section とその一部を並べた後に it が続きます。一つの短い例外だけが無効な場合にも条全体が切り離される読みが問題です。

## 英文案（本文 +16 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -495,8 +495,10 @@
   9.2  A Section, or any part of one that can stand alone, held invalid or
        unenforceable in a jurisdiction is, where lawful, reformed there as
-       little as necessary for validity and enforceability while preserving its
-       purpose. Reformation narrows Your permissions only as that jurisdiction
-       requires. If it cannot be reformed, it is treated as severed there only.
-       The rest remains fully effective everywhere.
+       little as necessary for validity and enforceability while preserving
+       its purpose. Reformation narrows Your permissions only as that
+       jurisdiction requires. If reformation is impossible, only the smallest
+       provision that can stand alone and contains the defect is severed in
+       that jurisdiction, even if that is the whole Section. The rest remains
+       fully effective everywhere.

   9.3  This Dedication specifies neither governing law nor forum. This English
```

## 採否を分ける例

独立可能な一文だけが無効で修正できないなら、その文だけを当地で切り離す。独立できる単位が条全体だけの場合と、別法域における効力も確認する。

## 残る負担・限界

独立性の判定そのものは残る。不可分の文を機械的に分割せず、修正が許される場合の優先順も維持する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

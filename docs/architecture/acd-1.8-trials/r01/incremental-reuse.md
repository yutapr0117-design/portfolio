# ACD 1.8 試案　§5.6 一度の抽出と複数回に分けた再利用で不行使の範囲を揃える

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L365-L370) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L376-L385) · [OSD 1・3](https://opensource.org/osd)

## 争点

追加の索引を付けた資料集から、更新のたびに献呈部分だけを抜き出す使い方があります。個別の抽出が許されても累積を根拠とする同じ資料集の請求が残る読みを検討します。

## 英文案（本文 +6 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -363,10 +363,10 @@
        or covenants nothing as to a right in such material other than a right in
        the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(b)
-       or 2.5(d) reaches. The Dedicator covenants not to assert rights in that
-       material against extracting or re-utilising what is the Work. The
-       Dedicator waives any power under a law on circumvention to forbid the
-       circumvention of a measure it applies to that material, to the extent the
-       circumvention is done in order to exercise, as to what is the Work, a
-       permission this Dedication gives.
+       or 2.5(d) reaches. The Dedicator covenants not to assert rights in
+       that material against extracting or re-utilising what is the Work, in
+       one operation or in parts. The Dedicator waives any power under a law
+       on circumvention to forbid the circumvention of a measure it applies
+       to that material, to the extent the circumvention is done in order to
+       exercise, as to what is the Work, a permission this Dedication gives.

 6. LIMITS
```

## 採否を分ける例

週ごとに受け取った献呈済みの行だけを結合して配布する場合を一括抽出と同じに扱う。未献呈の索引自体を複製する場合は切り分ける。

## 残る負担・限界

独自編集に対する権利を持つ献呈者の請求余地を狭める。サーバーから取得する速度や新規提供を求める権利には広げない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

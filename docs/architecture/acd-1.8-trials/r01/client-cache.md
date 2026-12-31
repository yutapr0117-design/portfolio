# ACD 1.8 試案　§5.5(b) ブラウザーに保存される実行用コピーをサービスの例外から区別する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L314-L322) · [OSD 7・10](https://opensource.org/osd)

## 争点

遠隔実行と説明されていても、同時に端末へ実行用モジュールを渡す構成があります。ダウンロードボタンの有無が §5.5(b) の判断を変えるように見えます。

## 英文案（本文 +6 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -353,7 +353,8 @@

        (b)  terms or measures the Dedicator applies to that material or to a
-            service through which the Dedicator runs the Work for others, other
-            than as to a copy of the Work that the service provides, except a
-            term limiting only the rate of obtaining it.
+            service through which the Dedicator runs the Work for others,
+            other than as to a copy of the Work the service delivers,
+            including one it stores on Your device, except a term limiting
+            only the rate of obtaining it.

   5.6  Section 5.5 applies even to Computational Use of that material or
```

## 採否を分ける例

同じ機能でサーバー計算の結果だけを返す場合とブラウザーへ実行用コードを保存する場合を分ける。後者のコードの再配布はサービス契約だけでは制限しない。

## 残る負担・限界

機器の所有形態が多様で、利用者の端末に当たらない共有環境もある。例示にとどめ、通常の交付や取得速度だけを扱う例外を消さない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

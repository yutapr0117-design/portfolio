# ACD 1.8 試案　§2.5(a) 集中管理団体の表示の誤りを将来の提供分で訂正する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L204-L208) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L177) · [新規基準6](https://opensource.org/licenses/review-process)

## 争点

管理団体と委託範囲は適用時に示す設計です。誤記に気づいた後も元の表示をそのまま再配布する場合、受け手が誤った窓口や権利範囲を信じる危険が残ります。

## 英文案（本文 +16 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -206,5 +206,6 @@
             entrusted, when it applies this Dedication to, or includes in the
             Work, that material, so that a person or an automated system can
-            determine them;
+            determine them. On learning of an error, the Dedicator will
+            correct that identification in copies it subsequently supplies;

        (b)  any Patent Claim that an act Section 2.3 describes would infringe as
```

## 採否を分ける例

録音の管理団体名を誤記した献呈者が誤りを知り再配布する場合だけ訂正する。既配布分の回収、第三者ミラーの追跡、頒布再開を求めない。

## 残る負担・限界

献呈者には把握した誤りを修正する追加作業が生じる。訂正不能な固定媒体を再提供する場合に同梱の訂正票で足りるかは別途判断を要する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

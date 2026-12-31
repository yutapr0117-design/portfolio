# ACD 1.8 試案　§5.4(c) 媒体代と許可料が一つの請求書に混在する場合の例外を限定する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341-L343) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L272-L278) · [OSD 1](https://opensource.org/osd)

## 争点

媒体の代金に配布許可の料金を合算した請求で、一部が媒体代なら全部を例外にできる読みと、全部無効という読みが生じます。

## 英文案（本文 +2 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -339,7 +339,7 @@
             6.3, or an obligation not to make such a false representation;

-       (c)  a payment You agreed to make for a copy that the Dedicator provides
-            or for a service of the Dedicator, in either case not for permission
-            to use the Work; or
+       (c)  so much of a payment You agreed to make as is for a copy the
+            Dedicator provides or a service of the Dedicator, excluding any
+            charge for permission to use the Work; or

        (d)  a term, asked of the person submitting a Contribution, about that
```

## 採否を分ける例

媒体代20と再配布の許可料80をまとめて請求した場合、合意した媒体代20だけを例外の候補に残す。請求書を分けても同じ判定にする。

## 残る負担・限界

金額の内訳が分からない場合に配分の根拠が要る。この文だけで代金請求権の有無や内訳を立証する側は決まらない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

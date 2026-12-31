# ACD 1.8 試案　§4.3 下流が同梱した独自実装へ元の許諾を自動適用しない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L263) · [OSD 9](https://opensource.org/osd)

## 争点

上流の許諾が残る説明だけでは、再配布者が同じパッケージに収めた非公開の独自実装まで直接許諾されるかが見えません。

## 英文案（本文 +9 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -289,9 +289,10 @@
        purpose, scale, or any person's, group's or technology's identity.

-  4.3  You may distribute the Work, and any adaptation or collection containing
-       it, on any terms You choose, including terms incompatible with this
-       Dedication. Those terms govern what You give and do not narrow what the
-       Dedicator gives. Section 4.3 permits no person to impose what Section 5
-       forbids that person to impose.
+  4.3  You may distribute the Work, and any adaptation or collection
+       containing it, on any terms You choose, including terms incompatible
+       with this Dedication. Your terms govern what You give. They do not
+       narrow the Dedicator's grant. Distribution alone does not place Your
+       additions under that grant. Section 4.3 permits no person to impose
+       what Section 5 forbids that person to impose.

   4.4  Under this Dedication, the Dedicator's requests, preferences and
```

## 採否を分ける例

同梱した独自の描画エンジンには別の条件を残し、そこに複製した元コードでは上流の許諾を残す。追加分に §10.2 の通知を別途付けた場合は新たな献呈として読む。

## 残る負担・限界

独自実装と元の部分が混在する場合、権利の境界を確認するコストは残る。上流の許諾から追加実装のソース提供を請求することもできない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

# ACD 1.8 試案　§7.3 事業を継続する再建手続で許諾が停止する読みを避ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L431-L433) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L196-L201) · [OSD 7](https://opensource.org/osd)

## 争点

解散以外に事業を継続したまま行う再建があります。清算を伴う手続だけが §7.3 の対象という読みでは、再建中の再配布で許諾が不安定になります。

## 英文案（本文 +5 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -430,6 +430,7 @@

   7.3  Under its terms, nothing this Dedication gives ends, narrows or is
-       suspended because of an insolvency, dissolution or similar proceeding, or
-       an act of an officer in one.
+       suspended because of an insolvency, dissolution or similar proceeding,
+       including reorganisation proceedings in insolvency, or an act of an
+       officer in one.

   7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
```

## 採否を分ける例

支払不能の下で清算する場合と営業を続けて再建する場合の両方で、文書自体から停止を導かない。通常の部門再編は再建手続の例に含めない。

## 残る負担・限界

例示は再建手続に限り、単なる財務状態の悪化については触れない。法による強制的な制限を覆す効力は主張しない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

# ACD 1.8 試案　§4.2 代案を伴わない明示の拒否後にも後日の承諾を可能にする

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L285-L289) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152) · [OSD 7](https://opensource.org/osd)

## 争点

別条件の提案は明記済みですが、代案を出さず一度断った人が後日同じ版を取得して使えるかは明記されていません。承諾が必要な法域で差が出ます。

## 英文案（本文 -3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -284,8 +284,8 @@
        Section 7.2 names. It survives any transfer or the Dedicator's death or
        dissolution, and can be accepted for the full term of each right it
-       concerns, including a right on which rests a claim it concerns. A
-       response that proposes different terms does not end the offer. This
-       Dedication limits no permission by field of endeavour, jurisdiction,
-       purpose, scale, or any person's, group's or technology's identity.
+       concerns, including a right on which rests a claim it concerns.
+       Neither rejection nor a counteroffer ends the offer. This Dedication
+       limits no permission by field of endeavour, jurisdiction, purpose,
+       scale, or any person's, group's or technology's identity.

   4.3  You may distribute the Work, and any adaptation or collection containing
```

## 採否を分ける例

最初の受信者が拒否を表明してから別のミラーで取得し、後に許された行為で承諾する場合を残す。拒否した時点で承諾したとは扱わない。

## 残る負担・限界

拒否で申込みを終えられると考える献呈者の期待を制限する。申込みを維持できる法的範囲は §2.7 に依存する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

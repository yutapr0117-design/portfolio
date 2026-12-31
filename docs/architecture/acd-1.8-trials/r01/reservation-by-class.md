# ACD 1.8 試案　§3.1 作品名を列挙しないコレクション単位の学習留保を扱う

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L259) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L338-L355) · [OSD 6](https://opensource.org/osd)

## 争点

名指しの禁止だけでは、献呈者が作品を収めた特定シリーズ全体を留保対象にしても将来の約束に触れないとの読みが残ります。許諾の範囲と約束違反は別です。

## 英文案（本文 +8 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -250,12 +250,14 @@
 3. MACHINE LEARNING RESERVATIONS AND MACHINE-GENERATED MATERIAL

-  3.1  The Dedicator makes no Reservation in respect of the Work, and covenants
-       to make none that identifies the Work. No notice, metadata, protocol
-       element, header, robots directive, or other signal associated with the
-       Work, whoever placed it, is to be read as a Reservation of the Covered
+  3.1  The Dedicator makes no Reservation in respect of the Work, and
+       covenants to make none that identifies the Work individually or as
+       part of a specified collection. No notice, metadata, protocol element,
+       header, robots directive, or other signal associated with the Work,
+       whoever placed it, is to be read as a Reservation of the Covered
        Rights or Patent Claims. The Dedicator withdraws any Reservation in
        respect of the Work that the Dedicator has the power to withdraw
-       otherwise than solely as another person's representative, whenever made,
-       and disclaims reliance on every Reservation in respect of the Work.
+       otherwise than solely as another person's representative, whenever
+       made, and disclaims reliance on every Reservation in respect of the
+       Work.

   3.2  The Dedicator makes no representation that any right subsists in any part
```

## 採否を分ける例

作品 W を含む明示された全集への一括留保と、W を含まない別シリーズへの留保を比較。前者では W の部分を判定し、他作品の許諾は導かない。

## 残る負担・限界

集合単位で留保する献呈者に除外設定の負担が増す。外部の運営者による独自の留保は撤回できる権限の限度に残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

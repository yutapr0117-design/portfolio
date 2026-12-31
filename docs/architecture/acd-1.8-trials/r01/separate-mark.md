# ACD 1.8 試案　§5.4(a) 出所表示としての使用という限定を商標と名称の両方に掛ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L330-L336) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L499-L509) · [OSD 4](https://opensource.org/osd)

## 争点

used as an indication of origin が name にだけ掛かると、機能検証の入力として商標文字列を含む場合にも例外で請求が残るように読めます。

## 英文案（本文 +2 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -328,11 +328,12 @@
   5.4  Sections 2.5(d) and 5.1 do not reach:

-       (a)  a claim for patent infringement outside what Sections 2.3 and 2.5(b)
-            reach, or anything done under rights in a trademark or a name used
-            as an indication of origin (other than a right of privacy,
-            publicity, or personality), other than a claim that rests only on
-            retaining a notice that came with the Work, on omitting attribution,
-            or on nominative reference that Section 6.2 describes, or other than
-            an obligation not to do any of those things;
+       (a)  a claim for patent infringement outside what Sections 2.3 and
+            2.5(b) reach, or anything done under rights in a trademark used
+            as an indication of origin or a name so used (other than a right
+            of privacy, publicity, or personality), other than a claim that
+            rests only on retaining a notice that came with the Work, on
+            omitting attribution, or on nominative reference that Section 6.2
+            describes, or other than an obligation not to do any of those
+            things;

        (b)  a claim for a false statement or representation described in Section
```

## 採否を分ける例

テストデータ内の文字列と商品ラベルでのブランド表示を比較。前者を出所表示と仮定しない。後者でも §6.2 の事実に即した参照を別に判定する。

## 残る負担・限界

商標としての請求を残せる場面を狭め得る。出所表示以外の商標上の利益を残す設計ならこの案は不採択とする。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

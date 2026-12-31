# ACD 1.8 試案　§6.2 ロゴ画像の改変権と出所を示す標章の使用を分ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L499-L509) · [OSD 3・4](https://opensource.org/osd)

## 争点

§6.2 は logo そのものを列挙します。§1.6 と §6.5 に戻らず読むと、アプリの画面に含まれる自作ロゴの著作権まで除外したように見えます。

## 英文案（本文 +9 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -381,7 +381,8 @@

   6.2  This Dedication grants no right in a trademark, trade name, logo, or
-       personal name. Section 6.2 does not restrict nominative reference,
-       including stating truthfully what the Work is, where it came from, and
-       who made it.
+       personal name. This exclusion leaves Covered Rights in the artwork
+       intact. Section 6.2 does not restrict nominative reference, including
+       stating truthfully what the Work is, where it came from, and who made
+       it.

   6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
```

## 採否を分ける例

献呈者が著作権を持つ SVG の色変更を §2.2 で扱い、その図を自社の出所表示にする許可は導かない。外部ブランドの図案は §6.1 を先に見る。

## 残る負担・限界

図案に対する権利のうち Covered Rights に該当するものに限る。標章としての利用可否や混同の判断は残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

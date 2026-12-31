# ACD 1.8 試案　§6.3 上流への依存関係の正確な記載と提携を装う記載を分ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L511-L517) · [OSD 3・4](https://opensource.org/osd)

## 争点

§6.2 の事実に即した参照は例示されていますが、§6.3 の associated with は、部品表に記した技術的な関連そのものにも読めます。

## 英文案（本文 +12 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -385,9 +385,10 @@
        who made it.

-  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
-       the Dedicator authored, endorsed, approved, sponsored or is associated
-       with a work. Omitting attribution alone, or retaining a notice that
-       accompanied or was contained in the Work, is no false statement or
-       representation here.
+  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation
+       that the Dedicator authored, endorsed, approved, sponsored or is
+       associated with a work. Omitting attribution alone, or retaining a
+       notice that accompanied or was contained in the Work, is no false
+       statement or representation here. Nor does truthfully identifying an
+       upstream dependency alone make such a representation.

   6.4  This Dedication grants no permission under data protection law or under a
```

## 採否を分ける例

部品表の『A のライブラリを使用』という正しい記録だけでは推薦に当たらない。『A との公式共同開発』という事実に反する追記は別に検討する。

## 残る負担・限界

免責を虚偽の文脈全体に拡張しない。既存通知の由来を明確に残すため、保持できる通知は対象とともに来たものに限る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

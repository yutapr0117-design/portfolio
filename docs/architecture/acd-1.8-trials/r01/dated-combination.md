# ACD 1.8 試案　§2.3(a) 組合せを行為時までの事実で判定し後日の文書削除でも維持する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

公開後に標準化された組合せについて、初回公開、実施、訴訟のどの時点を使うかで特許許諾の外縁が変わります。§1.12 の適用時の規則だけでは判断できません。

## 英文案（本文 +7 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -162,8 +162,8 @@
        theory:

-       (a)  as to the Work or anything derived from it, where the infringement
-            is caused by subject matter in the Work, alone or combined with
-            material with which it is designed, documented, or reasonably
-            expected to be used; or
+       (a)  as to the Work or anything derived from it, where the
+            infringement is caused by subject matter in the Work, alone or
+            combined with material with which it is or was, at or before the
+            act, designed, documented, or reasonably expected to be used; or

        (b)  as to Computational Use or a Result, where the infringing feature is
```

## 採否を分ける例

当初は予見不能だった機器との併用が翌年に文書化された。同じ構成で文書化の前後を評価し、後発の資料だけで過去の実施を遡って評価しない。寄与の特則は別に残す。

## 残る負担・限界

文書化された組合せを後で撤回しても対象に残すため、保有者の負担は増す。第三者が勝手に作った説明書をどう評価するかは残る。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

# ACD 1.8 試案　§7.2(a) 一部事業の承継で元から持つ別の資産まで自動的に拘束しない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L412-L414) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L190-L194) · [新規基準2](https://opensource.org/licenses/review-process)

## 争点

§7.2(a) の限定が最後の personal representatives にしか掛からないと、事業譲受人がもともと持つ無関係の資産まで拘束するとの心配が生まれます。

## 英文案（本文 +0 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -410,7 +410,7 @@
   7.2  This Dedication binds, to the fullest extent the law permits:

-       (a)  the Dedicator's successors, assigns, heirs, and personal
-            representatives, as to what they acquire from the Dedicator after
-            this Dedication is applied;
+       (a)  as to what they acquire from the Dedicator after this Dedication
+            is applied, the Dedicator's successors, assigns, heirs, and
+            personal representatives;

        (b)  any person to whom a right, claim, or application that Section 7.5
```

## 採否を分ける例

譲り受けた事業のプログラムと従前からある別事業の特許を並べる。後者は承継の肩書だけでは拘束せず、別途 §7.2(b)–(d) に該当する場合は残す。

## 残る負担・限界

承継後に両事業で共有する技術の境界は残る。承継人が独自に献呈したときに生じる義務は狭めない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

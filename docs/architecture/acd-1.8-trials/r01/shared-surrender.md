# ACD 1.8 試案　§2.1 共有者が献呈者と承継人に分かれる場合に持分ごとに判定する

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L132-L135) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L205-L218) · [新規基準4](https://opensource.org/licenses/review-process)

## 争点

共有者全員が一方の経路を使う必要があると読むと、直接献呈した者と拘束される承継人が混じる限り持分放棄の待機が終わりません。

## 英文案（本文 +2 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -131,7 +131,8 @@
        any extension, restoration or revival, and places the Work in the public
        domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
-       every other co-owner of that right has applied this Dedication to its
-       share or is bound by it under Section 7.2. Surrender transfers no rights.
+       excepted if surrender would pass it to another co-owner, but only
+       until each other co-owner of that right has applied this Dedication to
+       its share or is bound as to that share under Section 7.2. Surrender
+       transfers no rights.
        The Dedicator likewise waives any Covered Right the law permits to be
        waived but not surrendered. The surrender and the waiver include any
```

## 採否を分ける例

甲の持分放棄が他の共有者への移転を招く前提で、乙が直接献呈、丙が同じ権利の該当持分について拘束済みなら待機を解く。丙が未拘束なら待つ。

## 残る負担・限界

混在時に放棄の開始が早まる読みを選ぶ。承継人を拘束できる限界は §7.2 と準拠する法に残り、移転が実際に生じない保証はない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

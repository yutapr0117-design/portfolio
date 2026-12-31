# ACD 1.8 試案　§10.2 欠落したファイルを指す通知から同梱物全部への適用を推定しない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L540-L550) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) · [新規基準5](https://opensource.org/licenses/review-process)

## 争点

ファイル名で範囲を指定した後に対象を同梱し忘れた場合、identifies none の既定規則が残りのファイル全部に働く危険があります。

## 英文案（本文 +11 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -538,15 +538,17 @@
        material, even when adding material of one's own beside it, is not by
        itself making anything available with such a notice. At the time Section
-       10.2 states, a notice that a Dedicator places applies this Dedication to
-       the material it identifies, whether by its words, by its place in a
-       comment within a file, by a filename referring to other material, or by
-       markers delimiting part of a file, and, if it identifies none, to the
-       material it accompanies. Neither it nor Section 10.4 applies this
+       10.2 states, a notice that a Dedicator places applies this Dedication
+       to the material it identifies, whether by its words, by its place in a
+       comment within a file, by a filename referring to other material, or
+       by markers delimiting part of a file, and, if it identifies none, to
+       the material it accompanies. Naming an absent file alone does not
+       trigger that default. Neither the notice nor Section 10.4 applies this
        Dedication to material a narrower notice puts wholly under other terms
        instead of this Dedication or, other than by a request, preference or
-       expectation, states, identifying this Dedication, is wholly outside this
-       Dedication. This holds only for a narrower notice that the Dedicator
-       concerned placed with the material no later than the time Section 10.2
-       states, or, for a Contribution, the time it is submitted. Except as to a
+       expectation, states, identifying this Dedication, is wholly outside
+       this Dedication. This holds only for a narrower notice that the
+       Dedicator concerned placed with the material no later than the time
+       Section 10.2 states, or, for a Contribution, the time it is submitted.
+       Except as to a
        statement that Section 10.4 describes, a notice that adds terms to this
        Dedication, or expresses anything Section 4.4 describes, puts nothing
```

## 採否を分ける例

A.c だけを名指しした通知と B.c だけが梱包された場合、A.c の欠落を理由に B.c を献呈しない。もともと対象の指定がない通知では既定規則を維持する。

## 残る負担・限界

誤植か対象の欠落かを受け手が判別できない場合がある。名指された資料の献呈が別途成立するかは §10.2 前段の事実による。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。

# 1.8 §10.2・1.3　別の献呈者の通知を理由に、自分が加えた差分まで除外できるか

採決前の比較案。[草案 L543–550](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L543-L550)　／　[新規基準 3・5／OSD 3](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

基盤ファイルに別の作者の除外表示がある。変更者がその表示を維持して自分の修正を明示的に献呈した場合、ファイル単位の除外と各献呈者単位の適用が衝突し得る。

狭い通知の除外を当該の献呈者ごとに作用させる。適用者の権限に基づく代理表示はその人の通知として扱う。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -542,11 +542,12 @@
        comment within a file, by a filename referring to other material, or by
        markers delimiting part of a file, and, if it identifies none, to the
-       material it accompanies. Neither it nor Section 10.4 applies this
-       Dedication to material a narrower notice puts wholly under other terms
-       instead of this Dedication or, other than by a request, preference or
-       expectation, states, identifying this Dedication, is wholly outside this
-       Dedication. This holds only for a narrower notice that the Dedicator
-       concerned placed with the material no later than the time Section 10.2
-       states, or, for a Contribution, the time it is submitted. Except as to a
+       material it accompanies. Neither that notice nor Section 10.4 applies
+       this Dedication for a particular Dedicator to material a narrower notice
+       puts wholly under other terms instead of this Dedication or, other than
+       by a request, preference or expectation, states, identifying this
+       Dedication, is wholly outside this Dedication. This holds only for a
+       narrower notice that the Dedicator concerned placed with the material no
+       later than the time Section 10.2 states, or, for a Contribution, the
+       time it is submitted. Except as to a
        statement that Section 10.4 describes, a notice that adds terms to this
        Dedication, or expresses anything Section 4.4 describes, puts nothing
```

## 読みを分ける二例

1. 元作者が基盤を別条件としたとき、別人がその上の自作差分だけを明示して献呈する道を残す。基盤の権利は移らない。
2. 差分作者も自分の変更を対象に同じ除外を権限に基づいて置いたなら、その人についても §10.2 の時点と範囲を調べる。

## 採用の費用

混在ファイルを行単位で評価する費用が増え得る。単に他人の表示を転送しただけか、改めて採用したかの事実認定は残る。

単独適用で本文 5,249 → 5,254 語（+5）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）

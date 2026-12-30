# 1.8 §4.3・1.13　元の表現を含まない Result の頒布条件を誰が決めるか

採決前の比較案。[草案 L291–295](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295)　／　[新規基準 3・5／OSD 3](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§4.3 の列には Work と改変・編集物が並ぶ。元の表現を含まない学習済みパラメータは §1.13 には入るが、この列に入るとは限らない。

配布条件を選ぶ対象に Result を加える。提供者に元々ない権利を作らず、元の許諾と §5 の約束を優先する。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -289,9 +289,9 @@
        purpose, scale, or any person's, group's or technology's identity.

-  4.3  You may distribute the Work, and any adaptation or collection containing
-       it, on any terms You choose, including terms incompatible with this
-       Dedication. Those terms govern what You give and do not narrow what the
-       Dedicator gives. Section 4.3 permits no person to impose what Section 5
-       forbids that person to impose.
+  4.3  You may distribute the Work, any adaptation or collection containing it,
+       and any Result, on any terms You choose, including terms incompatible
+       with this Dedication. Those terms govern what You give and do not narrow
+       what the Dedicator gives. Section 4.3 permits no person to impose what
+       Section 5 forbids that person to impose.

   4.4  Under this Dedication, the Dedicator's requests, preferences and
```

## 読みを分ける二例

1. 第三者の改変物を含まない重みを作った人が、自分が権利を持つ部分を別条件で配ることを §4.3 で説明できる。
2. 重みから原文が復元される部分に対して、献呈者自身が追加制限を課す根拠にはしない。§§1.8、5.6 は残る。

## 採用の費用

生成物にも必ず権利があるという誤解を招きうる。§§3.2、6.1 で対象の権利を保証していないことも併読する必要がある。

単独適用で本文 5,249 → 5,251 語（+2）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）

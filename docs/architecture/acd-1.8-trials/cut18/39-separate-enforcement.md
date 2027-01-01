# §7.5　権利本体を残して行使権だけ移す場合を列挙に含める

[1.8 草案 §7.5・L440–446](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446) · ACD-CUT18-39 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 4・英文の明瞭性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

a right to enforce one の one が直前の請求項だけを指すと、著作権などの行使権だけの移転で不行使の約束を迂回できる。

## 提案

権利、請求項、それぞれの行使権を一組にする。§2.5(d) が届く時点、出願、§5.6 による制約も分けて列挙する。

## 境界事例

An author keeps title but conveys only the power to enforce copyright. Contrast a collection agency merely invoicing as agent. Ask whether a listed dealing actually transfers a power.

## 採否と受け手への影響

行使権を単独で処分できる法域では献呈者の処分制限が広くなる。新しい移転可能な権利の創設は意図しない。

## 試作用差分

本文 5,249 → 5,244 語（-5）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -439,9 +439,11 @@

-  7.5  The Dedicator covenants to transfer, exclusively license, or grant a
-       security interest in a Covered Right, a claim that Section 2.5(b)
-       reaches, a right to enforce one, a right on which rests, when it is
-       transferred or dealt with, a claim that Section 2.5(d) reaches, an
-       application on which a claim Section 2.5(b) would reach may be granted,
-       or, to the extent that Section 5.6 limits it, a right in material that
-       Section 5.6 describes, only subject to this Dedication.
+  7.5  The Dedicator covenants to transfer, exclusively license or grant
+       security interests in the following only subject to this Dedication:
+       (a)  any Covered Right, any claim reached by Section 2.5(b), and any
+            right to enforce either;
+       (b)  a right underlying a claim reached by Section 2.5(d) at the time of
+            dealing;
+       (c)  an application capable of yielding a claim reached by Section
+            2.5(b); and
+       (d)  rights in Section 5.6 material insofar as that Section limits them.

```

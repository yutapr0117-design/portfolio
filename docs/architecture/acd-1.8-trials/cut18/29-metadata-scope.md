# §5.2　情報の削除と虚偽表示を生む変更に別々の境界を設ける

[1.8 草案 §5.2・L310–322](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L310-L322) · ACD-CUT18-29 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 4・改変したソースからの配布](https://opensource.org/osd) / [新規基準 4・英文の明瞭性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

長い後置修飾で、虚偽表示の例外が情報の削除や技術的措置全体の許可まで外すと読める。

## 提案

不行使、権限を与える対象、禁止権限の放棄の順に書く。虚偽表示に関する除外を alteration にだけ接続する。

## 境界事例

A binary distributor strips a stale attribution field. Compare changing the field to claim the Dedicator endorsed a new build. Only the latter alteration engages the specific exception. No authority over third-party measures follows.

## 採否と受け手への影響

情報や措置を付けた主体に関する制限は許可の文に限る。#21898 と同時には当てず、削除と変更の違いを維持できる方を選ぶ。

## 試作用差分

本文 5,249 → 5,223 語（-26）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -309,15 +309,15 @@

-  5.2  The Dedicator covenants not to assert rights concerning any technological
-       measure restricting access to or use of a copy of the Work made
-       available, or invoke against You any law concerning circumvention of such
-       a measure. The Dedicator authorises the circumvention of any such
-       measure, and the removal or alteration of any information that identifies
-       the Work, its author, a holder of a right in it, or terms of its use,
-       including any number or code representing that information (except an
-       alteration making a false representation described in Section 6.3), in
-       each case applied or attached, at any time, by or on behalf of the
-       Dedicator to a copy of the Work that has been made available, for the
-       purpose of any use this Dedication permits or purports to permit. The
-       Dedicator waives any power under such a law or a law concerning such
-       information to forbid either.
+  5.2  The Dedicator covenants neither to assert rights concerning any
+       technological measure restricting access to or use of a copy of the Work
+       made available nor to invoke any law on its circumvention against You.
+
+       For uses this Dedication permits or purports to permit, the Dedicator
+       authorises circumvention of such measures and removal or alteration of
+       information identifying the Work, its author, a rightsholder or its
+       terms of use, including identifying numbers or codes. This authorisation
+       covers measures or information applied or attached at any time by or for
+       the Dedicator to a copy made available. It excludes alterations making a
+       false representation under Section 6.3. The Dedicator waives any power
+       under laws concerning such measures or information to forbid the
+       authorised acts.

```

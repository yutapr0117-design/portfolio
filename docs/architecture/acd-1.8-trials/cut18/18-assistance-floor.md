# §2.5(b)　既存契約による訴訟協力と自らの権利行使を区別する

[1.8 草案 §2.5(b)・L210–221](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L210-L221) · ACD-CUT18-18 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

非所有の特許について契約上の協力が必要でも、本人が独自判断で訴えを起こせる例外に広がると不行使の保護が弱くなる。

## 提案

対象を満たす請求項、対象行為・取得者、既存の義務に限定した支援の順に整理する。支援の例外から自らの訴えを導かせない。

## 境界事例

An exclusive licensee must supply records to the owner. Producing required records can qualify. Voluntarily filing its own demand for damages does not become required assistance.

## 採否と受け手への影響

禁止対象を短縮しても対象物の間接取得者を落とさない。強制された支援経由の訴えを受け手が防げる保証はない。

## 試作用差分

本文 5,249 → 5,204 語（-45）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -209,14 +209,10 @@

-       (b)  any Patent Claim that an act Section 2.3 describes would infringe as
-            paragraph (a) or (b) of Section 2.3 states, whether or not the
-            Dedicator controls it, and any claim of a patent that the Dedicator
-            is entitled to enforce and that such an act would infringe as
-            Section 2.3 states, in respect of any such act, or against anyone
-            who obtains, directly or indirectly, anything made by an act that
-            Section 2.3 describes, in respect of that thing. Paragraph (b) does
-            not prevent the Dedicator from assisting the owner of a claim of a
-            patent that the Dedicator is entitled to enforce but does not own,
-            to assert or exercise it, as required by a contract the Dedicator
-            made before applying this Dedication, as that contract stood when
-            the Dedicator applied this Dedication;
+       (b)  any Patent Claim (controlled or not) or other patent claim the
+            Dedicator may enforce, if an act described in Section 2.3 would
+            infringe it as Section 2.3(a) or (b) states. This covers those acts
+            and protects direct and indirect acquirers of anything made by such
+            an act as to that thing. For a claim the Dedicator may enforce but
+            does not own, the Dedicator may assist its owner in asserting or
+            exercising it only as a contract made before application of this
+            Dedication required at the time of application;

```

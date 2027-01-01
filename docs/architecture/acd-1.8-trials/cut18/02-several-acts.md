# §1.3　同じ配布物に複数の献呈者がいるときの権利の帰属を分ける

[1.8 草案 §1.3・L40–45](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · ACD-CUT18-02 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 1・再利用性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

同じアーカイブを共同で公開しても、片方が献呈できる範囲が他方の適用範囲と一致するとは限らない。severally だけでは読者が誰の Work を追うか判断しづらい。

## 提案

各人の適用対象と行為の独立性を平易な二文で示す。§7.2 による拘束と自らの適用は区別する。

## 境界事例

A grants on the parser and B on the grammar. If B lacked authority, A's act stands. An heir can later dedicate new code independently.

## 採否と受け手への影響

専門語 severally を落とすと責任の分割まで明記したい場合に弱くなる。責任の合算を排除する必要があるかが採否の境目。

## 試作用差分

本文 5,249 → 5,238 語（-11）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,8 +39,7 @@

-  1.3  "Dedicator" means each person who applies this Dedication, personally or
-       through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
-       makes a person a Dedicator.
+  1.3  "Dedicator" means each person applying this Dedication personally or
+       through another acting with that person's authority. For each, the Work
+       is the material to which that person applies it. One person's
+       ineffective act leaves the others' acts intact. Succession or Section
+       7.2 alone makes no one a Dedicator.

```

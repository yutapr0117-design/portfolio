# §7.2(b)　譲受人と担保権者で拘束を開始する条件を分ける

[1.8 草案 §7.2(b)・L416–420](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L416-L420) · ACD-CUT18-37 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

末尾の if が譲渡・独占許諾・担保の全部に係ると、まだ行使権のない譲受人まで承継の対象から外れる。

## 提案

譲受人は移転で、独占許諾先と担保権者は対外的な行使または回収権限が生じたときに対象とする。

## 境界事例

A purchaser takes title while a lender receives a dormant security interest. The purchaser falls within (b) on transfer. For the lender, identify the later entitlement to enforce or recover, not simply a missed payment.

## 採否と受け手への影響

権限を得る前の担保権者への拘束は限定される。§7.2(a) も満たす者について独立の経路を否定しない。

## 試作用差分

本文 5,249 → 5,247 語（-2）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -415,7 +415,8 @@

-       (b)  any person to whom a right, claim, or application that Section 7.5
-            describes is, after this Dedication is applied, transferred, or
-            exclusively licensed, or in whose favour a security interest in it
-            is granted if that licensee or secured party is or becomes entitled
-            to enforce it or recover for its infringement against others;
+       (b)  for any right, claim or application described in Section 7.5,
+            anyone taking a transfer after application of this Dedication, and
+            any exclusive licensee or secured party under a grant made after
+            application when that licensee or secured party is or becomes
+            entitled to enforce it or recover for its infringement against
+            others;

```

# §7.2(c)　死後の人格権を順に行使できる各人を明示する

[1.8 試案 §7.2(c) L422–424](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L422-L424) ／ [新規基準 3・5](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

同一の人格的利益を、死後一定期間は遺言指定者、その後は別人が扱うと仮定する。死亡直後に権限を持つ人だけで §7.2(c) の名簿が固定される余地を点検する。

## 原文と置換候補

> anyone entitled, however that entitlement arose, to exercise or enforce after the Dedicator's death or dissolution

↓

> anyone entitled, concurrently or successively and however that entitlement arose, to exercise or enforce after the Dedicator's death or dissolution

## 境界を分ける事例

- 第一の指定者が辞任し次の指定者に権限が生じたときも、§2.5(c) と §2.6 について同じ範囲を意図する。
- 後任自身の別作品や独自の人格権には及ぼさない。複数同時の権限者については §1.12 を併読する。

## 採用の代償と原文を残す理由

受け手が複数の権限者から別々に異議を受けるリスクを意識した明記だが、anyone で既に全員を含むなら原文が短い。各人の権限の有無自体は法に依存する。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5253 語（+4）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -419,9 +419,10 @@
             is granted if that licensee or secured party is or becomes entitled
             to enforce it or recover for its infringement against others;

-       (c)  for Sections 2.5(c) and 2.6, anyone entitled, however that
-            entitlement arose, to exercise or enforce after the Dedicator's
-            death or dissolution the Dedicator's Moral Rights in the Work or any
+       (c)  for Sections 2.5(c) and 2.6, anyone entitled, concurrently or
+            successively and however that entitlement arose, to exercise or
+            enforce after the Dedicator's death or dissolution the Dedicator's
+            Moral Rights in the Work or any
             protection of the Dedicator's personal interests as author or
             performer; and

```

OpenAI Codex (ChatGPT) · AI-generated

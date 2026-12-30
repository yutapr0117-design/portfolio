# §2.1　共有持分が移る場合の待機を waiver にも及ぼす

[1.8 試案 §2.1 L132–133](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L132-L133) ／ [新規基準 3・5](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

surrender が認められず waiver だけが効く法域を仮定する。§2.1 の例外は surrender で持分が他者に移る場合を名指すが、その後の waiver が同じ移転を起こす場合を取りこぼし得る。

## 原文と置換候補

> A co-owner's share is excepted if surrender would pass it to another co-owner,

↓

> For surrender and waiver alike, a co-owner's share is excepted from the act that would pass it to another co-owner,

## 境界を分ける事例

- 共同作者Aの waiver が未参加のBの持分を増やすなら、その行為だけを待たせる。§2.2 の許諾は §2.7 により独立に読む。
- waiver がAの行使を消すだけでBに移さないなら待機させない。Bも参加済みなら原文の期限が働く。

## 採用の代償と原文を残す理由

受け手が直ちに主張できる放棄の範囲は狭まり得る。原文の likewise だけで例外を引き継ぐとの読みなら追記は重い。想定した移転が実在するかは別途確認を要する。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5256 語（+7）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -129,8 +129,9 @@
   2.1  Dedication. Subject to the exception that follows, the Dedicator
        irrevocably surrenders all Covered Rights, for their full terms including
        any extension, restoration or revival, and places the Work in the public
-       domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
+       domain wherever such an act is given effect. For surrender and waiver
+       alike, a co-owner's share is excepted from the act that would pass it to
+       another co-owner, but only until
        every other co-owner of that right has applied this Dedication to its
        share or is bound by it under Section 7.2. Surrender transfers no rights.
        The Dedicator likewise waives any Covered Right the law permits to be
```

OpenAI Codex (ChatGPT) · AI-generated

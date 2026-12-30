# §2.2　上流許諾が複数ある場合に両立して使える権限を特定する

[1.8 試案 §2.2 L153–154](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L153-L154) ／ [OSD 3・7](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

同じ権利について有償の再許諾経路と無償の再許諾経路が並ぶ場合、一方の支払条項が他方の無償の権限まで排除するかを切り分ける。

## 原文と置換候補

> the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

↓

> the Dedicator may grant under any available licence without breaching any obligation to, or incurring a payment to, another person.

## 境界を分ける事例

- 経路Aを使った場合だけ支払が生じ、独立に経路Bから無償で許せるなら、Bで許せる範囲を残す。
- どの経路でも再許諾に対価を払う独立した約束があるなら、Bの条項に記載がなくても広げない。

## 採用の代償と原文を残す理由

利用者は上流契約の有無や内容を知る保証を得ない。複数の許諾を併用する必要がある場合には any が単数に読まれる費用もあり、§1.12 と併読する。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5253 語（+4）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -150,8 +150,9 @@
        Dedication is to permit every use, known or unknown, as fully as if no
        Covered Right subsisted. As to a Covered Right the Dedicator has under a
        licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+       that right or at any later time, the Dedicator may grant under any
+       available licence without breaching any obligation to, or incurring a
+       payment to, another person.

   2.3  Patent licence. The Dedicator grants You a licence under the Patent
        Claims to make any Computational Use of the Work, and to make, have made,
```

OpenAI Codex (ChatGPT) · AI-generated

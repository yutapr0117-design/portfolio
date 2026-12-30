# §2.4　譲渡後も本人が直接の許諾に依拠できることを明記する

[1.8 試案 §2.4 L190–190](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L190) ／ [OSD 7](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

transferable と each person holds を並べると、譲渡で許諾を手放した本人が翌日から無許諾になるとの疑問が残る。譲渡対象と全員宛ての許諾を分ける。

## 原文と置換候補

> even without that person's prior receipt or action.

↓

> even without that person's prior receipt or action. Transferring a licence does not bar the transferor from relying on a direct grant here.

## 境界を分ける事例

- 出版部門が翻訳許諾を他社へ移した後に原作を再翻訳する場合も、もとの献呈者からの直接許諾を主張できる。
- 他社の訳文をそのまま複製する権利や譲渡契約の独立した約束を消す効果までは含まない。

## 採用の代償と原文を残す理由

譲受人が譲渡人を排除できるという期待を持てなくなる。非独占性と §4.1 で同じ答えが十分明白なら追記は不要。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5264 語（+15）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -187,7 +187,9 @@
        right or claim. None of these licences lapses because it is not
        exercised. Each person holds these licences directly from the Dedicator,
        whoever supplied Covered Material, from when the Dedicator applies this
-       Dedication, even without that person's prior receipt or action.
+       Dedication, even without that person's prior receipt or action.
+       Transferring a licence does not bar the transferor from relying on a
+       direct grant here.

   2.5  Covenant. The Dedicator covenants not to assert or exercise against You,
        and not to authorise or assist any other person to assert or exercise
```

OpenAI Codex (ChatGPT) · AI-generated

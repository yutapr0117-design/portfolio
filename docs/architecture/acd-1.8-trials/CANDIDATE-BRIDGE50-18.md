# §1.3　献呈者の立場を適用した素材ごとに読む

[1.8 試案 §1.3 L42–43](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L42-L43) ／ [新規基準 1・2](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

§4.1 の in Your capacity と §9.1 の例外で、人物そのものに一度付いた資格が他の Work にも及ぶか疑問が残る。権利の客体ごとに立場を固定する。

## 原文と置換候補

> This Dedication operates severally.

↓

> A person acts as Dedicator only as to material to which that person applies this Dedication. This Dedication operates severally.

## 境界を分ける事例

- 自作辞書だけを献呈した会社が他社の処理系を再配布するとき、その会社を処理系の献呈者とは扱わない。
- 自作辞書に関する §5.1 は同梱後も残す。§7.2 により他人の権利を承継して拘束される経路も独立に残る。

## 採用の代償と原文を残す理由

受け手は同じ販売者が全内容について約束したとは言えない。直前の Work の相対的定義で十分なら、資格と素材の二重定義は避ける。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5265 語（+16）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,8 +39,10 @@

   1.3  "Dedicator" means each person who applies this Dedication, personally or
        through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
+       is the material to which that person has applied it. A person acts as
+       Dedicator only as to material to which that person applies this
+       Dedication. This Dedication operates severally. Failure of one
+       Dedicator's act does not affect
        another's. Neither succession to a Dedicator nor inclusion in Section 7.2
        makes a person a Dedicator.

```

OpenAI Codex (ChatGPT) · AI-generated

# §6.3　虚偽表示の判定を §5.4(b) と §6.3 で共有する

[1.8 試案 §6.3 L390–391](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L390-L391) ／ [OSD 4・9](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

here を §6.3 内だけと読むと、通知を残すことが虚偽でないという線引きが、§5.4(b) の義務にどこまで引き継がれるか争い得る。

## 原文と置換候補

> is no false statement or representation here.

↓

> is no false statement or representation for purposes of this Section or Section 5.4(b).

## 境界を分ける事例

- 改変したソースに元の著者表示を保持しただけの配布者に、§5.4(b) を使って一律の削除義務を課す根拠は生じない。
- 作者が新しい版を認定したと別途偽るなら、その積極的な表示についての禁止は残る。第三者の権利も変えない。

## 採用の代償と原文を残す理由

§5.4(b) の described in がすでに同じ判定を取り込むなら文言は増分だけになる。受け手は元の通知を使った積極的な詐称まで免れない。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5256 語（+7）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -387,8 +387,8 @@
   6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
        the Dedicator authored, endorsed, approved, sponsored or is associated
        with a work. Omitting attribution alone, or retaining a notice that
-       accompanied or was contained in the Work, is no false statement or
-       representation here.
+       accompanied or was contained in the Work, is no false statement or
+       representation for purposes of this Section or Section 5.4(b).

   6.4  This Dedication grants no permission under data protection law or under a
        right of privacy, publicity, or personality. For another person's
```

OpenAI Codex (ChatGPT) · AI-generated

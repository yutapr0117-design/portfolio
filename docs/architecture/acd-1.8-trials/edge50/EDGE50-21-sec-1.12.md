# §1.12　個別の請求項に分かれていない実用新案の照合単位を示す

[1.8 試案 §1.12](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L116-L117) · [新規基準 1・3](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

登録意匠には claim の読み替えがあるが実用新案にはない。保護対象を一括記述した証書を受け取ったと仮定すると、§1.7 と §2.3 の照合単位が決めにくい。

## Proposed reading

Supply a comparison unit only when separate claims are absent. Confirm a real use case with counsel before spending words on this fallback.

- 現行句　`a registered design, and the design that a registered design protects is its claim; "include"`
- 候補句　`a registered design. A registered design's claim is the design it protects. For a utility model without separate claims, the claim is the protected subject matter. The words "include"`

## 境界をどこに置くか

- 独立した請求項のない証書では実際に保護される対象を一単位として照合する。
- 請求項が複数ある証書は既存の項別のまま扱い、説明欄にしかない別の特徴を足さない。

**採否に伴う負担と反対理由**　実在法域でこの補助規則が要るかは未確認。該当証書を示せない場合は余分な語を増やさず留保する。対象を特定しても支配と侵害の要件は残る。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,263 語（+14）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -114,11 +114,12 @@
   1.12 The singular includes the plural and the reverse; "person" includes an
        entity, and so do "anyone", "everyone", "someone", and "whoever";
-       "patent" includes a utility model and a registered design, and the design
-       that a registered design protects is its claim; "include", "including",
-       and "in particular" are non-exhaustive. Laws include their amended and
-       replacement versions. In this Dedication, use of the Work or of a Result
-       includes every act that Section 2.2 or 2.3 names. A time stated by
-       reference to applying this Dedication is, as to any material, the time
-       the Dedicator applied it to that material.
+       "patent" includes a utility model and a registered design. A registered
+       design's claim is the design it protects. For a utility model without
+       separate claims, the claim is the protected subject matter. The words
+       "include", "including", and "in particular" are non-exhaustive. Laws
+       include their amended and replacement versions. In this Dedication, use
+       of the Work or of a Result includes every act that Section 2.2 or 2.3
+       names. A time stated by reference to applying this Dedication is, as to
+       any material, the time the Dedicator applied it to that material.
 
   1.13 "Covered Material" means the Work, anything derived from it, or any
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-21]

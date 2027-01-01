# §1.12 · 複数意匠の一括登録で対象ごとに請求項を判定する

ACD-EDIT18J-11 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) · [1.7 change 12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L121)

**Review question** ([New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process) · [New licence standard 5 · all applications](https://opensource.org/licenses/review-process))

仮に一つの登録が複数の意匠を保護する場合、単数の the design を登録全体で一つと読めば、使っていない図柄にまで特許許諾が及ぶように見える。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -115,4 +115,5 @@
        entity, and so do "anyone", "everyone", "someone", and "whoever";
-       "patent" includes a utility model and a registered design, and the design
-       that a registered design protects is its claim; "include", "including",
+       "patent" includes a utility model and a registered design, and each
+       distinct design protected by a design registration counts as a separate
+       claim; "include", "including",
        and "in particular" are non-exhaustive. Laws include their amended and
```

## Where the wording matters

- **Example.** Assume a registration covers three distinct icon designs. Only the second appears in the Work. Run the subject-matter and control tests for that design individually.
- **Control.** Three drawings of one icon from different angles do not establish three distinct designs.
- **Cost or residual risk.** A recipient loses a possible registration-wide reading. Which designs are distinct remains an external question.

## Effect to record if adopted

The claim analogy follows each distinct protected design, independently of the number of registration documents.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,252 (+3) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/11-design-bundle.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.

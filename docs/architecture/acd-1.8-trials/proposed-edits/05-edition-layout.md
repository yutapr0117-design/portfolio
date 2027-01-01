# §1.6 · 印刷されたソースの版面に対する権利を明示する

ACD-EDIT18J-05 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) · [1.7 change 6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L68)

**Review question** ([OSD 2](https://opensource.org/osd) · [New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process))

印刷物が編集元として流通する場合、コードの権利だけでなく献呈者が持つ版面の権利も読取りや複製に及び得る。列挙の外にある版面をどう扱うか。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -58,3 +58,4 @@
        later hold anywhere, whether or not presently known or subsisting. These
-       include copyright, rights in performances, recordings and broadcasts, sui
+       include copyright, rights in the typographical arrangement of published
+       editions, rights in performances, recordings and broadcasts, sui
        generis database rights, rights against unfair extraction, and any
```

## Where the wording matters

- **Example.** A publisher dedicates a printed programming manual including its layout. Assume the publisher holds a distinct right in the arrangement. Scanning the pages can invoke §2.2 for that right.
- **Control.** A programmer licenses only a source listing. A separate publisher's page layout remains outside the programmer's grant.
- **Cost or residual risk.** The publisher loses a possible argument for reserving layout rights. An editable source still has to be identified when assessing a distribution under OSD 2.

## Effect to record if adopted

Rights in a published edition's typographical arrangement are expressly included when the Dedicator holds them in the Work.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,257 (+8) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/05-edition-layout.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.

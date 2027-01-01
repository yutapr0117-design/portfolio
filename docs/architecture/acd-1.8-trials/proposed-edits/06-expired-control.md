# §1.7 · 所有歴のない特許で許諾権限が満了した後の分類を固定する

ACD-EDIT18J-06 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192) · [§7.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440) · [1.7 change 7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L72)

**Review question** ([New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process) · [OSD 7](https://opensource.org/osd))

他人の請求項を一時的に管理しただけの者について、管理を失った後も Patent Claim に残るか。存続を明記する文は所有歴だけを挙げている。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -72,5 +72,4 @@
        as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
-       remains a Patent Claim after the Dedicator ceases to own it, and a claim
+       to make as to it the covenant in Section 2.5. A Patent Claim remains one
+       after the Dedicator loses ownership or control, and a claim
        of a patent later granted on an application the Dedicator owned or
```

## Where the wording matters

- **Example.** A non-owner once able to grant the full §2.3 licence loses that authority. Classification persists for the Dedicator's covenant on a covered act.
- **Control.** A distributor that never owned or controlled the claim cannot qualify it by distributing the Work. Check enforcement power separately under §2.5(b).
- **Cost or residual risk.** A former controller remains exposed under its own covenant. This does not compel an unrelated owner to honour a defective grant.

## Effect to record if adopted

Retention of Patent Claim status extends expressly to loss of control without ownership.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,233 (-16) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/06-expired-control.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.

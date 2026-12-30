---
file: docs/architecture/acd-1.8-trials/CANDIDATE-9.1-RECIPIENT-SCOPE.md
audience: 5人合議、OSI license-review参加者、監査人、次のセッションの実装者
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt §9.1 / LICENSES/ACD-1.7.known-limits.md §2 item 24
---

# ACD-1.8 trial: scope “You” per recipient in Section 9.1

作成者: OpenAI Codex (ChatGPT) · AI-generated

## Status and boundary

これは Issue #24263 のための**合議用試作資料**である。ACD-1.8 の本文、凍結本文、SUBMISSION-TARGET、適用版、GATE の判定を変更しない。ここにある英文は採用済みの条文ではなく、5人が現行文・候補 A・候補 B・開示のみを比較するための材料である。法的レビューは受けていない。

基準は main `76e8a1d6036bba7dd9840e9aa2d8dd12dc8cd464` の試案（`ACD-1.8-DRAFT.txt` blob `83edc843d8471c10ea6ba5f6aa91bbb2bff12080`）である。OSI の新規ライセンス審査基準 3 が問題にする「明確性・曖昧性の実質的影響」を確認する材料として使うが、OSI の採否を予測しない。

## Exact current text

Current §9.1 says:

> As to Covered Material, this Dedication is to be construed to give the widest permission and impose the least obligation upon You that its words allow. For Covered Material, the reading giving You more prevails. No rule construing this Dedication against its drafter or construing grants narrowly against grantees applies. Section 9.1 does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator or as a person Section 7.2 binds.

The unresolved point is not whether “You” is a defined recipient. It is whether the comparison is made separately for each recipient, for all recipients of the same Covered Material together, or by an unstated priority between a recipient's permission and another person's obligation.

## Reproduction

Use one Covered Material containing A's received Work and B's Contribution.

| Actor | Role in the same facts | Result under reading X | Result under reading Y |
| --- | --- | --- | --- |
| A | recipient using and redistributing the Covered Material | wider permission for A; no new duty for A | narrower permission for A |
| B | contributor who is also a person Section 7.2 binds | B bears a wider reading of the §7.2 restriction | B bears a narrower reading of that restriction |
| Dedicator | person whose dedication and covenants are being construed | X may make the dedication operate more broadly | Y may preserve more of the Dedicator's position |

If §9.1 is recipient-specific, X can be selected for A while Y is selected for B. If it is collective, the text does not say whether A's permission, B's obligation, or the Dedicator's position controls the comparison. If “You” is read as the whole audience, the text does not state how incompatible effects are reconciled. This is the concrete ambiguity; it is not a claim that any court would adopt one reading.

## Candidate A — separate recipient protection

**Proposed addition after “For Covered Material, the reading giving You more prevails.”**

> For each person separately, and only in that person's capacity as a recipient of Covered Material, the reading giving that person more permission and imposing less obligation prevails. This rule does not choose a reading by comparing one person's benefit with another person's burden.

**Measured change:** +44 whitespace-delimited words in the proposed addition.

**Effect**

- A receives a clear recipient-specific comparison.
- B cannot invoke this sentence in B's capacity as a Dedicator or as a person Section 7.2 binds because the existing carve-out remains, but the phrase “recipient of Covered Material” could still require a person to have two capacities at once.
- The Dedicator's own benefit is not the comparison target.
- The conflict is exposed rather than silently settled: two persons could still rely on different readings.

**Counterexample:** A and B are both recipients, but the same sentence is a condition on B's §7.2 conduct and a permission for A's redistribution. Candidate A can preserve both readings, leaving a dispute about compatibility.

**Best case:** Only A is a recipient and no other person's duty changes. Candidate A removes the unnecessary collective reading without changing the result.

## Candidate B — one compatible reading for the same material

**Proposed replacement for the second sentence of §9.1:**

> For Covered Material, the reading that gives every recipient the widest permission and imposes on no person more obligation than another reading allowed by these words prevails; a benefit to one person does not by itself justify an additional obligation upon another.

**Measured change:** +33 whitespace-delimited words compared with the current second sentence.

**Effect**

- The comparison is collective and prevents A's benefit from being used alone to enlarge B's duty.
- The phrase “every recipient” could be too demanding where the text intentionally excludes a person in a Dedicator or §7.2 capacity.
- “Allowed by these words” preserves the construction rule but does not supply a missing governing law or forum.
- If no single reading satisfies both sides, the sentence could leave the court without a priority rule.

**Counterexample:** A's redistribution permission and B's §7.2 obligation are both expressly stated in different Sections. Candidate B might be read to erase an intentional obligation merely because another reading is more favorable to B.

**Best case:** Two readings differ only because one silently shifts an obligation from A to B. Candidate B rejects that shift and makes the conflict visible.

## Candidate C — no body change; disclose the unresolved interaction

Do not change §9.1. Add an English question and a known-limit entry stating:

> Section 9.1 does not state whether “the reading giving You more” is chosen separately for each recipient of the same Covered Material or by a single comparison for all recipients. It therefore does not, by itself, resolve a conflict in which one reading gives A more permission but gives B a wider obligation.

**Measured change:** +53 whitespace-delimited words in the disclosure sentence.

**Effect**

- No new operative rule is presented as settled.
- Reviewers can reproduce the exact boundary and compare it with approved licences.
- The material weakness remains in the working text and may still be a new-license clarity objection.
- This is the least likely option to create an unintended new obligation, but it does not cure the ambiguity.

## OSD and review impact

On the present reading, the ambiguity does not by itself remove redistribution, modification, or access rights listed in OSD 1, 3, or 7. It can nevertheless affect the practical scope of a permission and a covenant, which is a separate clarity question under the OSI review process. The analysis must not claim that OSD compliance follows from §9.1, or that an OSD criterion is violated, without a legal and textual review of the particular reading.

The comparison must also keep these boundaries:

1. Section 8 is expressly outside §9.1.
2. A person acting as a Dedicator or as a person Section 7.2 binds is outside the benefit carve-out.
3. Section 9.2 concerns invalidity and reformation in a jurisdiction; it is not a rule for choosing between two valid readings before that question.
4. Section 2.7 keeps the copyright and related permissions separate from whether surrender has effect; it does not answer which recipient controls the §9.1 comparison.

## Decision request for the five-person review

1. Is the reproduction a real ambiguity in the current 1.8 trial, or does “You” already require a person-by-person reading?
2. If it is real, does Candidate A create incompatible simultaneous readings?
3. Does Candidate B accidentally weaken an expressly intended §7.2 obligation?
4. Is Candidate C sufficient disclosure for this iteration, with a body amendment deferred?
5. If a body amendment is preferred, should it be a short per-recipient rule, a collective compatibility rule, or a different formulation?

No candidate is marked “adopted” here. The chosen option must be reflected separately in the 1.8 changelist and the relevant known-limits counts after the five-person decision.

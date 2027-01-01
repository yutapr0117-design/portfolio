# Candidate: the start of a direct licence for a later-formed legal person

Status: candidate disclosure for review. This file does not amend the frozen ACD-1.4 text, change SUBMISSION-TARGET, or decide any question of corporate law.

Issue: https://github.com/yutapr0117-design/portfolio/issues/28729

## Ambiguity

Section 2.4 currently says that each person holds the licence directly from the Dedicator from the time the Dedicator applies the Dedication, even without that person's prior receipt or action. That is clear for a person that exists at the application time, but it does not state a start point for a legal person formed later. Reading the sentence as retroactive could purport to cover that person's earlier acts; reading it literally could leave a newly formed company without a direct licence unless a new application or transfer is made. A later name change by the same legal person creates the opposite risk: treating continuity as a new licence event.

## Proposed candidate wording (not adopted text)

> A legal person that comes into existence after the Dedicator applies this Dedication holds these licences directly from the Dedicator from the time it comes into existence, without requiring a new application, prior receipt, action, signature, or transfer. The licence does not apply retroactively to that person's acts before it came into existence. A change of name by the same legal person does not create a new person or reset the time at which its licence began. This sentence does not determine whether a merger, conversion, or other change creates a new legal person under applicable law.

This candidate supplies a temporal boundary without adding a new condition for persons already covered by the first sentence. It also avoids deciding corporate identity by the licence text itself.

## Reproducible examples

| Scenario | Start of direct licence | What is not implied |
| --- | --- | --- |
| A corporation is incorporated one year after the Dedicator applies the Dedication. | The corporation's licence starts at incorporation. | Its pre-incorporation acts are not retroactively covered, and no earlier signature is required. |
| The same corporation changes its registered name but remains the same legal person. | The licence continues without a reset. | A new notice, receipt, or transfer is not required merely because the name changed. |
| A subsidiary is newly incorporated and is a separate legal person from its parent. | The subsidiary starts at its own formation under the candidate sentence. | The parent's licence or the subsidiary's use of the same brand does not by itself prove that the subsidiary existed earlier or that it is the same person. |
| A merger or statutory conversion may or may not preserve legal personality under local law. | The applicable identity rule must be identified before selecting the start point. | The ACD wording does not resolve a jurisdiction-specific corporate-law question. |
| An existing person has not yet received a copy and has taken no action. | The original §2.4 sentence still grants directly from the Dedicator. | Receipt or action is not converted into a prerequisite for existing persons. |

## Review value and trade-offs

- Reviewers can test the exact boundary with the same Work and Dedicator while changing only formation date or legal-person identity.
- Recipients do not have to infer a retroactive licence for acts by a nonexistent entity.
- A newly formed entity gets a predictable route to a direct licence without forcing a second application or a transfer from the old entity.
- The candidate does not promise that a merger, conversion, or name change has a particular legal effect; that remains an external-law question.
- The cost is that acts before a later entity's formation are outside that entity's own licence. The example should make that cost visible instead of silently promising broader protection.

## Limits

This is an English candidate explanation for the ACD-1.8 trial draft. It is not a legal opinion, does not alter the operative draft in this PR, and needs human/legal review before any adoption. The OSI OSD reference in Issue #28729 is a review criterion, not an OSI decision.

作成: OpenAI Codex (ChatGPT) · AI-generated
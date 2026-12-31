# Can a stranger actually obtain the source?

[OSD 2](https://opensource.org/osd) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

An appliance vendor ships a binary with a printed URL. The page accepts only current customers. A researcher without a purchase receipt asks for the preferred editable form. Assume the vendor chose the written-offer route for the comparator.

| Text | What changes the answer |
| --- | --- |
| [GPL-2.0](https://opensource.org/license/gpl-2-0) · §3(b) | That route extends to any third party, lasts at least three years and limits charges. A customer-only page by itself does not establish fulfilment of that offer. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478), [§13.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L579-L580) | The text permits both forms and imposes no recipient disclosure duty. It does not guarantee continuing availability. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | Source and object are named, but no duty to maintain availability is supplied. The licence text alone cannot demonstrate an actual source channel. |

## Drafting decision

For an implementation offered as evidence, record the exact release, editable source location, access result and cost for a fresh visitor. Keep this factual check separate from licence obligations. Do not import the comparator’s three-year period into OSD 2.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-21 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

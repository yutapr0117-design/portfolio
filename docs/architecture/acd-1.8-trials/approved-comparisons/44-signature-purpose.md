# Must a mirror preserve a verifiably signed statement?

[OSD 7](https://opensource.org/osd) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

A publisher makes a signed source release. An archive republishes its contents in a different container without the signed licence statement. Assume the original application is established independently.

| Text | What changes the answer |
| --- | --- |
| [AAL](https://opensource.org/license/aal) · Source condition 1 | For source redistribution the attribution rule calls for prominent display of the specified signed text in verifiable form. A mere change of container does not answer whether that text is present. |
| ACD 1.4 · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152), [§16.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) | A qualifying identifier suffices for notice and users need no act of acceptance. |
| ACD 1.8 trial · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558), [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | The publisher’s adoption of a notice as signature and the submitter’s adoption of submission records concern those actors. A recipient need not reproduce notices. |

## Drafting decision

Keep the signature provisions adjacent to the relevant acts. Explain their legal-formality aim without claiming any technical authentication result. Preserving evidence is helpful even where the mirror has no ACD duty to carry it.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-44 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

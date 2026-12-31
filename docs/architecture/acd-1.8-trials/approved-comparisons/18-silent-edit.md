# Is a silent source edit a false credit?

[OSD 4](https://opensource.org/osd) · [New licence standard 3](https://opensource.org/licenses/review-process)

## Test case

A fork fixes one defect and distributes the changed source without a change label. Compare a fork that actively says the upstream author wrote the fix.

| Text | What changes the answer |
| --- | --- |
| [Zlib](https://opensource.org/license/zlib) · Restrictions 1–2 | Altered source must be plainly marked. Misstating origin is separately prohibited. Silence about a change can matter without a false credit. |
| ACD 1.4 · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478), [§11.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L511-L517) | An ordinary recipient need not state changes. A false attribution to the Dedicator is outside §11.3’s protection. |
| ACD 1.8 trial · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) | No change log is demanded. False claims of authorship by the Dedicator are carved out of the specified promises and consent. |

## Drafting decision

Keep the named limits in §6.3. Avoid describing every failure to mark changes as misrepresentation. The narrower approach leaves downstream maintainers with less provenance information when they investigate a bug.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-18 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

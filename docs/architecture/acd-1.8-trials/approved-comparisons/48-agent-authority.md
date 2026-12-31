# May a build operator dedicate its client’s changes?

[OSD 5](https://opensource.org/osd) · [New licence standard 3](https://opensource.org/licenses/review-process)

## Test case

A contractor has authority to compile the client’s code but no authority to publish it. A build agent adds a licence notice and sends the artifact to a public registry. Compare an expressly authorised release.

| Text | What changes the answer |
| --- | --- |
| [Python-2.0.1](https://opensource.org/license/python-2-0-1) · PSF agreement §7 | The PSF agreement explicitly disclaims creation of agency, partnership and joint venture. Its statement concerns the parties to that agreement and does not settle the contractor’s mandate. |
| ACD 1.4 · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L102-L107), [§2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L184-L188) | Extending an exercised permission to the operator and principal does not supply missing rights in a client’s changes. |
| ACD 1.8 trial · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45), [§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) | Receiving permission through automated use is distinct from authority to apply the dedication. A public notice alone does not supply the client’s authorisation. |

## Drafting decision

Keep the authority phrase even if the definition of the automated user is shortened. For release records, distinguish permission to operate the tool from evidence of authority to publish particular material. No general agency conclusion follows.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-48 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

# Can a university license a colleague’s invention?

[New licence standard 1](https://opensource.org/licenses/review-process) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

An authorised university release contains an employee’s code implementing a different employee’s invention. The university owns the claim and the funding agreement permits the grant. Assume an individual employee contribution for the comparator.

| Text | What changes the answer |
| --- | --- |
| [ECL-2.0](https://opensource.org/license/ecl-2-0) · §3, institutional limitation | The employee provision adds an author–inventor identity requirement alongside institutional power under funding agreements. Permission under the agreement alone does not satisfy both. |
| ACD 1.4 · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L84-L89), [§8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) | Ask who applied ACD and who owns or controls the claim. There is no express requirement that the author also invented it. |
| ACD 1.8 trial · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45), [§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77), [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181), [§2.5(b)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L210-L221) | A grant requires control even for an owner. The institution must actually apply through authority. Employment alone does not do that. |

## Drafting decision

Keep control separate from inventor identity in the draft. If the funding agreement forbids a grant, do not reassure users on ownership alone. Check the distinct non-assertion promise before advising a research institution on exposure.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-09 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

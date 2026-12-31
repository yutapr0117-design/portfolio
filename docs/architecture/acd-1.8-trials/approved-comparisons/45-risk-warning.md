# Can a warning become a field restriction?

[OSD 6](https://opensource.org/osd) · [New licence standard 4](https://opensource.org/licenses/review-process)

## Test case

A simulation library carries a warning that it was never evaluated for safety-critical use. Compare an attached statement purporting to forbid a whole industry from using it. No claim is made about fitness.

| Text | What changes the answer |
| --- | --- |
| [NIST-Software](https://opensource.org/license/nist-software) · Risk and suitability paragraph | The text allocates suitability decisions and includes an intended-use warning. That phrasing deserves analysis before classifying it as a legal prohibition. |
| ACD 1.4 · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L234-L240), [§10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L480-L485), [§13.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L569-L572) | The licence disclaims fitness, excludes field conditions and treats preferences as requests. |
| ACD 1.8 trial · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§4.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | The field rule and the treatment of expectations remain distinct from the warranty disclaimer. A separate restriction cannot simply be relabelled a warning. |

## Drafting decision

Keep suitability information factual and outside the grant. Do not count the comparator as proof that field bans are acceptable. A permission to use software has no bearing on whether it is safe to deploy.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-45 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

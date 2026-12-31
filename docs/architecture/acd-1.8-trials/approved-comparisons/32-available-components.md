# Does a purchasable component make a release reproducible?

[OSD 2](https://opensource.org/osd) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

A board design includes a stocked module. The builder omits the module source and the configuration information needed to use it. Assume the module otherwise qualifies as an Available Component.

| Text | What changes the answer |
| --- | --- |
| [CERN-OHL-S-2.0](https://opensource.org/license/cern-ohl-s-2-0) · §§1.7–1.8 and 4 | Even if component source can be omitted, the Complete Source exception still requires sufficient information to make or obtain and use that component. The product route includes delivery or location of source. |
| ACD 1.4 · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L184-L188), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | ACD does not impose recipient disclosure of component source. It also cannot give rights the Dedicator lacks. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) | The licence reaches rights within its scope, with a ceiling on licensed-in rights. A component’s availability is no substitute for a grant or instructions. |

## Drafting decision

Separate a bill of materials from evidence that a recipient can rebuild the project. ACD avoids that delivery burden and therefore cannot promise the corresponding reproducibility benefit. Prefer a software example with independently accessible build inputs.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-32 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

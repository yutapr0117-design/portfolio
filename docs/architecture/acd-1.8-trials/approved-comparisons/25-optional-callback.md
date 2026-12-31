# Must an extracted library still do useful work?

[OSD 8](https://opensource.org/osd) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

A modified numerical library looks up a host-supplied logging function outside the arguments of the call. Without it, arithmetic remains meaningful. Compare a logger passed as an explicit argument.

| Text | What changes the answer |
| --- | --- |
| [LGPL-2.1](https://opensource.org/license/lgpl-2-1) · §2(d) | For the specified external dependency the modifier must make a good-faith effort to preserve meaningful operation when the host supplies nothing. Invocation arguments are expressly distinguished. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§13.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L579-L580) | Study and adaptation are permitted. No comparable engineering effort is specified for the modifier. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | The source and object grant does not promise a functioning standalone component. The warranty clause cannot establish technical independence. |

## Drafting decision

Test rights after extraction separately from runtime dependencies. Keep a small example showing that identical permissions can coexist with a nonfunctional standalone build. A fallback logger is a design choice for ACD users.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-25 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

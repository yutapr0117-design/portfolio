# What travels with code lifted from a specification?

[OSD 8](https://opensource.org/osd) · [New licence standard 8](https://opensource.org/licenses/review-process)

## Test case

A specification contains two marked code blocks and prose owned by a different party. Only one block bears the publisher’s licence notice with explicit boundaries. An implementer extracts it and a paragraph.

| Text | What changes the answer |
| --- | --- |
| [W3C-20150513](https://opensource.org/license/w3c-20150513) · License, copies of portions | The software-and-document instrument already contemplates copying portions and lists notices for those copies. That breadth does not prove the publisher licensed neighbouring prose. |
| ACD 1.4 · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L79-L82), [§2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141), [§16.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) | The notice can delimit part of a file. Each separable part of what was dedicated stays within scope. |
| ACD 1.8 trial · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558), [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619) | The notice points to identified material. The exclusion of the Dedication’s own text is distinct from the scope of ordinary technical documentation. |

## Drafting decision

Retain the marker rule and avoid claiming that mixed documentation is novel. A test fixture should put the paragraph immediately outside the markers. Extending rights to it requires evidence beyond the presence of an example in the same file.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-46 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

# What changes if an embedded interpreter gets a console?

[OSD 10](https://opensource.org/osd) · [New licence standard 5](https://opensource.org/licenses/review-process)

## Test case

A vendor embeds an interpreter in a desktop editor. One build runs fixed formatting scripts only. The other exposes an interactive console directly to the interpreter. Keep the underlying package identical.

| Text | What changes the answer |
| --- | --- |
| [Artistic-2.0](https://opensource.org/license/artistic-2-0) · §§8–9 | The particular unrestricted distribution route in §8 depends on lack of a direct interface. Other routes must be checked if the console is exposed. Mere extensions receive separate treatment. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L234-L240) | The permission to adapt and distribute is independent of technology. There is no console-specific exception. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | The form of interface does not limit the ordinary grant. Exposing a console does not itself dedicate the surrounding editor. |

## Drafting decision

Use the console to test technological neutrality. Do not turn loss of a special distribution route into an assertion of outright prohibition. Also check the licence of scripts delivered with the console.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-27 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

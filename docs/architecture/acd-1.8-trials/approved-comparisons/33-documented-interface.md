# What does documenting an interface change?

[OSD 9](https://opensource.org/osd) · [New licence standard 5](https://opensource.org/licenses/review-process)

## Test case

An independent plug-in connects only through an interface described in the covered design. Remove the description while holding code and actual use fixed. Assume a claim requiring the combination.

| Text | What changes the answer |
| --- | --- |
| [CERN-OHL-W-2.0](https://opensource.org/license/cern-ohl-w-2-0) · §§1.8, 3.3 and 4.2 | Documentation is part of the External Material definition. If the other tests are met, the source of that material can be left out of the product’s Complete Source under §4.2. |
| ACD 1.4 · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | No corresponding source perimeter is imposed. Patent scope asks about causation by the supplied subject matter. |
| ACD 1.8 trial · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181), [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295), [§6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) | Documentation can support a combination under §2.3(a) even though disclosure duties do not arise. Design or reasonable expectation may still suffice when documentation is removed. |

## Drafting decision

Avoid using one documented-interface flag for both inquiries. A change relevant to source exclusion in the comparator may support patent inclusion under the draft. Neither conclusion licenses third-party plug-in code.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-33 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

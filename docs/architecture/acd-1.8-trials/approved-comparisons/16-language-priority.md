# Can a translated copy change the controlling language?

[New licence standard 4](https://opensource.org/licenses/review-process) · [New licence standard 8](https://opensource.org/licenses/review-process)

## Test case

An organisation publishes parallel Chinese and English texts. A translation changes the scope of a permission. The distributor wants to retain the official licence name.

| Text | What changes the answer |
| --- | --- |
| [MulanPSL-2.0](https://opensource.org/license/mulanpsl-2-0) · §6, Language | Both languages have legal effect under the instrument. The Chinese version controls divergence. |
| ACD 1.4 · [§15.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L618-L620), [§16.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L669-L689) | English controls. Identifying a translation and stating English precedence allows it to use the protected name under the translation rule. |
| ACD 1.8 trial · [§9.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503), [§10.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L610), [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619) | The precedence rule and the conditions for treating a translation as unmodified sit in separate clauses. The latter concern the document. |

## Drafting decision

Keep a precedence statement visible in translated copies. Removing that statement raises a naming problem even if the wording is accurate. No translation of an explanatory page should be presented as a second authoritative ACD text.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-16 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

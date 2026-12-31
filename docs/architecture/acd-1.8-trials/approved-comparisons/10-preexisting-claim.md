# What if the upstream program already practised the claim?

[New licence standard 3](https://opensource.org/licenses/review-process) · [New licence standard 5](https://opensource.org/licenses/review-process)

## Test case

A contributor owns a claim practised by the existing scheduler. The only patch changes a help string. Removing it leaves the same allegedly infringing operation. Assume the author dedicates only that patch.

| Text | What changes the answer |
| --- | --- |
| [MPL-2.0](https://opensource.org/license/mpl-2-0) · §§1.2, 2.1(b), 2.3(b) | The patent limitations expressly exclude claims infringed by Covered Software without that contributor’s contributions. |
| ACD 1.4 · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | The person dedicates the Contribution. An unchanged scheduler supplies no causal role for the help string under the ordinary grant. |
| ACD 1.8 trial · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45), [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181), [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | The combination snapshot identifies a possible context. It does not dispense with causation by subject matter in that contributor’s Work. |

## Drafting decision

Add a removal check to the comparison of patent grants. Evidence that the same operation persists weighs against relying on this contributor. A patch adding a second implementation needs its own analysis even if the old one still runs.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-10 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

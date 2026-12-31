# Will the program load a compatible replacement?

[OSD 3](https://opensource.org/osd) · [OSD 9](https://opensource.org/osd)

## Test case

A desktop application loads a shared library but rejects every build except the supplier’s own. The application vendor is an independent recipient. Compare a loader accepting a modified interface-compatible build.

| Text | What changes the answer |
| --- | --- |
| [LGPL-3.0](https://opensource.org/license/lgpl-3-0) · §4(d), Combined Works | The shared-library route requires a suitable mechanism that operates with a compatible modification. The alternative route supplies material for recombination or relinking. Other conditions still apply. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255) | A user can modify the Work. Distribution flexibility does not require the independent application to load a replacement. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) | The ordinary recipient can choose terms for its own distribution. The application need not supply relinking material merely because it includes the library. |

## Drafting decision

Do not present ACD as a replacement guarantee. If user substitution is the procurement requirement, the comparator may fit better. Reassess separate covenants if the upstream Dedicator itself controls the loader.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-24 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

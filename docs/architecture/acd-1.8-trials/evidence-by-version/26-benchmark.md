# Test evaluation without importing a feature

[New licence standard 3](https://opensource.org/licenses/review-process) · ACD-TRIAD-26 · Internal comparison at `cf5664b5e4`

A model already implements a patented function. An evaluation set is later used only to score it. The set contains an explanation of the function but no changes flow into the model.

- [1.4/8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425) · [1.4/1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L109-L115) **target** `a feature that the Work teaches or embodies` — The deeming language may matter even without learning. First ask whether the pre-existing model resulted from processing at all.
- [1.6/1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L100-L104) · [1.6/1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L94-L98) **applied** `evaluate, align, distil` — Evaluation counts as processing. That does not automatically make the pre-existing model a Result.
- [1.8/2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8/1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) **trial** `as to Computational Use or a Result` — Distinguish use during evaluation, the resulting score and future sales of the unchanged model. Only the first two have an obvious processing link.

**Editorial decision**  Do not use later model sales as the positive gap example. Ask counsel whether the evaluation act itself exercises the relevant claim and how the teaching limb affects it.

**Counterexample**  If scoring selects a new ensemble that embodies the function, evaluate that ensemble separately. Its identity and origin differ from the unchanged candidate.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.

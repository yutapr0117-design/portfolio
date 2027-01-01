# Separate product packaging from a changed patent combination

[OSD 8](https://opensource.org/osd) · ACD-TRIAD-19 · Internal comparison at `cf5664b5e4`

A plugin is extracted from a suite and run with a replacement host. The relevant patent claim requires an interaction between plugin and host. Assume the Dedicator controls it.

- [1.4/2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141) · [1.4/8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) **target** `every separable part` — The part remains in scope. The patent test asks what subject matter caused infringement and has no explicit host list.
- [1.6/2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L173-L198) · [1.6/1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L48-L50) **applied** `designed, documented, or reasonably expected` — The combination language concerns the actual interaction. The suite name does not resolve it.
- [1.8/2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8/1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [1.8/2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) **trial** `alone or combined with material` — Keep the covered plugin fixed. A different host may change which claim is practised or how the combination qualifies.

**Editorial decision**  Use two controls for OSD 8. First remove packaging while keeping the host. Then replace the host and evaluate claim scope separately. Report any uncertainty in the second step.

**Counterexample**  A new box label with identical binaries and interaction changes neither causal subject matter nor the technical combination.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.

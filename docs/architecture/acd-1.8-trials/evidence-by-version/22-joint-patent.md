# Distinguish a joint owner’s covenant from a patent licence

[New licence standard 7](https://opensource.org/licenses/review-process) · ACD-TRIAD-22 · Internal comparison at `cf5664b5e4`

Two companies jointly hold a relevant claim. Only A dedicates the code. Assume A cannot grant the full licence without B’s consent and B refuses. No conclusion about any default national rule is needed.

- [1.4/8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) · [1.4/8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) · [1.4/8.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L435-L443) **target** `owned or controlled` — Ownership is an express alternative. The wording does not establish that A can deliver an effective grant against B.
- [1.6/1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L81-L92) · [1.6/2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L173-L198) · [1.6/2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L209-L248) **applied** `solely or jointly` — A jointly owned claim is in the definition. The grant still requires control and the covenant has its own test.
- [1.8/2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) · [1.8/2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8/1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) **trial** `whether or not the Dedicator controls it` — A may promise restraint on a qualifying claim even where the grant cannot pass the control test.

**Editorial decision**  Use three fields for the gap comparison — defined claim, effective authority for the grant and restraint by A. Leave B’s position unresolved. A covenant alone cannot establish the claimed licence gap.

**Counterexample**  With B’s effective consent to the full terms and all control requirements met, reconsider the grant without changing the feature or the joint ownership.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.

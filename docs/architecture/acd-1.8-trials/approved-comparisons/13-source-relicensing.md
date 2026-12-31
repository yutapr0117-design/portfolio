# Can an integrator put source under different terms?

[OSD 3](https://opensource.org/osd) · [OSD 7](https://opensource.org/osd)

## Test case

An integrator who is only a recipient ships source under its house terms. It later ships just the compiled artifact. No separate rights are assumed in third-party dependencies.

| Text | What changes the answer |
| --- | --- |
| [MS-PL](https://opensource.org/license/ms-pl) · §3(D) | Source distribution remains under MS-PL with a complete copy. Compiled distribution can use a compliant licence. Different forms change the test. |
| ACD 1.4 · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255), [§4.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L257-L263) | Recipients can choose other terms. The original grant continues independently for the downstream user. |
| ACD 1.8 trial · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295), [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) | The distributor can choose incompatible terms for what it gives. A party also acting as Dedicator must check §5 separately. |

## Drafting decision

Retain both sentences of §4.3 concerning the two grants. Saying simply that recipients may relicense conceals the downstream right that survives. A condition imposed by an independent contract still needs separate analysis.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-13 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

# What changes when a hosted service modifies its engine?

[OSD 6](https://opensource.org/osd) · [OSD 10](https://opensource.org/osd)

## Test case

An operator alters a search engine and users interact with it remotely. First the browser receives only independent query counts. Then it receives a copy of the engine for local execution.

| Text | What changes the answer |
| --- | --- |
| [AGPL-3.0](https://opensource.org/license/agpl-3-0) · §13, Remote Network Interaction | The modified version supporting remote interaction must prominently offer its Corresponding Source to those users under §13. Delivery of the program is not the trigger in that sentence. |
| ACD 1.4 · [§5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | There is no recipient source condition. The service qualification to the Dedicator’s covenant depends on whether a copy is supplied. |
| ACD 1.8 trial · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357), [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370) | Examine terms on the service separately from terms on supplied copies. The special treatment of acquisition rate does not create a source offer. |

## Drafting decision

Keep the copy boundary visible. Running an unchanged service weakens the specific §13 comparison. Delivering a browser copy can change the ACD covenant analysis without creating a network copyleft rule.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-23 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

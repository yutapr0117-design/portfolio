# Can a second buyer rely on a promise without receiving code?

[OSD 7](https://opensource.org/osd) · [New licence standard 3](https://opensource.org/licenses/review-process)

## Test case

A factory uses a control program. A dealer resells an intermediate part to a buyer who receives no program, data or drawings. Assume first that making it was an act described by the patent clause, then remove that premise. The upstream manufacturing question is discussed separately in [#25138](https://github.com/yutapr0117-design/portfolio/pull/25138).

| Text | What changes the answer |
| --- | --- |
| [CERN-OHL-P-2.0](https://opensource.org/license/cern-ohl-p-2-0) · §§1.4, 4 and 6.1 | The Product definition includes intermediate objects. Access to applicable notices for a Product and a claim-specific patent licence address different questions. Neither alone settles who may invoke an ACD promise. |
| ACD 1.4 · [§5.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L324-L329), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395), [§8.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L435-L443) | The beneficiary language focuses on You and direct or indirect recipients of the Work. Check that status separately for a buyer who never receives the program. |
| ACD 1.8 trial · [§7.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438), [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181), [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) | Section 7.4 expressly includes indirect acquirers of things made by a described act. This route turns on the manufacturing premise and remains subject to law. It is distinct from receiving Covered Material. |

## Drafting decision

Keep the indirect-acquirer route visible even if the maker’s permission has already been analysed. Do not promise a remedy to every hardware buyer. If the act falls outside §2.3, test the alternative Covered Material route independently. Beneficiary status cannot enlarge a claim’s scope.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-31 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

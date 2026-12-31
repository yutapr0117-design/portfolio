# Does a generated lookup table carry a notice?

[OSD 3](https://opensource.org/osd) · [New licence standard 7](https://opensource.org/licenses/review-process)

## Test case

An exporter emits a complete copy of a protected source table alongside statistics. A second mode emits only independent counts. Assume the counts contain no protected expression.

| Text | What changes the answer |
| --- | --- |
| [MIT](https://opensource.org/license/mit) · Notice condition | Copies or substantial portions carry a copyright and permission notice. The copied table supplies the premise. Counts alone do not establish it. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | A recipient may redistribute an adaptation without carrying a notice under ACD. |
| ACD 1.8 trial · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | A copy inside a Result remains a copy. The recipient still has no ACD notice duty for it. |

## Drafting decision

Use the copied-table mode to explain a real compliance difference. Drop the assertion that every output needs a notice under MIT. Neither licence resolves the factual question of substantial copying or clears other tables in the export.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-04 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

# Must the modifier identify herself in every change?

[OSD 5](https://opensource.org/osd) · [New licence standard 6](https://opensource.org/licenses/review-process)

## Test case

A pseudonymous maintainer distributes her own modifications. In a second release she acts as Dedicator and includes another person’s explicitly excluded patch.

| Text | What changes the answer |
| --- | --- |
| [CDDL-1.0](https://opensource.org/license/cddl-1-0) · §3.3, Required Notices | Each Modification must carry a notice identifying its contributor. That wording alone does not settle whether a pseudonym suffices. |
| ACD 1.4 · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478), [§2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) | Ordinary recipients need not state changes. A Dedicator including excluded material has a separate identification undertaking. |
| ACD 1.8 trial · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | The undertaking can include identifying affected persons where only some are excluded. It permits submission identifiers and protects undisclosed identities. |

## Drafting decision

Preserve the limitation on public identification. Avoid promising absolute anonymity or imposing per-change authorship metadata on every redistributor. Record the excluded material even if a submitter cannot be named.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-15 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

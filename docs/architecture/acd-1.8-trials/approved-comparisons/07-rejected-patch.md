# A patch never lands. Which code supplies the combination?

[New licence standard 2](https://opensource.org/licenses/review-process) · [New licence standard 3](https://opensource.org/licenses/review-process)

## Test case

An author knowingly submits a non-confidential patch under a clear patent notice and does not opt out. Only the patch combined with the target program at submission practises a controlled claim. The maintainer rejects it.

| Text | What changes the answer |
| --- | --- |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) · Patent grant (a) and (b) | The addition-time combination route requires an addition. A claim necessarily infringed by the contribution alone would be a different case. |
| ACD 1.4 · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L121-L128), [§2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182), [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | An intentional submission may make the author a Dedicator. The supplied-subject-matter test has no express never-included snapshot. |
| ACD 1.8 trial · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112), [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592), [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | For an application solely through §10.4, §2.3(a) uses the target at submission if inclusion never occurs. Control and causation remain necessary. |

## Drafting decision

Flag the exposure of unsuccessful submitters before soliciting patches. If the intent is to wait for acceptance, changing only the definition of the target would leave the application trigger intact. Retaining the rule gives early testers a clearer reference point.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-07 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

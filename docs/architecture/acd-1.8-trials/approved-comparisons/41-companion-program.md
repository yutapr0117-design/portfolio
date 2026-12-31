# Does the companion program actually use the database?

[OSD 9](https://opensource.org/osd) · [New licence standard 5](https://opensource.org/licenses/review-process)

## Test case

An installer bundles a database with an unrelated clock and a reporting application that calls the database. Assume all are ordinary application modules. Disable only the reporting application’s use of the database.

| Text | What changes the answer |
| --- | --- |
| [Sleepycat](https://opensource.org/license/sleepycat) · DB terms, third redistribution condition | The source information requirement addresses DB and accompanying software that uses it. The unrelated clock is a control. A separate exclusion addresses typical operating-system components. |
| ACD 1.4 · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | Recipients can distribute collections on terms of their choice with no ACD source condition. |
| ACD 1.8 trial · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) | Choosing distribution terms for a collection does not impose disclosure on the independent companion. Third-party obligations still have their own source. |

## Drafting decision

Test the dependency separately from proximity on a medium. Avoid claiming that every application in the installer must disclose its source under the comparator. This is a scope comparison, not a ruling on another licence’s OSD status.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-41 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

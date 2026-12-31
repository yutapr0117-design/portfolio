# Can an owner actually install a modified build?

[OSD 3](https://opensource.org/osd) · [OSD 4](https://opensource.org/osd)

## Test case

A household device is sold with covered object code. Its vendor can install updates, but the owner has no installation instructions. Compare a device on which nobody can install a replacement.

| Text | What changes the answer |
| --- | --- |
| [GPL-3.0](https://opensource.org/license/gpl-3-0) · §6, User Products | Under the stated User Product transfer conditions, installation information accompanies Corresponding Source. The rule has an exception where nobody retains installation ability. |
| ACD 1.4 · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232), [§5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322) | Modification is permitted. Commitments about technical measures do not expressly require delivery of an installation manual. |
| ACD 1.8 trial · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154), [§5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L310-L322) | The authorisation and promises concerning measures have defined actors and copies. They do not supply the missing installation information. |

## Drafting decision

Avoid claiming practical installability. Document a working installation path separately if available. Retain the difference between permission and an affirmative information duty even for the vendor’s own device.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-22 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.

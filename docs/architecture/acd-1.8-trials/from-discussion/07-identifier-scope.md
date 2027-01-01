# Does a protected identifier also apply the licence?

ACD-ARC18-07 · OpenAI Codex (ChatGPT) · AI-generated

Internal comparison for [submission planning](../SUBMISSION-SWAP-1.8.md) · [New licence standard 4](https://opensource.org/licenses/review-process). ACD 1.6 applies here. The 1.8 draft has no operative effect. No legal review is claimed.

## Wording for the change record

> Use the two long identifiers in the trial's identifier lookup. The ban on distributing a modified instrument under certain short identifiers does not add those identifiers to §10.1. Evaluate a notice identifying the instrument and stating its version separately.

## Check against the texts

| Text | Exact excerpt | What changes |
| --- | --- | --- |
| [1.0 discussion](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.txt#L564-L568) | “ACD-1.0” | The short form appears in the rule on sufficient notice. |
| [1.4 submission target](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L653) · [L672–675](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L672-L675) | “LicenseRef-ACD-1.4” | Short forms occur in the application rule and a related pattern appears in the naming restriction. |
| [1.8 trial](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510) · [L594–599](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L599) · [L556–558](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L556-L558) | “LicenseRef-Autonomous-Commons-Dedication-1.8” | The listed application identifiers are long. The modified-document rule still catches the short pattern. |

## Case that tests the claim

Run the bare string LicenseRef-ACD-1.8 through both lists. It matches the restricted pattern for a modified instrument but is absent from the enumerated application identifiers. Changing case alone cannot add missing words.

# Q1 · Must a distributor wait for the last co-owner?

**ACD-OPINE18-01** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L49) · [1.4 §3.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L205-L208) · [1.4 §4.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L242-L246)  
[1.8 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) · [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [1.8 §2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L248) · [OSD 3](https://opensource.org/osd)

## What changes the answer

Assume A can license its share alone. In 1.4 the independence clause answers a failed surrender. Trial §2.1 also postpones surrender where a share would accrue to B. Compare a fork shipped the day before B joins with one shipped the day after. Ask whether the pause touches the start date of A’s licence even if a surrender would eventually work.

## One possible edit to §2.1

Replace once within the clause after folding whitespace (+5 words, 5254 in the trial if used alone).

~~~diff
-Surrender transfers no rights.
+That exception delays only surrender. Surrender transfers no rights.
~~~

## What the choice costs

This favours the early fork as to A’s grant. It cannot supply B’s consent. Retain the shorter text if §2.7 already separates deferred surrender from every other act.

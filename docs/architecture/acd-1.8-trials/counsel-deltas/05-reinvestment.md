# Q1 · Does a new investment restart the licence for the entire database?

**ACD-OPINE18-05** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L194) · [1.4 §4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L222-L224) · [1.4 §7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L380-L383)  
[1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [1.8 §1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · [1.8 §1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [New licences · scope](https://opensource.org/licenses/review-process)

## What changes the answer

Keep the original rows fixed. In one case assume the original right revives. In the other assume investment produces a distinct right covering a larger compilation. Trial §2.4 replaces perpetual language with the term of each right. Ask whether reuse of the original rows depends on which characterization wins.

## One possible edit to §2.4

Replace once within the clause after folding whitespace (+15 words, 5264 in the trial if used alone).

~~~diff
-including any extension, restoration or revival of that right or claim.
+including any extension, restoration or revival of that right or claim. A distinct later right is assessed under Section 1.6 or 1.7 in its own right.
~~~

## What the choice costs

A downstream user cannot infer permission for every new row from a continuing term. The price is a second scope inquiry for overlapping database editions. Do not exclude new rights in the original Work.

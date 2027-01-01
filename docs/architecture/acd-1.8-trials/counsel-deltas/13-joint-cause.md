# Q2 · Does teaching one indispensable part of a feature suffice?

**ACD-OPINE18-13** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L324) · [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425)  
[1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8 §1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [New licences · gap](https://opensource.org/licenses/review-process)

## What changes the answer

Work A teaches a transform and B alone supplies a sampling rule. Assume the asserted feature is their interaction. Neither source teaches it alone. Contrast a model in which A was processed but contributed nothing to the interaction. Ask whether 1.4’s partial causation language survives the trial’s feature test.

## One possible edit to §2.3

Replace once within the clause after folding whitespace (+7 words, 5256 in the trial if used alone).

~~~diff
-is learned from its content by processing it alone or with other material,
+is learned in whole or in a necessary part from its content by processing it alone or with other material,
~~~

## What the choice costs

A necessary-part test gives a concrete answer for complements but may exclude two independently sufficient sources. Retain the broader wording if that exclusion would break the intended patent grant.

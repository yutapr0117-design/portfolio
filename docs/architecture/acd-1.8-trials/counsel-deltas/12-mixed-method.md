# Q2 · Which inquiry survives reconstruction of a process output?

**ACD-OPINE18-12** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L317) · [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425)  
[1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [1.8 §1.13](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L124-L125) · [New licences · gap](https://opensource.org/licenses/review-process)

## What changes the answer

Assume a training method taught by the Work produces weights. Compare import of the weights with import of a rebuilt model retaining the learned feature. Trial §1.8 permits an indirect Result. Ask first which import, if either, infringes the claim and only then whether the feature has the required source.

## One possible edit to §2.3

Replace once within the clause after folding whitespace (+4 words, 5253 in the trial if used alone).

~~~diff
-as to Computational Use or a Result, where the infringing feature is
+as to Computational Use or a Result, including a reconstructed Result, where the infringing feature is
~~~

## What the choice costs

This protects an identifiable chain through reconstruction. It may invite a claim about independently recreated features. Require evidence that the rebuilt model is still a Result and keep the infringement test.

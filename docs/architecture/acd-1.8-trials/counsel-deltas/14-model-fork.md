# Q2 · Which limb governs a model fork that is also a Result?

**ACD-OPINE18-14** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L323) · [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425) · [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395)  
[1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [1.8 §1.13](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L124-L125) · [New licences · application variants](https://opensource.org/licenses/review-process)

## What changes the answer

A manually replaces a layer. B trains against the original model to reproduce the same behaviour. In 1.4 an added feature is routed to §8.1 alone. The trial has two limbs and a copy exclusion. If B’s model qualifies under both descriptions, must B satisfy both tests for a single act?

## One possible edit to §2.3

Replace once within the clause after folding whitespace (+10 words, 5259 in the trial if used alone).

~~~diff
-on any theory:
+on any theory, where at least one of the following tests is met:
~~~

## What the choice costs

An alternative test helps a person who can prove one source of coverage. It gives up the narrower reading for a dual-status model. Preserve the rule that a copy alone is outside the Result definition.

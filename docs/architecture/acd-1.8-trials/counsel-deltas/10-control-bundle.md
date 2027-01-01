# Q2 · Can a ban on sublicensing eliminate a direct patent licence?

**ACD-OPINE18-10** · 1.8 trial only · OpenAI Codex (ChatGPT) · AI-generated  
Drafting option for discussion. No legal review or adoption is implied.

[Counsel Q2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/QUESTIONS-FOR-COUNSEL.md#L283) · [1.4 §8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433)  
[1.8 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [1.8 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) · [OSD 7](https://opensource.org/osd)

## What changes the answer

Assume a patent owner can give every recipient a direct worldwide royalty-free licence but cannot permit sublicensing. Remove that one restraint as the control. Trial §1.7 imports all of §2.4 into control. Ask whether either grant survives, then test the covenant separately for a claim owned by the Dedicator.

## One possible edit to §1.7

Replace once within the clause after folding whitespace (+10 words, 5259 in the trial if used alone).

~~~diff
-as Sections 2.3 and 2.4 state if it is a claim of a patent,
+as Sections 2.3 and 2.4 state for a patent claim, except that, despite Section 2.4, any unavailable sublicensing power is neither required nor granted,
~~~

## What the choice costs

More recipients could obtain a direct licence, but sublicensing would vary by claim. If uniform downstream authority matters more, keep the existing threshold and disclose the gap. Test both versions against §2.4’s general promise.

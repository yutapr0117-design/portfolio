# The training rig can reverse the comparison

Internal review · [ACD-EDGE50-34] · [OSI review criteria](https://opensource.org/licenses/review-process)

A contributor can license a patent on a memory scheduler. The trainer uses that scheduler on every input. The software supplied for training contains no scheduling logic or instructions about it. Assume compliance with Blue Oak's acceptance and notice rules where applicable.

## Reading the text

Blue Oak's Patent section frames the permission around what the user does with the software. That could support a claim to coverage of this training operation. ACD 1.4 §8.4 requires the relevant feature to result at least partly from the content. The trial's §2.3(b) expressly rejects processing alone.

## What could reverse the conclusion

A scheduler running alongside a training job may be too remote even under Blue Oak. If the supplied code itself implements scheduling, the subject-matter route in ACD §8.1 also needs to be tested. Neither inference is automatic.

## Decision for the editor

Use a diagram of the input and scheduler when assessing a real adopter. Drop any unqualified claim that ACD covers more training technology than Blue Oak.

[ACD 1.4 L411–425](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/LICENSES/ACD-1.4.txt#L411-L425) · [1.8 trial L156–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L174) · [ACD 1.4 L388–395](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/LICENSES/ACD-1.4.txt#L388-L395) · [Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0)

## 採否の要点

訓練基盤が独自に備える機能を除いても差が残るかを確認し、学習一般で ACD のほうが広いという説明は採らない。

OpenAI Codex (ChatGPT) · AI-generated · Internal analysis only. No legal review or endorsement is implied.

# 23 · モデルから一度消した特徴を別の教材で再取得した場合の因果関係

ACD 1.8 trial · [§2.3 source](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L171-L172) · [新規基準 7](https://opensource.org/licenses/review-process) · -1 words in isolation

**Clause** 2.3

**Read with** 1.8 1.9 6.1

**Question** A training run learns a feature absent from D's express teaching. The developer replaces the relevant subsystem with an independently trained one that behaves identically. Compare retaining a distilled copy. What shows that the current feature came from the Work?

## One substitution for comparison

**Original** that is learned from its content by processing it alone or with other material

**Alternative** that the resulting implementation learned at least in part from the Work's content

## Reading to challenge

**Reading** Behavioural similarity and initial ingestion alone do not establish the learning route. The alternative focuses on the implementation now in use. Distillation may preserve a causal path through intermediate models. Check teaching, embodiment and extraction separately.

**Trade-off** A demand to prove continuous feature lineage may be impossible to meet. The trial has no explicit audit obligation. Reject any reading that makes training logs a condition or imposes a minimum amount of input.

**Review** 機能が同一でも、独立に置換した実装と蒸留した実装を区別する。由来不明を許諾なしと即断せず、学習記録の提出義務を新設しない。

Internal exercise only. No adopted wording, vote or legal opinion. OpenAI Codex (ChatGPT) · AI-generated.

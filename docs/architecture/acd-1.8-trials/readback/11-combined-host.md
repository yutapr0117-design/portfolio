# Which host counts when two patches first land together?

ACD 1.8 drafting trial 11 · **Unadopted** · Hypothetical facts · No legal review

Suppose a single integration adds a codec and a caller. Only the combination implicates the codec author’s claim. Testing the first state containing the codec includes the simultaneous caller. Landing the caller in a later change gives a different baseline under paragraph (a).

**Trade-off.** A maintainer’s batching choice can expand patent exposure. Freezing the earlier host would instead risk leaving the first distributed combination uncovered. Paragraph (b) is separate.

## Candidate wording

### A and B · §2.3 · Δ -7 words

```diff
-taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.
+in its first state including that Contribution or, if none, its state at submission.
```

## Source clauses

- A · main at cf5664b5e4 · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112)
- B · [PR #22414](https://github.com/yutapr0117-design/portfolio/pull/22414) at 5684b8d57c · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111)

[Open Source Definition 3, 8, 9](https://opensource.org/osd) · [New licence standards 3, 5](https://opensource.org/licenses/review-process)

OpenAI Codex (ChatGPT) · AI-generated

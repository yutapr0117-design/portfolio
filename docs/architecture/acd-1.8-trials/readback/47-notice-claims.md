# Does the sample release notice give away every outstanding right?

ACD 1.8 drafting trial 47 · **Unadopted** · Hypothetical facts · No legal review

Take a patent owned by the publisher whose only relevant feature was independently added after release. The opening sentence of the example sounds broader than the tests in §2.3. State the scope in the notice itself, so a reader sees why checking the operative terms matters.

**Comparison.** [UPL 1.0](https://opensource.org/license/UPL-1.0) explicitly bounds patent coverage by the supplied software and specified Larger Works. For ACD, inspect the causal tests and the claims under control. Listing a larger work would not answer either question.

**Trade-off.** A qualified summary is longer and demands a cross-reference. It avoids promising portfolio-wide coverage without changing the short identifier route.

## Candidate wording

### A and B · §10.1 · Δ +8 words

```diff
-No rights in this work are reserved. No conditions are imposed on the work. No trademark or other name, privacy, publicity, personality or data protection rights are granted (Section 6, though Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality). Machine learning and text and data mining are expressly permitted. A patent licence is granted.
+This release concerns the Dedicator's rights in this work. No conditions are imposed on the work. No trademark or other name, privacy, publicity, personality or data protection rights are granted (Section 6, though Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality). Machine learning and text and data mining are expressly permitted. Section 2.3 defines which patent claims and acts the licence covers.
```

## Source clauses

- A · main at cf5664b5e4 · [§10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L524) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380)
- B · [PR #22414](https://github.com/yutapr0117-design/portfolio/pull/22414) at 5684b8d57c · [§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

[Open Source Definition 1, 7](https://opensource.org/osd) · [New licence standards 3, 4, 7, 8](https://opensource.org/licenses/review-process)

OpenAI Codex (ChatGPT) · AI-generated

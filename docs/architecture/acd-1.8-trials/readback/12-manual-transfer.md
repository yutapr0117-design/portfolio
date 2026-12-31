# Can a manual port rely on the teaching limb alone?

ACD 1.8 drafting trial 12 · **Unadopted** · Hypothetical facts · No legal review

A developer reads a specification and writes a port by hand. For the port as a derivative, apply paragraph (a). For an act involving a Result, paragraph (b) also becomes relevant. A teaching in the specification alone does not turn the manual act into automated processing.

**Trade-off.** Do not make the routes mutually exclusive. A later automated test of the port may call for a second analysis. The wording keeps both routes available where their predicates overlap.

## Candidate wording

### A and B · §2.3 · Δ +1 words

```diff
-as to Computational Use or a Result, where
+for acts involving Computational Use or a Result, where
```

## Source clauses

- A · main at cf5664b5e4 · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154)
- B · [PR #22414](https://github.com/yutapr0117-design/portfolio/pull/22414) at 5684b8d57c · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)

[Open Source Definition 3, 6, 10](https://opensource.org/osd) · [New licence standards 3, 5](https://opensource.org/licenses/review-process)

OpenAI Codex (ChatGPT) · AI-generated

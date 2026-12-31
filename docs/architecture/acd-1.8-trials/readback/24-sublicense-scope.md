# Can a distributor set new terms for somebody else’s plug-in?

ACD 1.8 drafting trial 24 · **Unadopted** · Hypothetical facts · No legal review

A reseller bundles the Work, its own interface and a third party’s plug-in. It can choose terms for its own contribution. To relicense the plug-in it needs authority from a separate source. The original direct grant remains available for the Work.

**Comparison.** [UPL 1.0](https://opensource.org/license/UPL-1.0) permits different sublicense terms and expressly identifies Larger Works through a list. The right to change sublicense terms does not establish which components a particular licensor can cover.

**Trade-off.** A distributor may have broad sublicensing authority. Limiting its choice to rights it owns would accidentally remove that legitimate route.

## Candidate wording

### A · §4.3 · Δ +4 words

```diff
-Those terms govern what You give
+Those terms govern only what You have authority to give
```

### B · §4.3 · Δ +4 words

```diff
-They govern what You give
+They govern only what You have authority to give
```

## Source clauses

- A · main at cf5664b5e4 · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380)
- B · [PR #22414](https://github.com/yutapr0117-design/portfolio/pull/22414) at 5684b8d57c · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

[Open Source Definition 1, 3, 9](https://opensource.org/osd) · [New licence standards 2, 3, 7](https://opensource.org/licenses/review-process)

OpenAI Codex (ChatGPT) · AI-generated

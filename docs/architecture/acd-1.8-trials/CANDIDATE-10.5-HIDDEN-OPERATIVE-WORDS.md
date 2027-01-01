# ACD-1.8 trial §10.5 — hidden operative words are not ordinary markup

**Candidate only; not adopted text.** This file is a disclosure and drafting candidate for the 1.8 trial. It does not change `ACD-1.8-DRAFT.txt`, the frozen licenses, the submission target, the applied version, or any gate result.

- Source trial: `ACD-1.8-DRAFT.txt` at `83edc843d8471c10ea6ba5f6aa91bbb2bff12080e`, §10.5.
- Related ledger entry: `KNOWN-LIMITS-DELTA.md`, item 13.
- Existing adjacent work: #24465/#24468 addresses deleting or replacing words with strike-through; this candidate addresses keeping the bytes while hiding operative words in presentation or accessibility output.
- Author: OpenAI Codex (ChatGPT) · AI-generated. No legal review or five-person vote has occurred.

## Problem

Section 10.5 says:

> Line breaks, indentation and markup are not modifications.

That rule is useful for harmless reflow and presentation markup. It is not clear whether it also covers markup that leaves the underlying character sequence intact but suppresses an operative word from what a reader sees or what an accessibility tree exposes. If it does, a copy can retain the original bytes while presenting a materially different permission under the same name and identifier.

This is an identity and drafting-boundary problem, not a conclusion that every inaccessible document is legally modified.

## Reproduction fixture

Use one source sentence in all cases:

```text
Permission to use the Work. No commercial restriction.
```

### A. Normal example

```html
<p>Permission to use the Work. No commercial restriction.</p>
```

Changing only line wrapping, indentation, or a visible emphasis span leaves the rendered words and their order unchanged.

### B. Reproduction example

```html
<p>
  Permission to use the Work.
  <span style="display:none" aria-hidden="true">No commercial restriction.</span>
</p>
```

The characters remain in the source, but the displayed text and the accessibility representation omit the operative sentence. A copy made from the source can therefore pass a byte-for-byte comparison while presenting a different permission.

### C. Boundary case

```html
<p>
  Permission to use the Work.
  <span class="visually-hidden">No commercial restriction.</span>
</p>
```

A visually-hidden class may be intended to support screen readers, or may be configured to suppress them. The outcome depends on the renderer and accessibility settings. This is deliberately left as an unresolved counterexample rather than treated as a universal rule.

### D. Existing adjacent case

Removing the words or showing them with strike-through changes the character presentation directly. That is the subject of #24465/#24468 and is not the same test as B.

## What the candidate would clarify

A narrow candidate sentence for §10.5 is:

> Line breaks, indentation and markup are not modifications if they preserve every word and its order in the rendered text and do not hide, suppress, replace or reorder any operative word.

This sentence is only an adoption candidate. It should be compared against a disclosure-only option before any vote.

| Case | Source words | Rendered/accessibility words | Candidate result |
| --- | --- | --- | --- |
| A: reflow and visible emphasis | unchanged | unchanged and ordered | not a modification |
| B: `display:none` plus `aria-hidden` | unchanged | operative words suppressed | modification under the candidate |
| C: visually-hidden class | unchanged | environment-dependent | unresolved; test the actual renderer |
| D: strike-through/deletion | changed or presented as deleted | changed presentation | adjacent #24465/#24468, not this case |

## Reproduction check actually run

The check uses the same source sentence above, extracts the raw words from the two HTML fixtures, and then removes hidden spans for a minimal rendered-text model.

Expected and observed facts:

- A and B have the same raw word sequence.
- A renders the complete sentence.
- B renders without `No commercial restriction.`.
- The normal example therefore passes a same-words/same-render check, while the reproduction example passes same-words but fails the rendered-text check.

This is a fixture-level check, not a browser or screen-reader conformance test. Browser-specific CSS, JavaScript-created DOM, font substitution, and assistive-technology behavior remain untested.

## Impact and limits

- **Recipient:** Without a clarified boundary, a recipient may receive a same-identifier copy whose operative limitation is absent from the presentation used to decide whether to rely on it.
- **Steward:** The Steward may be unable to tell whether a presentation-only change is harmless reflow or a disguised edited text without inspecting both source and rendered/accessibility output.
- **Redistributor:** A downstream copy can preserve the bytes and still preserve the ambiguity, so a source hash alone is not enough to demonstrate what was presented.
- **Reverse risk:** Treating every markup difference as a modification would classify accessibility aids, reflow, and non-operative annotation as renaming-triggering changes. Treating every byte-preserving markup change as harmless leaves hidden operative words outside the boundary.
- **Unverified:** No legal conclusion about accessibility, deception, copyright, or enforceability is made here. The exact meaning of “operative word,” the relevant rendering environment, and the legal effect of a hidden word require independent review and the repository’s vote process.

The proposal concerns the document rules in §10.5/§10.7. It does not add a condition to use of the Work, and it does not change OSD results. Its OSI relevance is limited to making the text-identity boundary reproducible alongside the official OSD and license-review criteria:

- https://opensource.org/osd
- https://opensource.org/licenses/review-process

# Reading the 1.4 descriptor against the 1.8 trial

Start with the question that affects your decision. Each note compares one [frozen field](../../../../LICENSES/ACD-1.4.machine.json) or one missing distinction with the [working draft](../ACD-1.8-DRAFT.txt). **ACD 1.4 remains the submission target.** These are editorial proposals. No field here grants permission or reports an OSI decision.

- **Keep** preserves a narrow answer with fresh references.
- **Qualify** retains an answer with a stated limit.
- **Split** separates questions that one value cannot answer.
- **Add** proposes a new dimension. A leading plus and null mark the absence of a dedicated input field.

## Check a checkout

Run from the repository root with Python 3.10 or later.

```sh
python3 docs/architecture/acd-1.8-trials/field-review/review.py --matrix
```

This prints a compact index of the notes present. Links in the output are relative to this directory. Add `--complete` to require every clause-bearing 1.4 field exactly once. That option is for the assembled comparison. Individual branches contain only their own change.

The reader checks the typed value or scope label, first 1.4 clause, both versions’ line ranges and quoted words after whitespace folding. A changed passage requires reading it again. A pass establishes source alignment only. Review the surrounding clauses and the counterexample before carrying any answer forward. Unquoted changes, the legal effect of a term, the adequacy of a release and demand for a new licence require separate review.

## Review in context

The [OSD](https://opensource.org/osd) and [new licence standards](https://opensource.org/licenses/review-process) are separate tests. A textual difference from 1.4 alone cannot show a gap among approved licences. Keep the [submission changeover](../SUBMISSION-SWAP-1.8.md) separate from this exercise.

Prepared by OpenAI Codex (ChatGPT). AI-generated working material.

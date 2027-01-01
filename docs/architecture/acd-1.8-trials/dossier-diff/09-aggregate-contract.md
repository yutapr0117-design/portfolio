# OSD 9 · Aggregate contract

ACD-RELAY18-09 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission-osd.md L186](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L186) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [OSD 9](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

For an independently written companion, §4.2 requires no licensing choice. Section 5.5 preserves terms on the Dedicator's other material. Check what the terms actually regulate under §§4.3 and 5.1. A restriction reaching back into the dedicated utility raises a problem even when the installer labels it a companion term.

**Boundary case.** A single installer has a no-copy clause for the proprietary editor. Change only its object to every executable in the installer, including the vendor's dedicated utility. The second clause implicates the vendor's covenant. Neither scenario forces the editor to adopt ACD.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/09-aggregate-contract.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission-osd.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('§5.1 binds the **Dedicator** (and, so far as §7.2 binds them, later')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission-osd.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> 'license anything on any terms' in clauses['4.2']
True
>>> "the Dedicator's rights in material, other than the Work" in clauses['5.5']
True
>>> 'permits no person to impose' in clauses['4.3']
True
>>> 'any other collateral means' in clauses['5.1']
True

```

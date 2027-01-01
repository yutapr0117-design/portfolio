# OSD 1 · Collection sale

ACD-RELAY18-01 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission.md L208](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L208) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [§5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) · [OSD 1](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

Sections 2.2 and 2.4 allow sale in a collection without a royalty under the grant. Section 4.1 preserves the seller's obligations as a Dedicator. Section 5.4(c) distinguishes an agreed price for supplying a copy or service from payment for permission to use the Work.

**Boundary case.** A vendor ships its dedicated tool on a paid recovery disk. Keep the disk price fixed and make continued use of that tool depend on a second payment to the vendor. The second charge cannot rely on the copy exception. A bundled price alone tells us little about its allocation.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/01-collection-sale.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('OSD 1: §2.2 grants a licence that includes distributing, selling and')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> 'lend, rent, sell, and sublicense' in clauses['2.2']
True
>>> 'worldwide, royalty-free' in clauses['2.4']
True
>>> 'in Your capacity as a Dedicator' in clauses['4.1']
True
>>> 'in either case not for permission' in clauses['5.4']
True

```

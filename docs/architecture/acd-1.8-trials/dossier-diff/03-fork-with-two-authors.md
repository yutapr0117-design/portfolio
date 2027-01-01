# OSD 3 · Fork with two authors

ACD-RELAY18-03 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission-osd.md L180](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L180) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L560-L562) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [OSD 3](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

Trace permission to adapt the original through §2.2 and to distribute the adaptation through §4.3. Each editor may apply the same instrument to their own material under §10.3. The separate operation of §1.3 matters when authority fails for one addition. The original grant survives the distributor's terms.

**Boundary case.** Two editors send one diff. One can dedicate her routine but lacks authority over the other's new test file. The original and the routine can retain their grants even if the file needs separate clearance. Avoid certifying the whole diff from the first signature.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/03-fork-with-two-authors.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission-osd.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('is met by §4.3 and §10.3 (§10.3 for the parts in which the modifier')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission-osd.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> 'prepare derivative and collective works' in clauses['2.2']
True
>>> 'do not narrow what the Dedicator gives' in clauses['4.3']
True
>>> 'potentially holding rights of their own' in clauses['10.3']
True
>>> 'operates severally' in clauses['1.3']
True

```

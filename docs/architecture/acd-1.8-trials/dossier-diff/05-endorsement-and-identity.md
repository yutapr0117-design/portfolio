# OSD 5 · Endorsement and identity

ACD-RELAY18-05 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission-osd.md L182](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L182) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · [§5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [OSD 5](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

Section 6.3 limits specified moral-rights and non-assertion protections for false representations. Section 5.4(b) preserves specified objections and promises concerning them. Section 4.2 addresses the group's identity and §4.1 separately addresses continued permissions. Do not infer licence forfeiture from the surviving claim.

**Boundary case.** The same advocacy group publishes the same build twice. The second page adds an invented endorsement. The possible claim changes with the statement. Nothing in that comparison makes membership in the group a disqualification.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/05-endorsement-and-identity.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission-osd.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('§6.3 places one thing outside Sections 2.5(c), 2.5(d), and 2.6 — a')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission-osd.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> 'Sections 2.5(c), 2.5(d), and 2.6 do not reach' in clauses['6.3']
True
>>> 'an obligation not to make such a false representation' in clauses['5.4']
True
>>> "group's or technology's identity" in clauses['4.2']
True
>>> 'No permission given here terminates' in clauses['4.1']
True

```

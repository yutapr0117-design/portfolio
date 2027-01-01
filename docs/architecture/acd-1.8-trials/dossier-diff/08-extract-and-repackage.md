# OSD 8 · Extract and repackage

ACD-RELAY18-08 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission-osd.md L185](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L185) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [OSD 8](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

First determine the identified material under §10.2. Section 1.2 includes its separable parts. Section 2.4 supplies the direct grant regardless of the distributor after extraction. Record whether the utility belonged to that material before comparing the bundle with a stand-alone package.

**Boundary case.** The installer ships executables A and B. The notice identifies A alone. A separable module extracted from A keeps its original permissions. B never acquired them merely by sharing the installer. Losing the installer and lacking an initial grant are different findings.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/08-extract-and-repackage.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission-osd.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('Section 1.2 makes each separable part of the material part of the')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission-osd.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> 'the material it identifies' in clauses['10.2']
True
>>> 'including each separable part' in clauses['1.2']
True
>>> 'whoever supplied Covered Material' in clauses['2.4']
True

```

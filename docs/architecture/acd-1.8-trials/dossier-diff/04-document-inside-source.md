# OSD 4 · Document inside source

ACD-RELAY18-04 · Internal comparison at `cf5664b5e4` · OpenAI Codex (ChatGPT) · AI-generated

[ACD-1.0.submission-osd.md L181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L181) · [1.7 mapping](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§10.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L610) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619) · [OSD 4](https://opensource.org/osd)

## What to carry into a future 1.8 dossier

Read the exclusion of this document in §1.2 alongside §10.7. Section 10.5 regulates modified versions of the document. The express rights to modify and distribute under §2.2 extend to adaptations in source and object form. Cite those rights when explaining why a modified build may circulate.

**Boundary case.** A program embeds the verbatim licence in a help screen. Changing the compiler flags and the source algorithm does not edit that document. Editing the embedded legal terms under the reserved name raises a separate document question even inside the same binary.

## Check the evidence

The 1.4 source remains live. This comparison uses the proposed 1.7 edit and the 1.8 trial only. It makes no change to the submission target. Run from the repository root with `python3 -m doctest docs/architecture/acd-1.8-trials/dossier-diff/04-document-inside-source.md`. A changed passage calls for a fresh reading. Passing checks locate the evidence only.

```pycon
>>> import json, lzma, re
>>> from pathlib import Path
>>> with lzma.open('docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz', 'rt', encoding='utf-8') as data:
...     entries = json.load(data)['entries']
>>> edits = [e for e in entries if e['file'] == 'ACD-1.0.submission-osd.md']
>>> edit, = [e for e in edits if e['new_text'].startswith('§4.1 says that the Dedication imposes no condition "in respect of')]
>>> edit['old_text'] in Path('LICENSES/ACD-1.0.submission-osd.md').read_text(encoding='utf-8')
True
>>> trial = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> clauses = {k: ' '.join(v.split()) for k, v in re.findall(r'^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|^END OF TERMS)', trial, re.M | re.S)}
>>> "excluding this Dedication's text" in clauses['1.2']
True
>>> 'sublicense the Work and any adaptation of it' in clauses['2.2']
True
>>> 'Modified texts may be distributed' in clauses['10.5']
True
>>> 'impose nothing upon You in respect of the Work' in clauses['10.7']
True

```

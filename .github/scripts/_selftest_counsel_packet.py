#!/usr/bin/env python3
"""Exercise the real counsel packet CLI against an isolated committed repository."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    tool = Path(__file__).with_name('prepare_counsel_packet.py')
    with tempfile.TemporaryDirectory(prefix='acd-counsel-packet-') as tmp:
        root = Path(tmp)
        script = root / '.github/scripts/prepare_counsel_packet.py'
        script.parent.mkdir(parents=True)
        shutil.copyfile(tool, script)
        licence = 'Synthetic ACD-1.4 fixture\n' + '-' * 80 + '\n1. TERMS\n  1.1 Synthetic terms remain unchanged.\nEND OF TERMS\n'
        digest = hashlib.sha256(licence.encode()).hexdigest()
        questions = '''---
file: LICENSES/QUESTIONS-FOR-COUNSEL.md
canonical-ref: LICENSES/ACD-1.4.txt
---
# Questions for counsel

**ACD has had no legal review.**
**Which text.** Clause numbers are those of **ACD-1.4**.
**Who wrote this page.** An AI model; this remains an unreviewed question.

## 1. First question
**Why we doubt it.** The whole qualification remains here.
See [the law](QUESTIONS-FOR-COUNSEL-LAW.md), "Question 1: the law side".

## 2. Second question
This question has a different consequence.
See [the law](QUESTIONS-FOR-COUNSEL-LAW.md), "Question 2: the law side".

## 3. Third question
No separate law-side section is referenced.
See [other context](ACD-1.4.txt#context) and [an authority](https://example.org/law).

## 5. Fifth question
This question reuses [the law](QUESTIONS-FOR-COUNSEL-LAW.md), "Question 2: the law side".

## How to answer
Private correspondence is not published. Public answers are recorded verbatim.
'''
        law = '''---
file: LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md
---
# Law-side material
These are questions rather than legal findings.

## Question 1: the law side
Material for the first question, with its limitation.

## Question 2: the law side
Material for the second and fifth questions, with its limitation.
'''
        frozen = '<!-- FREEZE-DATA: fixture -->\n```\n' + digest + '  LICENSES/ACD-1.4.txt\n```\n'
        originals = {'LICENSES/QUESTIONS-FOR-COUNSEL.md': questions,
                     'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md': law,
                     'LICENSES/ACD-1.4.txt': licence, 'LICENSES/FROZEN.md': frozen}
        subprocess.run(['git', 'init', '-q', str(root)], check=True, capture_output=True)

        def commit(overrides=None):
            for path, value in {**originals, **(overrides or {})}.items():
                dest = root / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                if value is None:
                    dest.unlink(missing_ok=True)
                else:
                    dest.write_text(value)
            subprocess.run(['git', 'add', '--', 'LICENSES'], cwd=root, check=True, capture_output=True)
            subprocess.run(['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                            'commit', '-q', '--allow-empty', '-m', 'Synthetic counsel fixture'], cwd=root, check=True, capture_output=True)
            return subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()

        first = commit()
        results = []
        def run(name, args, good=True, expected=(), absent=()):
            proc = subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True, timeout=10)
            ok = proc.returncode == (0 if good else 2)
            ok = ok and all(value in proc.stdout for value in expected) and all(value not in proc.stdout for value in absent)
            if not good:
                ok = ok and not proc.stdout
            results.append((name, ok, proc.stderr))
            return proc

        single = run('complete question without law appendix', ['--question', '3'], expected=[first, licence, 'Who wrote this page',
                     'Private correspondence is not published', '/blob/' + first + '/LICENSES/ACD-1.4.txt#context'],
                     absent=['## 1. First question', '## Question 2: the law side'])
        run('selected questions with shared law dependency', ['--question', '1', '--question', '5'],
            expected=['Why we doubt it', '## 1. First question', '## 5. Fifth question',
                      '## Question 1: the law side', '## Question 2: the law side'], absent=['## 2. Second question'])
        (root / 'LICENSES/QUESTIONS-FOR-COUNSEL.md').write_text('Uncommitted altered text')
        stable = run('working changes excluded', ['--question', '3'])
        assert stable.stdout == single.stdout
        for args in (['--question', '99'], ['--question', '0'], ['--question', '3', '--question', '3'],
                     ['--question', '3', '--revision', 'missing-ref']):
            run('invalid selection ' + ' '.join(args), args, good=False)
        out = root / 'request.md'
        run('new output', ['--question', '3', '--output', str(out)])
        assert out.read_text() == single.stdout
        saved = out.read_bytes()
        run('existing output protected', ['--question', '1', '--output', str(out)], good=False)
        assert out.read_bytes() == saved
        link = root / 'request-link.md'
        link.symlink_to(out)
        run('symlink output protected', ['--question', '1', '--output', str(link)], good=False)
        assert out.read_bytes() == saved
        # Like the committed Q5, reference section 2 by title and section 5 by shorthand.
        short = '(See [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), question 5).'
        mixed = questions.replace('## How to answer', short + '\n' + short + '\n\n## How to answer')
        extended = law + '\n## Question 5: the law side\nRights-management information and limits.\n'
        commit({'LICENSES/QUESTIONS-FOR-COUNSEL.md': mixed, 'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md': extended})
        packet = run('fifth question needs both law sections', ['--question', '5'],
                     expected=['## Question 2: the law side', 'Rights-management information and limits.'],
                     absent=['## Question 1: the law side', '## 2. Second question'])
        assert packet.stdout.count('## Question 5: the law side') == 1
        manifest = json.loads(packet.stdout.rsplit('```json\n', 1)[1].split('\n```', 1)[0])
        assert manifest['law_sections'] == [2, 5]
        mutations = [
            ('duplicate question', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('## 2. Second', '## 1. Second'), '1'),
            ('missing answer instructions', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.split('## How to answer')[0], '1'),
            ('version mismatch', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('**ACD-1.4**', '**ACD-1.3**'), '1'),
            ('conflicting second version', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('## 1.', '**Which text.** Use **ACD-1.3**.\n\n## 1.'), '3'),
            ('repeated version declaration', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('## 1.', '**Which text.** Use **ACD-1.4**.\n\n## 1.'), '3'),
            ('conflicting second canonical source', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('canonical-ref:', 'canonical-ref: LICENSES/ACD-1.3.txt\ncanonical-ref:'), '3'),
            ('repeated canonical declaration', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('canonical-ref:', 'canonical-ref: LICENSES/ACD-1.4.txt\ncanonical-ref:'), '3'),
            ('missing AI disclosure', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('**Who wrote this page.**', 'Authorship:'), '1'),
            ('missing legal review disclosure', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', questions.replace('**ACD has had no legal review.**', ''), '1'),
            ('missing shorthand section despite valid section 2', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', mixed, '5'),
            ('duplicate named law section', 'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md', law.replace('Question 2:', 'Question 1:'), '5'),
            ('law file missing', 'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md', None, '5'),
            ('ambiguous law reference', 'LICENSES/QUESTIONS-FOR-COUNSEL.md', mixed.replace('question 5).', 'question unknown).'), '5'),
            ('bad frozen hash', 'LICENSES/FROZEN.md', frozen.replace(digest, '0' * 64), '3'),
            ('conflicting second freeze table', 'LICENSES/FROZEN.md', frozen + frozen.replace(digest, '0' * 64), '3'),
            ('repeated freeze table', 'LICENSES/FROZEN.md', frozen + frozen, '3'),
            ('duplicate frozen pin', 'LICENSES/FROZEN.md', frozen.replace('```\n', '```\n', 1).replace('\n```\n', '\n' + digest + '  LICENSES/ACD-1.4.txt\n```\n'), '3'),
            ('fixed source missing', 'LICENSES/ACD-1.4.txt', None, '3'),
        ]
        for name, path, value, question in mutations:
            commit({path: value})
            missing_output = root / 'never-created.md'
            run(name, ['--question', question, '--output', str(missing_output)], good=False)
            assert not missing_output.exists()
        commit({'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md': None})
        run('unreferenced law file may be absent', ['--question', '3'])
        fenced = questions.replace('## 1. First question', '```markdown\n## 99. Example only\n```\n\n## 1. First question')
        commit({'LICENSES/QUESTIONS-FOR-COUNSEL.md': fenced})
        run('fenced heading is not a question', ['--question', '99'], good=False)
        run('historical revision remains reproducible', ['--question', '3', '--revision', first], expected=[first])
        assert run('help is read only', ['--help']).returncode == 0
        failures = [name for name, ok, _err in results if not ok]
        print(f'counsel packet self-test: {len(results) - len(failures)} / {len(results)} passed')
        for name, ok, err in results:
            if not ok:
                print(name, err)
        return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())

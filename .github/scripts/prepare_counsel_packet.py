#!/usr/bin/env python3
"""Prepare selected questions for counsel from one committed source snapshot.

    python3 .github/scripts/prepare_counsel_packet.py --question 3 --output /tmp/acd-counsel.md
    python3 .github/scripts/prepare_counsel_packet.py --question 1 --question 5 --revision HEAD

The question wording, qualifications, common disclosures and answer instructions
are retained. Referenced law-side sections and the frozen licence accompany them.
Only local Markdown link destinations are expanded to the source commit. This
does not contact anyone, record a legal review, or change submission readiness.
Uncommitted source edits are excluded; the resolved commit and source hashes are
included. Without --output the complete document is printed to stdout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import posixpath
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
QUESTIONS = 'LICENSES/QUESTIONS-FOR-COUNSEL.md'
LAW = 'LICENSES/QUESTIONS-FOR-COUNSEL-LAW.md'
FROZEN = 'LICENSES/FROZEN.md'
PUBLIC = 'https://github.com/yutapr0117-design/portfolio/blob/'


def git(root: Path, *args: str) -> bytes:
    result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError(f'git {args[0]} failed: {result.stderr.decode("utf-8", errors="replace").strip()}')
    return result.stdout


def body_start(text: str) -> int:
    match = re.match(r'\A---\n.*?\n---\n', text, re.S)
    if not match:
        raise ValueError('source frontmatter is missing or malformed')
    return match.end()


def sections(text: str, law: bool = False):
    """Read full level-two sections, never individual subquestions or paragraphs.

    A document with ambiguous headings is rejected rather than partially exported.
    Fenced examples and HTML comments do not define question headings.
    """
    start = body_start(text)
    heads, fence, comment, offset = [], None, False, 0
    for line in text.splitlines(keepends=True):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
        elif not comment and marker and (marker[1][0] == '~' or '`' not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
        else:
            visible, position = '', 0
            while position < len(line):
                mark = line.find('-->' if comment else '<!--', position)
                if mark < 0:
                    visible += ' ' * (len(line) - position) if comment else line[position:]
                    break
                end = mark + (3 if comment else 4)
                visible += ' ' * (end - position) if comment else line[position:mark] + ' ' * 4
                position, comment = end, not comment
            heading = re.match(r'^## ([^\n]+)\n?$', visible)
            if heading:
                heads.append((offset, heading[1].rstrip(), len(line.rstrip('\n'))))
        offset += len(line)
    if not heads or heads[0][0] < start:
        raise ValueError('no question sections after the source frontmatter')
    found, answer = {}, None
    pattern = r'Question ([1-9]\d*): the law side' if law else r'([1-9]\d*)\. .+'
    for index, heading in enumerate(heads):
        end = heads[index + 1][0] if index + 1 < len(heads) else len(text)
        segment = text[heading[0]:end]
        match = re.fullmatch(pattern, heading[1])
        if match:
            number = int(match[1])
            if number in found:
                raise ValueError(f'duplicate question section: {number}')
            if not segment[heading[2]:].strip():
                raise ValueError(f'empty question section: {number}')
            found[number] = segment
        elif not law and heading[1] == 'How to answer' and answer is None and index == len(heads) - 1:
            answer = segment
        else:
            raise ValueError(f'unsupported or misplaced question heading: {heading[1]}')
    if not found or (not law and (answer is None or not answer[len('## How to answer'):].strip())):
        raise ValueError('questions or common answer instructions are missing')
    return text[start:heads[0][0]], found, answer


def fixed_links(text: str, source: str, commit: str) -> str:
    """Keep labels and wording, resolve local link destinations at the source commit."""
    def replace(match):
        target = match[2]
        split = urlsplit(target)
        if split.scheme or split.netloc or target.startswith('/'):
            return match[0]
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source), split.path)) if split.path else source
        if path == '..' or path.startswith('../'):
            raise ValueError(f'link leaves repository: {target}')
        link = PUBLIC + commit + '/' + quote(path, safe='/')
        if split.query:
            link += '?' + split.query
        if split.fragment:
            link += '#' + split.fragment
        return '[' + match[1] + '](' + link + ')'
    return re.sub(r'\[([^\]\n]+)\]\(([^)\s]+)\)', replace, text)


def law_references(text: str) -> set[int]:
    """Resolve each law-file citation, including the short form used in questions 3 and 5."""
    title = r'Question ([1-9]\d*): the law side\b'
    refs = {int(number) for number in re.findall(title, text)}
    name = re.escape(Path(LAW).name)
    # A Markdown link can name the file in both its label and its destination.
    citation = rf'\[[^\]\n]*\]\({name}\)|`{name}`|{name}'
    for link in re.finditer(citation, text):
        after = text[link.end():]
        short = re.match(r',\s+question ([1-9]\d*)(?=[,.)]|\s*$)', after)
        if short:
            refs.add(int(short[1]))
        elif not (re.match(r'(?:,\s+(?:under\s+)?|\s+\()["“]?' + title, after)
                  or re.search(title + r'["”]?\s+in\s+$', text[:link.start()])):
            raise ValueError('a law-file citation does not identify a law-side section')
    return refs


def prepare(root: Path, revision: str, requested: list[int]) -> tuple[str, dict]:
    if not requested or any(number < 1 for number in requested) or len(requested) != len(set(requested)):
        raise ValueError('choose one or more distinct positive question numbers')
    commit = git(root, 'rev-parse', '--verify', '--end-of-options', revision + '^{commit}').decode().strip()
    if not re.fullmatch(r'[0-9a-f]{40,64}', commit):
        raise ValueError('revision did not resolve to a commit')
    sources = {}
    def read(path):
        raw = git(root, 'show', f'{commit}:{path}')
        text = raw.decode('utf-8')
        if not text.strip():
            raise ValueError(f'empty source: {path}')
        sources[path] = {'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}
        return text

    question_text = read(QUESTIONS)
    intro, questions, answer = sections(question_text)
    unknown = sorted(set(requested) - set(questions))
    if unknown:
        raise ValueError(f'unknown question numbers: {unknown}')
    versions = re.findall(r'\*\*Which text\.\*\*[^\n]*?\*\*ACD-(\d+\.\d+)\*\*', intro)
    declarations = re.findall(r'^canonical-ref:[^\n]*$', question_text[:body_start(question_text)], re.M)
    canonical = re.match(r'canonical-ref: LICENSES/ACD-(\d+\.\d+)\.txt\b', declarations[0]) if len(declarations) == 1 else None
    if intro.count('**Which text.**') != 1 or len(versions) != 1 or not canonical or versions[0] != canonical[1]:
        raise ValueError('Which text and canonical source do not identify the same fixed version')
    if not all(marker in intro for marker in ('**ACD has had no legal review.**', '**Who wrote this page.**')):
        raise ValueError('common review-status or authorship disclosure is missing')
    version = versions[0]
    licence_path = f'LICENSES/ACD-{version}.txt'
    licence = read(licence_path)
    frozen = read(FROZEN)
    freezes = re.findall(r'<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)\n```', frozen, re.S)
    if frozen.count('<!-- FREEZE-DATA:') != 1 or len(freezes) != 1:
        raise ValueError('FREEZE-DATA must have one unambiguous hash table')
    pins = re.findall(r'^([0-9a-f]{64})  ' + re.escape(licence_path) + r'$', freezes[0], re.M)
    if len(pins) != 1 or pins[0] != sources[licence_path]['sha256']:
        raise ValueError('fixed licence has no unique matching FREEZE-DATA hash')

    selected = [questions[number] for number in requested]
    law_ids = set()
    for text in selected:
        law_ids.update(law_references(text))
    law_intro, law_sections = '', {}
    if law_ids:
        law_intro, law_sections, _answer = sections(read(LAW), law=True)
        missing = sorted(law_ids - set(law_sections))
        if missing:
            raise ValueError(f'referenced law-side sections are missing: {missing}')

    manifest = {'commit': commit, 'fixed_version': 'ACD-' + version, 'questions': requested,
                'law_sections': sorted(law_ids), 'sources': sources}
    parts = ['# Selected ACD questions for counsel\n\n'
             'AI-generated extraction of existing review material; no new legal assessment. '
             'The complete selected questions, common disclosures and answer instructions follow. '
             'Question numbers and qualifications are retained. Only local Markdown link destinations '
             'are expanded to the committed source. This preparation records no legal review or approval.\n\n'
             f'Source commit: `{commit}`. Selected questions: ' + ', '.join(map(str, requested)) + '.\n\n'
             f'[Full question file]({PUBLIC}{commit}/{QUESTIONS}) · '
             f'[Source directory](https://github.com/yutapr0117-design/portfolio/tree/{commit}/LICENSES)\n\n'
             'The source directory supplies the other documents and shorthand filenames cited in the excerpts. '
             'External authorities are references, not independently verified or packaged by this tool.\n\n---\n\n',
             fixed_links(intro, QUESTIONS, commit)]
    parts.extend(fixed_links(text, QUESTIONS, commit) for text in selected)
    if law_ids:
        parts.append('\n# Referenced law-side material\n\n' + fixed_links(law_intro, LAW, commit))
        parts.extend(fixed_links(law_sections[number], LAW, commit) for number in sorted(law_ids))
    parts.append(fixed_links(answer, QUESTIONS, commit))
    fence = '`' * max(3, max((len(m[0]) + 1 for m in re.finditer(r'`+', licence)), default=3))
    parts.append(f'\n# Fixed licence: ACD-{version}\n\n'
                 f'[Original file]({PUBLIC}{commit}/{licence_path}) · SHA-256 `{pins[0]}`\n\n'
                 + fence + 'text\n' + licence + ('' if licence.endswith('\n') else '\n') + fence + '\n')
    parts.append('\n# Source manifest\n\n```json\n' + json.dumps(manifest, ensure_ascii=False, indent=2) + '\n```\n')
    return ''.join(parts), manifest


def write_new(path: Path, text: str) -> None:
    """Publish a complete local file without replacing an existing path, even in a race."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n', dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--question', action='append', type=int, required=True, help='repeat to select several whole questions')
    parser.add_argument('--revision', default='HEAD', help='committed source revision; default HEAD, excluding working edits')
    parser.add_argument('--output', type=Path, help='new Markdown file; existing files are never replaced')
    args = parser.parse_args(argv)
    try:
        output, manifest = prepare(ROOT, args.revision, args.question)
        if args.output:
            write_new(args.output, output)
            print(f'Prepared questions {manifest["questions"]} from {manifest["commit"]}: {args.output}')
        else:
            sys.stdout.write(output)
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f'STOP: counsel packet was not prepared: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())

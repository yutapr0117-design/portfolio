"""Replay KL17 and QR17 records against the local texts, without network or writes.

OpenAI Codex, unadopted comparison under agenda 137. Text matching cannot
establish legal equivalence. Run from any directory with python3 -I.
Use --complete for the whole collection, or specify Markdown paths for a subset.
"""
import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
LICENSES = HERE.parents[2] / 'LICENSES'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def clauses(text):
    result = {}
    section = None
    for line in text.splitlines():
        found = re.match(r'^  (\d+\.\d+)\s+', line)
        if found:
            section = found[1]
            check(section not in result, f'duplicate section {section}')
            result[section] = []
        elif re.match(r'^(?:\d+\. |END OF TERMS)', line):
            section = None
        if section:
            result[section].extend(line.split())
    return {k: ' '.join(v) for k, v in result.items()}


def swap(text, old, new):
    check(old and new and old != new, 'empty or no-op change')
    check(text.count(old) == 1, f'expected one instance of {old!r}')
    changed = text.replace(old, new, 1)
    check(changed.count(new) == 1 and changed.replace(new, old, 1) == text,
          f'ambiguous reverse edit for {new!r}')
    return changed


def replay(text, item):
    before, after, keep, reject = (item[k] for k in ('before', 'after', 'keep', 'reject'))
    edited = swap(text, before, after)
    delta = len(edited.split()) - len(text.split())
    check(delta == item['delta'] and delta < 0, 'word count mismatch')
    check(text.count(keep) == edited.count(keep) == 1, 'keep drift')
    check(reject not in edited, 'fault already present')
    adverse = swap(edited, keep, reject)
    check(keep not in adverse and adverse.count(after) == 1, 'ineffective control')
    check(adverse == swap(text, keep, reject).replace(before, after, 1),
          'edits interfere')
    return edited


def record(path):
    content = path.read_text(encoding='utf-8')
    blocks = re.findall(r'^```json\n(.*?)\n```$', content, re.M | re.S)
    check(len(blocks) == 1, 'expected exactly one JSON block')
    data = json.loads(blocks[0])
    if 'lh' in data:
        check(path.stem == f"KL17-{data['lh']:03}", 'LH number mismatch')
        check(len(data['checks']) == 2, 'expected two witnesses')
        phrases = [x[1] for x in data['checks']]
    else:
        check(re.fullmatch(r'QR17-\d{3}', path.stem), 'bad QR name')
        phrases = [data[k] for k in ('before', 'after', 'keep', 'reject')]
    for phrase in phrases:
        check(f'“{phrase}”' in content, f'prose differs from data: {phrase}')
    return data


def self_test():
    sample = clauses('  1.1  Keep this line.\n       A longer phrase.\n\n2. NEXT\n  2.1  Other text.')
    item = dict(before='A longer phrase.', after='Shorter.', keep='Keep this line.',
                reject='Discard this line.', delta=-2)
    expected = '1.1 Keep this line. Shorter.'
    check(replay(sample['1.1'], item) == expected, 'positive control')
    for change in (dict(delta=0), dict(keep='Missing.'), dict(before='Absent.'),
                   dict(after='Keep this line.'), dict(reject='Keep this line.'),
                   dict(keep='A longer phrase.'), dict(reject='Shorter.')):
        try:
            replay(sample['1.1'], {**item, **change})
        except ValueError:
            continue
        raise ValueError(f'false pass for {change}')
    print('1 positive and 7 negative controls passed')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--complete', action='store_true')
    parser.add_argument('--skip', action='append', default=[], metavar='QR17-XXX',
                        help='omit one QR edit from composition only, repeatable')
    parser.add_argument('paths', nargs='*', type=Path)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    paths = args.paths or [*HERE.glob('limit-review/KL17-*.md'),
                           *HERE.glob('short-guards/QR17-*.md')]
    check(paths, 'no comparison records found')
    trial_source = (HERE / 'TRIAL-1.7-FULL-TEXT.md').read_text(encoding='utf-8')
    fences = re.findall(r'^```text\n(.*?)\n```$', trial_source, re.M | re.S)
    check(len(fences) == 1, 'expected one trial text')
    trial = clauses(fences[0])
    draft = clauses((LICENSES / 'ACD-1.6-DRAFT.txt').read_text(encoding='utf-8'))
    limits = (LICENSES / 'ACD-1.6.known-limits.md').read_text(encoding='utf-8')
    ids = [int(n) for n in re.findall(r'^\d+\. _.*?LH-(\d+)\)', limits, re.M)]
    check(ids and len(ids) == len(set(ids)), 'known-limits index changed')
    check(trial and trial.keys() == draft.keys(), 'section map differs')
    cases, edits = {}, {}
    for path in sorted(paths):
        try:
            check(path.stem not in cases and path.stem not in edits, 'duplicate id')
            item = record(path)
            if 'lh' in item:
                check(item['lh'] in ids, 'unknown LH entry')
                for s, phrase, old_hits, delta in item['checks']:
                    check(trial[s].count(phrase) == 1, f'trial quote drift in {s}')
                    check(draft[s].count(phrase) == old_hits, f'draft quote drift in {s}')
                    check(len(trial[s].split()) - len(draft[s].split()) == delta,
                          f'section count drift in {s}')
                cases[path.stem] = item
            else:
                replay(trial[item['section']], item)
                edits[path.stem] = item
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f'{path}: {error}') from error
    affected = {x['section'] for x in edits.values()}
    if args.complete:
        check(len(trial) == 55 and len(ids) == 50, 'recheck baseline')
        check({x['lh'] for x in cases.values()} == set(ids), 'incomplete KL set')
        check(set(edits) == {f'QR17-{i:03}' for i in range(1, 62)}, 'incomplete QR set')
        check(affected == trial.keys(), 'missing clause coverage')
    # This composite is a stress test and is never emitted as a licence.
    def compose(order):
        combined = trial.copy()
        for name in order:
            item = edits[name]
            s = item['section']
            combined[s] = swap(combined[s], item['before'], item['after'])
        return combined
    omit = set(args.skip)
    check(omit <= set(edits), 'unknown comparison requested for --skip')
    active = [name for name in edits if name not in omit]
    combined = compose(active)
    check(combined == compose(reversed(active)), 'forward and reverse disagree')
    delta = sum(len(combined[k].split()) - len(v.split()) for k, v in trial.items())
    check(delta == sum(edits[name]['delta'] for name in active), 'composite size drift')
    print(f'{len(cases)} KL cases, {len(edits)} QR controls, {len(affected)} QR sections, delta {delta}')
    print(f'{len(active)} edits composed, {len(fences[0].split()) + delta} words in trial fence after edits')
    for label, group in [('KL', cases), ('QR', edits)]:
        lost = []
        for key, item in group.items():
            quotes = item['checks'] if label == 'KL' else [(item['section'], item['keep'])]
            for s, phrase, *_ in quotes:
                if combined[s].count(phrase) != 1:
                    causes = [name for name, edit in edits.items() if name in active and edit['section'] == s
                              and replay(trial[s], edit).count(phrase) != 1]
                    lost.append((key, s, phrase, ','.join(causes) or 'combination'))
        print(f'{label} quotes to revisit after composition: {len(lost)}')
        for row in lost:
            print(*row, sep='\t')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (KeyError, OSError, ValueError, TypeError) as exc:
        sys.exit(f'REVIEW: {exc}')

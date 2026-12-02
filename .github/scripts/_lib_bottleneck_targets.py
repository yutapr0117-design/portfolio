"""Read B identifiers from the canonical register index, never from references to it."""
import re


_COLUMNS = ('ID', '問題', '重大度', '分類', 'status', '人間', '弁護士', 'OSI')


def _visible_lines(text):
    """Hide fenced examples and HTML comments in the supported register format."""
    lines, fence, comment = [], None, False
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            lines.append('')
        elif not comment and marker and (marker[1][0] == '~' or '`' not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            lines.append('')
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
            lines.append(visible)
    return lines


def bottleneck_targets(text):
    """Return (IDs, problems) for the one Japanese index and its declared ID column.

    Plain or bold B1..B99 in the first cell define targets. Section headings,
    mentions in other cells/prose, comments and fenced examples do not. An empty,
    ambiguous or malformed index supplies no usable partial set.
    """
    lines = _visible_lines(text)
    starts = [i for i, line in enumerate(lines) if re.match(r'^##[ \t]+索引(?:[ \t（(]|$)', line)]
    if len(starts) != 1:
        return set(), [f'register の索引見出しが一意でない ({len(starts)})']
    start = starts[0] + 1
    end = next((i for i in range(start, len(lines)) if re.match(r'^#{1,2}[ \t]+', lines[i])), len(lines))
    def cells(line):
        if not re.match(r'^ {0,3}\|', line):
            return ()
        line = line.strip()
        return tuple(c.strip() for c in line[1:-1].split('|')) if line.startswith('|') and line.endswith('|') else ()

    headers = [i for i in range(start, end) if cells(lines[i]) == _COLUMNS]
    if len(headers) != 1:
        return set(), [f'register の索引に所定の ID 列を持つ表が一意でない ({len(headers)})']
    first = headers[0] + 2
    delimiter = cells(lines[first - 1]) if first <= end else ()
    if len(delimiter) != len(_COLUMNS) or any(not re.fullmatch(r':?-{2,}:?', c) for c in delimiter):
        return set(), ['register の索引の表区切りが読めない']
    ids, problems = set(), []
    for i in range(first, end):
        if not re.match(r'^ {0,3}\|', lines[i]):
            break
        line = lines[i].strip()
        match = re.match(r'^\|\s*(?:\*\*(B[1-9]\d?)\*\*|(B[1-9]\d?))\s*\|', line)
        if not match:
            problems.append(f'register の索引 {i + 1} 行: 最初のセルが B 番号でない')
            continue
        identifier = match[1] or match[2]
        if identifier in ids:
            problems.append(f'register の索引 {i + 1} 行: {identifier} が重複')
        ids.add(identifier)
    if not ids:
        problems.append('register の索引から項目を 1 件も読めない')
    return (set(), problems) if problems else (ids, [])


def bottleneck_target_selftest_errors():
    """Synthetic target catalogs exercise the existing Check 471(b), without saved dossier edits."""
    header = '| ' + ' | '.join(_COLUMNS) + ' |\n'
    delimiter = '|' + '|'.join('---' for _ in _COLUMNS) + '|\n'
    row = '| **B1** | Issue | High | 1 | Open | — | — | — |\n'
    prefix = '## 索引（fixture）\n\n' + header + delimiter
    valid = prefix + row
    cases = [
        ('bold ID', valid, {'B1'}),
        ('plain ID', valid.replace('**B1**', 'B1'), {'B1'}),
        ('two targets', valid + row.replace('**B1**', '**B2**'), {'B1', 'B2'}),
        ('prose mention', valid + '\nSee **B99**.\n', {'B1'}),
        ('other cell mention', valid.replace('Issue', 'See **B99**'), {'B1'}),
        ('other section', valid + '\n## Other\n' + header + delimiter + row.replace('B1', 'B99'), {'B1'}),
        ('heading is not definition', valid + '\n## B99\n', {'B1'}),
        ('comment example', '<!--\n' + valid.replace('B1', 'B99') + '-->\n' + valid, {'B1'}),
        ('fenced example', '```md\n' + valid.replace('B1', 'B99') + '```\n' + valid, {'B1'}),
        ('tilde example', '~~~md\n' + valid.replace('B1', 'B99') + '~~~\n' + valid, {'B1'}),
        ('short fence is not close', '````md\n```\n' + valid.replace('B1', 'B99') + '````\n' + valid, {'B1'}),
        ('fence within comment', '<!--\n```\n' + valid.replace('B1', 'B99') + '-->\n' + valid, {'B1'}),
        ('comment within fence', '```html\n<!--\n```\n' + valid, {'B1'}),
        ('indented code is not table', '## 索引\n\n' + ''.join('    ' + line for line in (header + delimiter + row).splitlines(True)), None),
        ('empty', '', None),
        ('no index', header + delimiter + row, None),
        ('no rows', prefix, None),
        ('duplicate index', valid + valid, None),
        ('duplicate table', valid + '\n' + header + delimiter + row, None),
        ('duplicate ID', valid + row.replace('**B1**', 'B1'), None),
        ('wrong columns', valid.replace('| ID |', '| Reference |'), None),
        ('no delimiter', valid.replace(delimiter, ''), None),
        ('malformed ID', valid.replace('**B1**', '**B01**'), None),
        ('one sided bold', valid.replace('**B1**', '**B1'), None),
        ('no ID cell', valid.replace('**B1**', ''), None),
    ]
    problems = []
    for name, text, expected in cases:
        ids, errors = bottleneck_targets(text)
        if (expected is None and (not errors or ids)) or (expected is not None and (errors or ids != expected)):
            problems.append(f'bottleneck target self-test {name}: {sorted(ids)} / {errors}')
    return problems

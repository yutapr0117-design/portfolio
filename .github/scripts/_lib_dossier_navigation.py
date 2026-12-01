"""Resolve the dossier's inline Markdown links without treating their labels as targets."""
import html
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


_PATH = re.compile(r'(?<![\w./%:#~-])[\w./%~-]+\.md(?:[?#][^\s`<>()\[\]{}|,;]*)?(?![\w/%~-]|\.\w)')
_DESTINATION = re.compile(r'''\s*(?:<([^<>\n]*)>|([^\s<>]+?))(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'))?\s*''')


def _visible(text):
    """Remove fenced/indented examples, comments and reference definitions from this input profile."""
    lines, fence, comment = [], None, False
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            lines.append('')
            continue
        if not comment and marker and (marker[1][0] == '~' or '`' not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            lines.append('')
            continue
        visible, position = '', 0
        while position < len(line):
            mark = line.find('-->' if comment else '<!--', position)
            if mark < 0:
                visible += ' ' * (len(line) - position) if comment else line[position:]
                break
            end = mark + (3 if comment else 4)
            visible += ' ' * (end - position) if comment else line[position:mark] + ' ' * 4
            position, comment = end, not comment
        # Reference-style links and indented code are outside the supported index syntax.
        lines.append('' if re.match(r'^(?: {4}|\t| {0,3}\[[^\]]+\]:)', visible) else visible)
    return '\n'.join(lines)


def _local_path(destination, source):
    """Resolve relative repository paths; a URL with the same basename is not that file."""
    destination = html.unescape(re.sub(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]^_`{|}~])', r'\1', destination))
    if re.search(r'%(?![0-9a-fA-F]{2})|[\x00-\x20\\]', destination):
        return None
    try:
        uri = urlsplit(destination)
        if uri.scheme or uri.netloc or uri.path.startswith('/'):
            return None
        path = unquote(uri.path, errors='strict')
        if path.startswith('/') or re.search(r'[\x00-\x1f\\]', path):
            return None
        return (source.parent / path).resolve() if path else source.resolve()
    except (ValueError, UnicodeError, OSError):
        return None


def _closing(text, start, opening, closing):
    """Find balanced delimiters on this line, respecting backslash escapes."""
    depth, position = 1, start + 1
    while position < len(text) and text[position] != '\n':
        if text[position] == '\\':
            position += 2
            continue
        depth += (text[position] == opening) - (text[position] == closing)
        if depth == 0:
            return position
        position += 1
    return None


def document_references(text, source):
    """Return (inline-link targets, bare .md references) in the dossier's supported syntax.

    Link labels, images, examples and unsupported reference/HTML links provide no
    target evidence. Bare file references remain available only to Check 459c;
    they do not establish a clickable index edge for Check 459 or 459b.
    """
    text, source = _visible(text), Path(source)
    links, bare, plain = set(), set(), []
    position = 0
    while position < len(text):
        char = text[position]
        end = None
        if char == '`':
            ticks = re.match(r'`+', text[position:])[0]
            close = re.search(r'(?<!`)' + re.escape(ticks) + r'(?!`)', text[position + len(ticks):])
            if close:
                start = position + len(ticks)
                content = text[start:start + close.start()].strip()
                if _PATH.fullmatch(content):
                    path = _local_path(content, source)
                    if path is not None:
                        bare.add(path)
                end = start + close.end()
        elif char == '[':
            close = _closing(text, position, '[', ']')
            if close is not None:
                end = close + 1
                if text[end:end + 1] == '(':
                    tail = _closing(text, end, '(', ')')
                    if tail is not None:
                        destination = _DESTINATION.fullmatch(text[end + 1:tail])
                        label_supported = not re.search(r'(?<!\\)[\[\]<>]', text[position + 1:close])
                        if destination and label_supported and text[max(0, position - 1):position] != '!':
                            path = _local_path(destination[1] if destination[1] is not None else destination[2], source)
                            if path is not None:
                                links.add(path)
                        end = tail + 1
                    else:
                        end = text.find('\n', end)
                        end = len(text) if end < 0 else end
                elif text[end:end + 1] == '[':
                    tail = _closing(text, end, '[', ']')
                    end = tail + 1 if tail is not None else len(text)
            else:
                end = text.find('\n', position)
                end = len(text) if end < 0 else end
        elif char == '<':
            anchor = re.match(r'<a\b[^>]*>.*?</a\s*>', text[position:], re.I | re.S)
            tag = anchor or re.match(r'<[^>\n]*>', text[position:])
            if not anchor and re.match(r'<a\b', text[position:], re.I):
                end = len(text)
            elif tag:
                end = position + tag.end()
        elif char == '\\' and position + 1 < len(text):
            end = position + 2
        if end is None:
            plain.append(char)
            position += 1
        else:
            plain.append(' ')
            position = end
    for match in _PATH.finditer(''.join(plain)):
        path = _local_path(match[0], source)
        if path is not None:
            bare.add(path)
    return links, bare


def navigation_selftest_errors():
    """Synthetic positive and negative examples; no repository document is rewritten."""
    source = Path('/synthetic/LICENSES/README.md')
    target = source.parent / 'target.md'
    cases = [
        ('normal', '[target](target.md)', True, False),
        ('label-code', '[`target.md`](target.md)', True, False),
        ('wrong-label', '[`target.md`](other.md)', False, False),
        ('unrelated-label', '[Read this](target.md)', True, False),
        ('dot', '[x](./target.md)', True, False),
        ('parent', '[x](../LICENSES/target.md)', True, False),
        ('fragment', '[x](target.md#section)', True, False),
        ('query', '[x](target.md?plain=1#section)', True, False),
        ('encoded', '[x](%74arget.md)', True, False),
        ('angle-title', '[x](<target.md> "Read more")', True, False),
        ('external', '[target.md](https://example.org/target.md)', False, False),
        ('network', '[target.md](//example.org/target.md)', False, False),
        ('root', '[target.md](/LICENSES/target.md)', False, False),
        ('encoded-root', '[target.md](%2Fsynthetic%2FLICENSES%2Ftarget.md)', False, False),
        ('other-directory', '[target.md](other/target.md)', False, False),
        ('bad-percent', '[target.md](%7target.md)', False, False),
        ('bad-utf8', '[target.md](%FFtarget.md)', False, False),
        ('image', '![target.md](target.md)', False, False),
        ('nested-link', '[outer [inner](other.md)](target.md)', False, False),
        ('comment', '<!-- [target.md](target.md) -->', False, False),
        ('fence', '```md\n[target.md](target.md)\n```', False, False),
        ('indent', '    [target.md](target.md)', False, False),
        ('code-example', '`[target.md](target.md)`', False, False),
        ('escaped', r'\[target.md](target.md)', False, True),
        ('bare-code', '`target.md`', False, True),
        ('bare-fragment', '`target.md#section`', False, True),
        ('bare-text', 'Read target.md next.', False, True),
        ('bare-period', 'Read target.md.', False, True),
        ('bare-query', '`other.md?name=target.md`', False, False),
        ('other-bare', '`other/target.md`', False, False),
        ('external-bare', 'https://example.org/target.md', False, False),
        ('suffix', 'target.md.backup', False, False),
        ('reference', '[target.md][ref]\n[ref]: target.md', False, False),
        ('html', '<a href="target.md">target.md</a>', False, False),
        ('unclosed-html', '<a href="other.md">target.md', False, False),
        ('malformed', '[target.md](other.md', False, False),
        ('independent-bare', '[target.md](other.md) and `target.md`', False, True),
    ]
    failures = []
    for label, text, linked, named in cases:
        links, bare = document_references(text, source)
        if (target in links, target in bare) != (linked, named):
            failures.append(label)
    return failures

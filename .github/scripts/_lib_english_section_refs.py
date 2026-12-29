"""English section-reference expansion used by the ACD clause dependency report."""
import re

# 条・節の参照。列挙、to/through の範囲、節全体への参照を元の本文の表記から読む。
# 項の印 (2.5(c)) も単位に含める (2026-12-04・機械層): 「Sections 2.5(c) and 2.6」の (c) で連なりが切れ、2 つ目の 2.6 を参照と
#   数えなかった (T177 (b′) の測りで 2.6 を参照する 6.3・7.2(c) を落とした)。条への展開では印を外す
_REF_UNIT = r"\d+(?:\.\d+)?(?:\([a-z]\))?"
_REF_ITEM = _REF_UNIT + r"(?:\s+(?:to|through)\s+" + _REF_UNIT + r")?"
SECTION_REFERENCE = re.compile(r"\bSections?\s+(" + _REF_ITEM +
                  r"(?:(?:,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)" + _REF_ITEM + r")*)(?![\w.]\d)")


def numbering_errors(body: str, baseline: str = "") -> list[str]:
    r"""Spot lost or duplicated clause and paragraph numbers in the operative text.

    Check source order, independently of whether the missing text is cited.
    With an explicit baseline also check missing tails, without pinning counts.

    >>> doc = '1. TERMS\n  1.1  One\n       (a)  A\n            (a) does not count.\n       (b)  B\n  1.2  Two'
    >>> numbering_errors(doc + '\n2. USE\n  2.1  Use\n       (a)  A')
    []
    >>> numbering_errors(doc.replace('  1.2', '  1.3'))
    ['expected 1.2, found 1.3']
    >>> numbering_errors(doc.replace('  1.2', '  2.2'))
    ['expected 1.2, found 2.2']
    >>> numbering_errors(doc.replace('(b)  B', '(a)  B'))
    ['expected 1.1(b), found 1.1(a)']
    >>> numbering_errors(doc.replace('(a)  A\n', ''))
    ['expected 1.1(a), found 1.1(b)']
    >>> numbering_errors(doc.split('  1.2')[0], doc)
    ['missing from baseline numbering: 1.2']
    >>> numbering_errors(doc.replace('       (b)  B', ''), doc)
    ['missing from baseline numbering: 1.1(b)']
    >>> numbering_errors(doc, doc)
    []
    >>> numbering_errors(doc, 'pointer only')
    ['cannot read baseline numbering']
    >>> numbering_errors('  4.3  Standalone clause')
    []
    """
    present, errors = _numbering(body)
    if baseline:
        expected, problems = _numbering(baseline)
        if problems or not expected:
            errors.append("cannot read baseline numbering")
        elif expected - present:
            errors.append("missing from baseline numbering: " + ", ".join(sorted(expected - present)))
    return errors


def _numbering(body: str) -> tuple[set[str], list[str]]:
    present, errors = set(), []
    section = parent = None
    for line in body.splitlines():
        if match := re.match(r"^(\d+)\. [A-Z]", line):
            section, parent, minor = match[1], None, 1
        elif section and (match := re.match(r"^  (\d+)\.(\d+)(?:\s|$)", line)):
            parent = match[1] + "." + match[2]
            present.add(parent)
            expected = f"{section}.{minor}"
            if parent != expected:
                errors.append(f"expected {expected}, found {parent}")
            # Resynchronise after a gap so later valid labels do not all fail.
            minor = int(match[2]) + 1
            letter = "a"
        elif parent and (match := re.match(r"^ {7}\(([a-z])\)(?: {2,}|$)", line)):
            present.add(f"{parent}({match[1]})")
            if match[1] != letter:
                errors.append(f"expected {parent}({letter}), found {parent}({match[1]})")
            letter = chr(ord(match[1]) + 1)
    return present, errors


def referenced_clauses(expression: str, clause_ids) -> set[str]:
    """Expand only clauses present in the supplied text; a section includes its actual clauses.

    >>> ids = ['3.1', '3.2', '4.1', '5.1', '6.1', '8.1', '8.2', '8.3', '8.4', '9.1']
    >>> sorted(referenced_clauses('8.1 to 8.4', ids))
    ['8.1', '8.2', '8.3', '8.4']
    >>> sorted(referenced_clauses('3 to 5 and 8', ids))
    ['3.1', '3.2', '4.1', '5.1', '8.1', '8.2', '8.3', '8.4']
    >>> sorted(referenced_clauses('8.1, 8.3 and 9.1', ids))
    ['8.1', '8.3', '9.1']
    >>> sorted(referenced_clauses('8.3 through 9.1', ids))
    ['8.3', '8.4', '9.1']
    >>> referenced_clauses('8.4 to 8.1', ids)
    set()
    >>> referenced_clauses('11', ids)
    set()
    >>> referenced_clauses('8.12', ids)
    set()
    >>> sorted(referenced_clauses('3', ids))
    ['3.1', '3.2']
    >>> sorted(referenced_clauses('2.5(c) and 2.6', ['2.5', '2.6']))
    ['2.5', '2.6']
    >>> SECTION_REFERENCE.search("as to Sections 2.5(c) and 2.6, any person").group(1)
    '2.5(c) and 2.6'
    """
    keys = {key: tuple(map(int, key.split('.'))) for key in clause_ids}
    found = set()
    for part in re.split(r',\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+', expression):
        ends = re.split(r'\s+(?:to|through)\s+', re.sub(r'\([a-z]\)', '', part.strip()))
        points = [tuple(map(int, end.split('.'))) for end in ends]
        if len(points) == 1:
            point = points[0]
            found.update(key for key, value in keys.items() if value[:len(point)] == point)
        elif len(points) == 2 and len(points[0]) == len(points[1]):
            low, high = points
            found.update(key for key, value in keys.items() if low <= value[:len(low)] <= high)
    return found


def unresolved_references(body: str, clauses: dict[str, str]) -> list[tuple[str, str]]:
    r"""Check each explicitly named target before expansion can discard it.

    Use the operative text for paragraph labels. A mention inside a sentence
    (or its indented continuation) does not define a paragraph in that clause.

    >>> raw = "  2.5  Text\n       (a)  First\n            (b) is a mention.\n       (c)  Last"
    >>> ids = dict.fromkeys(['1.1', '2.5', '2.6', '2.8', '3.1'], '')
    >>> def check(expr):
    ...     return unresolved_references(raw, {**ids, '1.1': 'Sections ' + expr + '.'})
    >>> check('2.5(a), 2.6, and 3')
    []
    >>> check('2.5(a), 2.9, or 3.4')
    [('1.1', '2.9'), ('1.1', '3.4')]
    >>> check('2.5(b) and 2.6')
    [('1.1', '2.5(b)')]
    >>> check('2.5(a) through 2.5(c)')
    [('1.1', '2.5(a) through 2.5(c)')]
    >>> check('2.5 to 2.8')
    [('1.1', '2.5 to 2.8')]
    >>> check('2.8 to 2.5 and 2.6')
    [('1.1', '2.8 to 2.5')]
    >>> check('1 to 3')
    []
    >>> check('1 to 4')
    [('1.1', '4')]
    >>> check('1 to 3 and 2.5(a) or 2.5(c)')
    []
    """
    sections = {number.split('.')[0] for number in clauses}
    targets = sections | set(clauses)
    parent = None
    for line in body.splitlines():
        if match := re.match(r"^  (\d+\.\d+)(?:\s|$)", line):
            parent = match[1]
        elif re.match(r"^\d+\. [A-Z]", line):
            parent = None
        elif parent in clauses and (label := re.match(r"^ {7}(\([a-z]\))\s+", line)):
            targets.add(parent + label[1])

    def valid_range(first, last):
        # Bound work by the actual text, even for an accidentally huge endpoint.
        if '(' in first or '(' in last:
            if '(' not in first or '(' not in last or first[:-3] != last[:-3]:
                return False
            lo, hi = ord(first[-2]), ord(last[-2])
            return lo <= hi and all(first[:-3] + f"({chr(i)})" in targets for i in range(lo, hi + 1))
        a, b = tuple(map(int, first.split('.'))), tuple(map(int, last.split('.')))
        if len(a) != len(b) or a > b:
            return False
        if len(a) == 2 and a[0] == b[0]:
            return b[1] - a[1] < len(clauses) and all(
                f"{a[0]}.{n}" in clauses for n in range(a[1], b[1] + 1))
        return b[0] - a[0] < len(sections) and all(str(n) in sections for n in range(a[0], b[0] + 1))

    problems = []
    for origin, text in clauses.items():
        for match in SECTION_REFERENCE.finditer(text):
            for item in re.finditer(_REF_ITEM, match[1]):
                ends = re.findall(_REF_UNIT, item[0])
                missing = [end for end in ends if end not in targets]
                if missing:
                    problems.extend((origin, end) for end in missing)
                elif len(ends) == 2 and not valid_range(*ends):
                    problems.append((origin, item[0]))
    return problems

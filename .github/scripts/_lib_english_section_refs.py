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

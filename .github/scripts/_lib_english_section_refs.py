"""English section-reference expansion used by the ACD clause dependency report."""
import re

# 条・節の参照。列挙、to/through の範囲、節全体への参照を元の本文の表記から読む。
# 項の印 (2.5(c)) も単位に含める (2026-12-04・機械層): 「Sections 2.5(c) and 2.6」の (c) で連なりが切れ、2 つ目の 2.6 を参照と
#   数えなかった (T177 (b′) の測りで 2.6 を参照する 6.3・7.2(c) を落とした)。条への展開では印を外す
_REF_UNIT = r"\d+(?:\.\d+)?(?:\([a-z]\))?"
_REF_ITEM = _REF_UNIT + r"(?:\s+(?:to|through)\s+" + _REF_UNIT + r")?"
SECTION_REFERENCE = re.compile(r"\bSections?\s+(" + _REF_ITEM +
                  r"(?:(?:,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)" + _REF_ITEM + r")*)(?![\w.]\d)")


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


def unresolved_references(clauses: dict[str, str], body: str) -> list[tuple[str, str]]:
    r"""Find broken list members, range ends and paragraph labels in an ACD draft.

    The dependency report can use partial expansions. The guard must check
    each named target, even when another target in the same list exists.
    Pass the operative text with its original indentation for paragraph heads.

    >>> body = "  2.5  Promise:\n       (a)  One.\n       (b)  Two.\n            (c) is a continuation.\n  2.6  Other.\n       (c)  Three."
    >>> def check(expr):
    ...     return unresolved_references({'2.5': '', '2.6': '', '3.1': 'Sections ' + expr + '.'}, body)
    >>> check('2.5(a), 2.5(b) and 2.6(c)')
    []
    >>> check('2.5(a), 2.9 and 2.6')
    [('3.1', '2.9')]
    >>> check('2.5(c) or 2.6(c)')
    [('3.1', '2.5(c)')]
    >>> check('2.5(b) through 2.5(a)')
    [('3.1', '2.5(b) through 2.5(a)')]
    >>> check('2 to 3')
    []
    >>> check('2 to 4')
    [('3.1', '2 to 4')]
    >>> check('2.4 through 2.6 or 3.1')
    [('3.1', '2.4 through 2.6')]
    >>> check('2.6 to 2.5 and 3.1')
    [('3.1', '2.6 to 2.5')]
    >>> check('2.5(C) and 2.6')
    [('3.1', '2.5(C)')]
    >>> check('2.6, 2.5(cc) and 3')
    [('3.1', '2.5(cc)')]
    >>> check('2.5(a) through 2.5(3)')
    [('3.1', '2.5(a) through 2.5(3)')]
    >>> check('2.5(a)(i) or 2.6')
    [('3.1', '2.5(a)(i)')]
    >>> check('2.5(c1)')
    [('3.1', '2.5(c1)')]
    >>> check('2.5(a) (example)')
    []
    >>> check('2.5 and 2.8 or 2.9')
    [('3.1', '2.8'), ('3.1', '2.9')]
    """
    # ACD の小項目は 7 字下げ。§2.5(a) の続きの行頭にある「(a) does」は見出しではない。
    labels = set()
    current = None
    for line in body.splitlines():
        if match := re.match(r"^  (\d+\.\d+)\b", line):
            current = match.group(1)
        elif re.match(r"^\d+\. [A-Z]", line):
            current = None
        elif current and (label := re.match(r"^ {7}(\([a-z]\))(?: {2,}|$)", line)):
            labels.add(current + label.group(1))

    targets = set(clauses) | {key.split('.')[0] for key in clauses} | labels
    broken = []
    for source, text in clauses.items():
        for ref in SECTION_REFERENCE.finditer(text):
            # The parser can stop at the valid prefix of 2.5(cc) or 2.5(a)(i).
            # Report the whole target, but leave a separate parenthesis alone.
            suffix = re.match(r"(?:\([A-Za-z0-9]+\))+", text[ref.end():])
            for part in re.finditer(_REF_ITEM, ref[1]):
                item = part[0]
                if suffix and part.end() == len(ref[1]):
                    broken.append((source, item + suffix[0]))
                    continue
                ends = re.findall(_REF_UNIT, item)
                if any(end not in targets for end in ends):
                    broken.append((source, item))
                elif len(ends) == 2:
                    # A valid neighbour cannot rescue a reversed or mixed-level range.
                    left, right = ends
                    if (not referenced_clauses(item, clauses) or
                            (left.endswith(")") and right.endswith(")") and
                             left[:-3] == right[:-3] and left > right)):
                        broken.append((source, item))
    return broken

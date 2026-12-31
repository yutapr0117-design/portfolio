"""English section-reference expansion used by the ACD clause dependency report."""
import re

# 条・節の参照。列挙、to/through の範囲、節全体への参照を元の本文の表記から読む。
# 項の印 (2.5(c)) も単位に含める (2026-12-04・機械層): 「Sections 2.5(c) and 2.6」の (c) で連なりが切れ、2 つ目の 2.6 を参照と
#   数えなかった (T177 (b′) の測りで 2.6 を参照する 6.3・7.2(c) を落とした)。条への展開では印を外す
_REF_UNIT = r"\d+(?:\.\d+)?(?:\([a-z]\))?"
_REF_ITEM = _REF_UNIT + r"(?:\s+(?:to|through)\s+" + _REF_UNIT + r")?"
SECTION_REFERENCE = re.compile(r"\bSections?\s+(" + _REF_ITEM +
                  r"(?:(?:,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)" + _REF_ITEM + r")*)(?!\w|\.\d|\()")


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
    >>> [SECTION_REFERENCE.findall("Section " + s) for s in ("3.12.1", "3.12a", "3.12(b)(i)")]
    [[], [], []]
    >>> SECTION_REFERENCE.findall("Section 3.12. Section 2.5(c)'s covenant.")
    ['3.12', '2.5(c)']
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

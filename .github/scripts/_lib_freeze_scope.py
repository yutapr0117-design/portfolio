"""Map a descriptor's exclusions to clauses by identity, without relying on list order."""
from __future__ import annotations


OUT_OF_SCOPE_1_5 = {
    "trademarks, service marks, trade names, logos, personal names": "6.2",
    "data protection, privacy, publicity, personality rights": "6.4",
    "rights held by anyone other than the Dedicator": "6.1",
    "moral rights, beyond the waiver and covenant stated": "2.6",
}


def recite_out_of_scope(entries: list[dict]) -> None:
    """Recognize every exclusion exactly once before changing any clause reference."""
    if not isinstance(entries, list) or any(not isinstance(x, dict) for x in entries):
        raise SystemExit("記述子の outOfScope は項目の配列でなければならない")
    names = [x.get("what") for x in entries]
    if (any(not isinstance(name, str) for name in names)
            or len(names) != len(OUT_OF_SCOPE_1_5)
            or set(names) != set(OUT_OF_SCOPE_1_5)):
        raise SystemExit("記述子の outOfScope が既知の4種類を一度ずつ挙げていない")
    for entry in entries:
        entry["clause"] = OUT_OF_SCOPE_1_5[entry["what"]]


def selftest_errors() -> list[str]:
    """Exercise all 24 legal orders and reject missing, duplicate or unknown identities."""
    from copy import deepcopy
    from itertools import permutations

    expected = dict(OUT_OF_SCOPE_1_5)
    original = [{"what": name, "clause": "old", "note": "keep"} for name in expected]
    errors = []
    for index, order in enumerate(permutations(original)):
        rows = deepcopy(list(order))
        recite_out_of_scope(rows)
        if ({x["what"]: x["clause"] for x in rows} != expected
                or [x["what"] for x in rows] != [x["what"] for x in order]
                or any(x["note"] != "keep" for x in rows)):
            errors.append(f"outOfScope order {index}: identity, order or other field changed")
    invalid = [[], original[:-1], original + [original[0]],
               original[:-1] + [original[0]], original[:-1] + [{"what": "unknown", "clause": "old"}],
               original[:-1] + [{"clause": "old"}], original[:-1] + [{"what": [], "clause": "old"}],
               original[:-1] + [None], {"what": "not an array"}]
    for index, value in enumerate(invalid):
        rows = deepcopy(value)
        before = deepcopy(rows)
        try:
            recite_out_of_scope(rows)
        except SystemExit:
            if rows != before:
                errors.append(f"outOfScope invalid {index}: modified before rejection")
        else:
            errors.append(f"outOfScope invalid {index}: accepted")
    return errors

"""Map a descriptor's exclusions to clauses by identity, without relying on list order.

記述子を 1.5 の条の番号へ書き換える表 (CLAUSES_1_5・recite_1_5) と、次版の記述子の再頒布注 (TEXT_REDISTRIBUTION_*) も
ここに置く (2026-12-22・prepare_version_freeze.py から無改変で移した。そちらは import して同じ名で持つ)。
"""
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


# 次版の記述子の textRedistribution の注 (errata E10 を閉じる鍵・§16.4 の機械可読の写し)。Check 451g が、草案の §16.4 の鍵の語を
#   この注が落としていないかを照らす (2026-11-16・9b: 1.4 草案の §16.4 は「ACD- を含む・大文字小文字を問わない・前の Steward・
#   折り返しは改変でない」へ動いたが、注は「ACD- で始まる」のまま残っていた —— 確定すると記述子が本文と違うことを言う)
TEXT_REDISTRIBUTION_NOTE = (
    "Anyone may copy and distribute the text of this Dedication verbatim. A modified text may not be distributed under a name "
    "that contains \"Autonomous Commons Dedication\" or an identifier that contains \"ACD-\" followed by a digit, in either case "
    "regardless of case. Making a modified text is not restricted, and one may be distributed under any other name and "
    "identifier. Differences of line breaking, indentation, or markup are not modifications. "
    "Not modified texts: a translation that is identified as one and states that the English text prevails; a "
    "re-encoding that is identified as one and leaves the words unchanged; and a new version that the Steward publishes under "
    "a version number and identifier that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has "
    "borne. This restriction concerns the text of this Dedication as a document; it is not a term of the Work (section 10.7).")
# 草案の §16.4 に在れば注にも在るべき語 (Check 451g)
#   語は部分の分かる句の、言い換えの組にする ("contains" だけだと識別子の側を「begins with」へ戻しても通った・2026-11-16。句 1 つだと
#   1.6 草案の §10.5 の言い換え "identifier containing" に当たらず、同じ mutation が週次の probe で SURVIVED した・2026-12-21・#10099)。
#   組のどれかが草案に在れば組のどれかが注に要る。名前と識別子の 2 組 (REQUIRED・E10 の鍵) が草案に無ければ空の照らしとして RED
TEXT_REDISTRIBUTION_TERMS = (("name that contains", "name containing"), ("identifier that contains", "identifier containing"),
                             "regardless of case", ("any other name and identifier", "any name and identifier"), "version number and identifier",
                             "a former Steward", "translation", "re-encoding", "draft identified as such", ("Differences of line breaking, indentation, or markup are not modifications", "Line breaks, indentation and markup do not count as modifications"))
TEXT_REDISTRIBUTION_REQUIRED = TEXT_REDISTRIBUTION_TERMS[:2]


# 1.5 の書き直し (2026-11-24・議題 15) の条の番号。記述子の key ごとに 1.5 の条を置く (1 つの旧条が複数の新条へ分かれるので、
#   条から条への写しでは決まらない)。1.4 以前から引き継いだ key がここに無ければ descriptor() が止まる
CLAUSES_1_5 = {
    "reusableByAnyone": "10.3",
    **{k: "2.2" for k in ("use", "studyAndAnalysis", "reverseEngineering", "reproduction", "modification", "distribution",
                          "commercialUse", "computationalUse", "machineLearningTraining", "textAndDataMining",
                          "databaseExtraction")},
    "sublicensing": "2.4", "relicensingUnderAnyTerms": "4.3", "modelAndOutputUnencumbered": "4.1",
    "patentUse": "2.3", "patentUseForTraining": "2.3",
    **{k: "4.2" for k in ("attribution", "noticeRetention", "stateChanges", "sourceDisclosure", "reciprocalLicensing",
                          "actOfAcceptance", "fieldOfUseRestriction")},
    "tdmReservation": "3.1", "patentRetaliation": "4.1", "termination": "4.1", "trademarkGrant": "6.2",
    "governingLawSpecified": "9.3", "textRedistribution": "10.5",
    "noAssertionOfCoveredRights": "2.5", "noCollateralObligationByDedicator": "5.1",
    "noAssertionOfLicensedPatentClaims": "2.5",
    "rightAssertedByDedicator": "3.2", "recipientMustDetermineWhichParts": "3.2",
    "warranty": "8.1", "liability": "8.2",
}


def recite_1_5(d: dict) -> None:
    """記述子の clause を 1.5 の番号へ。key が一覧に無ければ止める (古い番号のまま残すと 451 が別の条を指す記述子を通しうる)。"""
    # Validate the entire plan before mutating an entry shared with the caller.
    updates = []
    for part in [d] + [x for x in d.values() if isinstance(x, dict)]:
        for k, x in part.items():
            if isinstance(x, dict) and "clause" in x:
                if k not in CLAUSES_1_5:
                    raise SystemExit(f"記述子の key {k} の 1.5 の条が CLAUSES_1_5 に無い")
                drop = k != "textRedistribution" and "Section 5.2" in x.get("note", "")
                updates.append((x, CLAUSES_1_5[k], drop))
    recite_out_of_scope(d["outOfScope"])
    for entry, target, drop in updates:
        entry["clause"] = target
        if drop:
            entry.pop("note", None)


def selftest_errors() -> list[str]:
    """Exercise all 24 legal orders and reject missing, duplicate or unknown identities."""
    from copy import deepcopy
    from itertools import permutations

    for tail in ({"unknown": {"clause": "old"}}, {"outOfScope": []}):
        probe = {"use": {"clause": "old", "note": "Section 5.2"}, **tail}
        before = deepcopy(probe)
        try:
            recite_1_5(probe)
        except SystemExit:
            if probe != before:
                return ["failed recitation mutated the input"]
        else:
            return ["incomplete recitation accepted"]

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

"""Read existing errata closure markers without treating explicit negations as closure.

Each caller supplies its existing marker grammar. Only the adjacent English
not / not yet / never / no longer forms and the listed Japanese suffixes are
filtered. This does not infer chronology, quotations, reopening or resolution
from arbitrary prose. Run --self-test for legacy/new predicate and consumer
contrasts; all generated documents in those contrasts live in a temporary tree.
"""
from __future__ import annotations

import re


def closure_matches(pattern: str, text: str) -> list[re.Match]:
    """Return affirmative marker matches in order, preserving capture groups.

    A directly attached parenthesized annotation (such as a closure date) and
    Markdown emphasis do not hide a negating suffix. Negation in another clause
    does not negate this marker. Unsupported prose still needs human review.
    """
    out = []
    for mark in re.finditer(pattern, text):
        before = re.sub(r"[*\x60]", "", text[:mark.start()])
        if re.search(r"\b(?:not(?: yet)?(?: been)?|never(?: been)?|no longer)\s*['\"“‘]?\s*$",
                     before, re.I):
            continue
        after = re.sub(r"^[\s*\x60'\"”’」』]+", "", text[mark.end():])
        # SELF-AUDIT's existing pattern includes the opening parenthesis.
        if mark.group(0).endswith(("（", "(")):
            after = mark.group(0)[-1] + after
        after = re.sub(r"^[（(][^()（）|\n]*[）)]", "", after)
        after = re.sub(r"^[\s*\x60'\"”’」』]+", "", after)
        if re.match(r"(?:と(?:は)?(?:言|い)えない|わけで(?:は)?ない|という記録はない|ことにはならない)", after):
            continue
        if re.match(r"(?:と(?:は)?(?:断定|確認)できない|か(?:どうか)?は未確認)", after):
            continue
        out.append(mark)
    return out


def _self_test() -> int:
    from contextlib import ExitStack
    import importlib
    import json
    from pathlib import Path
    import tempfile
    from types import SimpleNamespace
    from unittest.mock import patch

    jp = r"(\d+\.\d+) 草案で閉じた"
    report_pattern = r"で閉じた|[Cc]losed in (?:the )?(?:frozen )?1\.\d"
    audit_pattern = r"\*\*\d+\.\d+ 草案で閉じた（"
    cases = [
        (jp, "1.5 草案で閉じた", True, True),
        (jp, "**1.5 草案で閉じた（2026-11-25）**", True, True),
        (jp, "1.5 草案で閉じたとは言えない", True, False),
        (jp, "1.5 草案で閉じたとは断定できない", True, False),
        (jp, "**1.5 草案で閉じた（確認日）**とは確認できない", True, False),
        (jp, "1.5 草案で閉じたかは未確認", True, False),
        (jp, "1.5 草案で閉じた。次の版の採否は未確認", True, True),
        (jp, "1.5 草案で閉じたと言えない", True, False),
        (jp, "1.5 草案で閉じたとはいえない", True, False),
        (jp, "1.5 草案で閉じたわけではない", True, False),
        (jp, "1.5 草案で閉じたという記録はない", True, False),
        (jp, "1.5 草案で閉じたことにはならない", True, False),
        (jp, "**1.5 草案で閉じた（2026-11-25）**とは言えない", True, False),
        (jp, "「1.5 草案で閉じた」とは言えない", True, False),
        (jp, "1.5 草案で閉じた。承認されたとは言えない。", True, True),
        (jp, "承認は無い。1.5 草案で閉じた", True, True),
        (jp, "1.5 草案で閉じたとは言えない。1.6 草案で閉じた。", True, True),
        (jp, "まだ開いている", False, False),
        (report_pattern, "Closed in 1.5", True, True),
        (report_pattern, "closed in the frozen 1.4", True, True),
        (report_pattern, "not closed in 1.5", True, False),
        (report_pattern, "Not yet closed in 1.5", True, False),
        (report_pattern, "has not been closed in 1.5", True, False),
        (report_pattern, "never closed in the frozen 1.4", True, False),
        (report_pattern, "no longer closed in 1.5", True, False),
        (report_pattern, "not **closed in 1.5**", True, False),
        (report_pattern, "not only closed in 1.5 but documented", True, True),
        (report_pattern, "not approved; Closed in 1.5", True, True),
        (report_pattern, "not closed in 1.4; Closed in 1.5", True, True),
        (report_pattern, "1.5 草案で閉じたとは言えない", True, False),
        (audit_pattern, "**1.5 草案で閉じた（2026-11-25）**", True, True),
        (audit_pattern, "**1.5 草案で閉じた（2026-11-25）**とは言えない", True, False),
        (audit_pattern, "**起草では閉じない**", False, False),
    ]
    failures = []
    for i, (pattern, value, old, new) in enumerate(cases, 1):
        actual = (bool(re.search(pattern, value)), bool(closure_matches(pattern, value)))
        if actual != (old, new):
            failures.append(f"marker {i}: {actual!r} != {(old, new)!r}")
    ordered = [
        ("1.5 草案で閉じたかどうかは未確認。1.6 草案で閉じた。", ["1.6"]),
        ("1.2 草案で閉じた。1.3 草案で閉じた。", ["1.2", "1.3"]),
        ("1.2 草案で閉じたとは言えない。1.3 草案で閉じた。", ["1.3"]),
        ("1.2 草案で閉じた。1.3 草案で閉じたとは言えない。", ["1.2"]),
    ]
    for value, want in ordered:
        got = [m.group(1) for m in closure_matches(jp, value)]
        if got != want:
            failures.append(f"ordered markers: {got!r} != {want!r}")

    names = ("_lib_dossier", "_lib_draft_counts", "prepare_version_freeze", "generate_status",
             "measure_legal_uncertainty", "list_open_items", "checks_license_self_reporting", "checks_license_draft")
    modules = {name: importlib.import_module(name) for name in names}
    dossier, draft, freeze, status, uncertainty, pending, reporting, draft_check = (modules[n] for n in names)
    rows = ("| E1 | §1 | body | successor | 1.5 草案で閉じたとは言えない |\n"
            "| E2 | §2 | body | successor | **1.5 草案で閉じた（2026-11-25）**わけではない |\n"
            "| E3 | §3 | body | successor | **1.5 草案で閉じた（2026-11-25）** |\n")

    def document(count, ids):
        return ("**Three items are recorded, and all three are unrepaired in 1.0.**\n"
                f"**{count} of them ({ids}) are closed in later drafts.** E1 and E2 remain open.\n" + rows)

    audit = ("### 🔴 negative\n**1.5 草案で閉じた（2026-11-25）**とは言えない\n"
             "### 🔴 affirmative\n**1.5 草案で閉じた（2026-11-25）**\n")
    evidence = {}
    # Legacy mode restores the exact old search semantics in the revised
    # consumers. It is a predicate contrast, not execution of an old checkout.
    legacy = lambda pattern, text: list(re.finditer(pattern, text))
    root = Path(__file__).resolve().parents[2]
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp)
        licenses = tree / "LICENSES"
        licenses.mkdir()
        er = licenses / "ACD-1.0.errata.md"
        (licenses / "ACD-1.1-SELF-AUDIT.md").write_text(audit, encoding="utf-8")
        for name in ("QUESTIONS-FOR-COUNSEL.md", "QUESTIONS-FOR-PRACTITIONERS.md"):
            (licenses / name).write_text("", encoding="utf-8")
        for mode, matcher in (("legacy", legacy), ("affirmative", closure_matches)):
            er.write_text(document("three", "E1, E2, E3"), encoding="utf-8")
            with ExitStack() as stack:
                for module in modules.values():
                    stack.enter_context(patch.object(module, "closure_matches", matcher))
                for module in (freeze, uncertainty, pending):
                    stack.enter_context(patch.object(module, "L", licenses))
                stack.enter_context(patch.object(status, "ROOT", tree))
                counts = dossier.dossier_counts(licenses)
                _, closed, unmarked, _ = freeze.errata_closures()
                measured, problems = uncertainty.count()
                sites = dossier.count_sites(licenses)
                pre = "Changes in this draft\n- errata E3\nThis draft:"
                extra = "Changes in this draft\n- errata E1, E2, E3\nThis draft:"
                got = {
                    "closed": counts["closed"], "versions": closed, "unmarked": unmarked,
                    "uncertainty_items": sorted(k for t, _, k in uncertainty.open_items(
                        lambda rel: (licenses / rel).read_text(encoding="utf-8") if (licenses / rel).exists() else "") if t == "E"),
                    "uncertainty_count": sum(c["E"] for c in measured.values()),
                    "uncertainty_problems": problems,
                    "status_closed": int(re.search(r"うち (\d+) 件は次版", status.build_status()).group(1)),
                    "self_audit": [item[2] for item in pending.candidate_items()],
                    "draft_valid": not draft.errata_list_mismatch(pre, "1.5", er),
                    "draft_invalid": not draft.errata_list_mismatch(extra, "1.5", er),
                    "sync_closed": [s["new"] for s in sites if "閉じた" in s["what"]],
                }
                # The real Check 460(v) consumes these temporary fixture texts;
                # unrelated faces read the repository without changing it.
                for label, body in (("invalid", document("three", "E1, E2, E3")),
                                    ("valid", document("one", "E3"))):
                    faces = reporting._FaceTagged460()
                    ctx = SimpleNamespace(ROOT=root, check=lambda *a, **k: None, errors=[], warnings=[])
                    with patch.object(reporting, "errata_text", lambda _: body), \
                            patch.object(reporting, "_FaceTagged460", lambda: faces):
                        reporting.run(ctx)
                    got["check460v_" + label] = not any(str(msg).startswith("(v)") for msg in faces)
                # A synthetic extra row is supplied in memory to the real
                # Check 468(e); no repository document is rewritten.
                actual_errata = dossier.errata_text(root / "LICENSES")
                for label, ending in (("invalid", "とは言えない"), ("valid", "。")):
                    observed = []
                    ctx = SimpleNamespace(ROOT=root, check=lambda *a, **k: observed.append(a))
                    extra_row = f"| E999 | §1 | body | successor | 1.5 草案で閉じた{ending} |\n"
                    with patch.object(draft_check, "errata_text", lambda _: actual_errata + "\n" + extra_row):
                        draft_check.run(ctx)
                    observed = [a for a in observed if str(a[1]).startswith("Check 468:")]
                    got["check468e_" + label] = (len(observed) == 1
                        and str(observed[0][1]).startswith("Check 468:")
                        and "preamble の「Still open」が errata と食い違う" not in str(observed[0][2]))
                # Apply count_sites' absolute edits to a temporary document only.
                updated = er.read_text(encoding="utf-8")
                for site in sorted(sites, key=lambda s: s["start"], reverse=True):
                    updated = updated[:site["start"]] + site["new"] + updated[site["end"]:]
                er.write_text(updated, encoding="utf-8")
                got["sync_stable"] = all(s["old"] == s["new"] for s in dossier.count_sites(licenses))
                evidence[mode] = got
    common = {"uncertainty_problems": [], "sync_stable": True}
    expected = {
        "legacy": {**common, "closed": ["E1", "E2", "E3"], "versions": {"1.5": ["E1", "E2", "E3"]},
                   "unmarked": [], "uncertainty_items": [], "uncertainty_count": 0, "status_closed": 3,
                   "self_audit": [], "draft_valid": False, "draft_invalid": True,
                   "sync_closed": ["three", "E1, E2, E3"], "check460v_invalid": True, "check460v_valid": False,
                   "check468e_invalid": True, "check468e_valid": True},
        "affirmative": {**common, "closed": ["E3"], "versions": {"1.5": ["E3"]},
                        "unmarked": ["E1", "E2"], "uncertainty_items": ["E1", "E2"], "uncertainty_count": 2,
                        "status_closed": 1, "self_audit": ["negative"], "draft_valid": True, "draft_invalid": False,
                        "sync_closed": ["one", "E3"], "check460v_invalid": False, "check460v_valid": True,
                        "check468e_invalid": False, "check468e_valid": True},
    }
    for mode in expected:
        for key, want in expected[mode].items():
            if evidence[mode].get(key) != want:
                failures.append(f"{mode}.{key}: {evidence[mode].get(key)!r} != {want!r}")
    if failures:
        print("\n".join(failures))
        return 1
    print(json.dumps(evidence, ensure_ascii=False, sort_keys=True))
    total = len(cases) + len(ordered) + sum(len(v) for v in expected.values())
    print(f"errata closure self-test: {total} passed")
    return 0


if __name__ == "__main__":
    import sys
    if sys.argv[1:] in (["-h"], ["--help"]):
        print(__doc__)
    elif sys.argv[1:] == ["--self-test"]:
        sys.exit(_self_test())
    else:
        sys.exit("usage: _lib_errata_closure.py --self-test")

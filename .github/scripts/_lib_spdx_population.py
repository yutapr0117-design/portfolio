"""Validate SPDX approval flags before either gap tool selects its population."""
from __future__ import annotations


def approved_spdx_rows(licenses: list[dict]) -> list[dict]:
    """Return rows explicitly marked approved, retaining order and deprecated rows.

    A missing approval is unknown, so these full-population measurements stop.
    An absent deprecated flag retains the established false default; an explicit
    null or a non-boolean value never means false. Validate before filtering.
    """
    # Filtering first would hide a second row denying the same ID's approval.
    seen: dict[tuple[str, str], tuple[int, bool]] = {}
    approved = []
    for position, row in enumerate(licenses, 1):
        if not isinstance(row, dict):
            raise ValueError(f"SPDX license row {position} is not an object")
        lid = row.get("licenseId")
        for name, default in (("isOsiApproved", None), ("isDeprecatedLicenseId", False)):
            value = row.get(name, default)
            if type(value) is not bool:
                label = row.get("licenseId", f"row {position}")
                detail = repr(value) if name in row else "missing"
                raise ValueError(f"SPDX {label}: {name} must be a JSON boolean ({detail})")
            if isinstance(lid, str) and lid:
                first, original = seen.setdefault((lid, name), (position, value))
                if original != value:
                    raise ValueError(f"SPDX {lid}: conflicting {name} in rows {first} and {position}")
        if row["isOsiApproved"]:
            approved.append(row)
    return approved


def self_test() -> int:
    """Run both real CLI paths with fixed HTTP responses and an isolated cache."""
    import contextlib
    import io
    import json
    import os
    import runpy
    import sys
    import tempfile
    from pathlib import Path
    from unittest.mock import patch

    missing = object()
    # name, changed field, value, is valid, selected by all-approved / nondeprecated
    cases = [("approved true", "isOsiApproved", True, True, (2, 2)),
             ("approved false", "isOsiApproved", False, True, (1, 1)),
             ("approved missing", "isOsiApproved", missing, False, None),
             ("approved null", "isOsiApproved", None, False, None),
             ("approved zero", "isOsiApproved", 0, False, None),
             ("approved one", "isOsiApproved", 1, False, None),
             ("approved string", "isOsiApproved", "false", False, None),
             ("deprecated true", "isDeprecatedLicenseId", True, True, (2, 1)),
             ("deprecated false", "isDeprecatedLicenseId", False, True, (2, 2)),
             ("deprecated missing", "isDeprecatedLicenseId", missing, True, (2, 2)),
             ("deprecated null", "isDeprecatedLicenseId", None, False, None),
             ("deprecated zero", "isDeprecatedLicenseId", 0, False, None),
             ("deprecated one", "isDeprecatedLicenseId", 1, False, None),
             ("deprecated string", "isDeprecatedLicenseId", "false", False, None)]
    fixtures = []
    for name, field, value, valid, counts in cases:
        subject = {"licenseId": "Subject", "isOsiApproved": True, "isDeprecatedLicenseId": False}
        if value is missing:
            del subject[field]
        else:
            subject[field] = value
        fixtures.append((name, [subject], counts, None if valid else "must be a JSON boolean"))
    for field in ("isOsiApproved", "isDeprecatedLicenseId"):
        original = {"licenseId": "Subject", "isOsiApproved": True, "isDeprecatedLicenseId": False}
        changed = {**original, field: not original[field]}
        for pair in ([original, changed], [changed, original]):
            fixtures.append((f"{field} conflict, first={pair[0][field]}", pair, None,
                             f"SPDX Subject: conflicting {field} in rows 2 and 3"))

    failures, count = [], 0
    for name, subjects, counts, diagnostic in fixtures:
        valid = diagnostic is None
        index = {"licenseListVersion": "fixture", "releaseDate": "2000-01-01", "licenses": [
            {"licenseId": "Ordinary", "isOsiApproved": True, "isDeprecatedLicenseId": False}, *subjects]}
        for number, program in enumerate(("measure_gap_claim.py", "generate_gap_census.py")):
            with tempfile.TemporaryDirectory(prefix="spdx-flags-") as directory:
                cache, requests = Path(directory), []
                marker = cache / "_meta.json"
                marker.write_text("existing cache metadata\n", encoding="utf-8")

                def fixed_response(request, **unused):
                    url = request.full_url
                    requests.append(url)
                    if url.endswith("/commits/main"):  # 5364: 索引と本文を同じ upstream commit から取る
                        data = json.dumps({"sha": "a" * 40}).encode()
                    elif url.endswith("/licenses.json"):
                        data = json.dumps(index).encode()
                    elif url.endswith(".json"):
                        data = json.dumps({"licenseId": Path(url).stem, "licenseText": "Ordinary terms permit use."}).encode()
                    else:
                        data = b"Ordinary terms permit use.\n"
                    return io.BytesIO(data)

                path = Path(__file__).with_name(program)
                argv = [str(path)] + (["--fetch"] if number else [])
                out, err = io.StringIO(), io.StringIO()
                with patch.object(sys, "argv", argv), patch.dict(os.environ, GAP_CENSUS_CACHE=directory), \
                        patch("urllib.request.urlopen", side_effect=fixed_response), \
                        contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    try:
                        runpy.run_path(str(path), run_name="__main__")
                        code = 0
                    except SystemExit as exc:
                        code = exc.code
                count += 1
                ok = code == (0 if valid else 2)
                if valid:
                    ok = ok and (f"OSI-approved: {counts[0]}" in out.getvalue() if not number else
                                 json.loads(marker.read_text())["approved_nondeprecated"] == counts[1])
                else:
                    ok = ok and "STOP:" in err.getvalue() and diagnostic in err.getvalue()
                    ok = ok and not out.getvalue() and len(requests) == (2 if number else 1)  # census は commit の解決 + 索引の 2 要求
                    ok = ok and marker.read_text() == "existing cache metadata\n" and list(cache.iterdir()) == [marker]
                if not ok:
                    failures.append(f"{program}: {name}: rc={code}, out={out.getvalue()!r}, err={err.getvalue()!r}")
    for problem in failures:
        print("FAIL:", problem)
    print(f"SPDX population self-test: {count - len(failures)} / {count} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(self_test())

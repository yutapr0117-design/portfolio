#!/usr/bin/env python3
"""Exercise reviewed-text identification through its CLI without recording a reading.

Uses synthetic temporary catalogues and the public frozen sources in this checkout.
No network, git history, real received review or formal one-time reading is used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SEP = b"-" * 80 + b"\n"
OLD = b"Autonomous Commons Dedication\nVersion 9.8\n\n1.1 Old terms.\nEND OF TERMS\n"
BODY = b"Autonomous Commons Dedication\nVersion 9.9\n\n1.1 New terms.\nEND OF TERMS\n"
RAW = b"ACD-9.9 -- FROZEN TEXT.\nThe terms begin below.\n" + SEP + BODY
DRAFT = b"ACD-9.10 -- DRAFT.\n" + SEP + BODY.replace(b"9.9", b"9.10")
LIVE = {
    "1.0": ("924e6a90d05cbc5dd8a400b4e892d7f323581c281d585d55a093d65a997b2d8a", None),
    "1.1": ("79f54dc6cea8bde42df651ebbcccbf60aa943e44bf8219aed7e4caf4a2223b38", "c6f25cf702aff94cb9234ba76133af41f34fcc30cf64a5edf6be921726ebde4b"),
    "1.2": ("283e2063774428d4336767a19f61da57e72dc52c21f003cea0bb517651cef412", "a3ca608916a85a0d57e7e52ded50571a3045935165e804d1cedc9f3a2544d2eb"),
    "1.3": ("3b72d36b4962467365ff8742abe09d66eb577c7f7ae8617ea0c5adb02c8dfcfd", "6c271b4c28410877ccf4d975db81301d3632fdc5ee0cfbfbff115eb9615e037d"),
    "1.4": ("6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615", "ce76f3ab337c367741a6a1cea237657d371a3a193b43aa9fd2d34fdcfa8b962f"),
}
CASES = (
    "full-old", "full-new", "body-new", "misleading-name", "crlf-source", "no-final-newline-source",
    "check", "input-crlf", "input-space", "input-no-final-newline", "input-prefix", "input-suffix",
    "input-truncated", "input-bom", "input-binary", "draft-full", "draft-body", "descriptor",
    "missing-frozen", "duplicate-table", "duplicate-pin", "bad-row", "unfinished-table",
    "unfinished-marker", "empty-table", "pin-outside-table", "missing-source", "changed-other-text",
    "changed-descriptor", "wrong-pin", "empty-text", "duplicate-separator", "empty-body",
    "unpinned-text", "source-symlink", "ambiguous-full", "ambiguous-forms", "missing-input",
    "empty-input", "oversized-input",
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def snapshot(root: Path) -> dict:
    return {str(p.relative_to(root)): ("link", os.readlink(p)) if p.is_symlink()
            else ("file", sha(p.read_bytes())) for p in root.rglob("*") if p.is_symlink() or p.is_file()}


def invoke(script: Path, root: Path, source: Path | None) -> tuple[subprocess.CompletedProcess, dict]:
    argv = [sys.executable, str(script), "--root", str(root), "--json"]
    argv += ["--check"] if source is None else ["--file", str(source)]
    result = subprocess.run(argv, text=True, capture_output=True, timeout=10,
                            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    assert not result.stderr, f"unexpected stderr: {result.stderr[-200:]}"
    return result, json.loads(result.stdout)


def synthetic(script: Path, case: str) -> dict:
    with tempfile.TemporaryDirectory(prefix="acd-reviewed-test-") as tmp:
        outer = Path(tmp)
        root = outer / "repo"
        licenses = root / "LICENSES"
        licenses.mkdir(parents=True)
        files = {
            "ACD-9.8.txt": OLD, "ACD-9.8.machine.json": b'{"version":"9.8"}\n',
            "ACD-9.9.txt": RAW, "ACD-9.9.machine.json": b'{"version":"9.9"}\n',
            "ACD-9.9.spdx.xml": b"<license/>\n",
        }
        data, version, form, status, rc = BODY, "ACD-9.9", "after-header", "match", 0
        if case == "full-old":
            data, version, form = OLD, "ACD-9.8", "full-file"
        elif case == "full-new":
            data, form = RAW, "full-file"
        elif case == "crlf-source":
            files["ACD-9.9.txt"], data = RAW.replace(b"\n", b"\r\n"), BODY.replace(b"\n", b"\r\n")
        elif case == "no-final-newline-source":
            files["ACD-9.9.txt"], data = RAW.rstrip(b"\n"), BODY.rstrip(b"\n")
        elif case == "empty-text":
            files["ACD-9.8.txt"] = b""
        elif case == "duplicate-separator":
            files["ACD-9.9.txt"] += SEP
        elif case == "empty-body":
            files["ACD-9.9.txt"] = b"header\n" + SEP + b"\n"
        elif case == "ambiguous-full":
            files["ACD-9.8.txt"] = files["ACD-9.9.txt"] = data = OLD
        elif case == "ambiguous-forms":
            files["ACD-9.8.txt"] = data = BODY
        for name, raw in files.items():
            (licenses / name).write_bytes(raw)
        (licenses / "ACD-9.10-DRAFT.txt").write_bytes(DRAFT)
        lines = [f"{sha(raw)}  LICENSES/{name}\n" for name, raw in files.items()]
        fence = chr(96) * 3 + "\n"
        frozen = "<!-- FREEZE-DATA: synthetic -->\n" + fence + "".join(lines) + fence
        if case == "duplicate-table":
            frozen += frozen
        elif case == "duplicate-pin":
            frozen = frozen.replace(lines[0], lines[0] * 2)
        elif case == "bad-row":
            frozen = frozen.replace(lines[0], "bad pin\n")
        elif case == "unfinished-table":
            frozen = frozen[:-4]
        elif case == "unfinished-marker":
            frozen += "<!-- FREEZE-DATA"
        elif case in {"empty-table", "pin-outside-table"}:
            frozen = frozen.replace("".join(lines), "")
            if case == "pin-outside-table":
                frozen += "".join(lines)
        elif case == "wrong-pin":
            frozen = frozen.replace(sha(RAW), "0" * 64)
        (licenses / "FROZEN.md").write_text(frozen, encoding="utf-8")
        if case == "missing-frozen":
            (licenses / "FROZEN.md").unlink()
        elif case == "missing-source":
            (licenses / "ACD-9.8.txt").unlink()
        elif case == "changed-other-text":
            (licenses / "ACD-9.8.txt").write_bytes(OLD + b"altered\n")
        elif case == "changed-descriptor":
            (licenses / "ACD-9.8.machine.json").write_bytes(b"altered\n")
        elif case == "unpinned-text":
            (licenses / "ACD-9.7.txt").write_bytes(OLD)
        elif case == "source-symlink":
            target = outer / "source-target.txt"
            target.write_bytes(OLD)
            (licenses / "ACD-9.8.txt").unlink()
            (licenses / "ACD-9.8.txt").symlink_to(target)
        inputs = {
            "input-crlf": BODY.replace(b"\n", b"\r\n"),
            "input-space": BODY.replace(b"New terms", b"New  terms"),
            "input-no-final-newline": BODY.rstrip(b"\n"),
            "input-prefix": b"PRIVATE_SENTINEL\n" + BODY,
            "input-suffix": BODY + b"PRIVATE_SENTINEL\n",
            "input-truncated": BODY[:-15],
            "input-bom": b"\xef\xbb\xbf" + BODY,
            "input-binary": b"\xff\xfePRIVATE_SENTINEL",
            "draft-full": DRAFT,
            "draft-body": DRAFT.split(SEP, 1)[1],
            "descriptor": files["ACD-9.9.machine.json"],
        }
        if case in inputs:
            data, status, rc = inputs[case], "no-match", 1
        if case in {"ambiguous-full", "ambiguous-forms"}:
            status, rc = "ambiguous", 1
        good = {"full-old", "full-new", "body-new", "misleading-name", "crlf-source",
                "no-final-newline-source", "check"} | set(inputs) | {"ambiguous-full", "ambiguous-forms"}
        if case not in good:
            status, rc = "error", 2
        name = "ACD-9.8.txt" if case == "misleading-name" else "private_received_name.txt"
        source = outer / name
        if case == "empty-input":
            data = b""
        elif case == "oversized-input":
            data = b"x" * (2 * 1024 * 1024 + 1)
        if case != "missing-input":
            source.write_bytes(data)
        before = snapshot(outer)
        result, report = invoke(script, root, None if case == "check" else source)
        if case == "check":
            status = "catalogue-ok"
        assert result.returncode == rc and report["status"] == status, (case, result.returncode, report)
        assert "private_received_name" not in result.stdout and "PRIVATE_SENTINEL" not in result.stdout
        if status == "match":
            assert len(report["matches"]) == 1
            match = report["matches"][0]
            assert (match["version"], match["form"], match["sha256"]) == (version, form, sha(data))
            assert match["full_sha256"] == sha(files[version + ".txt"])
        elif status == "ambiguous":
            assert len(report["matches"]) == 2
        elif status == "catalogue-ok":
            assert report["pins_checked"] == 5 and report["forms_checked"] == 3
        elif status == "no-match":
            assert report["matches"] == [] and "sha256" not in report
        assert before == snapshot(outer), "input or catalogue bytes changed"
        return {"case": case, "returncode": result.returncode, "status": status, "unchanged": True}


def live_cases(script: Path, repo: Path) -> list[dict]:
    """Expected hashes/ranges are independently read from the published base, not from the consumer."""
    licenses = repo / "LICENSES"
    # 作業中の草案は名で固定しない (2026-12-02・ec91d6): 確定の予行で 1.5 が凍結されると ACD-1.5-DRAFT.txt は区切り線の無い
    #   pointer になり、下の split(SEP) が IndexError で Check 489 を止めた。先頭行が凍結を名乗らない草案を 1 つ選ぶ
    drafts = [p for p in sorted(licenses.glob("ACD-*-DRAFT.txt"))
              if b"HAS BEEN FROZEN" not in p.read_bytes().split(b"\n", 1)[0]]
    assert len(drafts) == 1, f"working draft is not unique: {[p.name for p in drafts]}"
    working = drafts[0]
    tracked = [licenses / "FROZEN.md", *sorted(licenses.glob("ACD-*-DRAFT.txt"))]
    tracked += sorted(p for p in licenses.iterdir() if p.name.endswith((".txt", ".machine.json", ".spdx.xml"))
                      and p.name.startswith("ACD-") and "-DRAFT" not in p.name)
    before = {str(p): sha(p.read_bytes()) for p in tracked}
    rows = []
    with tempfile.TemporaryDirectory(prefix="acd-reviewed-live-") as tmp:
        source = Path(tmp) / "received.txt"
        # Enumerate public files independently of the CLI. LIVE keeps the original
        # nine regression cases pinned, but must not limit the catalogue check.
        expected = []
        versions = []
        for path in sorted(licenses.glob("ACD-*.txt")):
            name = re.fullmatch(r"ACD-([0-9]+\.[0-9]+)\.txt", path.name)
            if not name:
                continue
            v = name[1]
            versions.append(path.stem)
            raw = path.read_bytes()
            full_sha = sha(raw)
            variants = [("full-file", raw, 1)]
            # Compute the byte range without importing the CLI's catalogue parser.
            cuts = list(re.finditer(rb"(?m)^-{80}\r?\n", raw))
            assert len(cuts) <= 1, path.name
            body_sha = None
            if cuts:
                offset = cuts[0].end()
                body = raw[offset:]
                assert body.strip(), path.name
                body_sha = sha(body)
                variants.append(("after-header", body, raw[:offset].count(b"\n") + 1))
            if v in LIVE:
                assert (full_sha, body_sha) == LIVE[v], f"public frozen source changed: {v}"
            for form, data, first_line in variants:
                item = {"version": path.stem, "path": f"LICENSES/{path.name}", "form": form,
                        "first_line": first_line, "through": "EOF", "bytes": len(data),
                        "sha256": sha(data), "full_sha256": full_sha}
                expected.append(item)
                source.write_bytes(data)
                result, report = invoke(script, repo, source)
                assert result.returncode == 0 and report["status"] == "match", (v, form, report)
                assert report["matches"] == [item], (v, form, report["matches"])
                assert source.read_bytes() == data
                if v in LIVE:
                    rows.append({"case": f"public-{v}-{form}", "returncode": 0, "status": "match", "unchanged": True})
        assert {f"ACD-{v}" for v in LIVE} <= set(versions), "missing historical frozen text"
        draft = working.read_bytes()
        forms = [("full", draft)] + ([("body", draft.split(SEP, 1)[1])] if SEP in draft else [])
        for label, data in forms:
            source.write_bytes(data)
            result, report = invoke(script, repo, source)
            assert result.returncode == 1 and report["status"] == "no-match", report
            assert source.read_bytes() == data
            rows.append({"case": f"public-draft-{label}-excluded", "returncode": 1, "status": "no-match", "unchanged": True})
        result, report = invoke(script, repo, None)
        assert result.returncode == 0 and report["status"] == "catalogue-ok", report
        assert sorted(report["versions_checked"]) == versions, "catalogue versions differ"
        assert report["forms_checked"] == len(expected), "catalogue form count differs"
        assert len(report["candidates"]) == len(expected), "missing or extra catalogue entry"
        for item in expected:
            assert item in report["candidates"], (item["version"], item["form"], "catalogue record differs")
        rows.append({"case": "public-catalogue", "returncode": 0, "status": "catalogue-ok",
                     "unchanged": True, "forms_checked": len(expected), "versions_checked": versions})
    assert before == {str(p): sha(p.read_bytes()) for p in tracked}, "public source bytes changed"
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("repo", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    script = args.repo / ".github/scripts/identify_reviewed_text.py"
    rows, errors = [], []
    for case in CASES:
        try:
            rows.append(synthetic(script, case))
        except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as exc:
            errors.append(f"{case}: {type(exc).__name__}: {exc}")
    try:
        rows.extend(live_cases(script, args.repo))
    except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as exc:
        errors.append(f"public sources: {type(exc).__name__}: {exc}")
    total = len(CASES) + 12
    if args.json:
        print(json.dumps({"cases": rows, "errors": errors, "passed": len(rows), "total": total}, ensure_ascii=False))
    for error in errors:
        print(f"FAIL: {error}")
    print(f"reviewed-identity self-test: {len(rows)}/{total} passed; source bytes unchanged={not errors}")
    return 1 if errors or len(rows) != total else 0


if __name__ == "__main__":
    raise SystemExit(main())

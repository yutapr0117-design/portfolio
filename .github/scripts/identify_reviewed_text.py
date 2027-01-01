#!/usr/bin/env python3
"""Identify a received review text against all frozen ACD text bytes (read only).

    python3 .github/scripts/identify_reviewed_text.py --file /path/to/received.txt
    python3 .github/scripts/identify_reviewed_text.py --check

REVISION-PROTOCOL gate 1b requires identifying the text before classifying a review.
The catalogue is FREEZE-DATA, not the incoming filename or SUBMISSION-TARGET.
Each pinned artifact must match its complete raw SHA-256. Candidates are each
frozen text's full file and, where present, bytes after its unique 80-hyphen header
separator. No newline, whitespace, character-set or Unicode normalization occurs.
Drafts (including a GATE-PIN based on normalized words) are outside this catalogue.
A match identifies bytes, not who read them, delivery, legal effect or readiness.
No input, pin, round, reading or gate is written. AI-generated.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from _lib_freeze_data import freeze_rows

ROOT = Path(__file__).resolve().parents[2]
TEXT = re.compile(r"LICENSES/(ACD-\d+\.\d+)\.txt")
LIMIT = 2 * 1024 * 1024
SCOPE = "FREEZE-DATA frozen texts only; full file and exact bytes after header separator; drafts excluded"
LIMITATION = "Byte identity only; human reading, legal effect, delivery and submission readiness are not established."


class Stop(ValueError):
    """A diagnostic that never contains received contents or its private path."""


@dataclass(frozen=True)
class Candidate:
    version: str
    path: str
    form: str
    first_line: int
    full_sha256: str
    data: bytes

    def record(self) -> dict:
        return {"version": self.version, "path": self.path, "form": self.form,
                "first_line": self.first_line, "through": "EOF", "bytes": len(self.data),
                "sha256": digest(self.data), "full_sha256": self.full_sha256}


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def public_bytes(root: Path, rel: str) -> bytes:
    path = root / rel
    if path.is_symlink():
        raise Stop(f"catalogue source is a symlink: {rel}")
    try:
        return path.read_bytes()
    except OSError:
        raise Stop(f"catalogue source cannot be read: {rel}") from None


def catalogue(root: Path) -> tuple[list[Candidate], dict[str, bytes]]:
    """Validate the complete declared pin set before allowing any match."""
    frozen = public_bytes(root, "LICENSES/FROZEN.md")
    try:
        rows = freeze_rows(frozen.decode("utf-8").replace("\r\n", "\n"))
    except (UnicodeError, ValueError):
        raise Stop("FREEZE-DATA must be one complete, nonempty table of unique valid paths") from None
    paths = {rel for _sha, rel in rows if TEXT.fullmatch(rel)}
    if not paths:
        raise Stop("FREEZE-DATA has no frozen text candidates")
    # A deleted pin must not silently remove a still-present published version.
    try:
        files = {f"LICENSES/{p.name}" for p in (root / "LICENSES").iterdir()
                 if re.fullmatch(r"ACD-\d+\.\d+\.txt", p.name)}
    except OSError:
        raise Stop("the frozen-text directory cannot be enumerated") from None
    if paths != files:
        raise Stop("frozen text files and FREEZE-DATA text paths differ")
    inputs = {"LICENSES/FROZEN.md": frozen}
    sources = []
    for sha, rel in rows:
        raw = public_bytes(root, rel)
        if digest(raw) != sha:
            raise Stop(f"raw SHA-256 differs from FREEZE-DATA: {rel}")
        inputs[rel] = raw
        if TEXT.fullmatch(rel):
            if not raw.strip():
                raise Stop(f"frozen text is empty: {rel}")
            sources.append((rel, sha, raw))
    candidates = []
    for rel, sha, raw in sources:
        version = TEXT.fullmatch(rel)[1]
        candidates.append(Candidate(version, rel, "full-file", 1, sha, raw))
        lines = raw.splitlines(keepends=True)
        cuts = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == b"-" * 80]
        if len(cuts) > 1:
            raise Stop(f"header separator is not unique: {rel}")
        if cuts:
            body = b"".join(lines[cuts[0] + 1:])
            if not body.strip():
                raise Stop(f"text after the header separator is empty: {rel}")
            candidates.append(Candidate(version, rel, "after-header", cuts[0] + 2, sha, body))
    return candidates, inputs


def check_labels(candidates: list[Candidate]) -> None:
    r"""A matching pin alone cannot detect two editions filed under each other's names.

    >>> def sample(data, form="full-file"):
    ...     return Candidate("ACD-9.9", "fixture", form, 1, "", data)
    >>> body = b"Autonomous Commons Dedication\nVersion 9.9\n\nShort identifier: ACD-9.9\n"
    >>> check_labels([sample(body)])
    >>> for wrong in (body.replace(b"9.9", b"9.8", 1), body.replace(b"ACD-9.9", b"ACD-9.8")):
    ...     try:
    ...         check_labels([sample(wrong)])
    ...     except Stop as error:
    ...         print(error)
    frozen text and catalogue version disagree: fixture
    frozen text and catalogue version disagree: fixture
    >>> check_labels([sample(b"ACD-9.9 -- DRAFT."), sample(body, "after-header")])
    Traceback (most recent call last):
    ...
    identify_reviewed_text.Stop: frozen header and catalogue version disagree: fixture
    """
    with_header = {c.path for c in candidates if c.form == "after-header"}
    for c in candidates:
        version = c.version.encode("ascii")
        if c.form == "full-file" and c.path in with_header:
            if not c.data.startswith(version + b" -- FROZEN TEXT."):
                raise Stop(f"frozen header and catalogue version disagree: {c.path}")
            continue
        # Headerless editions (1.0) start at the title. Keep the match itself byte-exact.
        lines = [line.strip() for line in c.data.splitlines() if line.strip()]
        identifiers = [line for line in lines if line.startswith(b"Short identifier:")]
        if (lines[:2] != [b"Autonomous Commons Dedication", b"Version " + version.removeprefix(b"ACD-")]
                or identifiers and identifiers != [b"Short identifier: " + version]):
            raise Stop(f"frozen text and catalogue version disagree: {c.path}")


def unchanged(root: Path, inputs: dict[str, bytes]) -> None:
    if any(public_bytes(root, rel) != raw for rel, raw in inputs.items()):
        raise Stop("catalogue inputs changed during identification; run again")


def received_bytes(path: Path) -> bytes:
    try:
        with path.open("rb") as stream:
            data = stream.read(LIMIT + 1)
    except OSError:
        raise Stop("received file cannot be read") from None
    if not data or len(data) > LIMIT:
        raise Stop("received file is empty or exceeds the 2 MiB limit")
    return data


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", type=Path, default=ROOT, help="checkout containing LICENSES/FROZEN.md")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--file", type=Path, help="received plain-text file; its name is not used as evidence")
    action.add_argument("--check", action="store_true", help="check and list the frozen catalogue only")
    parser.add_argument("--json", action="store_true", help="emit a structured diagnosis without input contents")
    args = parser.parse_args(argv)
    try:
        candidates, inputs = catalogue(args.root)
        versions = list(dict.fromkeys(c.version for c in candidates))
        report = {"scope": SCOPE, "limitation": LIMITATION, "versions_checked": versions,
                  "pins_checked": len(inputs) - 1, "forms_checked": len(candidates)}
        if args.check:
            report.update(status="catalogue-ok", candidates=[c.record() for c in candidates])
            rc = 0
        else:
            raw = received_bytes(args.file)
            matches = [c.record() for c in candidates if c.data == raw]
            status = "match" if len(matches) == 1 else "ambiguous" if matches else "no-match"
            report.update(status=status, matches=matches)
            if status != "match":
                report["next_step"] = "Identify the reviewed version and complete range before classifying the review; do not assume the current version."
            if received_bytes(args.file) != raw:
                raise Stop("received file changed during identification; run again")
            rc = 0 if status == "match" else 1
        if rc == 0:  # Preserve the ambiguity diagnostic when several byte ranges match.
            check_labels(candidates)
        unchanged(args.root, inputs)
    except (OSError, Stop) as exc:
        # OSError outside the named read helpers must not expose a private input path.
        reason = str(exc) if isinstance(exc, Stop) else "input cannot be read"
        report = {"status": "error", "error": reason, "scope": SCOPE, "limitation": LIMITATION}
        rc = 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    else:
        print(f"Status: {report['status']}")
        print(SCOPE)
        if "error" in report:
            print(f"STOP: {report['error']}")
        else:
            print(f"Checked: {', '.join(report['versions_checked'])}; {report['pins_checked']} pins; {report['forms_checked']} forms")
            for item in report.get("matches", report.get("candidates", [])):
                print(f"{item['version']}: {item['path']} / {item['form']} / line {item['first_line']} through EOF")
                print(f"SHA-256: {item['sha256']}; frozen full-file SHA-256: {item['full_sha256']}")
            if "next_step" in report:
                print(f"STOP: {report['next_step']}")
        print(LIMITATION)
    return rc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

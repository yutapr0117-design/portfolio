#!/usr/bin/env python3
"""Prepare the declared submission's plain-text attachment from its frozen bytes.

Usage:
    python3 .github/scripts/prepare_submission_attachment.py --check
    python3 .github/scripts/prepare_submission_attachment.py --compare-file /path/to/ACD-1.4.txt
    python3 .github/scripts/prepare_submission_attachment.py --out-dir /path/to/attachments

The directory must already exist outside this repository. The output name comes
from SUBMISSION-TARGET; an existing file or symlink is never replaced. This tool
prepares only the attachment. submission_gate.py and the submission-day procedure
still decide readiness; this command neither sends a message nor records a reading.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import sys
import tempfile

if sys.version_info < (3, 10):
    raise SystemExit("ERROR: prepare_submission_attachment.py requires Python 3.10+")

ROOT = Path(__file__).resolve().parents[2]


def prepare(root: Path) -> tuple[str, bytes, dict[Path, bytes]]:
    """Read the target, full-file pin and attachment declaration before any output."""
    licenses = root / "LICENSES"
    packet = licenses / "ACD-1.0.submission.md"
    frozen = licenses / "FROZEN.md"
    inputs = {p: p.read_bytes() for p in (packet, frozen)}
    submission = inputs[packet].decode("utf-8")
    markers = re.findall(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", submission)
    if len(markers) != 1 or len(re.findall(r"<!--\s*SUBMISSION-TARGET:", submission)) != 1:
        raise ValueError("SUBMISSION-TARGET must declare exactly one version")
    version = markers[0]
    source = licenses / f"{version}.txt"
    raw = source.read_bytes()
    inputs[source] = raw
    freeze_text = "\n".join(inputs[frozen].decode("utf-8").splitlines())
    tables = re.findall(r"^<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)^```$", freeze_text, re.M | re.S)
    rel = f"LICENSES/{source.name}"
    pins = [line.split() for table in tables for line in table.splitlines()
            if line.split() and line.split()[-1] == rel]
    if (len(tables) != 1 or len(re.findall(r"<!--\s*FREEZE-DATA:", freeze_text)) != 1
            or len(pins) != 1 or len(pins[0]) != 2 or not re.fullmatch(r"[0-9a-f]{64}", pins[0][0])):
        raise ValueError(f"FREEZE-DATA must pin {rel} exactly once")
    if hashlib.sha256(raw).hexdigest() != pins[0][0]:
        raise ValueError(f"frozen source hash differs: {rel}")

    lines = raw.splitlines(keepends=True)
    separators = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == b"-" * 80]
    if len(separators) != 1:
        raise ValueError("the frozen source must contain one 80-hyphen header separator")
    body = b"".join(lines[separators[0] + 1:])
    if not body.strip():
        raise ValueError("the attachment below the header separator is empty")
    measured = (body.count(b"\n"), len(body.decode("utf-8").split()), hashlib.sha256(body).hexdigest())
    rows = [line.strip() for line in submission.splitlines()
            if re.match(r"\|[ \t]*Canonical text[ \t]*\|", line.strip())]
    if len(rows) != 1:
        raise ValueError("Canonical text must have exactly one declaration row")
    spans = re.findall(r"`([^`\n]+)`", rows[0])
    number = r"(?:0|[1-9]\d*|[1-9]\d{0,2}(?:,\d{3})+)"
    values = re.findall(rf"\(({number}) lines, ({number}) words, SHA-256 `([0-9a-f]{{64}})`\)", rows[0])
    if not spans or spans[0] != rel or len(values) != 1:
        raise ValueError("Canonical text must identify the target and one attachment measurement")
    said = (int(values[0][0].replace(",", "")), int(values[0][1].replace(",", "")), values[0][2])
    if said != measured:
        raise ValueError("attachment bytes differ from Canonical text's lines, words or SHA-256")
    return version, body, inputs


def save(root: Path, directory: Path, version: str, body: bytes, inputs: dict[Path, bytes]) -> Path:
    """Expose a complete file using a no-replace link; remove the temporary file."""
    directory = directory.resolve(strict=True)
    if not directory.is_dir() or directory == root.resolve() or root.resolve() in directory.parents:
        raise ValueError("--out-dir must be an existing directory outside the repository")
    output = directory / f"{version}.txt"
    if os.path.lexists(output):
        raise ValueError(f"output already exists: {output}")
    with tempfile.NamedTemporaryFile(prefix=".acd-attachment-", dir=directory) as temp:
        temp.write(body)
        temp.flush()
        os.fsync(temp.fileno())
        if any(path.read_bytes() != before for path, before in inputs.items()):
            raise ValueError("submission inputs changed during preparation; run again")
        os.link(temp.name, output)  # Fails for an existing file, directory or symlink, including a race.
    return output


def main(argv: list[str], root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="check the exact attachment without writing it")
    action.add_argument("--compare-file", type=Path, metavar="FILE",
                        help="compare the selected local attachment with the exact expected bytes, without writing")
    action.add_argument("--out-dir", type=Path, help="existing external directory for the attachment")
    action.add_argument("--self-test", action="store_true", help="exercise synthetic inputs only")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        version, body, inputs = prepare(root)
        if args.compare_file is not None:
            candidate = args.compare_file
            if not candidate.is_file():
                raise ValueError("select an existing attachment file")
            with candidate.open("rb") as selected:
                if selected.read(len(body) + 1) != body:
                    raise ValueError(f"selected attachment differs from the prepared body of {version}")
            print(f"Selected attachment matches: {candidate}")
        output = save(root, args.out_dir, version, body, inputs) if args.out_dir else None
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    n_lines = body.count(b"\n")
    print(f"Attachment: {version}.txt; {n_lines} lines; {len(body.decode('utf-8').split())} words")
    print(f"SHA-256: {hashlib.sha256(body).hexdigest()}")
    print(f"Frozen source SHA-256: {hashlib.sha256(inputs[root / 'LICENSES' / f'{version}.txt']).hexdigest()}")
    print(f"Created: {output}" if output else "Checked; no file written.")
    print("Attachment preparation only; follow submission_gate.py and SUBMISSION-MATERIALS.md before sending.")
    return 0


def self_test() -> int:
    """Verify real preparation/output and refusals without real frozen or gate inputs."""
    from contextlib import redirect_stderr, redirect_stdout
    from io import StringIO

    cases = ["normal", "crlf", "no-final-newline", "check", "missing-target", "duplicate-target", "malformed-target",
             "missing-pin", "duplicate-pin", "wrong-pin", "header-changed", "body-changed", "missing-separator",
             "duplicate-separator", "empty-body", "wrong-version", "wrong-lines", "wrong-words", "wrong-hash",
             "duplicate-row", "missing-row", "source-suffix", "spaced-duplicate-row", "malformed-lines", "malformed-words",
             "malformed-freeze-block", "existing-file", "existing-symlink", "internal-directory", "changed-input"]
    cases.extend(["compare", "compare-header", "compare-short", "compare-trailing", "compare-missing"])
    failed = []
    for case in cases:
        with tempfile.TemporaryDirectory(prefix="acd-attachment-test-") as tmp:
            case_dir = Path(tmp)
            root, out = case_dir / "repo", case_dir / "out"
            licenses = root / "LICENSES"
            licenses.mkdir(parents=True)
            out.mkdir()
            body = b"Autonomous Commons Dedication 9.9\n\n  1.1 You may use the Work.\n"
            if case == "crlf":
                body = body.replace(b"\n", b"\r\n")
            if case == "no-final-newline":
                body = body.rstrip(b"\n")
            separator = b"-" * 80 + b"\n"
            raw = b"Synthetic frozen file.\n" + separator + body
            if case == "missing-separator":
                raw = b"Synthetic frozen file.\n" + body
            if case == "duplicate-separator":
                raw += separator
            if case == "empty-body":
                raw = b"Synthetic frozen file.\n" + separator + b"\n"
            source = licenses / "ACD-9.9.txt"
            source.write_bytes(raw)
            pin = f"{hashlib.sha256(raw).hexdigest()}  LICENSES/ACD-9.9.txt\n"
            pins = "" if case == "missing-pin" else pin * (2 if case == "duplicate-pin" else 1)
            if case == "wrong-pin":
                pins = "0" * 64 + "  LICENSES/ACD-9.9.txt\n"
            freeze = "<!-- FREEZE-DATA: synthetic -->\n```\n" + pins + "```\n"
            if case == "malformed-freeze-block":
                freeze += "<!-- FREEZE-DATA: broken second block -->\nnot a table\n"
            (licenses / "FROZEN.md").write_text(freeze)
            marker = "<!-- SUBMISSION-TARGET: ACD-9.9 -->\n"
            if case == "missing-target":
                marker = ""
            if case == "duplicate-target":
                marker *= 2
            if case == "malformed-target":
                marker += "<!-- SUBMISSION-TARGET: unknown -->\n"
            n_lines = body.count(b"\n")
            row = (f"| Canonical text | `LICENSES/ACD-9.9.txt` ({n_lines} lines, "
                   f"{len(body.decode().split())} words, SHA-256 `{hashlib.sha256(body).hexdigest()}`) |\n")
            if case == "wrong-version":
                row = row.replace("ACD-9.9.txt", "ACD-9.8.txt")
            if case == "source-suffix":
                row = row.replace("ACD-9.9.txt`", "ACD-9.9.txt.invalid`")
            if case in ("wrong-lines", "wrong-words"):
                unit = case.split("-")[1]
                row = re.sub(r"\d+ " + unit, "999 " + unit, row)
            if case in ("malformed-lines", "malformed-words"):
                unit = case.split("-")[1]
                row = re.sub(r"(\d+) " + unit, r"\1, " + unit, row)
            if case == "wrong-hash":
                row = row.replace(hashlib.sha256(body).hexdigest(), "0" * 64)
            if case == "missing-row":
                row = ""
            if case == "duplicate-row":
                row *= 2
            if case == "spaced-duplicate-row":
                row += row.replace("| Canonical text |", "|  Canonical text  |")
            packet = licenses / "ACD-1.0.submission.md"
            packet.write_text(marker + row)
            if case == "header-changed":
                source.write_bytes(b"Other header.\n" + separator + body)
            if case == "body-changed":
                source.write_bytes(raw.replace(b"may use", b"may not use"))
            output = out / "ACD-9.9.txt"
            sentinel = case_dir / "keep.txt"
            sentinel.write_bytes(b"keep")
            if case == "existing-file":
                output.write_bytes(b"keep")
            if case == "existing-symlink":
                output.symlink_to(sentinel)
            before = {p: p.read_bytes() for p in licenses.iterdir()}
            try:
                if case.startswith("compare"):
                    sample = {"compare": body, "compare-header": raw, "compare-short": body[:-1],
                              "compare-trailing": body + b"X"}.get(case)
                    selected = case_dir / "selected.txt"
                    if sample is not None:
                        selected.write_bytes(sample)
                    with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                        rc = main(["--compare-file", str(selected)], root)
                    assert (selected.read_bytes() if selected.exists() else None) == sample
                elif case == "changed-input":
                    version, prepared, inputs = prepare(root)
                    packet.write_bytes(packet.read_bytes() + b"Changed.\n")
                    before[packet] = packet.read_bytes()
                    try:
                        save(root, out, version, prepared, inputs)
                    except ValueError:
                        rc = 2
                    else:
                        rc = 0
                else:
                    args = ["--check"] if case == "check" else ["--out-dir", str(root if case == "internal-directory" else out)]
                    with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                        rc = main(args, root)
                good = case in {"normal", "crlf", "no-final-newline", "check", "compare"}
                assert rc == (0 if good else 2)
                assert before == {p: p.read_bytes() for p in licenses.iterdir()}
                assert sentinel.read_bytes() == b"keep"
                if good and case not in {"check", "compare"}:
                    assert output.read_bytes() == body
                elif case in {"existing-file", "existing-symlink"}:
                    assert output.read_bytes() == b"keep"
                    assert output.is_symlink() == (case == "existing-symlink")
                else:
                    assert not os.path.lexists(output)
                assert not list(out.glob(".acd-attachment-*"))
            except (AssertionError, OSError, ValueError) as exc:
                failed.append(f"{case}: {type(exc).__name__}: {exc}")
    print(f"attachment-self-test: {len(cases) - len(failed)}/{len(cases)} passed")
    for failure in failed:
        print(f"FAIL: {failure}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

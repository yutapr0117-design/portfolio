#!/usr/bin/env python3
"""read_archive_message の実 CLI 対照（AI-generated・合成公開月次写しだけ、ネットワークなし）。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

SCRIPT = Path(__file__).with_name("read_archive_message.py")
NAME = "license-review-2024-September.txt"
IDENT = "<selected@example.invalid>"


def message(ident=IDENT, body=b"Original body.\n\n", headers=b"", envelope=None):
    first = envelope or b"From sender at example.invalid  Sun Sep  1 10:00:00 2024\n"
    return (first + b"From: Sender <sender@example.invalid>\nDate: Sun, 1 Sep 2024 10:00:00 +0000\n"
            + b"Subject: A synthetic public thread\n" + headers
            + (b"Message-ID: " + ident.encode() + b"\n" if ident is not None else b"")
            + b"\n" + body)


def snapshot(root):
    return {str(p.relative_to(root)): ("link:" + os.readlink(p) if p.is_symlink()
            else hashlib.sha256(p.read_bytes()).hexdigest())
            for p in root.rglob("*") if p.is_file() or p.is_symlink()}


def run_tests() -> int:
    original = message()
    other = message("<other@example.invalid>", b"Other message.\n\n")
    folded = original.replace(b"Message-ID: " + IDENT.encode(), b"mEsSaGe-Id:\n\t" + IDENT.encode())
    quoted = message(body=(b">From quoted at example.invalid  Mon Sep  2 10:00:00 2024\n"
                           b">Message-ID: <not-selected@example.invalid>\n\n-- \nSignature\n"))
    binary = message(body=b"Unconverted \xff\x80 bytes.\n\n")
    qp = message(body=b"Encoded=20body=0Aline\n", headers=b"Content-Transfer-Encoding: quoted-printable\n")
    b64 = message(body=b"T3JpZ2luYWwgYm9keS4K\n", headers=b"Content-Transfer-Encoding: base64\n")
    # name, source bytes, selected bytes (None means STOP), file, args
    cases = [
        ("first of two", original + other, original, NAME, []),
        ("last of two without final LF", other + original.rstrip(b"\n"), original.rstrip(b"\n"), NAME, []),
        ("numeric month", original, original, "license-discuss-2024-09.txt", []),
        ("folded and case-insensitive header name", folded, folded, NAME, []),
        ("quoted From and signature retained", quoted, quoted, NAME, []),
        ("non UTF8 bytes retained", binary, binary, NAME, []),
        ("CRLF retained", original.replace(b"\n", b"\r\n"), original.replace(b"\n", b"\r\n"), NAME, []),
        ("QP stays encoded", qp, qp, NAME, []),
        ("base64 stays encoded", b64, b64, NAME, []),
        ("ordinary From envelope", message(envelope=b"From sender@example.invalid Sun Sep 1 10:00:00 2024\n"),
         message(envelope=b"From sender@example.invalid Sun Sep 1 10:00:00 2024\n"), NAME, []),
        ("timezone envelope", message(envelope=b"From sender@example.invalid Sun Sep 1 10:00:00 +0000 2024\n"),
         message(envelope=b"From sender@example.invalid Sun Sep 1 10:00:00 +0000 2024\n"), NAME, []),
        ("case-sensitive ID value", message("<Selected@example.invalid>") + original, original, NAME, []),
        ("unrelated message without ID", message(None) + original, original, NAME, []),
        ("fake ID in body", message("<other@example.invalid>", b"Message-ID: " + IDENT.encode() + b"\n"), None, NAME, []),
        ("ID only in References", message("<other@example.invalid>", headers=b"References: " + IDENT.encode() + b"\n"), None, NAME, []),
        ("ID substring is not exact", message("<prefix-selected@example.invalid>"), None, NAME, []),
        ("same ID same bytes", original + original, None, NAME, []),
        ("same ID different bytes", original + message(body=b"Different.\n"), None, NAME, []),
        ("two Message-ID headers", message(headers=b"Message-ID: " + IDENT.encode() + b"\n"), None, NAME, []),
        ("missing ID", message(None), None, NAME, []),
        ("empty ID", message(""), None, NAME, []),
        ("header missing blank line no terminal LF", original.split(b"\n\n")[0], None, NAME, []),
        ("header missing blank line terminal LF", original.split(b"\n\n")[0] + b"\n", None, NAME, []),
        ("malformed later message stops prior hit", original + b"From other at example.invalid Sun Sep 1 10:00:00 2024\nMessage-ID: <tail@example.invalid>\n", None, NAME, []),
        ("non-mbox HTML", b"<!doctype html><p>Unavailable</p>\n", None, NAME, []),
        ("empty file", b"", None, NAME, []),
        ("preamble is not public month format", b"Private note\n" + original, None, NAME, []),
        ("unescaped From is ambiguous", message(body=b"From an unsupported unescaped body line\n"), None, NAME, []),
        ("withdrawn stub marker", message(body=b"THE TEXT HAS BEEN WITHDRAWN\n"), None, NAME, []),
        ("offlist filename", original, None, "2024-09-offlist-fixture.txt", []),
        ("unknown month filename", original, None, "license-review-2024-Smptember.txt", []),
        ("parent traversal", original, None, "../" + NAME, []),
        ("absolute path", original, None, "/tmp/" + NAME, []),
        ("unknown option", original, None, NAME, ["--dry-run"]),
        ("abbreviated option", original, None, NAME, ["--mess", IDENT]),
    ]
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        cache = root / "public-cache"
        cache.mkdir()
        for label, data, expected, filename, extra in cases:
            for f in cache.iterdir():
                f.unlink()
            actual_file = cache / (filename if "/" not in filename else NAME)
            actual_file.write_bytes(data)
            before = snapshot(root)
            env = {**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache)}
            result = subprocess.run([sys.executable, str(SCRIPT), "--file", filename, "--message-id", IDENT, *extra],
                                    cwd=root, env=env, capture_output=True, timeout=5)
            assert snapshot(root) == before, (label, "input changed")
            if expected is None:
                assert result.returncode == 2 and not result.stdout, (label, result.returncode, result.stdout, result.stderr)
                continue
            assert result.returncode == 0 and result.stdout == expected, (label, result.returncode, result.stderr)
            metadata = json.loads(result.stderr)
            start = data.index(expected)
            end = start + len(expected)
            assert metadata == {"file": filename, "message_id": IDENT,
                                "source_sha256": hashlib.sha256(data).hexdigest(),
                                "message_sha256": hashlib.sha256(expected).hexdigest(),
                                "byte_start": start, "byte_end_exclusive": end,
                                "line_start": data[:start].count(b"\n") + 1,
                                "line_end": data[:end].count(b"\n") + (not data[:end].endswith(b"\n"))}, label
        for f in cache.iterdir():
            f.unlink()
        link = cache / NAME
        outside = root / "synthetic-private-file.txt"
        outside.write_bytes(original)
        link.symlink_to(outside)
        before = snapshot(root)
        result = subprocess.run([sys.executable, str(SCRIPT), "--cache", str(cache), "--file", NAME,
                                 "--message-id", IDENT], capture_output=True, timeout=5)
        assert result.returncode == 2 and not result.stdout and snapshot(root) == before, "symlink"
        link.unlink()
        link.mkdir()
        result = subprocess.run([sys.executable, str(SCRIPT), "--cache", str(cache), "--file", NAME,
                                 "--message-id", IDENT], capture_output=True, timeout=5)
        assert result.returncode == 2 and not result.stdout, "directory"
        link.rmdir()
        result = subprocess.run([sys.executable, str(SCRIPT), "--cache", str(cache), "--file", NAME,
                                 "--message-id", IDENT], capture_output=True, timeout=5)
        assert result.returncode == 2 and not result.stdout, "absent file"
        result = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, timeout=5)
        assert result.returncode == 0 and b"--message-id" in result.stdout, "help"
    print(f"self-test: {len(cases) + 4} passed (synthetic archive, exact bytes and no writes)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.parse_args()
    return run_tests()


if __name__ == "__main__":
    sys.exit(main())

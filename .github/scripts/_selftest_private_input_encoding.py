#!/usr/bin/env python3
"""私信 hash 登録の入力を、合成資料だけの実 main で照合する。"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.version_info < (3, 10):
    print("ERROR: _selftest_private_input_encoding.py requires Python 3.10+")
    sys.exit(1)

PHRASE = "amber birch cobalt drift elm frost grove hazel"
SECOND = "indigo juniper kelp larch moss nettle ochre pine"
RUNNER = r'''
import importlib.util, os, sys
from pathlib import Path
script, root, *inputs = sys.argv[1:]
os.environ['DOSSIER_ARCHIVE_CACHE'] = str(Path(root) / 'empty-cache')
os.environ['DOSSIER_EXTRA_SOURCES'] = ''
sys.path.insert(0, str(Path(script).parent))
sys.argv = [script, *inputs]
spec = importlib.util.spec_from_file_location('private_builder_under_test', script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.ROOT = Path(root)
raise SystemExit(m.main())
'''


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    script = args.checkout.resolve() / ".github/scripts/build_private_phrase_hashes.py"
    cases = []

    def record(label, passed, **detail):
        cases.append(dict(case=label, passed=bool(passed), **detail))

    def digest(text):
        return hashlib.blake2b(text.encode("utf-8"), digest_size=6).hexdigest()

    initial = "# synthetic keys only\n" + " ".join(f"{i:012x}" for i in range(1, 101)) + "\n"
    initial_keys = {f"{i:012x}" for i in range(1, 101)}
    invalid = [
        ("UTF-16 LE with BOM", PHRASE.encode("utf-16")),
        ("UTF-16 BE with BOM", b"\xfe\xff" + PHRASE.encode("utf-16-be")),
        ("non-UTF8 byte", b"\xff" + PHRASE.encode()),
        ("truncated UTF8", PHRASE.encode() + b"\xe3\x81"),
        ("invalid continuation", PHRASE.encode() + b"\xe3A\x81"),
        ("overlong UTF8", b"\xc0\xaf" + PHRASE.encode()),
        ("legacy encoding", b"caf\xe9 " + PHRASE.encode()),
    ]

    with tempfile.TemporaryDirectory(prefix="acd-private-input-") as directory:
        base = Path(directory)
        root = base / "repo"
        root.mkdir()
        (root / ".github/scripts").mkdir(parents=True)
        (root / "LICENSES/rounds").mkdir(parents=True)
        (root / "empty-cache").mkdir()
        inventory = root / ".github/scripts/private_phrase_hashes.txt"
        public = root / "public.md"
        public.write_text("Public placeholder without a protected phrase.\n", encoding="utf-8")
        inventory.write_text(initial, encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(root), "add", "public.md", ".github/scripts/private_phrase_hashes.txt"],
                       check=True, capture_output=True)
        inputs = base / "inputs"
        inputs.mkdir()
        first, second = inputs / "first.txt", inputs / "second.txt"

        def run(paths):
            index_before = (root / ".git/index").read_bytes()
            public_before = public.read_bytes()
            input_before = {p: p.read_bytes() for p in paths if p.is_file()}
            completed = subprocess.run([sys.executable, "-c", RUNNER, str(script), str(root),
                                        *(str(p) for p in paths)], capture_output=True, text=True, timeout=20)
            immutable = (index_before == (root / ".git/index").read_bytes()
                         and public_before == public.read_bytes()
                         and all(p.read_bytes() == raw for p, raw in input_before.items()))
            private_absent = all(text not in completed.stdout + completed.stderr for text in (PHRASE, SECOND))
            keys = {v for line in inventory.read_text().splitlines() if not line.startswith("#") for v in line.split()}
            return completed, immutable and private_absent, keys

        for label, raw in invalid:
            for position in (1, 2):
                inventory.write_text(initial, encoding="utf-8")
                first.write_bytes(raw if position == 1 else SECOND.encode())
                second.write_bytes(raw)
                paths = [first] if position == 1 else [first, second]
                completed, safe, keys = run(paths)
                record(f"reject {label} at input {position}",
                       completed.returncode == 2 and not completed.stdout
                       and f"input {position}" in completed.stderr and "UTF-8" in completed.stderr
                       and inventory.read_bytes() == initial.encode() and safe,
                       rc=completed.returncode, source_phrase_registered=digest(PHRASE) in keys)

        for label, paths in (("missing input", [inputs / "missing.txt"]), ("directory input", [inputs])):
            inventory.write_text(initial, encoding="utf-8")
            completed, safe, _ = run(paths)
            record(label, completed.returncode == 2 and not completed.stdout
                   and "input 1" in completed.stderr and inventory.read_bytes() == initial.encode() and safe,
                   rc=completed.returncode)

        valid = [
            ("UTF8 ASCII", PHRASE.encode(), {digest(PHRASE)}),
            ("UTF8 BOM", b"\xef\xbb\xbf" + PHRASE.encode(), {digest(PHRASE)}),
            ("CRLF whitespace", PHRASE.replace(" ", "\r\n").encode(), {digest(PHRASE)}),
            ("UTF8 nonASCII punctuation", ("「" + PHRASE + "」").encode(), {digest(PHRASE)}),
        ]
        for label, raw, expected in valid:
            inventory.write_text(initial, encoding="utf-8")
            first.write_bytes(raw)
            completed, safe, keys = run([first])
            record(label, completed.returncode == 0 and safe and keys == initial_keys | expected,
                   rc=completed.returncode)

        inventory.write_text(initial, encoding="utf-8")
        first.write_text(PHRASE, encoding="utf-8")
        second.write_text(SECOND, encoding="utf-8")
        completed, safe, keys = run([first, second])
        record("two valid private inputs", completed.returncode == 0 and safe
               and keys == initial_keys | {digest(PHRASE), digest(SECOND)}, rc=completed.returncode)

        # Existing tracked public text is still excluded; the scanner's permissive
        # decoding and stored normalization are outside the private input change.
        inventory.write_text(initial, encoding="utf-8")
        public.write_text(PHRASE, encoding="utf-8")
        completed, safe, keys = run([first])
        record("known public phrase excluded", completed.returncode == 0 and safe
               and keys == initial_keys, rc=completed.returncode)

    passed = sum(case["passed"] for case in cases)
    if args.json:
        print(json.dumps(dict(passed=passed, total=len(cases), cases=cases), ensure_ascii=False, indent=2))
    else:
        print(f"private input encoding self-test: {passed} / {len(cases)} passed")
        for case in cases:
            if not case["passed"]:
                print("FAIL:", case["case"], "rc", case.get("rc"), "phrase_registered",
                      case.get("source_phrase_registered", "n/a"))
    if passed != len(cases) and not args.json:
        first = cases[0]
        print(f"encoding evidence: UTF16 rc={first.get('rc')} expected_hash={first.get('source_phrase_registered')}; "
              f"normal={sum(row['passed'] for row in cases[16:])}/6 "
              f"rejected={sum(row['passed'] for row in cases[:16])}/16")
    return int(passed != len(cases))


if __name__ == "__main__":
    raise SystemExit(main())

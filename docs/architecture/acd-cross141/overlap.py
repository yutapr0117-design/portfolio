"""Compare frozen ACD-1.4 with the 141 nondeprecated SPDX census rows.

From the portfolio root run
    python3 docs/architecture/acd-cross141/overlap.py /path/to/license-list-data/text

Use spdx/license-list-data at 67703f3a37fea2bb626dd88c4ac8adb7f8113209.
No download or checkout changes. The result is about words, not legal effect
or provenance. Keep the local 41-copy experiment in submission-reference §4c.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
PINS = {
    "1.0": "924e6a90d05cbc5dd8a400b4e892d7f323581c281d585d55a093d65a997b2d8a",
    "1.4": "6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615",
}


def runs(text: str) -> set[str]:
    words = re.findall("[a-z0-9]+", text.lower())
    return {" ".join(words[i:i + 8]) for i in range(len(words) - 7)}


def acd(version: str) -> set[str]:
    data = (ROOT / "LICENSES" / f"ACD-{version}.txt").read_bytes()
    if hashlib.sha256(data).hexdigest() != PINS[version]:
        raise ValueError(f"unexpected ACD-{version} bytes")
    text = data.decode("utf-8")
    if version == "1.4":
        _, text = text.split("\n" + "-" * 80 + "\n")
    return runs(text)


def measure(directory: Path) -> None:
    base, target = acd("1.0"), acd("1.4")
    added = target - base
    census = (ROOT / "LICENSES/ACD-1.0.gap-census.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| \x60([A-Za-z0-9.+-]+)\x60 \| \x60([0-9a-f]{12})\x60 \|", census, re.M)
    if len(rows) != 141 or len(dict(rows)) != 141:
        raise ValueError("need 141 different census IDs")
    texts = {}
    hits = defaultdict(list)
    for name, prefix in sorted(rows):
        data = (directory / (name + ".txt")).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if not digest.startswith(prefix):
            raise ValueError(f"census prefix mismatch for {name}")
        texts[name] = digest
        for phrase in target & runs(data.decode("utf-8")):
            hits[phrase].append(name)
    # Bind even the zero rows to the measured population, including full hashes.
    manifest = "".join(f"{digest}  {name}.txt\n" for name, digest in texts.items())
    if hashlib.sha256(manifest.encode("ascii")).hexdigest() != "7c9d2621160de635fb94a5ad04455b331e22c8c090398ea311f795be46f56c73":
        raise ValueError("unexpected census manifest")
    print(f"{len(texts)} IDs, {len(set(texts.values()))} distinct byte strings")
    print(f"{len(target)} target windows, {len(added)} absent from 1.0")
    print(f"{len(hits)} matching windows across {len(set().union(*hits.values()))} IDs")
    print(f"{len(added.intersection(hits))} matching windows absent from 1.0")
    for phrase, names in sorted(hits.items()):
        origin = "added" if phrase in added else "retained"
        print(f"{origin}\t{phrase}\t{len(names)}\t{', '.join(names)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text_directory", type=Path)
    try:
        measure(parser.parse_args().text_directory)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"Comparison incomplete: {exc}")

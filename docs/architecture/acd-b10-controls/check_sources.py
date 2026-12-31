"""Check citations offline. Pass the text directory of spdx/license-list-data at PIN.
Run in a checkout of portfolio. This checks source identity and citation locations only.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

PIN = "cc4fe1ac462bd3ad3c81a07234baf7d9541ee871"
ACD = "6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect(document, folder, licenses):
    evidence = json.loads(document.split("<!-- evidence ", 1)[1].split(" -->", 1)[0])
    key = evidence["id"]
    require(re.fullmatch(r"[a-zA-Z0-9.+-]+", key), "invalid identifier")
    source = folder / (key + ".txt")
    sha = digest(source)
    require(sha == evidence["sha256"], "source changed")
    census = (licenses / "ACD-1.0.gap-census.md").read_text(encoding="utf-8")
    require(PIN in census and f"| `{key}` | `{sha[:12]}` |" in census, "check census")
    start, end = evidence["lines"]
    lines = source.read_text(encoding="utf-8").splitlines()
    require(1 <= start <= end <= len(lines), "invalid excerpt")
    anchor = evidence["anchor"]
    excerpt = " ".join(" ".join(lines[start-1:end]).split())
    require(anchor and anchor in excerpt, "anchor outside excerpt")
    require(f"/{PIN}/text/{key}.txt#L{start}-L{end})" in document, "source link")
    acd = licenses / "ACD-1.4.txt"
    require(digest(acd) == ACD, "ACD version changed")
    clauses = {m[1]: i for i, line in enumerate(acd.read_text(encoding="utf-8").splitlines(), 1)
               if (m := re.match(r"^  (\d+\.\d+) ", line))}
    require(evidence["clauses"], "missing ACD clause")
    for clause in evidence["clauses"]:
        require(f"/ACD-1.4.txt#L{clauses[clause]})" in document, "ACD citation " + clause)
    return key, anchor


def main(folder):
    here = Path(__file__).resolve().parent
    seen = set()
    for case in sorted(here.glob("[0-9][0-9]-*.md")):
        try:
            item = inspect(case.read_text(encoding="utf-8"), folder, here.parents[2] / "LICENSES")
            require(item not in seen, "duplicate anchor")
            seen.add(item)
        except (ValueError, KeyError, IndexError, OSError) as error:
            raise SystemExit(f"{case.name} — {error}") from error
    require(seen, "no comparisons found")
    print(f"Verified {len(seen)} source references")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass the local SPDX text directory at " + PIN)
    main(Path(sys.argv[1]))

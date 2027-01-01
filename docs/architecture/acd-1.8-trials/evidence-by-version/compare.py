"""Offline review index for the 1.4 target, 1.6 application and 1.8 trial.

Run python3 compare.py from this directory. Add --find "OSD 7" to narrow
the index or --find 1.8/2.3 to find evidence citing a particular clause.
Each NN-*.md page stands alone. Validate the whole collection before
filtering. A partial checkout of the pages is fine. Report its actual size.

This snapshot intentionally stops on changed inputs. Re-read the changed
terms and update links and digests together. No determination of adoption,
legal effect, text equivalence or OSI eligibility is made here.

OpenAI Codex (ChatGPT), AI-generated internal review aid.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SNAPSHOT = "cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e"
BASE = "https://github.com/yutapr0117-design/portfolio/blob/" + SNAPSHOT + "/"
INPUTS = {
    "1.4": ("target", "LICENSES/ACD-1.4.txt",
            "6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615"),
    "1.6": ("applied", "LICENSES/ACD-1.6.txt",
            "1d731e5806970f9c18e58f19b290614d790ba1f0ccfd1e8eae410a9baede66ee"),
    "1.8": ("trial", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt",
            "c29f6e9b8a4ead22737c2b1dff1ff846a334d8bc42e2f9b7018edde081fb63d2"),
}


def require(condition, error):
    if not condition:
        raise ValueError(error)


def sources():
    packet = (ROOT / "LICENSES/ACD-1.0.submission.md").read_text(encoding="utf-8")
    targets = re.findall(r"^<!-- SUBMISSION-TARGET: (.*?) -->$", packet, re.M)
    require(targets == ["ACD-1.4"], f"Check submission target {targets!r}")
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8").splitlines()
    require(notice[:1] == ["SPDX-License-Identifier: LicenseRef-ACD-1.6"]
            and notice.count("Full text: LICENSES/ACD-1.6.txt") == 1,
            "Check the applied licence tag and full text path")
    index = {}
    for version, (role, path, digest) in INPUTS.items():
        data = (ROOT / path).read_bytes()
        require(sha256(data).hexdigest() == digest, f"Recheck {role} {path} at {SNAPSHOT}")
        lines = data.decode("utf-8").splitlines()
        start = lines.index("-" * 80) + 1
        for i in range(start, lines.index("END OF TERMS")):
            hit = re.match(r"^  (\d+\.\d+) +", lines[i])
            if hit:
                end = i + 1
                while end < len(lines) and (not lines[end] or lines[end].startswith("       ")):
                    end += 1
                while not lines[end - 1]:
                    end -= 1
                key = version + "/" + hit[1]
                index[key] = (f"{BASE}{path}#L{i+1}-L{end}", " ".join(" ".join(lines[i:end]).split()))
    return index


def check(page, index):
    lines = page.read_text(encoding="utf-8").splitlines()
    require(lines and lines[0].startswith("# "), f"{page.name} needs a title")
    rows = [line for line in lines if line.startswith("- [")]
    require(len(rows) == len(INPUTS), f"{page.name} needs one row per role")
    keys = set()
    for row, (version, (role, _, _)) in zip(rows, INPUTS.items()):
        refs = re.findall(r"\[(1\.\d)/(\d+\.\d+)\]\(([^)]+)\)", row)
        quote = re.findall(r"`([^`]+)`", row)
        require(row.startswith(f"- [{version}/") and refs and len(quote) == 1
                and f" **{role}** " in row, f"{page.name} malformed {role} evidence")
        for pos, (v, clause, link) in enumerate(refs):
            key = v + "/" + clause
            require(v == version and key in index and index[key][0] == link,
                    f"{page.name} wrong clause or source link for {key}")
            if pos == 0:
                require(quote[0] in index[key][1], f"{page.name} unmatched excerpt in {key}")
            keys.add(key)
    return lines[0][2:], keys, "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--find", default="")
    args = parser.parse_args()
    index = sources()
    pages = sorted(HERE.glob("[0-9][0-9]-*.md"))
    require(len({p.name[:2] for p in pages}) == len(pages), "Duplicate decision number")
    results = []
    for page in pages:
        title, keys, body = check(page, index)
        if re.fullmatch(r"1\.\d/\d+\.\d+", args.find):
            match = args.find in keys
        else:
            match = args.find.casefold() in body.casefold()
        if match:
            results.append(f"{page.name}  {title}")
    print(f"Target 1.4 | Applied 1.6 | Trial 1.8 | {len(pages)} pages present")
    print("Only the root notice supports current application. No independent use inferred.")
    for result in results:
        print(result)
    return int(bool(args.find) and not results)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(f"Cannot substantiate comparison: {exc}")

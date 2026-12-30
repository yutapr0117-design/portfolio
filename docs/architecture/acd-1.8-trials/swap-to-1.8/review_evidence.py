"""Review proposed ACD-1.4 to trial 1.8 changes without altering either text.

Run from the repository root. Python 3.9+ and the standard library suffice.
--index prints the case inventory. --refspecs lists branch refspecs for a
local fetch if the objects are missing. The tool itself never fetches or writes.
Default: read the numbered Markdown files next to this script and use git
objects for evidence. Use --branches to read origin tracking branches
instead. With exported trees use --roots OLD TRIAL and --cards DIR.
--only 3 5 6 9 selects the OSD rows singled out for affirmation.
--brief prints the selected paragraphs and counterexamples after validation.

A match confirms the cited lines at the recorded snapshots. It says nothing
about legal effect, independent review, external links or readiness to submit.
Prepared by OpenAI Codex (ChatGPT) · AI-generated.
"""

import argparse
import hashlib
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

REPO = "https://github.com/yutapr0117-design/portfolio"
OLD = "f0017474482208112af7d31edb023d560afcffe9"
TRIAL = "5684b8d57c6bdedc66a567781e1f32031ebafdf3"
BASE_DIR = "docs/architecture/acd-1.8-trials"
TEXT = {OLD: "LICENSES/ACD-1.4.txt", TRIAL: BASE_DIR + "/ACD-1.8-DRAFT.txt"}
TARGETS = {"LICENSES/" + name for name in (
    "ACD-1.0.submission.md", "ACD-1.0.submission-osd.md",
    "ACD-1.0.submission-reference.md", "REVIEWERS.md",
)}
SOURCE = re.compile(
    r"\[([^]\n]+)\]\(" + re.escape(REPO) +
    r"/blob/([0-9a-f]{40})/([A-Za-z0-9./_-]+)#L([1-9]\d*)-L([1-9]\d*)\)"
)
CLAUSE = re.compile(r"^  (\d+\.\d+)\s")
STOP = re.compile(r"^(?:\d+\. |END OF TERMS)")
# A fixed inventory catches missing files even when an entire group is absent.
STEMS = [
    "01-collection-sale",
    "02-editable-input",
    "03-same-terms-fork",
    "04-modified-firmware",
    "05-mirror-eligibility",
    "06-nontraining-use",
    "07-refused-offer",
    "08-part-extraction",
    "09-adjacent-program",
    "10-offline-intake",
    "11-role-swap",
    "12-redistributor-exposure",
    "13-minimal-reformation",
    "14-exception-syntax",
    "15-timed-exclusion",
    "16-practical-identification",
    "17-one-comparator",
    "18-external-dependency",
    "19-zero-bsd-side-grant",
    "20-apache-litigation",
    "21-upl-designation",
    "22-blueoak-activity",
    "23-bsd-first-inclusion",
    "24-cern-source-claim",
    "25-mit-manual",
    "26-unlicense-waiver",
    "27-implied-supply",
    "28-joint-share",
    "29-licensed-in",
    "30-collective-management",
    "31-nested-output",
    "32-blanket-reservation",
    "33-generated-output-contrast",
    "34-database-layer",
    "35-excerpt-reuse",
    "36-insolvency-title",
    "37-security-interest",
    "38-service-measures",
    "39-translation-excerpt",
    "40-steward-vacancy",
    "41-software-nexus",
    "42-confidential-intake",
    "43-grant-failure",
    "44-reading-concentration",
    "45-use-evidence",
    "46-counsel-remedies",
    "47-authorship-scope",
    "48-identifier-evidence",
    "49-review-identity",
]


def require(test, detail):
    if not test:
        raise ValueError(detail)


def git_text(ref, path):
    proc = subprocess.run(
        ["git", "--no-lazy-fetch", "show", f"{ref}:{path}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if proc.returncode:
        raise ValueError(f"cannot read {ref}:{path} ({proc.stderr.decode(errors='replace').strip()})")
    return proc.stdout.decode("utf-8")


def source_reader(roots):
    paths = dict(zip((OLD, TRIAL), roots or ()))

    @lru_cache(maxsize=None)
    def read(ref, path):
        if roots:
            return (paths[ref] / path).read_text(encoding="utf-8").splitlines()
        return git_text(ref, path).splitlines()
    return read


def span(lines, start, end, label):
    require(1 <= start <= end <= len(lines), f"{label} outside source range")
    if label.startswith("§"):
        match = CLAUSE.match(lines[start - 1])
        require(match and "§" + match[1] == label, f"wrong clause start for {label}")
        last = start
        for i in range(start, len(lines)):
            if CLAUSE.match(lines[i]) or STOP.match(lines[i]):
                break
            if lines[i].strip():
                last = i + 1
        require(last == end, f"{label} ends at L{last}, cited L{end}")
    return "\n".join(lines[start - 1:end]) + "\n"


def verify(markdown, read):
    parts = re.split(r"\n[ \t]*\n", markdown.strip())
    require(len(parts) == 11 and parts[0].startswith("# "), "unexpected review structure")
    require(parts[7] == "**Boundary case**" and parts[8].strip(), "missing boundary case")
    digest = hashlib.sha256()
    count = 0
    for number, (prefix, want) in enumerate((
        ("[", OLD), ("**1.4 basis**", OLD), ("**1.8 replacement**", TRIAL),
    )):
        row = parts[1 + 2 * number]
        require(row.startswith(prefix), f"missing row {prefix}")
        refs = SOURCE.findall(row)
        require(refs and len(refs) == row.count("/blob/"), "missing or malformed citation")
        if number == 0:
            require(len(refs) == 1, "need exactly one source passage")
        for label, ref, path, left, right in refs:
            require(ref == want, "wrong source revision")
            if number:
                require(path == TEXT[want] and label.startswith("§"), "wrong licence source")
            else:
                require(path in TARGETS, "unexpected target")
                location = "L" + left + ("–" + right if left != right else "")
                require(label == Path(path).name + " " + location, "wrong target label")
            passage = span(read(ref, path), int(left), int(right), label)
            digest.update(f"{ref}/{path}#{left}-{right}\n{passage}".encode())
            count += 1
    require(parts[9] == f"<!-- evidence-sha256: {digest.hexdigest()} -->",
            "cited passage or reference changed")
    return count, parts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", type=int, nargs="+", choices=range(1, 50), metavar="N")
    parser.add_argument("--roots", nargs=2, type=Path, metavar=("OLD", "TRIAL"))
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--cards", type=Path)
    location.add_argument("--branches", action="store_true")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--index", action="store_true")
    output.add_argument("--brief", action="store_true")
    output.add_argument("--refspecs", action="store_true")
    args = parser.parse_args()
    require([s[:2] for s in STEMS] == [f"{i:02}" for i in range(1, 50)], "incomplete inventory")
    selected = set(args.only or range(1, 50))
    read = source_reader(args.roots)
    rows, errors = [], []
    total = 0
    for i, stem in enumerate(STEMS, 1):
        if i not in selected:
            continue
        name = stem + ".md"
        ref = "codex/acd-xw18-" + stem
        if args.index:
            print(name)
            continue
        if args.refspecs:
            print(f"refs/heads/{ref}:refs/remotes/origin/{ref}")
            continue
        try:
            if args.branches:
                data = git_text("refs/remotes/origin/" + ref, f"{BASE_DIR}/swap-to-1.8/{name}")
            else:
                data = ((args.cards or Path(__file__).parent) / name).read_text(encoding="utf-8")
            count, parts = verify(data, read)
            total += count
            if args.brief:
                rows.append("\n\n".join(["## " + parts[0][2:], parts[1], parts[5], parts[6],
                                         parts[7], parts[8]]))
            else:
                rows.append(f"{name}  {count} cited ranges")
        except (ValueError, OSError) as exc:
            errors.append(f"{name}  {exc}")
    if args.refspecs:
        print("refs/pull/22414/head:refs/remotes/origin/acd-trial-22414")
        return 0
    if args.index:
        return 0
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if args.brief:
        print(f"# Working notes for trial {TRIAL[:10]}\n")
        print("Internal proposals by OpenAI Codex (ChatGPT). No legal review or change of target.\n")
    print(("\n\n" if args.brief else "\n").join(rows))
    print(f"Checked {len(rows)} cases and {total} pinned ranges.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Read-only comparison of the 1.4 submission materials and the 1.8 trial.

OpenAI Codex (ChatGPT) · AI-generated. For internal review only.
Run python3 review.py [--brief] [--item 02] from this directory.
Use --complete to require all 49 comparisons. A partial checkout is useful
during review. No network, writes, external modules or Git history required.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = "https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/"
SOURCES = {
    "packet": "LICENSES/ACD-1.0.submission.md",
    "guide": "LICENSES/REVIEWERS.md",
    "osd": "LICENSES/ACD-1.0.submission-osd.md",
    "1.4": "LICENSES/ACD-1.4.txt",
    "trial": "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt",
}
EXPECTED = {f"{i:02}" for i in range(2, 51)}


def lines(key):
    return (ROOT / SOURCES[key]).read_text(encoding="utf-8").splitlines()


def baseline():
    # This comparison expires on a target switch, even if both files survive.
    marks = [s for s in lines("packet") if "SUBMISSION-TARGET:" in s]
    if marks != ["<!-- SUBMISSION-TARGET: ACD-1.4 -->"]:
        raise ValueError("revisit the selected version before comparing")
    trial = lines("trial")
    if trial[:2] != ["Autonomous-Commons-Dedication-1.8 -- TRIAL DRAFT. NOT IN FORCE.",
                     "NOT SUBMITTED. NOT APPLIED."]:
        raise ValueError("trial status changed")
    report = []
    for key, version in [("1.4", "1.4"), ("trial", "1.8")]:
        src = lines(key)
        if src.count("-" * 80) != 1:
            raise ValueError(f"{key} needs one header separator")
        body = src[src.index("-" * 80) + 1:]
        versions = [s.strip() for s in body if s.strip().startswith("Version ")]
        if (not body or versions != ["Version " + version]
                or body[-1].strip() != "END OF TERMS"
                or [s.strip() for s in body if s.strip()][:2] !=
                ["Autonomous Commons Dedication", "Version " + version]):
            raise ValueError(f"check {key} body and version")
        size = len(" ".join(body).split())
        count = sum(bool(re.match(r"^  \d+\.\d+ ", s)) for s in body)
        report.append(f"{key} · {size:,} words / {count} numbered clauses")
    return "  \n".join(report)


def locate(src, size, digest):
    # Ignore unrelated insertions, but never silently pick one of two copies.
    hits = []
    for i in range(len(src) - size + 1):
        sample = "\n".join(src[i:i + size]).encode("utf-8")
        if hashlib.sha256(sample).hexdigest() == digest:
            hits.append(i + 1)
    if len(hits) != 1:
        raise ValueError(f"expected one source passage, found {len(hits)}")
    return hits[0]


def read_cards(selected, complete):
    files = sorted(HERE.glob("*.json"))
    data, seen, cache = {}, set(), {}
    for path in files:
        card = json.loads(path.read_text(encoding="utf-8"))
        key = card["id"]
        if key not in EXPECTED or key in data or not path.name.startswith(key + "-"):
            raise ValueError(f"invalid or duplicate ID in {path.name}")
        for field in ("topic", "criterion", "change", "limit", "test", "author"):
            value = card[field]
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{key} missing {field}")
            if field in ("topic", "change", "test"):
                if value in seen:
                    raise ValueError(f"{key} repeated {field}")
                seen.add(value)
        data[key] = card
    if complete and set(data) != EXPECTED:
        raise ValueError("missing comparisons " + ", ".join(sorted(EXPECTED - set(data))))
    if selected and selected not in data:
        raise ValueError(f"missing comparison {selected}")
    for key, card in sorted(data.items()):
        if selected and selected != key:
            continue
        refs = card["evidence"]
        names = {r["file"] for r in refs}
        if not ({"trial", "1.4"} <= names and names & {"packet", "guide", "osd"}):
            raise ValueError(f"{key} needs the old explanation and both texts")
        links = []
        for r in refs:
            name, start, end = r["file"], r["from"], r["to"]
            if name not in cache:
                cache[name] = lines(name)
            if not 1 <= start <= end:
                raise ValueError(f"{key} invalid source range")
            try:
                pos = locate(cache[name], end - start + 1, r["sha256"])
            except ValueError as exc:
                raise ValueError(f"{key} recheck {name} L{start}–{end} ({exc})") from exc
            link = f"{BASE}{SOURCES[name]}#L{start}-L{end}"
            links.append(f"[{name} L{start}–{end}]({link}) (local L{pos})")
        yield card, links


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--item", choices=sorted(EXPECTED))
    parser.add_argument("--brief", action="store_true")
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    summary = baseline()
    cards = list(read_cards(args.item, args.complete))
    print("# ACD · 1.4 materials and 1.8 trial\n")
    print("Internal comparison only. No change of target, approval or legal opinion.  ")
    print("OpenAI Codex (ChatGPT) · AI-generated.  ")
    print(summary)
    print(f"\nShowing {len(cards)} of {len(EXPECTED)} comparisons. "
          "A match checks cited passages only. Re-read surrounding terms before relying on them.")
    for card, links in cards:
        print(f"\n## {card['id']} · {card['topic']}\n")
        print(card["criterion"] + "\n")
        print(card["change"])
        print("\n**Limit**  \n" + card["limit"])
        if not args.brief:
            print("\n**Test**  \n" + card["test"])
            print("\n" + " · ".join(links))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, IndexError) as error:
        sys.exit(f"Stop and recheck — {error}")

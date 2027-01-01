"""Check source links in the ACD 1.4 to 1.8 reading notes. No network or writes."""
import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = "../../../../LICENSES/ACD-1.4.txt"
NEW = "../ACD-1.8-DRAFT.txt"
DESCRIPTOR = "../../../../LICENSES/ACD-1.4.machine.json"
LINK = re.compile(r"- \[(1\.[48]) §(\d+\.\d+)\]\(([^#]+)#L(\d+)-L(\d+)\) · `(.+)`")


def fields(obj, path=""):
    if isinstance(obj, dict):
        if "clause" in obj:
            yield path, obj
        else:
            for key, value in obj.items():
                yield from fields(value, path + "/" + key)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            yield from fields(item, path + "/" + str(i))


def source(name):
    lines = (HERE / name).read_text(encoding="utf-8").splitlines()
    start = lines.index("-" * 80) + 1
    end = lines.index("END OF TERMS", start)
    clauses = {}
    current = None
    for i in range(start, end):
        if re.match(r"^\d+\. ", lines[i]):
            current = None
        header = re.match(r"^  (\d+\.\d+) +", lines[i])
        if header:
            current = header[1]
            if current in clauses:
                raise ValueError(f"duplicate {name} §{current}")
            clauses[current] = set()
        if current:
            clauses[current].add(i + 1)
    return lines, clauses


def one(pattern, text):
    found = re.findall(pattern, text, re.MULTILINE)
    if len(found) != 1:
        raise ValueError(f"expected one match for {pattern}, found {len(found)}")
    return found[0]


def check(text, descriptor, sources):
    title = one(r"^# (.+)$", text)
    action = one(r"^\*\*(Keep|Qualify|Split|Add)\*\* · (.+)$", text)
    key, raw = one(r"^Input `([^`]+)` = `(.+)`$", text)
    cited = {"1.4": [], "1.8": []}
    for line in text.splitlines():
        if not line.startswith("- "):
            continue
        match = LINK.fullmatch(line)
        if not match:
            raise ValueError(f"malformed citation {line}")
        version, clause, path, a, b, quote = match.groups()
        lines, spans = sources[version]
        start, end = int(a), int(b)
        if (path != (OLD if version == "1.4" else NEW)
                or not 1 <= start <= end <= len(lines)
                or not set(range(start, end + 1)) <= spans.get(clause, set())):
            raise ValueError(f"wrong path or range for {version} §{clause}")
        excerpt = " ".join(" ".join(lines[start - 1:end]).split())
        if quote not in excerpt:
            raise ValueError(f"missing phrase in {version} §{clause} L{a}–{b}")
        cited[version].append(clause)
    if not all(cited.values()):
        raise ValueError("both versions need evidence")
    if key.startswith("+"):
        if raw != "null" or action[0] != "Add" or len(key) == 1:
            raise ValueError("new review dimension requires a name, null and Add")
    else:
        entry = descriptor[key]
        field = next(k for k in ("value", "what", "provided", "accepted") if k in entry)
        expected = json.dumps(entry[field], ensure_ascii=False)
        if raw != expected or entry["clause"] != cited["1.4"][0] or action[0] == "Add":
            raise ValueError(f"check {key}, value type and first source clause")
    return key, title, action, cited


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complete", action="store_true", help="require every clause-bearing JSON entry")
    parser.add_argument("--matrix", action="store_true", help="write a Markdown review index to stdout")
    args = parser.parse_args()
    try:
        descriptor = dict(fields(json.loads((HERE / DESCRIPTOR).read_text(encoding="utf-8"))))
        sources = {"1.4": source(OLD), "1.8": source(NEW)}
        rows = {}
        for path in sorted(HERE.glob("[0-9][0-9]-*.md")):
            try:
                key, title, action, cited = check(path.read_text(encoding="utf-8"), descriptor, sources)
                if key in rows:
                    raise ValueError(f"repeated field {key}")
                rows[key] = (path.name, title, action, cited)
            except (ValueError, KeyError, StopIteration) as exc:
                raise ValueError(f"{path.name} — {exc}") from exc
        if not rows or not descriptor:
            raise ValueError("no notes or no source fields")
        missing = sorted(descriptor.keys() - rows.keys())
        if args.complete and missing:
            raise ValueError("unmapped fields " + ", ".join(missing))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"{len(descriptor) - len(missing)}/{len(descriptor)} fields, "
          f"{len(rows.keys() - descriptor.keys())} additional questions. Evidence checked only.")
    if args.matrix:
        print("\n| Question | Input | 1.4 | 1.8 trial | Editorial decision |\n|---|---|---|---|---|")
        for key, (file, title, action, refs) in rows.items():
            old, new = (", ".join(dict.fromkeys(v)) for v in refs.values())
            print(f"| [{title}]({file}) | {key} | {old} | {new} | {' — '.join(action)} |")


if __name__ == "__main__":
    main()

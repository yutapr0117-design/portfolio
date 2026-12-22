#!/usr/bin/env python3
"""Exercise real threads JSON/TSV with public saved messages and isolated context."""
import argparse
import csv
import datetime
import email.utils
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from _lib_load_imports import load_time_closure

SPLIT = re.compile(r"^From \S+ at \S+  \w{3} \w{3} [ \d]\d \d\d:\d\d:\d\d \d{4}\s*$", re.M)
SOURCES = (
    ("2024-09-license-review-ai-process-maffulli-no-practice-observed.txt",
     "<CAH=j4iRMzkdPjSPNkYkqQBhaM+o6rx3XUQ1tYOiipGAaFYz6aw@mail.gmail.com>",
     "c66215fc06947e8a1c85b13e67a5ccf2c5a077455c7e2c3f1c4f7009e5e90e1f"),
    ("2012-01-to-04-license-review-cc0-cited-observed-2of2.txt",
     "<20289.40180.47567.196998@desk.crynwr.com>",
     "621a79d1a1e8a16356f06c22bee2f925cedd88869b44f3108c0267094c2f043d"),
    ("2011-05-to-08-license-review-python-license-changes-observed.txt",
     "<20058.25202.204219.966974@desk.crynwr.com>",
     "8d2f29ee2b6e89b18018fd61bb343e52e23401e8a32c9053120ccd74d778dae5"),
)
PADDING = " ".join(f"backgroundcontext{i}" for i in range(130))
SUPPORT = " ".join(f"indexcontext{i}" for i in range(24))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def field(head, name):
    match = re.search(rf"^{name}: (.*(?:\n[ \t].*)*)", head, re.M)
    return re.sub(r"\s+", " ", match[1]).strip() if match else ""


def saved_message(repo, item):
    name, message_id, sha = item
    path = repo / "LICENSES/rounds" / name
    assert digest(path) == sha, name
    raw = path.read_text(encoding="utf-8")
    starts = [m.start() for m in SPLIT.finditer(raw)] + [len(raw)]
    matches = []
    for start, end in zip(starts, starts[1:]):
        block = raw[start:end].split("----- end verbatim -----", 1)[0]
        head, sep, body = block.partition("\n\n")
        if sep and field(head, "Message-ID") == message_id:
            matches.append((head, body))
    assert len(matches) == 1, (name, len(matches))
    return matches[0]


def header(when, sender, subject, message_id):
    envelope = f"From fixture at example.test  {when:%a %b} {when.day:2} {when:%H:%M:%S %Y}"
    return (f"{envelope}\nFrom: {sender}\nDate: {email.utils.format_datetime(when)}\n"
            f"Subject: {subject}\nMessage-ID: {message_id}")


def run_case(repo, case):
    label, head, body, expected_score, expected_topics, third_prefix, *options = case
    mode = options[0] if options else {}
    when = email.utils.parsedate_to_datetime(field(head, "Date"))
    subject, message_id = field(head, "Subject"), field(head, "Message-ID")
    with tempfile.TemporaryDirectory(prefix="acd-topic-wrap-") as directory:
        root = Path(directory)
        scripts = root / ".github/scripts"
        scripts.mkdir(parents=True)
        consumer = scripts / "census_decision_statements.py"
        shutil.copyfile(repo / ".github/scripts/census_decision_statements.py", consumer)
        # consumer が module の読み込みの時に import する同じ dir の helper (封筒の形 `_lib_mbox_envelope` ・PR 6116、取得入力の記録
        #   `_lib_census_inputs`、行、メールの切り出し `_lib_census_mail` …) も置く。無いと threads が ImportError で終わり、対照が出力の
        #   欠落 (FileNotFoundError) として落ちる。一覧は手で持たず、`load_time_closure` が census から数える (2026-12-22: 手で持った
        #   一覧に新しい `_lib_census_mail.py` が無く、CI の Check 489 で赤になった・PR 11226)
        for helper in sorted(load_time_closure({"census_decision_statements.py"}, repo / ".github/scripts") - {consumer.name}):
            shutil.copyfile(repo / ".github/scripts" / helper, scripts / helper)
        (root / "LICENSES").mkdir()
        (root / "LICENSES/context.md").write_text(SUPPORT + "\n", encoding="utf-8")
        cache = root / "cache"
        cache.mkdir()
        support_offset = 1 if mode.get("first") else -1
        background_offset = 2 if mode.get("first") else 1
        support = header(when + datetime.timedelta(minutes=support_offset), "Fixture Reader", subject, "<support@example.test>")
        background = header(when + datetime.timedelta(minutes=background_offset), "Fixture Fontana", subject, "<background@example.test>")
        archive = cache / f"license-review-{when:%Y-%B}.txt"
        archive.write_text(f"{support}\n\n{SUPPORT}\n\n{head}\n\n{body}\n\n"
                           f"{background}\n\n{third_prefix}{PADDING}\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
        subprocess.run(["git", "add", "--", "LICENSES/context.md"], cwd=root, check=True, capture_output=True)
        protected = (archive, root / "LICENSES/context.md", root / ".git/index")
        before = {str(p.relative_to(root)): digest(p) for p in protected}
        out = root / "out.json"
        run = subprocess.run([sys.executable, str(consumer), "threads", str(out)], cwd=root,
                             env={**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache), "PYTHONDONTWRITEBYTECODE": "1"},
                             capture_output=True, text=True, timeout=15)
        rows = json.loads(Path(str(out) + ".unquoted-decider.json").read_text()) if run.returncode == 0 else []
        selected = [(row, m) for row in rows for m in row["unquoted_decider"] if m[4] == message_id]
        with Path(str(out) + ".unquoted-decider.ranked.tsv").open(encoding="utf-8") as handle:
            ranked = [r for r in csv.DictReader(handle, delimiter="\t") if r["message_id"] == message_id]
        if expected_score is None:
            actual_score, actual_topics = None, []
            matched = not selected and not ranked
        else:
            actual_score = selected[0][1][5] if len(selected) == 1 else None
            actual_topics = selected[0][1][6] if len(selected) == 1 else []
            matched = (len(selected) == len(ranked) == 1 and actual_score == expected_score
                       and actual_topics == sorted(expected_topics) and selected[0][0]["b_topics"] == sorted(expected_topics)
                       and int(ranked[0]["score"]) == expected_score
                       and ranked[0]["B"].split(",") == (sorted(expected_topics) or [""])
                       and ranked[0]["file"] == archive.name)
        unchanged = before == {str(p.relative_to(root)): digest(p) for p in protected}
        population = "AS-OF: 候補 0 本のうち 0 本を読んだ。0 本は読んでいない" in run.stdout
        flags = {name: rows[0][name] for name in ("decision_form", "decision_inside")} if len(rows) == 1 else {}
        flag_match = all(flags.get(name) == value for name, value in mode.get("flags", {}).items())
        correct = run.returncode == 0 and matched and flag_match and unchanged and population
        return {"case": label, "correct": correct, "score": actual_score, "expected_score": expected_score,
                "topics": actual_topics, "expected_topics": sorted(expected_topics), "input_bytes_unchanged": unchanged,
                "decision_flags": flags, "expected_decision_flags": mode.get("flags", {}),
                "candidate_and_read_counts_unchanged": population, "exit_code": run.returncode,
                "detail": run.stderr[-1000:] if run.returncode else ""}


def main(repo, *, json_output=False, require_pass=False):
    repo = Path(repo).resolve()
    originals = {str(path.relative_to(repo)): digest(path) for path in [
        *(repo / "LICENSES/rounds" / name for name, _, _ in SOURCES),
        *sorted((repo / "LICENSES").glob("READ-THREADS*.txt")),
        *sorted((repo / "LICENSES").glob("THREAD-CANDIDATES*.txt")),
    ]}
    maffulli, nelson, nelson_event = [saved_message(repo, item) for item in SOURCES]
    cases = [
        ("saved Maffulli moral-rights wrap", *maffulli, 3, {"B1", "B7/B10", "B8"}, ""),
        ("same Maffulli with only soft newline removed", maffulli[0], maffulli[1].replace("moral\nrights", "moral rights"), 3, {"B1", "B7/B10", "B8"}, ""),
        ("saved Nelson public-domain wrap", *nelson, 5, {"B4", "B7/B10"}, ""),
        ("same Nelson with only soft newline removed", nelson[0], nelson[1].replace("public\ndomain", "public domain"), 5, {"B4", "B7/B10"}, ""),
    ]
    when = datetime.datetime(2024, 9, 12, 12, tzinfo=datetime.timezone.utc)
    target = header(when, "Fixture Fontana", "Topic wrapping consumer control", "<target@example.test>")
    controls = [
        ("several existing multiword patterns", "legal\nreview; public\ndomain; moral\nrights; upgrade\nclause; drafted\nby AI; ai\nmodel", 7, {"B1", "B4", "B8", "B12", "B14", "B15"}, ""),
        ("horizontal tab", "moral\trights", 1, {"B8"}, ""),
        ("case insensitive", "MORAL\nRIGHTS", 1, {"B8"}, ""),
        ("two occurrences retain the count", "moral\nrights and moral\nrights", 2, {"B8"}, ""),
        ("blank paragraph stays a boundary", "moral\n\nrights", 0, set(), ""),
        ("whitespace-only blank paragraph", "moral\n \t\nrights", 0, set(), ""),
        ("quoted lines are not the sender's topic", "> moral\n> rights", 0, set(), ""),
        ("Original Message tail remains excluded", "-----Original Message-----\nmoral\nrights", 0, set(), ""),
        ("separate messages do not create a phrase", "moral", 0, set(), "rights "),
        ("non-decider remains outside", "moral\nrights", None, set(), ""),
        ("removed quote preserves a gap", "moral\n> quoted interruption\nrights", 0, set(), ""),
        ("removed bar quote preserves a gap", "moral\n| quoted interruption\nrights", 0, set(), ""),
        ("removed introduction preserves a gap", "moral\nA reader wrote:\nrights", 0, set(), ""),
        ("unrelated words remain absent", "ethical standards", 0, set(), ""),
        ("ordinary unwrapped phrase", "moral rights", 1, {"B8"}, ""),
    ]
    for label, body, score, topics, third in controls:
        head = target.replace("Fixture Fontana", "Fixture Reader") if score is None else target
        cases.append((label, head, PADDING + "\n\n" + body, score, topics, third))
    event = {"flags": {"decision_form": False, "decision_inside": True}}
    cases.extend([
        ("saved Nelson decision event wrap", *nelson_event, 0, set(), "", event),
        ("same Nelson decision with only soft newline removed", nelson_event[0],
         nelson_event[1].replace("which we\napproved", "which we approved"), 0, set(), "", event),
    ])
    decision_controls = [
        ("committee report wrap in the first message", "License Committee\nReport", True, True, False, "", True),
        ("ordinary committee report in the first message", "License Committee Report", True, True, False, "", True),
        ("committee report does not cross a paragraph", "License Committee\n\nReport", True, False, False, "", True),
        ("committee report does not cross a removed quote", "License Committee\n> quoted\nReport", True, False, False, "", True),
        ("event wrap in an intermediate message", "we\napproved the policy", False, False, True, "", True),
        ("event does not cross a paragraph", "we\n\napproved the policy", False, False, False, "", True),
        ("event does not cross a removed quote", "we\n> quoted\napproved the policy", False, False, False, "", True),
        ("event does not cross an introduction", "we\nA reader wrote:\napproved the policy", False, False, False, "", True),
        ("event does not cross message boundaries", "we", False, False, False, "approved ", True),
        ("quoted event remains excluded", "> we\n> approved the policy", False, False, False, "", True),
        ("non-decider event remains excluded", "we\napproved the policy", False, False, False, "", False),
        ("Original Message event remains excluded", "-----Original Message-----\nwe\napproved the policy", False, False, False, "", True),
        ("whitespace regex cannot cross a paragraph", "was\n\napproved", False, False, False, "", True),
        ("ordinary whitespace-regex event", "was approved", False, False, True, "", True),
        ("soft wrap in whitespace-regex event", "was\napproved", False, False, True, "", True),
    ]
    for label, body, first, form, inside, third, decider in decision_controls:
        head = target if decider else target.replace("Fixture Fontana", "Fixture Reader")
        cases.append((label, head, PADDING + "\n\n" + body, 0 if decider else None, set(), third,
                      {"first": first, "flags": {"decision_form": form, "decision_inside": inside}}))
    results = [run_case(repo, case) for case in cases]
    assert originals == {path: digest(repo / path) for path in originals}
    report = {"repo": str(repo), "correct": sum(r["correct"] for r in results), "total": len(results),
              "cases": results, "formal_and_source_sha256": originals, "formal_and_source_bytes_unchanged": True,
              "consumer_sha256": digest(repo / ".github/scripts/census_decision_statements.py"),
              "scope": "Three saved public messages with synthetic surrounding context; not entire conversations, months, or formal reads."}
    if json_output:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"topic wrapping self-test: {report['correct']} / {report['total']} passed")
        for result in results:
            if not result["correct"]:
                print(json.dumps(result, ensure_ascii=False))
    if require_pass or not json_output:
        assert all(r["correct"] for r in results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("repo", nargs="?", default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--require-pass", action="store_true")
    args = parser.parse_args()
    main(args.repo, json_output=args.json, require_pass=args.require_pass)

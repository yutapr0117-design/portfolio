#!/usr/bin/env python3
"""Exercise saved-mbox envelopes through the actual source consumers.

AI-generated implementation. Synthetic messages in temporary repositories only;
no archive acquisition, real reading, pin or formal record is performed.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SUBJECT = "Synthetic envelope review"
QUOTE = "The committee will consider the complete license before deciding on approval."
RULE = "The license must include a clear grant before it can be approved."
FORMS = ("mailman", "ordinary", "mixed", "timezone", "single-space", "tabs", "crlf", "short-hour")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def messages(form: str) -> list[bytes]:
    result = []
    for n in (1, 2, 3):
        local, domain, name = ("nelson", "crynwr.com", "Fixture Nelson") if n == 2 else (
            "rosen", "example.invalid", "Fixture Rosen")
        sender = f"{local} at {domain}"
        if form == "ordinary" or form in ("mixed", "crlf") and n == 2:
            sender = f"{local}@{domain}"
        envelope = f"From {sender}  Wed Jan  {n} 00:00:00 2020"
        if form == "timezone":
            envelope = envelope.replace("00:00:00 2020", "00:00:00 +0000 2020")
        elif form == "single-space":
            envelope = envelope.replace("  ", " ")
        elif form == "tabs":
            envelope = envelope.replace(" at ", "\tat\t").replace("  ", "\t")
        elif form == "short-hour":
            envelope = envelope.replace("00:00:00", "0:00:00")
        body = QUOTE if n == 1 else (
            RULE + "\n" + "Synthetic independent evidence matters to this review. " * 18
            + "\nOSI Board Member" if n == 2 else
            "I retract the earlier claim about the approval process.\nOSI Director")
        # These resemble envelopes but belong to the body and must not create messages.
        if n == 1:
            body += ("\n>From quoted@example.invalid  Wed Jan  1 00:00:00 2020"
                     "\n From indented@example.invalid  Wed Jan  1 00:00:00 2020"
                     "\nFrom unicode@example.invalid  Wed Jan  \u0661 00:00:00 2020"
                     "\nFrom unicode@example.invalid  \u017fun Jan  1 00:00:00 2020"
                     "\nFrom this ordinary prose no message begins here.\nBODY-MARKER-ONE")
        text = (envelope + f"\nFrom: {local} at {domain} ({name})\n"
                + f"Date: Wed, {n} Jan 2020 00:00:00 +0000\nSubject: {SUBJECT}\n"
                + f"Message-ID: <envelope-{n}@example.invalid>\n\n{body}\n\n")
        if form == "crlf":
            text = text.replace("\n", "\r\n")
        result.append(text.encode("utf-8"))
    return result


def protected(repo: Path) -> dict:
    paths = [repo / "LICENSES/FROZEN.md", repo / "LICENSES/AS-OF.md",
             repo / "LICENSES/ACD-1.5-GATE.md"]
    paths += list((repo / "LICENSES").glob("READ-THREADS*"))
    paths += list((repo / "LICENSES").glob("THREAD-CANDIDATES*"))
    index = subprocess.run(["git", "rev-parse", "--git-path", "index"], cwd=repo,
                           capture_output=True, text=True, check=True).stdout.strip()
    path = Path(index)
    paths.append(path if path.is_absolute() else repo / path)
    return {str(p): sha(p.read_bytes()) for p in paths if p.is_file()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("checkout", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    repo = args.checkout.resolve()
    real_before = protected(repo)
    results = []
    for form in FORMS:
        with tempfile.TemporaryDirectory(prefix="acd-envelope-") as td:
            root = Path(td)
            scripts = root / ".github/scripts"
            shutil.copytree(repo / ".github/scripts", scripts, ignore=shutil.ignore_patterns("__pycache__"))
            licenses, cache, out = root / "LICENSES", root / "cache", root / "out"
            # add_round は dry-run でも受領文の mirror の親 (docs/files/LICENSES/rounds) が在るかを書込み前に確かめる
            #   (--output-self-test の停止条件) ので、一時 repo にも同じ形の空の dir を置く
            for folder in (licenses / "rounds", cache, out, root / "docs/files/LICENSES/rounds"):
                folder.mkdir(parents=True)
            (licenses / "rounds/INVENTORY-2020-onward.md").write_text(
                "| 日付 | venue | 相手 / 向き | 中身 |\n|---|---|---|---|\n", encoding="utf-8")
            (licenses / "ACD-1.0.against.md").write_text(
                '# Synthetic fixture\n\nRosen 氏 2020: *"' + QUOTE + '"*\n', encoding="utf-8")
            for stem in ("READ-THREADS", "THREAD-CANDIDATES"):
                for suffix in ("", "-2010"):
                    (licenses / f"{stem}{suffix}.txt").write_text("# synthetic fixture\n", encoding="utf-8")
            parts = messages(form)
            archive = cache / "license-review-2020-January.txt"
            archive.write_bytes(b"".join(parts))
            observed = licenses / "rounds/synthetic-observed.txt"
            observed.write_bytes(b"Source: synthetic fixture\n\n----- begin verbatim -----\n" + b"".join(parts))
            subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
            subprocess.run(["git", "add", "LICENSES"], cwd=root, check=True, capture_output=True)
            index_before = (root / ".git/index").read_bytes()

            def snapshot():
                return {p.relative_to(root).as_posix(): sha(p.read_bytes())
                        for folder in (licenses, cache) for p in folder.rglob("*") if p.is_file()}

            before = snapshot()
            env = {**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache), "PYTHONDONTWRITEBYTECODE": "1"}
            def run(command):
                return subprocess.run([sys.executable, *command], cwd=root, capture_output=True,
                                      text=True, timeout=20, env=env)
            def add(label, completed, condition):
                unchanged = before == snapshot() and (root / ".git/index").read_bytes() == index_before
                results.append({"form": form, "consumer": label, "passed": bool(condition and unchanged),
                                "returncode": completed.returncode, "unchanged": unchanged,
                                "stdout": completed.stdout, "stderr": completed.stderr})

            rule_file = out / "rules.json"
            completed = run([str(scripts / "census_decision_statements.py"), "rules", str(rule_file)])
            rows = json.loads(rule_file.read_text()) if rule_file.exists() else []
            add("rules", completed, completed.returncode == 0 and "messages 3;" in completed.stdout
                and len(rows) == 1 and rows[0]["from"].endswith("(Fixture Nelson)")
                and rows[0]["sentence"].startswith(RULE))

            thread_file = out / "threads.json"
            completed = run([str(scripts / "census_decision_statements.py"), "threads", str(thread_file)])
            rows = json.loads(thread_file.read_text()) if thread_file.exists() else []
            add("threads", completed, completed.returncode == 0 and len(rows) == 1
                and rows[0]["messages"] == 3 and rows[0]["start"] == "2020-01-01"
                and "AS-OF: 候補 1 本のうち 0 本を読んだ。1 本は読んでいない" in completed.stdout)

            completed = run([str(scripts / "read_thread.py"), "--start", "2020-01-01", "--subject", SUBJECT])
            add("read-thread", completed, completed.returncode == 0 and "[3]" in completed.stdout
                and ": 3 通" in completed.stdout and RULE in completed.stdout
                and "I retract the earlier claim" in completed.stdout and "BODY-MARKER-ONE" in completed.stdout)

            completed = run([str(scripts / "find_quote_retractions.py")])
            add("retractions", completed, completed.returncode == 0 and "# messages 3 from " in completed.stdout
                and "quotes resolved to a message: 1 / not resolved: 0 / candidates: 1" in completed.stdout
                and "## Fixture Rosen / 2020-01-03" in completed.stdout)

            completed = run([str(scripts / "census_board_self_identification.py")])
            own_blocks = {block.split("\n", 1)[0]: block for block in completed.stdout.split("## ")[1:]}
            add("board", completed, completed.returncode == 0 and set(own_blocks) == {"Fixture Nelson", "Fixture Rosen"}
                and "OSI Board Member" in own_blocks["Fixture Nelson"]
                and "OSI Director" not in own_blocks["Fixture Nelson"]
                and "OSI Director" in own_blocks["Fixture Rosen"]
                and "OSI Board Member" not in own_blocks["Fixture Rosen"])

            completed = run([str(scripts / "add_round.py"), "--list", "license-review", "--month", "2020-January",
                             "--subject", SUBJECT, "--count", "3", "--slug", "synthetic-envelope",
                             "--position", "Synthetic only", "--what", "Fixture", "--why", "Fixture",
                             "--row", "Synthetic", "--dry-run"])
            add("round-dry-run", completed, completed.returncode == 0 and ": 3 通 / 件名に一致 3 通" in completed.stdout
                and "dry-run:" in completed.stdout)

            code = ("import base64,json,sys; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                    "import add_round; print(json.dumps([base64.b64encode(m.encode('utf-8','surrogateescape')).decode('ascii') "
                    "for m in add_round.read_messages(Path(sys.argv[2]))]))")
            completed = run(["-c", code, str(scripts), str(archive)])
            got = json.loads(completed.stdout) if completed.returncode == 0 else []
            add("round-raw-bytes", completed, completed.returncode == 0
                and got == [base64.b64encode(p).decode("ascii") for p in parts])

            completed = run([str(scripts / "verify_dossier_quotations.py"), "--rounds", str(observed)])
            add("saved-rounds", completed, completed.returncode == 0
                and "rounds の通 3 件: 全文 3 / 切った 0" in completed.stdout
                and "/ 一致しない 0" in completed.stdout)
    real_unchanged = real_before == protected(repo)
    passed = sum(row["passed"] for row in results)
    if args.json:
        print(json.dumps({"results": results, "repository_protected_unchanged": real_unchanged}, ensure_ascii=False))
    else:
        for row in results:
            if not row["passed"]:
                print(f"FAIL: {row['form']}/{row['consumer']} rc={row['returncode']} unchanged={row['unchanged']}")
    for form in FORMS:
        group = [r for r in results if r["form"] == form]
        print(f"envelope {form}: {sum(r['passed'] for r in group)}/{len(group)} passed")
    groups = [[r for r in results if r["form"] == form] for form in FORMS]
    summary = ["M=" + "".join("1" if r["passed"] else "0" for r in groups[0])]
    summary += [f"{label}={sum(r['passed'] for r in group)}" for label, group in zip("OXZSTCH", groups[1:])]
    print("envelope groups: " + " ".join(summary))
    print(f"mbox envelope self-test: {passed}/{len(results)} passed; protected unchanged={real_unchanged}")
    return int(passed != len(results) or not real_unchanged)


if __name__ == "__main__":
    raise SystemExit(main())

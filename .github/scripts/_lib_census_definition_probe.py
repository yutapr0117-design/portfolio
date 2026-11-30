"""候補の計算と保存した指紋の関係を、一時資料だけで照合する (Check 498)。"""
import ast
import contextlib
import datetime
import doctest
import email.utils
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
from unittest.mock import patch


def _identity_source(source: str, by_message: bool) -> str:
    """実 threads の重複除去だけを旧 sender/date と Message-ID の対照へ替える。"""
    tree = ast.parse(source)
    thread = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "threads")
    loop = next(n for n in ast.walk(thread) if isinstance(n, ast.For) and isinstance(n.target, ast.Tuple)
                and [v.id for v in n.target.elts if isinstance(v, ast.Name)] ==
                ["_t", "date", "sender", "title", "body", "fname", "msgid"])
    first_count = next(i for i, n in enumerate(loop.body) if isinstance(n, ast.AugAssign)
                       and isinstance(n.target, ast.Name) and n.target.id == "n")
    identity = "msgid" if by_message else "(sender, date)"
    prefix = ast.parse(f"if {identity} in seen:\n    continue\nseen.add({identity})\n").body
    loop.body = prefix + loop.body[first_count:]
    return ast.unparse(ast.fix_missing_locations(tree)) + "\n"


def candidate_definition_examples() -> tuple[int, list[str]]:
    """外部取得・実在の候補一覧・読了・固定資料を書き換えない。"""
    import census_decision_statements as census

    errors, count = [], 0

    def expect(label, condition):
        nonlocal count
        count += 1
        if not condition:
            errors.append(label)

    sha = census.candidate_algorithm_sha
    source = Path(census.__file__).read_text(encoding="utf-8")
    sample = "import re\nLIMIT = 3\nRULE = re.compile('x', re.I)\ndef helper():\n    return LIMIT\ndef threads():\n    return helper(), RULE.pattern\n"
    original = sha(sample)
    for label, changed in (
        ("comment", sample + "# a note\n"),
        ("format", sample.replace("LIMIT = 3", "LIMIT=3")),
        ("docstring", sample.replace("def helper():\n", 'def helper():\n    "Only prose."\n')),
        ("unrelated-function", sample + "def unused():\n    return 99\n"),
    ):
        expect(label, sha(changed) == original)
    for label, changed in (
        ("called-helper", sample.replace("return LIMIT", "return LIMIT + 1")),
        ("constant", sample.replace("LIMIT = 3", "LIMIT = 4")),
        ("static-regex-flags", sample.replace("re.I", "re.M")),
        ("new-called-helper", sample.replace("return LIMIT", "return extra()") + "def extra():\n    return LIMIT\n"),
    ):
        expect(label, sha(changed) != original)
    # 空の type_params/optional fields を表示するかどうかに依存しない既知の構文。
    expect("stable-syntax-format", original == "250f12605b60d7a61ec8648c234ba67b76607d8a4fb87504dd9ba0ff6943a8d2")
    total_docs = doctest.testmod(census)
    expect("existing-doctests", total_docs.failed == 0)

    with tempfile.TemporaryDirectory(prefix="acd-candidate-definition-") as td:
        root = Path(td)
        licenses, cache, scripts = root / "LICENSES", root / "cache", root / ".github/scripts"
        for path in (licenses, cache, scripts):
            path.mkdir(parents=True)
        git_env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True, env=git_env)
        (licenses / "README.md").write_text("Synthetic dossier.\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(root), "add", "LICENSES/README.md"], check=True, capture_output=True, env=git_env)

        def load(label, by_message):
            path = scripts / (label + ".py")
            changed = _identity_source(source, by_message)
            path.write_text(changed, encoding="utf-8")
            module = types.ModuleType(label)
            module.__file__ = str(path)
            exec(compile(changed, str(path), "exec"), module.__dict__)
            module.REPO, module.CACHE, module.CANDIDATES = root, cache, licenses / "THREAD-CANDIDATES.txt"
            return module

        old, revised = load("old_candidate", False), load("revised_candidate", True)
        old_fp, revised_fp = old.definition_fingerprint(), revised.definition_fingerprint()
        expect("message-identity-changes-fingerprint", old_fp != revised_fp)

        def message(title, day, second, number):
            when = datetime.datetime(2026, 11, day, 12, 0, second, tzinfo=datetime.timezone.utc)
            body = " ".join("word" + str(n) for n in range(60)) + " " + str(number)
            return ("From bruce at perens.com  " + when.strftime("%a %b %e %H:%M:%S %Y") + "\n"
                    "From: bruce at perens.com (Bruce Perens)\nDate: " + email.utils.format_datetime(when)
                    + "\nSubject: " + title + "\nMessage-ID: <" + str(number) + "@example.invalid>\n\n" + body + "\n\n")

        archive = "".join(message("Already read discussion", 1, i, i) for i in range(3))
        archive += "".join(message("New simultaneous messages", 30, 0, i + 3) for i in range(3))
        (cache / "license-review-2026-November.txt").write_text(archive, encoding="utf-8")
        for stem in ("THREAD-CANDIDATES", "READ-THREADS"):
            header = census.FP_LINE + old_fp + "\n" if stem == "THREAD-CANDIDATES" else "# Existing reading\n"
            (licenses / (stem + ".txt")).write_text(header, encoding="utf-8")
            (licenses / (stem + "-2010.txt")).write_text(header + "2026-11-01\tAlready read discussion\n", encoding="utf-8")
        original_files = {p.name: p.read_bytes() for p in licenses.glob("*.txt")}

        def run(module, pin=False):
            out, stdout = root / (module.__name__ + ".json"), io.StringIO()
            argv = ["census", "threads", str(out)] + (["--pin"] if pin else [])
            with patch.object(sys, "argv", argv), patch.dict(os.environ, git_env, clear=True), contextlib.redirect_stdout(stdout):
                module.threads(out)
            return json.loads(out.read_text(encoding="utf-8")), stdout.getvalue()

        unread, report = run(old)
        expect("old-census-count", not unread and "AS-OF: 候補 1 本のうち 1 本を読んだ。0 本は読んでいない" in report)
        unread, report = run(revised)
        expect("revised-census-count", len(unread) == 1 and "AS-OF: 候補 2 本のうち 1 本を読んだ。1 本は読んでいない" in report)
        expect("read-only-before-pin", original_files == {p.name: p.read_bytes() for p in licenses.glob("*.txt")})

        def stored():
            return [next((line[len(census.FP_LINE):].split()[0] for line in p.read_text(encoding="utf-8").splitlines()
                          if line.startswith(census.FP_LINE)), None) for p in census.split_files("THREAD-CANDIDATES", licenses)]

        expect("old-stamps-match-old-definition", stored() == [old_fp, old_fp])
        expect("old-stamps-reject-revised-definition", all(value != revised_fp for value in stored()))
        run(revised, pin=True)
        expect("actual-pin-stamps-revised-definition", stored() == [revised_fp, revised_fp])
        expect("actual-pin-two-candidates", len(revised.candidate_rows(licenses)) == 2)
        expect("reading-evidence-unchanged", all((licenses / name).read_bytes() == value for name, value in original_files.items()
                                                if name.startswith("READ-THREADS")))
    return count, errors

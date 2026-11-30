"""読み合わせ資料の出力先を、一時 Git と合成資料だけで対照する。"""
import contextlib
import hashlib
import io
import os
import subprocess
import tempfile
from pathlib import Path
from unittest.mock import patch

import prepare_gate_reading as reading


def output_location_selftest() -> tuple[list[str], int]:
    errors, total = [], 0
    with tempfile.TemporaryDirectory(prefix="acd-output-location-") as directory:
        base = Path(directory)
        root = base / "source"
        licenses = root / "LICENSES"
        licenses.mkdir(parents=True)
        repository, linked, bare = (base / n for n in ("other", "linked", "bare"))
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

        def git(*args):
            subprocess.run(["git", *map(str, args)], check=True, capture_output=True, text=True, env=env)

        git("init", "--quiet", repository)
        git("-C", repository, "-c", "user.name=Offline fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "--quiet", "--allow-empty", "-m", "fixture")
        git("-C", repository, "worktree", "add", "--quiet", "--detach", linked, "HEAD")
        git("init", "--quiet", "--bare", bare)
        alias = base / "alias"
        alias.symlink_to(repository, target_is_directory=True)
        empty, occupied, regular, broken = (base / n for n in ("empty", "occupied", "regular", "broken"))
        empty.mkdir()
        occupied.mkdir()
        (occupied / "existing.txt").write_text("keep", encoding="utf-8")
        regular.write_text("keep", encoding="utf-8")
        broken.mkdir()
        (broken / ".git").write_text("gitdir: missing-metadata\n", encoding="utf-8")
        cases = [
            ("outside new", base / "neutral" / "reading", False),
            ("outside empty", empty, False),
            ("current source", root / "reading", True),
            ("occupied", occupied, True),
            ("regular file", regular, True),
            ("other checkout", repository / "reading", True),
            ("linked worktree", linked / "reading", True),
            ("git metadata", repository / ".git" / "reading", True),
            ("bare repository", bare / "reading", True),
            ("resolved symlink", (alias / "reading").resolve(), True),
            ("broken metadata", broken / "reading", True),
        ]
        for label, destination, expected_bad in cases:
            found = reading.output_location_problem(destination, root)
            total += 1
            if bool(found) != expected_bad:
                errors.append(f"output location {label}: {found}")
        with patch.dict(os.environ, {"GIT_DIR": str(repository / ".git"), "GIT_WORK_TREE": str(repository),
                                     "GIT_CEILING_DIRECTORIES": str(base)}):
            for label, destination, expected_bad in (("env outside", base / "neutral", False),
                                                      ("env inside", repository / "nested" / "reading", True)):
                total += 1
                if bool(reading.output_location_problem(destination, root)) != expected_bad:
                    errors.append(f"output location {label}")
        for label, effect in (("git unavailable", OSError("synthetic git failure")),
                              ("git refused", subprocess.CompletedProcess(["git"], 128, "", "fatal: synthetic refusal"))):
            kwargs = {"side_effect": effect} if isinstance(effect, OSError) else {"return_value": effect}
            with patch.object(reading.subprocess, "run", **kwargs):
                total += 1
                if not reading.output_location_problem(base / "neutral", root):
                    errors.append(f"output location {label} was accepted")

        previous = "Fixture header\n" + reading.RULE + "\n  1.1 Synthetic previous.\n"
        candidate = "Fixture header\n" + reading.RULE + "\n  1.1 Synthetic candidate.\n"
        changes = "ACD-9.9 -- CHANGES FROM ACD-9.8 (DRAFT). Not part of the Dedication.\nSynthetic changes only.\n"
        (licenses / "ACD-9.8.txt").write_text(previous, encoding="utf-8")
        draft = licenses / "ACD-9.9-DRAFT.txt"
        draft.write_text(candidate, encoding="utf-8")
        (licenses / "CHANGES-ACD-9.9.txt").write_text(changes, encoding="utf-8")
        (licenses / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-9.8 -->", encoding="utf-8")
        (licenses / "FROZEN.md").write_text("<!-- FREEZE-DATA: synthetic -->\n```\n" +
            hashlib.sha256(previous.encode()).hexdigest() + "  LICENSES/ACD-9.8.txt\n```\n", encoding="utf-8")
        context = {"pin": {"body": reading._sha(reading.below_rule(candidate)), "changes": reading._sha(changes)},
                   "text": "<!-- GATE-PROMPT -->\n### A\nRead <DIR>.\n### B\nRead <DIR>.\n<!-- /GATE-PROMPT -->"}
        with patch.object(reading, "ROOT", root), patch.object(reading, "working_draft", lambda: draft), \
                patch.object(reading, "problems", lambda *_: ([], context)):
            for label, destination, expected_code in (("CLI outside", base / "output", 0),
                                                       ("CLI other checkout", repository / "output", 1),
                                                       ("CLI linked worktree", linked / "output", 1)):
                with contextlib.redirect_stdout(io.StringIO()):
                    code = reading.main(["--out", str(destination)])
                files = sorted(p.name for p in destination.glob("*")) if destination.exists() else []
                expected_files = ["candidate.txt", "listed-changes.txt", "previous.txt"] if expected_code == 0 else []
                total += 1
                if code != expected_code or files != expected_files:
                    errors.append(f"output location {label}: exit={code}, files={files}")
                elif expected_code == 0 and (destination / "previous.txt").read_text(encoding="utf-8") != reading.below_rule(previous):
                    errors.append(f"output location {label}: previous bytes differ")
        if regular.read_text(encoding="utf-8") != "keep" or (occupied / "existing.txt").read_text(encoding="utf-8") != "keep":
            errors.append("existing output content was modified")
    return errors, total

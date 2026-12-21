"""Actual writer entry points on temporary files; external effects are replaced."""
from __future__ import annotations
import contextlib
import datetime
import hashlib
import importlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from unittest.mock import patch

_REAL_RUN = subprocess.run


def snapshot(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file()}


def invoke(module, argv, no_args=False):
    if argv == ["--help"]:
        process = _REAL_RUN([sys.executable, module.__file__, *argv], text=True, capture_output=True, check=False)
        return process.returncode, process.stdout, process.stderr
    out, err = io.StringIO(), io.StringIO()
    with patch.object(sys, "argv", [module.__file__, *argv]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = module.main() if no_args else module.main(argv)
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else 1
        except Exception as exc:
            code = -1
            err.write(type(exc).__name__ + ": " + str(exc))
    return code, out.getvalue(), err.getvalue()


def row(tool, label, argv, expected, observed, before, after, effects, expected_effects):
    code, stdout, stderr = observed
    return {"tool": tool, "case": label, "argv": argv, "expected_exit": expected, "exit": code,
            "before_sha256": before, "after_sha256": after, "effects": effects,
            "stdout": stdout, "stderr": stderr,
            "correct": code == expected and effects == expected_effects}


def run(repo):
    sys.path.insert(0, str(repo / ".github/scripts"))
    import fetch_osi_watch as watch
    import sync_stated_counts as sync
    import errata_faces as errata
    import paraphrase_sheet as paraphrase
    import measure_legal_uncertainty as legal
    import safe_merge as merge
    import _lib_git_guard as guard
    import _lib_dossier as dossier
    import prepare_version_freeze as freeze
    rows = []
    valid_mail = (b"From reviewer at example.org  Sun Nov  1 00:00:00 2026\n"
                  b"From: Reviewer <reviewer@example.org>\nDate: Sun, 1 Nov 2026 00:00:00 +0000\n"
                  b"Subject: Synthetic review\n\nSynthetic archive material.\n")
    cases = [
        ("ordinary destination", ["{out}"], 0, True, False),
        ("cache first", ["--to-cache", "{out}"], 0, True, True),
        ("cache last", ["{out}", "--to-cache"], 0, True, True),
        ("dry-run after", ["{out}", "--to-cache", "--dry-run"], 2, False, False),
        ("dry-run before", ["--dry-run", "--to-cache", "{out}"], 2, False, False),
        ("unknown check", ["{out}", "--check"], 2, False, False),
        ("abbreviated cache", ["{out}", "--to-cach"], 2, False, False),
        ("extra destination", ["{out}", "{extra}"], 2, False, False),
        ("help", ["--help"], 0, False, False),
    ]
    for label, args, expected, writes, copies in cases:
        with tempfile.TemporaryDirectory(prefix="acd-watch-args-") as td:
            root = Path(td); cache = root / "cache"; cache.mkdir()
            out = root / "watch"
            args = [a.format(out=out, extra=root / "extra") for a in args]
            before = snapshot(root); calls = []
            def response(request, **kwargs):
                calls.append(request.full_url)
                # 議事録と blog は監視する日付が読めないと取得失敗に数える (main の fetch_osi_watch)。頁の形を合わせる (2026-12-03)
                if request.full_url.rstrip("/").endswith("/minutes"):
                    return io.BytesIO(b'<a href="/meeting-minutes/2026-11-01">Synthetic minutes</a>')
                if request.full_url.rstrip("/").endswith("/blog"):
                    return io.BytesIO(b'<time class="published" datetime="2026-11-01T00:00:00+00:00">1 Nov</time>')
                if request.full_url.endswith("/latest.json"):  # Discourse の最新の題 (fetch_osi_watch の DISCOURSE)
                    return io.BytesIO(b'{"topic_list": {"topics": [{"id": 1, "title": "Synthetic", "last_posted_at": "t"}]}}')
                return io.BytesIO(valid_mail)
            with patch.object(watch.urllib.request, "urlopen", side_effect=response), patch.object(watch.time, "sleep"), \
                    patch.dict(os.environ, {"DOSSIER_ARCHIVE_CACHE": str(cache)}), patch.object(Path, "home", return_value=root / "home"):
                (root / "home").mkdir()
                result = invoke(watch, args, True)
            after = snapshot(root)
            effects = {"requests": len(calls), "watch_files": len([p for p in out.rglob("*") if p.is_file()]),
                       "cache_files": len(list(cache.iterdir())), "same": before == after}
            # 取得先は 11 (両リストの今月と先月 4・opensource.org の 6・Discourse の最新の題 1・2026-12-21)、写しは 11 + summary.json
            wanted = {"requests": 11 if writes else 0, "watch_files": 13 if writes else 0,
                      "cache_files": 4 if copies else 0, "same": not writes}
            rows.append(row("fetch_osi_watch", label, args, expected, result, before, after, effects, wanted))

    cases = [
        ("preview", [], 1, False), ("apply", ["--apply"], 0, True),
        ("apply dry-run", ["--apply", "--dry-run"], 2, False),
        ("dry-run apply", ["--dry-run", "--apply"], 2, False),
        ("unknown check", ["--apply", "--check"], 2, False),
        ("abbreviated apply", ["--appl"], 2, False),
        ("extra operand", ["--apply", "unexpected"], 2, False),
        ("help", ["--help"], 0, False),
    ]
    for label, args, expected, writes in cases:
        with tempfile.TemporaryDirectory(prefix="acd-count-args-") as td:
            root = Path(td); licenses = root / "LICENSES"; licenses.mkdir()
            target = licenses / "count.md"; target.write_text("9\n", encoding="utf-8")
            (licenses / "ACD-1.0.errata.md").write_text("# Synthetic errata\n", encoding="utf-8")
            # 件数の入力 (against / errata の全分冊) が無いか空なら止まる (main の sync_stated_counts)。合成の 1 行を置く (2026-12-03)
            for name in (*dossier.AGAINST_FILES, *dossier.ERRATA_FILES):
                if not (licenses / name).exists():
                    (licenses / name).write_text("# Synthetic count input\n", encoding="utf-8")
            site = {"path": target, "line": 1, "start": 0, "end": 1, "old": "9", "new": "2", "what": "fixture"}
            before = snapshot(root)
            with patch.object(guard, "require_unambiguous_origin"), patch.object(sync, "ROOT", root), \
                    patch.object(sync, "length_sites", return_value=([site], [])), \
                    patch.object(sync, "count_sites", return_value=[]), patch.object(sync, "defects_sites", return_value=[]), \
                    patch.object(sync, "reviewers_size_sites", return_value=[]), patch.object(sync, "asof_sites", return_value=[]), \
                    patch.object(freeze, "errata_closures", return_value=(0, {}, [], {})):
                result = invoke(sync, args)
            after = snapshot(root)
            effects = {"text": target.read_text(), "same": before == after}
            rows.append(row("sync_stated_counts", label, args, expected, result, before, after, effects,
                            {"text": "2\n" if writes else "9\n", "same": not writes}))

    cases = [
        ("inspect", ["E1"], 0, False, True), ("apply before", ["--apply-counts", "E1"], 0, True, True),
        ("apply after", ["E1", "--apply-counts"], 0, True, True),
        ("apply dry-run", ["E1", "--apply-counts", "--dry-run"], 2, False, False),
        ("extra operand", ["E1", "--apply-counts", "unexpected"], 2, False, False),
        ("abbreviated apply", ["E1", "--apply-count"], 2, False, False),
        ("missing id", ["--apply-counts"], 2, False, False),
        ("help", ["--help"], 0, False, False),
    ]
    for label, args, expected, writes, checks in cases:
        with tempfile.TemporaryDirectory(prefix="acd-errata-args-") as td:
            root = Path(td); target = root / "count.txt"; target.write_text("9\n")
            calls = []
            def child(command, **kwargs):
                calls.append(command[1:])
                if command[1].endswith("sync_stated_counts.py"):
                    target.write_text("2\n")
                return subprocess.CompletedProcess(command, 0, "Repository consistency check passed — all invariants hold.\n", "")
            before = snapshot(root)
            with patch.object(guard, "require_unambiguous_origin"), patch.object(errata, "ROOT", root), \
                    patch.object(dossier, "errata_text", return_value="| E1 | Synthetic errata |\n"), \
                    patch.object(errata.subprocess, "run", side_effect=child):
                result = invoke(errata, args)
            after = snapshot(root)
            effects = {"update": sum(c[0].endswith("sync_stated_counts.py") for c in calls),
                       "check": sum(c[0].endswith("check_repository_consistency.py") for c in calls),
                       "text": target.read_text(), "same": before == after}
            wanted = {"update": int(writes), "check": int(checks), "text": "2\n" if writes else "9\n", "same": not writes}
            rows.append(row("errata_faces", label, args, expected, result, before, after, effects, wanted))

    cases = [
        ("preview", ["--version", "1.4", "{note}"], 0, False),
        ("write first", ["--out", "{out}", "--version", "1.4", "{note}"], 0, True),
        ("write middle", ["--version", "1.4", "{note}", "--out", "{out}"], 0, True),
        ("mapping", ["--map", "1.4-1.5", "{note}", "--out", "{out}"], 0, True),
        ("write dry-run", ["--version", "1.4", "--out", "{out}", "{note}", "--dry-run"], 2, False),
        ("abbreviated output", ["--version", "1.4", "--ou", "{out}", "{note}"], 2, False),
        ("missing version", ["--version"], 2, False),
        ("missing output", ["--out"], 2, False),
        ("map and version", ["--map", "1.4-1.5", "--version", "1.4", "{note}"], 2, False),
        ("selftest and out", ["--self-test", "--out", "{out}"], 2, False),
        ("help", ["--help"], 0, False),
    ]
    for label, args, expected, writes in cases:
        with tempfile.TemporaryDirectory(prefix="acd-sheet-args-") as td:
            root = Path(td); licenses = root / "LICENSES"; licenses.mkdir()
            # 1.5 を確定した後の tree (確定の予行) では ACD-1.5.txt が在り、--map 1.4-1.5 はそれを読む。在る方を写す (2026-12-03)
            for name in ("ACD-1.4.txt", "ACD-1.5-DRAFT.txt", "ACD-1.5.txt", "CLAUSE-MAP-1.4-1.5.tsv"):
                if (repo / "LICENSES" / name).exists():
                    shutil.copyfile(repo / "LICENSES" / name, licenses / name)
            (licenses / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n", encoding="utf-8")
            note = root / "note.md"; note.write_text("The condition is in §1.3.\n", encoding="utf-8")
            out = root / "output"
            args = [a.format(out=out, note=note) for a in args]
            before = snapshot(root)
            with patch.object(paraphrase, "ROOT", root), patch.object(paraphrase, "L", licenses):
                result = invoke(paraphrase, args)
            after = snapshot(root)
            output = {p.name: p.read_text(encoding="utf-8") for p in out.glob("*")} if out.exists() else {}
            effects = {"output_count": len(output), "input_same": all(after.get(k) == v for k, v in before.items()),
                       "out_exists": out.exists(), "has_clause": all("§1.3" in s for s in output.values())}
            wanted = {"output_count": int(writes), "input_same": True, "out_exists": writes, "has_clause": True}
            rows.append(row("paraphrase_sheet", label, args, expected, result, before, after, effects, wanted))

    cases = [
        ("preview", [], 0, False), ("pin", ["--pin"], 0, True),
        ("pin dry-run", ["--pin", "--dry-run"], 2, False), ("dry-run pin", ["--dry-run", "--pin"], 2, False),
        ("extra operand", ["--pin", "unexpected"], 2, False), ("abbreviated pin", ["--pi"], 2, False),
        ("help after pin", ["--pin", "--help"], 0, False),
    ]
    for label, args, expected, writes in cases:
        with tempfile.TemporaryDirectory(prefix="acd-ledger-args-") as td:
            root = Path(td); ledger = root / "LEGAL-UNCERTAINTY.md"
            # 基準線は第 1〜16 節が揃っていないと読まない (main の measure_legal_uncertainty)。16 行で置く (2026-12-03)
            ledger.write_text("# Synthetic ledger\n<!-- BASELINE-DATA\n" + "".join(f"{n} 9 0 0 0 0 0 0 0 0 0\n" for n in range(1, 17))
                              + "-->\n", encoding="utf-8")
            before = snapshot(root)
            with patch.object(legal, "LEDGER", ledger), patch.object(legal, "count", return_value=({1: Counter(Q=2)}, [])), \
                    patch.object(legal, "baseline_items", return_value=(None, set())), \
                    patch.object(legal, "open_items", return_value={("Q", 1, "synthetic-q1"), ("Q", 1, "synthetic-q2")}), \
                    patch.object(legal, "NO_DEST", [], create=True), patch.object(legal, "NO_SRC", [], create=True), \
                    patch.object(legal, "MISSING19", [], create=True), patch.object(legal, "section19", return_value=(Counter({"行": 1, "一意": 1}), [])), \
                    patch.object(legal, "scan_uncovered", return_value=(0, [])):
                result = invoke(legal, args)
            after = snapshot(root)
            text = ledger.read_text()
            effects = {"same": before == after, "has_new_value": "\n1 2 0 0 0 0 0 0 0 0 0\n" in text}
            rows.append(row("measure_legal_uncertainty", label, args, expected, result, before, after, effects,
                            {"same": not writes, "has_new_value": writes}))

    cases = [
        ("default generation", [], 0, True), ("check", ["--check"], 0, False),
        ("explicit generation", ["--version", "1.4"], 0, True),
        ("explicit check first", ["--check", "--version", "1.4"], 0, False),
        ("explicit check last", ["--version", "1.4", "--check"], 0, False),
        ("unknown check", ["--chec"], 2, False), ("dry-run", ["--dry-run"], 2, False),
        ("extra operand", ["unexpected"], 2, False), ("missing version", ["--version"], 2, False),
        ("invalid version", ["--version", "one"], 2, False), ("help", ["--help"], 0, False),
    ]
    for label, args, expected, writes in cases:
        with tempfile.TemporaryDirectory(prefix="acd-xml-args-") as td:
            root = Path(td); licenses = root / "LICENSES"; licenses.mkdir()
            for version in ("1.0", "1.4"):
                for suffix in (".txt", ".spdx.xml"):
                    shutil.copyfile(repo / "LICENSES" / f"ACD-{version}{suffix}", licenses / f"ACD-{version}{suffix}")
            # Generation uses the actual preserved input, writing only its temporary copy.
            before = snapshot(root)
            paths = [licenses / f"ACD-{version}.spdx.xml" for version in ("1.0", "1.4")]
            if writes:
                # main の生成は中身が同じなら書かない。書く道を通すため、生成する場合は写しを古くしておく (2026-12-03)
                for p in paths:
                    p.write_bytes(p.read_bytes() + b"<!-- stale fixture -->\n")
                before = snapshot(root)
            stamps = [p.stat().st_mtime_ns for p in paths]
            out, err = io.StringIO(), io.StringIO()
            with patch.object(sys, "argv", [str(repo / ".github/scripts/generate_spdx_license_xml.py"), *args]), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                try:
                    spec = importlib.util.spec_from_file_location("xml_args_control", repo / ".github/scripts/generate_spdx_license_xml.py")
                    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
                    module.ROOT = root
                    module.SRC = licenses / f"ACD-{module.VERSION}.txt"
                    module.OUT = licenses / f"ACD-{module.VERSION}.spdx.xml"
                    if args == ["--help"]:
                        process = _REAL_RUN([sys.executable, module.__file__, *args], text=True, capture_output=True, check=False)
                        code = process.returncode; out.write(process.stdout); err.write(process.stderr)
                    else:
                        code = module.main()
                except SystemExit as exc:
                    code = exc.code if isinstance(exc.code, int) else 1
                except Exception as exc:
                    code = -1; err.write(type(exc).__name__ + ": " + str(exc))
            after = snapshot(root)
            effects = {"same_bytes": before == after, "wrote_xml": any(p.stat().st_mtime_ns != stamp for p, stamp in zip(paths, stamps)),
                       "restored": all(p.read_bytes() == (repo / "LICENSES" / p.name).read_bytes() for p in paths
                                       if p.stat().st_mtime_ns != dict(zip(paths, stamps))[p])}
            rows.append(row("generate_spdx_license_xml", label, args, expected, (code, out.getvalue(), err.getvalue()),
                            before, after, effects, {"same_bytes": not writes, "wrote_xml": writes, "restored": True}))

    cases = [
        ("dry-run", ["731", "--dry-run"], 0, False, False),
        ("merge dispatch", ["731"], 0, True, False),
        ("unknown dryrun", ["731", "--dryrun"], 2, False, False),
        ("unknown check", ["731", "--check"], 2, False, False),
        ("resolve", ["--resolve", "{file}"], 0, False, True),
        ("resolve dry-run", ["--resolve", "{file}", "--dry-run"], 2, False, False),
        ("resolve unknown", ["--resolve", "{file}", "--check"], 2, False, False),
        ("resolve reland", ["--resolve", "{file}", "--reland"], 2, False, False),
        ("dry-run reland", ["731", "--dry-run", "--reland"], 2, False, False),
        ("help", ["--help"], 0, False, False),
    ]
    # main の resolver は元の行 (diff3 の base) が無い塊を解かない。HEAD 側だけが変えた塊にして実の書く道を通す (2026-12-03)
    conflict = "<<<<<<< HEAD\n1 item\n||||||| base\n2 item\n=======\n2 item\n>>>>>>> branch\n"
    for label, args, expected, dispatch_merge, resolve in cases:
        with tempfile.TemporaryDirectory(prefix="acd-merge-args-") as td:
            root = Path(td); target = root / "conflict.md"; target.write_text(conflict)
            args = [a.format(file=target) for a in args]
            calls = []
            def command(command, **kwargs):
                calls.append(command)
                if command[:3] == ["gh", "pr", "view"]:
                    data = {"state": "MERGED"} if command[-1] == "state" else {
                        "state": "OPEN", "headRefName": "synthetic", "headRefOid": "a"*40,
                        "statusCheckRollup": [{"name": "validate-level-constraints", "conclusion": "SUCCESS"}]}
                    return subprocess.CompletedProcess(command, 0, json.dumps(data), "")
                if command[:2] == ["git", "ls-remote"]:
                    return subprocess.CompletedProcess(command, 0, "a"*40 + "\trefs/heads/synthetic\n", "")
                if command[:2] == ["git", "rev-parse"]:
                    return subprocess.CompletedProcess(command, 0, "b"*40 + "\n", "")
                return subprocess.CompletedProcess(command, 0, "", "")
            before = snapshot(root)
            with patch.object(guard, "require_unambiguous_origin"), patch.object(merge, "ROOT", root), \
                    patch.object(merge, "run", side_effect=command), patch.object(merge, "overlay_check", return_value=(True, "fixture")), \
                    patch.object(merge, "revert_check", return_value=[]):
                result = invoke(merge, args)
            after = snapshot(root)
            effects = {"merge_calls": sum(c[:3] == ["gh", "pr", "merge"] for c in calls),
                       "same": before == after, "resolved": target.read_text() == "1 item\n",
                       "no_commands_on_reject": not calls if expected == 2 else True}
            wanted = {"merge_calls": int(dispatch_merge), "same": not resolve, "resolved": resolve,
                      "no_commands_on_reject": True}
            rows.append(row("safe_merge", label, args, expected, result, before, after, effects, wanted))
    return rows


if __name__ == "__main__":
    if sys.argv[1:] != ["--self-test"]:
        print("Usage: _selftest_writer_arguments.py --self-test", file=sys.stderr)
        raise SystemExit(2)
    rows = run(Path(__file__).resolve().parents[2])
    bad = [f"{x['tool']}: {x['case']}" for x in rows if not x["correct"]]
    print(f"writer argument self-test: {len(rows) - len(bad)} / {len(rows)} passed")
    for failure in bad:
        print(failure, file=sys.stderr)
    raise SystemExit(bool(bad))

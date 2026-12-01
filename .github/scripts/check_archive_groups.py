#!/usr/bin/env python3
"""Check 489: 件名だけの集計を外部の返信率として表示しないことを一時mboxで照らす。"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import runpy
import sys
import tempfile
from unittest.mock import patch


def errors(scripts: Path) -> list[str]:
    """単独投稿・他者返信・自己再投稿・年をまたぐ別会話でも実際の集計の意味を保つ。"""
    bad = []
    cases = [("single", [(2024, "Alice")], 1, 1),
             ("external reply", [(2024, "Alice"), (2024, "Bob")], 1, 0),
             ("self repost", [(2024, "Alice"), (2024, "Alice")], 1, 0),
             ("separate years", [(2024, "Alice"), (2026, "Bob")], 2, 0)]
    for name, posts, months, single in cases:
        with tempfile.TemporaryDirectory() as td:
            cache = Path(td)
            bodies = {}
            for i, (year, sender) in enumerate(posts, 1):
                mon = f"{year}-January"
                msg = (f"From sender at example.test  Mon Jan  1 00:00:00 {year}\n"
                       f"From: {sender} <{sender.lower()}@example.test>\n"
                       f"Date: 1 Jan {year} 00:00:0{i} +0000\n"
                       "Subject: For approval: Example license\n"
                       f"Message-ID: <{i}@example.test>\n\nSynthetic message {i}.\n\n")
                bodies[mon] = bodies.get(mon, "") + msg
            for mon, body in bodies.items():
                for prefix in ("", "license-review-", "license-discuss-"):
                    (cache / f"{prefix}{mon}.txt").write_text(body, encoding="utf-8")
            env = {"DOSSIER_ARCHIVE_CACHE": td, "ARCHIVE_CACHE": td}
            out = io.StringIO()
            with patch.dict(os.environ, env), patch.object(sys, "argv", ["archive_census.py"]), contextlib.redirect_stdout(out):
                # archive_census は main() の終了コードを sys.exit で返す。0 以外は対照の失敗、0 はこの検査を続ける
                #   (SystemExit をここで受けないと、対照の途中で検査の process ごと黙って終わる)
                try:
                    runpy.run_path(str(scripts / "archive_census.py"), run_name="__main__")
                except SystemExit as exc:
                    if exc.code not in (0, None):
                        bad.append(f"archive {name}: exit {exc.code}")
                        continue
            text = out.getvalue()
            counts = json.loads(text.splitlines()[-1])
            expected = [months, len(posts), 1, single, float(100 * single)]
            if any(counts[lst] != expected for lst in ("license-review", "license-discuss")):
                bad.append(f"archive {name}: counts {counts!r}")
            if "件名群 / 1通だけ" not in text or "外部の返信の有無は測定しない" not in text:
                bad.append(f"archive {name}: subject-group scope missing")
            spec = importlib.util.spec_from_file_location("_full_archive_groups", scripts / "census_license_review_archive.py")
            full = importlib.util.module_from_spec(spec)
            out = io.StringIO()
            with patch.dict(os.environ, env), patch.object(sys, "argv", ["census_license_review_archive.py"]), contextlib.redirect_stdout(out):
                spec.loader.exec_module(full)
                full.months = lambda: sorted(bodies)
                rc = full.main()
            text = out.getvalue()
            match = re.search(r"承認依頼形の件名群 (\d+)\s+1通だけ (\d+) \(([\d.]+)%\)", text)
            if rc != 0 or not match or (int(match[1]), int(match[2]), float(match[3])) != (1, single, float(100 * single)):
                bad.append(f"full archive {name}: numeric group summary missing")
            if "外部の返信の有無は測定しない" not in text or f"messages {len(posts)}   subject_groups 1" not in text:
                bad.append(f"full archive {name}: subject-group scope missing")
    return bad


if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        raise SystemExit(0)
    issues = errors(Path(__file__).resolve().parent)
    for issue in issues:
        print(issue)
    print(f"archive-group-controls: {8 if not issues else 0}/8 passed")
    raise SystemExit(bool(issues))

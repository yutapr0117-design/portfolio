"""Check 492 の対象選択を、架空の8語と一時Gitだけで確かめる。"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import build_private_phrase_hashes as scan


def private_scan_selftest_errors() -> list[str]:
    """32対象 + 3登録対照。実hash一覧・私信・公開アーカイブを読まない。"""
    phrase = "cedar orchard amber lantern cobalt pebble meadow falcon"
    key = scan.phrase_key(phrase.split())
    data = phrase.encode("utf-8")
    cases = [(f"legacy{suffix}", data, True)
             for suffix in (".md", ".txt", ".json", ".html", ".js", ".yml", ".py")]
    cases += [(f"additional{suffix}", data, True)
              for suffix in (".mjs", ".cjs", ".css", ".xml", ".svg", ".tsv", ".toml", ".webmanifest", "")]
    cases += [
        ("unknown.futureformat", data, True), ("uppercase.MD", data, True),
        ("LICENSES/rounds/public.md", data, False),
        ("LICENSES/rounds/public.futureformat", data, False),
        ("LICENSES/rounds/offlist-stub.md", data, True),
        ("LICENSES/rounds/offlist-stub.futureformat", data, True),
        ("LICENSES/rounds/README.md", data, True),
        ("LICENSES/rounds/INVENTORY-1999-2012.md", data, True),
        ("LICENSES/rounds/INVENTORY-2013-2019.md", data, True),
        ("LICENSES/rounds/INVENTORY-2020-onward.md", data, True),
        (scan.HASHES, data, False), ("untracked.md", data, False),
        ("nul.binary", b"\0\n" + data, False), ("invalid.binary", b"\xff\n" + data, False),
        ("legacy-invalid.md", b"\xff\n" + data, True), ("legacy-nul.md", b"\0\n" + data, True),
    ]
    bad = []
    # 外側のGIT_DIR等で一時repoが別のtreeを参照しない。
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    with patch.dict(os.environ, env, clear=True), tempfile.TemporaryDirectory(prefix="acd-private-scan-") as directory:
        root = Path(directory) / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
        for name, content, _expected in cases:
            file = root / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(content)
        tracked = [name for name, _data, _expected in cases if name != "untracked.md"]
        subprocess.run(["git", "add", "--force", "--", *tracked], cwd=root, check=True, capture_output=True)
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            hits = scan.tree_hits(root, {key})
        for name, _data, expected in cases:
            if hits.get(name, 0) != (1 if expected else 0):
                bad.append(f"private scan self-test target {name}")
        if phrase in repr(hits) + output.getvalue():
            bad.append("private scan self-test returned or printed body")

        # 同じ選択は登録時の『既にtreeにある文を除く』にも使う。
        source = Path(directory) / "outside.txt"
        source.write_text(phrase, encoding="utf-8")
        for label, in_tree, public, expected in (("existing-text", True, "", set()),
                                                  ("new-phrase", False, "", {key}),
                                                  ("public-source", False, phrase, set())):
            for name in tracked:
                (root / name).write_text("", encoding="utf-8")
            if in_tree:
                (root / "additional.css").write_text(phrase, encoding="utf-8")
            output = io.StringIO()
            with patch.object(scan, "ROOT", root), patch.object(scan, "load_sources", return_value=public), \
                    patch.object(sys, "argv", ["build_private_phrase_hashes.py", str(source)]), \
                    contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                result = scan.main()
            if result != 0 or scan.read_hashes(root) != expected:
                bad.append(f"private scan self-test registration {label}")
            if phrase in (root / scan.HASHES).read_text(encoding="utf-8") + output.getvalue():
                bad.append(f"private scan self-test registration body {label}")
    return bad

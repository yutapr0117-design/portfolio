#!/usr/bin/env python3
"""build_private_phrase_hashes.py — 私信の本文を repo に書かず、語の連なりの hash だけを登録する。

**なぜ在るか。** 第三者との private off-list correspondence は本文を公開しない
(`LICENSES/rounds/README.md` の例外節)。それでも引用が分析の文書へ残っていた例があり、手の掃引は
mirror doc を直して元の script を見落とした (2026-11-07)。Check 492 が hash の一覧を読み、語の連なりが
tree へ戻ると RED にする。一覧から本文は読めない。

**やること**: 渡された file の 8 語の連なりの hash を一覧へ足す。公開の一次資料と今の tree に在る連なりは
足さない。steward 本人の文と公開の通知の文が RED にならないようにするためである。

使い方 (本文は repo の外に置く):
    DOSSIER_ARCHIVE_CACHE=<cache> python3 .github/scripts/build_private_phrase_hashes.py <file> [...]
    python3 .github/scripts/build_private_phrase_hashes.py --self-test-sources
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

from _lib_rounds_inventory import is_inventory
from verify_dossier_quotations import load_sources

ROOT = Path(__file__).resolve().parents[2]
HASHES = ".github/scripts/private_phrase_hashes.txt"
WIDTH = 8
TEXT = (".md", ".txt", ".json", ".html", ".js", ".yml", ".py")


def phrase_key(words: list[str]) -> str:
    return hashlib.blake2b(" ".join(words).encode("utf-8"), digest_size=6).hexdigest()


def _private_norm(text: str) -> str:
    """保管済み hash の語分割を維持する。引用照合の正規化の変更を持ち込まない。

    =XX / 軟改行も既存キーの形式として残す。一般の本文を復号する規則ではない。
    """
    text = text.replace("=\n", "")
    text = re.sub(r"=[0-9A-F]{2}", " ", text)
    text = re.sub(r"<[a-z][a-z0-9+.-]*://[^>]*>", " ", text)
    return " ".join(re.sub(r"[^A-Za-z0-9]+", " ", text.lower()).split())


def keys_of(text: str) -> set[str]:
    words = _private_norm(text).split()
    return {phrase_key(words[i:i + WIDTH]) for i in range(len(words) - WIDTH + 1)}


def parse_hashes(text: str) -> set[str]:
    """6-byte digest の一覧を全件検証する。不正な token の本文は誤りにも出さない。"""
    hashes = set()
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        for token in line.split():
            if not re.fullmatch(r"[0-9a-fA-F]{12}", token):
                raise ValueError(f"hash inventory line {number}: expected 12 hexadecimal characters")
            key = token.lower()
            if key in hashes:
                raise ValueError(f"hash inventory line {number}: duplicate digest")
            hashes.add(key)
    return hashes


def read_hashes(root: Path) -> set[str]:
    return parse_hashes((root / HASHES).read_text(encoding="utf-8"))


def inventory_selftest() -> list[str]:
    """登録済みの hash や私信を使わず、一覧を読む契約の正負対照を返す。"""
    first, second = "012345abcdef", "fedcba543210"
    cases = [
        ("single", first, {first}),
        ("uppercase", first.upper(), {first}),
        ("rows", f"{first}\t{second}\r\n", {first, second}),
        ("comments", f"  # synthetic\n\n{first}\n# ignored\n", {first}),
        ("empty", "# synthetic\n", set()),
        ("short", first[:-1], None),
        ("long", first + "0", None),
        ("nonhex", "g" + first[1:], None),
        ("prefix", "0x" + first, None),
        ("punctuation", first + ",", None),
        ("nonascii", "０" + first[1:], None),
        ("inline-comment", first + " # synthetic", None),
        ("duplicate", first + "\n" + first, None),
        ("case-duplicate", first + " " + first.upper(), None),
        ("bad-later", first + "\n" + second[:-1], None),
    ]
    failures = []
    for label, text, expected in cases:
        try:
            actual = parse_hashes(text)
        except ValueError as exc:
            actual = None
            if text.strip() and text.strip() in str(exc):
                failures.append(label + ": input disclosed")
        if actual != expected:
            failures.append(label)
    return failures


def scanned_files(root: Path) -> list[str]:
    """既知形式と UTF-8・非 NUL の file。公開リストは見ない (私信の stub は見る)。"""
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, text=True, capture_output=True).stdout.split("\0")
    selected = []
    for f in tracked:
        if not f or f == HASHES:
            continue
        # 在庫表は我々の記録で、公開リストの原文ではない。そこへ戻った私信も見る。
        if f.startswith("LICENSES/rounds/") and "offlist" not in f and not is_inventory(f.removeprefix("LICENSES/rounds/")):
            continue
        if not f.endswith(TEXT):
            # 拡張子だけで mjs/CSS/XML/無拡張子等の公開テキストを落とさない。
            # 既知形式の置換復号は保ち、追加分だけを UTF-8・非 NUL に限る。
            data = (root / f).read_bytes()
            if b"\0" in data:
                continue
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                continue
        selected.append(f)
    return selected


def tree_hits(root: Path, hashes: set[str]) -> dict[str, int]:
    """語の連なりが一覧に当たった file と件数。本文は返さない。"""
    hits = {}
    for f in scanned_files(root):
        found = keys_of((root / f).read_text(encoding="utf-8", errors="replace")) & hashes
        if found:
            hits[f] = len(found)
    return hits


def main() -> int:
    if not sys.argv[1:]:
        sys.exit(__doc__)
    # 一覧の検査（#5946）を入力を読む前に —— 壊れた一覧で私信を読んで捨てない
    existing = read_hashes(ROOT)
    sources = []
    for index, path in enumerate(sys.argv[1:], 1):
        try:
            sources.append(Path(path).read_text(encoding="utf-8"))
        except (OSError, UnicodeError):
            # 私信の値や復号に失敗した bytes は診断にも出さない（#6108）。
            print(f"ERROR: input {index} could not be read as UTF-8; no hashes written", file=sys.stderr)
            return 2
    new = set().union(*(keys_of(t) for t in sources))
    # 原文の区切りを norm() で消す前に分ける。別々の原文の端を継いだ8語は公開の逐語でない。
    public = {key for source in load_sources(str(ROOT)).split(" || ") for key in keys_of(source)}
    for f in scanned_files(ROOT):
        public |= keys_of((ROOT / f).read_text(encoding="utf-8", errors="replace"))
    merged = sorted(existing | (new - public))
    head = [ln for ln in (ROOT / HASHES).read_text(encoding="utf-8").splitlines() if ln.lstrip().startswith("#")]
    rows = [" ".join(merged[i:i + 8]) for i in range(0, len(merged), 8)]
    (ROOT / HASHES).write_text("\n".join(head + rows) + "\n", encoding="utf-8")
    print(f"連なり {len(new)} 件のうち公開か tree に在る {len(new & public)} 件を除き、一覧は {len(merged)} 件になった")
    return 0


def _self_test_sources() -> None:
    """合成資料だけで登録→Check 492 の読取りを通し、原文を跨ぐ誤除外を検出する。"""
    import contextlib
    import io
    import os
    import tempfile
    from unittest.mock import patch
    import verify_dossier_quotations as quotations
    phrase = "willow compass glacier copper orchard violet quartz lantern"
    left, right = " ".join(phrase.split()[:4]), " ".join(phrase.split()[4:])
    key, seeds = phrase_key(phrase.split()), {f"{n:012x}" for n in range(100)}
    cases = [
        ("separate sources", {"LICENSES/ACD-1.0.txt": left, "LICENSES/ACD-1.1.txt": right}, {}, True),
        ("one public source", {"LICENSES/ACD-1.0.txt": phrase}, {}, False),
        ("later whole source", {"LICENSES/ACD-1.0.txt": left, "LICENSES/ACD-1.1.txt": right,
                                 "LICENSES/ACD-1.2.txt": phrase}, {}, False),
        ("separate archives", {}, {"a.txt": left, "b.txt": right}, True),
        ("archive and source", {"LICENSES/ACD-1.0.txt": right}, {"a.txt": left}, True),
        ("split one source", {"LICENSES/rounds/source-1of2.txt": left + "\n",
                              "LICENSES/rounds/source-2of2.txt": right}, {}, False),
        ("already in tree", {"README.md": phrase}, {}, False),
        ("not public", {}, {}, True),
    ]
    # 実cache・追加取得物・私信・hash一覧は使わない。外側のgit設定で別のtreeを読ませない。
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["DOSSIER_EXTRA_SOURCES"] = ""
    with patch.dict(os.environ, env, clear=True), tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        private = base / "synthetic-private.txt"
        private.write_text(phrase, encoding="utf-8")
        for index, (label, sources, archives, protected) in enumerate(cases):
            root, cache = base / f"repo-{index}", base / f"cache-{index}"
            root.mkdir()
            cache.mkdir()
            for name, text in sources.items():
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            for name, text in archives.items():
                (cache / name).write_text(text, encoding="utf-8")
            hashes = root / HASHES
            hashes.parent.mkdir(parents=True, exist_ok=True)
            hashes.write_text("# Synthetic hashes\n" + "\n".join(sorted(seeds)) + "\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(root)], capture_output=True, check=True)
            subprocess.run(["git", "add", "."], cwd=root, capture_output=True, check=True)
            output = io.StringIO()
            with patch.object(sys.modules[__name__], "ROOT", root), patch.object(quotations, "CACHE", str(cache)), \
                    patch.object(sys, "argv", ["build_private_phrase_hashes.py", str(private)]), contextlib.redirect_stdout(output):
                result = main()
            expected = seeds | {key} if protected else seeds
            # 登録後に逐語を戻した場合、Check 492 が同じ manifest を読み発見できるか。
            (root / "new-analysis.md").write_text(phrase, encoding="utf-8")
            subprocess.run(["git", "add", "new-analysis.md"], cwd=root, capture_output=True, check=True)
            hits = tree_hits(root, read_hashes(root))
            if result or read_hashes(root) != expected or hits != ({"new-analysis.md": 1} if protected else {}):
                raise AssertionError(f"private source self-test: {label}")
            if phrase in hashes.read_text(encoding="utf-8") + output.getvalue() + repr(hits):
                raise AssertionError(f"private source self-test printed body: {label}")
    print(f"private source self-test: {len(cases)} passed")


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'build_private_phrase_hashes.py (docstring なし)')
        _sys_help.exit(0)
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required")
    if sys.argv[1:] == ["--self-test-sources"]:
        _self_test_sources()
        sys.exit(0)
    sys.exit(main())

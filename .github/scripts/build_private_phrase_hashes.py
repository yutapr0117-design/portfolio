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
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

from verify_dossier_quotations import load_sources, norm

ROOT = Path(__file__).resolve().parents[2]
HASHES = ".github/scripts/private_phrase_hashes.txt"
WIDTH = 8
TEXT = (".md", ".txt", ".json", ".html", ".js", ".yml", ".py")


def phrase_key(words: list[str]) -> str:
    return hashlib.blake2b(" ".join(words).encode("utf-8"), digest_size=6).hexdigest()


def keys_of(text: str) -> set[str]:
    words = norm(text).split()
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
    """tree のうち見る file。公開リストの逐語の保存は見ない (私信の stub は見る)。"""
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, text=True, capture_output=True).stdout.split("\0")
    return [f for f in tracked if f.endswith(TEXT) and f != HASHES
            and (not f.startswith("LICENSES/rounds/") or "offlist" in f)]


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
    existing = read_hashes(ROOT)
    sources = [Path(p).read_text(encoding="utf-8", errors="replace") for p in sys.argv[1:]]
    new = set().union(*(keys_of(t) for t in sources))
    public = keys_of(load_sources(str(ROOT)))
    for f in scanned_files(ROOT):
        public |= keys_of((ROOT / f).read_text(encoding="utf-8", errors="replace"))
    merged = sorted(existing | (new - public))
    head = [ln for ln in (ROOT / HASHES).read_text(encoding="utf-8").splitlines() if ln.lstrip().startswith("#")]
    rows = [" ".join(merged[i:i + 8]) for i in range(0, len(merged), 8)]
    (ROOT / HASHES).write_text("\n".join(head + rows) + "\n", encoding="utf-8")
    print(f"連なり {len(new)} 件のうち公開か tree に在る {len(new & public)} 件を除き、一覧は {len(merged)} 件になった")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'build_private_phrase_hashes.py (docstring なし)')
        _sys_help.exit(0)
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required")
    sys.exit(main())

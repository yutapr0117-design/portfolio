"""確定の日に、作業中の版の「もう 1 つの差の一覧」(CHANGES-ACD-<版>-FROM-<基準>.txt) を CHANGELIST の付録へ逐語で写し、file を pointer にする
(2026-12-04・議題 80 の条件・本文 → 機械層)。

**なぜ在るか**: 議題 80 (丙) で、1.0 からの差は CHANGES-ACD-1.6.txt (1.4 からの差) と別の file に置くと決めた。確定の道具は
CHANGES-ACD-<版>.txt を付録へ写して pointer にするが、2 つ目の file は知らないので、確定の日に作業中の一覧のまま残り、凍結した版の
記録から落ちる。版を決め打ちせず、CHANGES-ACD-<版>-FROM-*.txt の全部を同じ扱いにする。次版の 2 つ目の一覧は作らない (本文が決める)。
"""
from __future__ import annotations

import re
import textwrap
from pathlib import Path


def extra_lists(licenses: Path, v: str) -> list[Path]:
    return [p for p in sorted(licenses.glob(f"CHANGES-ACD-{v}-FROM-*.txt"))
            if re.fullmatch(rf"CHANGES-ACD-{re.escape(v)}-FROM-\d+\.\d+\.txt", p.name)]


def appendix_extra(changelist_text: str, lists: dict[str, str]) -> str:
    """CHANGELIST の末尾に、2 つ目以降の一覧を file ごとに逐語で足した本文。"""
    out = changelist_text.rstrip("\n")
    for name, text in lists.items():
        out += f"\n\n## 付録: 確定時点の {name}（逐語）\n\n```\n{text.rstrip()}\n```"
    return out + "\n"


def pointer_text(name: str, v: str, date: str) -> str:
    base = re.fullmatch(r"CHANGES-ACD-\d+\.\d+-FROM-(\d+\.\d+)\.txt", name).group(1)
    body = (f"ACD-{v} was frozen on {date}. This list of the differences from ACD-{base} is kept word for word in the appendix of "
            f"LICENSES/ACD-{v}-CHANGELIST.md.")
    return (f"ACD-{v} -- DIFFERENCES FROM ACD-{base}. THIS LIST HAS BEEN FROZEN WITH ACD-{v}.\n\n"
            + textwrap.fill(body, width=78, initial_indent="  ", subsequent_indent="  ") + "\n")


def pointer_mirror(name: str, v: str, date: str) -> str:
    """凍結した後の mirror (docs/files/LICENSES/<name>.md)。作業中の一覧の説明を pointer の説明に替える。"""
    return (f"---\nfile: LICENSES/{name}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {date}\n"
            f"canonical-ref: LICENSES/ACD-{v}-CHANGELIST.md\n---\n\n# LICENSES/{name}\n\n"
            f"## What\n\nACD-{v} の確定 ({date}) で、この差の一覧が CHANGELIST の付録へ逐語で保存されたことを知らせる pointer。\n\n"
            "## Why\n\n2 つ目の差の一覧 (議題 80) への参照を失わず、保存した一覧と次版の一覧を区別する。\n\n"
            f"## How\n\n確定時の逐語の一覧は `ACD-{v}-CHANGELIST.md` の付録を読む。\n\n"
            "## Constraints\n\nこの pointer に作業中の項を足さない。\n\n"
            "## Change impact\n\n次版の 2 つ目の一覧を作るかは本文が決める (道具は作らない)。\n\n"
            "## Audience-specific notes\n\n- **監査人**: 付録の逐語を原本として読む。\n")


def selftest_errors() -> list[str]:
    import tempfile
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-extra-lists-") as td:
        lic = Path(td)
        (lic / "CHANGES-ACD-9.6.txt").write_text("main list\n", encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-FROM-9.0.txt").write_text("ACD-9.6 -- DIFFERENCES FROM ACD-9.0 (DRAFT).\n\n   1. Old.\n", encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-FROM-notes.txt").write_text("not a list\n", encoding="utf-8")
        found = [p.name for p in extra_lists(lic, "9.6")]
        if found != ["CHANGES-ACD-9.6-FROM-9.0.txt"]:
            errors.append(f"拾う file: {found}")
        new = appendix_extra("# CHANGELIST\n\nbody\n", {p.name: p.read_text(encoding="utf-8") for p in extra_lists(lic, "9.6")})
        if "## 付録: 確定時点の CHANGES-ACD-9.6-FROM-9.0.txt（逐語）" not in new or "   1. Old." not in new or not new.startswith("# CHANGELIST"):
            errors.append("付録に逐語で写さない")
        ptr = pointer_text("CHANGES-ACD-9.6-FROM-9.0.txt", "9.6", "2026-12-31")
        if not ptr.startswith("ACD-9.6 -- DIFFERENCES FROM ACD-9.0. THIS LIST HAS BEEN FROZEN WITH ACD-9.6.") or "ACD-9.6-CHANGELIST.md" not in ptr:
            errors.append(f"pointer の形: {ptr[:80]}")
        mir = pointer_mirror("CHANGES-ACD-9.6-FROM-9.0.txt", "9.6", "2026-12-31")
        if "canonical-ref: LICENSES/ACD-9.6-CHANGELIST.md" not in mir or "## Audience-specific notes" not in mir:
            errors.append("mirror の形")
    return errors


def run_selftest() -> int:
    import sys
    errs = selftest_errors()
    for e in errs:
        print(e, file=sys.stderr)
    print(f"extra-lists self-test: {4 - len(errs)} passed / 4")
    return 1 if errs else 0

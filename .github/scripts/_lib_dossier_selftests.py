#!/usr/bin/env python3
"""_lib_dossier_selftests.py — _lib_dossier.py の自己検査（草案の引用・CHANGELIST の後段・register の日付つき追記・register の可視性）の合成対照を置く module。

_lib_dossier.py から分けた（2026-12-02・ec91d6・Check 365 の 1,000 行）。関数の中身は変えていない。_lib_dossier.py は同じ名の薄い包み紙で
この module へ委譲するので、`from _lib_dossier import …` / `_lib_dossier.…(…)` の利用側はそのまま動く。
"""
from __future__ import annotations

import sys
from pathlib import Path

_main = sys.modules.get("__main__")
if getattr(_main, "__file__", None) and str(_main.__file__).endswith("_lib_dossier.py"):
    _host = _main
else:
    import _lib_dossier as _host
dossier_draft_quote_misses = _host.dossier_draft_quote_misses
errata_draft_quote_misses = _host.errata_draft_quote_misses
register_dated_addition_misses = _host.register_dated_addition_misses
register_other_side_misses = _host.register_other_side_misses


def draft_quote_selftest() -> tuple[int, list[str]]:
    """468w/468a の実際の読取りへ合成資料を渡し、読めなかった引用を成功にしないことを測る。"""
    from tempfile import TemporaryDirectory

    rule = "-" * 80
    cases = [
        ("complete quote", "every person may copy", "every person may copy", True),
        ("folded source", "every person may copy", "every person\nmay copy", True),
        ("short negation missing", "every person may copy ... not", "every person may copy", False),
        ("short negation retained", "every person may copy ... not", "every person may copy but not modify", True),
        ("reversed fragments", "first second third ... fourth fifth sixth", "fourth fifth sixth first second third", False),
        ("ordered fragments", "first second third ... fourth fifth sixth", "first second third then fourth fifth sixth", True),
        ("same occurrence reused", "first second third ... first second third", "first second third", False),
        ("two occurrences", "first second third ... first second third", "first second third then first second third", True),
        ("word substring", "permitted acts are allowed", "unpermitted acts are allowed", False),
        ("punctuation boundaries", "permitted acts are allowed", "Also, permitted acts are allowed.", True),
        ("short quote missing", "not permitted", "other words", False),
        ("short quote present", "not permitted", "not permitted", True),
        ("whole short negation missing", "may not", "other words", False),
        ("whole short negation present", "may not", "You may not copy", True),
        ("ellipsis only", "............", "other words", False),
        ("header only", "every person may copy", "every person may copy\n" + rule + "\nother words\nEND OF TERMS", False),
        ("appendix only", "every person may copy", "other words\nEND OF TERMS\nevery person may copy", False),
        ("end marker words inside clause", "the label END OF TERMS is quoted", "The provision says the label END OF TERMS is quoted here", True),
        ("empty source", "every person may copy", "", False),
    ]
    failed, count = [], 0
    with TemporaryDirectory(prefix="acd-draft-quotes-") as directory:
        licenses = Path(directory)
        working = licenses / "ACD-1.5-DRAFT.txt"
        for version in ("1.4", "1.5"):
            source_path = licenses / (f"ACD-{version}-DRAFT.txt" if version == "1.5" else f"ACD-{version}.txt")
            for label, quote, source, expected in cases:
                working.write_text("unrelated working draft", encoding="utf-8")
                source_path.write_text(source, encoding="utf-8")
                (licenses / "ACD-1.0.errata.md").write_text(f'| E1 | {version} draft *"{quote}"* |\n', encoding="utf-8")
                (licenses / "fixture.md").write_text(f'{version} draft *"{quote}"*\n', encoding="utf-8")
                results = (("468w", errata_draft_quote_misses(licenses, working)),
                           ("468a", dossier_draft_quote_misses(licenses, "1.5", working.read_text(encoding="utf-8"))))
                for check, (n, misses) in results:
                    count += 1
                    if n != 1 or bool(misses) == expected:
                        failed.append(f"{check} {version} {label}: measured={n}, misses={misses}")
        # 存在しない凍結原文を対象数から消さない。通常の草案本文が在っても、別版の代わりにはならない。
        (licenses / "ACD-1.4.txt").unlink()
        (licenses / "ACD-1.0.errata.md").write_text('| E1 | 1.4 draft *"every person may copy"* |\n', encoding="utf-8")
        (licenses / "fixture.md").write_text('1.4 draft *"every person may copy"*\n', encoding="utf-8")
        for check, (n, misses) in (("468w", errata_draft_quote_misses(licenses, working)),
                                  ("468a", dossier_draft_quote_misses(licenses, "1.5", "every person may copy"))):
            count += 1
            if n != 1 or len(misses) != 1 or "原文が無い" not in misses[0]:
                failed.append(f"{check} absent source: measured={n}, misses={misses}")
        # 採用日を明記した過去の文は、従来どおりこの現在形の照合の外に保つ。
        (licenses / "ACD-1.0.errata.md").write_text('| E1 | 1.4 draft as adopted on 2024-01-03 *"every person may copy"* |\n', encoding="utf-8")
        (licenses / "fixture.md").write_text('1.4 draft as adopted on 2024-01-03 *"every person may copy"*\n', encoding="utf-8")
        for check, (n, misses), expected_count in (("468w", errata_draft_quote_misses(licenses, working), 0),
                                                  ("468a", dossier_draft_quote_misses(licenses, "1.5", "other words"), 1)):
            count += 1
            if n != expected_count or misses:
                failed.append(f"{check} historical control: measured={n}, misses={misses}")
    return count, failed


def changelist_after_selftest() -> tuple[int, list[str]]:
    """468x の実入口を合成の After/Before/削除行で対照し、原文と記録は書き換えない。"""
    import re
    from types import SimpleNamespace
    from unittest.mock import patch
    import checks_license_draft as draft

    root = Path(__file__).resolve().parents[2]
    licenses = root / "LICENSES"
    active = [p for p in licenses.glob("ACD-*-DRAFT.txt")
              if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(active) != 1:
        return 1, ["468x: 合成対照の基になる作業草案が一意でない"]
    working = active[0]
    version = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", working.name).group(1)
    changelist = licenses / f"ACD-{version}-CHANGELIST.md"
    read_text = Path.read_text
    before = read_text(changelist)
    lines = before.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("|") and "何を変えるか" in line)
    end = next(i for i in range(start + 2, len(lines)) if not lines[i].startswith("|"))
    first = "Synthetic grant permits every recipient to copy"
    second = "Synthetic second fragment follows the first"
    clauses = f"\n99. SYNTHETIC FIXTURE\n\n  99.1 {first}. {second}.\n\n  99.2 Unrelated synthetic material remains unchanged.\n\n"
    raw = read_text(working)
    source, replacements = re.subn(r"(?m)^END OF TERMS[ \t]*$", lambda match: clauses + match.group(0), raw, count=1)
    if replacements != 1:
        return 1, ["468x: 合成本文を置く END OF TERMS が無い"]

    # 後続 Before の免除で、別の否定句の欠落まで埋まらないように語を分ける。
    rows = [
        ("QGOOD", "99.1", f'*"{first} ... {second}"* を足す', False),
        ("QSHORTGOOD", "99.1", '*"copy"* を足す', False),
        ("QSHORT", "99.1", '*"must not"* を足す', True),
        ("QNEGATION", "99.1", f'*"{first} ... shall not"* を足す', True),
        ("QREVERSE", "99.1", f'*"{second} ... {first}"* を足す', True),
        ("QEMPTY", "99.1", '*"..."* を足す', True),
        ("QHISTORY", "99.1", '*"unless Z9"* を足す', False),
        ("QREPLACEMENT", "99.1", f'*"unless Z9"* を *"{first}"* へ', False),
        ("QMARKER", "99.1", '*"a missing synthetic revision"* を足す（後の行で再改）', False),
        ("QDELETE-SHORT", "99.1", '*"copy"* を外す', False),
        ("QDELETE-OTHER", "99.2", f'*"{first}"* を外す', False),
        ("QDELETE-LONG", "99.1", f'*"{first}"* を外す', True),
    ]
    entries = [f"| §{number} {label} | {change} | 合成対照 | +0 | 合成対照 |" for label, number, change, _ in rows]
    record = "\n".join(lines[:end] + entries + lines[end:]) + "\n"
    failed, count = [], 0

    def inspect():
        checks = []
        # ADVISORY の照らし (blocking=False) は正常対照の失敗に数えない (2026-12-10・機械層): main で ADVISORY が鳴るだけで
        #   (468ag の逐条の追い付き・468af の例外の輪) 489 (BLOCKING) が赤になり、468 系の ADVISORY の mutation も 489 を巻き込んだ
        ctx = SimpleNamespace(ROOT=root, check=lambda ok, good, bad, blocking=True, **kw: checks.append((ok or not blocking, good, bad)))
        draft.run(ctx)
        return [bad for ok, _, bad in checks if not ok]

    # 正常な実資料は同じ入口で通る。次の合成では追加した条数等の他面の失敗と 468x を区別する。
    failures = inspect()
    count += 1
    if failures:
        failed.append("468x: 現資料の正常対照が失敗した")

    def inject(path, *args, **kwargs):
        if path == working:
            return source
        if path == changelist:
            return record
        return read_text(path, *args, **kwargs)

    with patch.object(Path, "read_text", inject):
        failures = inspect()
    face = " ".join(match.group(0) for failure in failures
                    for match in re.finditer(r"468x:.*?(?=。|\Z)", failure))
    for label, _, _, rejected in rows:
        count += 1
        if (label in face) != rejected:
            failed.append(f"468x {label}: expected_rejection={rejected}")
    return count, failed


def register_dated_addition_selftest(checker=None) -> tuple[list[str], int]:
    """英語索引の同じ B・同じ節番号を一時文書で照合し、実資料の追記は変更しない。"""
    from tempfile import TemporaryDirectory

    checker = checker or register_dated_addition_misses
    cases = [
        ("exact", "1.459", "§1.459", True),
        ("space", "1.459", "§ 1.459", True),
        ("tab", "1.459", "§\t1.459", True),
        ("sentence period", "1.459", "See §1.459.", True),
        ("punctuation", "1.459", "(§1.459); another note", True),
        ("letter suffix", "1.459a", "§1.459a", True),
        ("another exact citation", "1.459", "§1.4590 and §1.459", True),
        ("longer number", "1.459", "§1.4590", False),
        ("different letter section", "1.459", "§1.459a", False),
        ("missing letter section", "1.459a", "§1.459", False),
        ("longer letter suffix", "1.459a", "§1.459ab", False),
        ("numeric suffix", "1.459a", "§1.459a2", False),
        ("nested number", "1.459", "§1.459.1", False),
        ("filename", "1.459", "notes-1.459.txt", False),
        ("marked filename", "1.459", "§1.459.txt", False),
        ("bare number", "1.459", "version 1.459", False),
        ("same date only", "1.459", "added 2026-11-23", False),
        ("different citation", "1.459", "§1.458", False),
    ]
    errors = []
    with TemporaryDirectory(prefix="acd-register-dated-") as directory:
        lic = Path(directory)
        book = lic / "ACD-OSI-BOTTLENECKS.md"
        for name, sec, english, present in cases:
            book.write_text(f"| **B1** | **2026-11-23（§{sec}）** Japanese addition |\n"
                            f"| B1 | {english} |\n", encoding="utf-8")
            expected = (1, [] if present else [f"B1 2026-11-23 §{sec}"])
            got = checker(lic)
            if got != expected:
                errors.append(f"dated addition {name}: {got!r} != {expected!r}")
        contexts = [
            ("other B", "| B2 | §1.459 |\n", ["B1 2026-11-23 §1.459"]),
            ("missing English row", "", ["B1 2026-11-23 §1.459"]),
            ("two additions on same day", "| B1 | §1.459 |\n", ["B1 2026-11-23 §1.460"]),
        ]
        for name, english, missing in contexts:
            second = " **2026-11-23（§1.460）** Second addition" if name.startswith("two") else ""
            book.write_text("| **B1** | **2026-11-23（§1.459）** First addition" + second + " |\n" + english,
                            encoding="utf-8")
            expected = (2 if second else 1, missing)
            got = checker(lic)
            if got != expected:
                errors.append(f"dated addition {name}: {got!r} != {expected!r}")
    return errors, len(cases) + len(contexts)


def register_visibility_selftest() -> tuple[list[str], int]:
    """同じ 503 の二つの実 consumer を一時資料で検証する。正式な索引は変更しない。"""
    from tempfile import TemporaryDirectory

    ja = "| **B1** | **逆側** Fontana 2024. **2026-11-23（§1.459）** Added |\n"
    phrase = "Other side: Fontana 2024 described a different situation."
    en = f"| B1 | {phrase} See §1.459 |\n"
    normal = ja + en
    # expected: (逆側の対象数, 逆側の誤り, 日付つき追記数, 日付つき追記の誤り)
    ok = (1, False, 1, False)
    cases = [("visible", normal, ok),
             ("hidden phrase", normal.replace(phrase, "<!-- " + phrase + " -->"), (1, True, 1, False)),
             ("hidden label", normal.replace("Other side:", "<!-- Other side: -->"), (1, True, 1, False)),
             ("hidden anchor", ja + en.replace(phrase, "Other side: The opposing view remains relevant here. <!-- Fontana 2024 -->"),
              (1, True, 1, False)),
             ("hidden padding", ja + en.replace(phrase, "Other side: Fontana <!-- only padded words are in here -->"),
              (1, True, 1, False)),
             ("hidden reference", ja + en.replace("§1.459", "<!-- §1.459 -->"), (1, False, 1, True)),
             ("hidden Japanese side", ja.replace("逆側", "<!-- 逆側 -->") + en, (0, False, 1, False)),
             ("hidden Japanese addition", ja.replace("**2026-11-23（§1.459）**", "<!-- **2026-11-23（§1.459）** -->") + en,
              (1, False, 0, False)),
             ("commented English row", ja + "<!--\n" + en + "-->\n", (1, True, 1, True)),
             ("commented Japanese row", "<!--\n" + ja + "-->\n" + en, (0, False, 0, False)),
             ("commented stale row", normal + "<!--\n" + en.replace(phrase, "Other side: none") + "-->\n", ok),
             ("commented replacement", ja + en.replace(phrase, "Missing") + "<!--\n" + en + "-->\n", (1, True, 1, False)),
             ("unclosed comment", ja + "<!--\n" + en, (1, True, 1, True)),
             ("separate visible words", normal.replace("Fontana 2024", "Fontana<!-- memo --> 2024"), ok),
             ("one line comment", normal.replace("See", "<!-- draft note --> See"), ok),
             ("literal comment in code span", normal.replace("See", "`<!-- example -->` See"), ok),
             ("unclosed literal comment in code span", normal.replace("See", "`<!--` See"), ok),
             ("two backtick span", normal.replace("See", "``<!-- ` example -->`` See"), ok),
             ("escaped comment delimiter", normal.replace("See", r"\<!-- example --> See"), ok),
             ("comment contains fence", normal + "<!--\n```\n" + en.replace(phrase, "Missing") + "-->\n", ok)]
    for opening, closing in (("```md", "```"), ("~~~md", "~~~~"), ("  ````", "   `````")):
        cases.append(("fenced stale row " + opening, normal + opening + "\n" + en.replace(phrase, "Missing") + closing + "\n", ok))
        cases.append(("fenced replacement " + opening, ja + en.replace(phrase, "Missing") + opening + "\n" + en + closing + "\n",
                      (1, True, 1, False)))
    cases += [("short fence does not close", normal + "````\n```\n" + en.replace(phrase, "Missing") + "````\n", ok),
              ("fence contains comment", "```html\n<!--\n```\n" + normal, ok),
              ("comment does not join label", normal.replace("Other side:", "Other<!-- memo -->side:"), (1, True, 1, False)),
              ("visible after multiline comment", "<!--\ntext\n-->\n" + normal, ok)]
    failures = []
    with TemporaryDirectory(prefix="acd-register-display-") as directory:
        lic = Path(directory)
        for name, text, expected in cases:
            (lic / "ACD-OSI-BOTTLENECKS.md").write_text(text, encoding="utf-8")
            targets, other = register_other_side_misses(lic)
            additions, dated = register_dated_addition_misses(lic)
            result = len(targets), bool(other), additions, bool(dated)
            if result != expected:
                failures.append(f"503 visible register {name}: {result} != {expected}")
    return failures, len(cases)

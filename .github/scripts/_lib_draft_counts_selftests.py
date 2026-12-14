"""_lib_draft_counts の書き手と読み手の self-test (2026-12-07 に本体から分けた —— 本体が 858 行で Check 52 の advisory 850 を越えた)。

Check 489 が `apply_sites_selftest_errors` と `length_claim_scope_selftest` を回す。
"""
from __future__ import annotations

import re
from pathlib import Path

from _lib_draft_counts import apply_sites, draft_length_claims, length_sites  # noqa: F401


def apply_sites_selftest_errors() -> list[str]:
    """合成の2文書で、後続対象の検証失敗が前の文書を更新しないことを確かめる。"""
    import tempfile

    errors = []
    for case in ("valid", "stale", "missing", "line"):
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / "first.md", Path(directory) / "second.md"
            first.write_text("Count: 9\n", encoding="utf-8")
            if case != "missing":
                second.write_text("Count: 8\n", encoding="utf-8")
            sites = [{"path": first, "line": 1, "start": 7, "end": 8, "old": "9", "new": "10"},
                     {"path": second, "line": 9 if case == "line" else 1, "start": 7, "end": 8,
                      "old": "7" if case == "stale" else "8", "new": "11"}]
            try:
                count = apply_sites(sites)
                if case != "valid" or count != 2 or first.read_text(encoding="utf-8") != "Count: 10\n" or second.read_text(encoding="utf-8") != "Count: 11\n":
                    errors.append(f"count update validation: {case}")
            except (AssertionError, OSError, IndexError):
                if case == "valid" or first.read_text(encoding="utf-8") != "Count: 9\n":
                    errors.append(f"count update wrote before validation: {case}")
                if second.exists() and second.read_text(encoding="utf-8") != "Count: 8\n":
                    errors.append(f"count update changed the invalid target: {case}")
    return errors


def length_claim_scope_selftest() -> tuple[list[str], int]:
    """合成の 3 本文と実 reader / writer で、同じ行の各版に数が帰属することを確認する。"""
    from tempfile import TemporaryDirectory

    a = "確定した ACD-1.0 は題名から 10 語"
    b = "確定した ACD-1.4 は題名から 14 語"
    d = "1.5 草案は題名から 12 語"
    cases = [
        ("single", a, a, 1),
        ("ordered", a + "、" + b, a + "、" + b, 2),
        ("reversed", b + "、" + a, b + "、" + a, 2),
        ("wrong later", a + "、" + b.replace("14", "10"), a + "、" + b, 2),
        ("wrong earlier", a.replace("10 語", "14 語") + "、" + b, a + "、" + b, 2),
        ("wrong reversed earlier", b.replace("14", "10") + "、" + a, b + "、" + a, 2),
        ("wrong reversed later", b + "、" + a.replace("10 語", "14 語"), b + "、" + a, 2),
        ("three claims", a + "、" + b + "、" + a, a + "、" + b + "、" + a, 3),
        ("repeated version", a + "、" + a.replace("10 語", "99 語"), a + "、" + a, 2),
        ("draft first", d + "、" + b, d + "、" + b, 2),
        ("draft last", b + "、" + d, b + "、" + d, 2),
        ("wrong frozen before draft", b.replace("14", "99") + "、" + d, b + "、" + d, 2),
        ("wrong draft after frozen", b + "、" + d.replace("12", "99"), b + "、" + d, 2),
        # 確定した版の草案の名乗りが残る行 (確定の直後・issue 8890): 手前の「確定した ACD-1.4 は」がその数を読まない
        ("old draft name after frozen", b + "、1.4 草案は題名から 99 語", b + "、1.4 草案は題名から 99 語", 1),
        ("English", "ACD-1.0 has 10 words; ACD-1.4 has 14 words", "ACD-1.0 has 10 words; ACD-1.4 has 14 words", 2),
        ("English reversed wrong", "ACD-1.4 has 99 words; ACD-1.0 has 10 words", "ACD-1.4 has 14 words; ACD-1.0 has 10 words", 2),
        ("mixed language", a + "; ACD-1.4 has 99 words", a + "; ACD-1.4 has 14 words", 2),
        ("dated history", a + " **2026-11-01** 当時は題名から 99 語", a + " **2026-11-01** 当時は題名から 99 語", 1),
        ("current after date", b + " **2026-11-01** 記録。条文では 5 語長いまま", b + " **2026-11-01** 記録。条文では 5 語長いまま", 2),
        ("two current tails", b + "で条文では 5 語長いまま、" + a + "で条文では 1 語長いまま", b + "で条文では 5 語長いまま、" + a + "で条文では 1 語長いまま", 4),
        ("leading current modifier", "条文では 5 語長いままの" + b, "条文では 5 語長いままの" + b, 2),
        # 英語の条文の数え (2026-12-14・issue 8890 の Duet の形): 語数・差・括弧の中の GPL-3.0 の数の 3 つ
        ("English terms", "The 1.5 draft's terms, from Section 1 up to END OF TERMS, have 6 words, 3 more than GPL-3.0's counted the same way (3)", "The 1.5 draft's terms, from Section 1 up to END OF TERMS, have 6 words, 3 more than GPL-3.0's counted the same way (3)", 3),
        ("English terms wrong", "The 1.5 draft's terms, from Section 1 up to END OF TERMS, have 9 words, 1 more than GPL-3.0's counted the same way (7)", "The 1.5 draft's terms, from Section 1 up to END OF TERMS, have 6 words, 3 more than GPL-3.0's counted the same way (3)", 3),
    ]
    errors = []
    with TemporaryDirectory(prefix="acd-length-claims-") as directory:
        lic = Path(directory) / "LICENSES"
        lic.mkdir()
        # 題名から 10 / 14 / 12 語、条文は 4 / 8 / 6 語。GPL の条文 3 語との差も独立に固定する。
        for name, clause in (("ACD-1.0.txt", "Copy."), ("ACD-1.4.txt", "Copy and modify this work."),
                             ("ACD-1.5-DRAFT.txt", "Read this draft.")):
            ver = name.split("-")[1].removesuffix(".txt")
            (lic / name).write_text(f"Title\nVersion {ver}\n1. DEFINITIONS\n  1.1 {clause}\nEND OF TERMS\n", encoding="utf-8")
        (lic / "ACD-1.0.reviewer-positions.md").write_text("| GPL-3.0 | **20** | **3** |\n", encoding="utf-8")
        path = lic / "fixture.md"
        skip = lambda name: name != path.name
        for name, before, after, expected_count in cases:
            path.write_text(before + "\n", encoding="utf-8")
            sites, bad = length_sites(lic, skip)
            count, claims_bad = draft_length_claims(lic, skip)
            if bad or len(sites) != expected_count or count != expected_count or bool(claims_bad) != (before != after):
                errors.append(f"{name}: reader count={count}/{expected_count}, errors={bad or claims_bad}")
            apply_sites(sites)
            if path.read_text(encoding="utf-8") != after + "\n":
                errors.append(f"{name}: writer changed another version or missed a claim")
            if draft_length_claims(lic, skip)[1]:
                errors.append(f"{name}: repaired claims still fail")
    return errors, len(cases)

#!/usr/bin/env python3
"""suggest_reflection.py — §1.N の節が、どこへ反映されているかの候補を出す (REFLECTION-BACKFILL の行を書くための道具)。

**なぜ在るか (2026-11-15・9b)**: オーナーの前提「全て読んで反映してこそ出せる」で、§1.242 より前の 78 節に反映先を
書く (30 の表 `LICENSES/REFLECTION-BACKFILL.md`)。30 の調べ方 —— 節の番号を review-readings 以外の LICENSES/*.md から
grep し、当たった行が against の行ならその番号、B の節や行ならその B、SUBMISSION-MATERIALS・REVIEWERS なら「入口」——
を 5 人が手で回すと同じ grep を 78 回書くので、道具にした。**出すのは候補であって反映の判断ではない** —— 当たった行が
その節の論点を運んでいるかは読む人が決める。当たらない節は「なし（理由）」か、いまから反映するかを決める。

使い方:
    python3 .github/scripts/suggest_reflection.py 1.223 1.241      # 範囲 (両端を含む)
    python3 .github/scripts/suggest_reflection.py 1.223 1.241 --rows   # 表の行の下書き (候補の無い節は「未定」。Check 501b が照らす)
    python3 .github/scripts/suggest_reflection.py --self-test    # 一時 LICENSES で帰属と番号の境界を対照
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from _lib_dossier import _mask_reflection_fences, b_scopes, reflection_line_bs

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
ENTRY = ("SUBMISSION-MATERIALS.md", "REVIEWERS.md", "REVIEWERS-RECORD.md", "QUESTION-INDEX.md", "READY-TO-SUBMIT.md", "REVISION-PROTOCOL.md", "OSI-APPROVAL-PLAN.md")


def section_b(lines: list[str], i: int) -> tuple[str, ...]:
    """行 i の見出しの祖先にある B を返す。照合器と同じ範囲を使う。"""
    return b_scopes(lines[:i + 1])[-1]


def kinds(fname: str, line: str, b: tuple[str, ...] = ()) -> list[str]:
    """反映先の種類を版に依らず分類する。一般の資料を条文側へ広げない。

    >>> kinds('ACD-1.5-CLARITY-TRIAL.md', '§1.481')
    ['1c']
    >>> kinds('ACD-1.4-CHANGELIST.md', '§1.481')
    ['1c']
    >>> kinds('ACD-1.5-CLAUSE-REFERENCE-DRAFT.md', '§1.481')
    ['1c']
    >>> kinds('ACD-1.5-EFFECT-DIFF.md', '§1.481')
    []
    """
    out = []
    m = re.match(r"^\| (\d+) \|", line)
    if fname.startswith("ACD-1.0.against") and m:
        out.append(f"against #{m.group(1)}")
    m = re.match(r"^\| (E\d+) \|", line)
    if fname.startswith("ACD-1.0.errata") and m:  # 分冊 (ERRATA_FILES) も errata
        out.append(f"errata {m.group(1)}")
    if fname.startswith("ACD-OSI-BOTTLENECKS"):
        out += list(b) or sorted(set(re.findall(r"\bB\d+\b", line))) or ["B?"]
    if fname in ENTRY or fname.startswith("SUBMISSION-MATERIALS"):  # 分冊も入口 (2026-11-29)
        out.append("入口")
    if re.match(r"ACD-\d+\.\d+-", fname) and ("TRIAL" in fname or "CHANGELIST" in fname or "DRAFT" in fname):
        out.append("1c")
    return out


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        return self_test()
    if not argv or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    lo, hi = (int(x.split(".")[1]) for x in argv[:2])
    rows = "--rows" in argv
    files = [p for p in sorted(L.glob("*.md")) if "review-readings" not in p.name and p.name != "REFLECTION-BACKFILL.md"
             and not p.name.startswith(("READ-THREADS", "AS-OF"))]
    texts = {p.name: p.read_text(encoding="utf-8").split("\n") for p in files}
    visible = {f: _mask_reflection_fences("\n".join(lines)).split("\n") for f, lines in texts.items()}
    for n in range(lo, hi + 1):
        rx = re.compile(rf"§1\.{n}(?![\d])")
        hits = [(f, i + 1, ln) for f, lines in texts.items() for i, ln in enumerate(lines) if rx.search(ln)]
        tagged = [(f, i, ln, [k for k in kinds(f, visible[f][i - 1], reflection_line_bs(visible[f], i - 1)) if k != "B?"])
                  for f, i, ln in hits if rx.search(visible[f][i - 1])]
        classified = [(f, i, ln, ks) for f, i, ln, ks in tagged if ks]
        cand = sorted({k for _, _, _, ks in classified for k in ks})
        if rows:
            where = "・".join(sorted({f"{f}:{i}" for f, i, _, _ in classified})[:4])
            # 「入口」と「1c」は行き先の文書を backtick で添える (Check 501b は、grep と言う行の行き先を、反映のセルの
            #   against の行・E の行・B の文書・backtick の file に探す。添えないと照合に落ちる・2026-11-15)。見出しの無い「B?」は出さない
            cell = []
            for k in cand:
                fs = sorted({f for f, _, _, ks in classified if k in ks})
                cell.append(f"{k}（{'・'.join(f'`{f}`' for f in fs[:3])}）" if k in ("入口", "1c") else k)
            how = (f"候補先の行がこの節の番号を引いていることを grep で確かめた（{where}）。反映の内容は未確認"
                   if cell else "候補の分類なし（番号の当たりは通常出力で確認する）" if hits else "当たり無し")
            print(f"| 1.{n} | {' / '.join(cell) if cell else '未定'} | {how} |")
            continue
        print(f"1.{n}: 候補 {', '.join(cand) or '(無し)'} · 当たり {len(hits)} 行（候補に分類 {len(classified)} 行）")
        for f, i, ln in hits[:6]:
            print(f"    {f}:{i}  {' '.join(ln.split())[:110]}")
    return 0


def self_test() -> int:
    """実在の backfill・固定資料を変更せず、誤った所属と出典が下書きへ入る境界を対照する。"""
    import contextlib
    import io
    import tempfile

    global L
    original = L
    checks = []
    try:
        with tempfile.TemporaryDirectory() as td:
            L = Path(td)
            fixtures = {
                "ACD-OSI-BOTTLENECKS.md": "\n".join([
                    "# Registry", "## B10 — parent", "§1.24 exact", "§1.240 separate",
                    "### Detail", "#### B15 — nested", "§1.26 nested",
                    "### Next detail", "§1.27 parent again",
                    "### Comparison with B7", "§1.28 parent still; compare B7",
                    "## Appendix", "§1.25 outside", "| B4 | §1.35 explicit row |",
                    "# Separate", "§1.29 outside again", "##### B9 — deep", "§1.33 deep",
                    "## B1 + B2 — shared", "§1.37 both", "### B2 — specific", "§1.38 one",
                    "### Background", "§1.39 shared again",
                    "## B10 — fence fixtures", "```markdown", "### B15 — example", "```", "§1.41 actual citation",
                    "~~~markdown", "§1.42 example citation", "| B99 | §1.43 example row |", "~~~", "§1.43 actual citation",
                    "§1.44 actual discussion mentions B3", "# Index", "B1 B2 B3 B4 all refer to §1.45",
                ]),
                "ACD-1.4-THIRD-CLARITY-TRIAL.md": "§1.31 frozen trial\n",
                "ACD-1.5-CLARITY-TRIAL.md": "§1.31 draft trial\n",
                "ACD-1.5-EFFECT-DIFF.md": "§1.31 effect diff\n",
                "ACD-1.0.against.md": "| 7 | §1.32 | candidate |\n",
                "ACD-1.0.errata.md": "| E8 | §1.32 | candidate |\n",
            }
            for name, text in fixtures.items():
                (L / name).write_text(text, encoding="utf-8")

            def output(n: int, rows: bool = True) -> str:
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    main([f"1.{n}", f"1.{n}"] + (["--rows"] if rows else []))
                return buf.getvalue()

            row = output(24)
            checks += [("exact number", "| B10 |" in row),
                       ("near number excluded", "ACD-OSI-BOTTLENECKS.md:4" not in row)]
            checks += [("same-level section ends B", "| 未定 |" in output(25)),
                       ("nested B retained", "| B15 |" in output(26)),
                       ("sibling returns to parent", "| B10 |" in output(27)),
                       ("heading mention is not owner", "| B10 |" in output(28)),
                       ("level-one section ends B", "| 未定 |" in output(29)),
                       ("deep heading", "| B9 |" in output(33)),
                       ("explicit B row", "| B4 |" in output(35)),
                       ("shared B heading", "| B1 / B2 |" in output(37)),
                       ("specific child of shared heading", "| B2 |" in output(38)),
                       ("sibling returns to shared heading", "| B1 / B2 |" in output(39))]
            row = output(31)
            # 1c の候補は版に依らない (kinds の doctest・1.5 は作業中の草案): 両版の試作を残し、試作でない版の文書は数えない
            checks += [("versioned candidate retained", "`ACD-1.4-THIRD-CLARITY-TRIAL.md`" in row and "`ACD-1.5-CLARITY-TRIAL.md`" in row),
                       ("unclassified version is not evidence", "ACD-1.5-EFFECT-DIFF.md" not in row),
                       ("unclassified hit remains visible", "ACD-1.5-CLARITY-TRIAL.md" in output(31, False)),
                       ("against and errata retained", "against #7 / errata E8" in output(32)),
                       ("no hit remains pending", "| 未定 |" in output(36) and "当たり無し" in output(36))]
            row42, row43 = output(42), output(43)
            checks += [("fenced heading is not parent", "| B10 |" in output(41)),
                       ("fenced citation is not candidate", "| 未定 |" in row42 and "ACD-OSI-BOTTLENECKS.md" not in row42),
                       ("fenced raw hit stays visible", "ACD-OSI-BOTTLENECKS.md:31" in output(42, False)),
                       ("fenced B row is not candidate", "| B10 |" in row43 and "B99" not in row43),
                       ("fenced source is not evidence", "ACD-OSI-BOTTLENECKS.md:34" in row43 and "ACD-OSI-BOTTLENECKS.md:32" not in row43),
                       ("prose mention does not add to parent", "| B10 |" in output(44)),
                       ("all explicit B references remain", "| B1 / B2 / B3 / B4 |" in output(45))]
    finally:
        L = original
    failed = [name for name, ok in checks if not ok]
    for name in failed:
        print(f"FAIL: {name}", file=sys.stderr)
    print(f"suggest_reflection self-test: {len(checks) - len(failed)}/{len(checks)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

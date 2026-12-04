#!/usr/bin/env python3
"""prepare_effect_reading.py — 門でない比べ読み (束ごとの効果の差の読み・議題 70) に渡す dir を作る (2026-12-04・機械層)。

**なぜ在るか**: 議題 70 (2026-12-04・甲) で、次版の草案は束で回し、束が閉じるたびに「比較元の凍結版と作業中の草案の 2 本だけ」を
文脈の無い読み手 2 体に比べさせる (門ではない)。1.5 の門 (PR 7257) は、一覧が名指すが効果を述べない差 2 件で落ちた —— 回帰
(errata・台帳) では落ちた許し・限定が出ないので、同じ型の読みを門の前に早く当てる。dir を手で作ると、区切り線より上の冒頭を
混ぜる・別の版を置く・門の dir と混ざる、が起きる。

**門とのちがい**: GATE-PIN も GATE-RESULT も読まず書かない。読みは何度でもよい。dir の名に "not-a-gate" を要し、repo の中には
書かない (門の記録と混ざらない)。置く 3 つの file (previous.txt・candidate.txt・listed-changes.txt) の切り方と、指示文 (直近の
ACD-N.M-GATE.md の GATE-PROMPT の A / B) は門と同じ —— 門と同じ読み方で早く当てるため。比較元は作業中の草案の CHANGES の
冒頭 (「ACD-X -- CHANGES FROM ACD-Y (DRAFT).」) が名指す凍結版で、FROZEN.md の pin と一致するものだけを使う。

**しないこと**: 読み手 (agent) を起動しない。結果をどこにも書かない (記録は統合が CHANGELIST の束の行に書く)。

使い方:
  python3 .github/scripts/prepare_effect_reading.py --check                       # 何も書かず、比較元・草案・一覧の組と sha を言う
  python3 .github/scripts/prepare_effect_reading.py --out /tmp/<名に not-a-gate>   # 3 つの file を書き、A / B の指示文を出す
  python3 .github/scripts/prepare_effect_reading.py --self-test                   # 合成の LICENSES で 8 対照 (Check 489 の表)
  python3 .github/scripts/prepare_effect_reading.py --out /tmp/x-not-a-gate --from ACD-1.0 --changes LICENSES/CHANGES-ACD-1.6-FROM-1.0.txt
      # 冒頭は「ACD-1.6 -- DIFFERENCES FROM ACD-1.0 (DRAFT). Not part of the Dedication.」(本文が決めた形)
      # 1.0 との読み (議題 78・乙: 全部の束の後・門の前に 1 回): 比較元を名指しの凍結版にし、一覧は 1.0 からの差の別 file (議題 80・丙)

**議題 71 の後** (2026-12-04): 作業中の草案の CHANGES は出す版 (SUBMISSION-TARGET・いまは 1.4) からの差なので、比較元は 1 つ前の
凍結版 (1.5) でなく出す版になる (議題 77: 1.5 からの差は一覧の 1.5-N の項として読む)。
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_gate_reading import below_rule, prompts, publish_reading_directory  # noqa: E402
from moved_clauses import RULE, ROOT  # noqa: E402

_CHANGES_HEAD = re.compile(r"ACD-(\d+\.\d+) -- CHANGES FROM ACD-(\d+\.\d+) \(DRAFT\)\. Not part of the Dedication\.")


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def reading_files(licenses: Path, from_v: str | None = None, changes_file: Path | None = None) -> tuple[str, str, dict[str, str]]:
    """(比較元の版, 草案の版, 3 つの file) を返す。組が一意に決まらなければ ValueError。

    from_v (例 "1.0") を渡すと、CHANGES の冒頭の FROM でなく名指しの凍結版を比較元にする。そのときは changes_file (その版からの差の
    別 file・議題 80 の丙: CHANGES-ACD-<草案>-FROM-<版>.txt) が要り、その冒頭が「ACD-<草案> -- DIFFERENCES IN EFFECT FROM ACD-<版>」の形で
    なければ止まる。listed-changes.txt はその file の全文 (切り取らない —— 1 回きりの門の経路に切り取りの論理を足さない)。"""
    drafts = [p for p in sorted(licenses.glob("ACD-*-DRAFT.txt"))
              if re.fullmatch(r"ACD-\d+\.\d+-DRAFT\.txt", p.name) and "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        raise ValueError(f"作業中の草案が 1 つに定まらない: {[p.name for p in drafts]}")
    v = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    changes_path = licenses / f"CHANGES-ACD-{v}.txt"
    if not changes_path.is_file():
        raise ValueError(f"{changes_path.name} が無い")
    changes = changes_path.read_text(encoding="utf-8")
    m = _CHANGES_HEAD.fullmatch(changes.split("\n", 1)[0].strip())
    if not m or m.group(1) != v or m.group(2) == v:
        raise ValueError(f"{changes_path.name} の冒頭が「ACD-{v} -- CHANGES FROM ACD-<比較元> (DRAFT). …」の形でない")
    prev = m.group(2)
    if from_v is not None and from_v != prev:
        if changes_file is None or not Path(changes_file).is_file():
            raise ValueError(f"--from ACD-{from_v} は CHANGES の FROM (ACD-{prev}) と違うので --changes で ACD-{from_v} からの差の file を名指す")
        changes = Path(changes_file).read_text(encoding="utf-8")
        head = changes.split("\n", 1)[0]
        # 本文が決めた冒頭は「ACD-1.6 -- DIFFERENCES FROM ACD-1.0 (DRAFT).」(IN EFFECT は無い・2026-12-04) —— どちらの形も受ける
        if not re.match(rf"ACD-{re.escape(v)} -- DIFFERENCES (?:IN EFFECT )?FROM ACD-{re.escape(from_v)}\b", head):
            raise ValueError(f"{Path(changes_file).name} の冒頭が「ACD-{v} -- DIFFERENCES FROM ACD-{from_v} …」の形でない")
        prev = from_v
    prev_path = licenses / f"ACD-{prev}.txt"
    frozen = (licenses / "FROZEN.md").read_text(encoding="utf-8") if (licenses / "FROZEN.md").is_file() else ""
    if not prev_path.is_file():
        raise ValueError(f"比較元 {prev_path.name} が無い")
    pinned = re.findall(rf"^([0-9a-f]{{64}})\s+LICENSES/ACD-{re.escape(prev)}\.txt\s*$", frozen, re.M)
    if len(pinned) != 1 or pinned[0] != hashlib.sha256(prev_path.read_bytes()).hexdigest():
        raise ValueError(f"比較元 {prev_path.name} が FROZEN.md の pin と一致しない (凍結していない版とは比べない)")
    previous, candidate = prev_path.read_text(encoding="utf-8"), drafts[0].read_text(encoding="utf-8")
    for name, text in ((prev_path.name, previous), (drafts[0].name, candidate)):
        if text.count("\n" + RULE + "\n") != 1 or not below_rule(text).strip():
            raise ValueError(f"{name} は区切り線が 1 本で、その下に本文が在ること")
    return prev, v, {"previous.txt": below_rule(previous), "candidate.txt": below_rule(candidate), "listed-changes.txt": changes}


def latest_prompt_gate(licenses: Path) -> Path:
    """GATE-PROMPT を持つ門の文書のうち、版が最も新しいもの。"""
    gates = [p for p in licenses.glob("ACD-*-GATE.md") if "<!-- GATE-PROMPT -->" in p.read_text(encoding="utf-8")]
    key = lambda p: tuple(int(x) for x in re.match(r"ACD-(\d+)\.(\d+)-GATE\.md", p.name).groups())
    if not gates:
        raise ValueError("GATE-PROMPT を持つ ACD-*-GATE.md が無い")
    return max(gates, key=key)


def out_problems(out: Path, root: Path) -> list[str]:
    bad = []
    if "not-a-gate" not in out.name:
        bad.append("--out の dir の名に not-a-gate を入れる (門の読みの dir と混ざらないように)")
    try:
        out.resolve().relative_to(root.resolve())
        bad.append("--out は repo の外に置く (読みの資料を commit しない・門の記録と混ざらない)")
    except ValueError:
        pass
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        bad.append(f"{out} が空の dir ではない")
    return bad


def selftest_errors() -> list[str]:
    errors = []
    prompt = "<!-- GATE-PROMPT -->\n### A\nRead <DIR>.\n### B\nCheck <DIR>.\n<!-- /GATE-PROMPT -->\n"
    with tempfile.TemporaryDirectory(prefix="acd-effect-reading-") as td:
        root = Path(td) / "repo"
        lic = root / "LICENSES"
        lic.mkdir(parents=True)
        prev = "frozen header\n" + RULE + "\n  1.1 Previous clause.\n"
        (lic / "ACD-9.8.txt").write_text(prev, encoding="utf-8")
        (lic / "FROZEN.md").write_text(f"{_sha(prev)}  LICENSES/ACD-9.8.txt\n", encoding="utf-8")
        draft = "draft header\n" + RULE + "\n  1.1 Candidate clause.\n"
        (lic / "ACD-9.9-DRAFT.txt").write_text(draft, encoding="utf-8")
        changes = "ACD-9.9 -- CHANGES FROM ACD-9.8 (DRAFT). Not part of the Dedication.\n1. Synthetic.\n"
        (lic / "CHANGES-ACD-9.9.txt").write_text(changes, encoding="utf-8")
        (lic / "ACD-9.8-GATE.md").write_text(prompt, encoding="utf-8")
        p, v, files = reading_files(lic)
        ok = (p, v) == ("9.8", "9.9") and files["previous.txt"] == "  1.1 Previous clause.\n" and "draft header" not in files["candidate.txt"]
        errors += [] if ok else [f"組と区切り: {p} {v} {files}"]
        (lic / "ACD-9.8.txt").write_text(prev + "changed\n", encoding="utf-8")
        try:
            reading_files(lic)
            errors.append("pin と違う比較元を通した")
        except ValueError:
            pass
        (lic / "ACD-9.8.txt").write_text(prev, encoding="utf-8")
        (lic / "CHANGES-ACD-9.9.txt").write_text("1. No header.\n", encoding="utf-8")
        try:
            reading_files(lic)
            errors.append("冒頭の無い CHANGES を通した")
        except ValueError:
            pass
        (lic / "CHANGES-ACD-9.9.txt").write_text(changes, encoding="utf-8")
        outside = Path(td) / "bundle-1-not-a-gate"
        errors += [f"外の dir: {b}" for b in out_problems(outside, root)]
        if not out_problems(Path(td) / "bundle-1", root):
            errors.append("名に not-a-gate の無い dir を通した")
        if not out_problems(root / "x-not-a-gate", root):
            errors.append("repo の中の dir を通した")
        older = "frozen 1.0 header\n" + RULE + "\n  1.1 Oldest clause.\n"
        (lic / "ACD-9.0.txt").write_text(older, encoding="utf-8")
        (lic / "FROZEN.md").write_text(f"{_sha(prev)}  LICENSES/ACD-9.8.txt\n{_sha(older)}  LICENSES/ACD-9.0.txt\n", encoding="utf-8")
        from10 = lic / "CHANGES-ACD-9.9-FROM-9.0.txt"
        from10.write_text("ACD-9.9 -- DIFFERENCES FROM ACD-9.0 (DRAFT). Not part of the Dedication.\n\n   1. Old.\n", encoding="utf-8")
        p0, v0, f0 = reading_files(lic, "9.0", from10)
        if (p0, f0["previous.txt"]) != ("9.0", "  1.1 Oldest clause.\n") or "   1. Old." not in f0["listed-changes.txt"] \
                or not f0["listed-changes.txt"].startswith("ACD-9.9 -- DIFFERENCES FROM ACD-9.0"):
            errors.append(f"--from と --changes の組: {p0} {f0}")
        try:
            reading_files(lic, "9.0", None)
            errors.append("--from に --changes が無いのに通した")
        except ValueError:
            pass
        from10.write_text("ACD-9.9 -- CHANGES FROM ACD-9.8 (DRAFT).\n", encoding="utf-8")
        try:
            reading_files(lic, "9.0", from10)
            errors.append("冒頭が 9.0 からの差を名乗らない file を通した")
        except ValueError:
            pass
        a_b = prompts(latest_prompt_gate(lic).read_text(encoding="utf-8"), str(outside))
        if str(outside) not in "".join(a_b.values()):
            errors.append(f"指示文に dir が入らない: {a_b}")
    return errors


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--out", metavar="DIR")
    g.add_argument("--self-test", action="store_true")
    ap.add_argument("--from", dest="from_v", metavar="ACD-X.Y", help="比較元を名指しの凍結版にする (--changes と一緒に)")
    ap.add_argument("--changes", metavar="FILE", help="--from の版からの差の別 file (議題 80・丙: CHANGES-ACD-<草案>-FROM-<版>.txt)")
    args = ap.parse_args(argv)
    if args.self_test:
        errors = selftest_errors()
        print(f"effect-reading self-test: {9 - len(errors)} passed / 9" + (f" — {errors}" if errors else ""))
        return 1 if errors else 0
    lic = ROOT / "LICENSES"
    try:
        from_v = re.fullmatch(r"(?:ACD-)?(\d+\.\d+)", args.from_v).group(1) if args.from_v else None
        prev, v, files = reading_files(lic, from_v, Path(args.changes) if args.changes else None)
        gate = latest_prompt_gate(lic)
    except ValueError as exc:
        print(f"STOP: {exc}")
        return 1
    print(f"比較元 ACD-{prev}（凍結・FROZEN.md の pin と一致）と ACD-{v}-DRAFT.txt と CHANGES-ACD-{v}.txt。指示文は {gate.name} の GATE-PROMPT。")
    for name, text in files.items():
        print(f"  {name}: {len(text.split())} 語・sha256 {_sha(text)[:16]}")
    if args.check:
        return 0
    out = Path(args.out)
    bad = out_problems(out, ROOT)
    if bad:
        print("STOP: " + " / ".join(bad))
        return 1
    publish_reading_directory(out, files)
    for seat, text in prompts(gate.read_text(encoding="utf-8"), str(out)).items():
        print(f"\n===== 読み手 {seat} への指示文（門ではない・互いに見せない）=====\n{text}")
    print("\n門ではない: GATE-RESULT に書かない。結果は束の行（CHANGELIST の合議の記録）に、読み手・日付・HIGH の数と一覧の当たりで書く。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

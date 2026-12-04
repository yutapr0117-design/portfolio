"""束 L の台帳 (ACD-<草案>-LEGAL-HOLES.md) の状態の列を数え、閉じ方の条件を照らす (2026-12-04・議題 81・ドシエの形・機械層)。

**なぜ在るか**: オーナー (2026-12-04)「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81 (甲) で、
隙と矛盾を台帳に全数で置き、門の前に閉じると決めた。「閉じた」と書く条件 (ドシエの規律) を記憶に委ねず、行ごとに機械が照らす:
  - 状態の語は 4 つの形だけ: `開いている`（`（起草の問い・欠陥ではない）` を添えてよい）/ `閉じた（効果が 1 つに決まる[・T<n>|・1.6 草案]）` /
    `閉じた（受け皿・法源で確かめた[・…]）` / `残る`（理由を同じ行に）。
  - `閉じた（受け皿・法源で確かめた…）` は、一次の法源の欄が rounds/ の在る写しを名指す (写しの無い法源で「穴でない」と書かない)。
  - 閉じた行の状態の欄の T<n> は、試作の冊 (ACD-*-TRIAL*.md) に在る (宙づりの試作の番号で閉じた形を拾う。案の欄は、これから出す
    試作を先に名指してよいので照らさない)。
  - 条の欄の §N.M・(x) は、草案に在る (台帳が古い番号のまま残る形を拾う)。
数えるのは ADVISORY (Check 504 の枝)。BLOCKING にするかは議題 81 の精度の後に合議で決める。
"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

STATE = re.compile(r"^(?:開いている(?:（起草の問い・欠陥ではない）)?|残る（(政策で残す|語で閉じない): [^）]+）"
                   r"|閉じた（(効果が 1 つに決まる|受け皿・法源で確かめた)(?:・(T\d+[a-z′]*|\d+\.\d+ 草案))?）)$")
# 「残る」は 2 つの形だけ (議題 82 の後・統合とドシエ 2026-12-05): 政策で残す (語で閉じられるのに閉じないと選んだ —— 合議の議題が持つ) は
#   議題の番号を、語で閉じない (法の限りが残る) は rounds/ の一次の法源の写しを要する。括弧の無い「残る」は外れ
COLUMNS = ("LH", "型", "条", "隙", "発見元", "法域", "一次の法源", "案", "状態")


def ledger_path(licenses: Path, version: str) -> Path:
    return licenses / f"ACD-{version}-LEGAL-HOLES.md"


def rows(text: str) -> list[dict[str, str]]:
    out = []
    for line in text.splitlines():
        if not re.match(r"^\| LH-\d+ \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) != len(COLUMNS):
            out.append({"LH": cells[0], "_bad": f"列の数 {len(cells)} (期待 {len(COLUMNS)})"})
            continue
        out.append(dict(zip(COLUMNS, cells)))
    return out


def problems(text: str, clauses: dict[str, str], trial_text: str, root: Path, agendas: set[str] | None = None) -> list[str]:
    errs = []
    agendas = agendas if agendas is not None else agenda_numbers(root / "LICENSES")
    trials = set(re.findall(r"\bT(\d+)", trial_text))
    for r in rows(text):
        lh = r["LH"]
        if "_bad" in r:
            errs.append(f"{lh}: {r['_bad']}")
            continue
        m = STATE.match(r["状態"])
        if not m:
            errs.append(f"{lh}: 状態の語が 4 つの形に無い: {r['状態'][:40]!r}")
            continue
        if m.group(1) == "政策で残す":
            ag = re.findall(r"議題 (\d+)", r["状態"])
            if not ag or not all(a in agendas for a in ag):
                errs.append(f"{lh}: 政策で残す行が合議の記録に在る議題の番号を名指さない ({ag or 'なし'})")
        if m.group(1) == "語で閉じない":
            src = re.findall(r"rounds/[\w./-]+", r["一次の法源"])
            if not src or not all((root / "LICENSES" / s.rstrip(".")).exists() for s in src):
                errs.append(f"{lh}: 語で閉じない (法の限りが残る) 行の一次の法源の欄が rounds/ の在る写しを名指さない")
        if m.group(2) == "受け皿・法源で確かめた":
            src = re.findall(r"rounds/[\w./-]+", r["一次の法源"])
            if not src or not all((root / "LICENSES" / s.rstrip(".")).exists() for s in src):
                errs.append(f"{lh}: 法源で閉じたのに一次の法源の欄が rounds/ の在る写しを名指さない")
        # 閉じた行が名指す試作だけを照らす (案の欄は、これから出す試作を先に名指してよい)
        for t in re.findall(r"\bT(\d+)", r["状態"]):
            if t not in trials:
                errs.append(f"{lh}: 試作 T{t} が試作の冊に無い")
        for sec, letter in re.findall(r"(?<![\d.-])(\d+\.\d+)(?:\(([a-z])\))?(?![\d-])", r["条"]):
            if sec not in clauses:
                errs.append(f"{lh}: 条 {sec} が草案に無い")
            elif letter and f"({letter})" not in clauses[sec]:
                errs.append(f"{lh}: {sec}({letter}) の ({letter}) が草案のその条に無い")
    return errs


def agenda_numbers(licenses: Path) -> set[str]:
    """合議の記録 (ACD-*-CHANGELIST*.md の「| 日付 | N. …」の行) に在る議題の番号。"""
    return {m for p in licenses.glob("ACD-*-CHANGELIST*.md")
            for m in re.findall(r"(?m)^\| \d{4}-\d{2}-\d{2} \| (\d+)′*\. ", p.read_text(encoding="utf-8"))}


# 効果を法に預けた語 (L4 の覆いの照らし・2026-12-05): この語を持つ条は、法域で効かない所が無いかを台帳の L4 の行で読んでいるはず。
#   定義の条 (第 1 節) は語の意味を決めるだけなので数えない
LAW_WORDS = re.compile(r"\b(?:to the (?:fullest|maximum|greatest) extent (?:the law|permitted)|so far as the law|where the law|the law (?:of|does not|permits|requires)|"
                       r"applicable law|cannot be (?:waived|excluded)|statut\w+|mandatory|non-waivable|waiv\w+|irrevocab\w+|liab\w+)", re.I)


def uncovered_law_clauses(clauses: dict[str, str], text: str) -> list[str]:
    """法に預けた語を持つ条 (第 1 節を除く) のうち、台帳の型に L4 を持つ行の「条」の欄が覆わない条。"""
    cov = {c for r in rows(text) if "_bad" not in r and "L4" in r["型"] for c in re.findall(r"(?<![\d.])(\d+\.\d+)", r["条"])}
    return [k for k, v in clauses.items() if not k.startswith("1.") and LAW_WORDS.search(v) and k not in cov]


def summary(text: str) -> str:
    rs = [r for r in rows(text) if "_bad" not in r]
    st = Counter(("閉じた" if r["状態"].startswith("閉じた") else "残る（政策）" if r["状態"].startswith("残る（政策")
                  else "残る（語で閉じない）" if r["状態"].startswith("残る（語で") else "開いている") for r in rs)
    kinds = Counter(r["型"] for r in rs)
    return (f"{len(rs)} 行 —— 開いている {st['開いている']} / 閉じた {st['閉じた']} / 残る（政策で残す） {st['残る（政策）']} / "
            f"残る（語で閉じない） {st['残る（語で閉じない）']}（型: "
            + " / ".join(f"{k} {n}" for k, n in sorted(kinds.items())) + "）")


def advisory(root: Path) -> tuple[bool, str]:
    import sys
    sys.path.insert(0, str(root / ".github" / "scripts"))
    from moved_clauses import clauses
    L = root / "LICENSES"
    drafts = [p for p in L.glob("ACD-*-DRAFT.txt") if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return True, "作業中の草案が 1 つに定まらない (照らさない)"
    v = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", drafts[0].name).group(1)
    led = ledger_path(L, v)
    if not led.exists():
        return True, f"ACD-{v} の台帳 (LEGAL-HOLES) は置かれていない"
    text = led.read_text(encoding="utf-8")
    trial = "\n".join(p.read_text(encoding="utf-8") for p in sorted(L.glob("ACD-*TRIAL*.md")))
    cl = clauses(drafts[0].read_text(encoding="utf-8"))
    errs = problems(text, cl, trial, root)
    unc = uncovered_law_clauses(cl, text)
    head = f"ACD-{v} の台帳: {summary(text)}・法に預けた条のうち L4 の行が覆わない条 {len(unc)}" + (f" {unc}" if unc else "")
    return (not errs, head + ("" if not errs else f" —— 照らしの外れ {len(errs)}: {errs[:6]}"))


def selftest_errors() -> list[str]:
    import tempfile
    head = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    ok = ("| LH-1 | L1 | 2.5(d) ↔ 6.1 | x | y | 全般 | — | T187 | 開いている |\n"
          "| LH-2 | L2 | 1.7 | x | y | 全般 | — | T189 | 閉じた（効果が 1 つに決まる・T189） |\n"
          "| LH-3 | L4 | 2.7 | x | y | DE | rounds/law.txt | 本文へ | 閉じた（受け皿・法源で確かめた） |\n"
          "| LH-4 | L1 | 9.3 | x | y | 全般 | — | — | 開いている（起草の問い・欠陥ではない） |\n"
          "| LH-5 | L1 | 9.3 | x | y | 全般 | — | — | 閉じた（効果が 1 つに決まる） |\n"
          "| LH-6 | L1 | 9.3 | x | y | 全般 | — | — | 残る（政策で残す: 受け手の選択を残す・議題 85） |\n"
          "| LH-7 | L4 | 2.7 | x | y | DE | rounds/law.txt | — | 残る（語で閉じない: 人格権は放棄できない） |\n")
    cl = {"2.5": "a (d) b", "6.1": "x", "1.7": "x", "2.7": "x", "9.3": "x"}
    errs = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "LICENSES" / "rounds").mkdir(parents=True)
        (root / "LICENSES" / "rounds" / "law.txt").write_text("x", encoding="utf-8")
        if problems(head + ok, cl, "## T187\n## T189\n", root, {"85"}):
            errs.append(f"正しい行を外れと読んだ: {problems(head + ok, cl, '## T187 T189', root, {'85'})}")
        cases = {
            "状態の語": ok.replace("| 開いている |\n| LH-2", "| 開いた |\n| LH-2"),
            "法源の写し": ok.replace("rounds/law.txt", "—"),
            "試作の番号": ok.replace("決まる・T189）", "決まる・T999）"),
            "条の番号": ok.replace("| 1.7 |", "| 1.9 |"),
            "条の (x)": ok.replace("2.5(d)", "2.5(e)"),
            "括弧の無い残る": ok.replace("残る（政策で残す: 受け手の選択を残す・議題 85）", "残る"),
            "議題の無い政策": ok.replace("・議題 85）", "）"),
            "合議に無い議題": ok.replace("議題 85", "議題 999"),
            "法源の無い語で閉じない": ok.replace("| DE | rounds/law.txt | — | 残る", "| DE | — | — | 残る"),
        }
        for name, bad in cases.items():
            if not problems(head + bad, cl, "## T187\n## T189\n", root, {"85"}):
                errs.append(f"{name} の外れを拾わない")
    if uncovered_law_clauses({"2.7": "to the fullest extent the law permits", "9.3": "statutory waiver", "1.5": "waives"}, head + ok) != ["9.3"]:
        errs.append("L4 の覆いの照らし")
    if summary(head + ok) != "7 行 —— 開いている 2 / 閉じた 3 / 残る（政策で残す） 1 / 残る（語で閉じない） 1（型: L1 4 / L2 1 / L4 2）":
        errs.append(f"数え: {summary(head + ok)}")
    return errs


if __name__ == "__main__":
    import sys
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if "--self-test" in sys.argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"legal-holes self-test: {12 - len(e)} passed / 12")
        sys.exit(1 if e else 0)
    ok, msg = advisory(Path(__file__).resolve().parents[2])
    print(msg)
    sys.exit(0 if ok else 1)

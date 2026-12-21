#!/usr/bin/env python3
"""bundle_trial_prs.py — 外の AI の「1.7 試案」の PR を 1 本の束にする (議題 137・2026-12-21・機械層 b4c023)。

なぜ在るか: OpenAI Codex が 1.6 草案に対する比較案を `docs/architecture/acd-1.7-trials/NNN-*.md` の 1 本 1 file の PR で
送り続ける (12-21 に 30 本超)。各 PR は docs/files の 1 対 1 の写しを持たないので Check 108 / 413 で赤く、1 本ずつ列に流すと
列が Codex で埋まる。議題 137 (5/0/0) で、機械層が束ねる道具を持つと決めた: 元の PR の commit を作者ごと取り込み、写しと dir の
README を作り、自己申告の数を measure_trial_book.py で照らした表を出す。束の PR は各 issue を Closes し、元の PR は束の merge の後に
統合が束を指すコメントで閉じる。

やること (作業ツリーは HEAD が origin/main の上の新しい branch であること):
  1. 各 PR の head を `refs/remotes/pr/<N>` へ fetch し、差の file が全部 dir の中かを見る (外を触る PR は飛ばして名指す)。
  2. 差の commit を cherry-pick する (作者を保つ)。止まったら abort して名指し、その PR を飛ばす。
  3. dir の README と、dir の全 file の docs/files の写し (無いものだけ) を作り、1 つの commit にする。
  4. 各 file の自己申告 (「単独で N 語」「45 語超の文は N、最長 N 語」) と、measure_trial_book.py の `--select <file の節>` の値を並べた
     表を stdout に出す (束の PR の本文に貼る)。「どの形の数か」の列は、file の節 (「## N.」) の全部の組を当てた値であることを書く。

    python3 .github/scripts/bundle_trial_prs.py 9329 9331 9333          # PR を名指す
    python3 .github/scripts/bundle_trial_prs.py --open                  # 開いている PR のうち差が dir の中だけのものを全部
    python3 .github/scripts/bundle_trial_prs.py --self-test             # 自己申告の読み取りの対照

限り (逆側): 自己申告の読み取りは Codex の書き方 (12-21 の形) に合わせた正規表現で、書き方が変われば「読めない」と出す (黙って
一致としない)。道具の値は 1.6 草案に当てたもので、1.7 の全数の表を作る時に 1.7 の草案で測り直す。中身 (効果が同じか) は見ない。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = "docs/architecture/acd-1.7-trials"
SELF = re.compile(r"単独で\s*([\d,]+)\s*語.*?45\s*語超の文は\s*(\d+)、最長\s*(\d+)\s*語", re.S)
TOOL = re.compile(r"語・45 語超の文・最長 \((\d+), (\d+), (\d+)\) → \((\d+), (\d+), (\d+)\)")


def self_report(text: str) -> tuple[int, int, int] | None:
    """file の自己申告 (語数・45 語超の文・最長)。読めなければ None。

    >>> self_report("単独で 5410 語（+15）。45 語超の文は 26、最長 110 語。55 条の順序を保持。")
    (5410, 26, 110)
    >>> self_report("単独で 5,388 語（−7）。45 語超の文は 25、最長 97 語。")
    (5388, 25, 97)
    >>> self_report("語数は測っていない") is None
    True
    """
    m = SELF.search(text)
    return (int(m.group(1).replace(",", "")), int(m.group(2)), int(m.group(3))) if m else None


def tool_report(out: str) -> tuple[int, int, int] | None:
    """measure_trial_book.py --select の 1 行目から、当てた後の (語数・45 語超の文・最長)。

    >>> tool_report("語・45 語超の文・最長 (5395, 25, 110) → (5410, 26, 110)\\n条数 55 → 55")
    (5410, 26, 110)
    >>> tool_report("§1 で 0 回当たる (期待 1)") is None
    True
    """
    m = TOOL.search(out)
    return tuple(int(x) for x in m.groups()[3:]) if m else None


def git(*a: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=check)


def open_prs() -> list[int]:
    out = subprocess.run(["gh", "pr", "list", "--state", "open", "--limit", "200", "--json", "number,files"],
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    return sorted(p["number"] for p in json.loads(out)
                  if p["files"] and all(f["path"].startswith(D + "/") for f in p["files"]))


def mirror_text(src: str, what: str, date: str) -> str:
    return f"""---
file: {src}
audience: ai, 監査人, 次のセッションの実装者
last-updated: {date}
canonical-ref: {D}/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# {src}

## What

{what}

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

## How

本体は Codex の PR の file を byte のまま取り込んだもの。自己申告の数 (語数・45 語超の文・504・(u)・362) は、1.7 の全数の表を作る時に機械層が `measure_trial_book.py` で 1.7 の草案に当てて測り直す (議題 137)。

## Constraints

提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。提出の材料 (SUBMISSION-MATERIALS・REVIEWERS) からこの dir へ link しない。

## Change impact

この file を変えても本文は動かない。1.7 の全数の表の行が file 名を引くので、名を変えるときは表も直す。

## Audience-specific notes

- 審査者: 名の 1.7 は作業場の名ではない。未採用の比較案である。
- 実装者: 採るときは LICENSES の試作の冊の手順 (Before / After・反例・測り・合議) を通す。
"""


def readme_text(rows: list[tuple[str, str, str]], date: str) -> str:
    table = "\n".join(f"| {name} | {title} | {src} |" for name, title, src in rows)
    return f"""# acd-1.7-trials —— OpenAI Codex の未採用の比較案

**この dir の file は、OpenAI Codex が生成した未採用の比較案である。人も法律家も起草しておらず、提出する本文 (どの版の ACD) の一部でもない。1.7 は確定していない。** 名の「1.7」は作業場の名ではない —— 1.7 の作業場は、1.6 の門の読み (2026-12-25 以後) の後に開く (議題 136)。

受け方は議題 137 (`LICENSES/ACD-1.6-CHANGELIST-4.md` の合議の記録): Codex の PR の file を形を変えずに受け、採否は 1.7 の作業場が議題 136 の物差しで決める —— 同じ効果で短くする案と、台帳の開いた行 (LH) か 1.6 の門の HIGH を閉じる案だけを 1.7 の候補にし、効果を足す案は既定で 1.8 の全数の表へ送る。1.7 の GATE-PIN の時点で main に在る file までを 1.7 の材料にし、後から来たものは 1.8 の材料にする。各 file の自己申告の数は 1.6 草案に当てた値で、1.7 の全数の表を作る時に機械層が測り直す。

束ねる道具は `.github/scripts/bundle_trial_prs.py` (元の PR の commit を作者ごと取り込み、docs/files の写しとこの README を作る)。

| file | 題 | 出所 |
| :-- | :-- | :-- |
{table}

表は最後に束ねた日 ({date}) の値。権威は dir の中身 (`ls`)。
"""


def title_of(text: str, fallback: str) -> str:
    return next((l.lstrip("# ").strip() for l in text.splitlines() if l.startswith("#")), fallback)


def main(argv: list[str]) -> int:
    if argv[:1] in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod()
        print(f"bundle-trial-prs self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    import datetime
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    prs = open_prs() if argv == ["--open"] else [int(x) for x in argv]
    if not prs:
        print("STOP: 束ねる PR が無い")
        return 2
    if git("status", "--porcelain").stdout.strip():
        print("STOP: 作業ツリーが汚れている")
        return 2
    taken, skipped = [], []
    for n in prs:
        git("fetch", "-q", "origin", f"+refs/pull/{n}/head:refs/remotes/pr/{n}")
        files = git("diff", "--name-only", f"HEAD...refs/remotes/pr/{n}").stdout.split()
        if not files or not all(f.startswith(D + "/") for f in files):
            skipped.append((n, f"dir の外を触る / 差が無い: {files[:4]}"))
            continue
        commits = git("rev-list", "--reverse", f"HEAD..refs/remotes/pr/{n}").stdout.split()
        r = git("cherry-pick", "--allow-empty", *commits, check=False)
        if r.returncode:
            git("cherry-pick", "--abort", check=False)
            skipped.append((n, f"cherry-pick が止まった: {r.stderr.strip()[:120]}"))
            continue
        taken.append((n, files))
    rows, measured = [], []
    src_of = {f: f"PR {n}" for n, fs in taken for f in fs}
    for p in sorted((ROOT / D).glob("*.md")):
        if p.name == "README.md":
            continue
        rel = str(p.relative_to(ROOT))
        text = p.read_text(encoding="utf-8")
        title = title_of(text, p.stem)
        rows.append((p.name, title, src_of.get(rel, "前の束")))
        m = ROOT / "docs" / "files" / (rel + ".md")
        if not m.exists():
            m.parent.mkdir(parents=True, exist_ok=True)
            m.write_text(mirror_text(rel, f"Codex の比較案「{title}」({src_of.get(rel, '前の束')})。", date), encoding="utf-8")
        if rel in src_of:
            sec = re.search(r"(?m)^## (\d+)\. ", text)  # 節の番号は file の番号 (043 は「## 43.」) —— 1 とは限らない
            out = subprocess.run([sys.executable, str(ROOT / ".github/scripts/measure_trial_book.py"), rel, "--version", "1.6",
                                  "--select", sec.group(1) if sec else "1"], capture_output=True, text=True, cwd=ROOT)
            measured.append((p.name, self_report(text), tool_report(out.stdout + out.stderr)))
    readme = ROOT / D / "README.md"
    readme.write_text(readme_text(rows, date), encoding="utf-8")
    rm = ROOT / "docs" / "files" / (D + "/README.md.md")
    if not rm.exists():
        rm.write_text(mirror_text(f"{D}/README.md", "Codex の 1.7 向けの比較案の dir の入口。未採用であること・受け方 (議題 137)・file の一覧を書く。",
                                  date), encoding="utf-8")
    git("add", str(readme.relative_to(ROOT)), "docs/files/" + D)
    if git("diff", "--cached", "--quiet", check=False).returncode:
        git("commit", "-q", "-m", f"docs(trials): acd-1.7-trials の README と docs/files の写し (議題 137・束 {len(taken)} 本)\n\n"
            "bundle_trial_prs.py が作った。README は dir の全 file の一覧、写しは無かったものだけ。")
    print(f"束ねた PR {len(taken)} 本: {[n for n, _ in taken]}")
    for n, why in skipped:
        print(f"飛ばした PR {n}: {why}")
    print("\n| file | 自己申告 (語・45 語超・最長) | 道具 (同じ 3 つ) | 一致 | どの形の数か |\n| :-- | :-- | :-- | :-- | :-- |")
    bad = 0
    for name, s, t in measured:
        ok = "読めない" if s is None or t is None else ("一致" if s == t else "食い違い")
        bad += ok != "一致"
        print(f"| {name} | {s} | {t} | {ok} | 1.6 草案 (束の base) に file の節の全部の組を当てた値 |")
    print(f"\n# 食い違いか読めない {bad} / {len(measured)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

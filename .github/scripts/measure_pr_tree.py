#!/usr/bin/env python3
r"""measure_pr_tree.py — PR の head を **いまの main と merge した木** で、草案と台帳の数を 1 回で出す (2026-12-14・機械層)。

**なぜ在るか**: 古い base の PR の file をそのまま測ると、間に main へ入った採用の語を消した草案を測る (2026-12-14・Claude Duet の
#8858 で、ドシエの重ね方と機械層の測りが議題 115 の採用の前の数を出した)。git の 3-way merge は採用の語を戻さないので、`git merge-tree`
で main と重ねた木から草案と台帳を取り出して測る。議題 113〜117 の測りで毎回手で組んでいた手順を 1 つにした。

出すもの: 衝突の有無・草案の語数 (size()・上限と余白)・文の長さ (平均・中央値・最長・45 語超の割合・45 語超の文の数)・468ah の
肯定の約束の gap・1 つの句の中の and / or の混在 (scan_draft_ambiguity の (u)・2026-12-17)・閉じた根拠の外れ (504)・台帳の残る行の数 (510)・(--limits で) known-limits の下書きとの 1 対 1。main の同じ値と並べる。
--full は merge した木で consistency を回す (一時の commit から worktree を作り、終わったら消す・ref は作らない)。
衝突の木は測らず終了 1。merge-tree の異常は終了 2。--full は consistency の終了コードを返す。
PR の番号の代わりに branch か commit を渡せる (2026-12-18・機械層: 議題 130 の採用 branch を PR が開く前に測るのに、merge-tree・
commit-tree・worktree を手で組み、衝突で worktree が作られないまま古い checkout を測りかけた)。
**限り**: 表の数は main の版の道具 (scan_draft_ambiguity など) で数える —— PR が道具も変える (#8884 の 468ah の読み) なら、
PR の道具での結果は --full の consistency が出す。

使い方:
    python3 .github/scripts/measure_pr_tree.py 8884
    python3 .github/scripts/measure_pr_tree.py 8884 --limits ~/…/known-limits-draft.md --full
    python3 .github/scripts/measure_pr_tree.py 855/adopt130-onmain-1218 --full   # PR の前の branch (origin から取る)
    python3 .github/scripts/measure_pr_tree.py --self-test
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2]


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True, check=check)


def extract(tree: str, into: Path, version: str) -> None:
    """木から草案と台帳の冊を into へ書き出す。"""
    names = [n for n in git("ls-tree", "-z", "--name-only", tree, "LICENSES/").stdout.split("\0") if n]
    for n in names:
        base = n.split("/", 1)[1]
        if base == f"ACD-{version}-DRAFT.txt" or base.startswith(f"ACD-{version}-LEGAL-HOLES") or base.startswith(f"ACD-{version}-CHANGELIST"):
            (into / base).write_text(git("show", f"{tree}:{n}").stdout, encoding="utf-8")


def numbers(lic: Path, version: str, limits: Path | None = None) -> dict:
    r"""草案と台帳の数 (dict)。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-DRAFT.txt").write_text("T\n" + "-" * 80 + "\n1. DEFINITIONS\n\n  1.1  " + " ".join(["w"] * 50)
    ...                                              + ". Short one here now.\n\nEND OF TERMS\n")
    ...     n = numbers(L, "9.6")
    >>> (n["words"], n["over45_sentences"], n["remaining"], n["closed_basis_misses"])
    (60, 1, None, [])
    """
    from prepare_version_freeze import size
    from measure_clause_clarity import body, row, sentences
    from moved_clauses import clauses
    import scan_draft_ambiguity as sda
    from _lib_legal_holes import closed_basis_missing, ledger_paths, ledger_text
    from _lib_known_limits import problems, remaining_ids
    from _lib_word_cap import cap
    text = (lic / f"ACD-{version}-DRAFT.txt").read_text(encoding="utf-8")
    r = row("draft", body(text))
    cl = clauses(text)
    out = {"words": size(text)[0], "mean": r[2], "median": r[3], "max": r[4], "over45": r[5],
           "over45_sentences": sum(1 for s in sentences(body(text)) if len(s.split()) > 45),
           "affirmative_gaps": [g[0] for g in sda.affirmative_gaps(cl)],
           "mixed_coordination": [k for k, _ in sda.mixed_coordination_hits(cl)]}
    c, _ = cap(version, [p.read_text(encoding="utf-8") for p in sorted(lic.glob(f"ACD-{version}-CHANGELIST*.md"))])
    out["cap"] = c
    if ledger_paths(lic, version):
        led = ledger_text(lic, version)
        out["closed_basis_misses"] = [x.split(":")[0] for x in closed_basis_missing(led, cl)]
        out["remaining"] = len(remaining_ids(led))
        if limits:
            (lic / f"ACD-{version}.known-limits.md").write_text(limits.read_text(encoding="utf-8"), encoding="utf-8")
            out["known_limits"] = problems(lic, version, required=True)[0] or "1 対 1"
    else:
        out["closed_basis_misses"], out["remaining"] = [], None
    return out


def clean_tree(result: subprocess.CompletedProcess) -> str:
    r"""merge-tree は衝突時にも先頭に木の ID を出す。メッセージの言語には依存しない。

    >>> def result(rc, out):
    ...     return subprocess.CompletedProcess([], rc, out, "")
    >>> oid = "a" * 40
    >>> clean_tree(result(0, oid + "\n")) == oid
    True
    >>> clean_tree(result(1, oid + "\n衝突あり\n"))
    ''
    >>> clean_tree(result(128, ""))
    ''
    >>> clean_tree(result(0, ""))
    ''
    """
    lines = result.stdout.splitlines()
    if result.returncode or not lines or not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", lines[0]):
        return ""
    return lines[0]


def resolve_head(arg: str) -> tuple[str, str]:
    """PR の番号なら pull/N/head を、それ以外は origin の branch を (無ければ手元の ref を) 取り、(head, 表示の名) を返す。"""
    if re.fullmatch(r"\d+", arg):
        git("fetch", "-q", "origin", f"pull/{arg}/head")
        return git("rev-parse", "FETCH_HEAD").stdout.strip(), f"PR #{arg}"
    if git("fetch", "-q", "origin", arg, check=False).returncode == 0:
        return git("rev-parse", "FETCH_HEAD").stdout.strip(), f"branch {arg}"
    return git("rev-parse", "--verify", f"{arg}^{{commit}}").stdout.strip(), f"ref {arg}"


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"measure-pr-tree self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    if not argv or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0 if argv else 2
    pr, full = argv[0], "--full" in argv
    limits = Path(argv[argv.index("--limits") + 1]).expanduser() if "--limits" in argv else None
    git("fetch", "-q", "origin", "main")
    base = git("rev-parse", "FETCH_HEAD").stdout.strip()
    head, shown = resolve_head(pr)
    tag = f"#{pr}" if pr.isdigit() else pr
    mt = git("merge-tree", "--write-tree", base, head, check=False)
    tree = clean_tree(mt)
    label = f"# {shown} (head {head[:8]}) を origin/main ({base[:8]}) と merge した木"
    if not tree:
        conflict = mt.returncode == 1
        reason = "衝突あり" if conflict else f"merge-tree の異常 (rc={mt.returncode})"
        print(f"{label}: {reason}。語数・台帳・consistency は測定しない。", file=sys.stderr)
        for line in (mt.stderr + "\n" + mt.stdout).strip().splitlines()[:12]:
            print(f"  {line}", file=sys.stderr)
        return 1 if conflict else 2
    print(f"{label}: 衝突 0")
    # checkout 側の版を使うと、確定を挟んだときに旧版の pointer を数えてしまう。
    versions = []
    for ref in (base, tree):
        paths = git("ls-tree", "-r", "--name-only", "-z", ref, "--", "LICENSES/").stdout.split("\0")
        active = [m[1] for path in paths if (m := re.fullmatch(r"LICENSES/ACD-(\d+\.\d+)-DRAFT\.txt", path))
                  and "HAS BEEN FROZEN" not in git("show", f"{ref}:{path}").stdout.split("\n", 1)[0]]
        if len(active) != 1:
            print(f"{ref[:8]} の作業中の草案が一つに定まらない: {active}", file=sys.stderr)
            return 2
        versions.append(active[0])
    if versions[0] != versions[1]:
        print(f"草案の版が異なるため比較できない: {versions}", file=sys.stderr)
        return 2
    version = versions[0]
    rows = {}
    with tempfile.TemporaryDirectory(prefix="pr-tree-") as td:
        for name, ref in (("main", base), (tag, tree)):
            d = Path(td) / ("main" if ref == base else "pr")  # branch の名は / を含むので dir の名にしない
            d.mkdir()
            extract(ref, d, version)
            rows[name] = numbers(d, version, limits)
    print("| | 語数 (余白) | 平均 | 中央値 | 最長 | 45 語超 | 45 語超の文 | 468ah の gap | and/or の混在 (u) | 閉じた根拠の外れ (504) | 残る行 (510) |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for name, n in rows.items():
        room = f" ({n['cap'] - n['words']})" if n.get("cap") else ""
        print(f"| {name} | {n['words']}{room} | {n['mean']} | {n['median']} | {n['max']} | {n['over45']}% | {n['over45_sentences']} | "
              f"{n['affirmative_gaps'] or 0} | {n['mixed_coordination'] or 0} | {n['closed_basis_misses'] or 0} | {n['remaining']} |")
    if limits:
        print(f"# known-limits の下書き ({limits.name}) と {tag} の木の台帳: {rows[tag].get('known_limits')}")
    if full:
        commit = git("commit-tree", tree, "-p", base, "-m", f"measure_pr_tree #{pr}").stdout.strip()
        with tempfile.TemporaryDirectory(prefix="pr-tree-wt-") as td:
            wt = Path(td) / "wt"
            git("worktree", "add", "-q", "--detach", str(wt), commit)
            try:
                c = subprocess.run([sys.executable, "-B", ".github/scripts/check_repository_consistency.py"],
                                   cwd=wt, text=True, capture_output=True)
                bad = [ln[:200] for ln in c.stdout.splitlines() if ln.startswith(("ERROR", "WARNING"))]
                print(f"# merge した木の consistency: rc={c.returncode}" + ("" if not bad else "\n" + "\n".join(f"  {b}" for b in bad)))
                if c.returncode and c.stderr:
                    print(c.stderr[-2000:], file=sys.stderr)
                return c.returncode
            finally:
                git("worktree", "remove", "--force", str(wt), check=False)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

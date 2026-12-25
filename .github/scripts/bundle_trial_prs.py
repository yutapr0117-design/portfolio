#!/usr/bin/env python3
"""bundle_trial_prs.py — 外の AI の「1.7 試案」の PR を 1 本の束にする (議題 137・2026-12-21・機械層 b4c023)。

なぜ在るか: OpenAI Codex が 1.6 草案に対する比較案を `docs/architecture/acd-1.7-trials/NNN-*.md` の 1 本 1 file の PR で
送り続ける (12-21 に 30 本超)。各 PR は docs/files の 1 対 1 の写しを持たないので Check 108 / 413 で赤く、1 本ずつ列に流すと
列が Codex で埋まる。議題 137 (5/0/0) で、機械層が束ねる道具を持つと決めた: 元の PR の commit を作者ごと取り込み、写しと dir の
README を作り、自己申告の数を measure_trial_book.py で照らした表を出す。束の PR は各 issue を Closes し、元の PR は束の merge の後に
統合が束を指すコメントで閉じる。

やること (作業ツリーは HEAD が origin/main の上の新しい branch であること):
  1. 各 PR の head を `refs/remotes/pr/<N>` へ fetch し、差の file が全部 dir の中かその docs/files の写しかを見る (外を触る PR は
     飛ばして名指す・12-21 の 2 本目から Codex は写しも自分で足す)。
  2. 差の commit を PR ごとに 1 commit へまとめて cherry-pick する (作者・本文は PR の最初の commit を -C で保つ・束が GitHub の
     rebase の上限 90 commit を超えないため)。止まったら abort して名指し、その PR を飛ばす。
  3. dir の README と、dir の全 file の docs/files の写し (無いものだけ) を作り、1 つの commit にする。
  4. 各 file の自己申告 (「単独で N 語」「45 語超の文は N、最長 N 語」) と、measure_trial_book.py の `--select <file の節>` の値を並べた
     表を stdout に出す (束の PR の本文に貼る)。「どの形の数か」の列は、file の節 (「## N.」) の全部の組を当てた値であることを書く。
  5. 元の PR の本文が `python3 [-I] <path>.py` の形で名指す道具のうち、束の木に無いものを名指す (2026-12-23・E 系の本文が
     まだ届いていない `check_effects.py` を名指していた・統合の依頼)。本文のコマンドを読む人が main の道具で回せるかを、束ねる時に見る。

    python3 .github/scripts/bundle_trial_prs.py 9329 9331 9333          # PR を名指す
    python3 .github/scripts/bundle_trial_prs.py --open                  # 開いている PR のうち差が dir の中だけのものを全部
    python3 .github/scripts/bundle_trial_prs.py --self-test             # 自己申告の読み取りの対照
    python3 .github/scripts/bundle_trial_prs.py --overlap               # 束の案の「前」の範囲が main の案・束の中の案と重なるか
    python3 .github/scripts/bundle_trial_prs.py --stale [PR …]          # 束 (HEAD) の file が元の PR の今の head と同じか (束の後の push)
    python3 .github/scripts/bundle_trial_prs.py 9418 --side 9538=COMPARISON.md --note 9538='組 B は …'
        # dir の README.md を作る PR (比較表など) は、名を変えて byte のまま置く (README は道具の 1 本に保つ・2026-12-21 本文と統合)

限り (逆側): 自己申告の読み取りは Codex の書き方 (12-21 の形) に合わせた正規表現で、書き方が変われば「読めない」と出す (黙って
一致としない)。道具の値は 1.6 草案に当てたもので、1.7 の全数の表を作る時に 1.7 の草案で測り直す。中身 (効果が同じか) は見ない。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from _lib_authoring_ai import authoring_ai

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


NAMED = re.compile(r"python3(?:\s+-[A-Za-z]+)*\s+([\w./-]+\.py)\b")


def named_scripts(body: str) -> list[str]:
    r"""PR の本文が `python3 [-I] <path>.py` の形で名指す道具の path (出た順・重複なし)。

    >>> named_scripts("~~~sh\npython3 -I .github/scripts/measure_trial_book.py docs/x.md --select 602\n~~~\n"
    ...               "再現は `python3 docs/architecture/acd-1.7-trials/check_effects.py --replay` で。"
    ...               "\n```sh\npython3 -I .github/scripts/measure_trial_book.py y.md\n```")
    ['.github/scripts/measure_trial_book.py', 'docs/architecture/acd-1.7-trials/check_effects.py']
    >>> named_scripts("python3 -I -B tools/a.py; python3.12 b.py; python3 -c 'print(1)'")
    ['tools/a.py']
    """
    out: list[str] = []
    for m in NAMED.finditer(body):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def git_bytes(*a: str) -> bytes:
    return subprocess.run(["git", *a], capture_output=True, check=True, cwd=ROOT).stdout


def git(*a: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=check)


def paths(*a: str) -> list[str]:
    """path を出す git (`-z` つき) の出力を path の列にする。日本語の名の記録を、引用符つきの字のまま「dir の外」と読んで飛ばした (2026-12-25・LC17 の 2 本)。"""
    return [p for p in git(*a).stdout.split("\0") if p]


def missing_ref(stderr: str) -> int | None:
    """fetch の失敗が「その PR の head の ref が GitHub に無い」なら PR の番号。

    >>> missing_ref("fatal: couldn't find remote ref refs/pull/17233/head"), missing_ref("fatal: unable to access")
    (17233, None)
    """
    m = re.search(r"couldn't find remote ref refs/pull/(\d+)/head", stderr)
    return int(m[1]) if m else None


def fetch_commands(prs: list[int], size: int = 200) -> list[list[str]]:
    """PR の head を取る git の引数。size 本ごとに 1 回の fetch にまとめる (refspec を並べる)。

    2026-12-25 (統合の注文): 道具は PR ごとに `git fetch` を 1 回ずつ呼んでいた。fetch のたびに git の自動メンテナンス
    (`maintenance run --auto --detach`) が起き、300 本の束で repack が 243 本重なって、この Mac の load average が 345 に
    なった (列の consistency と門の読みが 20 分以上進まなかった)。回数を減らし、この呼び出しでは自動メンテナンスも切る。

    >>> fetch_commands([7, 8, 9], size=2)[0]
    ['-c', 'maintenance.auto=false', '-c', 'gc.auto=0', 'fetch', '-q', 'origin', '+refs/pull/7/head:refs/remotes/pr/7', '+refs/pull/8/head:refs/remotes/pr/8']
    >>> [len(c) - 7 for c in fetch_commands(list(range(450)))]
    [200, 200, 50]
    >>> fetch_commands([])
    []
    """
    head = ["-c", "maintenance.auto=false", "-c", "gc.auto=0", "fetch", "-q", "origin"]
    return [head + [f"+refs/pull/{n}/head:refs/remotes/pr/{n}" for n in prs[i:i + size]] for i in range(0, len(prs), size)]


def fetch_heads(prs: list[int]) -> list[int]:
    """PR の head を refs/remotes/pr/<N> へ取る (まとめて・重なりは 1 回)。head の ref が GitHub から消えた PR は外して続け、番号を返す
    (1 本のために 200 本が取れなかった・2026-12-25・#17233)。ほかの失敗は止まる。"""
    left, gone = list(dict.fromkeys(prs)), []
    while True:
        for cmd in fetch_commands(left):
            r = git(*cmd, check=False)
            if r.returncode:
                n = missing_ref(r.stderr)
                if n is None or n not in left:
                    raise SystemExit(f"STOP: fetch が失敗した: {r.stderr.strip()[-300:]}")
                left.remove(n)
                gone.append(n)
                break
        else:
            return gone


def open_prs() -> list[int]:
    # --limit は開いた PR の全数より大きく取る (2026-12-21: 開いた PR が 300 本になり、200 で頭打ちして試案を取りこぼした —— 統合が
    # search API の total_count で数えて見つけた)。足りなければ黙って欠けるので、集めた数が上限に届いたら止める。
    limit = 1000
    out = subprocess.run(["gh", "pr", "list", "--state", "open", "--limit", str(limit), "--json", "number,files"],
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    prs = json.loads(out)
    if len(prs) >= limit:
        raise SystemExit(f"開いた PR が --limit {limit} に届いた —— 取りこぼしうるので止める (limit を上げる)")
    return sorted(p["number"] for p in prs
                  if p["files"] and all(in_scope(f["path"]) for f in p["files"]))


def closes_lines(bodies: dict[int, str]) -> tuple[list[str], list[int]]:
    r"""元の PR の本文が閉じる issue を、束の PR の本文に貼る「Closes #N」の行にする (番号の順・重複なし) と、Closes を持たない PR。

    2026-12-22: 束 6a (#10598) は Closes の行を手で組み、`tr ' ' '\n'` で「Closes」と「#N」を別の行に割って、番号の無い「Closes」
    70 行のまま merge された (GitHub が結んだ issue 0 本・機械層が 70 本を手で閉じた)。道具が組めば割れない。

    >>> closes_lines({9: "x\nCloses #10162\n", 8: "closes #10579 and Fixes #7", 7: "no link"})
    (['Closes #10162', 'Closes #10579'], [7])
    """
    nums, none = set(), []
    for n, body in sorted(bodies.items()):
        found = re.findall(r"(?i)\bcloses\s+#(\d+)", body or "")
        nums.update(int(x) for x in found)
        if not found:
            none.append(n)
    return [f"Closes #{x}" for x in sorted(nums)], none


def pr_bodies(prs: list[int]) -> dict[int, str]:
    out = {}
    for n in prs:
        cp = subprocess.run(["gh", "pr", "view", str(n), "--json", "body", "--jq", ".body"], capture_output=True, text=True, cwd=ROOT)
        out[n] = cp.stdout if cp.returncode == 0 else ""
    return out


def old_sources(readme: str) -> dict[str, str]:
    r"""古い README の一覧の表の出どころ (「PR N」か「前の束」)。束を重ねるたびに直前の束の PR 番号が「前の束」へ消えていた
    (2026-12-22・束 6d で 6c の 68 行が消える形を手で戻した)。この束に無い file の行は、古い README の値を引き継ぐ。

    >>> old_sources("| 434-a.md | 434. 題 | PR 10333 |\n| 101-b.md | 101. 題 | 前の束 |\n| file | 題 | 出所 |\n")
    {'434-a.md': 'PR 10333', '101-b.md': '前の束'}
    """
    return {m.group(1): m.group(2) for m in re.finditer(r"(?m)^\| (\S+\.md) \| .* \| (PR \d+|前の束) \|$", readme)}


def in_scope(path: str) -> bool:
    """束が受け入れる path: dir の中か、その docs/files の写し。

    >>> in_scope("docs/architecture/acd-1.7-trials/046-counteroffer.md")
    True
    >>> in_scope("docs/files/docs/architecture/acd-1.7-trials/046-counteroffer.md.md")
    True
    >>> in_scope("docs/files/docs/architecture/acd-1.7-trials-x/a.md.md"), in_scope("LICENSES/ACD-1.6-DRAFT.txt")
    (False, False)
    """
    return path.startswith(D + "/") or path.startswith("docs/files/" + D + "/")


DISCLAIMER = ("OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、"
              "1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。")


def ensure_disclaimer(text: str) -> str:
    r"""Codex が自分で足した写しに、議題 137 の条件の文 (未採用・起草者・提出の外) が無ければ「## Why」の頭に差し込む。

    >>> t = "# x\n\n## What\n\nA\n\n## Why\n\nB\n"
    >>> ensure_disclaimer(t).split("## Why\n\n")[1].startswith("OpenAI Codex が生成した未採用の比較案")
    True
    >>> ensure_disclaimer(ensure_disclaimer(t)) == ensure_disclaimer(t)
    True
    >>> "未採用の比較案" in ensure_disclaimer("# x\n\n## What\n\nA\n")
    True
    """
    if "未採用の比較案" in text:
        return text
    if "\n## Why\n\n" in text:
        return text.replace("\n## Why\n\n", "\n## Why\n\n" + DISCLAIMER + "\n\n", 1)
    return text.rstrip("\n") + "\n\n" + DISCLAIMER + "\n"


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


def parse_args(argv: list[str]) -> tuple[list[str], dict[int, str], dict[int, str]]:
    """PR の番号 (か --open) と、--side N=名・--note N=句 を分ける。

    >>> parse_args(["9418", "--side", "9538=COMPARISON.md", "--note", "9538=組 B は割れを含む", "9421"])
    (['9418', '9421'], {9538: 'COMPARISON.md'}, {9538: '組 B は割れを含む'})
    """
    rest, side, note, i = [], {}, {}, 0
    while i < len(argv):
        if argv[i] in ("--side", "--note"):
            n, _, v = argv[i + 1].partition("=")
            (side if argv[i] == "--side" else note)[int(n)] = v
            i += 2
        else:
            rest.append(argv[i])
            i += 1
    return rest, side, note


def readme_text(rows: list[tuple[str, str, str]], date: str, sides: list[str] = ()) -> str:
    table = "\n".join(f"| {name} | {title} | {src} |" for name, title, src in rows)
    side = "".join(f"\n{line}\n" for line in sides)
    return f"""# acd-1.7-trials —— OpenAI Codex の未採用の比較案

**この dir の file は、OpenAI Codex が生成した未採用の比較案である。人も法律家も起草しておらず、提出する本文 (どの版の ACD) の一部でもない。1.7 は確定していない。** 名の「1.7」は作業場の名ではない —— 1.7 の作業場は、1.6 の門の読み (2026-12-25 以後) の後に開く (議題 136)。

受け方は議題 137 (`LICENSES/ACD-1.6-CHANGELIST-4.md` の合議の記録): Codex の PR の file を形を変えずに受け、採否は 1.7 の作業場が議題 136 の物差しで決める —— 同じ効果で短くする案と、台帳の開いた行 (LH) か 1.6 の門の HIGH を閉じる案だけを 1.7 の候補にし、効果を足す案は既定で 1.8 の全数の表へ送る。1.7 の GATE-PIN の時点で main に在る file までを 1.7 の材料にし、後から来たものは 1.8 の材料にする。各 file の自己申告の数は 1.6 草案に当てた値で、1.7 の全数の表を作る時に機械層が測り直す。

束ねる道具は `.github/scripts/bundle_trial_prs.py` (元の PR の commit を作者ごと取り込み、docs/files の写しとこの README を作る)。
{side}
| file | 題 | 出所 |
| :-- | :-- | :-- |
{table}

表は最後に束ねた日 ({date}) の値。権威は dir の中身 (`ls`)。
"""


def merge_readme(old: str, rows: list[tuple[str, str, str]], date: str, sides: list[str] = ()) -> str:
    r"""既に在る README へ、一覧の表に無い file の行と、上の段に無い番号の無い file の行だけを足す。既に在る行は 1 字も触らない。

    作り直す形 (readme_text) は、手で足した注を消した (2026-12-23・統合: 701 の「台帳照合だが…」・801 / 802 の反例の注・809 の
    「PR が来なかった」の行が、局所照合の束の README の commit で消えた)。表が無い README (初めての束) は readme_text で作る。
    新しい行は、名の順でそれより後の最初の file の行の前へ差し込む (file の名で始まらない行 —— 「（file 無し）」など —— は動かさない)。
    末の「表は最後に束ねた日 (…) の値」の日付だけは直す。

    >>> old = ("# t\n\n- [`C.md`](C.md) —— 手の注つき。\n\n| file | 題 | 出所 |\n| :-- | :-- | :-- |\n| 001-a.md | 1. 題（手の注） | 前の束 |\n"
    ...        "| 003-c.md | 3. 題 | PR 9 |\n| （file 無し） | 809. PR が来なかった | — |\n\n表は最後に束ねた日 (2026-12-22) の値。権威は dir の中身 (`ls`)。\n")
    >>> new = merge_readme(old, [("001-a.md", "1. 題", "PR 5"), ("002-b.md", "2. 題", "PR 7"), ("004-d.md", "4. 題", "PR 8")], "2026-12-24",
    ...                    ["- [`C.md`](C.md) —— 作り直した行。", "- [`D.md`](D.md) —— 新しい行。"])
    >>> print(new)
    # t
    <BLANKLINE>
    - [`C.md`](C.md) —— 手の注つき。
    <BLANKLINE>
    - [`D.md`](D.md) —— 新しい行。
    <BLANKLINE>
    | file | 題 | 出所 |
    | :-- | :-- | :-- |
    | 001-a.md | 1. 題（手の注） | 前の束 |
    | 002-b.md | 2. 題 | PR 7 |
    | 003-c.md | 3. 題 | PR 9 |
    | （file 無し） | 809. PR が来なかった | — |
    | 004-d.md | 4. 題 | PR 8 |
    <BLANKLINE>
    表は最後に束ねた日 (2026-12-24) の値。権威は dir の中身 (`ls`)。
    <BLANKLINE>
    >>> merge_readme("# 表の無い README\n", [("001-a.md", "1. 題", "PR 5")], "2026-12-24").startswith("# acd-1.7-trials")
    True
    """
    head = "| file | 題 | 出所 |\n| :-- | :-- | :-- |\n"
    if head not in old:
        return readme_text(rows, date, sides)
    top, rest = old.split(head, 1)
    lines = rest.split("\n")
    end = next((i for i, ln in enumerate(lines) if not ln.startswith("|")), len(lines))
    table, tail = lines[:end], lines[end:]
    have = {m.group(1) for ln in table if (m := re.match(r"\| (\S+\.md) \|", ln))}
    for name, title, src in sorted(rows):
        if name in have:
            continue
        at = next((i for i, ln in enumerate(table) if (m := re.match(r"\| (\S+\.md) \|", ln)) and m.group(1) > name), len(table))
        table.insert(at, f"| {name} | {title} | {src} |")
    linked = set(re.findall(r"(?m)^- \[`([^`/]+\.md)`\]", top))
    add = [ln for ln in sides if (m := re.match(r"- \[`([^`/]+\.md)`\]", ln)) and m.group(1) not in linked]
    if add:
        top = top.rstrip("\n") + "\n" + "".join(f"\n{ln}\n" for ln in add) + "\n"
    out = top + head + "\n".join(table + tail)
    return re.sub(r"表は最後に束ねた日 \(\d{4}-\d{2}-\d{2}\) の値", f"表は最後に束ねた日 ({date}) の値", out)


def sweep_what(rel: str, author: str = "") -> str:
    """下の階の file と道具の、写しの「What」の 1 文 (束が運んだ file のうち、出した AI が写しを付けなかったもの)。

    author は file が名乗る作成した AI の名 (`_lib_authoring_ai.authoring_ai`)。2026-12-24 までは「Codex の」と決め打ちで、
    Muse や Duet の file でも Codex と書いた。file が名乗らないときは、名が無いことをそのまま書く (Check 98b が拾う)。

    >>> sweep_what("docs/architecture/acd-1.7-trials/reading-shift/QZ17-0011.json", "OpenAI Codex")
    '作成: OpenAI Codex。記録 (reading-shift/ の 1 件・json)。形を変えずに受けた。読み方は dir の README と、同じ波の道具が持つ。'
    >>> sweep_what("docs/architecture/acd-1.7-trials/check_quote_options.py", "OpenAI Codex")
    '作成: OpenAI Codex。道具 (check_quote_options.py)。同じ dir の記録を読んで照らす。repo の Check は呼ばない —— 回すときは `python3 -I` で。'
    >>> sweep_what("docs/architecture/acd-1.7-trials/cq17-review/notes.md", "Claude Duet")
    '作成: Claude Duet。記録 (cq17-review/ の 1 件・md)。形を変えずに受けた。読み方は dir の README と、同じ波の道具が持つ。'
    >>> sweep_what("docs/architecture/acd-1.7-trials/effects/E001.json")
    '作成した者は file に書かれていない (束の PR の本文を見る)。記録 (effects/ の 1 件・json)。形を変えずに受けた。読み方は dir の README と、同じ波の道具が持つ。'
    """
    head = f"作成: {author}。" if author else "作成した者は file に書かれていない (束の PR の本文を見る)。"
    inner = rel[len(D) + 1:]
    if inner.endswith(".py"):
        return f"{head}道具 ({inner})。同じ dir の記録を読んで照らす。repo の Check は呼ばない —— 回すときは `python3 -I` で。"
    sub, _sep, name = inner.rpartition("/")
    return f"{head}記録 ({sub + '/' if sub else ''} の 1 件・{name.rsplit('.', 1)[-1]})。形を変えずに受けた。読み方は dir の README と、同じ波の道具が持つ。"


def sweep_mirrors(date: str) -> list[str]:
    """dir の全部の file (下の階を含む・.py や .json も) のうち、docs/files の写しの無いものだけに写しを作る。作った写しの path を返す。

    2026-12-24 (統合の指摘): 道具は dir の直下の *.md の写しだけを作っていた。Codex が写しを付けなかった波 (QZ の記録 10 本と
    check_quote_options.py) で、束の CI が docs の写しの Check で赤くなり、統合が手で足した。既に在る写しは触らない。"""
    made = []
    for path in sorted((ROOT / D).rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        rel = str(path.relative_to(ROOT))
        mirror = ROOT / "docs" / "files" / (rel + ".md")
        if mirror.exists() or rel == f"{D}/README.md":  # README の写しは、下で専用の文で作る
            continue
        mirror.parent.mkdir(parents=True, exist_ok=True)
        author = authoring_ai(path.read_text(encoding="utf-8", errors="replace"))  # file が名乗る名 (無ければ空 → 98b が拾う)
        mirror.write_text(mirror_text(rel, sweep_what(rel, author), date), encoding="utf-8")
        made.append(str(mirror.relative_to(ROOT)))
    return made


def spans(text: str, draft: str) -> list[tuple[int, int]]:
    r"""案の「前 *"…"*」の、草案 (空白と ’ を均す) の中の位置。草案に無いか 2 回以上在る句は位置にしない (重なりを言えない)。

    >>> spans('前 *"b  c"* → 後 *"x"*; 前 *"zz"* → 後 *"y"*', "a b c d")
    [(2, 5)]
    """
    def norm(x):
        return " ".join(x.replace("\u2019", "'").split())
    d, out = norm(draft), []
    for q in re.findall(r'前 \*"(.+?)"\*', text):
        q = norm(q)
        i = d.find(q)
        if i >= 0 and d.find(q, i + 1) < 0:
            out.append((i, i + len(q)))
    return out


def overlaps(new: dict[str, str], old: dict[str, str], draft: str) -> dict[str, list[str]]:
    r"""束の各案について、「前」の範囲が重なる案の番号と型 (中 = 相手の「前」の中に入る・包 = 相手を包む・一部)。
    相手は main に在る案 (old) と束の中の別の案 (new)。自己申告の「重ならない」を写さず、この列を表に出す (議題 137・統合の条件
    2026-12-21: Codex の 84 本の申告「初回 100 案と重ならない」は、採掘の照らしで 47 本が成り立たなかった)。

    >>> d = "one two three four five six"
    >>> r = overlaps({"101-a.md": '前 *"two three"*', "102-b.md": '前 *"five six"*'}, {"001-x.md": '前 *"one two three four"*'}, d)
    >>> r["101-a.md"], r["102-b.md"]
    (['001 (中)'], [])
    >>> overlaps({"101-a.md": '前 *"two three four five"*', "102-b.md": '前 *"five six"*'}, {}, d)["102-b.md"]
    ['101 (一部)']
    """
    sp = {k: spans(v, draft) for k, v in {**old, **new}.items()}

    def kind(a, b):
        for x in a:
            for y in b:
                if x[0] < y[1] and y[0] < x[1]:
                    return "中" if y[0] <= x[0] and x[1] <= y[1] else "包" if x[0] <= y[0] and y[1] <= x[1] else "一部"
        return None
    out = {}
    for k in new:
        out[k] = [f"{o[:3]} ({kd})" for o in sorted(set(old) | set(new)) if o != k and (kd := kind(sp[k], sp[o]))]
    return out


def stale(pairs: dict[str, tuple[str, str]]) -> list[str]:
    """束の file と元の PR の今の head の blob が違うものの一覧。pairs は path → (束の blob, PR の head の blob)。
    束を作った後に外の AI が元の PR へ push すると、束は古い版を持つ (2026-12-21・採掘: 束 3 の 203・204 は束の 3 分後の push で
    語数と「前」が変わっていた)。元の PR を閉じる前の照らしにも使う。docs/files の写しは束が未採用の文を足すので比べない。

    >>> stale({"a.md": ("1", "1"), "b.md": ("2", "3"), "c.md": ("", "4")})
    ['b.md', 'c.md (束に無い)']
    """
    return [p + ("" if a else " (束に無い)") for p, (a, b) in sorted(pairs.items()) if a != b]


def landed(pairs: dict[str, tuple[str, str]], base: dict[str, str] | None = None) -> str | None:
    """元の PR の file (docs/files の写しを除く) が全部 main に既に在れば、その理由 (束が merge された後で、まだ閉じていない PR)。
    pairs は path → (main の blob・無ければ空, PR の head の blob)。1 つでも main に無ければ None (束ねる)。

    2026-12-21: 束 4 (#10101) の merge の後、閉じの列を待つ元の 22 本を --open がもう一度束ねた (機械層が束 5 として作りかけた)。
    中身が違う file は「束の後の push」なので、閉じる前に --stale で見る。

    >>> landed({"a.md": ("1", "1")}), landed({"a.md": ("1", "2")}), landed({"a.md": ("", "1"), "b.md": ("2", "2")})
    ('main に在る (閉じてよい)', 'main に在るが中身が違う: a.md (束の後の push —— --stale で見る)', None)

    base は path → PR の起点の blob。main の中身が起点と同じなら、main に在る file への本物の直しなので束ねる (2026-12-25: 道具
    check_boundaries.py を直す #17745 を「束の後の push」と読んで飛ばした)。起点に無かった file は、束が入れた物 = 束の後の push。

    >>> landed({"t.py": ("1", "2")}, {"t.py": "1"}), landed({"t.py": ("1", "2")}, {"t.py": ""})
    (None, 'main に在るが中身が違う: t.py (束の後の push —— --stale で見る)')
    """
    if not pairs or any(not a for a, _ in pairs.values()):
        return None
    diff = [k for k, (a, b) in sorted(pairs.items()) if a != b]
    if diff and all((base or {}).get(k) == pairs[k][0] for k in diff):
        return None
    return f"main に在るが中身が違う: {', '.join(diff)} (束の後の push —— --stale で見る)" if diff else "main に在る (閉じてよい)"


def side_line(name: str, n: int | None, note: dict[int, str], old: dict[str, str]) -> str:
    """README の上の段の、番号の無い file の 1 行。この回の --side で置いた Codex の比較表なら出どころを書き、そうでなければ
    いまの README の行を写す (無ければ出どころを決めつけない行)。

    2026-12-21: 本文の FIX-FORMS.md (PR 10129) が dir に入り、次の束で「Codex の比較表を byte のまま置いた」と書かれる形だった
    —— 番号の無い file を全部 Codex の比較表と書いていた。

    >>> side_line("C.md", 9538, {9538: "組 B"}, {})
    '- [`C.md`](C.md) —— Codex の比較表を byte のまま置いた (元の名は README.md・PR 9538)。組 B。採否の物差しは下の各案と同じ。'
    >>> side_line("C.md", None, {}, {"C.md": "- [`C.md`](C.md) —— 前の束の行。"})
    '- [`C.md`](C.md) —— 前の束の行。'
    >>> side_line("FIX-FORMS.md", None, {}, {})
    '- [`FIX-FORMS.md`](FIX-FORMS.md) —— 番号の無い file (案の一覧の表の外・何かはその file の頭を読む)。'
    """
    if n is None:
        return old.get(name) or f"- [`{name}`]({name}) —— 番号の無い file (案の一覧の表の外・何かはその file の頭を読む)。"
    return (f"- [`{name}`]({name}) —— Codex の比較表を byte のまま置いた (元の名は README.md・PR {n})"
            + (f"。{note[n]}" if n in note else "") + "。採否の物差しは下の各案と同じ。")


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
    if argv[:1] == ["--stale"]:  # 束の後に元の PR へ push された file を名指す (PR を名指さなければ dir に収まる開いた PR を全部)
        prs = [int(x) for x in argv[1:]] or open_prs()
        pairs, src = {}, {}
        gone = fetch_heads(prs)
        print("".join(f"head の ref が無い: PR {n}\n" for n in gone), end="")
        prs = [n for n in prs if n not in gone]
        for n in prs:
            for f in paths("diff", "-z", "--name-only", f"HEAD...refs/remotes/pr/{n}"):
                if in_scope(f) and not f.startswith("docs/files/"):
                    pairs[f] = (git("rev-parse", f"HEAD:{f}", check=False).stdout.strip(), git("rev-parse", f"refs/remotes/pr/{n}:{f}").stdout.strip())
                    src[f] = n
        bad = stale(pairs)
        for b in bad:
            print(f"古い: {b} (PR {src[b.split(' ')[0]]})")
        print(f"# 元の PR {len(prs)} 本・file {len(pairs)}・束が古い {len(bad)}")
        return 1 if bad else 0
    if argv == ["--overlap"]:  # HEAD で dir に足された案を、origin/main に在る案・HEAD で足された別の案と照らす
        draft = git("show", "origin/main:LICENSES/ACD-1.6-DRAFT.txt").stdout
        added = paths("diff", "-z", "--name-only", "--diff-filter=A", "origin/main...HEAD", "--", D)
        base = paths("ls-tree", "-z", "--name-only", "origin/main", D + "/")
        pick = lambda fs, ref: {f.split("/")[-1]: git("show", f"{ref}:{f}").stdout for f in fs if re.search(r"/\d{3}-[^/]*\.md$", f)}
        old = pick(base, "origin/main")
        res = overlaps(pick(added, "HEAD"), old, draft)
        print("| file | 「前」の範囲が重なる案 (番号・型 —— 中 / 包 / 一部) |\n| :-- | :-- |")
        for k in sorted(res):
            print(f"| {k} | {'、'.join(res[k]) or '-'} |")
        olds = {k[:3] for k in old}
        print(f"\n# 重なる案を持つ {sum(1 for v in res.values() if v)} / {len(res)} 本"
              f" (main に在る案と重なる {sum(1 for v in res.values() if any(x[:3] in olds for x in v))} 本)")
        return 0
    argv, side, note = parse_args(argv)
    prs = open_prs() if argv == ["--open"] else [int(x) for x in argv]
    prs += [n for n in side if n not in prs]
    if not prs:
        print("STOP: 束ねる PR が無い")
        return 2
    if git("status", "-z", "--porcelain").stdout.strip():
        print("STOP: 作業ツリーが汚れている")
        return 2
    taken, skipped = [], []
    gone = fetch_heads(prs)  # まとめて 1 回 (前は PR ごとに 1 回 —— fetch_commands の docstring)
    skipped += [(n, "head の ref が GitHub に無い (中身は main か元の zip で確かめる)") for n in gone]
    for n in [n for n in prs if n not in gone]:
        if n in side:
            # dir の README.md を作る PR: 中身を byte のまま side[n] へ置き、PR の最初の commit の作者・本文で 1 commit にする
            target = ROOT / D / side[n]
            target.write_bytes(git_bytes("show", f"refs/remotes/pr/{n}:{D}/README.md"))
            first = git("rev-list", "--reverse", f"HEAD..refs/remotes/pr/{n}").stdout.split()[0]
            git("add", str(target.relative_to(ROOT)))
            git("commit", "-q", "-C", first)
            taken.append((n, [str(target.relative_to(ROOT))]))
            continue
        files = paths("diff", "-z", "--name-only", f"HEAD...refs/remotes/pr/{n}")
        if not files or not all(in_scope(f) for f in files):
            skipped.append((n, f"dir の外を触る / 差が無い: {files[:4]}"))
            continue
        blob = lambda ref, f: git("rev-parse", "-q", "--verify", f"{ref}:{f}", check=False).stdout.strip()
        base = git("merge-base", "HEAD", f"refs/remotes/pr/{n}").stdout.strip()
        why = landed({f: (blob("HEAD", f), blob(f"refs/remotes/pr/{n}", f)) for f in files if not f.startswith("docs/files/")},
                     {f: blob(base, f) for f in files})
        if why:
            skipped.append((n, why))
            continue
        commits = git("rev-list", "--reverse", f"HEAD..refs/remotes/pr/{n}").stdout.split()
        # PR ごとに 1 commit にする (作者・日付・本文は PR の最初の commit —— 試案そのものを名乗る —— を -C で保つ)。12-21 の 2 本目は 58 本 × 2 commit で
        #   118 になり、GitHub の rebase merge の上限 (90) を超えた。元の commit の列は元の PR (閉じても残る) が持つ
        r = git("cherry-pick", "--no-commit", *commits, check=False)
        if r.returncode:
            git("cherry-pick", "--abort", check=False)
            git("reset", "-q", "--merge", check=False)
            skipped.append((n, f"cherry-pick が止まった: {r.stderr.strip()[:120]}"))
            continue
        git("commit", "-q", "--allow-empty", "-C", commits[0])
        taken.append((n, files))
    if not taken:  # 0 本でも README を作り直して commit していた (2026-12-21・束 4 の merge の後の --open)
        for n, why in skipped:
            print(f"飛ばした PR {n}: {why}")
        print(f"STOP: 束ねる PR が無い (飛ばした {len(skipped)} 本・閉じてよい {sum('閉じてよい' in w for _, w in skipped)} 本)")
        return 2
    rows, measured = [], []
    src_of = {f: f"PR {n}" for n, fs in taken for f in fs}
    side_names = set(side.values()) | {p.name for p in (ROOT / D).glob("*.md") if not re.match(r"\d", p.name)}
    side_lines = []
    old_readme = (ROOT / D / "README.md").read_text(encoding="utf-8") if (ROOT / D / "README.md").exists() else ""
    old_side = {m.group(1): m.group(0) for m in re.finditer(r"(?m)^- \[`([^`/]+\.md)`\]\(\1\) —— .*$", old_readme)}
    prev_src = old_sources(old_readme)
    for p in sorted((ROOT / D).glob("*.md")):
        if p.name == "README.md":
            continue
        if p.name in side_names:  # 比較表など (番号の無い file): 一覧の表でなく README の上の段で link し、自己申告の照らしに入れない
            rel = str(p.relative_to(ROOT))
            n = next((k for k, v in side.items() if v == p.name), None)
            m = ROOT / "docs" / "files" / (rel + ".md")
            if not m.exists():
                m.write_text(mirror_text(rel, f"Codex の比較表 (元の名は {D}/README.md・PR {n})。各案の file と同じ節の形 (「## N.」) を byte のまま持つ。"
                                         if n else "番号の無い file (案の一覧の表の外)。", date), encoding="utf-8")
            side_lines.append(side_line(p.name, n, note, old_side))
            continue
        rel = str(p.relative_to(ROOT))
        text = p.read_text(encoding="utf-8")
        title = title_of(text, p.stem)
        rows.append((p.name, title, src_of.get(rel, prev_src.get(p.name, "前の束"))))
        m = ROOT / "docs" / "files" / (rel + ".md")
        if not m.exists():
            m.parent.mkdir(parents=True, exist_ok=True)
            m.write_text(mirror_text(rel, f"Codex の比較案「{title}」({src_of.get(rel, '前の束')})。", date), encoding="utf-8")
        elif str(m.relative_to(ROOT)) in src_of:  # Codex が足した写し: 中身は保ち、議題 137 の条件の文だけを足す
            body = m.read_text(encoding="utf-8")
            if ensure_disclaimer(body) != body:
                m.write_text(ensure_disclaimer(body), encoding="utf-8")
        if rel in src_of:
            sec = re.search(r"(?m)^## (\d+)\. ", text)  # 節の番号は file の番号 (043 は「## 43.」) —— 1 とは限らない
            out = subprocess.run([sys.executable, str(ROOT / ".github/scripts/measure_trial_book.py"), rel, "--version", "1.6",
                                  "--select", sec.group(1) if sec else "1"], capture_output=True, text=True, cwd=ROOT)
            measured.append((p.name, self_report(text), tool_report(out.stdout + out.stderr)))
    swept = sweep_mirrors(date)  # 直下の *.md の外 (下の階・道具) の、写しの無い file
    if swept:
        print(f"写しの無かった file に写しを作った: {len(swept)} 個 (例 {swept[0]})")
    readme = ROOT / D / "README.md"
    # 既に在る README は作り直さない (手で足した注を消さない・2026-12-24): 無い file の行だけを足す
    readme.write_text(merge_readme(old_readme, rows, date, side_lines), encoding="utf-8")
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
    bodies = pr_bodies([n for n, _ in taken])
    lines, none = closes_lines(bodies)
    absent = [(n, path) for n in sorted(bodies) for path in named_scripts(bodies[n]) if not (ROOT / path).is_file()]
    print(f"\n# 本文が名指して束の木に無い道具 {len(absent)}" + "".join(f"\n- PR {n}: {path}" for n, path in absent))
    print(f"\n# 束の PR の本文に貼る Closes ({len(lines)} 行・元の PR {len(taken)} 本のうち Closes を持たない {len(none)}: {none})")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

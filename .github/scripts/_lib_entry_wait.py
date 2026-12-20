#!/usr/bin/env python3
"""_lib_entry_wait.py — 手元の full の consistency が、先に始まった consistency の終わりを待ってから回る (opt-in)。

2026-12-20・統合と機械層の合意。同じマシンで consistency が 3 本同時に回り、load が 170 を越えた。各本が自己検査を並列に起こすので、
Check 489 の 60 秒の時間切れで全員の rc が 1 になった (統合の列は #9306 を 2 回止めた)。489 の 60 秒は変えない。時間切れを load で
伸ばすと、確定の日 (1 人で回す) に初めて落ちる遅い道具を、混んだ日に通してしまう。代わりに入口で待つ。

**opt-in**: `check_repository_consistency.py --wait-others`、または環境変数 `CONSISTENCY_WAIT=1` のときだけ待つ。既定では待たない。
consistency を子として何本も起こす道具 (mutation の probe・apply_mutation の対照・safe_merge の木・確定の予行) の子が互いを
待てば、probe が直列になるか上限まで止まる。opt-in なら、それらは今のまま動く。付け忘れたときも、今と同じに戻るだけである。

**待つ相手**: 自分より前に始まった consistency (python の行で、opt-in かどうかと列の子かどうかを問わない) だけを待つ。同時に起きた
2 本が互いを数えて待ち合わない (pgrep の自己一致と同じ型)。いちばん古い 1 本が走り、後から付けた本は順に続く。経過秒は ps の etime の秒の粒度なので、
同じ秒に起きた 2 本は pid の小さい方を先とみなす (pid の小さい方は待たず、大きい方が待つ)。自分と自分の祖先
(zsh -c の殻) は数えない。15 秒ごとに数え直し、30 分で待ちきれなければ待たずに回す (黙って長く止まらない)。
待ちの行には、相手の pid と cwd、待った秒を出す。

**限り**: ps の行の形が変わると数えそこねる。数えそこねは「0 本」に倒れ、待たないだけで、待ちの無い今と同じになる。
待ちは検査ではないので、待ちを無効にしても検査の中身は変わらない。

自己検査: `python3 .github/scripts/_lib_entry_wait.py --self-test` (doctest・Check 489 の表)。
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import time

FLAG = "--wait-others"
TARGET = "check_repository_consistency.py"


def etime_seconds(text: str) -> int:
    """ps の etime (`[[dd-]hh:]mm:ss`) を秒へ。

    >>> etime_seconds("05"), etime_seconds("01:05"), etime_seconds("02:01:05"), etime_seconds("3-02:01:05")
    (5, 65, 7265, 266465)
    """
    days, _, rest = text.strip().rpartition("-")
    secs = 0
    for part in rest.split(":"):
        secs = secs * 60 + int(part)
    return secs + (int(days) * 86400 if days else 0)


def parse_ps(out: str) -> list[tuple[int, int, int, str]]:
    """`ps -Ao pid=,ppid=,etime=,command=` の出力を (pid, ppid, 経過秒, command) へ。形の合わない行は飛ばす。

    >>> parse_ps("  10     1    01:05 /usr/bin/python3 x.py\\nbad line\\n")
    [(10, 1, 65, '/usr/bin/python3 x.py')]
    """
    rows = []
    for line in out.splitlines():
        m = re.match(r"\s*(\d+)\s+(\d+)\s+([\d:-]+)\s+(.*)$", line)
        if m:
            rows.append((int(m.group(1)), int(m.group(2)), etime_seconds(m.group(3)), m.group(4)))
    return rows


def is_consistency(command: str) -> bool:
    """python が consistency を回している行か (`zsh -c "… check_repository_consistency.py …"` の殻は数えない)。

    >>> is_consistency("/opt/homebrew/.../Python .github/scripts/check_repository_consistency.py")
    True
    >>> is_consistency("/bin/zsh -c python3 .github/scripts/check_repository_consistency.py"), is_consistency("python3 other.py")
    (False, False)
    """
    first = os.path.basename(command.split()[0]) if command.split() else ""
    return TARGET in command and re.match(r"(?i)python", first) is not None


def ancestors(pid: int, rows: list[tuple[int, int, int, str]]) -> set[int]:
    """`pid` の祖先の pid (自分は含まない)。

    >>> sorted(ancestors(30, [(10, 1, 0, "a"), (20, 10, 0, "b"), (30, 20, 0, "c")]))
    [1, 10, 20]
    """
    parent = {p: pp for p, pp, _, _ in rows}
    out: set[int] = set()
    while pid in parent and parent[pid] not in out and parent[pid] != pid:
        pid = parent[pid]
        out.add(pid)
    return out


def older_peers(rows: list[tuple[int, int, int, str]], me: int) -> list[int]:
    """自分より前に始まった consistency の pid (経過秒が自分より長いか、同じで pid が小さい)。自分と祖先は除く。

    >>> rows = [(5, 1, 900, "python3 x/check_repository_consistency.py"),   # 先に始まった別の木
    ...         (7, 1, 100, "python3 y/check_repository_consistency.py"),   # 後に始まった (待たない)
    ...         (8, 1, 300, "python3 z/check_repository_consistency.py"),   # 同時 (pid が自分より小さい → 待つ)
    ...         (3, 1, 999, "python3 p/check_repository_consistency.py"),   # 自分を起こした親 (待つと永久に終わらない)
    ...         (9, 3, 300, "/bin/zsh -c python3 check_repository_consistency.py"),
    ...         (20, 9, 300, "python3 me/check_repository_consistency.py"),
    ...         (21, 1, 300, "python3 w/check_repository_consistency.py")]  # 同時で pid が大きい (待たない)
    >>> older_peers(rows, 20)
    [5, 8]
    >>> older_peers(rows, 5), older_peers(rows, 3)
    ([3], [])
    """
    mine = {p: e for p, _, e, _ in rows}.get(me)
    if mine is None:
        return []
    skip = ancestors(me, rows) | {me}
    return sorted(p for p, _, e, c in rows
                  if p not in skip and is_consistency(c) and (e > mine or (e == mine and p < me)))


def _ps() -> list[tuple[int, int, int, str]]:
    try:
        out = subprocess.run(["ps", "-Ao", "pid=,ppid=,etime=,command="], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    return parse_ps(out)


def _cwd(pid: int) -> str:
    try:
        out = subprocess.run(["lsof", "-a", "-p", str(pid), "-d", "cwd", "-Fn"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return "?"
    return next((line[1:] for line in out.splitlines() if line.startswith("n")), "?")


def wait_others(argv: list[str], env=None, me: int | None = None, poll: float = 15, limit: float = 1800,
                rows=_ps, cwd=_cwd, sleep=time.sleep, clock=time.monotonic, out=print) -> list[str]:
    """opt-in なら、先に始まった consistency が無くなるまで待つ。`FLAG` を除いた argv を返す。

    時計は sleep の分だけ進む偽物で見る。先に始まった相手が居なければ、何も出さずに flag を除いた argv を返す:

    >>> now = [0.0]; tick = lambda s: now.__setitem__(0, now[0] + s); clock = lambda: now[0]
    >>> lines = []
    >>> wait_others(["c.py", "--wait-others", "x"], {}, me=20, rows=lambda: [], cwd=lambda p: "/w",
    ...             sleep=tick, clock=clock, out=lines.append) == ["c.py", "x"], lines
    (True, [])

    相手 5 が 2 回数えられ、3 回目で居なくなる (15 秒ごとに 2 回待つ):

    >>> calls = iter([[5], [5], []]); lines = []; now[0] = 0.0
    >>> _ = _wait(20, poll=15, limit=1800, older=lambda: next(calls), cwd=lambda p: "/w", sleep=tick, clock=clock, out=lines.append)
    >>> lines
    ['入口の待ち: 先に始まった consistency 1 本を待つ (pid 5 cwd /w)', '入口で 30 秒待った (待ち始めに他 1 本)']

    上限で待ちきれなければ、待たずに回すと言う:

    >>> lines = []; now[0] = 0.0
    >>> _ = _wait(20, poll=15, limit=1800, older=lambda: [5], cwd=lambda p: "/w", sleep=tick, clock=clock, out=lines.append)
    >>> lines[-1]
    '入口の待ち: 1800 秒で待ちきれず、待たずに回す (残り 1 本: pid 5)'

    opt-in でなければ ps も見ない:

    >>> wait_others(["c.py"], {}, rows=lambda: 1 / 0) == ["c.py"]
    True
    """
    env = os.environ if env is None else env
    want = FLAG in argv or env.get("CONSISTENCY_WAIT") == "1"
    rest = [a for a in argv if a != FLAG]
    if not want:
        return rest
    me = os.getpid() if me is None else me
    _wait(me, poll, limit, lambda: older_peers(rows(), me), cwd, sleep, clock, out)
    return rest


def _wait(me: int, poll: float, limit: float, older, cwd, sleep, clock, out) -> float:
    start = clock()
    first = older()
    if not first:
        return 0.0
    out(f"入口の待ち: 先に始まった consistency {len(first)} 本を待つ ("
        + "・".join(f"pid {p} cwd {cwd(p)}" for p in first) + ")")
    left = first
    while left:
        waited = clock() - start
        if waited >= limit:
            out(f"入口の待ち: {int(limit)} 秒で待ちきれず、待たずに回す (残り {len(left)} 本: "
                + "・".join(f"pid {p}" for p in left) + ")")
            return waited
        sleep(poll)
        left = older()
    waited = clock() - start
    out(f"入口で {int(waited)} 秒待った (待ち始めに他 {len(first)} 本)")
    return waited


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod()
        print(f"entry-wait self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    print(__doc__)
    sys.exit(2)

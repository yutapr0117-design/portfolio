"""Mutation runner cancellation: stop child checks before unwinding source restoration.

Signal handlers only record a request. Raising from a signal handler could interrupt
the very write that restores the source. Child waits and verdict boundaries instead
raise ProbeInterrupted at stable points; repeated signals cannot cut cleanup short.
"""
from __future__ import annotations

import os
from pathlib import Path
import signal
import subprocess
import time


_requested: int | None = None


class ProbeInterrupted(BaseException):
    """Cancellation is not a failed test and must not become a caught mutation."""

    def __init__(self, signum: int):
        self.signum = signum


def check_interrupted() -> None:
    if _requested is not None:
        raise ProbeInterrupted(_requested)


def _proc_state(pid: int) -> tuple[int, int, str] | None:
    """Linux parent / start-time / state; start-time prevents signalling a reused PID."""
    try:
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return int(fields[1]), int(fields[19]), fields[0]
    except (FileNotFoundError, ProcessLookupError, PermissionError, ValueError, IndexError):
        return None


def _descendants(parent: int) -> dict[int, int]:
    # Playwright starts browsers / web servers in separate process groups. Keep
    # their identities before terminating the parent that would otherwise orphan them.
    states = {}
    for path in Path("/proc").glob("[0-9]*"):
        state = _proc_state(int(path.name))
        if state is not None:
            states[int(path.name)] = state
    found = {parent: states[parent][1]} if parent in states else {}
    parents = {parent}
    while True:
        children = {pid for pid, (ppid, _, _) in states.items() if ppid in parents and pid not in parents}
        if not children:
            return found
        found.update({pid: states[pid][1] for pid in children})
        parents.update(children)


def _live(known: dict[int, int]) -> list[int]:
    return [pid for pid, started in known.items()
            if (state := _proc_state(pid)) is not None and state[1] == started and state[2] != "Z"]


def _signal_pid(pid: int, sig: int) -> None:
    try:
        os.kill(pid, sig)
    except ProcessLookupError:
        pass


KILLED_EXIT_WAIT = 15.0  # SIGKILL を送った子が消えるのを待つ上限 (秒)・2026-12-03 に 5 → 15 (下の注)


def _stop_child(proc: subprocess.Popen) -> None:
    known = _descendants(proc.pid)
    if os.name == "posix":
        try:
            os.killpg(proc.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    elif proc.poll() is None:
        proc.terminate()
    for pid in _live(known):
        _signal_pid(pid, signal.SIGTERM)
    deadline = time.monotonic() + 1.0
    while _live(known) and time.monotonic() < deadline:
        known.update(_descendants(proc.pid))
        time.sleep(0.02)
    if os.name == "posix":
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    elif proc.poll() is None:
        proc.kill()
    for pid in _live(known):
        _signal_pid(pid, signal.SIGKILL)
    # Reap the direct child and drain its pipes before the caller restores source.
    proc.communicate(timeout=5)
    # SIGKILL の後は子が必ず消える段なので、待ちを長くしても「止まらないのに戻す」側へは倒れない (2026-12-03・統合の観測:
    #   CI の run 47046347886 で 8 件中 1 件が 1.0 秒の内に消えきらず "did not stop" になった。混んだ runner の揺れ)。
    #   止まらなかったと判定する条件は変えない
    #   2026-12-03 (ドシエの観測・run 47129055433・gate / SIGTERM): 5 秒でも "did not stop" で落ち、自己検査が直後に見たときには
    #   子は消えていた (children_alive False)。待ちの間に生きている子へ SIGKILL を送り直す。上限も 15 秒へ。
    #   2026-12-03 (run 47134672404・e2e / SIGINT・文に出した pid:state が「3028:?」): 生きていると数えた直後に同じ pid の
    #   /proc が読めない。終了処理の途中のプロセスは /proc/<pid>/stat の読みが一瞬 ESRCH で失敗しうる (_proc_state は None =
    #   居ない と読む) —— 1 回の読みで「止まった」と待ちを抜け、次の読みで終了処理中の状態 (R / D) を「生きている」と数え、
    #   その次には刈り取られて消える。1 回の読みで決めず、続けて 3 回 (20ms おき) 同じ結果のときだけ決める
    deadline = time.monotonic() + KILLED_EXIT_WAIT
    if _settled(known, deadline):
        return
    alive = _live(known)
    raise RuntimeError("interrupted checker children did not stop; probe has no verdict "
                       f"(pid:state:ppid {', '.join(_describe(pid) for pid in alive) or '-'} after {KILLED_EXIT_WAIT:.0f}s)")


STABLE_READS = 3  # 止まった / 止まらないを決めるのに要る、続けて同じ結果の読みの数


def _settled(known: dict[int, int], deadline: float) -> bool:
    """known の全部が消えた (続けて STABLE_READS 回 _live が空) なら True。deadline までに決まらず、最後に続けて
    STABLE_READS 回生きていると読めたら False。途中で生きている子には SIGKILL を送り直す。"""
    empty = alive_run = 0
    recent: list[bool] = []
    while True:
        alive = _live(known)
        empty, alive_run = (empty + 1, 0) if not alive else (0, alive_run + 1)
        recent = (recent + [bool(alive)])[-STABLE_READS:]
        if empty >= STABLE_READS:
            return True
        if alive_run >= STABLE_READS and time.monotonic() >= deadline:
            return False
        if time.monotonic() >= deadline + 2.0:   # 読みがちらつき続ける形でも止まる。直近のどれかで生きていれば止まらないと読む (安全側)
            return not any(recent)
        for pid in alive:
            _signal_pid(pid, signal.SIGKILL)
        time.sleep(0.02)


def _describe(pid: int) -> str:
    state = _proc_state(pid)
    return f"{pid}:{state[2]}:{state[0]}" if state else f"{pid}:?:?"


def run_command(args, *, cwd=None, env=None):
    """subprocess.run's captured-output form, with cooperative cancellation."""
    check_interrupted()
    with subprocess.Popen(args, cwd=cwd, env=env, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True,
                          start_new_session=os.name == "posix") as proc:
        try:
            while True:
                check_interrupted()
                try:
                    stdout, stderr = proc.communicate(timeout=0.1)
                    check_interrupted()
                    return subprocess.CompletedProcess(args, proc.returncode, stdout, stderr)
                except subprocess.TimeoutExpired:
                    continue
        except BaseException:
            _stop_child(proc)
            raise


def run_probe(entry) -> int:
    """Install handlers only around a CLI run, then restore the caller's handlers."""
    global _requested
    prior_request = _requested
    _requested = None
    signals = (signal.SIGINT, signal.SIGTERM)
    previous = {sig: signal.getsignal(sig) for sig in signals}

    def request(signum, _frame):
        global _requested
        if _requested is None:
            _requested = signum

    try:
        for sig in signals:
            signal.signal(sig, request)
        result = entry()
        check_interrupted()
        return result
    except ProbeInterrupted as exc:
        print(f"INTERRUPTED: {signal.Signals(exc.signum).name}; child checks stopped and mutation cleanup completed. No probe verdict.")
        return 128 + exc.signum
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        _requested = prior_request

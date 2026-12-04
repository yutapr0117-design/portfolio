"""Actual-CLI cancellation controls in a temporary repository; never mutates project files.

Usage: python3 .github/scripts/mutation_interrupt_selftest.py --self-test
The checker and npx are fixtures. The production mutation runner is copied unmodified.
"""
from __future__ import annotations
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ORIGINAL = "anchor — unchanged source\n"
CHECKER = r'''#!/usr/bin/env python3
from pathlib import Path
import os, signal, subprocess, sys, time
root = Path(os.environ["PROBE_FIXTURE"])
mutated = (root / "source.txt").read_text().startswith("changed ")
if not mutated and os.environ.get("INTERRUPT_BASELINE") != "1":
    print("Repository consistency check passed — all invariants hold.")
    sys.exit(0)
if os.environ.get("NORMAL") == "1":
    print("REPOSITORY CONSISTENCY CHECK FAILED — 1 error(s):")
    print("  ::error::Check 398: fixture mutation detected")
    sys.exit(1)
child = subprocess.Popen([sys.executable, str(root / "descendant.py")], start_new_session=True)
while not (root / "descendant.ready").exists():
    time.sleep(0.01)
# 一時 file に書いてから rename する (2026-12-04・run 47282040377): write_text は file を作ってから中身を書くので、読む側が
#   在るが空の瞬間を読み int('') で落ちた
(root / "checker.ready.tmp").write_text(str(os.getpid()))
os.replace(root / "checker.ready.tmp", root / "checker.ready")
while True:
    time.sleep(0.02)
'''
DESCENDANT = r'''
from pathlib import Path
import os, signal, time
root = Path(os.environ["PROBE_FIXTURE"])
signal.signal(signal.SIGTERM, signal.SIG_IGN)
signal.signal(signal.SIGINT, signal.SIG_IGN)
(root / "descendant.ready.tmp").write_text(str(os.getpid()))
os.replace(root / "descendant.ready.tmp", root / "descendant.ready")
was_mutated = (root / "source.txt").read_text().startswith("changed ")
while True:
    if was_mutated and not (root / "source.txt").read_text().startswith("changed "):
        (root / "restored_while_child_running").write_text("bad order")
    time.sleep(0.01)
'''

def live(pid):
    try:
        return Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except FileNotFoundError:
        return False

def _ready(path) -> bool:
    """在り、中身が pid (数字) まで書かれている (在るが空の瞬間を ready と読まない)。"""
    try:
        return path.read_text().strip().isdigit()
    except FileNotFoundError:
        return False


def wait_for(path, proc):
    deadline = time.monotonic() + 8
    while not _ready(path):
        if proc.poll() is not None or time.monotonic() > deadline:
            raise AssertionError("fixture child did not become ready")
        time.sleep(0.01)

def settle_controls() -> list[str]:
    """_settled が 1 回の読みで決めないこと (2026-12-03・run 47134672404 の「3028:?」)。/proc を使わず、_live の読みの列を
    差し替えて当てる (どの OS でも走る)。終了処理中の ESRCH の一瞬の空・刈り取りの前の一瞬の生存を、止まった / 止まらないと読まない。"""
    import importlib.util
    from unittest.mock import patch
    spec = importlib.util.spec_from_file_location("_lib_mutation_interrupt_probe", Path(__file__).with_name("_lib_mutation_interrupt.py"))
    lib = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    A, E = [101], []
    cases = [
        ("消えた", [E, E, E], True),
        ("一瞬の空の後に終了処理中が見え、消えた", [A, E, A, E, E, E], True),
        ("ずっと生きている", [A] * 400, False),
        ("一瞬の空を挟んで生きている", ([A, A, E] * 200), False),
    ]
    errors = []
    for name, reads, want in cases:
        seq = iter(reads + [reads[-1]] * 1000)
        clock = iter(i * 0.05 for i in range(100000))
        with patch.object(lib, "_live", lambda known: next(seq)), patch.object(lib, "_signal_pid", lambda pid, sig: None), \
                patch.object(lib.time, "sleep", lambda s: None), patch.object(lib.time, "monotonic", lambda: next(clock)):
            got = lib._settled({101: 1}, 5.0)
        if got != want:
            errors.append(f"{name}: {got} (want {want})")
    return errors


def case(probe, mode, signum=None, repeat=False, baseline=False):
    with tempfile.TemporaryDirectory(prefix="mutation-interrupt-") as directory:
        root = Path(directory)
        scripts = root / ".github/scripts"
        scripts.mkdir(parents=True)
        shutil.copy2(probe, scripts / "mutation_probe.py")
        helper = probe.with_name("_lib_mutation_interrupt.py")
        if helper.exists():
            shutil.copy2(helper, scripts / helper.name)
        (scripts / "mutation_samples_common.py").write_text(
            "def apply_mutation(m, text):\n    return text.replace(m['find'], m['replace'], 1) if m['find'] in text else None\n")
        (scripts / "mutation_samples.py").write_text(
            "from pathlib import Path\nROOT=Path(__file__).resolve().parents[2]\n"
            "MUTATIONS=[dict(name='Check 398: fixture', file=ROOT/'source.txt', find='anchor', replace='changed')]\n"
            "E2E_MUTATIONS=[dict(name='behavior: fixture', file=ROOT/'source.txt', find='anchor', replace='changed', test='fixture')]\n")
        (scripts / "check_repository_consistency.py").write_text(CHECKER)
        (root / "source.txt").write_text(ORIGINAL)
        (root / "descendant.py").write_text(DESCENDANT)
        (root / "bin").mkdir()
        npx = root / "bin/npx"
        npx.write_text(CHECKER)
        npx.chmod(0o755)
        env = {**os.environ, "PROBE_FIXTURE": str(root), "PATH": str(root / "bin") + os.pathsep + os.environ["PATH"],
               "PYTHONDONTWRITEBYTECODE": "1"}
        if signum is None:
            env["NORMAL"] = "1"
        if baseline:
            env["INTERRUPT_BASELINE"] = "1"
        args = [sys.executable, "-u", str(scripts / "mutation_probe.py")]
        if mode == "e2e":
            args.append("--e2e")
        proc = subprocess.Popen(args, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, start_new_session=True)
        pids = []
        try:
            if signum is not None:
                wait_for(root / "checker.ready", proc)
                pids = [int((root / name).read_text()) for name in ("checker.ready", "descendant.ready")]
                os.kill(proc.pid, signum)
                if repeat:
                    time.sleep(0.05)
                    if proc.poll() is None:
                        os.kill(proc.pid, signum)
            out, err = proc.communicate(timeout=40)  # 子の停止の待ち (TERM 1 秒 + KILL 後の上限 15 秒) より十分長く
            time.sleep(0.03)
            restored = (root / "source.txt").read_text() == ORIGINAL
            remaining = [pid for pid in pids if live(pid)]
            bad_order = (root / "restored_while_child_running").exists()
            healthy = "Net is healthy" in out
            expected_rc = 128 + signum if signum is not None else 0
            ok = proc.returncode == expected_rc and restored and not remaining and not bad_order
            ok = ok and (healthy if signum is None else (not healthy and "INTERRUPTED:" in out and not err))
            return {"mode": mode, "signal": signal.Signals(signum).name if signum else None,
                    "repeat": repeat, "baseline": baseline, "exit": proc.returncode,
                    "restored": restored, "children_alive": bool(remaining), "restored_before_stop": bad_order,
                    "healthy": healthy, "ok": ok, "stdout": out, "stderr": err}
        finally:
            for pid in [*pids, proc.pid]:
                try:
                    os.killpg(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            proc.wait(timeout=5)

def all_cases(probe):
    return [case(probe, mode, sig) for mode in ("gate", "e2e") for sig in (None, signal.SIGTERM, signal.SIGINT)] + [
        case(probe, "gate", signal.SIGTERM, repeat=True),
        case(probe, "gate", signal.SIGTERM, baseline=True),
    ]

if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] != ["--self-test"]:
        print(__doc__)
        sys.exit(2)
    settle_errors = settle_controls()
    for error in settle_errors:
        print(f"FAIL: settle {error}")
    if settle_errors:
        print(f"self-test: 0 passed / {len(settle_errors)} settle controls")
        sys.exit(1)
    if not sys.platform.startswith("linux"):
        # 切り離した子の停止は /proc の親子・開始時刻で確かめる (_lib_mutation_interrupt)。macOS などでは測れないので、
        #   通ったとは言わずに skip と書いて rc 0 で終える (Check 489 の正規表現が skip の文も受ける)。Linux の CI では必ず回る
        print("self-test: skipped (Linux /proc が無い OS では切り離した子の停止を確かめられない)")
        sys.exit(0)
    if not Path("/proc/self/stat").exists():
        print("self-test requires Linux /proc to verify detached child termination")
        sys.exit(1)
    results = all_cases(Path(__file__).with_name("mutation_probe.py"))
    for result in results:
        if not result["ok"]:
            # 落ちた件の要点を先に 1 行で出す (2026-12-03・統合の観測: dict は Check 489 の出力で 200 字に切られ、stderr の
            #   末尾 = 終了コード 1 の理由 (止めの段の RuntimeError か、communicate の時間切れか) を読めなかった)
            tail = lambda text: (text or "").strip().splitlines()[-1][:160] if (text or "").strip() else ""
            # Check 489 は 1 行を 200 字で切るので、終了コードと stderr の末尾を先に置く
            print(f"FAIL: {result['mode']} {result['signal']} exit={result['exit']} | stderr: {tail(result['stderr'])[:100]} "
                  f"| stdout: {tail(result['stdout'])[:60]} | repeat={result['repeat']} baseline={result['baseline']} "
                  f"restored={result['restored']} children_alive={result['children_alive']} "
                  f"restored_before_stop={result['restored_before_stop']}")
            print("FAIL (full):", result)
    failures = sum(not result["ok"] for result in results)
    print(f"self-test: {len(results) - failures} passed / {len(results)} cancellation controls")
    sys.exit(bool(failures))

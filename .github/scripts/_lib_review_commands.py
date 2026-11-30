"""審査者向け検証コマンドの結果を、件数だけでなく完了状態と照合する。"""
from __future__ import annotations


def command_result_problem(returncode: int, stdout: str, stderr: str,
                           expected: int, checksums: bool = False) -> str | None:
    r"""472c: grep の未一致 (rc=1・0 件) は正常。digest の一部成功は全体の成功ではない。

    >>> command_result_problem(1, '0\n', '', 0) is None
    True
    >>> command_result_problem(0, '16\n', '', 16) is None
    True
    >>> command_result_problem(0, 'a: OK\nb: OK\n', '', 2, True) is None
    True
    >>> command_result_problem(2, '16\n', '', 16) is not None
    True
    >>> command_result_problem(-15, '16\n', '', 16) is not None
    True
    >>> command_result_problem(1, '1\n', '', 1) is not None
    True
    >>> command_result_problem(0, '16\n', 'read error', 16) is not None
    True
    >>> command_result_problem(1, 'a: OK\nb: FAILED\n', '', 1, True) is not None
    True
    >>> command_result_problem(0, 'a: OK\nb: FAILED\n', '', 1, True) is not None
    True
    >>> command_result_problem(0, 'a: OK\n', 'one file could not be read', 1, True) is not None
    True
    >>> command_result_problem(0, 'a: OK\na: OK\n', '', 1, True) is not None
    True
    >>> command_result_problem(0, '15\n', '', 16) is not None
    True
    """
    # rc=1 は grep -c の未一致だけで正当。shasum の rc=1 は一部の失敗を含む。
    no_matches = not checksums and expected == 0 and stdout.strip() == '0'
    if returncode != 0 and not (returncode == 1 and no_matches):
        return f"検証コマンドが終了 {returncode} (期待値を出しても完了の証拠にしない)"
    if stderr.strip():
        return f"検証コマンドが診断を出した: {stderr.strip()[:160]!r}"
    if not checksums:
        return None if stdout.strip() == str(expected) else f"期待 {expected} / 実行 {stdout.strip()!r}"
    lines = [line.rstrip() for line in stdout.splitlines() if line.strip()]
    bad = [line for line in lines if not line.endswith(': OK')]
    if bad:
        return f"digest の検証が OK 以外を出した: {bad[0][:160]!r}"
    if len(lines) != expected:
        return f"期待 {expected}× OK / 実行 {len(lines)}× OK"
    return None

"""審査者向け検証コマンドの結果を、件数だけでなく完了状態と照合する。"""
from __future__ import annotations


def _completion_problem(returncode: int, stderr: str,
                        allowed_returncodes: tuple[int, ...] = (0,)) -> str | None:
    if returncode not in allowed_returncodes:
        return f"検証コマンドが終了 {returncode} (期待値を出しても完了の証拠にしない)"
    if stderr.strip():
        return f"検証コマンドが診断を出した: {stderr.strip()[:160]!r}"
    return None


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
    problem = _completion_problem(returncode, stderr, (0, 1) if no_matches else (0,))
    if problem:
        return problem
    if not checksums:
        return None if stdout.strip() == str(expected) else f"期待 {expected} / 実行 {stdout.strip()!r}"
    lines = [line.rstrip() for line in stdout.splitlines() if line.strip()]
    bad = [line for line in lines if not line.endswith(': OK')]
    if bad:
        return f"digest の検証が OK 以外を出した: {bad[0][:160]!r}"
    if len(lines) != expected:
        return f"期待 {expected}× OK / 実行 {len(lines)}× OK"
    return None


def sha256_result_problem(returncode: int, stdout: str, stderr: str,
                          expected: str) -> str | None:
    r"""472p: stdin の digest 1 行と、shell から返った完了状態を照らす。

    >>> h = 'a' * 64
    >>> sha256_result_problem(0, h + '  -\n', '', h) is None
    True
    >>> sha256_result_problem(0, h + ' *-\n', '', h) is None
    True
    >>> sha256_result_problem(0, h + '  -\r\n', '', h) is None
    True
    >>> sha256_result_problem(2, h + '  -\n', '', h) is not None
    True
    >>> sha256_result_problem(-15, h + '  -\n', '', h) is not None
    True
    >>> sha256_result_problem(0, h + '  -\n', 'sed: read error', h) is not None
    True
    >>> sha256_result_problem(0, h + '  -\nFAILED\n', '', h) is not None
    True
    >>> sha256_result_problem(0, h + '  -\n' + h + '  -\n', '', h) is not None
    True
    >>> sha256_result_problem(0, '', '', h) is not None
    True
    >>> sha256_result_problem(0, h + '  other.txt\n', '', h) is not None
    True
    >>> sha256_result_problem(0, h[:-1] + '  -\n', '', h) is not None
    True
    >>> sha256_result_problem(0, 'b' * 64 + '  -\n', '', h) is not None
    True
    """
    import re

    problem = _completion_problem(returncode, stderr)
    if problem:
        return problem
    match = re.fullmatch(r'([0-9a-f]{64}) [ *]-\r?\n?', stdout)
    if not match:
        return f"stdin の SHA-256 1 行を読めない: {stdout[:160]!r}"
    if match.group(1) != expected:
        return f"期待 SHA-256 {expected[:12]}… / 実行 {match.group(1)[:12]}…"
    return None

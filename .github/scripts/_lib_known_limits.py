r"""確定の日の開示の一覧 `LICENSES/ACD-<版>.known-limits.md` (議題 115 の決定 A・2026-12-13) と台帳の「残る」行の 1 対 1。

**なぜ在るか**: 議題 115 の A は、確定の日に、台帳 (`ACD-<版>-LEGAL-HOLES*.md`) の残る行 (政策で残す・語で閉じない) を全部、英語の一覧に
1 行ずつ載せると決めた (確定の日に開いている行が 0 でも「開いている 0」と言うだけにしない)。44 行の載せ漏れは行の数に出ないので、LH の番号の
1 対 1 で照らす。一覧の下書きは repo の外 (ドシエ) に在るので、**確定の手順の中でだけ必須にする** —— 確定の道具は一覧が無いか 1 対 1 でなければ
止め (予行は知らせるだけ)、ふだんの consistency (Check 510) は、一覧が無いことを OK の文で名指し (黙らない)、在れば外れを ADVISORY で出す。

    python3 .github/scripts/_lib_known_limits.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def limits_path(licenses: Path, version: str) -> Path:
    return licenses / f"ACD-{version}.known-limits.md"


def remaining_ids(ledger: str) -> list[str]:
    r"""台帳の「残る」行の LH の番号 (番号順)。

    >>> h = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    >>> r = lambda n, s: f"| LH-{n} | L1 | 1.1 | x | y | 全般 | — | — | {s} |\n"
    >>> remaining_ids(h + r(3, "残る（政策で残す）") + r(1, "閉じた（効果が 1 つに決まる）") + r(2, "残る（語で閉じない）"))
    ['LH-2', 'LH-3']
    """
    from _lib_legal_holes import rows
    ids = {r["LH"] for r in rows(ledger) if "_bad" not in r and r["状態"].startswith("残る")}
    return sorted(ids, key=lambda x: int(x[3:]))


def problems(licenses: Path, version: str, required: bool) -> tuple[list[str], str]:
    r"""(外れ, 状態の文)。台帳の無い版は ([], "台帳が無い")。一覧が無いとき、required なら外れ、そうでなければ状態の文だけ。

    >>> import tempfile
    >>> h = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    >>> r = lambda n, s: f"| LH-{n} | L1 | 1.1 | x | y | 全般 | — | — | {s} |\n"
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "残る（政策で残す）") + r(2, "残る（語で閉じない）") + r(3, "閉じた（x）"))
    ...     a = problems(L, "9.6", required=False)
    ...     b = problems(L, "9.6", required=True)[0]
    ...     _ = limits_path(L, "9.6").write_text("1. *x* — LH-1.\n2. *y* — LH-3 and LH-3.\n")
    ...     c = problems(L, "9.6", required=True)[0]
    ...     _ = (L / "ACD-9.6-DRAFT.txt").write_text("THIS DRAFT HAS BEEN FROZEN AS ACD-9.6\n")
    ...     _ = (L / "ACD-9.7-DRAFT.txt").write_text("ACD-9.7 draft\n")
    ...     e = problems(L, "9.7", required=False)
    >>> e  # 1.7 の作業場は 1.6 の台帳を引き継ぐ (2026-12-22・台帳の形 (i)) —— 「台帳が無い (照らさない)」で黙らない
    ([], '一覧 ACD-9.7.known-limits.md はまだ無い —— 確定の道具は、無いか台帳の残る行 2 と 1 対 1 でなければ止める')
    >>> a
    ([], '一覧 ACD-9.6.known-limits.md はまだ無い —— 確定の道具は、無いか台帳の残る行 2 と 1 対 1 でなければ止める')
    >>> b
    ['確定の日の開示の一覧 ACD-9.6.known-limits.md が無い (台帳の残る行 2 を 1 行ずつ載せる・議題 115 の A)']
    >>> c
    ['ACD-9.6.known-limits.md に載っていない残る行: LH-2', 'ACD-9.6.known-limits.md が名指すのに残る行でない: LH-3', 'ACD-9.6.known-limits.md が 2 度以上名指す: LH-3']
    """
    from _lib_legal_holes import ledger_paths, ledger_text
    if not ledger_paths(licenses, version):
        return [], f"ACD-{version} の台帳が無い (照らさない)"
    rest = remaining_ids(ledger_text(licenses, version))
    path = limits_path(licenses, version)
    if not path.exists():
        if required:
            return [f"確定の日の開示の一覧 {path.name} が無い (台帳の残る行 {len(rest)} を 1 行ずつ載せる・議題 115 の A)"], ""
        return [], f"一覧 {path.name} はまだ無い —— 確定の道具は、無いか台帳の残る行 {len(rest)} と 1 対 1 でなければ止める"
    named = re.findall(r"\bLH-(\d+)\b", path.read_text(encoding="utf-8"))
    names = [f"LH-{n}" for n in named]
    out = []
    miss = [x for x in rest if x not in names]
    extra = sorted({x for x in names if x not in rest}, key=lambda x: int(x[3:]))
    dup = sorted({x for x in names if names.count(x) > 1}, key=lambda x: int(x[3:]))
    if miss:
        out.append(f"{path.name} に載っていない残る行: " + "・".join(miss))
    if extra:
        out.append(f"{path.name} が名指すのに残る行でない: " + "・".join(extra))
    if dup:
        out.append(f"{path.name} が 2 度以上名指す: " + "・".join(dup))
    # 続きの冊に注の在る残る行 (議題 154): 開示の一覧は行から作るので、注だけでは外向きへ流れない。番号を出して読み直させる
    from _lib_legal_holes import ledger_notes
    noted = [f"LH-{n}" for n in ledger_notes(licenses, version)[0] if f"LH-{n}" in rest]
    return out, f"{path.name} は台帳の残る行 {len(rest)} と 1 対 1" + (
        f"（うち続きの冊に注の在る行 {len(noted)}: {'・'.join(noted)} —— 注が行の記述を変えるなら一覧の項も読み直す）" if noted else "")


def freeze_step(licenses: Path, version: str) -> bool:
    """確定の道具の段 (prepare_version_freeze が呼ぶ): 一覧が無いか台帳の残る行と 1 対 1 でなければ、外れを出して False。
    予行かどうかは呼び手が決める (予行は知らせるだけ —— 下書きは repo の外に在り、確定の日に置く)。--despite-failed-gate では外さない。"""
    limits = problems(licenses, version, required=True)[0]
    if limits:
        print("確定の日の開示の一覧が整っていない (議題 115 の A):\n" + "\n".join(f"  - {x}" for x in limits))
    return not limits


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"known-limits self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    print(__doc__)

"""_lib_rounds_inventory.py — `LICENSES/rounds/` の在庫表 (年の帯ごとの分冊) を読み書きする共通の部品。

**なぜ在るか (2026-11-23・d7 の依頼・fc)**: 在庫表は `rounds/README.md` の「## いまの状態」に 1 枚で在り、採掘で
受領文を 1 日 20 通ほど足すので README が 803 行になり、Check 454 (危険域の未登録) に当たった。数週で Check 365
(1,000 行・BLOCKING) に届く。そこで表を年の帯ごとの分冊 `rounds/INVENTORY-<帯>.md` へ移した。表を読む・書く道具と
Check (465・add_round・add_law_snapshot・prepare_version_freeze の拒否の stub) が同じ帯の規則を持つよう、ここに 1 つだけ置く
(2 か所に持つと食い違う)。帯の境は行の数でなく年で決める (行を足しても帯が動かない)。

行の形は `| <日付> | <venue or 出所> | <相手 / 向き> | <中身> |`。日付は `YYYY`・`YYYY-MM`・`YYYY-MM-DD`・`YYYY〜YYYY` などで
始まり、先頭の 4 桁の年で帯を決める。
"""
from __future__ import annotations

import errno
import os
import re
import stat
import tempfile
from pathlib import Path

# (最初の年, 最後の年, file 名)。最後の帯は終わりを持たない
BANDS = (("1999", "2012", "INVENTORY-1999-2012.md"), ("2013", "2019", "INVENTORY-2013-2019.md"),
         ("2020", "9999", "INVENTORY-2020-onward.md"))
HEADER = "| 日付 | venue | 相手 / 向き | 中身 |\n|---|---|---|---|\n"
ROW = re.compile(r"^\| (\d{4})[^|]*\|.*$", re.M)


def inventory_files(rounds: Path) -> list[Path]:
    return [rounds / name for _a, _b, name in BANDS]


def is_inventory(name: str) -> bool:
    """在庫の文書 (README と分冊) か。rounds/ の受領文の数から外す。"""
    return name == "README.md" or any(name == n for _a, _b, n in BANDS)


def band_file(rounds: Path, date: str) -> Path:
    year = date[:4]
    return next(rounds / n for a, b, n in BANDS if a <= year <= b)


def rows(text: str) -> list[str]:
    """分冊の本文から在庫表の行 (見出しと区切りを除く) を取る。"""
    return [ln for ln in text.splitlines() if ln.startswith("| ") and not ln.startswith("| 日付 |") and not ln.startswith("|---")]


def all_text(rounds: Path) -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in inventory_files(rounds) if p.exists())


def reference_problems(inventory_rows: list[str], files: list[str]) -> list[str]:
    """明示した受領文は実在し、1 ファイルを指す行は別の行と同じ受領文を名乗らない。

    >>> row = '| 2026-01 | archive | observed | `2026-01-a.txt` |'
    >>> linked = '| 2026-01 | list | observed | [source](./2026-01-a.txt#L4) |'
    >>> bool(reference_problems([linked], []))
    True
    >>> reference_problems([linked], ['2026-01-a.txt'])
    []
    >>> reference_problems([row], ['2026-01-a.txt'])
    []
    >>> bool(reference_problems([row], []))
    True
    >>> bool(reference_problems([row, row], ['2026-01-a.txt']))
    True
    >>> reference_problems([row.replace('`2026-01-a.txt`', '説明だけ')], [])
    []
    >>> reference_problems([row.replace('2026-01-a.txt', '2026-01-{a,b}.txt')], [])
    []
    >>> reference_problems([row, row.replace('`2026-01-a.txt`', '`2026-01-a.txt` / `2026-01-b.txt`')], ['2026-01-a.txt', '2026-01-b.txt'])
    []
    >>> reference_problems(['以前の行は `2026-01-a.txt` を名指していた。'], [])
    []
    """
    have, seen, bad = set(files), set(), []
    for row in inventory_rows:
        if not re.match(r"^\|\s*\d{4}", row):
            continue
        cells = re.split(r"(?<!\\)\|", row.strip())[1:-1]
        if len(cells) != 4:
            continue
        # 日付始まりの具体的な file 名だけ。{1,2} / * などの略記や ACD の本文への参照は推測しない。
        names = set(re.findall(r"`(?:LICENSES/rounds/)?(\d{4}-[\w.-]+\.txt)`", cells[3]))
        # A local link is also an explicit reference. Ignore remote targets,
        # wildcard abbreviations and prose in the label.
        names.update(re.findall(
            r"\]\((?:\./|LICENSES/rounds/)?(\d{4}-[\w.-]+\.txt)(?:#[^()\s]*)?\)", cells[3]))
        bad += [f"在庫表が名指す受領文 {name} が無い" for name in sorted(names - have)]
        # 複数の写しを説明するセルは、その行がどれの在庫なのか決めつけない。参照先の実在だけを見る。
        if len(names) == 1:
            name = next(iter(names))
            if name in seen:
                bad.append(f"在庫表の複数行が同じ受領文 {name} を名指している")
            seen.add(name)
    return bad


def row_problem(key: str, row: str) -> str | None:
    r"""追加する行は日付の合う4セルの1行。入力文の pipe や改行で列・行を増やさない。

    >>> row_problem('2026-11', '| 2026-11 | archive | note | `source.txt` |') is None
    True
    >>> row_problem('2026-11', r'| 2026-11 | archive | left \| right | `source.txt` |') is None
    True
    >>> row_problem('2026-11', r'| 2026-11 | archive | left \\\| right | `source.txt` |') is None
    True
    >>> row_problem('2026-11', '| 2026-11 | archive | left | right | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', r'| 2026-11 | archive | left \\| right | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', '| 2026-11 | archive | note\nmore | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', '| 2026-11 | archive | note\rmore | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', '| 2026-10 | archive | note | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', '| 2026-11 | archive | `source.txt` |') is not None
    True
    >>> row_problem('2026-11', 'prefix | 2026-11 | archive | note | `source.txt` |') is not None
    True
    """
    if "\n" in row or "\r" in row:
        return "在庫へ追加する文は1行に限る（改行を含めない）"
    # 偶数個の backslash は pipe を escape しない。文字列自体を書き換えず、列の境を数える時だけ畳む。
    cells = re.split(r"(?<!\\)\|", row.replace("\\\\", ""))
    if len(cells) != 6 or cells[0].strip() or cells[-1].strip():
        return "在庫へ追加する行は4列を | で囲む（セル内の | は \\| と書く）"
    if cells[1].strip() != key:
        return f"在庫の追加位置の日付 {key} と行の日付 {cells[1].strip()} が違う"
    return None


def _inserted(text: str, key: str, row: str, date_re: str) -> tuple[str, int]:
    """読んだ一つの本文から、完成した差込み結果と直前の行番号を作る。"""
    found = list(re.finditer(rf"^\| ({date_re})[^|]*\|.*$", text, re.M))
    before = [r for r in found if r.group(1) <= key]
    if before:
        # 同じ日付の中では最後の行の後へ (2026-12-11・issue 8424・採掘の見つけ): max は同じ値なら最初の要素を返すので、
        #   初版は「その日付の最初の行」の直後へ差し込み、同じ日付の行が足した順の逆に並び、次の日付の行がその日付の途中に入った
        at = max(before, key=lambda r: (r.group(1), r.start())).end()
    elif found:
        at = found[0].start() - 1
    else:
        at = text.index(HEADER) + len(HEADER) - 1
    return text[:at] + "\n" + row + text[at:], text[:at].count("\n") + 1


def insert_row(rounds: Path, key: str, row: str, date_re: str = r"\d{4}-\d{2}(?:-\d{2})?", write: bool = True) -> tuple[Path, int]:
    """同じ在庫への更新を直列化し、完成した本文へ置き換える。返り値は (分冊, 差込み直前の行番号)。"""
    problem = row_problem(key, row)
    if problem:
        raise ValueError(problem)
    # 同じ受領文の行が既に在れば足さない (2026-12-07・統合の依頼): add_law_snapshot は在庫表を stage するので、作り直すときに
    #   `git restore` (作業木だけ) で戻すと、stage に残った行の上へもう 1 行が入る。reference_problems (CI) は捕まえるが、書く前に止める
    have = all_text(rounds) if rounds.exists() else ""
    # 照らすのは受領文の file 名 (拡張子を持つ名) だけ —— 行の 2 列目の `license-review` (リストの名) まで照らすと、同じリストの行が
    #   在庫表に 1 つでも在れば必ず止まった (2026-12-08・採掘: add_round が全部止まった)
    # 照らす列は最後の列 (中身・3 つの道具が受領文の名だけを置く) に限る (2026-12-23・採掘: discourse_posts の 2 本目から止まった) ——
    #   「拡張子を持つ名」だけでは venue の `discuss.opensource.org` を file 名と読み、同じ venue の 2 本目から必ず止まる。相手 / 向きの
    #   列が引く `board-decisions.md` のような文書の名も同じ型で止める
    last = re.split(r"(?<!\\)\|", row.replace("\\\\", ""))[-2]
    dup = [n for n in re.findall(r"`([^`/\s]+\.[A-Za-z0-9]+)`", last) if f"`{n}`" in have]
    if dup:
        raise ValueError(f"在庫表に同じ受領文の行が既に在る: {dup} —— 作り直すなら、前の行を `git restore --staged --worktree <分冊>` で戻してから")
    path = band_file(rounds, key)
    if not write:
        return path, _inserted(path.read_text(encoding="utf-8"), key, row, date_re)[1]
    # rename で置き換わる file 自体でなく、同じ rounds directory をロックする。
    # fcntl の無い環境でも読取と dry-run は使える。書込みだけを明示的に拒否する。
    try:
        import fcntl
    except ImportError as exc:
        raise OSError(errno.ENOSYS, "inventory writes require POSIX flock; reads and dry-run remain available") from exc
    lock_fd = os.open(rounds, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    temporary = None
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        text, line = _inserted(path.read_text(encoding="utf-8"), key, row, date_re)
        mode = stat.S_IMODE(path.stat().st_mode)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=rounds,
                                         prefix=f".{path.name}.", suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(text)
            handle.flush()
            os.fchmod(handle.fileno(), mode)
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        return path, line
    finally:
        try:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        finally:
            os.close(lock_fd)


def self_test() -> list[str]:
    """一時在庫だけで並行更新・書込失敗・既存行保持を確かめる。空の list が成功。"""
    import concurrent.futures
    import subprocess
    import sys
    import threading
    from unittest.mock import patch

    bad = []
    with tempfile.TemporaryDirectory(prefix="inventory-controls-") as tmp:
        rounds = Path(tmp)
        for path in inventory_files(rounds):
            path.write_text(HEADER, encoding="utf-8")
        path = band_file(rounds, "2026-11")
        original = HEADER + "".join(f"| 2020-{i + 1:02d} | archive | prior {i} | `old-{i}.txt` |\n" for i in range(10))
        path.write_text(original, encoding="utf-8")
        path.chmod(0o640)
        row = "| 2026-11 | archive | new | `new.txt` |"
        before_files = set(rounds.iterdir())
        with patch.dict(sys.modules, {"fcntl": None}):
            result = insert_row(rounds, "2026-11", row, write=False)
            if result != (path, original.count("\n")) or path.read_text(encoding="utf-8") != original or \
                    set(rounds.iterdir()) != before_files or "old-9.txt" not in all_text(rounds):
                bad.append("read/dry-run changes inventory or requires the write lock")
            try:
                insert_row(rounds, "2026-11", row)
                bad.append("unsupported write lock accepted a write")
            except OSError as exc:
                if exc.errno != errno.ENOSYS or path.read_text(encoding="utf-8") != original:
                    bad.append("unsupported write lock did not leave inventory intact")
        path.write_text(original, encoding="utf-8")
        result = insert_row(rounds, "2026-11", row)
        if result != (path, original.count("\n")) or path.read_text(encoding="utf-8") != original + row + "\n" or \
                stat.S_IMODE(path.stat().st_mode) != 0o640:
            bad.append("normal insertion loses previous rows, position, or permissions")
        lists = "| 2026-11 | `license-review` | other | `other.txt` |"  # 同じリストの名を持つ別の受領文の行は止めない (2026-12-08)
        path.write_text(original + row + "\n", encoding="utf-8")
        try:
            insert_row(rounds, "2026-11", row.replace("`new.txt`", "`x.txt`").replace("archive", "`license-review`"))
            insert_row(rounds, "2026-11", lists)
        except ValueError as exc:
            bad.append(f"a row naming the same list but another file was refused: {exc}")
        # venue に点を持つ名 (`discuss.opensource.org`) と、相手 / 向きの列が引く文書の名は、受領文の名ではない (2026-12-23)
        venue = "| 2026-11 | `discuss.opensource.org` | 経緯は `board-decisions.md` | `first.txt` |"
        path.write_text(original + venue + "\n", encoding="utf-8")
        try:
            insert_row(rounds, "2026-11", venue.replace("`first.txt`", "`second.txt`"))
        except ValueError as exc:
            bad.append(f"a row naming the same dotted venue or a cited document but another file was refused: {exc}")
        path.write_text(original + row + "\n", encoding="utf-8")
        try:  # 同じ受領文の 2 度目の行は足さない (2026-12-07)
            insert_row(rounds, "2026-11", row)
            bad.append("a second row for the same file was inserted")
        except ValueError:
            if path.read_text(encoding="utf-8") != original + row + "\n":
                bad.append("refused duplicate row changed inventory")
        path.write_text(original, encoding="utf-8")
        with patch.object(os, "replace", side_effect=OSError(errno.EIO, "publication failed")):
            try:
                insert_row(rounds, "2026-11", row)
                bad.append("failed publication returned success")
            except OSError:
                if path.read_text(encoding="utf-8") != original or set(rounds.iterdir()) != before_files:
                    bad.append("failed publication changed inventory or leaked its temporary file")
        path.write_text(original, encoding="utf-8")
        # 実 OS の file-size limit で write/flush を失敗させる。元の表を truncate してはならない。
        child = '''import importlib.util, resource, signal, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("inventory", sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
resource.setrlimit(resource.RLIMIT_FSIZE, (64, 64))
try:
    module.insert_row(Path(sys.argv[2]), "2026-11", "| 2026-11 | archive | new | `new.txt` |")
except OSError:
    sys.exit(3)
sys.exit(0)
'''
        run = subprocess.run([sys.executable, "-c", child, str(Path(__file__).resolve()), str(rounds)],
                             capture_output=True, text=True, timeout=10,
                             env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        if run.returncode != 3 or path.read_text(encoding="utf-8") != original or set(rounds.iterdir()) != before_files:
            bad.append(f"interrupted write damages existing inventory (child rc {run.returncode})")
        path.write_text(original, encoding="utf-8")
        first_read, second_read, release = threading.Event(), threading.Event(), threading.Event()
        read_text = Path.read_text

        def paused_read(p, *args, **kwargs):
            text = read_text(p, *args, **kwargs)
            if p == path:
                if threading.current_thread().name.endswith("_0"):
                    first_read.set()
                    if not release.wait(5):
                        raise TimeoutError("first writer was not released")
                else:
                    second_read.set()
            return text

        added = ["| 2026-11 | archive | A | `a.txt` |", "| 2026-11 | archive | B | `b.txt` |"]
        with patch.object(Path, "read_text", paused_read), \
                concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="inventory-writer") as pool:
            a = pool.submit(insert_row, rounds, "2026-11", added[0])
            try:
                if not first_read.wait(5):
                    raise TimeoutError("first writer did not read")
                b = pool.submit(insert_row, rounds, "2026-11", added[1])
                second_read.wait(1)
                release.set()
                a.result(timeout=5)
                b.result(timeout=5)
            finally:
                release.set()
        result = path.read_text(encoding="utf-8")
        if not result.startswith(original) or any(result.count(r) != 1 for r in added) or \
                set(rounds.iterdir()) != before_files:
            bad.append("parallel successful writes lose or duplicate an inventory row")
    # 同じ日付の行が複数ある在庫へ足すと、その日付の最後の行の後に入り、次の日付の行もその後に入る (issue 8424)
    text = HEADER + "| 2026-12-10 | a | A | `a.txt` |\n| 2026-12-10 | b | B | `b.txt` |\n| 2026-12-12 | c | C | `c.txt` |\n"
    same, _ = _inserted(text, "2026-12-10", "| 2026-12-10 | n | N | `n.txt` |", r"\d{4}-\d{2}(?:-\d{2})?")
    nxt, _ = _inserted(text, "2026-12-11", "| 2026-12-11 | m | M | `m.txt` |", r"\d{4}-\d{2}(?:-\d{2})?")
    order = lambda s: [l.split("|")[2].strip() for l in s.splitlines() if l.startswith("| 2026-12")]
    if order(same) != ["a", "b", "n", "c"] or order(nxt) != ["a", "b", "m", "c"]:
        bad.append(f"same-date rows are not appended after the last row of that date: {order(same)} / {order(nxt)}")
    return bad


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        errors = self_test()
        for error in errors:
            print(f"FAIL: {error}")
        print(f"self-test: {7 - len(errors)} / 7 inventory checks passed")
        raise SystemExit(1 if errors else 0)
    print(__doc__)

#!/usr/bin/env python3
"""record_small_reads.py — 2 通以下の会話の読了を、節ごとの表からまとめて READ-THREADS へ写す (議題 152・2026-12-24)。

`record_read.py` は 1 回に 1 本で、毎回 census を回し、AS-OF の「直近の 1 件」と LOG を動かす。議題 152 で母数に入った 2 通以下の
会話 (`LICENSES/SMALL-THREAD-CANDIDATES.txt`・179 本) は、年の帯ごとに 4 人が節でまとめて読んだので、1 本ずつ写すと 170 回になる
(採掘の相談・12-23)。この道具は、節ごとの表 (tsv) を読み、行ごとに照らしてから、まとめて写す。

表の行は `<会話の始まりの日付><TAB><件名><TAB><読んだ節>`。日付と件名は固定の一覧の行の字のまま。`#` で始まる行は読まない。

行ごとに照らすもの (1 行でも外れたら、何も書かずに全部の外れを出して止まる):
- 日付と件名が固定の一覧に在る (一覧の外の会話は `record_read.py` で 1 本ずつ)。
- 写し (`DOSSIER_ARCHIVE_CACHE`) に、その日付に始まるその件名の会話がちょうど 1 つ在る (`record_read.require_read_target` と同じ)。
- 節の欄が空でない。

書くもの:
- READ-THREADS (会話の始まりの年で選んだ冊) へ、行を日付の位置に差し込む。3 列目は、写しの中のその会話の最後の通の時刻
  (読了の後に届いた通を census が数えるため)。既に在る行は飛ばして数える。
- AS-OF の「2 通以下の会話」の行の数 (`_lib_census_small.as_of_sentence`)。3 通以上の行は触らない。
- READ-THREADS-LOG の先頭へ、節ごとに 1 項目 (件名と日付の一覧つき)。
- 行数の表 (`sync_size_table.py`)。

**逆側**: 写すのは「読んだ」という記録で、読んだ事実の証明ではない (record_read と同じ)。節の欄は字のまま LOG に入るので、節が
その会話を実際に引いているかは照らさない —— 節の末の Message-ID の一覧と突き合わせるのは、写す人の仕事。

使い方:
  DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/record_small_reads.py <表.tsv> --dry-run
  DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/record_small_reads.py <表.tsv> [--date YYYY-MM-DD]
  python3 .github/scripts/record_small_reads.py --self-test   # 表の読みと差し込みと LOG の項目の対照 (Check 489 の表)
"""
from __future__ import annotations

import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))


def parse_table(text: str) -> tuple[list[tuple[str, str, str]], list[str]]:
    r"""表の行 [(日付, 件名, 節)] と、形の外れ。

    >>> parse_table("# 帯\n2004-05-05\tLicense Committee Report\treview-readings-13.md §1.592\n\n2005-01-01\tNo section\t\nbad line\n")
    ([('2004-05-05', 'License Committee Report', 'review-readings-13.md §1.592')], ['3 列でない行: 2005-01-01\tNo section', '3 列でない行: bad line'])
    >>> parse_table("05-05-2004\tX subject\t§1\n")[1]
    ['日付が YYYY-MM-DD でない: 05-05-2004']
    """
    rows, bad = [], []
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("\t")]
        if len(parts) != 3 or not all(parts):
            bad.append(f"3 列でない行: {line.strip()[:60]}")
        elif not re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]):
            bad.append(f"日付が YYYY-MM-DD でない: {parts[0]}")
        else:
            rows.append((parts[0], parts[1], parts[2]))
    return rows, bad


def insert_rows(text: str, rows: list[str]) -> str:
    r"""READ-THREADS の文へ、行を日付の位置に差し込む (並べ直さない —— 日付が新しい最初の行の前へ・record_read と同じ)。

    >>> insert_rows("# head\n2004-01-01\tA\n2006-01-01\tC\n", ["2005-01-01\tB\t2005-01-02T00:00Z", "2007-01-01\tD"])
    '# head\n2004-01-01\tA\n2005-01-01\tB\t2005-01-02T00:00Z\n2006-01-01\tC\n2007-01-01\tD\n'
    """
    lines = text.split("\n")
    for row in sorted(rows):
        at = next((i for i, ln in enumerate(lines) if ln and not ln.startswith("#") and ln[:10] > row[:10]), None)
        if at is None:
            at = max(i for i, ln in enumerate(lines) if ln) + 1
        lines = lines[:at] + [row] + lines[at:]
    return "\n".join(lines)


def log_items(date: str, rows: list[tuple[str, str, str]]) -> list[str]:
    """LOG の項目 (節ごとに 1 つ・節は表に出た順)。

    >>> log_items("2026-12-24", [("2004-05-05", "Report A", "r-13.md §1.592"), ("2005-09-12", "B", "r-13.md §1.593"), ("2006-07-01", "Report C", "r-13.md §1.592")])
    ['- 2026-12-24 に 2 通以下の会話 2 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を r-13.md §1.592 へ: "Report A"（2004-05-05）・"Report C"（2006-07-01）', '- 2026-12-24 に 2 通以下の会話 1 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を r-13.md §1.593 へ: "B"（2005-09-12）']
    """
    by: dict[str, list[tuple[str, str]]] = {}
    for start, title, section in rows:
        by.setdefault(section, []).append((start, title))
    return [f"- {date} に 2 通以下の会話 {len(v)} 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を {section} へ: "
            + "・".join(f'"{t}"（{d}）' for d, t in v) for section, v in by.items()]


def add_log(text: str, date: str, items: list[str]) -> str:
    r"""LOG の文の、その日の見出しの下 (無ければ最初の見出しの前) へ項目を足し、last-updated を合わせる。

    >>> add_log("---\nlast-updated: 2026-12-22\n---\n\n# T\n\n## 2026-12-22 の読了（新しいものが上）\n\n- old\n", "2026-12-24", ["- new"])
    '---\nlast-updated: 2026-12-24\n---\n\n# T\n\n## 2026-12-24 の読了（新しいものが上）\n\n- new\n\n## 2026-12-22 の読了（新しいものが上）\n\n- old\n'
    """
    heading = f"## {date} の読了（新しいものが上）"
    block = "".join(f"{item}\n\n" for item in items)
    if heading in text:
        i = text.index("\n\n", text.index(heading) + len(heading)) + 2
        text = text[:i] + block + text[i:]
    else:
        first = re.search(r"^## \d{4}-\d{2}-\d{2} の読了", text, re.M)
        at = first.start() if first else len(text)
        text = text[:at] + heading + "\n\n" + block + text[at:]
    return re.sub(r"(?m)^last-updated: \d{4}-\d{2}-\d{2}$", f"last-updated: {date}", text, count=1)


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"record-small-reads self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    if "--date" in args:
        i = args.index("--date")
        date = args[i + 1]
        args = args[:i] + args[i + 2:]
    if len(args) != 1 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        print(__doc__)
        return 2
    rows, bad = parse_table(Path(args[0]).read_text(encoding="utf-8"))
    import census_decision_statements as c
    from _lib_census_small import AS_OF_ROW, as_of_sentence, small_counts, small_rows
    L = ROOT / "LICENSES"
    listed = {(k, d) for k, d, _t, _f in small_rows(L)}
    convs = c.conversations()
    done = {(k, d) for k, d, _t in c.read_rows(L)}
    new, skipped, seen = [], 0, set()
    for start, title, section in rows:
        key = c.title_key(title)
        if (key, start) in seen:
            bad.append(f"表に同じ会話が 2 行: {start} {title[:40]}")
            continue
        seen.add((key, start))
        if (key, start) not in listed:
            bad.append(f"固定の一覧に無い (日付と件名は一覧の字のまま書く): {start} {title[:40]}")
            continue
        match = [g for g in convs.get(key, []) if g[0] == start]
        if len(match) != 1:
            bad.append(f"写しに、その日付に始まるその件名の会話が一意に無い: {start} {title[:40]}")
            continue
        if (key, start) in done:
            skipped += 1
            continue
        through = match[0][1].astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ") if match[0][1] is not None else None
        new.append((start, title, section, through))
    if bad:
        print(f"STOP: 表に外れが {len(bad)} 件 (何も書いていない):")
        for x in bad:
            print(f"  - {x}")
        return 1
    print(f"表の {len(rows)} 行のうち、写す {len(new)} 行・READ-THREADS に既に在る {skipped} 行")
    if not new:
        return 0
    changes: dict[Path, str] = {}
    for start, title, _s, through in new:
        path = c.read_threads_file_for(start, L)
        changes.setdefault(path, path.read_text(encoding="utf-8"))
    for path in list(changes):
        mine = [f"{s}\t{t}" + (f"\t{th}" if th else "") for s, t, _sec, th in new if c.read_threads_file_for(s, L) == path]
        changes[path] = insert_rows(changes[path], mine)
    items = log_items(date, [(s, t, sec) for s, t, sec, _th in new])
    log = L / "READ-THREADS-LOG.md"
    changes[log] = add_log(log.read_text(encoding="utf-8"), date, items)
    n, r, fn, fr = small_counts(L)
    added_form = sum(1 for s, t, _sec, _th in new if (c.title_key(t), s) in {(k, d) for k, d, _t, f in small_rows(L) if f == "D"})
    want = as_of_sentence((n, r + len(new), fn, fr + added_form))
    as_of = L / "AS-OF.md"
    text = as_of.read_text(encoding="utf-8")
    m = AS_OF_ROW.search(text)
    if not m:
        print("STOP: AS-OF.md に「2 通以下の会話 …」の行が無い (何も書いていない)")
        return 1
    changes[as_of] = text[:m.start()] + want + text[m.end():]
    print(f"AS-OF: {m.group(0)} → {want}")
    for item in items:
        print(f"LOG: {item[:110]}…")
    if dry:
        print("dry-run: 何も書いていない")
        return 0
    for path, data in changes.items():
        path.write_text(data, encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / ".github/scripts/sync_size_table.py")], cwd=ROOT, capture_output=True, check=True)
    print("書いた (行数の表も直した)。`CHECK_ONLY_MODULE=checks_license_stated_counts` で Check 498 (h) を確かめる")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

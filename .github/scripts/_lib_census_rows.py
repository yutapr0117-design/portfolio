#!/usr/bin/env python3
"""_lib_census_rows.py — 読了 (READ-THREADS*.txt) と候補 (THREAD-CANDIDATES*.txt) の一覧の file を選び、行を読み、母数と読了の入力が
揃っているかを確かめる。

census_decision_statements.py から分けた (2026-12-03・機械層・Check 52 の advisory 950 を 978 行で越えていた・BLOCKING の Check 365 の
1,000 行の手前)。関数の中身は変えていない —— census の REPO・title_key・FP_LINE・definition_fingerprint は呼ぶたびに census から引く
(`_lib_census_inputs.py` と同じ `_host()` の形)。census は同じ名を re-export するので、`from census_decision_statements import
read_rows, candidate_rows, split_files …` の利用側 (Check 498 (h)/(h2)・gate_6c・_lib_census_inputs) はそのまま動く。
`candidate_rows` の source は census の定義の指紋に入るので、1 字も変えずに移した (指紋は動かない)。
"""
from __future__ import annotations

import re
import datetime
import sys


def _host():
    """census の module。循環 import を避けるため、import 時ではなく呼ぶときに引く。"""
    main = sys.modules.get("__main__")
    if getattr(main, "__file__", None) and str(main.__file__).endswith("census_decision_statements.py"):
        return main
    import census_decision_statements
    return census_decision_statements


READ_THREADS_SPLIT = "2010"  # これより前に始まった会話は <stem>.txt、以後は <stem>-2010.txt


def split_files(stem, licenses=None):
    """年で分けた一覧の file (`LICENSES/<stem>*.txt`)。2026-11-16 に 1,000 行の上限 (Check 365) の手前で会話の始まりの年で
    2 つに分けた (READ-THREADS は 50 の報告、THREAD-CANDIDATES は 50 の勧め)。読む側はここを通し、書く側は split_file_for で選ぶ。"""
    base = licenses or (_host().REPO / "LICENSES")
    return sorted(base.glob(f"{stem}*.txt"))


def split_file_for(stem, start, licenses=None):
    """会話の始まりの日付 start の行を置く file。"""
    base = licenses or (_host().REPO / "LICENSES")
    return base / (f"{stem}.txt" if start < READ_THREADS_SPLIT else f"{stem}-{READ_THREADS_SPLIT}.txt")


def split_rows(stem, licenses=None):
    """年で分けた一覧の全 file の行 [(件名の key, 日付, 件名)]。"""
    return [r for f in split_files(stem, licenses) for r in _list_rows(f)]


def read_threads_files(licenses=None):
    return split_files("READ-THREADS", licenses)


def read_threads_file_for(start, licenses=None):
    return split_file_for("READ-THREADS", start, licenses)


def read_rows(licenses=None):
    """読了の全 file の行。"""
    return split_rows("READ-THREADS", licenses)


def candidate_rows(licenses=None):
    """候補の全 file (THREAD-CANDIDATES*.txt) の行。"""
    return split_rows("THREAD-CANDIDATES", licenses)


# 読了の行の任意の 3 列目「どの通まで読んだか」(最後に読んだ通の時刻・UTC・2026-12-07・統合の依頼): 読了の後に同じ会話へ届いた通を
#   census が「読了の後の通」として数える (§1.522 の Apertus のスレッドで、4 通を読んだ後の 5 通目が見えなかった)
THROUGH = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?Z")


def _split(line):
    """(日付, 件名, どの通まで読んだか|None)。3 列目は時刻の形のときだけ (件名にタブが在っても件名に残す)。"""
    date, rest = line.rstrip("\n").split("\t", 1)
    title, _sep, tail = rest.rpartition("\t")
    if _sep and THROUGH.fullmatch(tail.strip()):
        return date, title, tail.strip()
    return date, rest, None


def _list_rows(path):
    """READ-THREADS.txt / THREAD-CANDIDATES.txt の行 [(件名の key, 日付, 件名)] (会話ごとに 1 行・同じ件名は複数行ありうる)。"""
    rows = []
    if path.exists():
        for line in open(path, encoding="utf-8"):
            if line.strip() and not line.startswith("#") and "\t" in line:
                date, title, _through = _split(line)
                if len(_host().title_key(title)) >= 6:
                    rows.append((_host().title_key(title), date, title))
    return rows


def read_throughs(licenses=None):
    """{(件名の key, 日付): どの通まで読んだか} —— 3 列目を持つ読了の行だけ。"""
    out = {}
    for path in split_files("READ-THREADS", licenses):
        if path.exists():
            for line in open(path, encoding="utf-8"):
                if line.strip() and not line.startswith("#") and "\t" in line:
                    date, title, through = _split(line)
                    if through:
                        out[(_host().title_key(title), date)] = through
    return out


def reading_inventory_problems(licenses=None):
    """未読の差集合を数える前に、母数と読了の入力が揃い、現行定義で読めるか確認する。"""
    base, bad = licenses or (_host().REPO / "LICENSES"), []
    for stem in ("THREAD-CANDIDATES", "READ-THREADS"):
        required = {split_file_for(stem, start, base) for start in ("0000", READ_THREADS_SPLIT)}
        files = set(split_files(stem, base)) | required
        seen = set()
        for path in sorted(files):
            if not path.is_file():
                bad.append(f"{path.name}: 必須の一覧が無い")
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeError) as exc:
                bad.append(f"{path.name}: 一覧を読めない ({exc})")
                continue
            if stem == "THREAD-CANDIDATES":
                stamps = [line[len(_host().FP_LINE):].split() for line in lines if line.startswith(_host().FP_LINE)]
                if len(stamps) != 1 or not stamps[0] or stamps[0][0] != _host().definition_fingerprint():
                    bad.append(f"{path.name}: census の定義の指紋が欠ける・重複する・現行と違う。threads --pin で再作成する")
            for number, line in enumerate(lines, 1):
                if not line.strip() or line.startswith("#"):
                    continue
                # _list_rows と read_throughs は時刻を件名から外す。同じ会話の
                # 2 行を別件と認めると、後の行が読了時刻を上書きしてしまう。
                try:
                    date, title, through = _split(line)
                    valid_date = datetime.date.fromisoformat(date).isoformat() == date
                except ValueError:
                    bad.append(f"{path.name}:{number}: 日付と件名の行を読めない")
                    continue
                key = _host().title_key(title)
                if not valid_date or len(key) < 6:
                    bad.append(f"{path.name}:{number}: 日付と件名の行を読めない")
                    continue
                if through:
                    try:
                        datetime.datetime.fromisoformat(through[:-1])  # THROUGH で末尾の Z と書式は確認済み
                    except ValueError:
                        bad.append(f"{path.name}:{number}: 読了時刻が実在しない")
                if split_file_for(stem, date, base) != path:
                    bad.append(f"{path.name}:{number}: 会話の始まりの年と分冊が違う")
                if (key, date) in seen:
                    bad.append(f"{path.name}:{number}: 同じ会話が重複している")
                seen.add((key, date))
        if stem == "THREAD-CANDIDATES" and not seen:
            bad.append("THREAD-CANDIDATES: 候補の母数を1件も読めない (未読0とは判断できない)")
    return bad


def conv_for(convs, key, date):
    """読了の行 (件名の key・会話の始まりの日付) が指す会話。key が完全に一致する会話が無ければ、行の key で始まる key の会話のうち
    始まりの日付が同じものが 1 つだけのとき、それに当てる (2026-12-08・統合の依頼): READ-THREADS の件名は途中で切れているか、
    後置き (*, was For Approval: MLL …*) を落とした形があり、backfill で 7 行が当たらなかった。2 つ以上に当たれば当てない。
    AS-OF の件数を数える側 (threads の to_conv) は変えない。

    >>> convs = {"gpl v3 fud was for approval mll": [("2007-11-13", None, [])], "gpl v3 fud other": [("2008-01-01", None, [])]}
    >>> conv_for(convs, "gpl v3 fud", "2007-11-13")[0]
    '2007-11-13'
    >>> conv_for({"a b c d": [("2020-01-01", None, [])], "a b c e": [("2020-01-01", None, [])]}, "a b c", "2020-01-01") is None
    True
    """
    exact = next((c for c in convs.get(key, []) if c[0] == date), None)
    if exact is not None or len(key) < 6:
        return exact
    hits = [c for k, cs in convs.items() if k != key and k.startswith(key) for c in cs if c[0] == date]
    return hits[0] if len(hits) == 1 else None


def late_after_read(convs, read_rows_, throughs):
    """読了の後に届いた通のある会話 [(始まり, 件名, どの通まで, 最後の通)] と、どの通まで読んだかの無い読了の行の数
    (2026-12-07・統合の依頼): 読了はスレッドの単位なので、読んだ後に届いた通は「読んだ」に入ったまま見えなかった。

    >>> import datetime as dt
    >>> u = dt.timezone.utc
    >>> convs = {"k": [("2026-12-01", dt.datetime(2026, 12, 3, 4, 4, tzinfo=u), [])]}
    >>> late_after_read(convs, [("k", "2026-12-01", "Apertus")], {("k", "2026-12-01"): "2026-12-03T01:40Z"})
    ([('2026-12-01', 'Apertus', '2026-12-03T01:40Z', '2026-12-03T04:04Z')], 0)
    >>> late_after_read(convs, [("k", "2026-12-01", "Apertus")], {("k", "2026-12-01"): "2026-12-03T04:04Z"})
    ([], 0)
    >>> late_after_read(convs, [("k", "2026-12-01", "Apertus")], {})
    ([], 1)
    >>> secs = {"k": [("2026-12-01", dt.datetime(2026, 12, 3, 4, 4, 59, tzinfo=u), [])]}
    >>> late_after_read(secs, [("k", "2026-12-01", "Apertus")], {("k", "2026-12-01"): "2026-12-03T04:04Z"})
    ([], 0)
    """
    late, undated = [], 0
    for key, date, title in read_rows_:
        through = throughs.get((key, date))
        conv = conv_for(convs, key, date)
        if not through:
            undated += 1
            continue
        if conv is None or conv[1] is None:
            continue
        t = datetime.datetime.strptime(through.rstrip("Z"), "%Y-%m-%dT%H:%M:%S" if through.count(":") == 2 else "%Y-%m-%dT%H:%M")
        # 3 列目は分の単位なので、通の時刻も分へ切って比べる (同じ分の通を「後」と数えない・2026-12-07: 秒で比べて 928 件を誤って数えた)
        if conv[1].astimezone(datetime.timezone.utc).replace(second=0, microsecond=0) > t.replace(tzinfo=datetime.timezone.utc):
            late.append((date, title, through, conv[1].astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")))
    return late, undated

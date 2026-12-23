#!/usr/bin/env python3
"""_lib_census_small.py — 通の少ない会話 (2 通以下) で決める側が長く書いたものの、固定の一覧と数え (議題 152・2026-12-23)。

census_decision_statements.py の候補は 3 通以上の会話だけで、2 通以下の会話の決める側の通 (委員会の報告・憲章・作業部会の創設)
はどの一覧にも出なかった (採掘の測り・12-23 に 179 本)。議題 152 (5 / 0 / 0・A) は、提出のゲート 6c の母数を決める側の通を含む
会話の全部へ広げ、門で止めるのは決定の形の会話まで・残りは ADVISORY と決めた。ここはその母数の置き場。

- 固定の一覧は `LICENSES/SMALL-THREAD-CANDIDATES.txt` (`threads --pin` が書く)。行は `<会話の始まりの日付><TAB><D か -><TAB><件名>`。
  D は決定の形 (最初の通が決める側で、決定の段落を持つ)。**一度入った行は外さず、一度付いた D も外さない** —— 冊が増えて語の一致が
  動いても、型を変えて数え直しても、母数は縮まない (THREAD-CANDIDATES の 11-11 の教訓)。
- 読了は READ-THREADS に同じ形 (日付と件名) で書く。`record_read.py` をそのまま使う (新しい file を作らない)。数えは一覧と読了の積で、
  アーカイブの写しが無くても出せる (CI と gate_6c が同じ数を出す)。
- 一覧の頭の `# small-definition:` の行は、census の候補の定義の指紋と 2 通以下の閾値から作る。定義を変えて `--pin` を回さなければ
  Check 498 (h2) が止める。

census の module (REPO・title_key・subject_key・messages ほか) は、循環 import を避けて呼ぶたびに引く (`_lib_census_rows.py` と同じ
`_host()` の形)。census は同じ名を re-export する。件名の続き (subject_history・renamed_conversations) と rounds/ の Message-ID の
索引 (message_id_key・rounds_message_ids) は、12-23 に census に足したものをここへ移した (census は 899 行で advisory 950 の手前)。

使い方:
  python3 .github/scripts/_lib_census_small.py --self-test   # doctest (Check 489 の表)
  python3 .github/scripts/_lib_census_small.py --counts      # 一覧と読了から数えを 1 行で出す (写しは要らない)
  python3 .github/scripts/_lib_census_small.py --apply       # AS-OF.md の「2 通以下の会話」の行の数を、その数えへ書き直す
"""
from __future__ import annotations

import collections
import hashlib
import re
import sys

SMALL_FILE = "SMALL-THREAD-CANDIDATES.txt"
SMALL_FP_LINE = "# small-definition: "
SMALL_HEAD = (
    "# Conversations of at most two messages in which a decider wrote at least 120 words, one per row\n"
    "#   (census_decision_statements.py threads --pin; agenda 152, 2026-12-23). They were outside THREAD-CANDIDATES.txt,\n"
    "#   which lists conversations of three or more messages.\n"
    "# Format: <date of the first message><TAB><D or -><TAB><subject as the archive gives it>. Sorted by date.\n"
    "#   D marks a decision-form conversation (its first message is from a decider and carries a decision paragraph).\n"
    "#   The submission gate 6c stops on unread D rows; the other rows are counted as an advisory until read.\n"
    "# A row is never removed once listed, and a D is never taken back. Reading is recorded in READ-THREADS*.txt\n"
    "#   (same date and subject), with record_read.py.\n"
)
# 文は「本中」と書く (「本のうち 」は、3 通以上の行を打つ既存の mutation の錨で、同じ字を足すと錨が 1 か所に定まらなくなる・Check 420)
AS_OF_ROW = re.compile(r"2 通以下の会話 (\d+) 本中 (\d+) 本を読んだ。残り (\d+) 本（うち決定の形 (\d+) 本中 (\d+) 本を読んだ・残り (\d+) 本）")


def _host():
    """census の module。循環 import を避けるため、import 時ではなく呼ぶときに引く。"""
    main = sys.modules.get("__main__")
    if getattr(main, "__file__", None) and str(main.__file__).endswith("census_decision_statements.py"):
        return main
    import census_decision_statements
    return census_decision_statements


def message_id_key(raw: str) -> str:
    """Message-ID の照らしの鍵: 山括弧の中 (無ければ全体) を、空白を除いて小文字にする。

    >>> message_id_key(" <CAC1cPGw=abc@Mail.gmail.com>")
    'cac1cpgw=abc@mail.gmail.com'
    >>> message_id_key("abc@example.org")
    'abc@example.org'
    """
    m = re.search(r"<([^<>]+)>", raw)
    return "".join((m.group(1) if m else raw).split()).lower()


def subject_history(subject: str) -> str:
    """件名が名指す旧い件名 (strip_subject_history が外す部分) を、返信・リストの印を除いて返す。無ければ ''。

    >>> subject_history('Re: [License-review] Question and review (Was: Re: Request - University Jaume I License.)')
    'Request - University Jaume I License.'
    >>> subject_history('MS-PL/GPL compatibility, was Re: For Approval: Microsoft Permissive License')
    'For Approval: Microsoft Permissive License'
    >>> subject_history('New subject [Was: Old subject]'), subject_history('Why the licence was approved')
    ('Old subject', '')
    """
    h = _host()
    s = re.sub(r"^((\[[^\]]*\]|Re:|RE:|Fwd:|FW:|Aw:|AW:)\s*)+", "", h.decode_sender(subject))
    m = re.search(r"(?:[\[(]\s*was\b\s*:?|\bwas\s*:|,\s*was\s+(?=(?:re|fwd?|aw)\s*:))(.*)$", s, re.I)
    if not m or h.strip_subject_history(s) == s:
        return ""
    return h.subject_key(re.sub(r"[\])]\s*$", "", m.group(1)).strip())


def renamed_conversations() -> dict:
    """旧い件名の key → その件名を「was」で名指して続いた会話の key の集合 (写しをもう 1 回読む)。"""
    h = _host()
    out = collections.defaultdict(set)
    for _f, head, _b in h.messages():
        raw = h.field(head, "Subject")
        old = subject_history(raw)
        if old:
            ok, nk = h.title_key(old), h.title_key(h.subject_key(raw))
            if len(ok) >= 6 and ok != nk:
                out[ok].add(nk)
    return out


def rounds_message_ids():
    """rounds/ に逐語で置いた通の Message-ID (折り返した見出しもつなぐ)。件名の違う写しでも通を指せる (2026-12-23・採掘の
    依頼: 決定の形の 2 通以下の会話のうち 10 本は、通が既に rounds/ に在った)。rounds_titles と同じく、読了には数えない。"""
    keys = set()
    for path in (_host().REPO / "LICENSES" / "rounds").glob("*.txt"):
        for m in re.finditer(r"^Message-ID:[ \t]*(.*(?:\n[ \t]+\S.*)*)", open(path, errors="replace").read(), re.M | re.I):
            k = message_id_key(m.group(1))
            if "@" in k:
                keys.add(k)
    return keys


def small_fingerprint() -> str:
    """固定の一覧の定義の指紋: census の候補の定義の指紋 (決める側・会話の切り方・語数の下限) と、2 通以下の閾値から作る。"""
    h = _host()
    return hashlib.sha256(f"{h.definition_fingerprint()}|{h.CANDIDATE_MIN}|small-v1".encode("utf-8")).hexdigest()[:16]


def small_rows(licenses=None) -> list[tuple[str, str, str, str]]:
    """固定の一覧の行 [(件名の key, 日付, 件名, "D" か "-")]。file が無ければ空。"""
    path = (licenses or (_host().REPO / "LICENSES")) / SMALL_FILE
    rows = []
    if path.exists():
        for line in open(path, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t", 2)
            if line.startswith("#") or len(parts) != 3:
                continue
            date, flag, title = parts
            rows.append((_host().title_key(title), date, title, flag))
    return rows


def merge_small(old: list[tuple[str, str, str]], new: list[tuple[str, str, str]]) -> list[tuple[str, str, str]]:
    """一覧の行 (日付, 印, 件名) を足し合わせる。古い行は外さず、一度付いた D も外さない。日付・件名の順に並べる。

    >>> merge_small([("2004-05-01", "D", "Report"), ("2005-01-01", "-", "Old")], [("2005-01-01", "D", "Old"), ("2004-05-01", "-", "Report"), ("2020-07-04", "-", "New")])
    [('2004-05-01', 'D', 'Report'), ('2005-01-01', 'D', 'Old'), ('2020-07-04', '-', 'New')]
    """
    flags: dict[tuple[str, str], str] = {}
    for date, flag, title in list(old) + list(new):
        key = (date, title)
        flags[key] = "D" if "D" in (flag, flags.get(key)) else "-"
    return [(date, flag, title) for (date, title), flag in sorted(flags.items())]


def write_small(rows_now: list[dict], licenses) -> tuple[int, int]:
    """census の small-decider の行 (dict) を固定の一覧へ足して書く。返すのは (一覧の行の数, そのうち今回足した数)。"""
    path = licenses / SMALL_FILE
    old = [(d, f, t) for _k, d, t, f in small_rows(licenses)]
    merged = merge_small(old, [(r["start"], "D" if r["decision_form"] else "-", r["title"]) for r in rows_now])
    path.write_text(SMALL_HEAD + f"{SMALL_FP_LINE}{small_fingerprint()} (census の候補の定義と 2 通以下の閾値。変えたら --pin で回し直す)\n"
                    + "".join(f"{d}\t{f}\t{t}\n" for d, f, t in merged), encoding="utf-8")
    return len(merged), len(merged) - len(old)


def small_file_problems(licenses=None) -> list[str]:
    """固定の一覧が読める形で、いまの定義で作られたか (Check 498 (h2) が呼ぶ・無いと黙らない)。"""
    base = licenses or (_host().REPO / "LICENSES")
    path = base / SMALL_FILE
    if not path.exists():
        return [f"{SMALL_FILE} が無い (census_decision_statements.py threads <out> --pin で作る)"]
    text = path.read_text(encoding="utf-8")
    out = []
    fp = [ln[len(SMALL_FP_LINE):].split()[0] for ln in text.splitlines() if ln.startswith(SMALL_FP_LINE) and ln[len(SMALL_FP_LINE):].split()]
    if fp != [small_fingerprint()]:
        out.append(f"{SMALL_FILE} の定義の指紋 {fp} が、いまの census の定義 {small_fingerprint()} と違う (--pin で回し直す)")
    body = [ln for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    bad = [ln[:60] for ln in body if len(ln.split("\t", 2)) != 3 or ln.split("\t", 2)[1] not in ("D", "-")
           or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ln.split("\t", 2)[0])]
    if bad:
        out.append(f"{SMALL_FILE} に形の合わない行: {bad[:3]}")
    if not body:
        out.append(f"{SMALL_FILE} に行が無い")
    pairs = [(k, d) for k, d, _t, _f in small_rows(base)]
    dup = sorted({f"{d} {k[:30]}" for k, d in pairs if pairs.count((k, d)) > 1})
    if dup:
        out.append(f"{SMALL_FILE} に同じ会話が 2 行: {dup[:3]}")
    return out


def small_counts(licenses=None) -> tuple[int, int, int, int]:
    """(一覧の会話の数, そのうち読了, 決定の形の数, そのうち読了)。読了は READ-THREADS の (件名の key, 日付) との積。"""
    base = licenses or (_host().REPO / "LICENSES")
    read = {(k, d) for k, d, _t in _host().read_rows(base)}
    rows = {(k, d): f for k, d, _t, f in small_rows(base)}
    form = {p for p, f in rows.items() if f == "D"}
    return len(rows), len(set(rows) & read), len(form), len(form & read)


def gate_problems(licenses=None) -> list[str]:
    r"""提出のゲート 6c の 2 通以下の分 (議題 152 の本文の条件 (d)): 固定の一覧が読めて、決定の形の会話に未読が無いこと。
    決定の形でない会話の未読は止めない (Check 498 (h) の ADVISORY が、読み切るまで数えて出す)。

    >>> import pathlib, tempfile
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = pathlib.Path(td)
    ...     _ = (L / SMALL_FILE).write_text(SMALL_HEAD + SMALL_FP_LINE + small_fingerprint() + " (x)\n2004-05-05\tD\tLicense Committee Report for May 2004\n2005-01-01\t-\tSome other subject line\n", encoding="utf-8")
    ...     _ = (L / "READ-THREADS.txt").write_text("2005-01-01\tSome other subject line\n", encoding="utf-8")
    ...     a = gate_problems(L)
    ...     _ = (L / "READ-THREADS.txt").write_text("2004-05-05\tLicense Committee Report for May 2004\n", encoding="utf-8")
    ...     b = gate_problems(L)
    ...     (L / SMALL_FILE).unlink()
    ...     c = gate_problems(L)
    >>> a
    ['2 通以下の会話のうち、決定の形の未読が 1 本ある (決定の形 1 本のうち 0 本を読んだ・SMALL-THREAD-CANDIDATES.txt の D の行)']
    >>> b, c
    ([], ['2 通以下の会話の一覧を検証できない: SMALL-THREAD-CANDIDATES.txt が無い (census_decision_statements.py threads <out> --pin で作る)'])
    """
    base = licenses or (_host().REPO / "LICENSES")
    bad = small_file_problems(base)
    if bad:
        return [f"2 通以下の会話の一覧を検証できない: {x}" for x in bad]
    _n, _r, form, form_read = small_counts(base)
    if form - form_read:
        return [f"2 通以下の会話のうち、決定の形の未読が {form - form_read} 本ある (決定の形 {form} 本のうち {form_read} 本を読んだ・"
                f"{SMALL_FILE} の D の行)"]
    return []


def as_of_sentence(counts: tuple[int, int, int, int]) -> str:
    """AS-OF の行の数の文 (Check 498 (h) が同じ形で読む)。

    >>> as_of_sentence((179, 2, 45, 1))
    '2 通以下の会話 179 本中 2 本を読んだ。残り 177 本（うち決定の形 45 本中 1 本を読んだ・残り 44 本）'
    >>> AS_OF_ROW.search(as_of_sentence((179, 2, 45, 1))).groups()
    ('179', '2', '177', '45', '1', '44')
    """
    n, r, fn, fr = counts
    return f"2 通以下の会話 {n} 本中 {r} 本を読んだ。残り {n - r} 本（うち決定の形 {fn} 本中 {fr} 本を読んだ・残り {fn - fr} 本）"


def as_of_problems(licenses=None) -> list[str]:
    """AS-OF の「2 通以下の会話」の行の数が、一覧と読了から導いた数と同じか。"""
    base = licenses or (_host().REPO / "LICENSES")
    m = AS_OF_ROW.search((base / "AS-OF.md").read_text(encoding="utf-8"))
    if not m:
        return ["AS-OF.md: 「2 通以下の会話 N 本中 M 本を読んだ。残り K 本（うち決定の形 …）」が読めない"]
    stated, want = m.group(0), as_of_sentence(small_counts(base))
    return [] if stated == want else [f"AS-OF.md の 2 通以下の会話の数: 「{stated}」と述べるが、一覧と読了から導くと「{want}」"
                                      " (`python3 .github/scripts/_lib_census_small.py --apply` で書き直す)"]


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"census-small self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    if sys.argv[1:] == ["--counts"]:
        print(as_of_sentence(small_counts()))
        sys.exit(0)
    if sys.argv[1:] == ["--apply"]:
        path = _host().REPO / "LICENSES" / "AS-OF.md"
        text = path.read_text(encoding="utf-8")
        m = AS_OF_ROW.search(text)
        if not m:
            sys.exit("STOP: AS-OF.md に「2 通以下の会話 …」の行が無い")
        want = as_of_sentence(small_counts())
        if m.group(0) != want:
            path.write_text(text[:m.start()] + want + text[m.end():], encoding="utf-8")
        print(("書き直した: " if m.group(0) != want else "変わらない: ") + want)
        sys.exit(0)
    sys.exit(__doc__)

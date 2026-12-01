#!/usr/bin/env python3
"""read_thread.py — census の会話 1 本を、引用行を除いて時刻順に出す (未読を読むための道具・2026-11-15・9b)。

**なぜ在るか**: オーナーの依頼「未読の OSI スレッドを 5 人で無くして、反映して」(2026-11-15)。census は会話を数えるが
本文を出さないので、各自がアーカイブの月の file から通を手で拾っていた。共通の own_text で引用 (`>`・`|`・Outlook の Original Message 等) を
除くので、別人の文を発言者の文として引く誤り (1c が 11-15 に踏んだ) も減る。当て直しの輪番 (2f の提案 (B)) にも使う。

使い方 (repo の root で・DOSSIER_ARCHIVE_CACHE にアーカイブの写し):
    python3 read_thread.py --start 2002-03-13 --subject "OSD modification regarding what license can require of user"
    python3 read_thread.py ... --deciders-only     # 決める側の通と最初の通だけ
    python3 read_thread.py ... --max-words 400     # 1 通の語数の上限 (既定 600)
出すもの: 通ごとに [番号] 日付・差出人 (決める側には ★)・本文 (集計と同じ引用の境界と、署名の後を除く)。
最後に、通の数・決める側の通の数・語数。会話の切り方は census_decision_statements.conversations() と同じ。
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import census_decision_statements as c  # noqa: E402


def clean(body: str) -> str:
    """集計と同じ本人の文から、読取表示では署名と writes: の導入行も除く。"""
    out = []
    for ln in c.own_text(body).split("\n"):
        if ln.strip() in ("--", "-------------- next part --------------") \
                or re.match(r"\s*-{3,}\s*Original Message\s*-{3,}", ln, re.I):
            break  # 署名・添付・Outlook の形の引用 (">" の無い別人の文) から先は本人の文ではない
        if ln.lstrip().startswith(">") or re.match(r"^\s*On .{5,80} wrote:\s*$", ln) or re.match(r"^.{0,60} writes:\s*$", ln):
            continue
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def cleaning_errors() -> list[str]:
    """共通の引用境界を表示だけが外し、他人の文を本人の文として出さない。"""
    cases = [
        ("Own words.", "Own words."),
        ("Own words.\n| Other person's decision.", "Own words."),
        ("Own words.\n  | Other person's decision.", "Own words."),
        ("> Other words.\nOwn response.\n | More quoted words.\nOwn conclusion.", "Own response.\nOwn conclusion."),
        ("On " + "a long attribution " * 8 + "wrote:\n> Other words.\nOwn response.", "Own response."),
        ("Someone wrote:\n> Other words.\nOwn response.", "Own response."),
        ("Own words.\n-- \nSignature", "Own words."),
        ("Own words.\n-----Original Message-----\nOther person's words.", "Own words."),
        ("Own words.\n-------------- next part --------------\nAttachment", "Own words."),
        ("Someone writes:\n> Other words.\nOwn response with an inline | character.", "Own response with an inline | character."),
    ]
    return [f"case {i}: {clean(body)!r} != {expected!r}" for i, (body, expected) in enumerate(cases, 1)
            if clean(body) != expected]


def select_conversation(convs: dict, start: str, subject: str) -> list:
    """件名の完全一致を優先し、省略した件名は同じ開始日に 1 本だけなら使う。"""
    key = c.title_key(subject)
    if not key:
        raise ValueError("件名から照合する語を得られない。アーカイブの件名を指定する")
    keys = [key] if key in convs else [k for k in convs if k.startswith(key)]
    hits = [(k, g) for k in keys for d, _last, g in convs[k] if d == start]
    if not hits:
        raise ValueError(f"会話が見つからない: {start} {subject!r} (key {key!r})")
    if len(hits) != 1:
        raise ValueError(f"件名が曖昧: {start} {subject!r} は {len(hits)} 本に当たる。完全な件名を指定する: "
                         + "; ".join(k for k, _g in hits))
    return hits[0][1]


def selection_errors() -> list[str]:
    """読んだ会話と記録する会話の取り違えを、写し不要の小さな対照で検査する。"""
    convs = {"license choice revised": [("2020-01-01", None, ["revised"])],
             "license choice": [("2020-01-01", None, ["exact"])],
             "license choice later": [("2020-02-01", None, ["later"])]}
    bad = []
    cases = [("2020-01-01", "license choice", ["exact"]),
             ("2020-01-01", "license choice rev", ["revised"]),
             ("2020-02-01", "license choice lat", ["later"]),
             ("2020-02-01", "license choice", None),
             ("2020-01-01", "license", None), ("2020-01-01", "!!!", None),
             ("2019-01-01", "license choice", None)]
    for start, subject, want in cases:
        try:
            got = select_conversation(convs, start, subject)
        except ValueError:
            got = None
        if got != want:
            bad.append(f"{start} {subject!r}: {got!r} != {want!r}")
    return bad


def signature_selftest() -> int:
    """署名区切りの後は隠し、本文の -- に続く審査上の条件は隠さない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    from measure_list_verbosity import split_parts
    cases = (("dash-continuation", "A license must improve.\n-- a visibly better license.\nOtherwise it may be rejected.", "Otherwise it may be rejected.", True),
             ("dash-exception", "Licensors may grant rights\n-- except patent rights.\nThis matters for review.", "This matters for review.", True),
             ("signature", "A complete message.\n-- \nHidden signature words.", "Hidden signature words.", False),
             ("bare-signature", "A complete message.\n--\nHidden signature words.", "Hidden signature words.", False),
             ("inline-dashes", "Text with -- an exception -- remains.", "an exception", True),
             ("ordinary", "A complete message without a signature.", "without a signature", True))
    bad = []
    with tempfile.TemporaryDirectory() as td:
        cache = Path(td)
        for label, body, needle, wanted in cases:
            raw = ("From sender at example.invalid  Sun Nov  1 00:00:00 2026\n"
                   "From: sender at example.invalid (Sender)\nDate: Sun, 01 Nov 2026 00:00:00 +0000\n"
                   "Subject: Signature control\n\n" + body + "\n")
            (cache / "license-review-2026-November.txt").write_text(raw, encoding="utf-8")
            output = io.StringIO()
            with patch.object(c, "CACHE", cache), patch.object(sys, "argv", [__file__, "--start", "2026-11-01", "--subject", "Signature control"]), contextlib.redirect_stdout(output):
                rc = main()
            prose = split_parts(raw)[1]
            if rc or (needle in output.getvalue()) != wanted or (needle in prose) != wanted:
                bad.append(label)
    print(f"signature self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--deciders-only", action="store_true")
    ap.add_argument("--max-words", type=int, default=600)
    o = ap.parse_args()
    if o.max_words <= 0:
        ap.error("--max-words は正の整数で指定する")
    convs = c.conversations()
    if not convs:
        print("STOP: アーカイブの写しが読めない。DOSSIER_ARCHIVE_CACHE=<写しの dir> を付ける")
        return 2
    try:
        g = select_conversation(convs, o.start, o.subject)
    except ValueError as exc:
        print(f"STOP: {exc}")
        return 2
    n_dec = words = cut = 0
    for i, (_when, date, frm, _title, body, *_loc) in enumerate(g, 1):
        dec = c.is_decider(frm)  # アドレスと MIME の表示名も照らす (#3896 と同じ判定・2026-11-23)
        n_dec += dec
        if o.deciders_only and not dec and i != 1:
            continue
        txt = clean(body)
        w = txt.split()
        # 最後の「出した本文」は実際に表示した語だけ。切って隠した語を読んだ量へ含めない。
        words += min(len(w), o.max_words)
        if len(w) > o.max_words:
            cut += 1
            txt = " ".join(w[:o.max_words]) + f" …[+{len(w) - o.max_words} 語]"
        name = re.sub(r"\s*<[^>]*>|\S+@\S+", "", frm).strip(' "()') or frm
        print(f"\n[{i}] {date[:31]} · {'★' if dec else ''}{name}\n{txt}")
    # 切った通の数を最後に出す (2026-11-16・30 の依頼): 2f と 9b は決める側の通を上限で切ったまま「論点なし」と読み、
    #   全文で読み直すと論点が出た。切ったことを末尾の 1 行で見えるようにする (出力の末尾だけを読んでも目に入る)
    print(f"\n# {o.start} {g[0][3]}: {len(g)} 通 (決める側 {n_dec}) · 出した本文 {words} 語"
          + (f" · ⚠ 上限 {o.max_words} 語で切った通 {cut} —— 論点の判断の前に全文で読む" if cut else ""))
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-signature"]:
        sys.exit(signature_selftest())
    sys.exit(main())

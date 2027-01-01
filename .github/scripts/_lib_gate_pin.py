"""_lib_gate_pin.py — 出す版を替える前の最後の門 (議題 29 の丁・議題 31): 本文・一覧・指示文・門の文を固定し、動けば日数を数え直す。

LICENSES/ACD-<版>-GATE.md が持つもの: 門の文 (GATE-TEXT の間)・読み手へ渡す指示文 (GATE-PROMPT の間)・固定の印 (GATE-PIN)・
結果 (GATE-RESULT)。CI の Check 504 は、作業中の草案の版の GATE.md について、印の 4 つの sha がいまの草案の本文・CHANGES・門の文・
指示文と一致することと、結果が高々 1 つで、結果の後に数え直していないことを見る。確定の道具は、日数・結果・git の履歴 (印の since より
後に本文・一覧・門の文・指示文が動いていないか。日は author と committer の新しい方。CI は浅い履歴なので確定の側で見る) を見る。印を書き直す道具は `moved_clauses.py --pin`。
"""
from __future__ import annotations

import datetime
import hashlib
import re
import subprocess
from pathlib import Path

from moved_clauses import ROOT, body_sha, working_draft

PIN = re.compile(r"<!-- GATE-PIN: version=(?P<v>\d+\.\d+) since=(?P<since>\d{4}-\d{2}-\d{2}) days=(?P<days>\d+) body-sha256=(?P<body>[0-9a-f]{64}) "
                 r"changes-sha256=(?P<changes>[0-9a-f]{64}) text-sha256=(?P<text>[0-9a-f]{64}) prompt-sha256=(?P<prompt>[0-9a-f]{64}) -->")
RESULT = re.compile(r"<!-- GATE-RESULT: (?:none|date=(?P<date>\d{4}-\d{2}-\d{2}) unlisted-high=(?P<high>\d+) partly-high=(?P<partly>\d+) "
                    r"listed-high=(?P<listed>\d+) listed-high-agreed=(?P<agreed>\d+) models=(?P<models>[^\s,]+,[^\s,]+) reports=(?P<reports>\S+)) -->")
MIN_DAYS = 7  # 議題 29 の丁。門の文の日数で、印の days がこれより短ければ止める
# 門の文が持つこと (議題 29 の丁・議題 31 の条件 1)。文を薄めた門を「同じ門」と呼ばせない
MUST_SAY = ("結果を見た後に選んだ門", "落ちたら", "1.4 のまま", "3 つ目の門は作らない", "1 回だけ", "PARTLY LISTED", "全員一致", "別の agent")
# 版によらない形で照らす (2026-12-04・統合の 1.6 の門の文・#7480): 上の句のうち 3 つは 1.5 の門の事情の語で、1.6 の門は「結果を見る前に
#   決めた門」「1.6 の門は 2 度読まない」と書くのが正しいのに、句を引用の形でしか入れられなかった。規則 (いつ決めた門かを述べる・
#   出す版はどれかのまま・読み直さない) は版によらないので、言い回しの候補のどれかで満たす。MUST_SAY は合成の門の文 (自己検査) に使う
MUST_SAY_RE = (r"結果を見(?:た後に選んだ|る前に決めた)門", r"落ちたら", r"\d+\.\d+ のまま", r"3 つ目の門は作らない|門は 2 度読まない",
               r"1 回だけ", r"PARTLY LISTED", r"全員一致", r"別の agent")


def must_say_selftest_errors() -> list[str]:
    """門の文の必須の句を版によらない形で満たすか (1.5 の言い回しと 1.6 の言い回しの両方・欠けた形は止める)。"""
    old = "\n".join(MUST_SAY)
    new = old.replace("結果を見た後に選んだ門", "結果を見る前に決めた門").replace("1.4 のまま", "1.6 のまま").replace(
        "3 つ目の門は作らない", "1.6 の門は 2 度読まない")
    miss = lambda s: [w for w, pat in zip(MUST_SAY, MUST_SAY_RE) if not re.search(pat, s)]
    errors = []
    if miss(old):
        errors.append(f"1.5 の言い回しで欠ける: {miss(old)}")
    if miss(new):
        errors.append(f"1.6 の言い回しで欠ける: {miss(new)}")
    if miss(new.replace("1.6 の門は 2 度読まない", "")) != ["3 つ目の門は作らない"]:
        errors.append("読み直さない句の欠けを止めない")
    if miss(new.replace("結果を見る前に決めた門", "")) != ["結果を見た後に選んだ門"]:
        errors.append("いつ決めた門かの句の欠けを止めない")
    return errors


def failed(r: re.Match) -> bool:
    """結果が不合格か: 一覧に無い HIGH・PARTLY LISTED の HIGH が 1 以上、または一覧に在る HIGH に全員一致で残すと決めていないものがある。"""
    return bool(int(r["high"]) or int(r["partly"]) or int(r["listed"]) != int(r["agreed"]))


def high_problem(high: int, r: re.Match | None) -> str | None:
    """EFFECT-DIFF の印の high (読みが残した HIGH の実数) が通ってよい数か。r = GATE-RESULT (GATE.md の無い版は None)。

    GATE.md の無い版は 0 だけ (議題 24)。合格の結果が在る版は、結果の listed-high と同じ実数だけ (0 と書かせない・議題 31)。
    """
    if r is not None and r["date"] and failed(r):
        # 落ちた門 (2026-12-04 の読み・席 A が無い HIGH 2): EFFECT-DIFF の印は合格のときだけ書く (EFFECT-DIFF.md の宣言)。
        #   以前は落ちた結果でも high=0 なら通り、「0 と書く誘因」を落ちた側に残していた
        return f"門に落ちている (GATE-RESULT)。EFFECT-DIFF の印は合格のときだけ書く (high={high})"
    if r is None or not r["date"]:
        return f"HIGH の差が {high} 件残っている" if high else None
    if high != int(r["listed"]):
        return f"印の HIGH {high} 件が、門の結果の一覧に在る HIGH {r['listed']} 件と違う (残した実数を書く)"
    return None


def gate_result(v: str) -> re.Match | None:
    f = gate_file(v)
    return RESULT.search(f.read_text(encoding="utf-8")) if f.exists() else None


def _block(text: str, tag: str) -> str | None:
    """区切りの中身。開き・閉じの印を 1 つずつ数え、ちょうど 1 組 (開き → 閉じ) でなければ None (2026-12-03・PR 5206 の書き直し)。

    完成した組だけを数えると、後ろに足した閉じ忘れの開き・孤立した閉じ・入れ子を見落とし、固定した中身の外に門の文を書き足せた。

    >>> _block("<!-- GATE-TEXT -->\\na\\n<!-- /GATE-TEXT -->", "GATE-TEXT")
    'a'
    >>> [_block(s, "GATE-TEXT") for s in ("<!-- GATE-TEXT -->\\na\\n<!-- /GATE-TEXT -->\\n<!-- GATE-TEXT -->",
    ...                                   "<!-- GATE-TEXT -->\\na\\n<!-- /GATE-TEXT -->\\n<!-- /GATE-TEXT -->",
    ...                                   "<!-- GATE-TEXT -->\\n<!-- GATE-TEXT -->\\na\\n<!-- /GATE-TEXT -->")]
    [None, None, None]
    """
    if re.findall(rf"<!--\s*(/?)\s*{re.escape(tag)}(?=[\s:>]|$)", text) != ["", "/"]:
        return None
    m = re.search(rf"<!-- {tag} -->\n(.*?)\n<!-- /{tag} -->", text, re.S)
    return m.group(1) if m else None


def _sha(s: str) -> str:
    return hashlib.sha256(" ".join(s.split()).encode()).hexdigest()


def gate_file(v: str) -> Path:
    return ROOT / "LICENSES" / f"ACD-{v}-GATE.md"


def report_problem(reference: str, root: Path) -> str | None:
    """結果の生の報告が、repo 内で読める非空のテキストであることを確かめる。

    >>> from tempfile import TemporaryDirectory
    >>> with TemporaryDirectory() as d:
    ...     root = Path(d)
    ...     for msg in (" ", "Report"):
    ...         _ = (root / "raw").write_text(msg, encoding="utf-8-sig")
    ...         print(report_problem("raw", root) is None)
    False
    True
    """
    try:
        path = (root / reference).resolve()
        if not path.is_relative_to(root.resolve()):
            return f"結果の報告 {reference} がリポジトリの外を指す"
        if not path.is_file():
            return f"結果の報告 {reference} が通常のファイルでないか存在しない"
        if not path.read_text(encoding="utf-8-sig").strip():
            return f"結果の報告 {reference} が空か空白だけ (生の出力が無い)"
    except (OSError, ValueError) as exc:
        return f"結果の報告 {reference} をテキストとして読めない: {exc}"
    return None


def report_selftest_errors() -> list[str]:
    """実際の門を使わず、報告の所在と非空性を一時ファイルで対照する。"""
    import tempfile
    errors = []
    with tempfile.TemporaryDirectory(prefix="acd-report-evidence-") as directory:
        root = Path(directory) / "repo"
        reports = root / "reports"
        reports.mkdir(parents=True)
        path = reports / "reading.txt"
        for label, content, invalid in (("nonempty", b"Synthetic report.\n", False), ("empty", b"", True),
                                        ("whitespace", b" \t\n", True), ("not-utf8", b"\xff", True)):
            path.write_bytes(content)
            if bool(report_problem("reports/reading.txt", root)) != invalid:
                errors.append(label)
        path.write_text("Synthetic report.\n", encoding="utf-8")
        outside = root.parent / "outside.txt"
        outside.write_text("External file.\n", encoding="utf-8")
        (reports / "inside-link.txt").symlink_to(path)
        (reports / "outside-link.txt").symlink_to(outside)
        for label, reference, invalid in (("missing", "reports/missing.txt", True), ("directory", "reports", True),
                                           ("inside-absolute", str(path), False), ("outside-absolute", str(outside), True),
                                           ("outside-relative", "../outside.txt", True),
                                           ("inside-symlink", "reports/inside-link.txt", False),
                                           ("outside-symlink", "reports/outside-link.txt", True)):
            if bool(report_problem(reference, root)) != invalid:
                errors.append(label)
    return errors


def marker_selftest_errors() -> list[str]:
    """区切りと印の数え方 (2026-12-03・PR 5206 の書き直し) を、一時の GATE.md で当てる (本物の門は読まない)。

    区切りの閉じ忘れ・孤立した閉じ・入れ子は読めないとし、印・結果の marker が読めない形を含めて 2 つ在れば止める。"""
    import sys
    import tempfile
    from unittest.mock import patch
    errors = []
    text = "<!-- GATE-TEXT -->\n" + "\n".join(MUST_SAY) + "\n<!-- /GATE-TEXT -->\n<!-- GATE-PROMPT -->\nPrompt.\n<!-- /GATE-PROMPT -->\n"
    for label, extra, broken in (("組が 1 つ", "", False), ("閉じ忘れの開き", "<!-- GATE-TEXT -->\n", True),
                                 ("孤立した閉じ", "<!-- /GATE-PROMPT -->\n", True)):
        if (_block(text + extra, "GATE-TEXT") is None or _block(text + extra, "GATE-PROMPT") is None) != broken:
            errors.append(f"区切り: {label}")
    with tempfile.TemporaryDirectory(prefix="acd-gate-markers-") as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        gate = root / "LICENSES" / "ACD-9.9-GATE.md"
        for label, tail, want in (("印も結果も 1 つ", "<!-- GATE-PIN: pending -->\n<!-- GATE-RESULT: none -->\n", False),
                                  ("読めない結果を足す", "<!-- GATE-PIN: pending -->\n<!-- GATE-RESULT: none -->\n<!-- GATE-RESULT: date=bad -->\n", True),
                                  ("読めない印を足す", "<!-- GATE-PIN: pending -->\n<!-- GATE-PIN: version=9.9 -->\n<!-- GATE-RESULT: none -->\n", True)):
            gate.write_text(text + tail, encoding="utf-8")
            with patch.object(sys.modules[__name__], "ROOT", root):
                got = any("marker" in problem for problem in (pin_problems("9.9") or []))
            if got != want:
                errors.append(f"印の数え方: {label}")
    return errors


def current(v: str, gate_text: str) -> dict[str, str]:
    """いまの 4 つの sha。"""
    draft = (ROOT / "LICENSES" / f"ACD-{v}-DRAFT.txt").read_text(encoding="utf-8")
    changes = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    # 一覧は案内の行が名指す冊を元の位置へ戻した文で数える (2026-12-09・機械層): 議題 93 で第 1 部 (FROM-<直前の確定版>) を別の冊へ
    #   移してから、生の file の sha は分けた冊の編集を拾わず、印が「一覧は動いていない」と言えた。案内の行の無い一覧 (1.5 まで) は同じ sha
    # 比べる相手の違う冊は差し込まない (gate_list・2026-12-25)。読み手に渡す文と同じ関数で数える
    from _lib_draft_counts import gate_list
    return {"body": body_sha(draft), "changes": _sha(gate_list(changes)) if changes.exists() else "",
            "text": _sha(_block(gate_text, "GATE-TEXT") or ""), "prompt": _sha(_block(gate_text, "GATE-PROMPT") or "")}


def pin_problems(v: str) -> list[str] | None:
    """Check 504 の本体。GATE.md が無ければ None (門を置いていない版)。"""
    f = gate_file(v)
    if not f.exists():
        return None
    t = f.read_text(encoding="utf-8")
    text, prompt = _block(t, "GATE-TEXT"), _block(t, "GATE-PROMPT")
    if text is None or prompt is None:
        return ["門の文 (GATE-TEXT) か指示文 (GATE-PROMPT) の区切りが 1 組でない"]
    out = [f"門の文に「{w}」(またはその版によらない形 /{pat}/) が無い" for w, pat in zip(MUST_SAY, MUST_SAY_RE) if not re.search(pat, text)]
    # 読めた印だけを数えると、正しい結果の後ろに足した読めない形の結果・閉じ忘れを見落とす (2026-12-03・PR 5206 の書き直し)
    raw_pins, raw_results = (len(re.findall(rf"<!--\s*{tag}\b", t)) for tag in ("GATE-PIN", "GATE-RESULT"))
    if raw_pins != 1 or raw_results != 1:
        return out + [f"印の marker が {raw_pins} 個・結果の marker が {raw_results} 個 (読めない形・閉じ忘れを含めて、どちらも 1 個)"]
    pins, results = list(PIN.finditer(t)), list(RESULT.finditer(t))
    if not pins and t.count("<!-- GATE-PIN: pending -->") == 1 and len(results) == 1 and not results[0]["date"]:
        return out  # まだ数え始めていない (門の文の必須の句だけを見る。確定の道具は印が無いので止まる)
    if len(pins) != 1 or len(results) != 1:
        return out + [f"印 (GATE-PIN) が {len(pins)} 個・結果 (GATE-RESULT) が {len(results)} 個 (どちらも 1 個。結果は 1 回だけ)"]
    p, r = pins[0], results[0]
    if p["v"] != v:
        out.append(f"印の版 {p['v']} が {v} でない")
    if int(p["days"]) < MIN_DAYS:
        out.append(f"印の日数 {p['days']} が {MIN_DAYS} より短い (門の文の日数を印で縮めている)")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    if p["since"] > today or (r["date"] or "") > today:
        out.append("固定の日か結果の日が未来 (UTC)。まだ起きていないことを書いている")
    if r["date"]:
        # 門は終わった: 合否は確定の道具が見る。読んだものが固定したものと違う (結果の後に数え直した) なら止める
        if r["date"] < p["since"]:
            out.append("結果の日が固定の日より前 (結果を見た後に固定し直している。読みは 1 回だけ)")
        elif (datetime.date.fromisoformat(r["date"]) - datetime.date.fromisoformat(p["since"])).days < int(p["days"]):
            out.append(f"固定から {p['days']} 日たつ前に読んでいる")
        if problem := report_problem(r["reports"], ROOT):
            out.append(problem)
        if failed(r):
            return out  # 落ちた門: 草案は次の版のために動いてよいので sha は照らさない (確定は gate_problems が止める)
    now = current(v, t)
    out += [f"{k}-sha256 がいまの{n}と違う (動かしたら `moved_clauses.py --pin` で日数を数え直す)"
            for k, n in (("body", "草案の本文"), ("changes", "変更の一覧"), ("text", "門の文"), ("prompt", "指示文")) if p[k] != now[k]]
    return out


def _git(*args: str) -> str:
    """履歴を取れなかった結果を、変更や過去の結果が無いことと区別する。"""
    return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True, check=True).stdout


def _historical_text(commit: str, rel: str) -> str | None:
    # 削除の commit には file が無い。それ以外の git show の失敗は履歴の欠落として呼び手へ返す。
    if not _git("ls-tree", "-z", "--name-only", commit, "--", rel).strip("\0"):
        return None
    return _git("show", f"{commit}:{rel}")


def _gate_material_sha(text: str) -> str:
    """門の文 (GATE-TEXT) と指示文 (GATE-PROMPT) の中身だけの sha。結果・印・説明の追記は固定の中身の変更と数えない。"""
    return _sha(_block(text, "GATE-TEXT") or "") + _sha(_block(text, "GATE-PROMPT") or "")


def _moved_after(v: str, since: str) -> list[str]:
    """印の since (UTC の日) より後に書かれた commit で、本文・一覧・門の文・指示文の中身が動いていればその file。

    日は author と committer の新しい方 (議題 59: rebase merge は committer の日を替え、author の日は書き換えられる —— 片方だけを昔に
    した形を見落とさない)。門の文と指示文は GATE.md の区切りの中だけを比べる (結果の欄・印・説明の追記は動いてよい・2026-12-03 に
    PR 5206 の書き直しで足した: それまでは固定の 4 つのうち本文と一覧しか履歴を見ず、門の文を動かして戻す形が素通りした)。
    **限界**: 両方の日を昔にした形は見えない。その形でも sha が変わるので、印の差分は必ず残る。
    """
    out = []
    from _lib_draft_counts import gate_list_names  # 読み手に渡す一覧と同じ判定 (差し込まない冊は印の対象でない・2026-12-26)
    ch = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    merged = [(f"LICENSES/{n}", _sha) for n in gate_list_names(ch.read_text(encoding="utf-8"))] if ch.exists() else []
    for rel, sha in ((f"LICENSES/ACD-{v}-DRAFT.txt", body_sha), (f"LICENSES/CHANGES-ACD-{v}.txt", _sha), *merged,
                     (f"LICENSES/ACD-{v}-GATE.md", _gate_material_sha)):
        log = _git("log", "--full-history", "--format=%H %aI %cI", "--", rel).splitlines()
        if not log:
            raise ValueError(f"{rel} の履歴が無い (固定期間を確認できない)")
        for ln in filter(None, log):
            h, at, ct = ln.split()
            day = max(datetime.datetime.fromisoformat(x).astimezone(datetime.timezone.utc).date() for x in (at, ct)).isoformat()
            if day <= since:
                continue  # author の日は履歴の順に単調でない。ここで打ち切ると、より新しい日の祖先を見落とす
            parents = _git("rev-list", "--parents", "-n", "1", h).split()[1:]
            before = _historical_text(parents[0], rel) if parents else None
            after = _historical_text(h, rel)
            if before is None or after is None or sha(before) != sha(after):
                out.append(f"{rel} が {day} ({h[:8]}) に動いた")
                break
    return out


def pin_day_problem(before: str, after: str, today: str) -> str | None:
    """PR が印を打つ (書き換える) なら、印の since が main に入れる日 (UTC) と同じか。違えば理由。

    rebase merge は commit の committer の日を入れた日に書き換え、_moved_after は author と committer の新しい方を見る。since より後の日に
    入れると、印と一緒に入る一覧の直しが「固定の後に動いた」と数えられ、7 日が数え直しになる (2026-12-26 の #21656: 検査は全部緑のまま
    UTC の日付が変わる 1 時間前まで待っていて、人が気づいて止めた)。since が先の日なら、日数を短く見せる。

    >>> P = ("<!-- GATE-PIN: version=9.9 since={} days=7 body-sha256=" + "a" * 64 + " changes-sha256=" + "b" * 64
    ...      + " text-sha256=" + "c" * 64 + " prompt-sha256=" + "d" * 64 + " -->").format
    >>> pin_day_problem("<!-- GATE-PIN: pending -->", P("2026-12-26"), "2026-12-26")
    >>> pin_day_problem("<!-- GATE-PIN: pending -->", P("2026-12-26"), "2026-12-27")
    '印の since は 2026-12-26 で、main に入れる日 (UTC) は 2026-12-27'
    >>> pin_day_problem("", P("2026-12-28"), "2026-12-27")
    '印の since は 2026-12-28 で、main に入れる日 (UTC) は 2026-12-27'
    >>> pin_day_problem(P("2026-12-26"), P("2026-12-26") + " 印の外の追記", "2026-12-30")  # 印に触らない PR は止めない
    >>> pin_day_problem(P("2026-12-26"), "<!-- GATE-PIN: pending -->", "2026-12-30")  # 印を外す PR も止めない
    """
    a, b = PIN.search(before), PIN.search(after)
    if not b or (a and a.group(0) == b.group(0)) or b["since"] == today:
        return None
    return f"印の since は {b['since']} で、main に入れる日 (UTC) は {today}"


def _results_in_history(v: str) -> set[tuple[str, ...]]:
    """GATE.md の履歴に現れた、日付つきの結果の (日・数・模型) の集合。reports の path の直しは別の結果に数えない。"""
    rel = f"LICENSES/{gate_file(v).name}"
    out = set()
    for h in _git("log", "--full-history", "--format=%H", "--", rel).split():
        for m in RESULT.finditer(_historical_text(h, rel) or ""):
            if m["date"]:
                out.add(result_key(m))
    return out


def result_key(m: re.Match) -> tuple[str, ...]:
    return tuple(m[k] for k in ("date", "high", "partly", "listed", "agreed", "models"))


def history_problems(v: str, since: str, result: re.Match) -> list[str]:
    """完全な履歴だけで固定期間と一度だけの読みを確かめる。取れなければ停止する。"""
    try:
        if _git("rev-parse", "--is-shallow-repository").strip() != "false":
            return ["git の履歴が浅いか完全性を判定できない。完全な履歴で固定期間と過去の結果を確かめる"]
        bad = _moved_after(v, since)
        past = _results_in_history(v) | ({result_key(result)} if result["date"] else set())
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        return [f"git の履歴を検証できない: {exc}"]
    if len(past) > 1 or (past and not result["date"]):
        bad.append(f"読みの結果が履歴で {len(past)} 通り在る・または一度書いた結果が消えている (読みは 1 回だけ): {sorted(past)}")
    return bad


def history_selftest_errors() -> list[str]:
    """実際の一時git履歴で、日付の逆転・削除済み結果・浅い履歴を試す (本物の門は読まない)。"""
    import os
    import sys
    import tempfile
    from unittest.mock import patch
    errors = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "full"
        root.mkdir()
        lic = root / "LICENSES"
        lic.mkdir()

        def git(*args: str, day: str = "2026-11-20", committed: str | None = None) -> None:
            env = dict(os.environ, GIT_AUTHOR_DATE=day + "T12:00:00+00:00",
                       GIT_COMMITTER_DATE=(committed or day) + "T12:00:00+00:00")
            subprocess.run(["git", "-c", "user.name=Gate fixture", "-c", "user.email=gate@example.invalid",
                            "-c", "commit.gpgsign=false", *args], cwd=root, env=env, check=True, capture_output=True)

        def commit(message: str, day: str = "2026-11-20", committed: str | None = None) -> None:
            git("add", ".")
            git("commit", "-qm", message, day=day, committed=committed)

        git("init", "-q")
        draft, changes, gate = (lic / name for name in ("ACD-1.5-DRAFT.txt", "CHANGES-ACD-1.5.txt", "ACD-1.5-GATE.md"))
        prefix = "header\n" + "-" * 80 + "\n"
        draft.write_text(prefix + "  1.1 Old.\n", encoding="utf-8")
        changes.write_text("changes\n", encoding="utf-8")
        none = "<!-- GATE-RESULT: none -->"
        material = "<!-- GATE-TEXT -->\nFixed gate.\n<!-- /GATE-TEXT -->\n<!-- GATE-PROMPT -->\nFixed prompt.\n<!-- /GATE-PROMPT -->\n"
        gate.write_text(material + none, encoding="utf-8")
        commit("baseline")
        with patch.object(sys.modules[__name__], "ROOT", root):
            if history_problems("1.5", "2026-11-27", RESULT.search(none)):
                errors.append("complete unchanged history was rejected")
            # 門の文の外 (説明の追記) だけを動かすのは固定の中身の変更でない。門の文・指示文を動かして戻すのは変更 (PR 5206 の書き直し)
            gate.write_text(material + none + "\nExplanation added after the pin.\n", encoding="utf-8")
            commit("note outside the fixed blocks", "2026-11-28")
            if _moved_after("1.5", "2026-11-27"):
                errors.append("a note outside GATE-TEXT / GATE-PROMPT was counted as moving the fixed material")
            for old_text, new_text in (("Fixed gate.", "Changed gate."), ("Fixed prompt.", "Changed prompt.")):
                gate.write_text((material + none).replace(old_text, new_text), encoding="utf-8")
                commit("change fixed material", "2026-11-28")
                gate.write_text(material + none, encoding="utf-8")
                commit("restore fixed material", "2026-11-28")
                if not any("GATE.md" in moved for moved in _moved_after("1.5", "2026-11-27")):
                    errors.append(f"changing and restoring {old_text!r} was not seen")
            # 議題 59: author の日が固定の前でも committer の日が後なら、固定期間の中の変更と数える
            changes.write_text("changes rewritten\n", encoding="utf-8")
            commit("old author date, new committer date", "2026-11-20", committed="2026-11-29")
            if not any("CHANGES" in moved for moved in _moved_after("1.5", "2026-11-27")):
                errors.append("an old author date hid a change committed after the pin")
            draft.write_text(prefix + "  1.1 New.\n", encoding="utf-8")
            commit("new body", "2026-11-29")
            draft.write_text("updated " + prefix + "  1.1 New.\n", encoding="utf-8")
            commit("older author header")
            if not _moved_after("1.5", "2026-11-27"):
                errors.append("out-of-order author dates concealed a changed body")
            # 2026-12-09: 案内の行が名指す冊 (議題 93) の項も一覧の印に入り、冊の編集も固定期間の中の変更と数える
            moved_part = lic / "CHANGES-ACD-1.5-FROM-1.4.txt"
            changes.write_text("changes\n  (The changes from ACD-1.4 are in LICENSES/CHANGES-ACD-1.5-FROM-1.4.txt.)\n", encoding="utf-8")
            moved_part.write_text("Title\n\n  Changes in this draft\n  item A\n", encoding="utf-8")
            commit("split the list", "2026-11-20")
            before_sha = current("1.5", material)["changes"]
            moved_part.write_text("Title\n\n  Changes in this draft\n  item B\n", encoding="utf-8")
            commit("edit the moved part", "2026-11-29")
            if current("1.5", material)["changes"] == before_sha:
                errors.append("the list's pin did not cover the part the pointer line names")
            if not any("FROM-1.4" in moved for moved in _moved_after("1.5", "2026-11-27")):
                errors.append("an edit to the part the pointer line names was not seen in the fixed period")
            # 2026-12-26: 題の相手 (1.3) と違う版からの差の冊は、読み手に渡す一覧に差し込まれない。その冊の編集は固定の中身の変更でない
            linked = changes.read_text(encoding="utf-8")
            changes.write_text(linked.replace("changes\n", "ACD-1.5 -- CHANGES FROM ACD-1.3 (DRAFT).\n", 1), encoding="utf-8")
            if any("FROM-1.4" in moved for moved in _moved_after("1.5", "2026-11-27")):
                errors.append("a list that is not handed to the readers was counted as fixed material")
            changes.write_text(linked, encoding="utf-8")
            gate.write_text("<!-- GATE-RESULT: date=2026-11-28 unlisted-high=0 partly-high=0 listed-high=0 "
                            "listed-high-agreed=0 models=one,two reports=fixture.txt -->", encoding="utf-8")
            commit("synthetic result")
            gate.unlink()
            commit("delete synthetic result")
            if not any("消えている" in problem for problem in history_problems("1.5", "2026-12-01", RESULT.search(none))):
                errors.append("deleted result disappeared from the history")
            with patch.object(sys.modules[__name__], "_git", side_effect=subprocess.CalledProcessError(2, ["git", "log"])):
                if not any("検証できない" in problem for problem in history_problems("1.5", "2026-12-01", RESULT.search(none))):
                    errors.append("git failure was treated as an empty history")
            if not history_problems("1.6", "2026-12-01", RESULT.search(none)):
                errors.append("unrecorded files were treated as fixed history")
        shallow = Path(td) / "shallow"
        git("clone", "-q", "--depth=1", root.as_uri(), str(shallow))
        with patch.object(sys.modules[__name__], "ROOT", shallow):
            if not any("浅い" in problem for problem in history_problems("1.5", "2026-12-01", RESULT.search(none))):
                errors.append("shallow clone concealed older results")
    return errors


def gate_problems(v: str, today: datetime.date | None = None) -> list[str]:
    """確定の道具の門: 印・日数・結果・履歴。"""
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    bad = pin_problems(v)
    if bad is None:
        return [f"{gate_file(v).name} が無い (出す版を替える前の門・議題 29 の丁)"]
    t = gate_file(v).read_text(encoding="utf-8")
    p, r = PIN.search(t), RESULT.search(t)
    if not p or not r:
        return bad + ["固定の印 (GATE-PIN) がまだ打たれていない"]
    left = (datetime.date.fromisoformat(p["since"]) + datetime.timedelta(days=int(p["days"])) - today).days
    if left > 0:
        bad.append(f"固定 ({p['since']}) から {p['days']} 日のうち、あと {left} 日残っている")
    # 「1 回だけ」(議題 31 の条件): 一度書いた結果を消して読み直した・書き換えた形は、いまの file だけ見ても分からない
    bad += history_problems(v, p["since"], r)
    if not r["date"]:
        bad.append("読みの結果 (GATE-RESULT) が無い")
    elif failed(r):
        bad.append(f"門に落ちている (一覧に無い HIGH {r['high']}・PARTLY LISTED の HIGH {r['partly']}・一覧に在る HIGH {r['listed']} のうち全員一致で"
                   f"残すもの {r['agreed']})。出す版は替えず、3 つ目の門は作らない")
    return bad


def pin_blockers(licenses: Path, v: str) -> list[str]:
    r"""GATE-PIN を打たない理由 (議題 120・2026-12-14・ドシエの発議): 台帳の「開いている」行が在れば、その LH の番号を名指す。
    門は本文を固定して 7 日後に 1 回だけ読むので、開いている隙を残したまま固定すると、閉じる便が本文を動かした日に固定が崩れる
    (読み直しは 1 回だけ —— 議題 31)。台帳の無い版は止めない。

    >>> import tempfile
    >>> h = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    >>> r = lambda n, s: f"| LH-{n} | L1 | 1.1 | x | y | 全般 | — | — | {s} |\n"
    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     a = pin_blockers(L, "9.6")
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "残る（政策で残す）") + r(2, "閉じた（効果が 1 つに決まる）"))
    ...     b = pin_blockers(L, "9.6")
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "開いている") + r(3, "開いている（起草の問い）"))
    ...     c = pin_blockers(L, "9.6")
    >>> a, b
    ([], [])
    >>> c
    ['台帳の開いている行 2 (LH-1・LH-3) —— 閉じてから GATE-PIN を打つ (議題 120)']

    列の崩れた行 (状態を読めない) も止める —— 黙って外すと、開いている行が崩れたまま通る (ドシエの反例):

    >>> with tempfile.TemporaryDirectory() as td:
    ...     L = Path(td)
    ...     _ = (L / "ACD-9.6-LEGAL-HOLES.md").write_text(h + r(1, "閉じた（x）") + "| LH-4 | L1 | 1.1 | x | 開いている |\n")
    ...     d = pin_blockers(L, "9.6")
    >>> d
    ['台帳の列の崩れた行 1 (LH-4) —— 状態を読めないので、直してから GATE-PIN を打つ (議題 120)']
    """
    if not any(licenses.glob("ACD-*-LEGAL-HOLES.md")):  # どの版の台帳も無い木 (台帳の道具を持たない作り物の木・moved_clauses の
        return []                                       #   command-self-test) は止めない —— import の前に返す
    from _lib_legal_holes import ledger_paths, ledger_text, rows
    #   版の台帳の有無は ledger_paths で見る (2026-12-22: 名を直に作ると、1.6 の台帳を引き継ぐ 1.7 の作業場で「台帳の無い版」として黙った)
    if not ledger_paths(licenses, v):
        return []
    rs = rows(ledger_text(licenses, v))
    ids = sorted({r["LH"] for r in rs if "_bad" not in r and r["状態"].startswith("開いている")}, key=lambda x: int(x[3:]))
    # 列の崩れた行は状態を読めないので、開いているかもしれない行として止める (2026-12-14・ドシエの反例: 黙って外すと、状態が
    #   「開いている」でも列が崩れていれば数えられず GATE-PIN が通る —— 安全網の規律 (3)「無いと黙る」gate にしない)
    bad = sorted({r["LH"] for r in rs if "_bad" in r}, key=lambda x: int(x[3:]) if x[3:].isdigit() else 0)
    out = [f"台帳の開いている行 {len(ids)} ({'・'.join(ids)}) —— 閉じてから GATE-PIN を打つ (議題 120)"] if ids else []
    out += [f"台帳の列の崩れた行 {len(bad)} ({'・'.join(bad)}) —— 状態を読めないので、直してから GATE-PIN を打つ (議題 120)"] if bad else []
    return out


def repin(today: datetime.date | None = None) -> str:
    """印の 4 つの sha と since を、いまの草案・一覧・文で書き直す (動かした日に数え直す)。結果が在れば書き直さない。"""
    d = working_draft()
    v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
    f = gate_file(v)
    t = f.read_text(encoding="utf-8")
    r = RESULT.search(t)
    if r and r["date"]:
        raise SystemExit("結果 (GATE-RESULT) が在る。読みは 1 回だけなので、数え直さない")
    blockers = pin_blockers(d.parent, v)
    if blockers:
        raise SystemExit("GATE-PIN を打たない: " + " / ".join(blockers))
    p = PIN.search(t)
    now = current(v, t)
    day = (today or datetime.datetime.now(datetime.timezone.utc).date()).isoformat()
    if p and all(p[k] == now[k] for k in now):
        return f"動いていない (since={p['since']} のまま)"
    days = p["days"] if p else "7"
    new = (f"<!-- GATE-PIN: version={v} since={day} days={days} body-sha256={now['body']} changes-sha256={now['changes']} "
           f"text-sha256={now['text']} prompt-sha256={now['prompt']} -->")
    t = PIN.sub(new, t, 1) if p else t.replace("<!-- GATE-PIN: pending -->", new, 1)
    f.write_text(t, encoding="utf-8")
    return f"固定した: since={day}"

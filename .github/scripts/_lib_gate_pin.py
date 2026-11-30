"""_lib_gate_pin.py — 出す版を替える前の最後の門 (議題 29 の丁・議題 31): 本文・一覧・指示文・門の文を固定し、動けば日数を数え直す。

LICENSES/ACD-<版>-GATE.md が持つもの: 門の文 (GATE-TEXT の間)・読み手へ渡す指示文 (GATE-PROMPT の間)・固定の印 (GATE-PIN)・
結果 (GATE-RESULT)。CI の Check 504 は、作業中の草案の版の GATE.md について、印の 4 つの sha がいまの草案の本文・CHANGES・門の文・
指示文と一致することと、結果が高々 1 つで、結果の後に数え直していないことを見る。確定の道具は、日数・結果・git の履歴 (印の since より
後に本文・一覧・門の文・指示文が動いていないか。CI は浅い履歴なので確定の側で見る) を見る。印を書き直す道具は `moved_clauses.py --pin`。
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


def failed(r: re.Match) -> bool:
    """結果が不合格か: 一覧に無い HIGH・PARTLY LISTED の HIGH が 1 以上、または一覧に在る HIGH に全員一致で残すと決めていないものがある。"""
    return bool(int(r["high"]) or int(r["partly"]) or int(r["listed"]) != int(r["agreed"]))


def high_problem(high: int, r: re.Match | None) -> str | None:
    """EFFECT-DIFF の印の high (読みが残した HIGH の実数) が通ってよい数か。r = GATE-RESULT (GATE.md の無い版は None)。

    GATE.md の無い版は 0 だけ (議題 24)。合格の結果が在る版は、結果の listed-high と同じ実数だけ (0 と書かせない・議題 31)。
    """
    if r is None or not r["date"] or failed(r):
        return f"HIGH の差が {high} 件残っている" if high else None
    if high != int(r["listed"]):
        return f"印の HIGH {high} 件が、門の結果の一覧に在る HIGH {r['listed']} 件と違う (残した実数を書く)"
    return None


def gate_result(v: str) -> re.Match | None:
    f = gate_file(v)
    return RESULT.search(f.read_text(encoding="utf-8")) if f.exists() else None


def _block(text: str, tag: str) -> str | None:
    # 完成した組だけを数えると、後続の閉じ忘れや孤立した閉じ印を無視してしまう。
    boundaries = re.findall(rf"<!--\s*(/?)\s*{re.escape(tag)}(?=[\s:>]|$)", text)
    if boundaries != ["", "/"]:
        return None
    match = re.search(rf"<!-- {tag} -->\n(.*?)\n<!-- /{tag} -->", text, re.S)
    if not match or re.search(r"<!--\s*/?\s*GATE-(?:TEXT|PROMPT)\b", match.group(1)):
        return None
    return match.group(1)


def _sha(s: str) -> str:
    return hashlib.sha256(" ".join(s.split()).encode()).hexdigest()


def gate_file(v: str) -> Path:
    return ROOT / "LICENSES" / f"ACD-{v}-GATE.md"


def current(v: str, gate_text: str) -> dict[str, str]:
    """いまの 4 つの sha。"""
    draft = (ROOT / "LICENSES" / f"ACD-{v}-DRAFT.txt").read_text(encoding="utf-8")
    changes = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    return {"body": body_sha(draft), "changes": _sha(changes.read_text(encoding="utf-8")) if changes.exists() else "",
            "text": _sha(_block(gate_text, "GATE-TEXT") or ""), "prompt": _sha(_block(gate_text, "GATE-PROMPT") or "")}


def pin_problems(v: str, today: datetime.date | None = None) -> list[str] | None:
    """Check 504 の本体。GATE.md が無ければ None (門を置いていない版)。"""
    f = gate_file(v)
    if not f.exists():
        return None
    t = f.read_text(encoding="utf-8")
    text, prompt = _block(t, "GATE-TEXT"), _block(t, "GATE-PROMPT")
    if text is None or prompt is None:
        return ["門の文 (GATE-TEXT) か指示文 (GATE-PROMPT) の区切りが 1 組でない"]
    out = [f"門の文に「{w}」が無い" for w in MUST_SAY if w not in text]
    pins, results = list(PIN.finditer(t)), list(RESULT.finditer(t))
    # 読めた印だけ数えると、正しい結果に続く不正な結果・閉じ忘れを無視してしまう。
    pin_count = len(re.findall(r"<!--\s*GATE-PIN:", t))
    result_count = len(re.findall(r"<!--\s*GATE-RESULT:", t))
    if pin_count != 1 or result_count != 1:
        return out + [f"印の marker が {pin_count} 個・結果の marker が {result_count} 個 (形の不正・閉じ忘れを含め、各1個が必要)"]
    if not pins and t.count("<!-- GATE-PIN: pending -->") == 1 and len(results) == 1 and not results[0]["date"]:
        return out  # まだ数え始めていない (門の文の必須の句だけを見る。確定の道具は印が無いので止まる)
    if len(pins) != 1 or len(results) != 1:
        return out + [f"印 (GATE-PIN) が {len(pins)} 個・結果 (GATE-RESULT) が {len(results)} 個 (どちらも 1 個。結果は 1 回だけ)"]
    p, r = pins[0], results[0]
    if p["v"] != v:
        out.append(f"印の版 {p['v']} が {v} でない")
    if int(p["days"]) < MIN_DAYS:
        out.append(f"印の日数 {p['days']} が {MIN_DAYS} より短い (門の文の日数を印で縮めている)")
    try:
        since = datetime.date.fromisoformat(p["since"])
        result_day = datetime.date.fromisoformat(r["date"]) if r["date"] else None
    except ValueError:
        return out + ["固定の日か結果の日が実在する日付でない"]
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    if since > today or (result_day is not None and result_day > today):
        out.append("固定の日か結果の日が未来 (UTC)。まだ起きていないことを書いている")
    if r["date"]:
        # 門は終わった: 合否は確定の道具が見る。読んだものが固定したものと違う (結果の後に数え直した) なら止める
        if result_day < since:
            out.append("結果の日が固定の日より前 (結果を見た後に固定し直している。読みは 1 回だけ)")
        elif (result_day - since).days < int(p["days"]):
            out.append(f"固定から {p['days']} 日たつ前に読んでいる")
        if not (ROOT / r["reports"]).is_file():
            out.append(f"結果の報告 {r['reports']} が file として存在しない")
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
    if not _git("ls-tree", "--name-only", commit, "--", rel).strip():
        return None
    return _git("show", f"{commit}:{rel}")



def _gate_material_sha(text: str) -> str:
    """門の文と指示文だけ。結果・固定印・説明の追記を固定内容の変更と数えない。"""
    return _sha(_block(text, "GATE-TEXT") or "") + _sha(_block(text, "GATE-PROMPT") or "")

def fixed_material_history_selftest_errors() -> list[str]:
    """一時gitで4つの固定対象を照合し、結果/説明だけの追記と区別する。"""
    import os
    import sys
    import tempfile
    from unittest.mock import patch
    bad = []
    for case in ("unchanged", "gate-text", "prompt", "outside-note"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lic = root / "LICENSES"
            lic.mkdir()
            (lic / "ACD-9.9-DRAFT.txt").write_text("header\n" + "-" * 80 + "\n  1.1 Fixture.\n", encoding="utf-8")
            (lic / "CHANGES-ACD-9.9.txt").write_text("Fixture changes.\n", encoding="utf-8")
            gate = lic / "ACD-9.9-GATE.md"
            original = ("<!-- GATE-TEXT -->\nFixed gate.\n<!-- /GATE-TEXT -->\n"
                        "<!-- GATE-PROMPT -->\nFixed instructions.\n<!-- /GATE-PROMPT -->\n"
                        "<!-- GATE-RESULT: none -->\n")
            gate.write_text(original, encoding="utf-8")

            def git(*args: str, day: str = "1999-12-31"):
                env = dict(os.environ, GIT_AUTHOR_DATE=day + "T00:00:00Z", GIT_COMMITTER_DATE=day + "T00:00:00Z")
                return subprocess.run(["git", "-c", "user.name=Offline fixture", "-c", "user.email=fixture@example.invalid",
                                       "-c", "commit.gpgsign=false", *args], cwd=root, check=True, capture_output=True, env=env)

            git("init", "--quiet")
            git("add", ".")
            git("commit", "--quiet", "-m", "initial synthetic materials")
            if case != "unchanged":
                changed = original + "\nResult explanation only.\n" if case == "outside-note" else original.replace(
                    "Fixed gate." if case == "gate-text" else "Fixed instructions.", "Changed fixed material.")
                gate.write_text(changed, encoding="utf-8")
                git("add", ".")
                git("commit", "--quiet", "-m", "synthetic change", day="2000-01-03")
                if case != "outside-note":
                    gate.write_text(original, encoding="utf-8")
                    git("add", ".")
                    git("commit", "--quiet", "-m", "restore synthetic material", day="2000-01-04")
            with patch.object(sys.modules[__name__], "ROOT", root):
                found = _moved_after("9.9", "2000-01-01")
            if bool(found) != (case in ("gate-text", "prompt")):
                bad.append(f"fixed material history self-test {case}: {found}")
    return bad


def _moved_after(v: str, since: str) -> list[str]:
    """印の since (UTC の日) より後の採用履歴で、本文・一覧・門の文・指示文の中身が動いていればその file。

    main に入った日を first-parent の committer 日で見る。古い author 日を保つ cherry-pick や branch の後日の merge も
    採用時点で照合し、merge 前に戻した branch 内の試作では固定期間を数え直さない。fast-forward の ref 更新日時は
    commit 履歴だけでは復元できず、commit 日自体を偽った履歴も検出できない。
    """
    out = []
    files = [(f"LICENSES/ACD-{v}-DRAFT.txt", body_sha), (f"LICENSES/CHANGES-ACD-{v}.txt", _sha)]
    if gate_file(v).exists():
        files.append((f"LICENSES/ACD-{v}-GATE.md", _gate_material_sha))
    for rel, sha in files:
        log = _git("log", "--first-parent", "--full-history", "--format=%H %cI", "--", rel).splitlines()
        if not log:
            raise ValueError(f"{rel} の履歴が無い (固定期間を確認できない)")
        for ln in filter(None, log):
            h, at = ln.split()
            day = datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).date().isoformat()
            if day <= since:
                continue  # commit の日は履歴の順に単調とは限らない。ここで打ち切ると、より新しい日の祖先を見落とす
            parents = _git("rev-list", "--parents", "-n", "1", h).split()[1:]
            before = _historical_text(parents[0], rel) if parents else None
            after = _historical_text(h, rel)
            if before is None or after is None or sha(before) != sha(after):
                out.append(f"{rel} が {day} ({h[:8]}) に動いた")
                break
    return out


def _results_in_history(v: str) -> set[tuple[str, ...]]:
    """GATE.md の履歴に現れた、日付つきの結果の (日・数・模型) の集合。reports の path の直しは別の結果に数えない。"""
    rel = f"LICENSES/{gate_file(v).name}"
    out = set()
    commits = _git("log", "--full-history", "--format=%H", "--", rel).split()
    if not commits:
        raise ValueError(f"{rel} の履歴が無い (過去の結果を確認できない)")
    for h in commits:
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



def block_selftest_errors() -> list[str]:
    """一時の門で11種類の境界を、検査と印の書直しの両方へ渡す。"""
    import sys
    import tempfile
    from unittest.mock import patch
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        licenses = root / "LICENSES"
        licenses.mkdir()
        draft = licenses / "ACD-1.5-DRAFT.txt"
        draft.write_text("header\n" + "-" * 80 + "\n  1.1 Fixture.\n", encoding="utf-8")
        (licenses / "CHANGES-ACD-1.5.txt").write_text("Fixture changes.\n", encoding="utf-8")
        text = "<!-- GATE-TEXT -->\n" + " / ".join(MUST_SAY) + "\n<!-- /GATE-TEXT -->\n"
        prompt = "<!-- GATE-PROMPT -->\nSynthetic instructions.\n<!-- /GATE-PROMPT -->\n"
        with patch.multiple(sys.modules[__name__], ROOT=root, working_draft=lambda: draft):
            hashes = current("1.5", text + prompt)
            pin = ("<!-- GATE-PIN: version=1.5 since=2026-11-01 days=7 "
                   + " ".join(f"{key}-sha256={value}" for key, value in hashes.items()) + " -->\n")
            valid = text + prompt + pin + "<!-- GATE-RESULT: none -->\n"
            cases = (
                ("valid", valid, False),
                ("outside explanation", valid + "An explanation outside the fixed blocks.\n", False),
                ("unclosed text", valid + "<!-- GATE-TEXT -->\nAnother condition.\n", True),
                ("unclosed prompt", valid + "<!-- GATE-PROMPT -->\nAnother instruction.\n", True),
                ("orphan text close", valid + "<!-- /GATE-TEXT -->\n", True),
                ("orphan prompt close", valid + "<!-- /GATE-PROMPT -->\n", True),
                ("nested same tag", valid.replace("<!-- /GATE-TEXT -->", "<!-- GATE-TEXT -->\n<!-- /GATE-TEXT -->"), True),
                ("reversed text", valid.replace("<!-- GATE-TEXT -->", "<!-- /GATE-TEXT -->", 1).replace("<!-- /GATE-TEXT -->\n<!-- GATE-PROMPT", "<!-- GATE-TEXT -->\n<!-- GATE-PROMPT", 1), True),
                ("malformed text opener", valid + "<!-- GATE-TEXT broken -->\n", True),
                ("unfinished prompt comment", valid + "<!-- GATE-PROMPT", True),
                ("crossing tags", valid.replace("<!-- /GATE-TEXT -->\n", "").replace("<!-- /GATE-PROMPT -->", "<!-- /GATE-TEXT -->\n<!-- /GATE-PROMPT -->"), True),
            )
            for name, value, invalid in cases:
                gate_file("1.5").write_text(value, encoding="utf-8")
                if bool(pin_problems("1.5", datetime.date(2026, 11, 30))) != invalid:
                    problems.append(f"{name}: pin validation")
                refused = False
                try:
                    repin(datetime.date(2026, 11, 30))
                except SystemExit:
                    refused = True
                if refused != invalid or gate_file("1.5").read_text(encoding="utf-8") != value:
                    problems.append(f"{name}: repin refusal or unchanged bytes")
    return problems


def pin_selftest_errors() -> list[str]:
    """架空の門だけで、正常形と不正な印・日付・報告を試す。"""
    import sys
    import tempfile
    from unittest.mock import patch
    errors = []
    cases = ("valid", "pending", "bad-since", "bad-result", "future-since", "future-result",
             "duplicate-result", "open-result", "missing-report", "directory-report",
             "before-fixed", "early-result", "changed-body")
    for case in cases:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            lic = root / "LICENSES"
            lic.mkdir()
            draft = lic / "ACD-1.5-DRAFT.txt"
            draft.write_text("header\n" + "-" * 80 + "\n  1.1 Fixture.\n", encoding="utf-8")
            (lic / "CHANGES-ACD-1.5.txt").write_text("fixture changes\n", encoding="utf-8")
            report = root / "fixture-report.txt"
            if case == "directory-report":
                report.mkdir()
            elif case != "missing-report":
                report.write_text("synthetic fixture only\n", encoding="utf-8")
            gate = ("<!-- GATE-TEXT -->\n" + " / ".join(MUST_SAY) + "\n<!-- /GATE-TEXT -->\n"
                    "<!-- GATE-PROMPT -->\nsynthetic instructions\n<!-- /GATE-PROMPT -->\n")
            with patch.object(sys.modules[__name__], "ROOT", root):
                hashes = current("1.5", gate)
                since = "2026-02-30" if case == "bad-since" else "2026-12-01" if case == "future-since" else "2026-11-20"
                day = {"bad-result": "2026-02-30", "future-result": "2026-12-01",
                       "before-fixed": "2026-11-19", "early-result": "2026-11-25"}.get(case, "2026-11-28")
                pin = (f"<!-- GATE-PIN: version=1.5 since={since} days=7 "
                       + " ".join(f"{k}-sha256={hashes[k]}" for k in ("body", "changes", "text", "prompt")) + " -->\n")
                result = (f"<!-- GATE-RESULT: date={day} unlisted-high=0 partly-high=0 listed-high=0 "
                          "listed-high-agreed=0 models=one,two reports=fixture-report.txt -->\n")
                if case == "pending":
                    pin, result = "<!-- GATE-PIN: pending -->\n", "<!-- GATE-RESULT: none -->\n"
                if case == "duplicate-result":
                    result += "<!-- GATE-RESULT: malformed -->\n"
                if case == "open-result":
                    result += "<!-- GATE-RESULT: unfinished\n"
                if case == "changed-body":
                    draft.write_text(draft.read_text(encoding="utf-8") + "  1.2 Changed.\n", encoding="utf-8")
                gate_file("1.5").write_text(gate + pin + result, encoding="utf-8")
                problems = pin_problems("1.5", datetime.date(2026, 11, 30))
            if bool(problems) != (case not in ("valid", "pending")):
                errors.append(f"{case}: {problems}")
    return errors


def adoption_selftest_errors() -> list[str]:
    """一時gitで、古いbranchの採用と、採用しなかった本文の変更・見出しだけの変更を区別する。"""
    import os
    import sys
    import tempfile
    from unittest.mock import patch
    errors = []
    for case in ("adopted-body", "reverted-before-merge", "header-only"):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            lic = root / "LICENSES"
            lic.mkdir()

            def git(*args: str, day: str = "2026-11-20") -> None:
                env = dict(os.environ, GIT_AUTHOR_DATE=day + "T12:00:00+00:00", GIT_COMMITTER_DATE=day + "T12:00:00+00:00")
                subprocess.run(["git", "-c", "user.name=Gate fixture", "-c", "user.email=gate@example.invalid",
                                "-c", "commit.gpgsign=false", *args], cwd=root, env=env, check=True, capture_output=True)

            def commit(message: str, day: str) -> None:
                git("add", ".")
                git("commit", "-qm", message, day=day)

            git("init", "-q", "-b", "fixture-main")
            draft = lic / "ACD-9.9-DRAFT.txt"
            original = "header\n" + "-" * 80 + "\n  1.1 Original.\n"
            draft.write_text(original, encoding="utf-8")
            (lic / "CHANGES-ACD-9.9.txt").write_text("changes\n", encoding="utf-8")
            commit("baseline", "2026-11-20")
            git("checkout", "-qb", "candidate")
            if case == "header-only":
                draft.write_text("updated " + original, encoding="utf-8")
                commit("change header only", "2026-11-28")
            else:
                draft.write_text(original.replace("Original.", "Changed."), encoding="utf-8")
                commit("branch body", "2026-11-21" if case == "adopted-body" else "2026-11-28")
                if case == "reverted-before-merge":
                    draft.write_text(original, encoding="utf-8")
                    commit("restore before adoption", "2026-11-29")
            git("checkout", "-q", "fixture-main")
            (root / "unrelated.txt").write_text("main progress\n", encoding="utf-8")
            commit("main progress", "2026-11-22")
            git("merge", "--no-ff", "-qm", "adopt candidate", "candidate", day="2026-11-30")
            with patch.object(sys.modules[__name__], "ROOT", root):
                found = _moved_after("9.9", "2026-11-27")
            if bool(found) != (case == "adopted-body"):
                errors.append(f"adoption {case}: {found}")
    return errors


def history_selftest_errors() -> list[str]:
    """実際の一時git履歴で、日付の逆転・古いauthor日・削除済み結果・浅い履歴を試す (本物の門は読まない)。"""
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

        def git(*args: str, day: str = "2026-11-20", commit_day: str | None = None) -> None:
            env = dict(os.environ, GIT_AUTHOR_DATE=day + "T12:00:00+00:00", GIT_COMMITTER_DATE=(commit_day or day) + "T12:00:00+00:00")
            subprocess.run(["git", "-c", "user.name=Gate fixture", "-c", "user.email=gate@example.invalid",
                            "-c", "commit.gpgsign=false", *args], cwd=root, env=env, check=True, capture_output=True)

        def commit(message: str, day: str = "2026-11-20", commit_day: str | None = None) -> None:
            git("add", ".")
            git("commit", "-qm", message, day=day, commit_day=commit_day)

        git("init", "-q")
        draft, changes, gate = (lic / name for name in ("ACD-1.5-DRAFT.txt", "CHANGES-ACD-1.5.txt", "ACD-1.5-GATE.md"))
        prefix = "header\n" + "-" * 80 + "\n"
        draft.write_text(prefix + "  1.1 Old.\n", encoding="utf-8")
        changes.write_text("changes\n", encoding="utf-8")
        old_author_draft = lic / "ACD-1.6-DRAFT.txt"
        old_author_draft.write_text(prefix + "  1.1 Old.\n", encoding="utf-8")
        (lic / "CHANGES-ACD-1.6.txt").write_text("changes\n", encoding="utf-8")
        none = "<!-- GATE-RESULT: none -->"
        gate.write_text(none, encoding="utf-8")
        commit("baseline")
        with patch.object(sys.modules[__name__], "ROOT", root):
            if history_problems("1.5", "2026-11-27", RESULT.search(none)):
                errors.append("complete unchanged history was rejected")
            draft.write_text(prefix + "  1.1 New.\n", encoding="utf-8")
            commit("new body", "2026-11-29")
            draft.write_text("updated " + prefix + "  1.1 New.\n", encoding="utf-8")
            commit("older author header")
            if not _moved_after("1.5", "2026-11-27"):
                errors.append("out-of-order commit dates concealed a changed body")
            old_author_draft.write_text(prefix + "  1.1 New.\n", encoding="utf-8")
            commit("retained old author date", "2026-11-20", commit_day="2026-11-29")
            if not _moved_after("1.6", "2026-11-27"):
                errors.append("old author date concealed a newly committed body")
            try:
                _results_in_history("9.9")
            except ValueError:
                pass
            else:
                errors.append("untracked gate was accepted as an empty result history")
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
            if not history_problems("1.7", "2026-12-01", RESULT.search(none)):
                errors.append("unrecorded files were treated as fixed history")
        shallow = Path(td) / "shallow"
        git("clone", "-q", "--depth=1", root.as_uri(), str(shallow))
        with patch.object(sys.modules[__name__], "ROOT", shallow):
            if not any("浅い" in problem for problem in history_problems("1.5", "2026-12-01", RESULT.search(none))):
                errors.append("shallow clone concealed older results")
    return errors + adoption_selftest_errors()



def gate_problems(v: str, today: datetime.date | None = None) -> list[str]:
    """確定の道具の門: 印・日数・結果・履歴。"""
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    bad = pin_problems(v, today)
    if bad is None:
        return [f"{gate_file(v).name} が無い (出す版を替える前の門・議題 29 の丁)"]
    if bad:
        return bad  # 不正な日付・印は、後段で再解釈して例外や部分的な成功にしない。
    t = gate_file(v).read_text(encoding="utf-8")
    p, r = PIN.search(t), RESULT.search(t)
    if not p or not r:
        return bad + ["固定の印 (GATE-PIN) がまだ打たれていない"]
    left = (datetime.date.fromisoformat(p["since"]) + datetime.timedelta(days=int(p["days"])) - today).days
    if left > 0:
        bad.append(f"固定 ({p['since']}) から {p['days']} 日のうち、あと {left} 日残っている")
    bad += history_problems(v, p["since"], r)
    if not r["date"]:
        bad.append("読みの結果 (GATE-RESULT) が無い")
    elif failed(r):
        bad.append(f"門に落ちている (一覧に無い HIGH {r['high']}・PARTLY LISTED の HIGH {r['partly']}・一覧に在る HIGH {r['listed']} のうち全員一致で"
                   f"残すもの {r['agreed']})。出す版は替えず、3 つ目の門は作らない")
    return bad


def repin(today: datetime.date | None = None) -> str:
    """印の 4 つの sha と since を、いまの草案・一覧・文で書き直す (動かした日に数え直す)。結果が在れば書き直さない。"""
    d = working_draft()
    v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
    f = gate_file(v)
    t = f.read_text(encoding="utf-8")
    if any(_block(t, tag) is None for tag in ("GATE-TEXT", "GATE-PROMPT")):
        raise SystemExit("門の文か指示文の区切りが一意の正常な1組でない。固定の印は書き換えない")
    r = RESULT.search(t)
    if r and r["date"]:
        raise SystemExit("結果 (GATE-RESULT) が在る。読みは 1 回だけなので、数え直さない")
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

#!/usr/bin/env python3
r"""measure_trial.py — 試作の置き換えを草案に当て、測りを 1 つの報告にまとめる (2026-12-05・機械層)。

**なぜ在るか**: 本文の試作の測り (議題 85〜91 の T174〜T221) を、機械層は毎回手で組んでいた —— 置き換えを空白を均して当て、1 回だけ
当たるかを確かめ、`measure_clause_overlap --compare` と `--guard`、468u の目印の消え、`scan_draft_integrity --compare` を回す。手で組むと
大文字の条 (8.2 の *OF THE WORK OR OF ANY RESULT*) や読点つきの形の取りこぼし、macOS の大文字小文字を区別しない file 名での上書き
(B.txt が b.txt を消した) を踏んだ。同じ手順を道具にして、本文も自分で回せるようにする。

**入力** (JSON): `[{"old": "…", "new": "…", "clause": "7.2" (任意), "nocase": true (任意), "count": 1 (任意・既定 1)}, …]`
  - old は空白を均して当てる (草案の 80 桁の折り返しを跨ぐ)。clause を書くとその条の中だけで当てる。count は当たる回数 (違えば止める)。

**出すもの**: 語数の差 (条の本文の split)・重複・先行詞の無い指示語・比較と照応の句・許可の声・文が変わった所の代名詞と時の指示語・変更された
条を参照する箇所・そろえ残し・全称の句・外した文に依拠する外向きのドシエ・条ごとの効果の語の増減 (以上は `--compare` の行で、見出しごとに
12 行まで)・guard の消え・468u の目印の消え・mutation の錨の消え (Check 362)・scan_draft_integrity の候補の欄の判定。AFTER の草案は --out に書く (省けば scratch の一時の file)。

2026-12-05: 報告は `--compare` の 5 つの見出しの 1 行目だけを拾い、代名詞の行を落としていた —— 議題 90 で統合が問うた T213 の *that time* と
T225 の *them* の先行詞に答える行がそこに在った (測りを手で `--compare` に回し直して見つけた)。

使い方:
    python3 .github/scripts/measure_trial.py --edits trial.json                    # いまの草案に当てる
    python3 .github/scripts/measure_trial.py --edits trial.json --draft OTHER.txt --out AFTER.txt
    python3 .github/scripts/measure_trial.py --self-test
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS))


def _pat(old: str) -> str:
    return r"\s+".join(map(re.escape, old.split()))


def apply_edits(text: str, edits: list[dict]) -> tuple[str, list[str]]:
    """置き換えを順に当てる。問題 (当たる回数の違い・条が無い) は止めずに並べて返し、その置き換えは当てない。"""
    from moved_clauses import RULE
    problems = []
    head, sep, body = text.partition("\n" + RULE + "\n")
    for i, e in enumerate(edits, 1):
        flags = re.I if e.get("nocase") else 0
        want = int(e.get("count", 1))
        pat = re.compile(_pat(e["old"]), flags)
        if e.get("clause"):
            m = re.search(rf"(?ms)^  {re.escape(e['clause'])}\s.*?(?=^  \d+\.\d+\s|^\d+\. [A-Z]|^END OF TERMS|\Z)", body)
            if not m:
                problems.append(f"#{i}: 条 {e['clause']} が草案に無い")
                continue
            seg = m.group(0)
            n = len(pat.findall(seg))
            if n != want:
                problems.append(f"#{i}: §{e['clause']} の中で {n} 回当たる (期待 {want}): {e['old'][:50]}")
                continue
            body = body[:m.start()] + pat.sub(lambda _m: e["new"], seg) + body[m.end():]
        else:
            n = len(pat.findall(body))
            if n != want:
                problems.append(f"#{i}: 本文で {n} 回当たる (期待 {want}): {e['old'][:50]}")
                continue
            body = pat.sub(lambda _m: e["new"], body)
    return (head + sep + body if sep else body), problems


def _run(args: list[str]) -> str:
    r = subprocess.run([sys.executable, "-B", *args], cwd=ROOT, capture_output=True, text=True)
    if not completed_scan(args, r.returncode, r.stdout):
        raise SystemExit(f"STOP: {Path(args[0]).name} {args[1]} の測定が未完了 (exit {r.returncode})\n"
                         + (r.stderr or r.stdout)[-1000:])
    return r.stdout + r.stderr


def completed_scan(args: list[str], status: int, output: str) -> bool:
    r"""指摘を報告した 1 と、例外で落ちた 1 を区別する。

    >>> guard = ["measure_clause_overlap.py", "--guard"]
    >>> integrity = ["scan_draft_integrity.py", "--compare"]
    >>> [completed_scan(guard, n, out) for n, out in [(0, ""), (1, ""), (1, "#   ⚠ x"), (2, "#   ⚠ x")]]
    [True, False, True, False]
    >>> completed_scan(integrity, 1, "# 判定: x"), completed_scan(integrity, 1, "partial")
    (True, False)
    """
    if status != 1:
        return status == 0
    if args[1] == "--guard":
        return any(line.startswith("#   ⚠") for line in output.splitlines())
    return Path(args[0]).name == "scan_draft_integrity.py" and any(
        line.startswith("# 判定:") for line in output.splitlines())


# `--compare` の見出しのうち報告に入れるもの。見出しの後の「#   ・」「#   ⚠」の行は、見出しごとに cap 行まで
_KEEP = ("# 差", "# 先行詞の無い指示語", "# 変更・新設・移動の候補文の比較・照応の句", "# 許可の声", "# 文の出現か直前の文が変わった候補の代名詞",
         "# 変更された条を参照する箇所", "# そろえ残し", "# 新しく入った句と", "# 新しく入った全称", "# 外した文に依拠するドシエの箇所")


def pick_compare(text: str, cap: int = 12) -> list[str]:
    r"""measure_clause_overlap --compare の出力から報告に入れる行を選ぶ (見出しの説明の「 —— 」から後は落とす)。

    >>> t = ("# Before x\n# 差: 語 +3\n# 文の出現か直前の文が変わった候補の代名詞: 2 (読み直す)\n#   ・ §2.4 'them'\n#   ・ §2.4 'it'\n"
    ...      "# 未知の見出し\n#   ・ 落とす\n## 条ごとの語数と、効果を運ぶ語の増減 (x)\n### §2.4 (変更: 85 → 95 語)\n- 除外・限定: not 1→2")
    >>> pick_compare(t)[1:4]
    ['# 文の出現か直前の文が変わった候補の代名詞: 2 (読み直す)', "#   ・ §2.4 'them'", "#   ・ §2.4 'it'"]
    >>> pick_compare(t)[4:]
    ['## 条ごとの語数と、効果を運ぶ語の増減 (x)', '### §2.4 (変更: 85 → 95 語)', '- 除外・限定: not 1→2']
    >>> pick_compare(t, cap=1)[2:4]
    ["#   ・ §2.4 'them'", '#   …ほか 1 行 (--compare で全部)']

    あふれが 2 行以上でも「…ほか N 行」は見出しごとに 1 行 (2026-12-17 まで、あふれた行ごとに「…ほか 1 行」を出し、45 の置き換えの
    報告が数百行の「…ほか 1 行」で埋まった —— あふれた行 `#   ・` 自身も "# " で始まるので、書き出しの条件に当たっていた):

    >>> u = "# 差: 語 +1\n# 変更された条を参照する箇所: 4 (x)\n#   ・ a\n#   ・ b\n#   ・ c\n#   ・ d\n# 差: 語 +2"
    >>> pick_compare(u, cap=1)
    ['# 差: 語 +1', '# 変更された条を参照する箇所: 4 (x)', '#   ・ a', '#   …ほか 3 行 (--compare で全部)', '# 差: 語 +2']
    """
    out: list[str] = []
    keep, n, extra, tail = False, 0, 0, False
    for ln in text.splitlines() + ["# "]:
        if ln.startswith(("# ", "## ")) and not ln.startswith("#   ") and extra:  # あふれた行 (#   ・) 自身も "# " で始まる
            out.append(f"#   …ほか {extra} 行 (--compare で全部)")
            extra = 0
        if ln.startswith("## "):
            keep, tail = False, ln.startswith("## 条ごとの語数")
            out += [ln] if tail else []
        elif tail:
            out += [ln] if ln.startswith(("### ", "- ")) else []
        elif ln.startswith("#   "):
            n += keep
            if keep and n <= cap:
                out.append(ln)
            elif keep:
                extra += 1
        elif ln.startswith("# "):
            keep, n = ln.startswith(_KEEP), 0
            out += [re.sub(r" —— .*", "", ln)] if keep else []
    return out


def guard_lost(before_out: str, after_out: str) -> list[str]:
    r"""--guard の ⚠ の行のうち、試作で新しく消えたものだけ (前から消えていた句は数えない・468u の目印と同じ扱い)。

    2026-12-05: AFTER だけを照らしていたので、道具の版と草案の版が違う (main の道具で PR の草案を測る) と、試作に関係の無い消えが
    出た (T225 (a′) を #7912 の草案で測って 2 件)。

    >>> guard_lost("#   ⚠ §2.5: 'a'", "#   ⚠ §2.5: 'a'\n#   ⚠ §9.1: 'b'")
    ["#   ⚠ §9.1: 'b'"]
    """
    gone = {ln.strip() for ln in before_out.splitlines() if "⚠" in ln}
    return [ln.strip() for ln in after_out.splitlines() if "⚠" in ln and ln.strip() not in gone]


def closed_basis_lost(before: str, after: str, ledger: str) -> list[str]:
    """試作の後の草案で、台帳の閉じた行の根拠の引用 (案の欄の *"…"*) が新しく草案から消える行 (前から消えていた行は数えない)。

    2026-12-09 (統合の依頼): 4 回目の読みの A の 3 つは、閉じた行 (LH-75・72・79) の根拠の語を直す試作になる。どの閉じた行が再開の
    候補になるかが、ドシエが台帳を突き合わせるまで見えなかった。
    """
    from moved_clauses import clauses
    from _lib_legal_holes import closed_basis_missing
    gone = set(closed_basis_missing(ledger, clauses(before)))
    return [x for x in closed_basis_missing(ledger, clauses(after)) if x not in gone]


def mutation_anchors_lost(before: str, after: str, muts: list[dict] | None = None) -> list[str]:
    """作業中の草案に錨 (find) を置く consistency の mutation のうち、before では当たり after では当たらないものの名 (2026-12-17)。
    採用の PR で錨が消えると Check 362 (孤立した錨・BLOCKING) が赤くなる —— 議題 123 の T427 (4.3 の *does not permit a person*) が
    468ab の mutation (archive7) の錨を消すことを、測りの外の grep で見つけた。錨の照らし方は probe と同じ find_spans (空白を均す)。"""
    from mutation_samples_common import CURRENT_DRAFT, find_spans
    if muts is None:
        from mutation_samples import MUTATIONS as muts
    return [m["name"] for m in muts
            if Path(m["file"]) == CURRENT_DRAFT and find_spans(m, before) and not find_spans(m, after)]


def report(before: Path, after: Path, source: Path | None = None) -> str:
    out = []
    cmp_ = _run([str(SCRIPTS / "measure_clause_overlap.py"), "--compare", str(before), str(after)])
    out += pick_compare(cmp_)
    lost = guard_lost(_run([str(SCRIPTS / "measure_clause_overlap.py"), "--guard", str(before)]),
                      _run([str(SCRIPTS / "measure_clause_overlap.py"), "--guard", str(after)]))
    out.append(f"# guard の消え: {len(lost)}" + ("" if not lost else " —— " + " / ".join(l[:120] for l in lost)))
    from _lib_draft_markers import markers_for
    from moved_clauses import clauses
    a = clauses(after.read_text(encoding="utf-8"))
    gone = [(k, p) for k, p in markers_for(after.read_text(encoding="utf-8")) if " ".join(p.split()) not in a.get(k, "")]
    b = clauses(before.read_text(encoding="utf-8"))
    gone = [(k, p) for k, p in gone if " ".join(p.split()) in b.get(k, "")]  # 前から無い句は数えない
    out.append(f"# 468u の目印の消え: {len(gone)}" + ("" if not gone else " —— " + " / ".join(f"§{k} *{p[:60]}*" for k, p in gone)))
    ml = mutation_anchors_lost(before.read_text(encoding="utf-8"), after.read_text(encoding="utf-8"))
    out.append(f"# mutation の錨の消え (採用の PR で Check 362 が赤・同じ PR で錨を当て直す): {len(ml)}"
               + ("" if not ml else " —— " + " / ".join(x[:90] for x in ml)))
    try:
        from moved_clauses import working_draft
        from _lib_legal_holes import ledger_text
        ver = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", Path(working_draft()).name).group(1)
        lost = closed_basis_lost(before.read_text(encoding="utf-8"), after.read_text(encoding="utf-8"), ledger_text(ROOT / "LICENSES", ver))
        out.append(f"# 閉じた行の根拠の引用が試作で消える行 (再開の候補): {len(lost)}" + ("" if not lost else " —— " + " / ".join(x[:90] for x in lost)))
    except (AttributeError, OSError):
        out.append("# 閉じた行の根拠の引用: 台帳を読めない (照らさない)")
    # 文の長さ (measure_clause_clarity の定義・2026-12-12・issue 8638): 45 語超の割合・平均・最長の前後 —— B3・against #329 の主張が試作で崩れないか
    try:
        from measure_clause_clarity import body as _cbody, row as _crow
        rb, ra = _crow("before", _cbody(before.read_text(encoding="utf-8"))), _crow("after", _cbody(after.read_text(encoding="utf-8")))
        out.append(f"# 文の長さ (measure_clause_clarity): 45 語超 {rb[5]}% → {ra[5]}%・平均 {rb[2]} → {ra[2]} 語・最長 {rb[4]} → {ra[4]} 語・文 {rb[1]} → {ra[1]}")
    except ValueError as exc:
        out.append(f"# 文の長さ: 測れない ({exc})")
    # 語数の上限までの余白 (2026-12-13・議題 114): 採用の PR の CI で初めて 498 (m) が赤くなる形にしない
    import re as _re_cap
    from _lib_word_cap import margin_line
    from prepare_version_freeze import size as _size_cap
    _src_cap = source or before  # before は一時の写しなので、版と CHANGELIST の在りかは元の草案から取る
    _v_cap = _re_cap.match(r"ACD-(\d+\.\d+)-DRAFT", _src_cap.name)
    if _v_cap:
        _cls_cap = [p.read_text(encoding="utf-8") for p in sorted(_src_cap.parent.glob(f"ACD-{_v_cap.group(1)}-CHANGELIST*.md"))]
        out.append(margin_line(_v_cap.group(1), _cls_cap, _size_cap(before.read_text(encoding="utf-8"))[0],
                               _size_cap(after.read_text(encoding="utf-8"))[0]))
    # 同じ定義語の組み合わせの言い方の揺れ (2026-12-13・7 回目の読みの M6 / LH-129): 試作が新しく持ち込んだものだけ
    from phrase_variants import new_variants
    pv = new_variants(before.read_text(encoding="utf-8"), after.read_text(encoding="utf-8"))
    out.append(f"# 試作が持ち込んだ、同じ定義語の組み合わせの言い方の揺れ: {len(pv)}" + ("" if not pv else " —— " + " / ".join(x[:90] for x in pv[:3])))
    # 同じ列を持つ条の組の片落ち (2026-12-12・6 回目の読みの内部 L4 と議題 112 の LH-113): 試作が新しく持ち込んだものだけ
    from compare_parallel_clauses import new_asymmetries
    par = new_asymmetries(before.read_text(encoding="utf-8"), after.read_text(encoding="utf-8"))
    out.append(f"# 試作が持ち込んだ、同じ列を持つ条の組の片落ち: {len(par)}"
               + ("" if not par else " —— " + " / ".join(f"§{a} ⇄ §{b}「{x[:40]}」/「{y[:40]}」" for a, b, x, y in par[:4])))
    # 1 つの句の中の X and Y or Z (scan_draft_ambiguity の (u)・2026-12-17・Hermes の issue 8995 が PR 8969 の 10.1 で見つけた型):
    # 詰めでカンマや 2 つ目の関係詞・限定詞が落ちると、まとまりが 2 通りに割れる。試作が新しく持ち込んだものだけ
    from scan_draft_ambiguity import mixed_coordination_hits
    _mc_before = {" ".join(c.split()) for _, c in mixed_coordination_hits(b)}
    mc = [(k, c) for k, c in mixed_coordination_hits(a) if " ".join(c.split()) not in _mc_before]
    out.append(f"# 試作が持ち込んだ、1 つの句の中の X and Y or Z (掛かりが割れる): {len(mc)}"
               + ("" if not mc else " —— " + " / ".join(f"§{k}「{c[-70:]}」" for k, c in mc[:4])))
    integ = _run([str(SCRIPTS / "scan_draft_integrity.py"), "--compare", str(before), str(after)])
    out += [ln for ln in integ.splitlines() if ln.startswith(("# 候補", "# 判定", "# 増えた", "  - "))]
    return "\n".join(out)


def selftest_errors() -> list[str]:
    from moved_clauses import RULE
    draft = ("H\n" + RULE + "\n1. A\n\n  1.1  The Work or of any Result is free and\n       open to all.\n\n"
             "  1.2  THE WORK OR OF ANY RESULT IS PROVIDED.\n")
    errs = []
    out, probs = apply_edits(draft, [{"old": "The Work or of any Result is free and open", "new": "The Material is free and open"}])
    if probs or "The Material is free and open to all." not in " ".join(out.split()):
        errs.append(f"折り返しを跨ぐ置き換え: {probs}")
    out, probs = apply_edits(draft, [{"old": "the work or of any result", "new": "THE MATERIAL", "clause": "1.2", "nocase": True}])
    if probs or "THE MATERIAL IS PROVIDED" not in out or "The Work or of any Result is free" not in " ".join(out.split()):
        errs.append(f"条を名指した大文字小文字を問わない置き換え: {probs}")
    _out, probs = apply_edits(draft, [{"old": "of any Result", "new": "x", "nocase": True}])
    if not probs:
        errs.append("2 回当たる置き換えを止めない")
    _out, probs = apply_edits(draft, [{"old": "is free", "new": "x", "clause": "9.9"}])
    if not probs:
        errs.append("無い条を名指した置き換えを止めない")
    cmp_ = ("# 差: 語 +10\n# 文の出現か直前の文が変わった候補の代名詞: 1 (読み直す)\n#   ・ §2.4 [文が変わった] 'them': …exercise them.…\n"
            "# 変更された条を参照する箇所: 3 (内容を述べる形 0)\n#   ・ a\n#   ・ b\n#   ・ c\n")
    if "#   ・ §2.4 [文が変わった] 'them': …exercise them.…" not in pick_compare(cmp_):
        errs.append("--compare の代名詞の行を報告に入れない (2026-12-05 までの穴)")
    if pick_compare(cmp_, cap=2)[-1] != "#   …ほか 1 行 (--compare で全部)":
        errs.append("見出しごとの上限を越えた行の数を書かない")
    if guard_lost("#   ⚠ §2.5: 'a'", "#   ⚠ §2.5: 'a'\n#   ⚠ §9.1: 'b'") != ["#   ⚠ §9.1: 'b'"]:
        errs.append("前から消えていた guard の句を試作の消えに数える (2026-12-05 までの穴)")
    from moved_clauses import RULE
    head = "| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |\n|---|---|---|---|---|---|---|---|---|\n"
    led = head + '| LH-1 | L1 | 1.1 | x | y | 全般 | — | 根拠: *"is free and open to all"* | 閉じた（効果が 1 つに決まる） |\n'
    d0 = "H\n" + RULE + "\n1. A\n\n  1.1  The Work is free and open to all.\n"
    if closed_basis_lost(d0, d0.replace("free and open", "free"), led) != ["LH-1: *is free and open to all*"] or closed_basis_lost(d0, d0, led):
        errs.append(f"閉じた根拠の引用が試作で消える行: {closed_basis_lost(d0, d0.replace('free and open', 'free'), led)}")
    from mutation_samples_common import CURRENT_DRAFT
    fake = [{"name": "M1", "file": CURRENT_DRAFT, "find": "is free and open"}, {"name": "M2", "file": Path("x.py"), "find": "is free and open"}]
    if mutation_anchors_lost(d0, d0.replace("free and open", "free"), fake) != ["M1"] or mutation_anchors_lost(d0, d0, fake):
        errs.append("草案に錨を置く mutation の錨が試作で消えるのを返さない (別の file の mutation を数える)")
    return errs


SELFTEST_CASES = 9


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"measure-trial self-test: {SELFTEST_CASES - len(e)} passed / {SELFTEST_CASES}")
        return 1 if e else 0
    def opt(name, default=None):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default
    if not opt("--edits"):
        print(__doc__)
        return 2
    from moved_clauses import working_draft
    draft = Path(opt("--draft") or working_draft())
    edits = json.loads(Path(opt("--edits")).read_text(encoding="utf-8"))
    text, probs = apply_edits(draft.read_text(encoding="utf-8"), edits)
    for p in probs:
        print(f"STOP: {p}")
    if probs:
        return 2
    tmp = Path(tempfile.mkdtemp(prefix="measure-trial-"))
    before = tmp / "before-draft.txt"   # 名は大文字小文字で区別しない file system でも衝突しない形 (B.txt / b.txt の上書きを避ける)
    before.write_text(draft.read_text(encoding="utf-8"), encoding="utf-8")
    after = Path(opt("--out") or tmp / "after-draft.txt")
    after.write_text(text, encoding="utf-8")
    print(f"# 置き換え {len(edits)} 件を {draft.name} に当てた → {after}")
    print(report(before, after, draft))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

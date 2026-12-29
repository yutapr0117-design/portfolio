#!/usr/bin/env python3
"""measure_gap_claim.py — ACD-1.0 が主張する gap を、承認済みライセンス全数に対して測る。

**なぜ在るか**: `LICENSES/ACD-1.0.submission.md` §B.0 は審査者に対して
*"That claim is measurable, and I measured it … The command is in the repository."* と述べる。
**その約束は、実際に走るものが在って初めて真である** —— 2026-09-10 に §B.0 を測定へ書き換えた
その日、**約束だけが先に入った**ので同じ増分で追加した（#122 / #123 と同じ族: **検証可能ですらない
約束を入口や送信面に置かない**）。

**測っているもの**: SPDX License List の `isOsiApproved` な全ライセンス本文に、
ACD-1.0 §6 / §8.4 / §9 が扱う主題の語が現れるか。

**測っていないもの（重要）**: **効果**。permissive ライセンスは「すべての利用」を許すことで
機械学習を暗黙に許している。**語の不在は効果の不在ではない。**
0 件は、選んだ本文集合で指定の語やパターンに一致しなかったことを示す。別の表現で同じ主題を明示した条項があるかどうかは、原文で確認する。

**向き（2026-11-11・portfolio-aa の依頼）**: §2.4 / §4.4（許諾を互いに頼らせない）と §2.5（信頼を目的と
述べ、約因の欠けで無効を主張しない）の語は、承認済みの本文にも現れるが**逆の向きで**現れる ——
*estoppel* は「黙示の許諾を生まない」の列挙に、*consideration* は「条件の対価」に。語の有無を数えると
「在る」と出て誤る。ゆえに文ごとに向きを機械で仕分けて出す。**仕分けは候補であって判定ではない**
（--verbose で文を出すので、人が読む）。対応する肯定表現を確認できない候補や、明示的な否定・
競合を検出した候補は other に残す。一般の自然言語の否定範囲や法的効果を解釈するものではない。

使い方:
    python3 .github/scripts/measure_gap_claim.py                 # SPDX の承認済み全件（ネットワーク）
    python3 .github/scripts/measure_gap_claim.py --verbose       # 該当 licenseId と向きごとの文も出す
    python3 .github/scripts/measure_gap_claim.py --texts DIR     # DIR/<licenseId>.txt を読む（census の cache と同じ形）
    python3 .github/scripts/measure_gap_claim.py --wp-json F...  # opensource.org の WP API の license ページ（content.rendered）
        --verbose はファイルの間でも指定可。--wp-json は 1 回だけ指定し、全ページを並べる。
        取得元: WP_LICENSE_API の page=1, 2, … を順に取って保存したもの（この道具は取得しない）。
        出力に各 file の sha256 の先頭を出すので、取得の記録（日付と sha256）と結べる
    python3 .github/scripts/measure_gap_claim.py --self-test     # 向きの仕分けを固定の文で確かめる（ネットワーク不要）

既定はネットワークが要る（SPDX の公開 JSON を取得する）。CI では走らせない
—— **外部サービスへの定期取得は壊れやすい**（`CLAUDE.md` §7 の方針）。
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import urllib.request

from _lib_spdx_population import approved_spdx_rows
from pathlib import Path

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
INDEX = "https://spdx.org/licenses/licenses.json"
# --wp-json の入力の取得元 (2026-10-17 の取得もこの形・portfolio-aa の依頼で明記した)。1 ページ 100 件
WP_LICENSE_API = "https://opensource.org/wp-json/wp/v2/license?orderby=modified&order=desc&per_page=100&page={}"
DETAIL = "https://spdx.org/licenses/{}.json"

# 出力は英語で書く (2026-11-06)。§B.0 が審査者に走らせる道具で、結果が読めなければ約束が果たせない。
# 主題ごとの検索語。**正規表現ではなく素の部分文字列**にしてある ——
# 検出器が凝るほど、外れたときに気付きにくい（2026-09-10 に折り返しヘッダで実証）。
TERMS = {
    "machine learning": "§6 (names machine learning)",
    "text and data mining": "§6 (names text and data mining)",
    "data mining": "§6 (the same, other wording)",
    "machine-generated": "§9 (names machine-generated material)",
    "machine generated": "§9 (the same, other wording)",
    "subsist": "§9 (the vocabulary of whether a right subsists)",
}

# 向きつきの語族: (表示名, 文を拾う正規表現, ACD の条, [(向きの名, その向きと読む正規表現)])。
#   向きの競合・未対応の言い回しは "other"。ACD の向きの名は "ACD's direction" で始める。
DIRECTED = [
    ("independent(ly) of", r"\bindependent(?:ly)? of\b", "§2.4 / §4.4", [
        ("ACD's direction: a grant stands independently of another",
         r"\b(?:grant\w*|licen[cs]e\w*|permission\w*|covenant\w*|waiver\w*|dedication|sections? \d)")]),
    ("fallback", r"\bfall-?back\b", "§2.4 / §4.4", [
        ("ACD's direction: one grant is not a fallback for another", r"\b(?:not|none|no)\b[^.;]{0,40}\bfall-?back\b")]),
    ("estoppel / estopped", r"\bestop(?:pel|ped)\b", "§2.5", [
        ("ACD's direction: binds the grantor not to deny the grant", r"\bestopped\b|\bwill not assert\b"),
        ("denies an implied licence (no rights by implication, estoppel or otherwise)",
         r"\bno (?:rights?|licen[cs]es?)\b|\bexcept as expressly\b|\bimplication,? (?:or )?estoppel\b")]),
    ("consideration", r"\bconsideration\b", "§2.5", [
        ("ACD's direction: the grant is not to fail for want of consideration",
         r"\b(?:want|lack|absence|failure) of consideration\b|\bwithout consideration\b"),
        ("the price of a condition (in consideration of, and as a condition to, the licences)",
         r"\bin consideration of,? and as (?:an? )?(?:express )?condition\b")]),
    ("rely / reliance", r"\brel(?:y|ies|ied|ying|iance)\b", "§2.5", [
        ("ACD's direction: reliance is stated as the instrument's purpose", r"\b(?:intend\w*|purpose)\b"),
        ("disclaims reliance", r"\bdisclaim\w*\s+(?:any\s+)?reliance\b")]),
]


# 語があるだけでは肯定の命題にならない。以下は対応する限定的な言い回しであり、
# 自然言語の意味や法的効果を証明しない。否定語を文全体で一律に除外すると、別の
# 文節の「通知は不要」まで独立した肯定を消すため、対象の述語に結び付ける。
_NONASSERT = r"\b(?:(?:will|shall) not assert|covenants? not to assert)\b"
_ASSERTED = {
    "independent(ly) of": (
        r"\b(?:is(?: granted)?|are|stands?|operates?(?: in (?:their|its) favou?r)?) "
        r"independent(?:ly)? of\b"),
    "fallback": r"\bnot (?:as )?(?:a )?fall-?back\b|\bnone is (?:a )?fall-?back\b",
    "estoppel / estopped": (
        r"\b(?:is|are|shall be|will be) estopped from (?:denying|challenging)\b[^.;]{0,80}"
        r"\b(?:grant|licen[cs]e|dedication)\b|" + _NONASSERT
        + r"[^.;]{0,250}\bestopped from doing so\b"),
    "consideration": (
        _NONASSERT + r"(?=[^.;]{0,250}\b(?:revocable|ineffective|invalid)\b)"
        r"(?=[^.;]{0,250}\b(?:want|lack|absence|failure) of consideration\b)|"
        r"\b(?:will|shall|does|do|must) not fail (?:for (?:want|lack|absence|failure) of|without) consideration\b"),
    "rely / reliance": (
        r"\breliance is (?:the|a|an) purpose\b|\bpurpose (?:of [^,;]{1,60} )?is reliance\b|"
        r"\b(?:intends? that|intending that|is intended to (?:induce|enable|support))\b"
        r"[^,;]{0,80}\brel(?:y|ies|ied|ying|iance)\b"),
}
_OPPOSED = {
    "independent(ly) of": (
        r"\b(?:not|never|no longer) (?:granted )?independent(?:ly)? of\b|"
        r"\b(?:no|none of (?:the|these|those)) (?:patent |copyright )?"
        r"(?:licen[cs]es?|grants?|permissions?|covenants?|waivers?|dedications?) "
        r"(?:is|are)(?: granted)? independent(?:ly)? of\b"),
    "fallback": r"\b(?:this|the|a|an) (?:grant|licen[cs]e|permission|covenant) is (?:a )?fall-?back\b",
    "estoppel / estopped": (
        r"\b(?:not|never) (?:be )?estopped\b|"
        r"\b(?:no|neither) (?:dedicator|grantor|licensor|contributor) is estopped\b"),
    "consideration": r"(?<!not )\bfail(?:s|ed)? for (?:want|lack|absence|failure) of consideration\b",
    "rely / reliance": r"\breliance is not (?:the|a|an) purpose\b|\bpurpose (?:of [^,;]{1,60} )?is not reliance\b",
}


def _direction(sentence: str, family: str, dirs: list[tuple[str, str]]) -> str:
    """Supported assertion candidates only; competing cues stay available for human review."""
    labels = {d for d, rx in dirs if re.search(rx, sentence, re.I)}
    if len(labels) != 1:
        return "other"
    label = labels.pop()
    if label.startswith("ACD's direction") and (
        not re.search(_ASSERTED[family], sentence, re.I)
        or re.search(_OPPOSED[family], sentence, re.I)
    ):
        return "other"
    return label


def sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.;])\s+", " ".join(text.split()))


def directions(text: str) -> dict[str, dict[str, list[str]]]:
    """{語族: {向き: [文]}}。肯定・否定・競合を限定的に確認し、未対応は other に残す。"""
    out: dict[str, dict[str, list[str]]] = {}
    for name, rx, _cl, dirs in DIRECTED:
        for s in sentences(text):
            if re.search(rx, s, re.I):
                label = _direction(s, name, dirs)
                out.setdefault(name, {}).setdefault(label, []).append(s)
    return out


# 自己試験の文: 承認済みの本文 (EPL-2.0 / APSL-2.0 / GPL-2.0 / LGPL-2.1) と ACD-1.4 草案から逐語で取った。
#   仕分けの正規表現を変えたら、ここが同じ向きに落ちることを --self-test で確かめる
_SELF_TEST = [
    ("Except as expressly stated in Sections 2(a) and 2(b) above, Recipient receives no rights or licenses to the "
     "intellectual property of any Contributor under this Agreement, whether expressly, by implication, estoppel or "
     "otherwise.", "estoppel / estopped", "denies an implied licence"),
    ("In consideration of, and as a condition to, the licenses granted to You under this License, You hereby grant to "
     "any person or entity receiving or distributing Covered Code under this License a non-exclusive, royalty-free, "
     "perpetual, irrevocable license.", "consideration", "the price of a condition"),
    ("The act of running the Program is not restricted, and the output from the Program is covered only if its contents "
     "constitute a work based on the Program (independent of having been made by running the Program).",
     "independent(ly) of", "other"),
    ("Many people have made generous contributions to the wide range of software distributed through that system in "
     "reliance on consistent application of that system;", "rely / reliance", "other"),
    ("4.4 The licence in Section 4.1 is granted independently of Section 3, and not as a fallback for it: it takes "
     "effect whether or not Section 3 does.", "independent(ly) of", "ACD's direction"),
    ("4.4 The licence in Section 4.1 is granted independently of Section 3, and not as a fallback for it: it takes "
     "effect whether or not Section 3 does.", "fallback", "ACD's direction"),
    ("The Dedicator will not assert that this Dedication is revocable or ineffective for want of consideration or "
     "formality, and is estopped from doing so to the extent the law of any jurisdiction gives that principle effect.",
     "consideration", "ACD's direction"),
    ("The Dedicator will not assert that this Dedication is revocable or ineffective for want of consideration or "
     "formality, and is estopped from doing so to the extent the law of any jurisdiction gives that principle effect.",
     "estoppel / estopped", "ACD's direction"),
    ("that reliance is the purpose of this Dedication and not merely a foreseeable consequence of it.",
     "rely / reliance", "ACD's direction"),
]


# 人工の対照。実在するライセンスの引用や法的評価として扱わない。
_DIRECTION_CONTROLS = [
    ("No licence is granted independently of another licence.", "independent(ly) of", "other"),
    ("The licence is not granted independently of another licence.", "independent(ly) of", "other"),
    ("None of these grants are independent of another grant.", "independent(ly) of", "other"),
    ("The Dedicator is not estopped from denying the grant.", "estoppel / estopped", "other"),
    ("No grantor is estopped from denying the grant.", "estoppel / estopped", "other"),
    ("This grant fails for want of consideration.", "consideration", "other"),
    ("This grant is offered without consideration.", "consideration", "other"),
    ("The purpose of this licence is to disclaim reliance.", "rely / reliance", "other"),
    ("Reliance is not the purpose of this licence.", "rely / reliance", "other"),
    ("The purpose of this licence is to prohibit reliance.", "rely / reliance", "other"),
    ("No fee is due when this grant is a fallback for another.", "fallback", "other"),
    ("The grant is not only a fallback for another.", "fallback", "other"),
    ("This grant is not a fallback for another.", "fallback", "ACD's direction"),
    ("Each grant has its own terms, none is a fallback for another.", "fallback", "ACD's direction"),
    ("This grant shall not fail for want of consideration.", "consideration", "ACD's direction"),
    ("The Dedicator is estopped from denying the grant.", "estoppel / estopped", "ACD's direction"),
    ("The Dedicator intends that others rely on this Dedication.", "rely / reliance", "ACD's direction"),
    ("The licence is not revocable, and this grant stands independently of another grant.",
     "independent(ly) of", "ACD's direction"),
    ("No fees are due, and the Dedicator is estopped from denying the grant.",
     "estoppel / estopped", "ACD's direction"),
    ("No reporting duty is imposed, and the grant shall not fail for want of consideration.",
     "consideration", "ACD's direction"),
    ("Notices are not required, and reliance is the purpose of this Dedication.",
     "rely / reliance", "ACD's direction"),
    ("No fee is charged, and this grant is not a fallback for another.", "fallback", "ACD's direction"),
    ("This grant is independent of another grant, but this grant is not independent of that grant.",
     "independent(ly) of", "other"),
    ("The Dedicator is estopped from denying the grant, but no grantor is estopped from denying the grant.",
     "estoppel / estopped", "other"),
    ("This grant shall not fail for want of consideration, but this grant fails for want of consideration.",
     "consideration", "other"),
    ("Reliance is the purpose of this licence, but reliance is not the purpose of this licence.",
     "rely / reliance", "other"),
    ("This grant is not a fallback for another, but this grant is a fallback for another.",
     "fallback", "other"),
    ("This licence disclaims reliance.", "rely / reliance", "disclaims reliance"),
]


def self_test() -> int:
    import contextlib
    import io
    from unittest.mock import patch
    bad = []
    cases = _SELF_TEST + _DIRECTION_CONTROLS
    for text, family, want in cases:
        got = list(directions(text).get(family, {"(no sentence)": []}))
        if len(got) != 1 or not got[0].startswith(want):
            bad.append(f"{family}: expected '{want}…', got {got} for {text[:60]!r}")
    corpus_cases = [([], None), ([("empty", " \n ")], None),
                    ([("same", "first text"), ("same", "second text")], None),
                    ([("wrapped", "machine\nlearning; text and\ndata mining")], {"machine learning": 1, "text and data mining": 1}),
                    ([("hyphenated", "machine-\ngenerated material; this grant is not a fall-\nback.")], {"machine-generated": 1, "fallback": 1}),
                    ([("no-match", "Ordinary permission for use.")], {"machine learning": 0, "machine-generated": 0})]
    for rows, expected in corpus_cases:
        with patch.object(sys, "argv", ["measure_gap_claim.py"]), \
                patch.dict(main.__globals__, _corpus=lambda _argv: ("test corpus", rows)), \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            code = main()
        if ((code == 0) != (expected is not None) or
                any(not re.search(r"^  " + re.escape(term) + rf"\s+{count}\b", out.getvalue(), re.M)
                    for term, count in (expected or {}).items())):
            bad.append(f"corpus measurement: expected {expected}, got rc={code} for {rows!r}")
    # 実際の索引と詳細の読取り経路を通し、2 件目が別の本文でも部分集計を出さない。
    index = {"licenses": [{"licenseId": lid, "isOsiApproved": True} for lid in ("First", "Second")]}
    first = {"licenseId": "First", "licenseText": "Ordinary permission."}
    second = {"licenseId": "Second", "licenseText": "Machine learning."}
    detail_cases = [(second, 0), (first, 2), ({"licenseText": "Other text."}, 2),
                    (dict(second, licenseId=None), 2), (dict(second, licenseId="second"), 2),
                    ({"licenseId": "Second"}, 1)]
    for detail, want in detail_cases:
        replies = {INDEX: index, DETAIL.format("First"): first, DETAIL.format("Second"): detail}
        with patch.object(sys, "argv", ["measure_gap_claim.py", "--verbose"]), \
                patch.dict(main.__globals__, _get=lambda url: json.dumps(replies[url])), \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            code = main()
        output = out.getvalue()
        if (code != want or (want == 2 and (output or "SPDX Second:" not in err.getvalue()))
                or (want == 0 and not re.search(r"machine learning\s+1 .*\['Second'\]", output))
                or (want == 1 and "source failure" not in output)):
            bad.append(f"SPDX detail: expected rc={want}, got rc={code} for {detail!r}")
    with patch.object(sys, "argv", ["measure_gap_claim.py"]), \
            patch.dict(main.__globals__, _get=lambda url: '{"licenses":[{"isOsiApproved":true}]}'), \
            contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
        if main() != 2 or out.getvalue() or "SPDX index:" not in err.getvalue():
            bad.append("approved index row without licenseId did not stop the measurement")
    bad.extend(report_regressions())
    for b in bad:
        print("FAIL:", b)
    total = len(cases) + len(corpus_cases) + len(detail_cases) + 1
    print(f"self-test: {total - len(bad)} / {total} direction and corpus checks passed")
    return 1 if bad else 0


def report_regressions() -> list[str]:
    """実ファイルと main() で、詳細表示が該当文を切り詰めず、入力ページを落とさないことを確かめる。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    first = "The recipient disclaims reliance on preliminary notes."
    second = ("The recipient disclaims reliance on "
              + "the example wording and its repeated explanation " * 6
              + "except for the final written assurance.")
    other = "The author intends reliance on the final written assurance."
    texts = [first, second, other]
    rendered = {}
    bad = []
    with tempfile.TemporaryDirectory(prefix="gap-output-controls-") as tmp:
        (Path(tmp) / "Synthetic.txt").write_text("\n".join(texts), encoding="utf-8")
        for verbose in (False, True):
            argv = ["measure_gap_claim.py", "--texts", tmp] + (["--verbose"] if verbose else [])
            with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()) as output:
                code = main()
            rendered[verbose] = (code, output.getvalue())

        # 2 ページ目だけが命中。表示指定の位置で件数も入力の記録も変えてはならない。
        a, b = (str(Path(tmp) / name) for name in ("one.json", "two.json"))
        for path, body in ((a, "Any use."), (b, "Machine learning. Patent on output.")):
            page = {"slug": Path(path).stem, "content": {"rendered": body}}
            Path(path).write_text(json.dumps([page]), encoding="utf-8")
        wp = ["--wp-json", a, b]
        invalid = [["--wp-json", a, "--wp-json", b], ["--wp-json", a, "--typo", b],
                   ["--texts", tmp, tmp], ["--texts"], ["--wp-json"], ["--texts", tmp, *wp],
                   ["--wp-jsn", a]]
        baseline = None
        positions = [wp[:i] + ["--verbose"] + wp[i:] for i in range(len(wp) + 1)]
        for args in [wp, *positions, *invalid]:
            with patch.object(sys, "argv", ["measure_gap_claim.py", *args]), \
                    patch.object(urllib.request, "urlopen", side_effect=AssertionError("unexpected network lookup")), \
                    contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
                code = main()
            output = out.getvalue()
            if args in invalid:
                if code != 2 or output or "STOP:" not in err.getvalue():
                    bad.append(f"invalid corpus arguments accepted: {args}")
                continue
            if (code or not all(name + " sha256" in output for name in ("one.json", "two.json"))
                    or not all(re.search(r"^  " + term + r"\s+1\b", output, re.M)
                               for term in ("machine learning", "output near patent"))):
                bad.append(f"second WordPress page missing: {args}")
            if "--verbose" in args:
                if baseline is not None and output != baseline:
                    bad.append("WordPress evidence changed with --verbose position")
                baseline = output
    detail = rendered[True][1]
    if not all(text in detail for text in texts):
        bad.append("verbose output omitted a matching sentence or truncated its qualifier")
    elif detail.index(first) >= detail.index(second):
        bad.append("verbose output changed sentence order within one direction")
    for verbose, (code, output) in rendered.items():
        if code or not re.search(r"^  rely / reliance\s+1\b", output, re.M) or not re.search(
                r"^\s+1  disclaims reliance(?:  \[|$)", output, re.M):
            bad.append(f"verbose={verbose}: sentence count replaced distinct licence count")
    if any(text in rendered[False][1] for text in texts):
        bad.append("summary output unexpectedly includes the verbose sentences")
    return bad


def _get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")


def _corpus(argv: list[str]):
    """(母集団の説明, [(id, 本文 or None)])。None は取得の失敗 (0 として数えない)。"""
    # 表示の指定は母集団を変えない。入力の全体を確かめてからファイルを開く。
    args = [arg for arg in argv[1:] if arg != "--verbose"]
    mode, *paths = args or [None]
    if args and (mode not in ("--texts", "--wp-json") or not paths
                 or any(not path or path.startswith("-") for path in paths)
                 or (mode == "--texts" and len(paths) != 1)):
        raise ValueError("Use one --texts DIR or one --wp-json FILE [FILE ...], or omit both for SPDX")
    if mode == "--texts":
        d = Path(paths[0])
        files = sorted(d.glob("*.txt"))
        return f"{len(files)} text file(s) in {d}", [(f.stem, f.read_text(encoding="utf-8", errors="replace")) for f in files]
    if mode == "--wp-json":
        pages, digests = [], []
        for f in paths:
            raw = Path(f).read_bytes()
            digests.append(f"{Path(f).name} sha256 {hashlib.sha256(raw).hexdigest()[:12]}")
            batch = json.loads(raw.decode("utf-8"))
            if not isinstance(batch, list) or not all(isinstance(page, dict) for page in batch):
                raise SystemExit(f"{f}: expected a WordPress array of licence pages")
            pages.extend(batch)
        if any(not isinstance(p.get("slug"), str) or not p["slug"].strip() for p in pages):
            raise SystemExit("A WordPress licence page has no slug; cannot attribute its evidence.")
        rows = [(p["slug"], html.unescape(re.sub(r"<[^>]+>", " ", (p.get("content") or {}).get("rendered", ""))))
                for p in pages]
        return (f"opensource.org WP API license pages: {len(rows)} ({'; '.join(digests)})\n"
                f"  source: {WP_LICENSE_API.format('1, 2, …')}"), rows

    index = json.loads(_get(INDEX))
    osi = [row.get("licenseId") for row in approved_spdx_rows(index["licenses"])]
    if any(not isinstance(lid, str) or not lid or lid != lid.strip() for lid in osi):
        raise ValueError("SPDX index: invalid or missing licenseId for an approved entry")
    rows = []
    for lid in osi:
        try:
            detail = json.loads(_get(DETAIL.format(lid)))
        except Exception:            # noqa: BLE001 — 取得失敗は「未測定」として数える
            rows.append((lid, None))
            continue
        # 別の本文を要求した ID に帰属させない。取得失敗の例外処理の外で止める。
        if not isinstance(detail, dict) or detail.get("licenseId") != lid:
            raise ValueError(f"SPDX {lid}: detail licenseId missing or different from index")
        rows.append((lid, detail.get("licenseText") or ""))
    return f"SPDX License List {index.get('licenseListVersion')} — OSI-approved: {len(osi)}", rows


def main() -> int:
    if [arg for arg in sys.argv[1:] if arg != "--verbose"] == ["--self-test"]:
        return self_test()
    verbose = "--verbose" in sys.argv
    try:
        label, rows = _corpus(sys.argv)
    except ValueError as exc:
        print(f"STOP: {exc}; no complete measurement was calculated", file=sys.stderr)
        return 2
    print(label)
    ids = [lid for lid, _raw in rows]
    if not rows or len(ids) != len(set(ids)):
        print("ERROR: corpus is empty or contains duplicate identifiers; no measurement was made.", file=sys.stderr)
        return 2
    if not rows:
        print("No licence texts selected; no comparison can be reported.", file=sys.stderr)
        return 1

    identifiers = [lid for lid, _ in rows]
    if len(set(identifiers)) != len(identifiers):
        print("Duplicate licence identifiers in the comparison population; check for overlapping pages.", file=sys.stderr)
        return 1

    hits: dict[str, list[str]] = {t: [] for t in TERMS}
    near_patent_output: list[str] = []
    failures: list[str] = []
    directed: dict[str, dict[str, list[tuple[str, str]]]] = {}
    for lid, raw in rows:
        if raw is None or not raw.strip():
            failures.append(lid)
            continue
        # 折返しやタブは語の不在ではない。行末の実在するハイフンも保ったまま、分割された複合語をつなぐ。
        flat = " ".join(re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "-", raw).split())
        text = flat.lower()
        for fam, by in directions(flat).items():
            for d, ss in by.items():
                directed.setdefault(fam, {}).setdefault(d, []).extend((lid, sent) for sent in ss)
        for term in TERMS:
            if term in text:
                hits[term].append(lid)
        # §8.4 の枝: 特許の近傍に output が現れるか (250 字窓)
        for m in re.finditer(r"\boutputs?\b", text):
            if "patent" in text[max(0, m.start() - 250):m.start() + 250]:
                near_patent_output.append(lid)
                break

    for term, why in TERMS.items():
        found = hits[term]
        print(f"  {term:22} {len(found):3d}  {why}" + (f"  {found}" if verbose and found else ""))
    print(f"  {'output near patent':22} {len(near_patent_output):3d}  §8.4 search candidate (output/outputs near the string 'patent'; inspect the grant)"
          + (f"  {near_patent_output}" if verbose and near_patent_output else ""))
    print("\nWords in the selected corpus, sorted by direction (machine-sorted candidates; read the sentences with --verbose):")
    for fam, _rx, clause, dirs in DIRECTED:
        by = directed.get(fam, {})
        ids = {lid for v in by.values() for lid, _s in v}
        print(f"  {fam:22} {len(ids):3d}  {clause}")
        for d in [d for d, _ in dirs] + ["other"]:
            v = by.get(d, [])
            print(f"      {len({lid for lid, _s in v}):3d}  {d}" + (f"  {sorted({lid for lid, _s in v})}" if verbose and v else ""))
            if verbose:
                for lid, sent in v:
                    print(f"           {lid}: {sent}")
    if failures:
        print(f"  WARNING: {len(failures)} source failure(s) (unavailable or empty text). A failure is not counted as zero: {failures}")

    print("\nWhat this output does not establish: that machine learning is not permitted. A permissive licence "
          "permits it implicitly by permitting every use. The absence of a word is not the absence of an effect.")
    return 1 if failures else 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_gap_claim.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())

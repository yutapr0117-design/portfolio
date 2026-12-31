#!/usr/bin/env python3
"""measure_patent_reach.py — B10 の立証 (gap-measurements.md §1.133) を、審査者が自分で再現するための道具。

**なぜ在るか (2026-11-04)**: §1.133 は「OSI 承認済み・非 deprecated の全ライセンスのうち、作品を超える対象への
特許許諾と、条件の不在を同時に持つものは 0 本」と述べる。**測れると言う主張には、実際に走るコマンドを添える**
(measure_gap_claim.py が在るのと同じ理由・#122 / #123 の族)。この道具はその 0 を、原文の逐語つきで出し直す。

**測っているもの**:
  1. gap-census.md の全数表から、行為の限定が緩い S2 と、作品外の対象を名指す S3 を別々に拾う
  2. それぞれの SPDX 原文から、**条件** (notice 等の義務) と **終了** (terminate / ends) の文を逐語で出す
  3. S2 と S3 のうち条件の検出に至らなかった本の数を出す

**測っていないもの (重要)**:
  - census の範囲の分類 (`S1` = 作品・寄与に閉じる) は**読みの判定**で、この道具は検証しない。
    `S1` の本が実はモデルに届くと読めるなら、結論は変わりうる (§1.133「確立しないこと 2」)。
  - 条件・終了の検出は正規表現で、**見つけた文を示す**ことまでしかしない。見つからないことは「無い」の証明ではない。
  - 法的な効果。OSI の判断。

使い方:
    python3 .github/scripts/generate_gap_census.py --fetch-recorded  # 表の記録から取得。最新の調査は別のキャッシュで --fetch
    python3 .github/scripts/generate_gap_census.py --check   # census が取得した原文から再現するか
    python3 .github/scripts/measure_patent_reach.py          # 本道具
    python3 .github/scripts/measure_patent_reach.py --express # 明示の特許許諾を持つ全本の条件の文

**`--express` (2026-11-04)**: 主張は「範囲 ∧ 無条件 ∧ 終了なし」の連言なので、明示の特許許諾を持つ本が
すべて条件を持つなら、範囲の分類 (S1 / S2 / S3 = 読みの判定) に依拠せずに同じ結論が出る。全本の条件の文を
逐語で出し、見つからない本を数える。census の「明示」列には依拠する。patent の語は免責・留保にも現れるので、明示許諾かを検証するには該当文とその対象を原文で読む。
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(os.environ.get("GAP_CENSUS_CACHE", "/tmp/gap-census-cache"))
CENSUS = Path(os.environ.get("GAP_CENSUS_FILE", ROOT / "LICENSES" / "ACD-1.0.gap-census.md"))

# 条件は優先順に探す: notice 等の具体的な義務 → 条件付きの許諾の言い回し → 汎用の must。
# 汎用の "you must" を先にすると、BlueOak の受諾の文 ("you must agree to its rules") を拾い、
# 立証の根拠として示すべき notice の義務を出さない (2026-11-04 の初版で実際にそうなった)。
COND = [re.compile(p + r"(?:[^.]|(?<=\d)\.(?=\d)){0,160}", re.I) for p in (
    r"must (?:ensure|be included|retain|include|reproduce)",
    r"subject to the following conditions?",
    r"provided that",
    r"on condition that",
    r"you must",
)]
TERM = re.compile(r"(shall terminate|license ends immediately|terminated by the Licensor for cause|"
                  r"will terminate|terminates? automatically|rights .{0,40} terminate)[^.]{0,120}", re.I)


# 義務の形の語を優先し、TERMS AND CONDITIONS のような見出しに一致しないよう素の conditions は置かない。
EXPRESS_COND = [re.compile(p + r"(?:[^.]|(?<=\d)\.(?=\d)){0,150}", re.I) for p in (
    r"must (?:ensure|be included|retain|include|reproduce|be accompanied|cause|give|make|provide|keep|duplicate|inform)",
    r"(?:subject to|under) the following conditions?",
    r"provided that",
    r"on condition that",
    r"shall (?:retain|include|reproduce|provide|cause|ensure|give|keep|duplicate|inform|distribute|make available)",
    r"you (?:must|shall|agree to|may not)",
    r"(?:is|are) required to",
    r"\bmust\b",
)]


def verify_sources(meta: dict, rows: list[str]) -> dict[str, str] | None:
    """全数が揃っていなければ結論を出さない。照合した bytes の本文を返し、計測でも同じものを使う。

    2026-11-06 まで、原文が欠けた本は黙って飛ばされ、最後の "0" は欠けたまま完全に見えた (別の AI の patch の
    指摘・オーナーが渡した)。census の sha256 も照合するので、census と取得物が別の時点のものなら止まる。
    """
    cells = [[c.strip().strip("`") for c in ln.split("|")] for ln in rows]
    # 列の欠落・増加で分類の位置が変わった表を、完全な比較と扱わない。
    if any(len(c) != 13 for c in cells):
        print("ERROR: the comparison is incomplete: malformed census row (expected 11 columns).", file=sys.stderr)
        return None
    # (2026-12-03・束 3) #6283 / #6285 の早い停止は False を返していたが、この関数の失敗は None の約束 (main が
    #   `if sources is None` で見る)。False は通り抜けて rc 0 の結論になった。None と「比較が不完全」の文に揃える
    if any(len(c) < 7 for c in cells):
        print("ERROR: the comparison is incomplete: identifier, checksum, patent count, grant and scope are required",
              file=sys.stderr)
        return None
    ids = [c[1] for c in cells]
    issues, sources = [], {}
    if not isinstance(meta, dict):
        meta = {}
        issues.append("the source manifest is not an object")
    digests = meta.get("sha256")
    grant_labels = {"0", "M-免責", "M-方針", "M-留保", "明示", "明示（不行使）", "選択式"}
    if any(len(c) <= 4 or c[4] not in grant_labels for c in cells):
        print("ERROR: the comparison is incomplete: unrecognised patent-grant classification in census", file=sys.stderr)
        return None
    if not ids or len(set(ids)) != len(ids):
        issues.append("the census is empty or has duplicate identifiers")
    if type(meta.get("approved_nondeprecated")) is not int or meta.get("approved_nondeprecated") != len(ids):
        issues.append("the census row count differs from the fetched SPDX population")
    if meta.get("failed") != [] or type(meta.get("fetched")) is not int or meta.get("fetched") != len(ids):
        issues.append("the SPDX fetch was incomplete")
    if not isinstance(digests, dict):
        issues.append("the source checksum manifest is missing")
        digests = {}
    if set(digests) != set(ids):
        issues.append("the census identifiers and the source checksum manifest differ")
    for c in cells:
        if len(c) != 13:
            issues.append(f"{c[1]}: the census row does not have all 11 columns")
            continue
        if len(c) <= 5 or c[5] not in {"—", "S1", "S2", "S3"}:
            issues.append(f"{c[1]}: missing or unrecognised patent scope classification")
            continue
        lid, recorded = c[1], c[2]
        grant, scope = c[4], c[5]
        express_grants = {"明示", "明示（不行使）"}
        if grant not in express_grants | {"0", "M-免責", "M-留保", "M-方針", "選択式"}:
            issues.append(f"{lid}: the census patent-grant classification is missing or unknown: {grant!r}")
        expected_scopes = {"S1", "S2", "S3"} if grant in express_grants else {"—"}
        if scope not in expected_scopes:
            issues.append(f"{lid}: the census scope classification is missing or inconsistent with {grant!r}: {scope!r}")
        source = CACHE / f"{lid}.txt"
        if not source.is_file():
            issues.append(f"{lid}: the SPDX source is missing")
            continue
        try:
            data = source.read_bytes()
            text = data.decode("utf-8")
        except (OSError, UnicodeError) as exc:
            issues.append(f"{lid}: the SPDX source cannot be read as UTF-8 ({exc})")
            continue
        if not text.strip():
            issues.append(f"{lid}: the SPDX source is empty")
        # generate_gap_census.py の TERMS / pclass と同じ部分一致。未選択行も原文で照らす。
        # 語の存在は許諾の証明ではない。分類 0（語が無い）との境界だけが機械で決まる。
        hits = len(re.findall("patent", text, re.I))
        if (c[3] or "0") != str(hits):
            issues.append(f"{lid}: census patent count differs from the source (expected {hits})")
        if (grant == "0") != (hits == 0):
            issues.append(f"{lid}: patent-grant classification {grant!r} conflicts with {hits} patent matches")
        sources[lid] = text
        actual = hashlib.sha256(data).hexdigest()
        if lid in digests and actual != digests[lid]:
            issues.append(f"{lid}: the SPDX source differs from the fetched checksum")
        if actual[:12] != recorded:
            issues.append(f"{lid}: the census was generated from a different text")
    if issues:
        for issue in issues[:20]:
            print(f"ERROR: the comparison is incomplete: {issue}", file=sys.stderr)
        print(f"ERROR: {len(issues)} problem(s). No full-population result is given. If the SPDX list has moved since the "
              "census was made, run: python3 .github/scripts/generate_gap_census.py", file=sys.stderr)
        return None
    return sources


# §3.3(a) の通知維持を §1.2 の Compatible Licence の定義中の provided that より先に示す。
# 両モードが既に拾う語の部分集合。新たな条件を数えない。
CONVEY_NOTICE = re.compile(r"\bprovided that You: a\) retain Notices\b", re.I)


def condition(text, patterns):
    return CONVEY_NOTICE.search(text) or next((m for rx in patterns if (m := rx.search(text))), None)


def excerpt(source, match, first_line=1):
    """空白を畳んだ文字列の一致位置から、照合済みの原文の行と段落を引く。"""
    if not match:
        return "(none found)"
    # 同じ語句が二度出ても、最初の語句を引き直さずに実際に一致した方を使う。
    lines = source.splitlines()
    word_lines = [i for i, line in enumerate(lines) for _ in line.split()]
    start = word_lines[match.string.count(" ", 0, match.start())]
    end = word_lines[match.string.count(" ", 0, match.end() - 1)]
    lo, hi = start, end
    while lo > 0 and lines[lo - 1].strip():
        lo -= 1
    while hi + 1 < len(lines) and lines[hi + 1].strip():
        hi += 1
    quote = " ".join(" ".join(lines[lo:hi + 1]).split())
    if len(quote) > 800:
        lo, hi = start, end
        quote = f"… {match.group().strip()} …"
    return f"[L{first_line + lo}-L{first_line + hi}] {quote}"


def express(rows: list[str], sources: dict[str, str]) -> int:
    ids = []
    for ln in rows:
        cells = [c.strip().strip("`") for c in ln.split("|")]
        if len(cells) > 4 and cells[4].startswith("明示"):
            ids.append(cells[1].strip("`"))
    if not ids:
        print("ERROR: no licences with an express patent grant were selected; no comparison result is given.",
              file=sys.stderr)
        return 2
    by_text = {}
    for lid in sorted(ids):
        by_text.setdefault(sources[lid], []).append(lid)
    print(f"# {len(ids)} SPDX IDs, {len(by_text)} distinct UTF-8 texts. ID choices remain separate.")
    for names in by_text.values():
        if len(names) > 1:
            print("# Same bytes  " + ", ".join(names))
    missing = []
    for lid in sorted(ids):
        source = sources[lid]
        boundary = re.search(r"(?m)^\s*TERMS AND CONDITIONS\s*$", source)
        offset = boundary.end() if boundary else 0
        first_line = 1 + source.count("\n", 0, offset)
        body = source[offset:]
        m = condition(" ".join(body.split()), EXPRESS_COND)
        print(f"{lid}: {excerpt(body, m, first_line)}")
        if not m:
            missing.append(lid)
    print(f"\n# Of {len(ids)} licences classified as having an express patent grant, no obligation pattern matched in: {len(missing)} {missing}")
    if missing:
        print("# REVIEW REQUIRED: the conjunction in gap-measurements.md §1.133 is not reproduced. "
              "Read the full text of each licence listed above before relying on it.")
        return 1
    print("# This reproduces the conjunction in gap-measurements.md §1.133 without relying on the scope classification. "
          "Whether each sentence found is a condition is for a person to read.")
    return 0


# 出力は英語で書く (2026-11-06)。これは審査者が自分で走らせる道具で、提出の最も強い主張を再現する。
# 終了コードは 0 = 主張を再現した / 1 = 反例が出た / 2 = 全数が揃わず結論を出していない。
def main() -> int:
    if not (CACHE / "_meta.json").exists():
        print(f"SPDX sources not found in {CACHE}. Run first: python3 .github/scripts/generate_gap_census.py --fetch-recorded")
        return 2
    try:
        meta = json.loads((CACHE / "_meta.json").read_text(encoding="utf-8"))
        rows = [ln for ln in CENSUS.read_text(encoding="utf-8").splitlines() if ln.startswith("| `")]
    except (OSError, ValueError) as exc:
        print(f"ERROR: the census or source manifest cannot be read: {exc}", file=sys.stderr)
        return 2
    if not isinstance(meta, dict):
        print("Expected a JSON object in the SPDX source manifest", file=sys.stderr)
        return 2
    sources = verify_sources(meta, rows)
    if sources is None:
        return 2
    print("# Excerpts cite lines in each cached SPDX text. Whitespace is normalized. Read the full terms for scope.")
    if "--express" in sys.argv:
        print(f"# SPDX licenseListVersion {meta.get('licenseListVersion')} / releaseDate {meta.get('releaseDate')} / "
              f"fetched {meta.get('fetched_at')} / OSI-approved and not deprecated: {len(rows)}")
        return express(rows, sources)
    beyond = []
    groups = {"S2": [], "S3": []}
    for ln in rows:
        cells = [c.strip().strip("`") for c in ln.split("|")]
        if len(cells) > 5 and cells[5] in ("S2", "S3"):
            beyond.append(cells[1].strip("`"))
            groups[cells[5]].append(beyond[-1])
    print(f"# SPDX licenseListVersion {meta.get('licenseListVersion')} / releaseDate {meta.get('releaseDate')} / "
          f"fetched {meta.get('fetched_at')} / OSI-approved and not deprecated: {meta.get('approved_nondeprecated')}")
    print(f"# Of {len(rows)} census rows, selected for review: {len(beyond)}")
    for key, label in (("S2", "broader acts on the work"), ("S3", "additional subject matter")):
        print(f"# {key} ({label}): {len(groups[key])} {groups[key]}")
    print()
    if not beyond:
        print("ERROR: no S2 or S3 rows were selected; no comparison result is given.", file=sys.stderr)
        return 2
    unconditional = []
    for lid in beyond:
        t = " ".join(sources[lid].split())
        c = condition(t, COND)
        ends = [m for m in TERM.finditer(t) if not re.search(r"(?:never|not)\s+$", t[:m.start()], re.I)]
        # CERN-OHL-P §6.1 の例外だけで止めず、§6.2 の終了事由を含む段落を優先する。
        e = next((m for m in ends if "shall terminate" in m.group().lower()), ends[0] if ends else None)
        print(f"## {lid}")
        print(f"- condition: {excerpt(sources[lid], c)}")
        print(f"- termination: {excerpt(sources[lid], e)}")
        if not c:
            unconditional.append(lid)
    print()
    print(f"# S2 or S3 with no condition pattern found: {len(unconditional)} {unconditional}")
    if unconditional:
        print("# REVIEW REQUIRED: the claim in gap-measurements.md §1.133 is not reproduced. "
              "Read the full text of each licence listed above before relying on it.")
        return 1
    print("# This reproduces the claim in gap-measurements.md §1.133. The S1 / S2 / S3 classification is a reading "
          "recorded in the census; this tool does not verify it.")
    return 0


def source_selftest() -> int:
    """実 main へ一時的な全数表と本文を渡す。正式な比較資料・取得記録・判定は変更しない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    normal = b"You must retain this notice."
    other = b"Redistribution is permitted without charge."
    cases = (
        ("valid", normal, other, 0, None),
        ("notice over definition", b"Compatible licence provided that other terms apply.\n\n"
         b"3.3 You may Convey changes provided that You:\n\n  a) retain Notices;\n", other, 0, None),
        ("cure period", b"You must retain the notice.\r\n\r\nIf notified, cure within 30 days.\r\n"
         b"Otherwise your license ends immediately.\r\n", other, 0, None),
        ("repeated text", b"You must retain the notice.\n\nTERMS AND CONDITIONS\n\n"
         b"You must retain the notice.\n", other, 0, None),
        ("long paragraph", b"x " * 500 + b"You must retain this notice.", other, 0, None),
        ("termination trigger", b"You must retain a copy unless terminated by the Licensor for cause.\n\n"
         b"If you sue, permission shall terminate.", other, 0, None),
        ("empty unselected", normal, b"", 2, None),
        ("whitespace unselected", normal, b" \n\t", 2, None),
        ("invalid UTF-8 unselected", normal, b"\xffOrdinary text.", 2, None),
        ("invalid UTF-8 selected", normal + b"\xff", other, 2, None),
        ("counterexample", b"Redistribution is unrestricted.", other, 1, None),
        ("valid Unicode", normal, "Les droits sont accordés.".encode(), 0, None),
        ("wrong hash", normal, other, 2, "wrong hash"),
        ("cache replaced after verified read", normal, other, 0, "replace"),
    )
    bad, total = [], 0
    read_bytes = Path.read_bytes
    for label, selected, rest, wanted, alteration in cases:
        for mode in ([], ["--express"]):
            total += 1
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                # 合成の明示許諾にも表の patent 欄に対応する語を 1 回置く。
                data = {"Selected": selected + b"\n\nPatent licence.", "Other": rest}
                sha = {lid: hashlib.sha256(raw).hexdigest() for lid, raw in data.items()}
                for lid, raw in data.items():
                    (root / f"{lid}.txt").write_bytes(raw)
                if alteration == "wrong hash":
                    sha["Other"] = "0" * 64
                (root / "_meta.json").write_text(json.dumps({
                    "approved_nondeprecated": 2, "fetched": 2, "failed": [], "sha256": sha}), encoding="utf-8")
                census = root / "census.md"
                census.write_text(f"| `Selected` | `{sha['Selected'][:12]}` | 1 | 明示 | S3 | | | | | | |\n"
                                  f"| `Other` | `{sha['Other'][:12]}` | 0 | 0 | — | | | | | | |\n", encoding="utf-8")

                def read(path):
                    raw = read_bytes(path)
                    if alteration == "replace" and path == root / "Selected.txt":
                        path.write_bytes(b"Redistribution is unrestricted.")
                    return raw

                output, error = io.StringIO(), io.StringIO()
                with (patch.dict(globals(), CACHE=root, CENSUS=census),
                      patch.object(sys, "argv", [__file__, *mode]), patch.object(Path, "read_bytes", read),
                      contextlib.redirect_stdout(output), contextlib.redirect_stderr(error)):
                    result = main()
                text = output.getvalue()
                expected = {
                    "notice over definition": "[L3-L5] 3.3 You may Convey changes provided that You: a) retain Notices;",
                    "cure period": "[L1-L1] You must retain the notice." if mode else
                                   "[L3-L4] If notified, cure within 30 days. Otherwise your license ends immediately.",
                    "repeated text": "[L5-L5] You must retain" if mode else "[L1-L1] You must retain",
                    "long paragraph": "[L1-L1] … must retain this notice …",
                    "termination trigger": "You must retain a copy" if mode else
                                           "[L3-L3] If you sue, permission shall terminate.",
                }.get(label, "")
                if (expected not in text or result != wanted or (wanted == 2 and ("comparison is incomplete" not in error.getvalue()
                                                          or "This reproduces" in text or "REVIEW REQUIRED" in text))
                        or (wanted == 0 and "This reproduces" not in text)
                        or (wanted == 1 and "REVIEW REQUIRED" not in text)):
                    bad.append(f"{label} ({mode or 'default'}): exit {result}, expected {wanted}")
    print(f"source self-test: {total - len(bad)} passed" + (f"; failures: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-sources"]:
        raise SystemExit(source_selftest())
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_patent_reach.py (docstring なし)')
        _sys_help.exit(0)
    unknown = [arg for arg in sys.argv[1:] if arg != "--express"]
    if unknown:
        print(f"Unknown argument: {unknown[0]}. Use --help for usage.", file=sys.stderr)
        sys.exit(2)
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required")
    sys.exit(main())

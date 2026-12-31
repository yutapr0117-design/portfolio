#!/usr/bin/env python3
"""
generate_spdx_license_xml.py — 指定した版の SPDX 提出用 XML を **本文から生成** する。

実行: python3 .github/scripts/generate_spdx_license_xml.py
出力: LICENSES/ACD-<版>.spdx.xml（`--version N.M`・既定 1.0。1.0 の出力は凍結された提出物で 1 byte も変えない）

## なぜ生成にするのか

SPDX License List への収録が受理されると、提出者は **XML とテストテキストの作成を手伝う**
ことを求められる。その XML を手書きすると、**ライセンス本文を改善するたびに XML が silent に
古くなる** —— しかも XML は普段誰も読まないので、drift に気付く経路が無い。
これは本リポジトリが繰り返し潰してきた「宣言はあるが実態が伴わない」class そのもの。

そこで **`LICENSES/ACD-1.0.txt` を単一ソースとして XML を導出**し、Check 445 が
「再生成して一致するか」を BLOCKING で検証する (STATUS.md に対する Check 121 と同じ設計)。
未凍結の版は本文から生成する。既に FREEZE-DATA に固定した XML と異なる生成内容は、
書込み前に停止する。凍結済みの版は `--version N.M --check` で照合し、差分を上書きしない。

## SPDX の schema

    <SPDXLicenseCollection xmlns="http://www.spdx.org/license">
      <license isOsiApproved="..." licenseId="..." name="...">
        <crossRefs><crossRef>...</crossRef></crossRefs>
        <notes>...</notes>
        <text>
          <titleText><p>...</p></titleText>
          <p>...</p>
        </text>
      </license>
    </SPDXLicenseCollection>

ライセンス本文には `<optional>` / `<alt>` を置かず、本文をそのまま再符号化する
方針を採る。Work に添える通知の Full text URL と、角括弧の空欄（1.6 草案から・名と日付）には `<alt>` を使う。
SPDX の照合用タグは、別の表記を同じライセンスと識別するための規則であり、
改変本文を頒布する許可ではない。本文の名前・識別子の下での頒布を定める
§16.4 とは区別する（公式の matching guidelines と XML fields は設計根拠 §9）。
"""

from __future__ import annotations

import hashlib
import argparse

import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from _lib_draft_markers import NOTICE_LEAD, clause_by_lead

if sys.version_info < (3, 10):
    # check_repository_consistency.py 等と同様 3.10+ 専用 (PEP 604 の `str | None` を使う)。
    # guard が無いと Python 3.9 で cryptic な TypeError になる (Check 104 が強制)。
    print("ERROR: generate_spdx_license_xml.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[2]
# **版は引数で選ぶ (2026-11-01・portfolio-25 の依頼)**: `--version 1.3` で LICENSES/ACD-1.3.txt から
# LICENSES/ACD-1.3.spdx.xml を作る。既定は 1.0 (凍結された提出物・Check 453 が pin) で、
# 1.0 の出力は 1 byte も変わらないこと (Check 445a / 453) を保ったまま、出す版の XML を作れるようにする。
def version_number(value: str) -> str:
    if not re.fullmatch(r"\d+\.\d+", value):
        raise argparse.ArgumentTypeError("--version は N.M の形で指定する")
    return value


VERSION = "1.0"
SRC = ROOT / "LICENSES" / f"ACD-{VERSION}.txt"
OUT = ROOT / "LICENSES" / f"ACD-{VERSION}.spdx.xml"
LICENSE_DECL = ROOT / "LICENSE"


def _meta() -> tuple[str, str, str]:
    """選択した出典 SRC から識別子と canonical URL を導出する。"""
    # 2026-10-25: このリポジトリに適用する版を ACD-1.3 へ切り替えた。この XML は凍結された
    # **1.0 の提出物**なので、識別子と URL は適用宣言 (LICENSE) ではなく**出典の本文**から導出する
    # (LICENSE から導出したままだと、適用する版を変えた瞬間に 1.0 の XML が 1.3 を名乗る)。
    rel = SRC.relative_to(ROOT).as_posix()
    m_ver = re.match(r"LICENSES/(ACD-\d+\.\d+)\.txt$", rel)
    if not m_ver:
        raise SystemExit(f"ERROR: 出典 {rel} から識別子を導出できない")
    url = f"https://yutapr0117-design.github.io/portfolio/{rel}"
    return m_ver.group(1), url, rel


def _blocks(body: str) -> list[str]:
    """空行区切りの段落へ分割する (行内の折り返しは 1 段落に畳む)。

    ライセンス本文は 79 桁で折り返してあるが、XML では段落が意味単位なので
    改行を空白へ潰す。ただし**条項番号で始まる行は新しい段落**として扱う
    (`  3.1  ...` のような番号が段落頭に来ないと、条項の境界が失われる)。
    """
    out: list[str] = []
    cur: list[str] = []
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            if cur:
                out.append(" ".join(cur))
                cur = []
            continue
        # 条項番号 / 節見出し / 小項目は新しい段落を開始する。
        # [FIX 2026-08-23] 判定を **インデント込み**にした。従来は行を strip してから番号
        #   パターンを見ていたため、**折り返しの継続行がたまたま番号で始まる**と新段落として
        #   切られ、**1 つの文が 2 つの <p> に割れていた** (実測 3 箇所。例: §16.5 の
        #   「…and Section」/「10.5 applies.」、§5.2(c) の「…narrower than Section」/
        #   「15.1 requires it to be read.」)。SPDX はテキスト照合なので、提出物が文を壊すのは
        #   体裁の問題では済まない。本文は桁揃えが厳密 (条項 = indent 2 / 節見出し = 0 /
        #   小項目 = 7 / 継続行 = それより深い) なので、インデントで確実に判別できる。
        _ind = len(line) - len(line.lstrip())
        _is_start = (
            (_ind == 0 and re.match(r"^\d+\.\s+[A-Z]", stripped))
            or (_ind == 2 and re.match(r"^\d+\.\d+\s", stripped))
            or (_ind == 7 and re.match(r"^\([a-z]\)\s", stripped))
        )
        if _is_start and cur:
            out.append(" ".join(cur))
            cur = []
        cur.append(stripped)
    if cur:
        out.append(" ".join(cur))
    return out


def _standard_header(src: str) -> str:
    """§16.1 が定める通知文を **本文から導出**して standardLicenseHeader 用に整形する。

    SPDX ツールはこの要素で「ソースファイルに書かれた通知」を照合する。§16.2 は
    「識別子・SPDX タグ・名称による参照で十分な通知になる」と述べているので、その通知が
    **機械に認識されなければ宣言が届かない** —— ライセンス本文だけ登録して header を
    省くと、識別子タグは拾えても散文の通知は拾えない。

    `<location of this file>` は適用ごとに変わるので `<alt>` で可変部として表す。これは
    §16.4 (本文を改変して同名で配布しない) と衝突しない —— **header は Work に添える通知
    であって、この Dedication の本文ではない** (§16.5 が両者を分けている)。
    """
    # [FIX 2026-08-24] 通知文の抽出を**インデント由来**にした。従来は行頭の文字列
    #   ("This work" / "(ACD-1.0)" / "Full text:" / "SPDX-License") をハードコードした
    #   リストで絞っており、§16.1 に行を足すと **silent に落ちた** (実測: 「Machine learning
    #   … a patent licence is granted.」を足したら header から消え、Check 445e は 3 つの
    #   マーカー存在しか見ないので緑のままだった)。本文では通知ブロックだけが
    #   **条項本文より深くインデント**されている (条項継続 = 7 / 通知 = 11) ので、
    #   そこから導出すれば行を足しても落ちない。
    block = clause_by_lead(src, NOTICE_LEAD)[1]  # 1.4 まで §16.1・1.5 から §10.1。次の条の行頭まで
    raw = [l.strip() for l in block.splitlines()
           if l.strip() and (len(l) - len(l.lstrip())) >= 11]
    # 79 桁の折り返しを論理単位へ畳む (本文側と同じ規律 —— **折り返しを段落境界にしない**)。
    # 新しい論理単位が始まるのは "Full text:" と "SPDX-License-Identifier:" の 2 つだけ。
    notice: list[str] = []
    for l in raw:
        if notice and not l.startswith(("Full text:", "SPDX-License-Identifier:")):
            notice[-1] += " " + l
        else:
            notice.append(l)
    # 可変部は場所だけ。後続の文を定型の <alt> で消したり、二つの場所を同じ欄にしない。
    locations = [line for line in notice if line.startswith("Full text:")]
    if locations and locations != ["Full text: <location of this file>"]:
        raise ValueError("通知の Full text: は単一の場所の空欄だけを想定。原文の続きと重複を確認する")
    out = []
    for l in notice:
        if l.startswith("Full text:"):
            out.append('      <p>Full text: <alt match=".+" name="fullTextLocation">'
                       '&lt;location of this file&gt;</alt></p>')
        else:
            out.append(f"      <p>{_blanks_as_alt(escape(l))}</p>")
    return "\n".join(out)


def _blanks_as_alt(escaped: str) -> str:
    """通知の文の中の角括弧の空欄 (`[Name or pseudonym]`・`[date]`) を `<alt>` の可変部にする。

    [2026-12-22] 1.6 草案の 10.1 の例の通知は、`Full text:` の欄に加えて名と日付の 2 欄を持つ。
    `Full text:` だけを `<alt>` にしていたので、出す版を替えた日に 2 欄が固定の文として出て、
    名と日付を埋めた実際の通知が SPDX の照合で一致しなくなる (issue 10588)。1.0〜1.5 の通知に
    角括弧は無いので、凍結した XML の byte は変わらない。

    >>> _blanks_as_alt("[Name or pseudonym] released this work on [date] under")
    '<alt match=".+" name="nameOrPseudonym">[Name or pseudonym]</alt> released this work on <alt match=".+" name="date">[date]</alt> under'
    >>> _blanks_as_alt("This work is released under the Autonomous Commons Dedication 1.4")
    'This work is released under the Autonomous Commons Dedication 1.4'
    """
    def _one(m: re.Match) -> str:
        words = re.findall(r"[A-Za-z0-9]+", m.group(1))
        name = (words[0].lower() + "".join(w.capitalize() for w in words[1:])) if words else "blank"
        return f'<alt match=".+" name="{name}">{m.group(0)}</alt>'
    return re.sub(r"\[([^\]\n]+)\]", _one, escaped)


# 1.0 の文は凍結された提出物なので動かさない。§6 と §9 を差と述べるのは 2026-11-04 の再検証で外した主張で、
# 提出状況の文は凍結のあとに偽になるので、1.1 以降の文には入れない (2026-11-07)。
NOTES_1_0 = """      A zero-condition public dedication written for works that are meant to be learned
      from. It differs from existing dedications in three operative respects: it grants an
      express patent licence (section 8), it affirmatively permits text and data mining and
      machine learning and declines to make any reservation (section 6), and it makes the
      recipient's permissions independent of whether copyright subsists in machine-generated
      material (section 9). Not submitted to OSI at the time of this entry."""
NOTES = """      A dedication and an independent licence, written for works that are meant to be learned
      from. It grants patents that reach models and outputs (section 8.4), imposes no condition
      on the recipient (section 10.1), and names the sui generis database right and its own
      verbs (section 7.2)."""
# 1.5 の書き直し (2026-11-24・議題 15) で条の番号が変わった
NOTES_1_5 = NOTES.replace("section 8.4", "section 2.3").replace("section 10.1", "section 4.1").replace("section 7.2", "section 2.2")


def _source_parts(src: str) -> tuple[str, str, str]:
    """既存 ACD 書式の題名・版・本文を返す。区切り線前の説明は本文にしない。"""
    separator = "\n" + "-" * 80 + "\n"
    _metadata, found, titled = src.partition(separator)
    if not found:
        titled = src  # 1.0 / 身分表示を省いた本文
    start = re.search(r"(?m)^(?:PREAMBLE(?:[ \t]+\([^\n]*\))?|1\. DEFINITIONS)[ \t]*$", titled)
    if not start:
        raise ValueError("本文領域に PREAMBLE または 1. DEFINITIONS の行頭見出しが無い")
    head = [line.strip() for line in titled[:start.start()].splitlines() if line.strip()]
    if (len(head) not in (2, 3) or head[0] != "Autonomous Commons Dedication"
            or not re.fullmatch(r"Version \d+\.\d+", head[1])
            or (len(head) == 3 and not re.fullmatch(r"Short identifier: ACD-\d+\.\d+", head[2]))):
        raise ValueError("本文領域の題名 / Version / 任意の Short identifier を一意に読めない")
    return head[0], head[1], titled[start.start():]


def source_boundary_failures() -> list[str]:
    """実 build の出力で、metadata の同じ語を本文へ混ぜない対照。実在の提出物には書かない。"""
    import tempfile
    import xml.etree.ElementTree as ET
    from unittest.mock import patch

    title = "Autonomous Commons Dedication\nVersion 9.9\n\nShort identifier: ACD-9.9\n\n"
    terms = "1. DEFINITIONS\n\n  1.1 A synthetic term.\n\nEND OF TERMS\n"
    preamble = "PREAMBLE (informative)\n\nA synthetic preamble.\n\n" + terms
    separator = "\n" + "-" * 80 + "\n"
    cases = [
        ("no metadata", title + preamble, True, True),
        ("metadata", "ACD-9.9 -- FROZEN TEXT.\n" + separator + title + preamble, True, True),
        ("inline PREAMBLE", "Administrative note: PREAMBLE remains informative.\n" + separator + title + preamble, True, True),
        ("heading in metadata", "PREAMBLE (metadata)\n1. DEFINITIONS\n" + separator + title + preamble, True, True),
        ("no preamble", title + terms, True, False),
        ("metadata PREAMBLE only", "PREAMBLE (metadata)\n" + separator + title + terms, True, False),
        ("blank lines", "\n\n" + title + preamble, True, True),
        ("optional identifier", title.replace("Short identifier: ACD-9.9\n\n", "") + preamble, True, True),
        ("missing heading", title + "A synthetic text.\n", False, False),
        ("unknown heading", title + preamble.replace("PREAMBLE (informative)", "PREAMBLE-NOTE"), False, False),
        ("missing title", title.replace("Autonomous Commons Dedication\n", "") + preamble, False, False),
        ("missing version", title.replace("Version 9.9\n", "") + preamble, False, False),
        ("unknown front matter", title + "Administrative note: PREAMBLE.\n" + preamble, False, False),
        ("missing separator", "ACD-9.9 -- FROZEN TEXT.\n" + title + preamble, False, False),
    ]
    failures = []
    ns = {"s": "http://www.spdx.org/license"}
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "LICENSES" / "ACD-9.9.txt"
        source.parent.mkdir()
        with patch.dict(globals(), ROOT=root, SRC=source, VERSION="9.9"):
            for name, text, valid, has_preamble in cases:
                source.write_text(text, encoding="utf-8")
                try:
                    xml = ET.fromstring(build())
                except ValueError:
                    if valid:
                        failures.append(name + ": 正常な入力を拒否")
                    continue
                license = xml.find("s:license", ns)
                paragraphs = ["".join(p.itertext()) for p in license.findall("s:text//s:p", ns)]
                expected = ["Autonomous Commons Dedication", "Version 9.9"]
                if has_preamble:
                    expected += ["PREAMBLE (informative)", "A synthetic preamble."]
                expected += ["1. DEFINITIONS", "1.1 A synthetic term.", "END OF TERMS"]
                if not valid or license.get("name") != "Autonomous Commons Dedication 9.9" or paragraphs != expected:
                    failures.append(name + ": 題名または本文の範囲が違う")
    return failures


def source_identity_problem(source_id: str, version_line: str, source: str,
                            requested_version: str) -> str | None:
    r"""出力の名・本文の版・任意の短い識別子を同じ版に結び付ける。

    >>> source_identity_problem('ACD-9.9', 'Version 9.9', 'Short identifier: ACD-9.9\nPREAMBLE\n', '9.9') is None
    True
    >>> source_identity_problem('ACD-9.9', 'Version 9.8', 'Short identifier: ACD-9.9\nPREAMBLE\n', '9.9') is not None
    True
    >>> source_identity_problem('ACD-9.9', 'Version 9.9', 'Short identifier: ACD-9.8\nPREAMBLE\n', '9.9') is not None
    True
    >>> source_identity_problem('ACD-9.8', 'Version 9.9', 'PREAMBLE\n', '9.9') is not None
    True
    >>> source_identity_problem('ACD-9.9', 'Version 9.9', '1. DEFINITIONS\nA historical ACD-9.8 reference.\n', '9.9') is None
    True
    >>> source_identity_problem('ACD-9.9', 'Version 9.9', 'PREAMBLE\nShort identifier: ACD-9.8\n', '9.9') is None
    True
    >>> source_identity_problem('ACD-9.9', 'Version 9.9', 'Short identifier: ACD-9.8\n' + '-' * 80 + '\nVersion 9.9\nPREAMBLE\n', '9.9') is None
    True
    """
    expected = f"ACD-{requested_version}"
    if source_id != expected or version_line != f"Version {requested_version}":
        return f"出典の file 名 {source_id}・見出し {version_line!r}・指定した版 {expected} が一致しない"
    titled = source.split("\n" + "-" * 80 + "\n", 1)[-1]
    front = re.split(r"(?m)^(?:PREAMBLE|1\. DEFINITIONS)\b", titled, maxsplit=1)[0]
    identifiers = [line.strip() for line in front.splitlines() if line.strip().startswith("Short identifier:")]
    if identifiers and identifiers != [f"Short identifier: {expected}"]:
        return f"本文の Short identifier {identifiers!r} が出典の版 {expected} に一意に定まらない"
    return None


def build() -> str:
    spdx_id, url, _rel = _meta()
    src = SRC.read_text(encoding="utf-8")

    # 1.1 以降の本文は冒頭に身分表示 (FROZEN TEXT / NOT SUBMITTED ...) を持ち、`-` × 80 の区切り線の
    # **後**に題名が来る。区切り線より前を題名と読むと、SPDX の name が身分表示の文になる
    # (2026-11-01 に 1.3 で実測: name="ACD-1.3 -- FROZEN TEXT. NOT SUBMITTED FOR APPROVAL. and")。
    # 1.0 は区切り線を持たないので、従来どおり先頭行が題名 (凍結された 1.0 の出力は変わらない)。
    title, version_line, body = _source_parts(src)
    problem = source_identity_problem(spdx_id, version_line, src, VERSION)
    if problem:
        raise ValueError(problem)
    # SPDX の name は版数まで含めるのが慣例 (例: "Creative Commons Zero v1.0 Universal")。
    # 識別子側は ACD-1.0 なので、name も "…… 1.0" まで書かないと一覧で版が判らない。
    full_name = f"{title} {version_line.split()[-1]}"

    # 本文は PREAMBLE (無い版は第 1 節) 以降を、preamble も含めてそのまま保存する。
    # これは本生成器の方針であり、SPDX の照合規則が file 全体の byte 一致を求めるという意味ではない。
    paragraphs = "\n".join(
        f"        <p>{escape(p)}</p>" for p in _blocks(body)
    )
    header = _standard_header(src)

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!--
  自動生成 — 手で編集しないこと。
  単一ソース: {_rel}
  再生成    : npm run spdx-xml   (= python3 .github/scripts/generate_spdx_license_xml.py)
  同期強制  : Check 445 (BLOCKING) が「再生成して一致するか」を検証する
-->
<SPDXLicenseCollection xmlns="http://www.spdx.org/license">
  <license isOsiApproved="false" licenseId="{escape(spdx_id)}" name="{escape(full_name)}">
    <crossRefs>
      <crossRef>{escape(url)}</crossRef>
    </crossRefs>
    <notes>
{NOTES_1_0 if VERSION == "1.0" else NOTES if VERSION in ("1.1", "1.2", "1.3", "1.4") else NOTES_1_5}
    </notes>
    <standardLicenseHeader>
{header}
    </standardLicenseHeader>
    <text>
      <titleText>
        <p>{escape(title)}</p>
      </titleText>
      <p>{escape(version_line)}</p>
{paragraphs}
    </text>
  </license>
</SPDXLicenseCollection>
"""


def frozen_output_problems(xml: str) -> list[str]:
    r"""生成内容が、既に固定した XML の SHA-256 を変えないことを確認する。

    >>> import tempfile
    >>> from unittest.mock import patch
    >>> with tempfile.TemporaryDirectory() as d:
    ...     root = Path(d)
    ...     out = root / 'LICENSES/ACD-1.4.spdx.xml'
    ...     out.parent.mkdir()
    ...     _ = out.write_text('fixed\n', encoding='utf-8')
    ...     record = out.parent / 'FROZEN.md'
    ...     pin = hashlib.sha256(b'fixed\n').hexdigest() + '  LICENSES/ACD-1.4.spdx.xml\n'
    ...     def check(data, xml='fixed\n'):
    ...         _ = record.write_text(data, encoding='utf-8')
    ...         with patch.dict(frozen_output_problems.__globals__, ROOT=root, OUT=out):
    ...             return bool(frozen_output_problems(xml))
    ...     table = '<!-- FREEZE-DATA: test -->\n```\n' + pin + '```\n'
    ...     print(check(table), check(table, 'changed\n'))
    ...     print(check(table + table), check(table.replace(pin, pin + pin)))
    ...     print(check(table.replace(pin, 'invalid  LICENSES/ACD-1.4.spdx.xml\n')))
    ...     print(check(table.replace('.spdx.xml', '.txt')))
    ...     print(check(table.replace('1.4', '1.3')))
    False True
    True True
    True
    True
    False
    """
    record = ROOT / "LICENSES" / "FROZEN.md"
    if not record.exists():
        return []
    frozen = record.read_text(encoding="utf-8")
    tables = re.findall(r"^<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)^```$", frozen, re.M | re.S)
    if len(tables) != 1 or len(re.findall(r"<!--\s*FREEZE-DATA:", frozen)) != 1:
        return ["FREEZE-DATA の表が一意に読めない"]
    rel = OUT.relative_to(ROOT).as_posix()
    rows = [line for line in tables[0].splitlines() if line.split() and line.split()[-1] == rel]
    pins = re.findall(rf"^([0-9a-f]{{64}})  {re.escape(rel)}$", tables[0], re.M)
    if len(rows) != len(pins) or len(pins) > 1:
        return [f"{rel} の固定 SHA-256 が一意でない"]
    source_rel = rel.removesuffix(".spdx.xml") + ".txt"
    source_fixed = any(line.split() and line.split()[-1] == source_rel for line in tables[0].splitlines())
    if source_fixed and OUT.exists() and not pins:
        return [f"凍結本文に対応する {rel} の固定 SHA-256 が無い"]
    if pins and hashlib.sha256(xml.encode("utf-8")).hexdigest() != pins[0]:
        return [f"{rel} は凍結済みで、生成内容が固定 SHA-256 と違う。生成器と比較する版を確認し、凍結物を上書きしない"]
    return []


def main() -> int:
    global VERSION, SRC, OUT
    argv = sys.argv[1:]
    # 自己検査の入口は引数の解析より前に置く (#5857 の厳しい解析が未知の引数として拒まないように・2026-12-03)
    if argv == ["--identity-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"identity self-test: {result.attempted - result.failed} passed / {result.failed} failed")
        return int(bool(result.failed))
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", type=version_number, default="1.0", help="生成又は照合する版")
    parser.add_argument("--check", action="store_true", help="書き換えず同期を照合する")
    try:
        options = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    VERSION = options.version
    SRC = ROOT / "LICENSES" / f"ACD-{VERSION}.txt"
    OUT = ROOT / "LICENSES" / f"ACD-{VERSION}.spdx.xml"
    try:
        xml = build()
    except ValueError as error:
        print(f"ERROR: {SRC.relative_to(ROOT)}: {error}", file=sys.stderr)
        return 2
    bad = frozen_output_problems(xml)
    if bad:
        print("STOP: " + "; ".join(bad))
        return 1
    changed = not OUT.exists() or OUT.read_bytes() != xml.encode("utf-8")
    if options.check:
        if changed:
            print(f"ERROR: {OUT.relative_to(ROOT)} が本文と同期していない — "
                  f"`python3 .github/scripts/generate_spdx_license_xml.py --version {VERSION}`")
            return 1
        print("OK: SPDX XML は本文と同期している")
        return 0
    if changed:
        OUT.write_text(xml, encoding="utf-8")
    print(f"{'regenerated' if changed else 'unchanged'}: {OUT.relative_to(ROOT)} "
          f"({len(xml.splitlines())} 行)")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'generate_spdx_license_xml.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())

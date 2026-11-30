#!/usr/bin/env python3
"""measure_law_coverage.py — 作業中の草案の条ごとに、その読みが頼る法令の写し (rounds/ の *-snapshot.txt) を結ぶ対応表 (2026-11-20・5 人の分担の 9b の (2))。

**なぜ在るか**: 法令の一次資料を 5 人で分担して読む (オーナーの依頼・2026-11-20)。読んだ写しが草案のどの条に当たったか、§18 の
「頼っている法の命題」の行がどの写しを引き、どれがまだ「未取得」と書いているかを、条ごとに数で言えないと、分担の残りが見えない。

**数え方**:
  - §18 (THIRD の「## 18.」の節) の行 —— 表の行 (`| §x.y …`) と箇条の行 (`- §x.y | 命題: …`)。行の頭の §x.y を条とする。
    行が引く写し (`…-snapshot.txt` の名) と、行に残る「未取得」の句を数える。
  - 写しの側 —— rounds/ の `*-snapshot.txt`。新しい形 (add_law_snapshot.py) はヘッダの `Applied to: … Sections 2.2, 4.1` を、
    古い形は §18 の行と jurisdictions*.md がその写しの名を引く所の条を、写しが当たる条とする。
  - 「未取得」が残るのに、行が名指す法令の写しが rounds/ に在るもの (取った後で行を直していない) は、drift として出す。
出力: 条ごとの表 (--table)、要約 (既定)。

使い方:
    python3 .github/scripts/measure_law_coverage.py          # 要約
    python3 .github/scripts/measure_law_coverage.py --table  # 条ごとの対応表 (Markdown)
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
UNMAPPED: set[str] = set()
SNAP = re.compile(r"(\d{4}-\d{2}-\d{2}-[a-z0-9-]+-snapshot\.txt)")
# 法令・判例の出所 (OSI の頁や FAQ の写しは法源でないので、当たっていない写しの数に入れない)
LAW_HOST = re.compile(r"https?://[^/\s]*(?:gesetze-im-internet|legislation\.gov\.uk|e-gov\.go\.jp|legifrance|law\.cornell|uscode\.house|"
                      r"govinfo|eur-lex|wipo\.int|caselaw\.|courtlistener|lexaris|gesetze\.co/urteile|laws-lois\.justice|copyright\.or\.kr|chinadaily\.com\.cn/npc)")


def ckey(c: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", c))


def file_version(path: Path) -> str:
    return re.match(r"ACD-(\d+\.\d+)", path.name).group(1)


def draft_path() -> Path:
    return next(p for p in sorted(L.glob("ACD-1.*-DRAFT.txt")) if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0])


def draft_clauses() -> list[str]:
    d = draft_path()
    body = d.read_text(encoding="utf-8").split("-" * 80, 1)[-1]
    return sorted(set(re.findall(r"^  (\d+\.\d+) ", body, re.M)), key=ckey)


def s18_source() -> Path:
    return max(L.glob("ACD-1.*-THIRD-CLARITY-TRIAL.md"), key=lambda p: ckey(file_version(p)))


def s18_rows() -> list[tuple[str, str]]:
    th = s18_source().read_text(encoding="utf-8")
    m = re.search(r"^## (?:§)?18[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", th, re.M | re.S)
    out = []
    for line in (m.group(0) if m else "").split("\n"):
        h = re.match(r"^(?:\| |- )§(\d+\.\d+)", line)
        if h:
            out.append((h.group(1), line))
    return out


def applied_to(text: str) -> tuple[str | None, set[str]]:
    """最初の版と条の宣言を読む。不正な宣言を、宣言の不在として落とさない。

    >>> applied_to('Applied to: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)') == ('1.4', {'12.1', '12.2'})
    True
    >>> applied_to('Applied to: ACD-1.5 draft Section 1.5')
    ('1.5', {'1.5'})
    >>> applied_to('Source: https://example.org/')
    (None, set())
    >>> applied_to('Applied to: ACD-1.4 Section 1.50x')
    Traceback (most recent call last):
    ...
    ValueError: Applied to の版と条を読み取れない
    >>> applied_to('Applied to: ACD-1.4 Sections ')
    Traceback (most recent call last):
    ...
    ValueError: Applied to の版と条を読み取れない
    >>> applied_to('Applied to: ACD-1.4 Sections 1.5, nonsense')
    Traceback (most recent call last):
    ...
    ValueError: Applied to の版と条を読み取れない
    """
    line = re.search(r"^Applied to:.*$", text, re.M)
    if not line:
        return None, set()
    m = re.fullmatch(r"Applied to: ACD-(\d+\.\d+)(?: draft)? Sections? "
                     r"(\d+\.\d+(?:,\s*\d+\.\d+)*)(?:\s*\([^\n]*\))?\s*", line.group(0))
    if not m:
        raise ValueError("Applied to の版と条を読み取れない")
    return m.group(1), set(re.findall(r"\d+\.\d+", m.group(2)))


def clause_map(version: str, target: str) -> dict[str, set[str]]:
    """明示した対応表の正引きか逆引き。版が違って表が無いときは、同じ番号に推測しない。"""
    direct = L / f"CLAUSE-MAP-{version}-{target}.tsv"
    reverse = L / f"CLAUSE-MAP-{target}-{version}.tsv"
    path = direct if direct.exists() else reverse
    if not path.exists():
        return {}
    out: dict[str, set[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = line.split("\t")
        if len(cells) < 2 or not re.match(r"\d+\.\d+", cells[0]):
            continue
        left = {re.match(r"(\d+\.\d+)", cells[0]).group(1)}
        right = set(re.findall(r"\d+\.\d+", cells[1]))
        old, new = (left, right) if path == direct else (right, left)
        for c in old:
            out.setdefault(c, set()).update(new)
    return out


def target_numbers(version: str | None, numbers: set[str], target: str | None = None, source: str = "") -> set[str]:
    """指定した版 (既定は提出対象) へ写す。版・対応が不明なものは集計せず名指す。"""
    from _lib_dossier import submission_target_version
    target = target or submission_target_version(L)
    if version == target:
        return numbers
    alias = clause_map(version, target) if version else {}
    for c in numbers:
        if c not in alias:
            UNMAPPED.add(f"{source or '参照'}: {('ACD-' + version) if version else '版を特定できない'} §{c} → ACD-{target}")
    return {n for c in numbers for n in alias.get(c, set())}


def jurisdiction_version(para: str) -> str | None:
    """jurisdictions は初版と後日の別版の追記が混在する。段の版が一つと読めるときだけ使う。"""
    # §1.4 は条番号。版の名は ACD-N.M または「1.4 への当たり方」等の明示した形から取る。
    text = re.sub(r"§\s*\d+(?:\.\d+)?", " ", para)
    versions = set(re.findall(r"ACD-(\d+\.\d+)", text))
    versions.update(re.findall(r"(?<![\d.])(\d+\.\d+)\s*(?=草案|への当たり方|の本文|の番号|では|は|で)", text))
    return next(iter(versions)) if len(versions) == 1 else None


def citations(target: str) -> dict[str, set[str]]:
    """読みの記録が引く写し → 指定した版の条。各台帳の版を保ってから照合する。"""
    cited: dict[str, set[str]] = {}
    trial = s18_source()
    for c, line in s18_rows():
        for s in SNAP.findall(line):
            cited.setdefault(s, set()).update(target_numbers(file_version(trial), {c}, target, trial.name))
    for f in sorted(L.glob("ACD-1.*.jurisdictions*.md")):
        for para in f.read_text(encoding="utf-8").split("\n\n"):
            for s in SNAP.findall(para):
                numbers = set(re.findall(r"§(\d+\.\d+)", para))
                cited.setdefault(s, set()).update(target_numbers(jurisdiction_version(para), numbers, target, f"{f.name} ({s})"))
    for f in sorted(L.glob("ACD-1.*-UNIQUE-READING.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            h = re.match(r"^- (§[^|]+?) \|", line)
            if h:
                # 頭の「（1.0 では §…）」はこの台帳の条ではない。
                header = re.sub(r"（[^）]*）|\([^)]*\)", "", h.group(1))
                numbers = set(re.findall(r"\d+\.\d+", header))
                for s in SNAP.findall(line):
                    cited.setdefault(s, set()).update(target_numbers(file_version(f), numbers, target, f.name))
    return cited


def snapshots(target: str | None = None) -> dict[str, set[str]]:
    """写しの名 → 指定した版 (既定は草案) へ対応する条。生の別版の番号を合算しない。"""
    target = target or file_version(draft_path())
    snaps = {p.name: set() for p in sorted((L / "rounds").glob("*-snapshot.txt"))}
    for name in snaps:
        head = (L / "rounds" / name).read_text(encoding="utf-8")[:2000]
        version, numbers = applied_to(head)
        snaps[name] |= target_numbers(version, numbers, target, name)
    for s, numbers in citations(target).items():
        if s in snaps:
            snaps[s] |= numbers
    return snaps


def unapplied() -> list[tuple[str, str]]:
    """写しのヘッダの Applied to が挙げる条のうち、§18 のその条の行も、jurisdictions*.md の段 (写しの名とその §x.y を持つ段) も、§19 の行も
    対応する版への引用を確認できない組 (写し, 条)。未適用だけでなく、読みの版・対応が未確認のものも含む。"""
    from _lib_dossier import submission_target_version
    cited = citations(submission_target_version(L))
    out = []
    for p in sorted((L / "rounds").glob("*-snapshot.txt")):
        version, numbers = applied_to(p.read_text(encoding="utf-8")[:2000])
        # 当てる条の取り下げ (2026-11-20): 写しの本文とヘッダは直さない (Check 473d・rounds/README) ので、ヘッダの宣言が広すぎたと
        #   後から分かった条は、mirror doc の「**当てる条の取り下げ**: §x.y, …（理由）」の行で外す。黙って外さず、理由を残させる
        mir = ROOT / "docs" / "files" / "LICENSES" / "rounds" / f"{p.name}.md"
        rm = re.search(r"^\*\*当てる条の取り下げ\*\*[:：](.*)$", mir.read_text(encoding="utf-8"), re.M) if mir.exists() else None
        withdrawn = set(re.findall(r"§(\d+\.\d+)", rm.group(1))) if rm else set()
        # ヘッダが提出対象と別の版の条番号を名乗る写し (「Applied to: ACD-1.5 draft Sections 2.5, 2.6」) は、読みの台帳 (§18・jurisdictions・
        #   §19) が提出対象の番号で書かれているので、CLAUSE-MAP で提出対象の番号へ読み替えてから照らす (2026-11-29・d7): 1.5 草案は番号を
        #   総替えしたので、11-28 以降に置いた写しは、当てた段落が在るのに「当てていない」と出ていた (12 組・7e の報告)
        alias = _alias_to_target(version) if version else {}
        for c in sorted(numbers, key=ckey):
            hit = cited.get(p.name, set()) & target_numbers(version, {c}, source=p.name)
            if not hit and c not in withdrawn:
                out.append((p.name, c if c not in alias else f"{c}（ACD-{version} の番号・提出対象では §{' / §'.join(sorted(alias[c], key=ckey))}）"))
    return out


def _alias_to_target(v: str) -> dict[str, set[str]]:
    """版 v の条番号 → 提出対象の版の条番号の集合。同じ版か表が無ければ空。"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_dossier import submission_target_version
    tv = submission_target_version(L)
    return {} if v == tv else clause_map(v, tv)


def print_mapping_gaps(full: bool = False) -> None:
    print(f"# 対応未確認（版を特定できないか対応表が無い・集計に含めない） {len(UNMAPPED)} 件:")
    gaps = sorted(UNMAPPED)
    for gap in gaps if full else gaps[:12]:
        print(f"#   {gap}")
    if not full and len(gaps) > 12:
        print(f"#   … 残り {len(gaps) - 12} 件は --table にすべて表示する")


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        result = doctest.testmod()
        if result.failed:
            return 1
        print(f"self-test: {result.attempted} passed")
        return 0
    UNMAPPED.clear()
    version = file_version(draft_path())
    clauses = draft_clauses()
    rows = s18_rows()
    trial_version = file_version(s18_source())
    snaps = snapshots(version)
    by_clause = defaultdict(lambda: {"rows": 0, "unfetched": [], "snaps": set()})
    for source_c, line in rows:
        for c in target_numbers(trial_version, {source_c}, version, s18_source().name):
            b = by_clause[c]
            b["rows"] += 1
            for mu in re.finditer(r"[^（(、。；|]{0,40}未取得", line):
                # 「取得経路が閉じている（403 など）」と書いた句は経路待ちとして印を付ける (2026-11-20)
                mark = "［経路待ち］" if re.search(r"取得経路|403|404", line[mu.end():mu.end() + 60]) else ""
                b["unfetched"].append(mu.group(0).strip(" ・（(") + mark)
            b["snaps"] |= {s for s in SNAP.findall(line) if s in snaps}
    for s, cs in snaps.items():
        for c in cs:
            by_clause[c]["snaps"].add(s)
    law = {s for s in snaps if LAW_HOST.search((L / "rounds" / s).read_text(encoding="utf-8")[:1500])}
    orphan = [s for s, cs in snaps.items() if not cs and s in law]
    unf = [(c, u) for c in sorted(by_clause, key=ckey) for u in by_clause[c]["unfetched"]]
    with_snap = [c for c in clauses if by_clause[c]["snaps"]]
    with_row = [c for c in clauses if by_clause[c]["rows"]]
    un = unapplied()
    if "--table" in argv:
        print(f"# ACD-{version} 草案の番号へ対応表で写した参照（法的な支持の判定ではない）")
        print("| 条 | §18 の行 | 当たる写し | 未取得と書かれた法源 |\n| :-- | --: | :-- | :-- |")
        for c in clauses:
            b = by_clause[c]
            print(f"| §{c} | {b['rows']} | {'<br>'.join(sorted(b['snaps'])) or '—'} | {'；'.join(b['unfetched']) or '—'} |")
        print_mapping_gaps(full=True)
        return 0
    print(f"# 法源の対応（ACD-{version} 草案 {len(clauses)} 条・対応表で写した参照）: §18 の行を持つ条 {len(with_row)}・写しが当たる条 {len(with_snap)}（rounds/ の写し {len(snaps)} 本・うち法令と判例 {len(law)} 本）")
    waiting = sum(1 for _, u in unf if u.endswith("［経路待ち］"))
    print(f"# ACD-{trial_version} の §18 の行 {len(rows)} のうち写しを引く行 {sum(1 for _, l in rows if SNAP.search(l))}・草案の条へ対応する「未取得」の句 {len(unf)}"
          f"（うち取得経路が閉じている {waiting}）: "
          + "；".join(f"§{c} {u}" for c, u in unf))
    print(f"# 写しのヘッダが挙げる条のうち、§18・jurisdictions・§19 で対応する版への引用を確認できない組 {len(un)}（読みの版・対応が未確認のものを含む）: "
          + "；".join(f"§{c} ← {s[11:50]}" for s, c in un))
    print(f"# 草案のどの条にも対応を確認できない法令・判例の写し {len(orphan)}: " + ", ".join(orphan))
    print_mapping_gaps()
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_law_coverage.py (docstring なし)')
        _sys_help.exit(0)
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError) as exc:
        print(f"STOP: 法源の対応を測定できない: {exc}")
        sys.exit(2)

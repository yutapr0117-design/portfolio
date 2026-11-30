#!/usr/bin/env python3
"""measure_law_coverage.py — 1.4 草案の条ごとに、その読みが頼る法令の写し (rounds/ の *-snapshot.txt) を結ぶ対応表 (2026-11-20・5 人の分担の 9b の (2))。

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
SNAP = re.compile(r"(\d{4}-\d{2}-\d{2}-[a-z0-9-]+-snapshot\.txt)")
# 法令・判例の出所 (OSI の頁や FAQ の写しは法源でないので、当たっていない写しの数に入れない)
LAW_HOST = re.compile(r"https?://[^/\s]*(?:gesetze-im-internet|legislation\.gov\.uk|e-gov\.go\.jp|legifrance|law\.cornell|uscode\.house|"
                      r"govinfo|eur-lex|wipo\.int|caselaw\.|courtlistener|lexaris|gesetze\.co/urteile|laws-lois\.justice|copyright\.or\.kr|chinadaily\.com\.cn/npc)")


def ckey(c: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", c))


def draft_clauses() -> list[str]:
    d = next(p for p in sorted(L.glob("ACD-1.*-DRAFT.txt")) if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0])
    body = d.read_text(encoding="utf-8").split("-" * 80, 1)[-1]
    return sorted(set(re.findall(r"^  (\d+\.\d+) ", body, re.M)), key=ckey)


def s18_rows() -> list[tuple[str, str]]:
    th = sorted(L.glob("ACD-1.*-THIRD-CLARITY-TRIAL.md"))[-1].read_text(encoding="utf-8")
    m = re.search(r"^## (?:§)?18[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", th, re.M | re.S)
    out = []
    for line in (m.group(0) if m else "").split("\n"):
        h = re.match(r"^(?:\| |- )§(\d+\.\d+)", line)
        if h:
            out.append((h.group(1), line))
    return out


def withdrawn_clauses(snapshot: Path) -> set[str]:
    """取り下げ行の先頭の列挙だけを読む。理由中の「§5.2 だけに当たる」等を取り下げに含めない。"""
    mirror = ROOT / "docs" / "files" / "LICENSES" / "rounds" / f"{snapshot.name}.md"
    if not mirror.is_file():
        return set()
    out = set()
    for line in re.findall(r"^\*\*当てる条の取り下げ\*\*[:：](.*)$", mirror.read_text(encoding="utf-8"), re.M):
        listed = re.match(r"\s*(§\d+\.\d+(?:\s*[,、・]\s*§\d+\.\d+)*)", line)
        if listed:
            out.update(re.findall(r"§(\d+\.\d+)", listed.group(1)))
    return out


def withdrawn_target_clauses(snapshot: Path) -> set[str]:
    """ヘッダの版で宣言した取り下げを、引用側の提出対象の条へ変換する。別版の同じ番号を代用しない。"""
    from _lib_dossier import submission_target_version
    target = submission_target_version(L)
    version = re.search(r"^Applied to: ACD-(\d+\.\d+)", snapshot.read_text(encoding="utf-8")[:2000], re.M)
    source = version.group(1) if version else target
    withdrawn = withdrawn_clauses(snapshot)
    if source == target:
        return withdrawn
    aliases = _alias_to_target(source)
    return {other for clause in withdrawn for other in aliases.get(clause, set())}


def snapshots() -> dict[str, set[str]]:
    """写しの名 → 当たる条の集合 (ヘッダの Applied to か、§18・jurisdictions の引用から)。"""
    snaps = {p.name: set() for p in sorted((L / "rounds").glob("*-snapshot.txt"))}
    for name in snaps:
        head = (L / "rounds" / name).read_text(encoding="utf-8")[:2000]
        a = re.search(r"^Applied to: .*?Sections? ([\d., ]+)$", head, re.M)
        if a:
            snaps[name] |= set(re.findall(r"\d+\.\d+", a.group(1))) - withdrawn_clauses(L / "rounds" / name)
    for c, line in s18_rows():
        for s in SNAP.findall(line):
            if s in snaps:
                snaps[s].add(c)
    for f in sorted(L.glob("ACD-1.*.jurisdictions*.md")):
        for para in f.read_text(encoding="utf-8").split("\n\n"):
            for s in SNAP.findall(para):
                if s in snaps:
                    snaps[s] |= {x for x in re.findall(r"§(\d+\.\d+)", para)}
    # 古い引用が残っていても、理由を記録して取り下げた組を対応済みとして復活させない。
    for name, clauses in snaps.items():
        clauses.difference_update(withdrawn_target_clauses(L / "rounds" / name))
    return snaps


def unapplied() -> list[tuple[str, str]]:
    """写しのヘッダの Applied to が挙げる条のうち、§18 のその条の行も、jurisdictions*.md の段 (写しの名とその §x.y を持つ段) も、§19 の行も
    その写しを引いていない組 (写し, 条) (2026-11-20)。「取ったが、その条の読みにまだ当てていない」を数える。"""
    cited = {}
    for c, line in s18_rows():
        for s in SNAP.findall(line):
            cited.setdefault(s, set()).add(c)
    for f in sorted(L.glob("ACD-1.*.jurisdictions*.md")):
        for para in f.read_text(encoding="utf-8").split("\n\n"):
            for s in SNAP.findall(para):
                cited.setdefault(s, set()).update(re.findall(r"§(\d+\.\d+)", para))
    # §19 (一意に定める記録) の行が写しを引いて読みを書いた条も、当てたと数える (2f の §1.5 と DSM 指令 15 条の行など)
    for f in sorted(L.glob("ACD-1.*-UNIQUE-READING.md"))[-1:]:
        for line in f.read_text(encoding="utf-8").splitlines():
            h = re.match(r"^- (§[^|]+?) \|", line)
            if h:
                for s in SNAP.findall(line):
                    cited.setdefault(s, set()).update(re.findall(r"(\d+\.\d+)", h.group(1)))
    out = []
    for p in sorted((L / "rounds").glob("*-snapshot.txt")):
        a = re.search(r"^Applied to: .*?Sections? ([\d., ]+)$", p.read_text(encoding="utf-8")[:2000], re.M)
        # 当てる条の取り下げ (2026-11-20): 写しの本文とヘッダは直さない (Check 473d・rounds/README) ので、ヘッダの宣言が広すぎたと
        #   後から分かった条は、mirror doc の「**当てる条の取り下げ**: §x.y, …（理由）」の行で外す。黙って外さず、理由を残させる
        withdrawn = withdrawn_clauses(p)
        # ヘッダが提出対象と別の版の条番号を名乗る写し (「Applied to: ACD-1.5 draft Sections 2.5, 2.6」) は、読みの台帳 (§18・jurisdictions・
        #   §19) が提出対象の番号で書かれているので、CLAUSE-MAP で提出対象の番号へ読み替えてから照らす (2026-11-29・d7): 1.5 草案は番号を
        #   総替えしたので、11-28 以降に置いた写しは、当てた段落が在るのに「当てていない」と出ていた (12 組・7e の報告)
        ver = re.search(r"^Applied to: (ACD-\d+\.\d+)", p.read_text(encoding="utf-8")[:2000], re.M)
        alias = _alias_to_target(ver.group(1)[4:]) if ver else {}
        for c in sorted(set(re.findall(r"\d+\.\d+", a.group(1))) if a else (), key=ckey):
            hit = cited.get(p.name, set()) & ({c} | alias.get(c, set()))
            if not hit and c not in withdrawn:
                out.append((p.name, c if c not in alias else f"{c}（{ver.group(1)} の番号・提出対象では §{' / §'.join(sorted(alias[c], key=ckey))}）"))
    return out


def _alias_to_target(v: str) -> dict[str, set[str]]:
    """版 v の条番号 → 提出対象の版の条番号の集合 (CLAUSE-MAP-<提出対象>-<v>.tsv の逆引き)。同じ版か表が無ければ空。"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_dossier import submission_target_version
    tv = submission_target_version(L)
    p = L / f"CLAUSE-MAP-{tv}-{v}.tsv"
    if v == tv or not p.exists():
        return {}
    inv: dict[str, set[str]] = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        m = re.match(r"(\d+\.\d+)", c[0])
        if m and len(c) >= 2:
            for b in re.findall(r"\d+\.\d+", c[1]):
                inv.setdefault(b, set()).add(m.group(1))
    return inv


def law_withdrawal_selftest_errors() -> list[str]:
    """取り下げ済みの組を coverage に数えず、理由中の有効な条は未適用の検査に残す。"""
    import tempfile
    from unittest.mock import patch
    bad = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        rounds = lic / "rounds"
        rounds.mkdir(parents=True)
        mirrors = root / "docs/files/LICENSES/rounds"
        mirrors.mkdir(parents=True)
        (lic / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n", encoding="utf-8")
        snapshot = rounds / "2026-11-19-test-snapshot.txt"
        snapshot.write_text("Applied to: ACD-1.4 Sections 2.2, 4.1, 5.2, 8.2\n", encoding="utf-8")
        mirror = mirrors / f"{snapshot.name}.md"
        mirror.write_text("**当てる条の取り下げ**: §2.2, §4.1, §8.2（この写しが当たるのは §5.2 だけ）\n", encoding="utf-8")
        rows = lic / "ACD-1.4-THIRD-CLARITY-TRIAL.md"
        rows.write_text("## 18. law\n" + "".join(f"- §{c} | {snapshot.name}\n" for c in ("2.2", "5.2", "8.2")), encoding="utf-8")
        with patch.multiple(sys.modules[__name__], ROOT=root, L=lic):
            if withdrawn_clauses(snapshot) != {"2.2", "4.1", "8.2"}:
                bad.append("withdrawal list included a clause from the reason")
            if snapshots()[snapshot.name] != {"5.2"} or unapplied():
                bad.append("withdrawn evidence was counted, or valid cited evidence was lost")
            rows.write_text("## 18. law\n", encoding="utf-8")
            if unapplied() != [(snapshot.name, "5.2")]:
                bad.append("valid clause in the reason was excluded from unapplied checks")
            mirror.unlink()
            if snapshots()[snapshot.name] != {"2.2", "4.1", "5.2", "8.2"}:
                bad.append("evidence without a withdrawal was removed")
            snapshot.write_text("Applied to: ACD-1.5 draft Sections 2.3\n", encoding="utf-8")
            mirror.write_text("**当てる条の取り下げ**: §2.3（別の根拠を用いる）\n", encoding="utf-8")
            (lic / "CLAUSE-MAP-1.4-1.5.tsv").write_text("8.4\t2.3\tpatent\n", encoding="utf-8")
            rows.write_text(f"## 18. law\n- §2.3 | {snapshot.name}\n- §8.4 | {snapshot.name}\n", encoding="utf-8")
            if withdrawn_target_clauses(snapshot) != {"8.4"} or snapshots()[snapshot.name] != {"2.3"}:
                bad.append("withdrawal was applied to an unrelated same-number clause of another version")
    return bad


def main(argv: list[str]) -> int:
    clauses = draft_clauses()
    rows = s18_rows()
    snaps = snapshots()
    by_clause = defaultdict(lambda: {"rows": 0, "unfetched": [], "snaps": set()})
    for c, line in rows:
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
    if "--table" in argv:
        print("| 条 | §18 の行 | 当たる写し | 未取得と書かれた法源 |\n| :-- | --: | :-- | :-- |")
        for c in clauses:
            b = by_clause[c]
            print(f"| §{c} | {b['rows']} | {'<br>'.join(sorted(b['snaps'])) or '—'} | {'；'.join(b['unfetched']) or '—'} |")
        return 0
    print(f"# 法源の対応（草案 {len(clauses)} 条）: §18 の行を持つ条 {len(with_row)}・写しが当たる条 {len(with_snap)}（rounds/ の写し {len(snaps)} 本・うち法令と判例 {len(law)} 本）")
    waiting = sum(1 for _, u in unf if u.endswith("［経路待ち］"))
    print(f"# §18 の行 {len(rows)} のうち写しを引く行 {sum(1 for _, l in rows if SNAP.search(l))}・「未取得」の句 {len(unf)}"
          f"（うち取得経路が閉じている {waiting}）: "
          + "；".join(f"§{c} {u}" for c, u in unf))
    un = unapplied()
    print(f"# 写しのヘッダが挙げる条のうち、§18 の行にも jurisdictions の段にも §19 の行にも引かれていない組 {len(un)}（取ったが、その条の読みに"
          f"まだ当てていない）: " + "；".join(f"§{c} ← {s[11:50]}" for s, c in un))
    print(f"# 草案のどの条にも当たっていない法令・判例の写し {len(orphan)}（§18・jurisdictions が名を引かず、ヘッダに Applied to も無い）: " + ", ".join(orphan))
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_law_coverage.py (docstring なし)')
        _sys_help.exit(0)
    sys.exit(main(sys.argv[1:]))

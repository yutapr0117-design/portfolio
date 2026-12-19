#!/usr/bin/env python3
"""measure_law_coverage.py — 提出対象の条ごとに、その読みが頼る法令の写し (rounds/ の *-snapshot.txt) を結ぶ対応表 (2026-11-20・5 人の分担の 9b の (2))。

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

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import submission_target_version  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
SNAP = re.compile(r"(?<![A-Za-z0-9._-])(\d{4}-\d{2}-\d{2}-[A-Za-z0-9][A-Za-z0-9._-]*-snapshot\.txt)(?![A-Za-z0-9._-])")
# 法令・判例の出所 (OSI の頁や FAQ の写しは法源でないので、当たっていない写しの数に入れない)
LAW_HOST = re.compile(r"https?://[^/\s]*(?:gesetze-im-internet|legislation\.gov\.uk|e-gov\.go\.jp|legifrance|law\.cornell|uscode\.house|"
                      r"govinfo|eur-lex|wipo\.int|caselaw\.|courtlistener|lexaris|gesetze\.co/urteile|laws-lois\.justice|copyright\.or\.kr|chinadaily\.com\.cn/npc)"
                      r"|https?://(?:[a-z0-9-]+\.)*(?:legislation\.gov\.au|courts\.go\.jp|uscourts\.gov)(?=[:/?#\s]|$)")


def snapshot_names(text: str) -> list[str]:
    """保存器が許すファイル名を完全な token として読む。別ファイルの接頭部分を引用に数えない。

    >>> snapshot_names('`2026-11-30-us-17-203-snapshot.txt`')
    ['2026-11-30-us-17-203-snapshot.txt']
    >>> snapshot_names('`2026-11-30-US_17.203-snapshot.txt`')
    ['2026-11-30-US_17.203-snapshot.txt']
    >>> snapshot_names('(rounds/2026-11-30-US_17.203-snapshot.txt#L1)')
    ['2026-11-30-US_17.203-snapshot.txt']
    >>> snapshot_names('2026-11-30-test-snapshot.txt.invalid')
    []
    >>> snapshot_names('2026-11-30-test-snapshot.txt.md')
    []
    >>> snapshot_names('backup-2026-11-30-test-snapshot.txt')
    []
    >>> snapshot_names('12026-11-30-test-snapshot.txt')
    []
    >>> snapshot_names('2026-11-30-test-snapshot.txt-older')
    []
    >>> snapshot_names('2026-11-30-test-snapshot.txtを読む')
    ['2026-11-30-test-snapshot.txt']
    >>> snapshot_names('2026-11-30-A-snapshot.txt, 2026-11-30-b-snapshot.txt')
    ['2026-11-30-A-snapshot.txt', '2026-11-30-b-snapshot.txt']
    """
    return SNAP.findall(text)


def is_law_snapshot(text: str) -> bool:
    r"""法令・判例という保存時の分類。公式性や、その資料がACDの命題を支えるかは判定しない。

    >>> is_law_snapshot('Source: https://www.courts.go.jp/fixture\nLaw: Synthetic judgment\n\n----- begin fetched passages -----\nText')
    True
    >>> is_law_snapshot('Source: https://www.copyright.gov/fixture\nLaw: Synthetic statute\n')
    True
    >>> is_law_snapshot('Source: https://uscode.house.gov/fixture\nRetrieved: legacy record\n')
    True
    >>> is_law_snapshot('Source: https://opensource.org/faq\n\n----- begin fetched passages -----\nLaw: quoted body label')
    False
    >>> is_law_snapshot('Source: https://opensource.org/faq\nLaw:   \n')
    False
    >>> is_law_snapshot('Source: https://example.org/reprint\nLaw: Declared legal-source reprint\n')
    True
    >>> is_law_snapshot('Source: https://opensource.org/faq\n')
    False

    旧形式（Law: の行が無い）は出所の URL で分ける（2026-12-03 に 1 つ目の定義から移した例・それまで後の定義が勝ち、この 7 本は回っていなかった）:
    >>> is_law_snapshot("Source: https://www.legislation.gov.au/C1968A00063/")
    True
    >>> is_law_snapshot("Source: https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92503.pdf")
    True
    >>> is_law_snapshot("Source: https://www.ca4.uscourts.gov/Opinions/Published/121802.P.pdf")
    True
    >>> is_law_snapshot("Source: https://www.gesetze-im-internet.de/bgb/__151.html")
    True
    >>> is_law_snapshot("Source: https://opensource.org/blog/")
    False
    >>> is_law_snapshot("Source: https://courts.go.jp.example.org/x")
    False
    >>> is_law_snapshot("Source: https://notuscourts.gov/x")
    False
    """
    marker = "----- begin fetched passages -----"
    header = text.split(marker, 1)[0] if marker in text else text.split("\n\n", 1)[0]
    if re.search(r"^Law:[ \t]*\S[^\n]*$", header, re.M):
        return True
    # Law を持たない旧形式は従来の出所による分類を保つ。
    return bool(LAW_HOST.search(text[:1500]))


def ckey(c: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", c))


def target_clauses() -> list[str]:
    """読みの台帳と同じ提出対象の本文を母集団にする。次版の同じ番号を同じ条と見なさない。"""
    d = L / f"ACD-{submission_target_version(L)}.txt"
    body = d.read_text(encoding="utf-8").split("-" * 80, 1)[-1]
    return sorted(set(re.findall(r"^  (\d+\.\d+) ", body, re.M)), key=ckey)


def s18_rows() -> list[tuple[str, str]]:
    th = (L / f"ACD-{submission_target_version(L)}-THIRD-CLARITY-TRIAL.md").read_text(encoding="utf-8")
    m = re.search(r"^## (?:§)?18[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", th, re.M | re.S)
    out = []
    for line in (m.group(0) if m else "").split("\n"):
        # 行の頭に条を並べた行 (`| §9.1・§9.3・§9.4 |`) は、並べた条ごとに 1 組を返す (2026-12-03・本文と統合の指摘: 最初の §9.1 しか
        #   読まず、§9.3・§9.4 に当てた写しが list_open_items に「当てていない」として残っていた)
        h = re.match(r"^(?:\| |- )§(\d+\.\d+)((?:\s*[・,、]\s*§\d+\.\d+)*)", line)
        if h:
            for clause in [h.group(1), *re.findall(r"§(\d+\.\d+)", h.group(2))]:
                out.append((clause, line))
    return out


def applied_to(head: str, prefer: str | None = None) -> tuple[str, set[str]] | None:
    """先頭の版と条だけを読む。括弧内の別版への対応は宣言した条に混ぜない。

    `;` で版を並べた形 (「Applied to: ACD-1.5 draft Sections 2.5, 2.6; ACD-1.4 Sections 12.1, 12.2」・2026-12-06 の 4557bbf41 で
    2 本の写しが持つ) は、prefer (提出対象の版) の組を、無ければ先頭の組を返す (2026-12-09・機械層): 初版は 1 つの版の形しか読まず
    ValueError で落ち、list_open_items が 3 日黙って落ちていた。括弧の形で別版を書く写しと同じく、読み替えは target_numbers が持つ。

    >>> applied_to('Applied to: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)') == ('1.4', {'12.1', '12.2'})
    True
    >>> applied_to('Applied to: ACD-1.5 draft Section 1.5')
    ('1.5', {'1.5'})
    >>> applied_to('Source: https://example.org/') is None
    True
    >>> applied_to('Applied to: ACD-1.5 draft Sections 2.5, 2.6; ACD-1.4 Sections 12.1, 12.2', '1.4') == ('1.4', {'12.1', '12.2'})
    True
    >>> applied_to('Applied to: ACD-1.5 draft Sections 2.5, 2.6; ACD-1.4 Sections 12.1, 12.2') == ('1.5', {'2.5', '2.6'})
    True
    >>> applied_to('Applied to: ACD-1.4 Section 1.50x')
    Traceback (most recent call last):
    ...
    ValueError: Applied to の版と条を読み取れない
    """
    line = re.search(r"^Applied to:.*$", head, re.M)
    if not line:
        return None
    seg = r"ACD-(\d+\.\d+)(?: draft)? Sections? (\d+\.\d+(?:,\s*\d+\.\d+)*)"
    m = re.fullmatch(rf"Applied to: {seg}((?:;\s*ACD-\d+\.\d+(?: draft)? Sections? \d+\.\d+(?:,\s*\d+\.\d+)*)*)"
                     r"(?:\s*\([^\n]*\))?\s*", line.group(0))
    if not m:
        raise ValueError("Applied to の版と条を読み取れない")
    groups = [(m.group(1), m.group(2))] + re.findall(seg, m.group(3))
    v, cl = next((g for g in groups if g[0] == prefer), groups[0])
    return v, set(re.findall(r"\d+\.\d+", cl))


# 法域の台帳 (ACD-1.*.jurisdictions*.md) の段は、写しを引き始めた 2026-11-16 以降、1.4 の番号で書かれている (file の名は 1.0)。
#   版を前置した番号 (「1.5 草案 §7.2(a)」「ACD-1.0 では §2.3」) はこの台帳の番号ではないので、同じ数字として数えない
#   (§19 の括弧の別版番号と同じ扱い・0383f85f0)。段ごとに版を推すと、版を書かない段 (多数) と事件番号 (05-15.472 は) で外れる。
JURISDICTIONS_NUMBERING = "1.4"
VERSIONED_REF = re.compile(r"(?:(?<![\d.§])(?:ACD-)?(1\.\d{1,2})\s*(?:draft\s*|草案\s*)?(?:の\s*|では\s*)?)?§\s*(\d+\.\d+)")
SKIPPED_OTHER_VERSION: set[str] = set()


def ledger_numbers(text: str, source: str = "") -> set[str]:
    """段の §x.y のうち、別の版を前置していない番号 (台帳の版の番号) を提出対象の番号へ写して返す。

    >>> sorted(ledger_numbers('1.4 §2.8（1.5 草案 §7.2(a)）と §3.1'), key=ckey)
    ['2.8', '3.1']
    >>> sorted(ledger_numbers('（§1.4 の *"to the extent"*・1.5 草案の §6.1）'), key=ckey)
    ['1.4']
    >>> sorted(ledger_numbers('（ACD-1.0 では §2.3・§2.4）§2.5'), key=ckey)
    ['2.5']
    >>> sorted(ledger_numbers('§12.1 §12.2'), key=ckey)
    ['12.1', '12.2']
    >>> sorted(ledger_numbers('破毀院 2006-07-12、05-15.472 は §12.5'), key=ckey)
    ['12.5']
    """
    own, carry, end = set(), None, -1
    for m in VERSIONED_REF.finditer(text):
        v = m.group(1)
        if v is None and carry and re.fullmatch(r"[\s・、,，/〜~]*", text[end:m.start()]):
            v = carry
        carry, end = v, m.end()
        if v is None or v == JURISDICTIONS_NUMBERING:
            own.add(m.group(2))
        else:
            SKIPPED_OTHER_VERSION.add(f"{source}: ACD-{v} §{m.group(2)}")
    return target_numbers(JURISDICTIONS_NUMBERING, own)


def target_numbers(version: str, clauses: set[str]) -> set[str]:
    """異版は対応表に載る番号だけを返す。表の欠落を同番号の対応で埋めない。"""
    if version == submission_target_version(L):
        return clauses
    alias = _alias_to_target(version)
    return {target for clause in clauses for target in alias.get(clause, set())}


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
        a = applied_to(head, submission_target_version(L))
        if a:
            snaps[name] |= target_numbers(*a)
    for c, line in s18_rows():
        for s in snapshot_names(line):
            if s in snaps:
                snaps[s].add(c)
    for f in sorted(L.glob("ACD-1.*.jurisdictions*.md")):
        for para in f.read_text(encoding="utf-8").split("\n\n"):
            for s in snapshot_names(para):
                if s in snaps:
                    snaps[s] |= ledger_numbers(para, f.name)
    # 古い引用が残っていても、理由を記録して取り下げた組を対応済みとして復活させない。
    for name, clauses in snaps.items():
        clauses.difference_update(withdrawn_target_clauses(L / "rounds" / name))
    return snaps


def ledger_cited() -> dict[str, set[tuple[str, str]]]:
    """束 L の台帳 (ACD-<版>-LEGAL-HOLES*.md) の行が名指す写し → {(版, 条)} (版は冊の名・条はその行の「条」の列)。

    2026-12-09 (統合・ドシエ): 12-04 以降の束 L の写しの多くはヘッダに 1.6 の条を名乗り、台帳の法源の欄から引かれている。この数えは
    §18・jurisdictions・§19 だけを見て台帳を見ていなかったので、list_open_items の「当てていない」が条ごとに 183 件ふくらんでいた。
    2026-12-19 (採掘の問い・機械層): 「一次の法源」の欄だけでなく行の全部の欄を読む。写しを隙と案の欄で引いて読む行 (LH-136 の
    BGB 184 条・12-18 の写し) も、その行の条の読みに当てている。"""
    from _lib_legal_holes import rows
    out: dict[str, set[tuple[str, str]]] = {}
    for f in sorted(L.glob("ACD-*-LEGAL-HOLES*.md")):
        # 続きの冊の名は CLOSED-2 のように数を持ちうる (2026-12-13・ドシエの分冊の案: REMAINING・CLOSED-2)
        m = re.fullmatch(r"ACD-(\d+\.\d+)-LEGAL-HOLES(?:-[A-Z0-9]+)*\.md", f.name)
        if not m:
            continue
        for r in rows(f.read_text(encoding="utf-8")):
            if "_bad" in r:
                continue
            nums = set(re.findall(r"\d+\.\d+", r.get("条", "")))
            for s in snapshot_names(" ".join(v for k, v in r.items() if k != "LH")):
                out.setdefault(s, set()).update((m.group(1), c) for c in nums)
    return out


def reading_records() -> list[Path]:
    """写しを読みに当てる記録の冊: 法域の台帳 (jurisdictions)・§19 の一意の読み (UNIQUE-READING)・逐条リファレンス
    (clause-reference・CLAUSE-REFERENCE-DRAFT)。束 L の台帳は ledger_cited が版と条の組で読む。"""
    return sorted(p for p in L.glob("ACD-*.md")
                  if re.search(r"(?i)\.jurisdictions|-UNIQUE-READING\.md$|clause-reference", p.name))


def cited_without_target_clause() -> set[str]:
    """読みの記録の冊が名を引く写しの集合 (提出対象の条の番号が付くかを問わない)。

    2026-12-19 (採掘の問い・機械層): list_open_items の「法令の写しが条に当たっていない」に、引かれているのに数えに入らない写しが 10 本
    在った —— 逐条リファレンスの草案 (ACD-1.6-CLAUSE-REFERENCE-DRAFT.md) だけが引く 5 本と、jurisdictions の段が 1.6 の番号だけで引く 4 本
    (段の「1.6 草案 §x.y」は台帳の番号でないので数えない・ledger_numbers)。ヘッダが 1.6 の条を名乗り、1.4 への対応表
    (CLAUSE-MAP-1.4-1.6) が無いので、提出対象の条に写せない。どこからも引かれない写しと分けて出すために、引かれたことだけを返す。"""
    out: set[str] = set()
    for f in reading_records():
        out.update(snapshot_names(f.read_text(encoding="utf-8")))
    for _, line in s18_rows():
        out.update(snapshot_names(line))
    return out


def fully_withdrawn(snapshot: Path) -> bool:
    """ヘッダが宣言した条 (ヘッダの版の番号) を、mirror の「当てる条の取り下げ」が全部外したか。

    2026-12-19 (採掘の問い): ヘッダの版が提出対象と違い対応表も無い写しは、取り下げを書いても提出対象の条の集合が初めから空なので、
    「条に当たっていない」から外れなかった。採らないと決めた写し (EU 営業秘密指令・PR 8480 を閉じた統合のコメント) は、ヘッダの版の
    番号で取り下げが全部の条を覆えば、決まったものとして一覧に出さない。"""
    a = applied_to(snapshot.read_text(encoding="utf-8")[:2000], submission_target_version(L))
    return bool(a and a[1] and a[1] <= withdrawn_clauses(snapshot))


UNMAPPED = "対応表に条が無い"


def unapplied() -> list[tuple[str, str]]:
    """写しのヘッダの Applied to が挙げる条のうち、§18 のその条の行も、jurisdictions*.md の段 (写しの名とその §x.y を持つ段) も、§19 の行も
    その写しを引いていない組 (写し, 条) (2026-11-20)。「取ったが、その条の読みにまだ当てていない」を数える。"""
    cited = {}
    for c, line in s18_rows():
        for s in snapshot_names(line):
            cited.setdefault(s, set()).add(c)
    for f in sorted(L.glob("ACD-1.*.jurisdictions*.md")):
        for para in f.read_text(encoding="utf-8").split("\n\n"):
            for s in snapshot_names(para):
                cited.setdefault(s, set()).update(ledger_numbers(para, f.name))
    # §19 (一意に定める記録) の行が写しを引いて読みを書いた条も、当てたと数える (2f の §1.5 と DSM 指令 15 条の行など)
    for f in sorted(L.glob("ACD-*-UNIQUE-READING.md")):
        version = re.fullmatch(r"ACD-(\d+\.\d+)-UNIQUE-READING.md", f.name)
        if not version:
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            h = re.match(r"^- (§[^|]+?) \|", line)
            if h:
                # 括弧の「別版では §…」は、この台帳の条番号ではない。
                header = re.sub(r"（[^）]*）|\([^)]*\)", "", h.group(1))
                for s in snapshot_names(line):
                    cited.setdefault(s, set()).update(target_numbers(version.group(1), set(re.findall(r"(\d+\.\d+)", header))))
    ledger = ledger_cited()  # 束 L の台帳は写しのヘッダと同じ版の番号で条を書くので、版と条の組で照らす (読み替えない)
    out = []
    for p in sorted((L / "rounds").glob("*-snapshot.txt")):
        a = applied_to(p.read_text(encoding="utf-8")[:2000], submission_target_version(L))
        if not a:
            continue
        version, clauses = a
        # 当てる条の取り下げ (2026-11-20): 写しの本文とヘッダは直さない (Check 473d・rounds/README) ので、ヘッダの宣言が広すぎたと
        #   後から分かった条は、mirror doc の「**当てる条の取り下げ**: §x.y, …（理由）」の行で外す。黙って外さず、理由を残させる
        withdrawn = withdrawn_clauses(p)
        # ヘッダが提出対象と別の版の条番号を名乗る写し (「Applied to: ACD-1.5 draft Sections 2.5, 2.6」) は、読みの台帳 (§18・jurisdictions・
        #   §19) が提出対象の番号で書かれているので、CLAUSE-MAP で提出対象の番号へ読み替えてから照らす (2026-11-29・d7): 1.5 草案は番号を
        #   総替えしたので、11-28 以降に置いた写しは、当てた段落が在るのに「当てていない」と出ていた (12 組・7e の報告)
        own = ledger.get(p.name, set())
        for c in sorted(clauses, key=ckey):
            targets = target_numbers(version, {c})
            hit = cited.get(p.name, set()) & targets or (version, c) in own
            if not hit and c not in withdrawn:
                label = c
                if version != submission_target_version(L):
                    mapped = '§' + ' / §'.join(sorted(targets, key=ckey)) if targets else UNMAPPED
                    label += f"（ACD-{version} の番号・提出対象では {mapped}）"
                out.append((p.name, label))
    return out


def _alias_to_target(v: str) -> dict[str, set[str]]:
    """版 v の条番号 → 提出対象の版の条番号の集合 (CLAUSE-MAP-<提出対象>-<v>.tsv の逆引き)。同じ版か表が無ければ空。"""
    tv = submission_target_version(L)
    if v == tv:
        return {}
    # 表は旧→新の向きに 1 本だけ置く (CLAUSE-MAP-1.4-1.5)。提出対象が新しい版へ移っても同じ表を正引きで使う (#5303 の clause_map)。
    for p, forward in ((L / f"CLAUSE-MAP-{tv}-{v}.tsv", False), (L / f"CLAUSE-MAP-{v}-{tv}.tsv", True)):
        if not p.exists():
            continue
        inv: dict[str, set[str]] = {}
        for line in p.read_text(encoding="utf-8").splitlines():
            c = line.split("\t")
            m = re.match(r"(\d+\.\d+)", c[0])
            if m and len(c) >= 2:
                for b in re.findall(r"\d+\.\d+", c[1]):
                    src, dst = (m.group(1), b) if forward else (b, m.group(1))
                    inv.setdefault(src, set()).add(dst)
        return inv
    return {}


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
    if argv == ["--self-test"]:
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            lic = root / "LICENSES"
            lic.mkdir()
            (lic / "rounds").mkdir()
            (lic / "ACD-1.4.txt").write_text("  8.4 Patent scope.\n", encoding="utf-8")
            (lic / "ACD-1.5-DRAFT.txt").write_text("  2.3 Patent scope.\n", encoding="utf-8")
            (lic / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-1.4 -->", encoding="utf-8")
            (lic / "CLAUSE-MAP-1.4-1.5.tsv").write_text("8.4\t2.3\tpatent scope\n", encoding="utf-8")
            (lic / "ACD-1.4-THIRD-CLARITY-TRIAL.md").write_text(
                "## 18. law\n- §2.3 | 2026-11-30-test-snapshot.txt\n", encoding="utf-8")
            name = "2026-11-30-test-snapshot.txt"
            (lic / "rounds" / name).write_text("Applied to: ACD-1.5 draft Sections 2.3 (see ACD-1.4 Section 8.4)\n", encoding="utf-8")
            with patch.multiple(sys.modules[__name__], ROOT=root, L=lic):
                if target_clauses() != ["8.4"]:
                    raise SystemExit("self-test failed: target clauses came from the working draft")
                if applied_to("Applied to: ACD-1.4 Sections 2.2, 2.3, 2.4 (ACD-1.5 Sections 8.1)") != ("1.4", {"2.2", "2.3", "2.4"}):
                    raise SystemExit("self-test failed: mixed header versions")
                if target_numbers("1.5", {"2.3"}) != {"8.4"} or target_numbers("1.6", {"2.3"}):
                    raise SystemExit("self-test failed: same-number fallback")
                if not unapplied():
                    raise SystemExit("self-test failed: unrelated same-number citation counted as applied")
                unique = lic / "ACD-1.5-UNIQUE-READING.md"
                unique.write_text(f"- §2.3 | {name}\n", encoding="utf-8")
                if unapplied():
                    raise SystemExit("self-test failed: mapped UNIQUE-READING evidence was lost")
                unique.write_text(f"- §8.4 | {name}\n", encoding="utf-8")
                if not unapplied():
                    raise SystemExit("self-test failed: UNIQUE-READING used an unrelated same-number clause")
                unique.write_text(f"- §2.5（ACD-1.0 では §2.3） | {name}\n", encoding="utf-8")
                if not unapplied():
                    raise SystemExit("self-test failed: UNIQUE-READING counted a different version inside parentheses")
                # 2026-12-19: 1.6 の条だけを名乗り対応表の無い写し —— 逐条リファレンスが引けば「引かれている」、取り下げが全部の条を覆えば決まったもの、
                #   台帳の行が法源の欄の外 (案の欄) で引いても台帳が引いたと数える
                n6 = "2026-12-20-test6-snapshot.txt"
                (lic / "rounds" / n6).write_text("Applied to: ACD-1.6 draft Sections 5.6\n", encoding="utf-8")
                if snapshots()[n6] or n6 in cited_without_target_clause():
                    raise SystemExit("self-test failed: an uncited 1.6-only snapshot counted as cited or mapped")
                (lic / "ACD-1.6-CLAUSE-REFERENCE-DRAFT.md").write_text(f"## §5.6\nrounds/{n6}\n", encoding="utf-8")
                if n6 not in cited_without_target_clause():
                    raise SystemExit("self-test failed: the clause reference draft was not read as a citing record")
                mirror = root / "docs" / "files" / "LICENSES" / "rounds"
                mirror.mkdir(parents=True)
                if fully_withdrawn(lic / "rounds" / n6):
                    raise SystemExit("self-test failed: a snapshot without a withdrawal counted as withdrawn")
                (mirror / f"{n6}.md").write_text("**当てる条の取り下げ**: §5.6（採らない）\n", encoding="utf-8")
                if not fully_withdrawn(lic / "rounds" / n6):
                    raise SystemExit("self-test failed: a withdrawal of every declared clause was not read")
                (lic / "ACD-1.6-LEGAL-HOLES.md").write_text(
                    f"| LH-1 | 型 | §5.6 | 隙 | 発見元 | 法域 | — | 案は rounds/{n6} の 3 条で読む | 状態 |\n", encoding="utf-8")
                if ("1.6", "5.6") not in ledger_cited().get(n6, set()):
                    raise SystemExit("self-test failed: a ledger row citing the snapshot outside the source column was not counted")
        import doctest
        result = doctest.testmod()
        if result.failed:
            return 1
        print(f"self-test: {8 + result.attempted} passed")
        return 0
    version = submission_target_version(L)
    clauses = target_clauses()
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
        b["snaps"] |= {s for s in snapshot_names(line) if s in snaps}
    for s, cs in snaps.items():
        for c in cs:
            by_clause[c]["snaps"].add(s)
    law = {s for s in snaps if is_law_snapshot((L / "rounds" / s).read_text(encoding="utf-8"))}
    orphan = [s for s, cs in snaps.items() if not cs and s in law]
    unf = [(c, u) for c in sorted(by_clause, key=ckey) for u in by_clause[c]["unfetched"]]
    with_snap = [c for c in clauses if by_clause[c]["snaps"]]
    with_row = [c for c in clauses if by_clause[c]["rows"]]
    if "--table" in argv:
        print(f"# ACD-{version} の法源の対応\n")
        print("| 条 | §18 の行 | 当たる写し | 未取得と書かれた法源 |\n| :-- | --: | :-- | :-- |")
        for c in clauses:
            b = by_clause[c]
            print(f"| §{c} | {b['rows']} | {'<br>'.join(sorted(b['snaps'])) or '—'} | {'；'.join(b['unfetched']) or '—'} |")
        return 0
    print(f"# 法源の対応（提出対象 ACD-{version} {len(clauses)} 条）: §18 の行を持つ条 {len(with_row)}・写しが当たる条 {len(with_snap)}（rounds/ の写し {len(snaps)} 本・うち法令と判例 {len(law)} 本）")
    waiting = sum(1 for _, u in unf if u.endswith("［経路待ち］"))
    print(f"# §18 の行 {len(rows)} のうち写しを引く行 {sum(1 for _, l in rows if snapshot_names(l))}・「未取得」の句 {len(unf)}"
          f"（うち取得経路が閉じている {waiting}）: "
          + "；".join(f"§{c} {u}" for c, u in unf))
    un = unapplied()
    print(f"# 写しのヘッダが挙げる条のうち、§18 の行にも jurisdictions の段にも §19 の行にも引かれていない組 {len(un)}（取ったが、その条の読みに"
          f"まだ当てていない）: " + "；".join(f"§{c} ← {s[11:50]}" for s, c in un))
    print(f"# 法域の台帳で別の版を前置した番号（台帳の番号として数えない） {len(SKIPPED_OTHER_VERSION)}: " + "；".join(sorted(SKIPPED_OTHER_VERSION)))
    print(f"# 提出対象のどの条にも当たっていない法令・判例の写し {len(orphan)}（§18・jurisdictions が名を引かず、ヘッダにも対応する条が無い）: " + ", ".join(orphan))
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

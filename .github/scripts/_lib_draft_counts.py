"""_lib_draft_counts.py — 次版の草案について「書かれた数」を「数え直した数」と照らす関数 (Check 468 / 460 (x) が使う)。

2026-11-15 に checks_license_draft.py (予算 900) と checks_license_self_reporting.py (予算 875) が advisory を越えた
(どちらも 9b が同じ日に足した面の分)。Check 468 は 1 つの `# ── 468.` 区間、Check 460 の面は 469 (a) が
`# (x)` と append の組で数えるので、区間や面を module 間で分けられない。照合の本体だけをここへ移し、Check の側には
呼び出しとラベルと誤りの append を残す (予算表の注記「分けるなら面を helper 関数へ移す」のとおり)。
各関数は誤りの文の list を返し、読めないものを黙って 0 にしない。
"""
import re
from pathlib import Path
from _lib_errata_closure import closure_matches

from _lib_clause_map import read_clause_map

RULE = "-" * 80


# 案内の行の 2 つの形 (どちらも冊の中身を元の位置へ戻す):
#   議題 93: 「  (The changes from ACD-<x> are in LICENSES/CHANGES-ACD-<v>-FROM-<x>.txt.)」—— 冊の「  Changes in this draft」の行から下
#   議題 107 (2026-12-09): 「  (Items <x>-1 to <x>-<n> are in LICENSES/CHANGES-ACD-<v>-ITEMS-<x>.txt.)」—— 冊の最初の「   <x>-1. 」の行から下
#     (1.4 → 1.5 の差の述べ直しの項 <x>-N を byte のまま移す。FROM- にしないのは、道具が FROM-<x> を「x を基準にした差の冊」と読むから)
FROM_MARKER = re.compile(r"(?m)^  \((?:The changes from ACD-(?P<base>\d+\.\d+)|Items (?P<items>\d+\.\d+)-1 to (?P=items)-\d+) are in "
                         r"LICENSES/(?P<name>CHANGES-ACD-\d+\.\d+-(?:FROM-(?P=base)|ITEMS-(?P=items))\.txt)\.\)$")


def merged_from_names(changes_text: str) -> list[str]:
    """CHANGES-ACD-<版>.txt の案内の行が名指す、元の位置へ戻す一覧の冊 (議題 93: 第 1 部 = 直前の確定版からの変更の冊)。"""
    return [m.group("name") for m in FROM_MARKER.finditer(changes_text)]


def merge_from_lists(ch: Path) -> str:
    """CHANGES-ACD-<版>.txt の文。案内の行「  (The changes from ACD-<x> are in LICENSES/<冊>.)」を、その冊の「  Changes in this draft」の
    行から下 (題名の行と冊の説明の段落は除く) で置き換える (2026-12-05・議題 93): 第 1 部を別の冊へ移しても、冒頭を読む道具と Check (468n・468b・sync_stated_counts・468s)
    はいままでと同じ文を読む。案内の行の無い冊 (FROM-1.0 ほか) は戻さない。冊が無ければ案内の行をそのまま残す (Check が名指す)。"""
    text = ch.read_text(encoding="utf-8")
    def body(m):
        f = ch.with_name(m.group("name"))
        if not f.exists():
            return m.group(0)
        text_f = f.read_text(encoding="utf-8").rstrip("\n")
        # 題名の行と冊の説明の段落は差し戻さない。ITEMS-<x> は最初の項 (「   <x>-1. 」) の行から下
        at = text_f.find(f"\n   {m.group('items')}-1. ") if m.group("items") else text_f.find("\n  Changes in this draft")
        if at < 0:
            return m.group(0)
        # 案内の行が空行なしで次の案内の行に続くときは、戻した項の後に空行を 1 つ足す (2026-12-17・議題 127 の予行): 足さないと
        #   2 冊の項が空行なしで繋がり (1.5-36 の直後に 1.6-1)、分ける前の一覧と byte で一致しない。案内の行の間に空行を
        #   置き忘れても合流の文が変わらないようにする
        nxt = FROM_MARKER.match(text, m.end() + 1) if text[m.end():m.end() + 1] == "\n" else None
        return text_f[at + 1:] + ("\n" if nxt else "")
    return FROM_MARKER.sub(body, text)


def with_changes(path: Path, text: str | None = None) -> str:
    """作業中の草案の文に、草案の外へ出した変更の一覧 (CHANGES-ACD-N.M.txt) を区切りの線の前へ戻した文を返す (2026-11-20)。

    冒頭の変更一覧は試作のたびに伸び、草案が Check 365 の 1,000 行に当たり続けた (11-20 だけで 3 回詰めた・1c)。一覧を草案の
    外へ出す (案 A) ための準備で、一覧の語を読む Check と道具はこの関数を通して読む。CHANGES のファイルが無ければ (凍結した
    版・移す前) 草案の文をそのまま返すので、移す前と後で読む文は同じになる。行の番号を書き換えに使う道具 (sync_stated_counts) は
    この文でなくファイルそのものを読む。
    """
    text = path.read_text(encoding="utf-8") if text is None else text
    ch = path.with_name("CHANGES-" + path.name.replace("-DRAFT.txt", ".txt"))  # ACD-*.txt の glob に当たらない名
    if not ch.exists() or RULE not in text:
        return text
    head, body = text.split(RULE, 1)
    lst = merge_from_lists(ch).strip("\n")
    # 一覧のもとの位置 (状態の箇条の後・「Still open in this draft」の前) へ戻す。Check 468f は一覧を「Still open」の手前で切る
    at = head.find("\n  Still open in this draft")
    if at < 0:
        return head.rstrip("\n") + "\n\n" + lst + "\n\n" + RULE + body
    return head[:at].rstrip("\n") + "\n\n" + lst + "\n" + head[at:] + RULE + body


def clause_map(licenses_dir: Path, prev_ver: str, cur_ver: str) -> dict[str, list[str]]:
    """LICENSES/CLAUSE-MAP-<前版>-<次版>.tsv から {前版の条 (N.M): [次版の条 (N.M)]}。無ければ {}。

    左の欄は "5.2(a)"・"5.2 回避の授権" のように条の一部も指すので N.M に畳み、右は "2.5(a) 2.5(d)" を N.M に畳む。"—" は引き継がない条。
    """
    p = licenses_dir / f"CLAUSE-MAP-{prev_ver}-{cur_ver}.tsv"
    try:
        return read_clause_map(p, collapse_subclauses=True)
    except FileNotFoundError:
        return {}


def clause_map_bad(m: dict[str, list[str]], prev: dict, cur: dict) -> list[str]:
    """対応表の被覆: 前版の条が全部左に在り、右の条が全部次版に在り、次版の条が全部どこかの右に在ること。"""
    bad = [f"CLAUSE-MAP: 前版の §{k} の行が無い" for k in prev if k not in m]
    bad += [f"CLAUSE-MAP: §{k} の行が前版に無い" for k in m if k not in prev]
    bad += [f"CLAUSE-MAP: §{k} → §{v} が次版に無い" for k, vs in m.items() for v in vs if v not in cur]
    have = {v for vs in m.values() for v in vs}
    return bad + [f"CLAUSE-MAP: 次版の §{k} がどの行の右にも無い" for k in cur if k not in have]


def bullet_components(hdr: str, prev: dict, cur: dict, changed: set, prev_body: str, cur_body: str, prev_ver: str,
                      moved: frozenset = frozenset()):
    """468n (箇条ごと): 冒頭の変更一覧の語数申告を、箇条のまとまりごとに本文の差と照らす。

    上の合計の照合は 1 本の等式なので、§1.2 と §4.2 の申告を入れ替えても緑だった (2026-11-15 に実測)。
    箇条は「変更」ごとに語を数える (文を §8.1 から §8.3 へ移した変更は §8.3 の箇条に両側の差を載せる) ので、
    条ごとの 1 対 1 では照らさない。箇条が名指す変わった条を辺にして箇条をまとめ (union-find)、まとまりごとに
    「申告の和 = その条たちの本文の差の和」を見る。条でない本文 (前文・見出し) は「条の外」にまとめる。
    「the words Sections 8.1 and 8.4 use」は語の出所を引くだけなので辺にしない (含めると 19 箇条が 1 つに
    つながり、照合がほぼ合計と同じになる)。読むのは「Changes in this draft」の後の箇条だけ。
    moved は、次版に無い前版の条のうち CLAUSE-MAP が行き先 (または「引き継がない」) を述べるもの。番号を総替えした版では名指せない
    ので、最も大きいまとまりに入れ、条の外 (前文・見出し) もそこへ畳む (箇条ごとの分離は番号が続く版だけの照合になる)。
    返り値: (まとまり [(申告の和, 条の集合, 箇条の数)], 誤りの文の list)
    """
    bad, comps = [], []
    delta = {k: len(cur.get(k, "").split()) - len(prev.get(k, "").split()) for k in changed}
    outside = (len(cur_body.split()) - len(prev_body.split())) - sum(delta.values())
    parts = hdr.split("Changes in this draft", 1)
    if len(parts) < 2:
        bad.append("468n (箇条ごと): 冒頭に「Changes in this draft」が無く、変更の箇条を区切れない")
    for b in (" ".join(b.split()) for b in re.split(r"\n    \* ", parts[-1])[1:]):
        if "This draft:" in b:
            continue
        md = re.search(r"\((?:([+-])(\d+)|0) words?\.?\)", b)
        if not md:
            bad.append(f"468n (箇条ごと): 語数の申告 (+N / -N / 0 words.) が無い箇条: {b[:60]!r}")
            continue
        dec = int(md.group(1) + md.group(2)) if md.group(1) else 0
        named = re.sub(r"the words? (?:that )?Sections? (?:\d+\.\d+|[^,.()])*? uses?\b", "", b)
        # 「Sections 5.1 to 5.3」は端の 2 つだけでなく間の条も名指す (2026-11-19・冒頭の一覧を詰めると範囲の形が増える)
        named = re.sub(r"\b(\d+)\.(\d+) (?:to|through)(?: Sections?)? \1\.(\d+)\b",
                       lambda m: ", ".join(f"{m.group(1)}.{i}" for i in range(int(m.group(2)), int(m.group(3)) + 1)), named)
        s = {k for k in re.findall(r"\b(\d+\.\d+)\b", named) if k in changed} or {"<条の外>"}
        new = [dec, set(s), 1]
        for c in [c for c in comps if c[1] & s]:
            comps.remove(c)
            new = [new[0] + c[0], new[1] | c[1], new[2] + c[2]]
        comps.append(new)
    if moved and comps:
        big = max(comps, key=lambda c: len(c[1]))
        big[1] |= set(moved) | {"<条の外>"}
    for dec, s, n in comps:
        act = sum(delta.get(k, 0) for k in s) + (outside if "<条の外>" in s else 0)
        if act != dec:
            bad.append(f"468n (箇条ごと): {n} 箇条のまとまり {sorted(s)} の申告 {dec:+d} が、それらの条の ACD-{prev_ver} "
                       f"からの本文の差 {act:+d} と一致しない (箇条間の取り違え・打ち消し合う 2 つの誤り)")
    return comps, bad


def changelist_table_total(path: Path):
    """468s: CHANGELIST の主表 (「## 表」の節の最初の「| 対象 |」の表) の「費用（語）」列 (右から 2 列目) の合計。

    符号つき整数（3 桁ごとの comma も可）と、その後の括弧注記をセル全体で読む。小数・範囲・途中までの数字は読めない行にする。
    返り値: (行の数, 合計, 読めない行の頭) か、区間が無ければ None。読めないセルは 0 扱いにしない。
    """
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    i, j = text.find("\n## 表"), text.find("\n## errata 由来")
    if i < 0 or j < i:
        return None
    # 主表は「## 表」の節の最初の「| 対象 |」の表だけ (2026-11-23・5e の依頼): 区間の表をすべて読んでいたので、1.5 の CHANGELIST に
    #   記述子の候補の表を置くと「語数を読めない行」で RED になり、箇条書きに直して避けていた。節の後に別の表を置けるように、
    #   見出しの行から最初の表の終わり (| で始まらない行) までを読む
    lines = text[i:j].split("\n")
    h = next((k for k, ln in enumerate(lines) if ln.startswith("| 対象")), None)
    if h is None:
        return 0, 0, []
    table = []
    for ln in lines[h:]:
        if not ln.startswith("|"):
            break
        table.append(ln)
    rows = [ln for ln in table if not ln.startswith(("| 対象", "| :--", "|---"))]
    total, unread = 0, []
    for ln in rows:
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip().strip("|"))]
        mc = re.fullmatch(r"([+\-−]?)\s*(\d{1,3}(?:,\d{3})+|\d+)"
                          r"(?:\s*(?:（[^（）]*）|\([^()]*\)))*", cells[-2]) if len(cells) >= 2 else None
        if not mc:
            unread.append(cells[0][:30])
            continue
        value = int(mc.group(2).replace(",", ""))
        total += -value if mc.group(1) in ("-", "−") else value
    return len(rows), total, unread


def changelist_cost_self_test(checker=None) -> tuple[list[str], int]:
    """一時主表で数値の全体・既存の注記・不正セルの unread を確認。実際の CHANGELIST は触らない。"""
    from tempfile import TemporaryDirectory

    checker = checker or changelist_table_total
    cases = [
        ("0", 0), ("+1", 1), ("−1", -1), ("-1", -1), ("+ 7", 7), ("1000", 1000),
        ("+1,000", 1000), ("−1,000", -1000), ("+12,345,678", 12345678),
        ("+1（2 語足し、改行で割れていた click-through が 1 語に戻った）", 1),
        ("−1（§8.1 は 0・§8.4 は −1）", -1),
        ("+7（8 語足し、SPDX タグが行で割れなくなった）", 7),
        ("−15（45 語超の文の数は変わらない）", -15), ("+7 (note)", 7),
        ("", None), ("—", None), ("+", None), ("+1.5", None), ("+1,00", None),
        ("+1,000,00", None), ("+1,000.5", None), ("+1-2", None), ("+1e3", None),
        ("+1 typo", None), ("+1 (unclosed", None), ("+1（mismatched)", None),
    ]
    header = ("# Synthetic\n\n## 表\n\n| 対象 | 何を変えるか | なぜ | 費用（語） | 状態 |\n"
              "| :-- | :-- | :-- | :-- | :-- |\n")
    errors = []
    with TemporaryDirectory(prefix="acd-cost-cell-") as directory:
        path = Path(directory) / "ACD-fixture-CHANGELIST.md"

        def table(values: list[str]) -> None:
            rows = "".join(f"| row{i} | fixture | fixture | {value} | fixture |\n" for i, value in enumerate(values))
            path.write_text(header + rows + "\n## errata 由来\n", encoding="utf-8")

        for cell, expected in cases:
            table([cell])
            got = checker(path)
            want = (1, 0, ["row0"]) if expected is None else (1, expected, [])
            if got != want:
                errors.append(f"費用セル {cell!r}: {got!r} != {want!r}")
        for values, expected in ((["+1,000", "−15（注記）", "+5"], (3, 990, [])),
                                 (["+1,000", "+1.5", "−15（注記）"], (3, 985, ["row1"]))):
            table(values)
            got = checker(path)
            if got != expected:
                errors.append(f"複数行 {values!r}: {got!r} != {expected!r}")
    return errors, len(cases) + 2


def _fmt(old: str, value: int) -> str:
    """old の書き方 (3 桁区切り・符号・全角のマイナス) を保って value を書く。"""
    sign = ""
    if old[:1] in "+-−":
        sign = old[0] if value < 0 and old[0] in "-−" else ("+" if value >= 0 else ("−" if old[0] == "−" else "-"))
    elif value < 0:
        sign = "-"
    body = f"{abs(value):,}" if "," in old or (abs(value) >= 1000 and "," in old) else str(abs(value))
    return sign + body


def _num(s: str) -> int:
    return int(s.replace(",", "").replace("−", "-"))


def word_bundles(section: str) -> dict[str, int]:
    """Read the word-breakdown rows without overwriting an earlier named bundle."""
    out = {}
    for name, value in re.findall(r"^\| ([^|]+?) ?\| ([+−-]\d+) \|", section, re.M):
        name = name.strip()
        if name == "束":
            continue
        if not name:
            raise ValueError("名前の無い束の行がある")
        if name in out:
            raise ValueError(f"同名の束が複数行にある: {name!r}")
        out[name] = _num(value)
    return out


def selected_word_bundles(bundles: dict[str, int], names: list[str]) -> list[str]:
    """Match each stated name to one row, with exact matches before abbreviations."""
    selected = []
    for name in names:
        hits = [name] if name in bundles else [key for key in bundles if key.startswith(name)]
        if not name or len(hits) != 1:
            raise ValueError(f"束名 {name!r} の対応が一意でない: {hits}")
        if hits[0] in selected:
            raise ValueError(f"同じ束を複数回名指している: {hits[0]!r}")
        selected.append(hits[0])
    return selected


def word_bundle_regressions() -> list[str]:
    """Normal / conflicting identities, exercised by Check 498 before arithmetic."""
    table = "| First（T1） | +5 | reason |\n| Second | −2 | reason |\n"
    failures = []
    cases = [
        ("distinct names", table, ["First（T1）", "Second"], 3),
        ("unique prefix", table, ["First", "Second"], 3),
        ("exact before prefix", "| First | +5 | a |\n| First extended | +8 | b |\n", ["First"], 5),
        ("different values under one name", table + "| First（T1） | +9000 | stale |\n", ["First"], None),
        ("same value under one name", table + "| First（T1） | +5 | duplicate |\n", ["First"], None),
        ("space around duplicate", table + "| First（T1）  | -1 | stale |\n", ["First"], None),
        ("missing bundle name", table + "|   | +1 | unnamed |\n", ["First"], None),
        ("ambiguous prefix", "| First | +5 | a |\n| First extended | +8 | b |\n", ["Fir"], None),
        ("absent name", table, ["Missing"], None),
        ("repeated name", table, ["Second", "Second"], None),
        ("two names for one row", table, ["First", "First（T1）"], None),
        ("one prefix cannot cover a missing name", "| First | +5 | a |\n| First extended | +8 | b |\n", ["Fir", "Missing"], None),
    ]
    for label, section, names, expected in cases:
        try:
            bundles = word_bundles(section)
            actual = sum(bundles[key] for key in selected_word_bundles(bundles, names))
        except ValueError:
            actual = None
        if actual != expected:
            failures.append(label)
    return failures


def length_sites(lic: Path, skip, scope: str = "outward") -> tuple[list[dict], list[str]]:
    """草案の語数から導出する数を書いた場所の一覧 (460 (x) が照らし、sync_stated_counts.py --apply が書き換える)。

    照合と書き換えが別々の正規表現を持つと食い違うので、場所の一覧はここだけに置く (2026-11-15・1c の依頼: 試作の
    たびに 7 か所を手で直し、263→281 の誤りと 597 の直し忘れが同じ日に起きた)。scope="outward" は外向きの文書
    (B3 の見出し・SUBMISSION-MATERIALS の長さの行) だけ、"all" は草案冒頭の申告と CHANGELIST の語数の内訳と英文も含む。
    数え方: 題名から = 区切り線の後から END OF TERMS まで (prepare_version_freeze.size と同じ)、条文 = `1.` の見出し
    から END OF TERMS の手前まで。GPL-3.0 の数は reviewer-positions.md の表から読む。束の表の各行と冒頭の箇条の
    (+N words.) は判断の数なので場所に入れない。外向きの行は「N.M 草案は」から最初の日付つきの追記
    (**2026- / （2026-) の手前までを読み、後ろは当時の記録として読まない。ただし「条文では N 語長いまま」は
    現在形の主張なので行のどこでも読む。
    返り値: (場所の list, 読めないものの誤りの文)。場所は {path, line, start, end, old, new, what}。
    """
    drafts = [p for p in sorted(lic.glob("ACD-*-DRAFT.txt"))
              if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    gpl = re.search(r"^\| GPL-3\.0 \| \*\*([\d,]+)\*\* \| \*\*([\d,]+)\*\* \|",
                    (lic / "ACD-1.0.reviewer-positions.md").read_text(encoding="utf-8"), re.M)
    if len(drafts) != 1 or not gpl:
        return [], [f"作業中の草案がちょうど 1 つでない ({[p.name for p in drafts]}) か、"
                    "reviewer-positions.md の GPL-3.0 の行 (題名から / 条文) を読めない"]
    dtext = drafts[0].read_text(encoding="utf-8")
    ver = re.match(r"ACD-(\d+\.\d+)-DRAFT", drafts[0].name).group(1)
    body = dtext.split(RULE, 1)[-1]
    end, sec1 = body.find("END OF TERMS"), re.search(r"^1\.\s", body, re.M)
    title = len(body.split())
    clauses = len(set(re.findall(r"^  (\d+\.\d+) ", body, re.M)))
    ops = len(body[sec1.start():end].split()) if sec1 and end > 0 else -1
    g_title, g_ops = (int(g.replace(",", "")) for g in gpl.groups())
    sites: list[dict] = []
    errs: list[str] = []

    def add(path, ln, line, m, values, what):
        for gi, v in enumerate(values, 1):
            if v is not None and m.group(gi) is not None and v < 0 and "GPL-3.0 との差" in what:
                # 負の差は向きの語 (短い / 長い) が逆になったということ。数だけ書き換えると「-2 語短く」になる (2026-11-20・30)
                errs.append(f"{path.name}:{ln} の{what}が負 ({v}) —— 「より N 語短 / 長」の向きの語を人が書き換える")
                continue
            if v is not None and m.group(gi) is not None:
                sites.append({"path": path, "line": ln, "start": m.start(gi), "end": m.end(gi),
                              "old": m.group(gi), "new": _fmt(m.group(gi), v), "what": what})

    outward = [  # (正規表現, 値, 何の数か) —— 「N.M 草案は」から日付の手前まで
        (r"題名から(?:は)? ?([\d,]+) ?語", [title], "題名からの語数"),
        (r"GPL-3\.0[^。、]*?より ?([\d,]+) ?語短", [g_title - title], "題名からの GPL-3.0 との差"),
        # 長くなった後の言い方 (2026-11-20・30): 草案が GPL-3.0 を越えると「より -2 語短く」と書かれ、負の数は上の
        #   ([\d,]+) に合わず、その行は照らされないまま古い数で止まった (B3 の見出しが 5,860 語で「-2 語短く」)
        (r"GPL-3\.0[^。、]*?より ?([\d,]+) ?語長", [title - g_title], "題名からの GPL-3.0 との差 (長い側)"),
        (r"END OF TERMS\*? ?(?:の手前)?までが ?([\d,]+) ?語", [ops], "条文の語数"),
        (r"条文では ?([\d,]+) ?語長い(?!まま)", [ops - g_ops], "条文の GPL-3.0 との差"),
        # 条文が GPL-3.0 より短くなった後の言い方 (2026-11-20・30 の (a): 題名からの差と同じ穴)
        (r"条文では ?([\d,]+) ?語短い", [g_ops - ops], "条文の GPL-3.0 との差 (短い側)"),
        (r"同じ数え方で [\d,]+ ?語・(\+[\d,]+)", [ops - g_ops], "条文の GPL-3.0 との差"),
    ]
    # 「確定した ACD-N.M は」の行は、その版の凍結した本文で測る (2026-11-16・50 の決め: 確定の日に B3 と SUBMISSION-MATERIALS の
    #   長さの行を「N.M 草案は」から「確定した ACD-N.M は」へ書き直す)。旧版は草案の名乗りだけを読んだので、書き直した日に
    #   照らす行が 0 になり「1 つも見つからない」で RED になった (確定の予行で実測)
    labels = [(f"{ver} 草案は", (title, ops), outward)]
    # 英語の入口の草案の形 (2026-12-13・issue 8830): REVIEWERS.md と README.md の英語の段は "The 1.6 draft has 5,511 words
    #   and 54 clauses" と現在形で書く。日本語の名乗りしか読まないと、草案が動くたびに入口の数だけが黙って古くなる
    #   (下の確定した本文の英語の形と同じ穴)。数え方は題名から (title) と条の数 (clauses)
    labels.append((f"The {ver} draft has ", (title, ops), [
        (rf"The {re.escape(ver)} draft has ([\d,]+) words", [title], "題名からの語数 (草案・英語)"),
        (rf"The {re.escape(ver)} draft has [\d,]+ words and (\d+) clauses", [clauses], "条の数 (草案・英語)"),
    ]))
    # 英語の条文の数え (2026-12-14・issue 8890): 語数の上限は題名からの数えだけを守るので、入口と B3 は条文の数えも書く
    #   (GPL-3.0 の題名からの数は前文を含み、草案には前文が無い)。照らさないと草案が動くたびにこの数だけが古くなる
    ops_en = rf"The {re.escape(ver)} draft's terms, from Section 1 up to END OF TERMS, have "
    labels.append((f"The {ver} draft's terms", (title, ops), [
        (ops_en + r"([\d,]+) words", [ops], "条文の語数 (草案・英語)"),
        (ops_en + r"[\d,]+ words, ([\d,]+) more than GPL-3\.0's", [ops - g_ops], "条文の GPL-3.0 との差 (草案・英語)"),
        # 短くなった後の言い方と、括弧の中の GPL-3.0 の数 (2026-12-14・機械層: #8896 の言い方を Duet の #8893 の形へ寄せた。
        #   題名からの差と同じ穴 —— 草案が GPL-3.0 を下回ると "more than" の数は負になり、言い方の外の数として黙る)
        (ops_en + r"[\d,]+ words, ([\d,]+) fewer than GPL-3\.0's", [g_ops - ops], "条文の GPL-3.0 との差 (草案・英語・短い側)"),
        (ops_en + r"[\d,]+ words, [\d,]+ (?:more|fewer) than GPL-3\.0's counted the same way \(([\d,]+)\)", [g_ops],
         "GPL-3.0 の条文の語数 (英語)"),
    ]))
    for fp in sorted(lic.glob("ACD-[0-9]*.[0-9]*.txt")):
        fv = re.match(r"ACD-(\d+\.\d+)\.txt$", fp.name)
        if not fv:
            continue
        fb = fp.read_text(encoding="utf-8").split(RULE, 1)[-1]
        fe, fs = fb.find("END OF TERMS"), re.search(r"^1\.\s", fb, re.M)
        ft, fo = len(fb.split()), (len(fb[fs.start():fe].split()) if fs and fe > 0 else -1)
        labels.append((f"確定した ACD-{fv.group(1)} は", (ft, fo), [
            (r"題名から(?:は)? ?([\d,]+) ?語", [ft], "題名からの語数 (確定した本文)"),
            (r"GPL-3\.0[^。、]*?より ?([\d,]+) ?語短", [g_title - ft], "題名からの GPL-3.0 との差 (確定した本文)"),
            (r"GPL-3\.0[^。、]*?より ?([\d,]+) ?語長", [ft - g_title], "題名からの GPL-3.0 との差 (確定した本文・長い側)"),
            (r"END OF TERMS\*? ?(?:の手前)?までが ?([\d,]+) ?語", [fo], "条文の語数 (確定した本文)"),
            (r"条文では ?([\d,]+) ?語長い(?!まま)", [fo - g_ops], "条文の GPL-3.0 との差 (確定した本文)"),
            (r"条文では ?([\d,]+) ?語短い", [g_ops - fo], "条文の GPL-3.0 との差 (確定した本文・短い側)"),
            (r"同じ数え方で [\d,]+ ?語・(\+[\d,]+)", [fo - g_ops], "条文の GPL-3.0 との差 (確定した本文)"),
        ]))
        # 英語の形 (2026-11-23・cd の #3928・6d 経由の依頼): register の英語の索引の B3 は "Length: ACD-1.4 has 5,879 words,
        #   16 sections, 80 clauses (1.0 had 4,896 words and 82 clauses)" と書く。日本語の名乗りしか読まないと、この数は
        #   機械で照らされない「無いと黙る数」になる
        fc_ = len(set(re.findall(r"^  (\d+\.\d+) ", fb, re.M)))
        labels.append((f"ACD-{fv.group(1)} has ", (ft, fo), [
            (rf"ACD-{re.escape(fv.group(1))} has ([\d,]+) words", [ft], "題名からの語数 (確定した本文・英語)"),
            (rf"ACD-{re.escape(fv.group(1))} has [\d,]+ words, \d+ sections, (\d+) clauses", [fc_], "条の数 (確定した本文・英語)"),
        ]))
    # 名乗りの語を 1 本の正規表現にまとめ、どの名乗りも持たない行を先に飛ばす (2026-12-20・機械層): 行ごとに名乗りの数だけ
    #   re.escape と finditer を呼んでいて (約 300 万回)、Check 489 の errata_closure の自己検査の CPU 時間の半分がここだった。
    #   名乗りの無い行では下の処理は何もしないので、結果は同じ
    label_rx = [(re.compile(re.escape(label)), label, values, rxs) for label, values, rxs in labels]
    any_label = re.compile("|".join(re.escape(label) for label, _, _ in labels)) if labels else None
    for p in sorted(lic.glob("*.md")) + sorted((lic.parent / "docs/files/LICENSES").glob("*.md")):
        if skip(p.name) or "CLARITY-TRIAL" in p.name:
            continue
        for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if any_label is None or not any_label.search(line):
                continue
            # 版の定義順で最初の名乗りを選ぶと、別版の数までその版で上書きする。
            # 各出現から次の名乗りまでを読む。同じ版の繰返しも別の範囲にする。
            claims = sorted((m.start(), label, values, rxs) for rx, label, values, rxs in label_rx
                            for m in rx.finditer(line))
            # 別の版の草案の名乗り (「1.6 草案は」で、いまの草案が 1.7 のとき) は、前の名乗りの範囲を終える (2026-12-14・issue 8890):
            #   確定の直後は「出す計画の 1.6 草案は 5,523 語…」が名乗りとして読まれなくなり、その数を手前の「確定した ACD-1.4 は」が
            #   1.4 の数として読んで 460 (x) を RED にした (確定の予行・Check 489 の自己検査も連れて RED)。この名乗りは数を照らさない ——
            #   確定の日の作業 (prepare_version_freeze の案内の (1)) が「確定した ACD-N.M は」へ書き直したとき、凍結した本文で照らす
            stops = [m.start() for m in re.finditer(r"(?<![\d.])(\d+\.\d+) 草案は", line) if m.group(1) != ver]
            for ci, (a, label, (_lt, lops), rxs) in enumerate(claims):
                end = claims[ci + 1][0] if ci + 1 < len(claims) else len(line)
                end = min([end] + [s for s in stops if s > a])
                cut = re.search(r"\*\*20\d\d-\d\d-\d\d|（20\d\d-\d\d-\d\d", line[a:end])
                b = a + cut.start() if cut else end
                spans = []
                for rx, vals, what in rxs:
                    for m in re.compile(rx).finditer(line, a, b):
                        add(p, ln, line, m, vals, what)
                        spans.append((m.start(), m.end()))
                # 名乗りの後の「N 語長 / 短」(GPL-3.0 との差) が、どの言い方にも読まれずに残ると、その数は黙って照らされなくなる
                #   (2026-11-20・30 の (b): 「-2 語短く」の行が照らされず、場所の数は 59 のまま 460 (x) が緑だった)。差を述べる
                #   語数の 1 つずつが、どれかの言い方の一致の中に在ることを見る。「（T72 の後）」と時点を名乗る数は当時の記録
                for d in re.finditer(r"[^\s、。（）|]*?-?[\d,]+ ?語(?:長|短)(?!いまま)", line[a:b]):
                    s0 = a + d.start()
                    if not any(x <= s0 + len(d.group(0)) - 1 and s0 < y for x, y in spans) \
                            and not re.search(r"（T\d+ の(?:後|前)[^）]*）", line[a + d.end():a + d.end() + 20]):
                        errs.append(f"{p.name}:{ln} の「{label}」の後の差「{d.group(0)}」が、どの言い方にも読まれない（数が照らされない）")
                # 日付の後でも現在形の「長いまま」は読むが、別版の名乗りを越えない。
                # 最初の名乗りより前の修飾句は、従来どおりその最初の版に当てる。
                for m in re.compile(r"条文では ?([\d,]+) ?語長いまま").finditer(line, a if ci else 0, end):
                    add(p, ln, line, m, [lops - g_ops], "条文の GPL-3.0 との差 (長いまま)")
    if scope == "all":
        prev = None
        # 要約の行は 2026-11-20 から草案の外の一覧 (CHANGES-ACD-N.M.txt) に在る。行の番号で書き換えるので、在るファイルそのものを読む
        chg_p = drafts[0].with_name("CHANGES-" + drafts[0].name.replace("-DRAFT.txt", ".txt"))
        src_p, src_t = drafts[0], dtext
        hdr = re.search(r"ACD-(\d+\.\d+): (\d+) words, (\d+) clauses\. This draft: (\d+) words, (\d+) clauses\.", src_t)
        if not hdr and chg_p.exists():
            src_p, src_t = chg_p, chg_p.read_text(encoding="utf-8")
            hdr = re.search(r"ACD-(\d+\.\d+): (\d+) words, (\d+) clauses\. This draft: (\d+) words, (\d+) clauses\.", src_t)
        # 議題 93 (2026-12-05) の後は、要約の行が CHANGES の案内の行が名指す冊 (CHANGES-ACD-<版>-FROM-<直前の版>.txt) に在る。
        #   2026-12-06 に本文が「60 か所のうち実測と違う 0」と出たのに FROM-1.5 の行は古いまま (sync が照らしていなかった)
        if not hdr and chg_p.exists():
            for name in merged_from_names(chg_p.read_text(encoding="utf-8")):
                fp = chg_p.with_name(name)
                if fp.exists():
                    src_p, src_t = fp, fp.read_text(encoding="utf-8")
                    hdr = re.search(r"ACD-(\d+\.\d+): (\d+) words, (\d+) clauses\. This draft: (\d+) words, (\d+) clauses\.", src_t)
                    if hdr:
                        break
        if not hdr and chg_p.exists():
            # 無いと黙る gate は RED にする (安全網の規律 (3)・2026-12-06): 議題 93 の分冊の後、要約の行を探す場所が古いままで
            #   sync は「差 0」と言い、FROM-1.5 の語数は古いまま残った (#8123 で直した)。次に置き場所が動いたときに黙らない
            errs.append(f"要約の行 (ACD-<前版>: N words, M clauses. This draft: …) が {drafts[0].name} にも {chg_p.name} にも、"
                        "その案内の行が名指す冊にも無い —— 書き直す場所を見失っている (置き場所を動かしたなら length_sites を直す)")
        if hdr and (lic / f"ACD-{hdr.group(1)}.txt").exists():
            pb = (lic / f"ACD-{hdr.group(1)}.txt").read_text(encoding="utf-8").split(RULE, 1)[-1]
            prev = (len(pb.split()), len(set(re.findall(r"^  (\d+\.\d+) ", pb, re.M))))
            ln = src_t[:hdr.start()].count("\n") + 1
            line = src_t.splitlines()[ln - 1]
            m = re.search(r"ACD-\d+\.\d+: (\d+) words, (\d+) clauses\. This draft: (\d+) words, (\d+) clauses\.", line)
            if m:
                add(src_p, ln, line, m, [prev[0], prev[1], title, clauses], "草案冒頭 (外の一覧) の語数と条数")
        o10 = (lic / "ACD-1.0.txt").read_text(encoding="utf-8").split(RULE, 1)[-1]
        w10 = (len(o10.split()), len(set(re.findall(r"^  (\d+\.\d+) ", o10, re.M))))
        cl = lic / f"ACD-{ver}-CHANGELIST.md"
        ctext = cl.read_text(encoding="utf-8") if cl.exists() else ""
        sec = ctext.split("\n## 語数の内訳", 1)[1].split("\n## ", 1)[0] if "\n## 語数の内訳" in ctext else ""
        try:
            bundles = word_bundles(sec)
        except ValueError as error:
            errs.append(f"{cl.name} の語数の内訳: {error}")
            bundles = {}
        for ln, line in enumerate(ctext.splitlines(), 1):
            m = re.search(r"\d+\.\d+ の ([\d,]+) 語から " + re.escape(ver) + r" 草案は ([+−-]\d+) 語", line)
            if m and prev:
                add(cl, ln, line, m, [prev[0], title - prev[0]], "前版の語数と差")
            m = re.search(r"1\.0 の ([\d,]+) 語から見ると (\d+) 語(長|短)い", line)
            if m:
                delta = title - w10[0] if m.group(3) == "長" else w10[0] - title
                if delta < 0:
                    errs.append(f"{cl.name}:{ln} の 1.0 との差の向き「{m.group(3)}い」が実測と逆 "
                                "—— 数だけでなく、長い / 短いの向きを人が書き換える")
                else:
                    add(cl, ln, line, m, [w10[0], delta], "1.0 の語数と差")
            m = re.search(r"（([^（）]+?)の (\d+) 束で ([+−-]\d+)）", line)
            if m and bundles:
                names = [n.strip() for n in re.split(r"、|，|,", m.group(1)) if n.strip()]
                try:
                    picked = selected_word_bundles(bundles, names)
                    if int(m.group(2)) != len(picked):
                        raise ValueError(f"名指した束 {len(picked)} 個と申告 {m.group(2)} 個が異なる")
                except ValueError as error:
                    errs.append(f"{cl.name}:{ln} の語数の内訳: {error}")
                else:
                    sites.append({"path": cl, "line": ln, "start": m.start(3), "end": m.end(3), "old": m.group(3),
                                  "new": _fmt(m.group(3), sum(bundles[k] for k in picked)), "what": "名指した束の和"})
            m = re.search(r"([\d,]+) words from the title to \*END OF TERMS\* against 1\.0's ([\d,]+), in (\d+) clauses "
                          r"against (\d+)", line)
            if m:
                add(cl, ln, line, m, [title, w10[0], clauses, w10[1]], "英文の語数と条数")
        # 確定の判断の材料 (1 枚・2026-11-20・50 の依頼): 本文の語数・前文からの語数・変わった条の数を、上と同じ数え方で揃える。
        #   本文 = 第 1 条から END OF TERMS の手前 (ops と同じ)、前文から = PREAMBLE の行から END OF TERMS の手前、変わった条 =
        #   前版と草案で文の違う N.M (空白を潰して比べる)
        pv = re.search(r"ACD-(\d+\.\d+): \d+ words", src_t) if scope == "all" else None
        pvp = lic / f"ACD-{pv.group(1)}.txt" if pv else None
        if pvp and pvp.exists():
            pbody = pvp.read_text(encoding="utf-8").split(RULE, 1)[-1]

            def _seg(b, start_rx):
                e, s = b.find("END OF TERMS"), re.search(start_rx, b, re.M)
                return len(b[s.start():e].split()) if s and e > 0 else -1
            p_ops, p_pre, d_pre = _seg(pbody, r"^1\.\s"), _seg(pbody, r"^PREAMBLE"), _seg(body, r"^PREAMBLE")

            def _cl(b):
                out, cur = {}, None
                for l in b.splitlines():
                    mm = re.match(r"^  (\d+\.\d+) ", l)
                    if mm:
                        cur = mm.group(1); out[cur] = []
                    elif re.match(r"^\d+\. ", l) or "END OF TERMS" in l:
                        cur = None
                    if cur:
                        out[cur].append(l)
                return {k: " ".join(" ".join(v).split()) for k, v in out.items()}
            pc, dc = _cl(pbody), _cl(body)
            changed = sum(1 for k in set(pc) | set(dc) if pc.get(k) != dc.get(k))
            lines = ctext.splitlines()
            a0 = next((i for i, l in enumerate(lines) if l.startswith("### 確定の判断の材料")), None)
            if a0 is not None:
                for ln in range(a0 + 1, len(lines)):
                    line = lines[ln]
                    if line.startswith("### ") or line.startswith("## "):
                        break
                    for rx, vals, what in (
                            (r"の ([\d,]+) 語 → [\d.]+ の ([\d,]+) 語（([+−-]\d+)）", [p_ops, ops, ops - p_ops], "確定の判断の材料: 本文の語数"),
                            (r"END OF TERMS\*? まで ([\d,]+) → ([\d,]+)（([+−-]\d+)）", [p_pre, d_pre, d_pre - p_pre], "確定の判断の材料: 前文からの語数"),
                            (r"変わった (\d+)/(\d+) 条", [changed, len(set(pc) | set(dc))], "確定の判断の材料: 変わった条の数"),
                            (r"\d+\.\d+ からの (\d+) 条の変化", [changed], "確定の判断の材料: 変わった条の数"),
                            (r"長さは \d+\.\d+ から ([+−-]\d+) 語", [d_pre - p_pre], "確定の判断の材料: 前文からの差"),
                            (r"B3 は上の ([+−-]\d+)", [d_pre - p_pre], "確定の判断の材料: 前文からの差")):
                        for m in re.finditer(rx, line):
                            add(cl, ln + 1, line, m, vals, what)
    # 入口の文の長さ (平均・45 語超の割合・最長・中央値) (2026-12-13・Claude Duet の #8838 の文・統合とドシエの賛成): 語数と同じく
    #   採用のたびに動くので、場所を同じ一覧に入れて 460 (x) が照らし sync_stated_counts --apply が書き直す (比べの語は人が書く)
    from _lib_clarity_sites import clarity_sites
    cs, ce = clarity_sites(lic, skip)
    return sites + cs, errs + ce


def apply_sites(sites: list[dict]) -> int:
    """全対象の old を確かめてから new を書く (同じ行の中は右から)。書き換えた場所の数を返す。"""
    by_file: dict = {}
    for s in sites:
        if s["old"] != s["new"]:
            by_file.setdefault(s["path"], []).append(s)
    prepared = {}
    for path, ss in by_file.items():
        # file 全体の位置で持つ場所 ("abs") は先に後ろから、行の中の位置で持つ場所はその後に
        text = path.read_text(encoding="utf-8")
        for s in sorted((s for s in ss if s.get("abs")), key=lambda s: -s["start"]):
            assert text[s["start"]:s["end"]] == s["old"], (path, s)
            text = text[:s["start"]] + s["new"] + text[s["end"]:]
        lines = text.split("\n")
        for s in sorted((s for s in ss if not s.get("abs")), key=lambda s: (s["line"], -s["start"])):
            ln = lines[s["line"] - 1]
            assert ln[s["start"]:s["end"]] == s["old"], (path, s)
            lines[s["line"] - 1] = ln[:s["start"]] + s["new"] + ln[s["end"]:]
        prepared[path] = "\n".join(lines)
    # 後の file の old 不一致や読取り失敗で、先の file だけを更新した状態を残さない。
    for path, text in prepared.items():
        path.write_text(text, encoding="utf-8")
    return sum(len(v) for v in by_file.values())


def draft_length_claims(lic: Path, skip) -> tuple[int, list[str]]:
    """460 (x): 外向きの文書が「いまの草案」の長さとして述べる数を、草案の実測と照らす (場所は length_sites)。

    B3 の見出しと SUBMISSION-MATERIALS の長さの行は現在形で語数と GPL-3.0 との差を述べるが、Check 468 が照らすのは
    草案冒頭の申告だけで、この行は誰も見ていなかった (2026-11-15・1c の T61/T62 の +18 語で 8 箇所が黙って古くなる
    ところだった)。英語の "N words from the title" は読まない —— 498 (j) が CHANGELIST では ADVISORY と決めている。
    返り値: (照らした箇所の数, 誤りの文の list)。直すには `python3 .github/scripts/sync_stated_counts.py --apply`。
    """
    sites, bad = length_sites(lic, skip, "outward")
    bad = [f"(x) {b}" for b in bad]
    for s in sites:
        if s["old"] != s["new"]:
            bad.append(f"(x) {s['path'].name}:{s['line']} の{s['what']} {s['old']} / 草案の実測から {s['new']} "
                       "(sync_stated_counts.py --apply で直る)")
    if not sites and not bad:
        bad.append("(x) 草案の長さを述べる行が 1 つも見つからない (B3 と SUBMISSION-MATERIALS の長さの行の形が"
                   "変わったなら本 face を直すこと —— 無いと黙る gate にしない)")
    return len(sites), bad


def defined_term_uses(clauses: dict) -> tuple[dict, list[str]]:
    """468 (定義語): 一般定義は定義した条の外、局所定義は指定した条で 1 回以上使われること。

    1c の試作は語を外す方向 (T54 の −105 語、T64 の apply) が続き、定義だけが残って使い先の無い語ができうる。
    使われない定義は「何のために在るか」を審査者に問わせ、残った定義が別の読みを生む。定義の形は §1 の
    `"X" means / includes / has the meaning / refers to` と、`In this Dedication, "X"` / `In Section N.M, "X"`。
    一般定義の数え方は 1.0 の §4c と同じ (定義した条を除く・複数形の s を含む)。
    In Section N.M の局所定義は N.M だけを読み、定義が同じ条にあるときは定義の文だけを除く。
    返り値: ({語: 使われた回数}, 誤りの文の list)。同じ語の複数定義はキーに定義条と範囲を付ける。
    定義が 1 つも読めなければ誤り。

    >>> cs = {'3.2': 'In Section 3.1, "the Manager" means the publisher.',
    ...       '3.1': 'The Manager may publish.', '4.1': 'Another Manager is mentioned.'}
    >>> defined_term_uses(cs)
    ({'the Manager': 1}, [])
    >>> cs['3.1'] = 'The publisher may publish.'
    >>> counts, bad = defined_term_uses(cs)
    >>> counts, len(bad)
    ({'the Manager': 0}, 1)
    >>> local = {'3.1': 'In Section 3.1, "Manager" means the holder. The Manager may publish.'}
    >>> defined_term_uses(local)
    ({'Manager': 1}, [])
    >>> local['3.1'] = 'In Section 3.1, "Manager" means a Manager appointed for this purpose.'
    >>> counts, bad = defined_term_uses(local)
    >>> counts, len(bad)
    ({'Manager': 0}, 1)
    >>> local['4.1'] = 'In Section 4.1, "Manager" means the publisher. The Manager may publish.'
    >>> counts, bad = defined_term_uses(local)
    >>> sorted(counts.values()), len(bad), '§3.1' in bad[0]
    ([0, 1], 1, True)
    >>> defined_term_uses({'1.1': '"Work" means the material.', '2.1': 'You may copy the Work.'})
    ({'Work': 1}, [])
    """
    defs = []
    for k, v in clauses.items():
        for m in re.finditer(r'(?:(In this Dedication|In Section (\d+\.\d+)),\s*)?'
                             r'"([^"]+)"\s+(?:means|includes|has the meaning|refers to)\b', v):
            if not m[1] and not re.fullmatch(r"[A-Z][A-Za-z\-]+(?: [A-Z][A-Za-z\-]+)*", m[3]):
                continue
            # 1 つの局所定義を一般定義としても二重登録しない。条番号の点は定義の文を終えない。
            end = re.search(r"\.(?!\d)(?:\s+|$)", v[m.end():])
            defs.append((m[3], k, m[2], m.start(), m.end() + end.end() if end else len(v)))
    uses, bad = {}, []
    for term, k, scope, start, end in defs:
        if scope:
            rest = clauses.get(scope, "")
            if scope == k:
                rest = rest[:start] + " " + rest[end:]
        else:
            rest = " ".join(v for kk, v in clauses.items() if kk != k)
            # 一般定義を §1 の外へ置く既存形では、同じ条の定義より前の使用も数える。
            if not k.startswith("1."):
                rest += " " + clauses[k][:start]
        count = len(re.findall(r"\b" + re.escape(re.sub(r"^[Tt]he ", "", term)) + r"s?\b", rest))
        key = term if sum(t == term for t, *_ in defs) == 1 else f"{term} (§{k}; {scope or 'Dedication'})"
        uses[key] = count
        if scope and scope not in clauses:
            bad.append(f"468 (定義語): §{k} が定義する \"{term}\" の適用範囲 §{scope} が本文に無い")
        elif not count:
            where = f"適用範囲の §{scope} (定義の文を除く)" if scope else "定義の外"
            bad.append(f"468 (定義語): §{k} が定義する \"{term}\" が、{where}で 1 回も使われていない")
    if not defs:
        bad.append("468 (定義語): 草案から定義を 1 つも読めない (定義の形が変わったなら関数を直すこと)")
    return uses, bad


def errata_list_mismatch(pre: str, ver: str, errata: Path) -> list[str]:
    """468i: 草案冒頭の変更一覧と、errata の「N.M 草案で閉じた」の印の両向きの照合。

    順向き (2026-09-28): errata が「この草案で閉じた」とする番号が冒頭の一覧に無い —— E34 が 3 日間載っていなかった。
    冒頭は「a list with entries in it is the whole of the difference」と自分で宣言している。
    逆向き (2026-11-15・9b): 変更の箇条が「(errata E24)」と名乗る番号が、この草案で閉じた印を持たない —— 別の版で閉じた
    番号・存在しない番号・印の付け忘れ。どの変更がどの欠陥を閉じたかの記録が偽になる。「Still open in this draft」の行
    (E6 / E10) は 468e が見るので、逆向きは箇条の区間 (「Changes in this draft」から「This draft:」まで) だけを読む。
    """
    if not errata.exists():
        return []
    listed = set(re.findall(r"\bE\d+\b", pre))
    closed = set()
    from _lib_dossier import errata_text
    for ln in errata_text(errata.parent).splitlines():
        m = re.match(r"\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|", ln)
        if m and closure_matches(re.escape(ver + " 草案で閉じた"), ln):
            closed.add(m.group(1))
    bad = []
    miss = sorted(closed - listed, key=lambda e: int(e[1:]))
    if miss:
        bad.append(f"468i: errata が「{ver} 草案で閉じた」とする {miss} が冒頭の変更一覧に無い (冒頭は一覧が差分のすべてだと宣言している)")
    chg = pre.split("Changes in this draft", 1)[-1].split("This draft:", 1)[0]
    wrong = sorted(set(re.findall(r"\bE\d+\b", " ".join(chg.split()))) - closed, key=lambda e: int(e[1:]))
    if wrong:
        bad.append(f"468i: 変更の箇条が名乗る errata {wrong} が「{ver} 草案で閉じた」の印を持たない "
                   "(別の版で閉じた番号・存在しない番号・印の付け忘れ)")
    return bad


def materials_0d_mismatches(materials: str, clauses: dict) -> tuple[int, list[str]]:
    """468 (§0d): 提出の材料 §0d の「狭めたと読まれうる箇所」の表の 1 列目が述べる草案の状態を、草案の本文と照らす。

    表の行は「§9.2 の第 3 文から *"A"* と *"B"* を外し、*"C"* を足した」「§8.1 は *"derived from"*」の形で草案の今の状態を
    前提にしているが、草案が変わっても何も鳴らなかった (50 の提案・2026-11-15。同じ日に §9.2 の行を 1c の指摘で手で直した)。
    「を外」が続く引用は、その条に無いこと。「を足」が続く引用と「§N.M は」の後の引用は、その条に在ること。条は引用の前の
    最も近い § (「§8.4・§6.4 は」なら両方)。動詞の読めない引用は照らさない (照らした数は返り値に出る)。
    返り値: (照らした引用の数, 誤りの文の list)。表が読めなければ誤り。
    """
    sec = re.search(r"^## 0d\..*?(?=^## |\Z)", materials, re.M | re.S)
    if not sec:
        return 0, ["468 (§0d): SUBMISSION-MATERIALS.md の「## 0d.」の節を読めない"]
    norm = {k: " ".join(v.split()) for k, v in clauses.items()}
    n, bad = 0, []
    for line in sec.group(0).split("\n"):
        if not line.startswith("| ") or line.startswith(("| もの", "| 箇所", "|---")):
            continue
        c0 = re.split(r"(?<!\\)\|", line.strip().strip("|"))[0]
        for m in re.finditer(r'\*"([^"]+)"\*', c0):
            rest = re.sub(r'^(?:\s*(?:と|、|・)\s*\*"[^"]+"\*)+', "", c0[m.end():])
            before = c0[:m.start()]
            if re.match(r"\s*を外", rest):
                want = False
            elif re.match(r"\s*を足", rest):
                want = True
            elif re.search(r"は\s*$", before):
                want = True
            else:
                continue
            cited = re.findall(r"§(\d+(?:\.\d+)*(?:\([^)]*\))?[A-Za-z0-9_]*)", before)
            malformed = [c for c in cited if not re.fullmatch(r"\d+\.\d+(?:\([a-z]\))?", c)]
            if malformed:
                bad.append(f"468 (§0d): 材料 §0d の条番号の形を読めない: {malformed}")
                continue
            grp = re.search(r"((?:§\d+\.\d+(?:\([a-z]\))?[・、 ]*)+)[^§]*$", before)
            keys = re.findall(r"§(\d+\.\d+)", grp.group(1)) if grp else []
            if want and re.search(r"は\s*$", before):
                keys = re.findall(r"§(\d+\.\d+)", re.search(r"((?:§\d+\.\d+[・、 ]*)+)は\s*$", before).group(1)) if re.search(r"((?:§\d+\.\d+[・、 ]*)+)は\s*$", before) else keys[-1:]
            else:
                keys = keys[-1:]
            if not keys:
                bad.append(f"468 (§0d): 材料 §0d の引用 *\"{m.group(1)}\"* の条番号を読めない")
            for k in keys:
                n += 1
                if k not in norm:
                    bad.append(f"468 (§0d): 材料 §0d が参照する §{k} は提出対象の本文に無い")
                    continue
                if (m.group(1) in norm.get(k, "")) != want:
                    bad.append(f"468 (§0d): 材料 §0d の表が §{k} に *\"{m.group(1)}\"* が{'在る' if want else '無い'}と前提にしているが、"
                               f"提出対象の本文では{'無い' if want else '在る'} (提出対象を替えたなら表の行を読み直す)")
    if not n:
        bad.append("468 (§0d): 材料 §0d の表から、条番号と在否を照合できる引用を1件も読めない")
    return n, bad


def draft_has_changes(draft_text: str) -> bool:
    """作業中の草案の冒頭の変更一覧に、要約の行 (「ACD-N.M: N words, … This draft: …」) 以外の箇条が在るか。

    版を確定した直後の新しい草案は変更が 0 件で、一覧は要約の 1 行だけになる (2026-11-15 の確定の試走)。その状態で
    「主表を読めない」(468x)・「語数の内訳を読めない」(498 (k)) を RED にすると、確定の日の CI が理由なく止まる。
    """
    pre = draft_text.split(RULE, 1)[0]
    chg = pre.split("Changes in this draft", 1)[-1].split("Still open", 1)[0]
    return bool(re.search(r"\n    \* (?!ACD-\d+\.\d+: )", chg))


def stale_draft_quotes(root: Path) -> list[tuple[str, str, str]]:
    """Check 470 の問いの引用の枝 (ADVISORY) の本体: 法律家と実務家への問い・作業中の版の逐条リファレンス・§19 (一意に定める記録) が
    引く草案の文の断片 (5 語以上) のうち、いまの草案に逐語で無く、どれかの ACD の本文と 5 語の連なりを 4 割以上共有するもの
    (= ACD の文の引用で、外の法源や発言の引用ではない)。段落のその引用の前後が旧版・試作の前・発言者と日付を名乗れば除く。
    表の行は 1 行ずつを段落として読む。返り値: [(ファイル名, 段落の頭 60 字, 断片)] —— list_open_items が段落の頭 (§19 の行の
    "- §x.y") から帯の人を決める (2026-11-20 に Check 470 から移した)。"""
    lic = root / "LICENSES"

    def n(s):
        return re.sub(r"\s+", " ", s).lower().strip(" .,;:")

    def g(s):
        w = re.findall(r"[a-z0-9']+", s.lower())
        return {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}
    drs = sorted(lic.glob("ACD-1.[1-9]-DRAFT.txt"), key=lambda p: "HAS BEEN FROZEN" in p.read_text(encoding="utf-8").split("\n", 1)[0])
    d = n(drs[0].read_text(encoding="utf-8").split(RULE, 1)[-1]) if drs else ""
    # 問いは提出対象の条を引くので、提出対象の本文に逐語で在る文も古い文ではない (2026-11-24: 1.5 草案が全文を書き直した日に、
    #   1.4 を引く問いが全部「いまの草案に無い」と出た)
    from _lib_dossier import submission_target_version
    tv = submission_target_version(lic)
    tp = lic / f"ACD-{tv}.txt"
    # 「前の版」の印は提出対象より前の版 (2026-11-29・d7): 決め打ちの `1\.[0-3]` は提出対象が 1.4 のいまは正しいが、提出対象を替えた日に
    #   古くなる (472b は提出対象 1.0 の時代の `1\.[1-9]` のまま残り、1.4 へ替えた後に向きが逆になって週次 probe で SURVIVED した)
    older = "".join(str(i) for i in range(int(tv.split(".")[1]))) or "x"
    d += " " + (n(tp.read_text(encoding="utf-8")) if tp.exists() else "")
    G = g(" ".join(n(p.read_text(encoding="utf-8")) for p in sorted(lic.glob("ACD-1.*.txt"))))
    cref = [p.name for p in sorted(lic.glob("ACD-1.[1-9]-CLAUSE-REFERENCE-DRAFT.md"))
            if not (lic / p.name.replace("-CLAUSE-REFERENCE-DRAFT.md", ".txt")).exists()]
    uniq = [p.name for p in sorted(lic.glob("ACD-1.[1-9]-UNIQUE-READING.md"))
            if not (lic / p.name.replace("-UNIQUE-READING.md", ".txt")).exists()]
    out = []
    # 質問集は分冊しうる (QUESTIONS-FOR-COUNSEL-*.md・2026-11-30): 名で 1 冊だけを読むと、分けた冊の古い草案の引用が黙って外れる
    qfc = [p.name for p in sorted(lic.glob("QUESTIONS-FOR-COUNSEL*.md"))]
    for f in qfc + ["QUESTIONS-FOR-PRACTITIONERS.md"] + cref + uniq:
        qt = (lic / f).read_text(encoding="utf-8") if (lic / f).exists() else ""
        paras = [x for b in re.split(r"\n\s*\n", qt) for x in (b.split("\n") if b.lstrip().startswith(("|", "- §")) else [b])]
        for para in paras:
            fl = " ".join(para.split())
            # §19 の行で、試作が本文に入った行 (「試作 Tnn で入った」) の「別の読み」の欄は、試作の前の文を引くのが本旨なので除く
            #   (2026-11-20: 行を 1 つずつ段落として読むようにしたら、閉じた試作の行の別の読みが古い文として出た)
            alt_end = fl.find(" | ", fl.find("別の読み")) if fl.startswith("- §") and re.search(r"試作 T\d+ で入った", fl) else -1
            for m in re.finditer(r'\*"([^"]{12,})"\*', fl):
                if 0 <= m.start() < alt_end:
                    continue
                if re.search(r"(?<![\d.§])(?:ACD-)?1\.[" + older + r"](?![\d])|earlier version|T\d+ ?(?:の前|より前)|before T\d+|as adopted on"
                             r"|氏 \d{4}-\d{2}", fl[:m.start()] + fl[m.end():m.end() + 40]):
                    continue
                # §19 の行の「根拠:」の後の引用は、定義から作業中の草案の文 (2026-12-09・ドシエの依頼): 試作で入って後の採用で消えた語は
                #   凍結した版のどれにも無いので、「ACD の文の引用か」の 4 割の照らしで外れ、議題 104 の採用で語が消えた 3 行 (§10.2 T228・
                #   §6.1 T235・§1.12 T282) が素通りした。根拠の引用は 4 割の照らしを外して照らす。「改まった」の注の行 (歴史の行) は除く
                basis = f in uniq and fl.startswith("- §") and 0 <= fl.find("根拠") < m.start() and "改まった" not in fl
                for fr in re.split(r"\s*(?:…|\.\.\.)\s*", m.group(1)):
                    nf, gs = n(fr), g(fr)
                    if len(fr.split()) >= 5 and nf not in d and gs and (basis or len(gs & G) >= 0.4 * len(gs)):
                        out.append((f, fl[:60], fr))
    return out


def merge_adjacent_markers_self_test() -> list[str]:
    """隣り合う 2 つの案内の行 (議題 107 / 127 の ITEMS-<x>) と、空行を挟んだ 2 つの行が、分ける前の一覧と同じ文に戻るか (2026-12-17)。"""
    from tempfile import TemporaryDirectory
    items_a = "   9.5-1. A.\n\n   9.5-2. B."
    items_b = "   9.6-1. C.\n\n   9.6-2. D."
    whole = f"HEAD\n\n{items_a}\n\n{items_b}\n\n   9.6-3. E.\n"
    errs = []
    with TemporaryDirectory(prefix="acd-merge-adj-") as d:
        lic = Path(d)
        (lic / "CHANGES-ACD-9.6-ITEMS-9.5.txt").write_text(f"T\n\n  About.\n\n{items_a}\n", encoding="utf-8")
        (lic / "CHANGES-ACD-9.6-ITEMS-9.6.txt").write_text(f"T\n\n  About.\n\n{items_b}\n", encoding="utf-8")
        mk_a = "  (Items 9.5-1 to 9.5-2 are in LICENSES/CHANGES-ACD-9.6-ITEMS-9.5.txt.)"
        mk_b = "  (Items 9.6-1 to 9.6-2 are in LICENSES/CHANGES-ACD-9.6-ITEMS-9.6.txt.)"
        for label, sep in (("空行あり", "\n\n"), ("隣り合う", "\n")):
            ch = lic / "CHANGES-ACD-9.6.txt"
            ch.write_text(f"HEAD\n\n{mk_a}{sep}{mk_b}\n\n   9.6-3. E.\n", encoding="utf-8")
            if merge_from_lists(ch) != whole:
                errs.append(f"merge-adjacent self-test: {label} の 2 つの案内の行が分ける前の一覧に戻らない")
    return errs


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.parse_args()
    errors, count = changelist_cost_self_test()
    adj = merge_adjacent_markers_self_test()
    errors, count = errors + adj, count + 1
    for error in errors:
        print(error)
    print(f"changelist cost self-test: {count - len(errors)} passed / {count}")
    raise SystemExit(bool(errors))

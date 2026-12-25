#!/usr/bin/env python3
"""index_received_items.py — 来た issue と PR の全部を「波」に分け、波ごとの数の表と、どの波にも入らない番号 (漏れ) を出す。

2026-12-24 のオーナーの依頼「IssueとPR消化を終え、その上で全Issueと全PRの集大成の1.7草案や1.7試案の作成を」と、議題 157 (5 / 0 / 0・甲)
の集大成の索引の、数の側。1 行 1 件にすると 14,784 行 (12-24 の PR 12,080・issue 2,704) で冊に置けないので、冊の索引は波ごとの行にし、
1 件ずつの対応はこの道具が GitHub から作り直す (冊に置かない)。

- **波**: branch の頭 (PR) か題の頭 (issue) で決める。分け方の表は下の `WAVES` (順に当て、最初に合った波)。
  外から来た材料 (Codex・ChatGPT・Hermes・Claude Duet・review の波) は波ごとに、5 人と前の 5 人の増分・サイトの増分・依存の更新は
  それぞれ 1 つの波にまとめる。
- **漏れ**: どの波にも入らない番号。0 でなければ、分け方の表に行を足すか、その番号の出どころを確かめる (黙って「その他」に入れない)。
- **行き先** は、1 件ずつの一覧 (`--items`) が持つ (2026-12-25・議題 179・統合の注文「全 issue と全 PR の行き先」)。字から機械で引くだけで、
  読んだ結果ではない。引き方は 5 段: 自分の PR が merge された／merge された PR が同じ issue を閉じたか、本文の「束ねた PR」の列に番号を
  持つ (束で入った)／main の commit に同じ題が在るか、試案の置き場に同じ記号 (S198・DUO-101-248 の形) の記録が在る／閉じの最後のコメントの型／どれも無い (「記録が無い」と出し、黙って決めない)。採った組は `--adopted <tsv>`
  (出どころ・番号・… の列。本文の役の一覧) を渡したときだけ付く。「1.8 の材料」と「記録だけ」は機械で分けられないので 1 つにまとめる。

入力は `gh pr list / gh issue list --state all --json …` の出力 (json)。`--fetch <dir>` は gh で取って <dir> に置く (網・Mac だけ)。
CI は gh の認証を持たないので、CI が回すのは `--self-test` (分け方の対照) だけ。

使い方:
  python3 .github/scripts/index_received_items.py --fetch <dir>              # prs.json と issues.json を取る (約 1 分)
  python3 .github/scripts/index_received_items.py <dir>                      # 波ごとの表 (markdown) と漏れを出す
  python3 .github/scripts/index_received_items.py <dir> --items <out.tsv>    # 1 件ずつの一覧 (番号・種類・作成した者・波・状態・行き先・入った PR・採った組) も書く
        [--comments]        # 行き先の引けない閉じた件の、最後のコメントも取る (網・GraphQL・<dir>/last-comments.json に貯める)
        [--adopted <tsv>]   # 採った組の一覧 (出どころ<TAB>番号<TAB>組<TAB>採否…) を PR の番号に当てる
  python3 .github/scripts/index_received_items.py --destinations <dir> <波の名の一部> [...]   # merge されずに閉じた PR の行き先の表 (網・Mac だけ)
  python3 .github/scripts/index_received_items.py --delta <古い dir> <新しい dir>              # 2 つの取得の間に増えた件 (波ごと)
  python3 .github/scripts/index_received_items.py --self-test
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO = "yutapr0117-design/portfolio"
# (波の名, 出した者, PR の branch の型, issue の題の型)。順に当て、最初に合った波。型が None の欄はその種類に当てない。
WAVES: list[tuple[str, str, str | None, str | None]] = [
    ("Codex 1.7 参照移行 R", "OpenAI Codex", None, r"(?:\[Codex\] )?ACD 1\.7 参照移行"),
    ("Codex 1.7 変更追跡 J", "OpenAI Codex", None, r"(?:\[Codex\] )?ACD 1\.7 変更追跡"),
    ("Codex 1.7 事例比較 F", "OpenAI Codex", None, r"(?:\[Codex\] )?ACD 1\.7 事例比較"),
    ("Codex 1.7 の issue (題に [Codex] ACD 1.7)", "OpenAI Codex", None, r"\[Codex\] ACD 1\.7"),
    ("Codex 1.7 局所照合 (reword-probe)", "OpenAI Codex", r"acd17/reword-probe", r"ACD 1\.7 言換検証 V\d+（局所照合）|ACD 1\.7 局所照合"),
    ("Codex 1.7 言換検証 (reword)", "OpenAI Codex", r"acd17/reword", r"ACD 1\.7 言換検証"),
    ("Codex 1.7 射程照合 (scope)", "OpenAI Codex", r"acd17/scope", r"ACD 1\.7 射程照合"),
    ("Codex 1.7 のほかの照合 (acd17/*)", "OpenAI Codex", r"acd17/", r"ACD 1\.7 "),
    ("Codex のほかの PR (codex/*)", "OpenAI Codex", r"codex/", r"\[Codex\]"),
    ("1.6 の法的な読み (acd16-*)", "外の AI", r"acd16", r"\[?ACD 1\.6\]? "),
    ("ChatGPT の提案 (chatgpt/*)", "ChatGPT", r"chatgpt", r"\[ChatGPT\]"),
    ("審査の前例の読み (review/*)", "外の AI", r"review/", None),
    ("品質・監査・承認の読み (acd-quality*・acd-audit・acd-approval*・faq-*)", "外の AI", r"acd-quality|acd-audit|acd-approval|faq-", None),
    ("道具と冊の直し (2026-11-30〜12-02・英語の題・10 本ずつの 16 組)", "外の AI",
     r"(?:osd-review|review-evidence|descriptor-faq|reviewers-dec01[a-z]?|reproduce-acd|patent-census|lexical-evidence|clause-review|safe-renumber|"
     r"redline-review|draft-review|review-record|counsel-questions|practitioner-review|precedent-record|record-clauses)-", None),
    ("ACD の読みと直し (acd/*・acd-*)", "外の AI", r"acd[-/]", r"docs\(acd\)|ACD"),
    ("Hermes", "Hermes", r"hermes/", r"\[Hermes作成\]"),
    ("Muse", "Muse", r"muse/|meetup/", r"\[Muse\]"),
    ("Claude Duet", "Claude Duet", r"claude/duet|claude/project-thread", r"\[Claude Duet\]"),
    ("依存の更新 (dependabot)", "dependabot", r"dependabot/", None),
    ("合議の議題 (issue)", "5 人", None, r"\[?議題"),
    ("法域の写しの頼み (issue)", "外の AI", None, r"[^:：]{1,16}法[:：] jurisdictions"),
    ("道具が立てた issue (週次の mutation-probe)", "CI", None, r"週次 mutation-probe"),
    ("5 人の持ち越しと道具の不具合 (issue)", "5 人", None, r"道具の不具合|持ち越し"),
    ("サイトと検査の増分 (2026-08-24 の ACD より前の型)", "Claude (orchestrated)",
     r"(?:check|probe|test|refactor|audit|chore|feat|fix|perf|ci|a11y|seo|style|build)[-/]", None),
    ("5 人と前の 5 人の増分 (役の名・docs・licenses・claude/*)", "Claude (5 人)",
     r"(?:docs|licenses?|claude|integ|[0-9a-f]{2,6}|bundle|update|snapshot|baseline|dossier|dig|honbun|handoff|playwright-baseline|checks|freeze|open|adopt|trial17)[-/]", None),
]


SITE_WAVE = "サイトと検査の増分 (2026-08-24 の ACD より前の型)"
ACD_START = "2026-08-24"  # ACD-1.0 を置いた日。これより前の PR は全部サイトと検査の増分


# codex/acd17-<型> の型 → 波の名 (2026-12-24: 型が 48 に増え、1 つの波「照合と試案」に 1,229 本をまとめていた)。表に無い型は「ほかの型」
CODEX_KINDS = {
    "routes": "参照移行 R", "carry": "変更追跡 J", "facts": "事例比較 F", "joint": "併読 W", "lineage": "三版比較 Y", "ledger-context": "台帳の文脈 K",
    "doccheck": "説明照合 D", "contrast": "対照案", "trim": "短縮案", "migrate": "照合移行 M", "ledger-pair": "台帳照合 L", "reading": "読解案",
    "effects": "反例検査 E", "recast": "英文再構成", "check": "境界テスト B", "test": "境界テスト B", "proof": "審査検証", "compact": "短縮の検証",
    # 2026-12-24 の午前に出た型 (題の記号のまま): 型の後ろに数字が直に続く名 (ax494-128・xr0000) も同じ型に入れる
    "ax": "適用と許諾の軸 AX", "xr": "同じ条の二案 XR", "cq": "長文の測り直し CQ", "qz": "根拠の引用の組 QZ", "alt": "別案 ALT", "duo": "二条の組 DUO",
    "gapx": "近いライセンスとの差 GAPX",
}


def codex_wave(branch: str) -> str:
    """codex/acd17-<型>… の波の名。型は表の鍵のうち最も長く合うもの。codex/acd17-<数字> は初回の試案。

    >>> codex_wave("codex/acd17-ledger-context-k079"), codex_wave("codex/acd17-carry-jh174-873dfe7"), codex_wave("codex/acd17-055-x")
    ('Codex 1.7 台帳の文脈 K', 'Codex 1.7 変更追跡 J', 'Codex 1.7 試案 (初回)')
    >>> codex_wave("codex/acd17-axgrid"), codex_wave("claude/x"), codex_wave("codex/acd17-ax494-128"), codex_wave("codex/acd17-alt-094-501")
    ('Codex 1.7 ほかの型 (codex/acd17-*)', '', 'Codex 1.7 適用と許諾の軸 AX', 'Codex 1.7 別案 ALT')
    """
    m = re.match(r"codex/acd17(?:-(.*))?$", branch)
    if not m:
        return ""
    rest = m.group(1) or ""
    if not rest or rest[0].isdigit():
        return "Codex 1.7 試案 (初回)"
    hit = max((k for k in CODEX_KINDS if rest == k or rest.startswith(k + "-") or re.match(re.escape(k) + r"\d", rest)), key=len, default=None)
    return f"Codex 1.7 {CODEX_KINDS[hit]}" if hit else "Codex 1.7 ほかの型 (codex/acd17-*)"


def wave_of(kind: str, branch: str, title: str) -> str:
    """1 件の波の名。どの波にも入らなければ ''。

    >>> wave_of("pr", "codex/acd17-routes-r012", "x"), wave_of("pr", "acd17/reword-probe-v418-979e46b", "x")
    ('Codex 1.7 参照移行 R', 'Codex 1.7 局所照合 (reword-probe)')
    >>> wave_of("pr", "acd17/reword-v110-da6c253", "x"), wave_of("issue", "", "ACD 1.7 射程照合 S012｜…")
    ('Codex 1.7 言換検証 (reword)', 'Codex 1.7 射程照合 (scope)')
    >>> wave_of("pr", "b4c/census-small-reference-1224", "feat(census): …"), wave_of("pr", "fix/pomodoro-reset-silent", "fix(pomodoro)")
    ('5 人と前の 5 人の増分 (役の名・docs・licenses・claude/*)', 'サイトと検査の増分 (2026-08-24 の ACD より前の型)')
    >>> wave_of("pr", "claude/duet-examples-applied-version-2217", "[Claude Duet] …"), wave_of("pr", "claude/bb-errata-e52", "docs")
    ('Claude Duet', '5 人と前の 5 人の増分 (役の名・docs・licenses・claude/*)')
    >>> wave_of("issue", "", "[議題 152] …"), wave_of("issue", "", "何でもない題"), wave_of("pr", "zzzzzzzz", "x")
    ('合議の議題 (issue)', '', '')
    """
    if kind == "pr" and codex_wave(branch):
        return codex_wave(branch)
    for name, _who, branch_re, title_re in WAVES:
        pattern = branch_re if kind == "pr" else title_re
        if pattern and re.match(pattern, branch if kind == "pr" else title):
            return name
    return ""


def ranges(numbers: list[int], limit: int = 6) -> str:
    """番号の集まりを範囲の字にする (多ければ頭と末だけ)。

    >>> ranges([5, 1, 2, 3, 9]), ranges([])
    ('1–3・5・9', '—')
    >>> ranges(list(range(1, 40, 2)))
    '1・3・5 … 35・37・39（20 個の範囲）'
    """
    if not numbers:
        return "—"
    out, start, prev = [], None, None
    for n in sorted(numbers):
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            out.append((start, prev))
            start = prev = n
    out.append((start, prev))
    text = [f"{a}" if a == b else f"{a}–{b}" for a, b in out]
    return "・".join(text) if len(text) <= limit else "・".join(text[:3]) + " … " + "・".join(text[-3:]) + f"（{len(text)} 個の範囲）"


def index(prs: list[dict], issues: list[dict]) -> tuple[dict[str, dict], list[tuple[str, int, str]]]:
    """波ごとの数と、どの波にも入らない (種類, 番号, branch か題)。

    >>> w, miss = index([{"number": 3, "headRefName": "acd17/scope-s001", "title": "t", "state": "CLOSED", "createdAt": "2026-12-23T01:00:00Z"},
    ...                  {"number": 9, "headRefName": "zzzzzzzz", "title": "t", "state": "OPEN", "createdAt": "2026-12-24T01:00:00Z"}],
    ...                 [{"number": 4, "title": "ACD 1.7 射程照合 S001｜x", "state": "OPEN", "createdAt": "2026-12-23T00:59:00Z"}])
    >>> w["Codex 1.7 射程照合 (scope)"]["pr"], w["Codex 1.7 射程照合 (scope)"]["issue"], miss
    ({'MERGED': 0, 'CLOSED': 1, 'OPEN': 0}, {'CLOSED': 0, 'OPEN': 1}, [('pr', 9, 'zzzzzzzz')])
    """
    blank = lambda who: {"who": who, "pr": {"MERGED": 0, "CLOSED": 0, "OPEN": 0}, "issue": {"CLOSED": 0, "OPEN": 0}, "numbers": [], "dates": []}
    waves = {name: blank(who) for name, who, _b, _t in WAVES}
    miss = []
    for kind, items in (("pr", prs), ("issue", issues)):
        for it in items:
            name = wave_of(kind, it.get("headRefName", ""), it.get("title", ""))
            if not name and kind == "pr" and it["createdAt"][:10] < ACD_START:
                name = SITE_WAVE  # ACD の前の PR は、branch の型が決まっていなかった (機能の名で切っていた) —— 日付で分ける
            if not name:
                miss.append((kind, it["number"], (it.get("headRefName") or it.get("title", ""))[:60]))
                continue
            w = waves.setdefault(name, blank("OpenAI Codex"))  # codex_wave の名は表に無い (型から作る)
            w[kind][it["state"]] = w[kind].get(it["state"], 0) + 1
            w["numbers"].append(it["number"])
            w["dates"].append(it["createdAt"][:10])
    return waves, miss


def table(waves: dict[str, dict]) -> str:
    """冊の索引の表 (行き先の欄は空 —— 統合・本文・ドシエが書く)。"""
    rows = ["| 波 | 出した者 | 期間 | PR（merged / closed / open） | issue（closed / open） | 番号の範囲 | 束の PR・行き先 |",
            "| :-- | :-- | :-- | :-- | :-- | :-- | :-- |"]
    for name, w in waves.items():
        if not w["numbers"]:
            continue
        p, i = w["pr"], w["issue"]
        rows.append(f"| {name} | {w['who']} | {min(w['dates'])}〜{max(w['dates'])} | {sum(p.values())}（{p['MERGED']} / {p['CLOSED']} / {p['OPEN']}） | "
                    f"{sum(i.values())}（{i['CLOSED']} / {i['OPEN']}） | {ranges(w['numbers'])} |  |")
    return "\n".join(rows)


def delta(old: dict[str, dict], new: dict[str, dict]) -> list[str]:
    """2 つの取得の間に増えた件を、波ごとの行で (締めの後に来た分を冊に足すための口)。増えていない波は出さない。

    >>> blank = lambda pr, issue: {"pr": {"MERGED": 0, "CLOSED": 0, "OPEN": pr}, "issue": {"CLOSED": 0, "OPEN": issue}}
    >>> delta({"A": blank(3, 1), "B": blank(2, 0)}, {"A": blank(5, 1), "B": blank(2, 0), "C": blank(1, 4)})
    ['| A | +2 | +0 |', '| C | +1 | +4 |']
    """
    out = []
    for name, w in new.items():
        o = old.get(name, {"pr": {}, "issue": {}})
        dp = sum(w["pr"].values()) - sum(o["pr"].values())
        di = sum(w["issue"].values()) - sum(o["issue"].values())
        if dp or di:
            out.append(f"| {name} | +{dp} | +{di} |")
    return out


# merge されずに閉じた PR の、閉じたときの最後のコメントの字の型 (順に当て、最初に合った型)。「merge されなかった = 採られなかった」ではない
#   (ドシエの指摘・2026-12-24): 束で受けた・台帳の行に取り込んだ・議題へ送った、を閉じのコメントが書いている
DESTINATIONS: list[tuple[str, str]] = [
    # 狭い型を先に当てる: 「台帳の行に取り込んだ」は「取り込んだ」の字も持つので、台帳を main より前に置く (doctest が順の偏りを見つけた)
    ("台帳・冊の行に取り込んだ", r"台帳|行に取り込|出所の番号|LH-\d+"),
    ("束か別の PR で main に入った", r"採ったので|束|に入りました|に入った|で main に|cherry-pick|載せ直し|取り込みました|取り込んだ|取り込み、|引き取|merge された|に載せた"
                                     r"|本まとめた|作者のまま|[Cc]arried into #|commits were appli|merge 済み|main で|landed on main|[Cc]losed in favou?r of #|[Ss]uperseded|relanded|adopted there"),
    ("材料として受けた", r"材料として"),
    ("隙でない・既に在る", r"隙でない|既に在|既に同じ|もう在|重複|同じ形|already"),
    ("採らない (理由つき)", r"採らない|採りません|退け|見送"),
    ("要らなくなった (依存の更新)", r"updatable in another way|no longer updatable|up-to-date now"),
    ("issue・議題へ送った", r"議題 \d+|issue \d+|#\d+ で"),
]


def destination(comment: str) -> str:
    """閉じのコメントの字から、行き先の型。字の当てであって、読んだ結果ではない。

    >>> destination("採掘の束 PR 6567 で main に入りました。"), destination("台帳の LH-93 の出所の欄に取り込んだ")
    ('束か別の PR で main に入った', '台帳・冊の行に取り込んだ')
    >>> destination("Closed in favour of #4520 (the body-text owner's decision)"), destination("隙でない・2.5(a)")
    ('束か別の PR で main に入った', '隙でない・既に在る')
    >>> destination(""), destination("Thanks.")
    ('コメントなし', '型に当たらない')
    """
    for name, pattern in DESTINATIONS:
        if re.search(pattern, comment):
            return name
    return "型に当たらない" if comment.strip() else "コメントなし"


def last_comments(numbers: list[int], cache: dict[int, str]) -> dict[int, str]:
    """PR の最後のコメントを gh の GraphQL で 40 本ずつ取る (cache に在る番号は取らない)。網が要る。"""
    need = sorted(n for n in numbers if n not in cache)
    owner, name = REPO.split("/")
    for i in range(0, len(need), 40):
        chunk = need[i:i + 40]
        fields = " ".join(f"p{n}: pullRequest(number: {n}) {{ comments(last: 1) {{ nodes {{ body }} }} }}" for n in chunk)
        cp = subprocess.run(["gh", "api", "graphql", "-f", f'query=query {{ repository(owner: "{owner}", name: "{name}") {{ {fields} }} }}'],
                            capture_output=True, text=True)
        if cp.returncode != 0:
            raise SystemExit(f"STOP: gh が落ちた: {cp.stderr.strip()[:200]}")
        data = json.loads(cp.stdout)["data"]["repository"]
        for n in chunk:
            nodes = (data.get(f"p{n}") or {}).get("comments", {}).get("nodes", [])
            cache[n] = nodes[0]["body"] if nodes else ""
    return cache


def destinations_table(src: Path, wanted: list[str]) -> str:
    """名に wanted のどれかを含む波の、merge されずに閉じた PR を、最後のコメントの型で数えた表。コメントは <src>/last-comments.json に置く。"""
    prs = json.loads((src / "prs.json").read_text(encoding="utf-8"))
    cache_path = src / "last-comments.json"
    cache = {int(k): v for k, v in json.loads(cache_path.read_text(encoding="utf-8")).items()} if cache_path.exists() else {}
    by_wave: dict[str, list[int]] = {}
    for p in prs:
        wave = wave_of("pr", p.get("headRefName", ""), p.get("title", ""))
        if p["state"] == "CLOSED" and any(w in wave for w in wanted):
            by_wave.setdefault(wave, []).append(p["number"])
    last_comments([n for ns in by_wave.values() for n in ns], cache)
    cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    cols = [name for name, _p in DESTINATIONS] + ["型に当たらない", "コメントなし"]
    rows = ["| 波 | 閉じた PR | " + " | ".join(cols) + " |", "| :-- | --: | " + " | ".join("--:" for _c in cols) + " |"]
    total = dict.fromkeys(cols, 0)
    for wave, ns in by_wave.items():
        count = {c: 0 for c in cols}
        for n in ns:
            count[destination(cache[n])] += 1
        for c in cols:
            total[c] += count[c]
        rows.append(f"| {wave} | {len(ns)} | " + " | ".join(str(count[c]) for c in cols) + " |")
    rows.append(f"| **計** | {sum(len(ns) for ns in by_wave.values())} | " + " | ".join(str(total[c]) for c in cols) + " |")
    return "\n".join(rows)


CLOSES = re.compile(r"(?i)\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*:?\s+#(\d+)")
BUNDLED = re.compile(r"束ねた PR[^\[\]\n]{0,40}\[([\d, #]+)\]")


SIGN = re.compile(r"\b([A-Z]{1,8}(?:17R?)?[ -]?\d{2,4}(?:-\d{1,4})?)\b")


def sign(title: str) -> str:
    """題の「ACD 1.7 …」の後の記号 (空白とハイフンを外して小文字に)。無ければ ''。

    >>> sign("ACD 1.7 射程照合 S198｜§10.6 管理者"), sign("[Codex] ACD 1.7 CQ17R 0024｜x"), sign("test(trials): ACD 1.7 DUO-101-248｜x"), sign("ACD 1.7 短縮案｜§2.1 x")
    ('s198', 'cq17r0024', 'duo101248', '')
    """
    m = re.search(r"ACD 1\.7 ([^｜|]*)", title)
    m = SIGN.search(m[1]) if m else None
    return re.sub(r"[ -]", "", m[1]).lower() if m else ""


def on_main(root: Path) -> tuple[set[str], set[str]]:
    """(main の commit の題, 試案の置き場の file に出る記号)。いまの checkout から読む (網は要らない)。"""
    log = subprocess.run(["git", "log", "--format=%s"], cwd=root, capture_output=True, text=True).stdout
    signs = set()
    for p in sorted((root / "docs" / "architecture" / "acd-1.7-trials").rglob("*")):
        if p.is_file() and p.suffix in (".md", ".tsv", ".json") and p.name != "INDEX-RECEIVED.md":
            signs |= {re.sub(r"[ -]", "", x).lower() for x in SIGN.findall(p.stem + "\n" + p.read_text(encoding="utf-8", errors="replace"))}
    return set(log.splitlines()), signs


def trace(prs: list[dict], issues: list[dict], comments: dict[int, str], main: tuple[set[str], set[str]] = (set(), set())) -> dict[tuple[str, int], tuple[str, str]]:
    """1 件ずつの (行き先, 入った PR の番号)。鍵は (種類, 番号)。

    >>> P = lambda n, state, body="": {"number": n, "state": state, "body": body}
    >>> got = trace([P(10, "CLOSED", "Closes #9"), P(12, "CLOSED", "Fixes #11"), P(20, "MERGED", "Closes #9\\nCloses #30"), P(21, "MERGED", "束ねた PR 1 本: [13]"),
    ...              P(13, "CLOSED"), P(14, "CLOSED"), P(15, "OPEN", "Closes #16"), P(17, "CLOSED")], [P(9, "CLOSED"), P(11, "CLOSED"), P(16, "OPEN"), P(18, "CLOSED")],
    ...             {12: "台帳の LH-93 の行に取り込んだ", 14: "", 17: "束 PR 6567 で main に入りました"})
    >>> [got["pr", n] for n in (20, 10, 13, 12)], got["issue", 9]
    ([('自分の PR で main に入った', '20'), ('束で main に入った', '20'), ('束で main に入った', '21'), ('台帳・冊の行に取り込んだ', '')], ('PR が閉じた', '20'))
    >>> got["issue", 11], got["issue", 16], got["issue", 18], got["pr", 14], got["pr", 17]
    (('台帳・冊の行に取り込んだ', '12'), ('まだ開いている', '15'), ('記録が無い (字から引けない)', ''), ('記録が無い (字から引けない)', ''), ('束か別の PR で main に入った', '6567'))
    >>> T = lambda n, title: {"number": n, "state": "CLOSED", "title": title}
    >>> trace([T(1, "docs: a"), T(2, "ACD 1.7 射程照合 S198｜x"), T(3, "ACD 1.7 S199｜x")], [], {}, ({"docs: a"}, {"s198"}))["pr", 1][0]
    '同じ題か記号の記録が main に在る'
    >>> [v[0] for v in trace([T(2, "ACD 1.7 射程照合 S198｜x"), T(3, "ACD 1.7 S199｜x")], [], {}, (set(), {"s198"})).values()]
    ['同じ題か記号の記録が main に在る', '記録が無い (字から引けない)']
    """
    closers: dict[int, list[dict]] = {}
    listed: dict[int, int] = {}
    for p in prs:
        for n in CLOSES.findall(p.get("body") or ""):
            closers.setdefault(int(n), []).append(p)
        if p["state"] == "MERGED":
            for g in BUNDLED.findall(p.get("body") or ""):
                listed.update({int(n): p["number"] for n in re.findall(r"\d+", g)})
    merged = lambda n: next((str(q["number"]) for q in closers.get(n, []) if q["state"] == "MERGED"), "")

    def said(n: int, title: str = "") -> tuple[str, str]:
        if title and (title in main[0] or sign(title) in main[1]):
            return "同じ題か記号の記録が main に在る", ""
        kind = destination(comments.get(n, ""))
        if kind == "コメントなし":
            return "記録が無い (字から引けない)", ""
        to = re.search(r"(?:PR|束|#)\s*#?(\d{3,6})", comments[n]) if kind.startswith("束か") else None
        return kind, to[1] if to else ""

    out: dict[tuple[str, int], tuple[str, str]] = {}
    for p in prs:
        n = p["number"]
        via = str(listed.get(n, "")) or next(filter(None, (merged(int(i)) for i in CLOSES.findall(p.get("body") or ""))), "")
        out["pr", n] = (("自分の PR で main に入った", str(n)) if p["state"] == "MERGED" else ("まだ開いている", via) if p["state"] == "OPEN"
                        else ("束で main に入った", via) if via else said(n, p.get("title", "")))
    for it in issues:
        n = it["number"]
        first = closers.get(n, [None])[0]
        if it["state"] == "OPEN":
            out["issue", n] = ("まだ開いている", str(first["number"]) if first else "")
        elif merged(n):
            out["issue", n] = ("PR が閉じた", merged(n))
        elif first and not out["pr", first["number"]][0].startswith("記録が無い"):
            to, via = out["pr", first["number"]]
            out["issue", n] = (to, via or str(first["number"]))
        else:
            out["issue", n] = said(n, it.get("title", ""))
    return out


def adopted_map(rows: str, prs: list[dict]) -> dict[int, str]:
    """採った組の一覧の「Codex 初回 024」「Codex 短縮（trim） 101」と、題か欄の「PR 9052」を、PR の番号に当てる。

    >>> adopted_map("出どころ\\t番号\\t組\\t採否\\nCodex 初回\\t024\\t全部\\t採る\\nCodex 短縮（trim）\\t101\\t1\\t採る\\n7 冊目の節\\t§262\\t2\\t採る\\t—\\tG1\\tT428 (Codex の PR 9052)\\nx\\ty\\tz\\t採らない\\tPR 9053\\n",
    ...             [{"number": 5, "headRefName": "codex/acd17-024-future-media"}, {"number": 6, "headRefName": "codex/acd17-trim-101-x"}, {"number": 9052, "headRefName": "acd/x"}])
    {5: 'Codex 初回 024', 6: 'Codex 短縮（trim） 101', 9052: '7 冊目の節 §262'}
    """
    heads = [(p["number"], p.get("headRefName", "")) for p in prs]
    out: dict[int, str] = {}
    for ln in rows.splitlines():
        f = ln.split("\t")
        if len(f) < 4 or f[3] != "採る":
            continue
        stem = {"Codex 初回": "codex/acd17-", "Codex 短縮（trim）": "codex/acd17-trim-"}.get(f[0])
        for n in [n for n, h in heads if stem and re.match(re.escape(stem + f[1]) + r"(?!\d)", h)] + [int(x) for x in re.findall(r"PR (\d+)", ln)]:
            out[n] = f"{f[0]} {f[1]}"
    return out


def items_table(prs: list[dict], issues: list[dict], comments: dict[int, str], adopted: str = "", main: tuple[set[str], set[str]] = (set(), set())) -> str:
    """1 件 1 行の一覧 (TSV)。"""
    who = {name: w for name, w, _b, _t in WAVES}
    where, took = trace(prs, issues, comments, main), adopted_map(adopted, prs)
    rows = []
    for kind, group in (("pr", prs), ("issue", issues)):
        for it in group:
            wave = wave_of(kind, it.get("headRefName", ""), it.get("title", "")) or (
                SITE_WAVE if kind == "pr" and it.get("createdAt", ACD_START)[:10] < ACD_START else "(どの波にも入らない)")
            to, via = where[kind, it["number"]]
            rows.append((it["number"], kind, who.get(wave, "OpenAI Codex" if wave.startswith("Codex") else "—"), wave, it["state"], to, via,
                         took.get(it["number"], "") if kind == "pr" else ""))
    return "番号\t種類\t作成した者\t波\t状態\t行き先\t入った PR\t採った組\n" + "\n".join("\t".join(map(str, r)) for r in sorted(rows)) + "\n"


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"index-received-items self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    if len(argv) == 2 and argv[0] == "--fetch":
        out = Path(argv[1])
        out.mkdir(parents=True, exist_ok=True)
        for kind, fields in (("pr", "number,headRefName,state,title,createdAt,mergedAt,closedAt,body"), ("issue", "number,state,title,createdAt,closedAt,body")):
            cp = subprocess.run(["gh", kind, "list", "-R", REPO, "--state", "all", "--limit", "50000", "--json", fields], capture_output=True, text=True)
            if cp.returncode != 0:
                print(f"STOP: gh {kind} list が落ちた: {cp.stderr.strip()[:200]}")
                return 1
            (out / ("prs.json" if kind == "pr" else "issues.json")).write_text(cp.stdout, encoding="utf-8")
            print(f"{kind}: {len(json.loads(cp.stdout))} 件")
        return 0
    if len(argv) == 3 and argv[0] == "--delta":
        loaded = []
        for d in (Path(argv[1]), Path(argv[2])):
            loaded.append(index(json.loads((d / "prs.json").read_text(encoding="utf-8")), json.loads((d / "issues.json").read_text(encoding="utf-8")))[0])
        rows = delta(loaded[0], loaded[1])
        print("| 波 | 増えた PR | 増えた issue |\n| :-- | --: | --: |\n" + "\n".join(rows) if rows else "増えた件は無い")
        return 0
    if len(argv) >= 3 and argv[0] == "--destinations":
        print(destinations_table(Path(argv[1]), argv[2:]))
        return 0
    items_out, adopted, with_comments = None, "", "--comments" in argv
    argv = [a for a in argv if a != "--comments"]
    for flag in ("--items", "--adopted"):
        if flag in argv:
            i = argv.index(flag)
            value, argv = Path(argv[i + 1]), argv[:i] + argv[i + 2:]
            if flag == "--items":
                items_out = value
            else:
                adopted = value.read_text(encoding="utf-8")
    if len(argv) != 1:
        print(__doc__)
        return 2
    src = Path(argv[0])
    prs = json.loads((src / "prs.json").read_text(encoding="utf-8"))
    issues = json.loads((src / "issues.json").read_text(encoding="utf-8"))
    waves, miss = index(prs, issues)
    print(f"来た PR {len(prs)} 本・issue {len(issues)} 件（取得の file: {src}）。波に入った {sum(len(w['numbers']) for w in waves.values())} 件・どの波にも入らない {len(miss)} 件\n")
    print(table(waves))
    if miss:
        print(f"\nどの波にも入らない {len(miss)} 件（分け方の表に行を足すか、出どころを確かめる）:")
        for kind, n, what in miss[:40]:
            print(f"  {kind} #{n} {what}")
    if items_out:
        cache_path = src / "last-comments.json"
        cache = {int(k): v for k, v in json.loads(cache_path.read_text(encoding="utf-8")).items()} if cache_path.exists() else {}
        main_has = on_main(Path(__file__).resolve().parents[2])
        if with_comments:
            last_comments([n for (kind, n), (to, _v) in trace(prs, issues, {}, main_has).items() if kind == "pr" and to.startswith("記録が無い")], cache)
            cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
        body = items_table(prs, issues, cache, adopted, main_has)
        items_out.write_text(body, encoding="utf-8")
        count: dict[str, int] = {}
        for ln in body.splitlines()[1:]:
            count[ln.split("\t")[5]] = count.get(ln.split("\t")[5], 0) + 1
        print(f"\n1 件ずつの一覧: {items_out}（{len(prs) + len(issues)} 行）。行き先: " + "・".join(f"{k} {v}" for k, v in sorted(count.items(), key=lambda x: -x[1])))
    return 1 if miss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

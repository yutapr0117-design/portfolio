#!/usr/bin/env python3
"""list_open_items.py — ACD の OSI 承認に向けて「開いている項目」を、ドシエ全体から 1 つの一覧に集める (洗い出しの道具)。

**なぜ在るか (2026-11-16・オーナーの依頼)**: 「5 人全員に全委任しているので、ACD の OSI 承認に向けての全ての改善項目を
洗い出し尽くした上で行い続けて」。開いている項目は register・errata・B の表・確定のゲート・AS-OF・ADVISORY に散らばっており、
人が文書ごとに拾うと漏れる。拾い方を 1 つの道具に置き、5 人で分ける一覧にする。

**集めるもの** (どれも現物から導く。件数を宣言しない):
  1. register (against.md / against-2.md) の行のうち状態が CLOSED でも TRADE (受け入れた費用) でもないもの。
     TEXT / DOSSIER / OPEN / UNTRIAGED は我々が手を打てる、EXTERNAL は外部 (OSI・オーナー・法律家) に依る。
  2. errata のうち、どの版でも閉じた印の無いもの (prepare_version_freeze.errata_closures の unmarked)。
  3. B の表 (ACD-OSI-BOTTLENECKS.md の英語の表) のうち、状態が Decided / Checked and kept でないもの。
  4. 確定のゲート (gate_6b・gate_6c) の満たしていない条件。
  5. AS-OF の「答えていない問い」の件数。
  6. 合成の文書 (READINGS-SYNTHESIS.md) の §6「本申請の前に残っていること」の番号つきの項目 (2f の合成・読みの側の残り)。
  7. オーナーにしかできない行為の表 (OSI-APPROVAL-PLAN.md・30 の依頼)。
  8. 法律家と実務家への問い (QUESTIONS-FOR-COUNSEL / -PRACTITIONERS の `## N.` の節・どれも未回答)。
  9. register の「**合否の状態（日付）**」が、無い / まだ / 満たしていない / 未審査と書き出す行。
     明示された未充足・未審査の一覧で、散文全体の意味や外部の合否を判定しない。
  10. SELF-AUDIT の 🔴 の項で「**1.4 草案で閉じた（…）**」の印の無いもの (「**起草では閉じない**」は起草の外として別の状態)、
     試作の文書の「先に登録する反例」で「**反例の結果**」の段の無いもの (印の語は 1c が決めた・2026-11-16)。
  11. --advisory を付けると、consistency を回して ADVISORY の警告を足す (重い・約 2 分)。
  13. 台帳の閉じた行で、根拠の引用が作業中の草案に無いもの (Check 504 の ADVISORY と同じ数え方・2026-12-13)。
  14. 読みの冊 (review-readings*) の §1.242 以降の節で、「**反映**:」の欄が「なし」以外なのに、ほかのどの冊 (LICENSES 直下の .md / .txt・
     同じ冊を除く) も番号 (§1.N か 1.N) で引いていないもの (2026-12-21・採掘の案)。Check 501 は欄の書き出しだけを見て、行き先に
     何かが入ったかは見ない。番号を書かずに中身が入った節も当たる (12-21 に 8 節中 3 節がそれ) ので BLOCKING にしない。
  12. GitHub で開いている issue と PR (gh で読む・2026-12-10 のオーナーの依頼「issue も PR も常に 0 に」)。gh が無いか
     認証が無い所 (CI) では「数えていない」と 1 行で名指す (0 と言わない)。
**担当の候補** は役の名で出す (目安): 本文・ドシエ (register と B と反例)・統合 (入口と手順)・採掘 (未読と合成)・機械層。
内部の割り振りは 2026-11-15 の 5 人のセッションの名 (本文 = 1c、ドシエ = 30、統合 = 50、採掘 = 2f、機械層 = 9b) で書かれているが、
セッションの名はセッションが替わるたびに古くなるので、表に出す所 (table) で担当の欄だけを役の名へ読み替える (2026-11-27・7e の依頼)。

**集めないもの (重要)**: 「改善の余地」そのもの。ここに載るのは、ドシエが自分で「開いている」と書いた項目と、道具が
数えられる欠けだけである。誰も書いていない欠陥は載らない —— 洗い出しの残りは、読み・反例・模擬委員会が見つける。

使い方:
    python3 .github/scripts/list_open_items.py              # 一覧 (markdown)
    python3 .github/scripts/list_open_items.py --advisory   # ADVISORY の警告も足す
    python3 .github/scripts/list_open_items.py --self-test-trials  # 依頼と回答の分類を対照
    python3 .github/scripts/list_open_items.py --self-test-legal-sources  # 法源の欠落が一覧へ届くか
"""
from __future__ import annotations

import functools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import AGAINST_FILES, ERRATA_FILES, against_text, errata_text  # noqa: E402
from _lib_errata_closure import closure_matches
from errata_faces import checked_output  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
OURS = {"TEXT": "1c", "DOSSIER": "30", "OPEN": "30", "UNTRIAGED": "30"}


def require_sources() -> None:
    """宣言した分冊と直接読む文書の欠落を、開いた項目が無いことと取り違えない。"""
    names = (*AGAINST_FILES, *ERRATA_FILES, "ACD-OSI-BOTTLENECKS.md", "AS-OF.md",
             "READINGS-SYNTHESIS.md", "OSI-APPROVAL-PLAN.md",
             "QUESTIONS-FOR-COUNSEL.md", "QUESTIONS-FOR-PRACTITIONERS.md")
    for name in names:
        try:
            text = (L / name).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise ValueError(f"{name}: 集計元の文書を読めない ({exc})") from exc
        if not text.strip():
            raise ValueError(f"{name}: 集計元の文書が空")


def register_items() -> tuple[list[tuple[str, str, str, str]], list[tuple[str, str, str, str]]]:
    ours, external = [], []
    # 作業中の版の CHANGELIST の「N.M から持ち越したもの」が名指す against の番号は、確定の日に (記述子など) 閉じるもので、
    #   いま手を打てる作業ではない (2026-11-20・30: #269 は 1.4 の記述子に §9 のキーを足すだけで、Check 451e が強制済み)
    carried = set()
    for cl in sorted(L.glob("ACD-1.*-CHANGELIST.md"))[-1:]:
        sec = re.search(r"^## \d+\.\d+ から持ち越したもの\n(.*?)(?=^## |\Z)", cl.read_text(encoding="utf-8"), re.M | re.S)
        carried = set(re.findall(r"against\.md`?\s*#(\d+)", sec.group(1))) if sec else set()
    for line in against_text(L).splitlines():
        m = re.match(r"^\| (\d+) \|\s*(.*)$", line)
        if not m:
            continue
        st = re.findall(r"\*\*\[([A-Z]+)\]\*\*", line)
        state = st[0] if st else "NONE"
        if state in ("CLOSED", "TRADE"):
            continue
        title = re.sub(r"\*\*", "", m.group(2).split("|")[0]).strip()
        item = (f"against #{m.group(1)}", f"{state}・確定の日に閉じる（待ち）" if m.group(1) in carried else state, title[:110],
                OURS.get(state, "30"))
        (external if state == "EXTERNAL" else ours).append(item)
    return ours, external


def errata_reason(e: str, still: str):
    r"""「Still open in this draft」の文から、errata e の理由の括弧の中身を読む (最後の一致・無ければ None)。

    点の印 (ii) は飛ばす。点の印だけの括弧 (「E106 (ii).」) は理由として読まない (2026-12-17・機械層): 読むと、省ける点の印の組が外れて
    後ろへ戻り、「ii」を理由にした一致が最後の一致になって、分類が黙って既定の側へ変わる。
    >>> errata_reason("E106", "E106 (ii) (the reasons are in X).").group(1)
    'the reasons are in X'
    >>> errata_reason("E106", "E106 (ii) (deliberately kept; (i), ...)").group(1)
    'deliberately kept; '
    >>> errata_reason("E106", "E106 (ii) (deliberately kept). Later: E106 (ii).").group(1)
    'deliberately kept'
    >>> errata_reason("E106", "E106 (ii) is open.") is None
    True
    >>> errata_reason("E6", "E6 (not narrowed) and E10 (each new version)").group(1)
    'not narrowed'
    """
    return ([None] + list(re.finditer(rf"\b{e}(?: \([ivx]+\))? \((?![ivx]+\))([^()]*)", still)))[-1]


def errata_items() -> list[tuple[str, str, str, str]]:
    """閉じた印の無い errata。草案の冒頭の "Still open in this draft: E6 (…) and E10 (…)" の括弧を読み、種類を分ける
    (1c の依頼・2026-11-16: E6 は検証して狭めないと決めた問い、E10 は版ごとの記述子で確定の日に閉じ直すもの —— 一律に「未閉」と
    出すと、閉じ忘れと誤読される)。宣言に無い E は「未閉 (宣言なし)」で、Check 468 が宣言と errata を照らす。"""
    from prepare_version_freeze import RULE, errata_closures, working_draft
    _t, _c, unmarked, _s = errata_closures()
    text = errata_text(L)
    from _lib_draft_counts import with_changes
    head = " ".join(with_changes(working_draft()).split(RULE, 1)[0].split())
    still = head[head.find("Still open in this draft"):]
    out = []
    for e in unmarked:
        m = re.search(rf"^\| {e} \|\s*([^|]*)\|", text, re.M)
        # 「E106 (ii) (…; (i), …)」のように、番号の後に点の印 (ii) が挟まり、理由の括弧の中に (i) が入れ子になる宣言がある
        #   (2026-12-17・本文)。点の印を飛ばし、理由は最初の入れ子の括弧の手前までを読む (分類に要る語はその手前に在る)
        #   短い宣言 (一覧の「E106 (ii) (the reasons are in …)」) が先に在るので、最後の一致 (草案の冒頭の詳しい宣言) を取る
        why = errata_reason(e, still)
        if not why:
            kind = "未閉（草案の宣言なし）"
        elif re.search(r"descriptor|each new version|closed again", why.group(1)):
            kind = "開いている（確定の日に閉じる）"
        elif re.search(r"not narrowed|deliberately|examined", why.group(1)):
            kind = "開いている（問いとして残す）"
        else:
            kind = "開いている"
        title = re.sub(r"\*\*", "", m.group(1)).strip() if m else ""
        out.append((f"errata {e}", kind, f"{title} —— {why.group(1) if why else ''}"[:110], "1c"))
    return out


def b_items() -> list[tuple[str, str, str, str]]:
    out = []
    for line in (L / "ACD-OSI-BOTTLENECKS.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| (B\d+) \| ([^|]+)\| ([^|]+)\| ([^|]+)\|", line)
        # 終結のラベルは状態欄の先頭に在るものだけ。再開した行の過去の説明や引用から閉鎖を借りない。
        if m and not re.match(r"(?:Decided|Checked and kept)(?:[ .:;]|$)", m.group(4).strip()):
            out.append((m.group(1), m.group(3).strip(), f"{m.group(2).strip()} —— {m.group(4).strip()}"[:110], "30"))
    return out


def gate_items() -> list[tuple[str, str, str, str]]:
    import prepare_version_freeze as p
    return [("gate_6b", "未充足", x[:110], "50") for x in p.gate_6b()] + [("gate_6c", "未充足", x[:110], "2f") for x in p.gate_6c()]


def asof_items() -> list[tuple[str, str, str, str]]:
    m = re.search(r"\*\*答えていない問い\*\*[^|]*\|[^|]*\| \*\*(\d+) 件\*\*", (L / "AS-OF.md").read_text(encoding="utf-8"))
    return [("答えていない問い", "未回答", f"{m.group(1)} 件 (AS-OF)", "オーナー (B14) / 材料は 50")] if m and m.group(1) != "0" else []


def synthesis_items() -> list[tuple[str, str, str, str]]:
    p = L / "READINGS-SYNTHESIS.md"
    if not p.exists():
        return []
    m = re.search(r"^## 6\..*?(?=^## \d|\Z)", p.read_text(encoding="utf-8"), re.M | re.S)
    out = []
    for n, head, rest in re.findall(r"^(\d+)\. \*\*(.+?)\*\*[:：]?\s*(.*)$", m.group(0) if m else "", re.M):
        who = re.findall(r"portfolio-(\w\w)", rest)
        out.append((f"合成 §6 の {n}", "残り", f"{head} —— {rest}"[:110], who[0] if who else "2f"))
    return out



_AGENDA_ROW = re.compile(r"^\| \d{4}-\d\d-\d\d \| (\d+)((?:・\d+)*)[′']?\. ", re.M)


def agenda_numbers(text: str) -> set[int]:
    r"""合議の記録の行が持つ議題の番号。「19・21.」のまとめ行は両方、「2′.」は 2 と数える。

    >>> sorted(agenda_numbers("| 2026-11-23 | 2′. a |\n| 2026-11-24 | 19・21. b |\n| 2026-12-04 | 66. c |\n| x | 7. d |"))
    [2, 19, 21, 66]
    """
    return {int(n) for m in _AGENDA_ROW.finditer(text) for n in (m.group(1), *m.group(2).split("・")[1:])}


def agenda_gap_items() -> list[tuple[str, str, str, str]]:
    """合議の記録の議題番号の抜け (CHANGELIST の分冊を全部通して・0 から最大まで)。議題 55 (12-01 に「55 で決める」と書いて
    発議も記録もされず、12-04 に 55 のまま発議した) と議題 11 (11-24 の引き継ぎ書・HANDOFF と CLAUDE.md §7 と議題 37 が
    名指すが行がどの冊にも無い) の 2 件で、議題 55 の決定どおり一覧の 1 行にした (Check ではない・2026-12-04)。"""
    seen: set[int] = set()
    for p in sorted(L.glob("ACD-*-CHANGELIST*.md")):
        seen |= agenda_numbers(p.read_text(encoding="utf-8"))
    if not seen:
        return []
    gaps = [n for n in range(0, max(seen) + 1) if n not in seen]
    return [(f"議題 {n}", "記録の行が無い", f"合議の記録（ACD-*-CHANGELIST*.md）のどの冊にも議題 {n} の行が無い（0〜{max(seen)} の抜け）", "50")
            for n in gaps]

def owner_items() -> list[tuple[str, str, str, str]]:
    t = (L / "OSI-APPROVAL-PLAN.md").read_text(encoding="utf-8")
    m = re.search(r"オーナーにしかできない行為の一覧.*?\n(\|.*?)(?:\n\n|\Z)", t, re.S)
    out = []
    for row in (m.group(1).splitlines() if m else []):
        c = [x.strip() for x in row.strip("|").split("|")]
        if len(c) >= 3 and c[0].isdigit():
            out.append((f"オーナーの行為 {c[0]}", f"段 {c[2]}", c[1][:110], "オーナー (B14) / 材料は 50"))
    return out


def question_items() -> list[tuple[str, str, str, str]]:
    out = []
    for name in ("QUESTIONS-FOR-COUNSEL.md", "QUESTIONS-FOR-PRACTITIONERS.md"):
        p = L / name
        for n, title in re.findall(r"^## (\d+)\. (.*)$", p.read_text(encoding="utf-8") if p.exists() else "", re.M):
            out.append((f"{name.split('.')[0]} {n}", "未回答", title[:110], "オーナー (B1) / 材料は 30"))
    return out


def legal_uncertainty_items() -> list[tuple[str, str, str, str]]:
    """法的解釈の不確実性の台帳から、手を打てる行 (2026-11-16・オーナーの依頼の 9b の持ち分・50 の「list_open_items の拡張」):
    ② (語で消せる) のうち試作でまだ閉じていない第 18 節の行と、③ なのに行き先 (問い / jurisdictions / 法律家) の無い行。
    「出典あり」の法源が欠けるなど、計測器が見つけた記録の不整合も残作業へ運ぶ。"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import measure_legal_uncertainty as mlu
    _counts, source_errors = mlu.count()
    out = [(x.split("（")[0], "③ の行き先なし", "問い N / jurisdictions / 法律家 のどこへ運ぶかを分類の欄に書く", "その帯の人")
           for x in mlu.NO_DEST]
    out.extend(("§18", "法源の記録が不整合", message, "その帯の人") for message in source_errors)
    third = L / "ACD-1.4-THIRD-CLARITY-TRIAL.md"
    t = third.read_text(encoding="utf-8") if third.exists() else ""
    s18 = re.search(r"^## (?:§)?18[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", t, re.M | re.S)
    for line in (s18.group(0) if s18 else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("| §") else []
        if len(cells) >= 3 and (m := re.search(r"[①②③]", cells[-1])) and m.group(0) == "②" \
                and not re.search(r"T\d+(?:〜T\d+)?\s*で入った|本文で消えた|rounds/", line):
            out.append((cells[0][:40], "② 未着手", cells[-1][:100], "1c (試作)"))
        mm = mlu.ROW.match(line)
        if mm and mm.group(3) == "②" and mm.group(4) not in ("本文で消えた",):
            out.append((f"§{mm.group(1)}", "② 未着手", mm.group(2)[:100], "1c (試作)"))
    # §19 (本文の語の割れ・2026-11-18): 開いている試作と、形の足りない行
    f19 = sorted(L.glob("ACD-1.*-UNIQUE-READING.md"))  # §19 は 2026-11-18 に THIRD から移した
    for m in mlu.ROW19.finditer(f19[-1].read_text(encoding="utf-8") if f19 else ""):
        if m.group(3) == "試作" and not re.search(r"で入った|退けた", m.group(4) + m.group(5)):
            out.append((f"§{m.group(1)}", "§19 試作で開いている", m.group(2)[:100], "1c (試作)・30 (反例)"))
    for x in mlu.section19()[1]:
        out.append((x.split(":")[0], "§19 形が足りない", x.split(": ", 1)[-1], "その帯の人"))
    # §18 に残る「未取得」の法源と、どの条にも当たっていない法令の写し (2026-11-20・法令の一次資料を 5 人で読む分担)
    import measure_law_coverage as mlc
    band = {k: w for a, b, w in mlu.BAND for k in range(a, b + 1)}
    _seen18 = set()
    for c, line in mlc.s18_rows():
        if line in _seen18:  # 条を並べた行は s18_rows が条ごとに返す。「未取得」は行ごとに 1 度だけ出す (2026-12-03)
            continue
        _seen18.add(line)
        for mu in re.finditer(r"[^（(、。；|]{0,40}未取得", line):
            u = mu.group(0)
            # 取った後の行が「取得経路が閉じている（403 など）」と書いていれば、手を打てる行でなく経路待ちとして出す (2026-11-20・30 と
            #   9b: BAILII・parliament.uk が 403 の英国の判決)。読み手が「残りの作業」と取り違えないため
            after = line[mu.end():mu.end() + 60]
            closed = re.search(r"取得経路|403|404", after)
            out.append((f"§{c}", "§18 法源の取得経路が閉じている（待ち）" if closed else "§18 法源が未取得", u.strip(" ・（(")[:100],
                        f"{band.get(int(c.split('.')[0]), '?')} (取得は add_law_snapshot.py)"))
    _ledger = mlc.ledger_cited()  # 束 L の台帳が法源の欄で名指す写しは、その版の番号で当たっている (2026-12-09)
    for s, c in mlc.unapplied():
        if mlc.UNMAPPED in c:  # 別の版の番号で、提出対象の対応表に条が無い (2026-12-09・統合の (2)): 読みの欠けと分ける
            if s not in _ledger:
                continue  # どの台帳も引いていない写しは、下の「条に当たっていない」に写しごとに 1 行で出る (条ごとに重ねない)
            out.append((f"§{c}", "束 L の台帳はこの写しを名指すが、ヘッダのこの条の行ではない（ヘッダの宣言が広いか、台帳の条の列の欠け）",
                        s[:60], "ドシエ (台帳の行の条の列に足すか、写しの mirror に当てる条の取り下げを書く)"))
            continue
        out.append((f"§{c}", "法令の写しを取ったが、その条の読みに当てていない", s[:60],
                    f"{band.get(int(c.split('.')[0]), '?')} (§18 の行か jurisdictions の段か §19 の行に写しの名を書いて読む)"))
    # §19 の行・問い・逐条リファレンスが、試作で変わる前の草案の文を引いたまま (Check 470 の ADVISORY と同じ数え方・2026-11-20)
    from _lib_draft_books import stale_draft_quotes
    for f, head, fr in stale_draft_quotes(ROOT):
        h = re.match(r"- §(\d+)\.", head)
        who = next((w for a, b, w in mlu.BAND if a <= int(h.group(1)) <= b), "?") if h else "50"
        lab = re.match(r"- (§[\d.]+(?:\([a-z]\))?)", head)
        out.append((lab.group(1) if lab else f[:30], "いまの草案に無い文を引いている（試作の前の文）", fr[:90],
                    f"{who} (いまの文に揃えるか、引用の前で「Tnn の前の文」と名乗る)"))
    snaps = mlc.snapshots()
    # 提出対象の条に当たらない写しを 3 つに分ける (2026-12-19・採掘の問い): 取り下げが全部の条を覆う写しは決まったものとして出さない。
    #   読みの記録 (逐条リファレンス・jurisdictions・§19) が引くのに条の番号が当たらない写しは、別の版 (1.6) の番号だけで引かれ、
    #   提出対象への対応表 (CLAUSE-MAP) が無いもの —— 「段に写しの名を書く」では解けないので、どこからも引かれない写しと分ける
    _cited = mlc.cited_without_target_clause()
    for s, cs in snaps.items():
        if cs or s in _ledger or not mlc.LAW_HOST.search((L / "rounds" / s).read_text(encoding="utf-8")[:1500]):
            continue
        if mlc.fully_withdrawn(L / "rounds" / s):
            continue
        if s in _cited:
            out.append((s[:40], "法令の写しは読みに引かれているが、提出対象の条の番号に当たらない",
                        "引く記録とヘッダが別の版の番号だけで、提出対象への対応表 (CLAUSE-MAP) が無い。提出対象の条で読むなら、引く段にその番号を書く",
                        "— (別の版が提出対象になれば当たる)"))
            continue
        out.append((s[:40], "法令の写しが条に当たっていない", "§18 の行か jurisdictions の段に写しの名を書く (採らないなら mirror に当てる条の取り下げを書く)", "置いた人"))
    return out


def pending_pass_fail_state(value: str) -> bool:
    """合否欄の明示的な書き出しだけを読む。後ろにある過去の未充足から現在の状態を借りない。

    >>> pending_pass_fail_state('満たしていない（オーナーの段）。')
    True
    >>> pending_pass_fail_state('満たしていない。')
    True
    >>> pending_pass_fail_state('未審査。')
    True
    >>> pending_pass_fail_state(' 未審査')
    True
    >>> pending_pass_fail_state('無い。')
    True
    >>> pending_pass_fail_state('まだ返答が無い。')
    True
    >>> pending_pass_fail_state('まだ満たしていない。')
    True
    >>> pending_pass_fail_state('満たした。以前は未審査だった。')
    False
    >>> pending_pass_fail_state('在る。以前は無いと記録した。')
    False
    >>> pending_pass_fail_state('未審査ではない。')
    False
    >>> pending_pass_fail_state('満たしていないわけではない。')
    False
    >>> pending_pass_fail_state('無いとは言えない。')
    False
    >>> pending_pass_fail_state('まだではない。')
    False
    >>> pending_pass_fail_state('過去の記録: 未審査。')
    False
    >>> pending_pass_fail_state('未審査の資料もあったが、合否は確認済み。')
    False
    >>> pending_pass_fail_state('')
    False
    """
    value = value.lstrip()
    if re.match(r"(?:満たしていない|未審査)(?=$|[\s。．.、,;；:：（(])", value):
        return True
    # 既存の「まだ返答が無い」等は候補に残す。直後に打消しを続けた形は明示ラベルにしない。
    old = re.match(r"(無い|まだ)(.*)", value, re.S)
    return bool(old and not re.match(r"(?:わけ|訳|というわけ)?(?:では|じゃ|とは|とも)|ことは", old[2].lstrip()))


def pass_fail_items() -> list[tuple[str, str, str, str]]:
    out = []
    for line in against_text(L).splitlines():
        m = re.match(r"^\| (\d+) \|", line)
        if m:
            for d, rest in re.findall(r"\*\*合否の状態（([^）]+)）\*\*[:：]\s*([^|]{0,90})", line):
                if pending_pass_fail_state(rest):
                    out.append((f"against #{m.group(1)}", f"合否 {d}", rest.strip()[:110], "30"))
    return out


def candidate_items() -> list[tuple[str, str, str, str]]:
    """SELF-AUDIT の 🔴 の項と、試作の文書の「先に登録する反例」のうち、閉じた印・答えの段が無いもの (1c が印の語を決めた・2026-11-16)。

    SELF-AUDIT: 項の本文に「**N.M 草案で閉じた（…）**」(errata の印と同じ語・どの版でも) が在れば閉じた、「**起草では閉じない**」が在れば
    起草の外 (別の状態で出す)。反例: 段の後、次の「**先に登録」か見出しまでに「**反例の結果**」が在れば答えた。
    """
    out = []
    # 2026-11-27 に §3e〜§3m を ACD-1.1-SELF-AUDIT-2.md へ切り出した (Check 52)。1 file だけ読むと、移した節の 🔴 が
    # 一覧から黙って消える (件数が減って「閉じた」に見える)。分割した file を全部、file ごとに読む
    for sa in sorted(L.glob("ACD-1.1-SELF-AUDIT*.md")):
        out.extend(_self_audit_items(sa.read_text(encoding="utf-8")))
    return out + _trial_items()


def _self_audit_items(st: str) -> list[tuple[str, str, str, str]]:
    out = []
    heads = list(re.finditer(r"^### 🔴 (.*)$", st, re.M))
    for i, h in enumerate(heads):
        end = re.search(r"^#{2,3} (?!⚠)", st[h.end():], re.M)
        body = st[h.end(): h.end() + end.start()] if end else st[h.end():]
        if closure_matches(r"\*\*\d+\.\d+ 草案で閉じた（", body):  # どの版で閉じた印も (errata・prepare_version_freeze と同じ形・1c)
            continue
        state = "起草の外" if "**起草では閉じない**" in body else "未閉"
        out.append(("SELF-AUDIT 🔴", state, h.group(1)[:110], "1c"))
    return out


def _trial_items() -> list[tuple[str, str, str, str]]:
    out = []
    # 全版の試作の冊を読む (2026-11-30・d7): 旧版は `ACD-1.4-*TRIAL.md` の名で決め打ちし、1.4 の確定の後に作った
    #   ACD-1.5-CLARITY-TRIAL.md を 1 つも読まなかった。1.5 の冊は答えを待つ試作を「**先に登録する反例」の段落でなく
    #   見出しの「**反例待ち**」で名乗るので、その形も読む (§10 T143 が一覧に出ていなかった)
    for p in sorted(L.glob("ACD-1.*-*TRIAL.md")):
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            if re.match(r"^#{2,3} ", ln) and "**反例待ち**" in ln:
                # 節の中に反例の段 (「**反例（…）**」) が既に在れば、答えは来ていて見出しの印だけが古い (2026-11-30・7e の照合:
                #   T143 は 59 の「反例: なし」を持ったまま見出しが「反例待ち」だった)。開いた反例としては数えず、印の直しとして出す
                body = []
                for nx in lines[i + 1:]:
                    if re.match(r"^#{2,3} ", nx):
                        break
                    body.append(nx)
                head = re.sub(r"\*\*", "", ln.lstrip("# "))[:110]
                if any(_trial_response(b) for b in body):
                    out.append((f"{p.name}:{i + 1}", "印が古い", "節に反例の段が在るのに見出しが「反例待ち」: " + head, "本文"))
                else:
                    out.append((f"{p.name}:{i + 1}", "反例待ち", head, "反例 / 本文"))
                continue
            if ln.startswith("**先に登録する反例"):
                rest = []
                for nx in lines[i + 1:]:
                    if nx.startswith(("**先に登録", "#")):
                        break
                    rest.append(nx)
                if "**反例の結果**" not in "\n".join([ln] + rest):  # 同じ行の末尾に足した印も読む (1c・SECOND は行を増やせない)
                    out.append((f"{p.name}:{i + 1}", "答えの記録なし", re.sub(r"\*\*", "", ln)[:110], "30 (反例) / 1c"))
    return out


def _trial_response(line: str) -> bool:
    """回答を名乗るラベルだけを読む。依頼・種は回答でなく、回答の成否は人が読む。"""
    pattern = r"反例(?:（[^*]*）|の結果(?:（[^*]*）)?|の\s*[1-9]\d*\s*巡目（[^*]*）[^*]*)"
    return any(re.fullmatch(pattern, label) for label in re.findall(r"\*\*([^*\n]+)\*\*", line))


def _self_test_trials() -> None:
    """実資料のラベルを一時の冊へ置き、実際の一覧の状態・担当・節の境界を照らす。"""
    import tempfile
    from unittest.mock import patch
    waiting, stale = ("反例待ち", "反例 / 本文"), ("印が古い", "本文")
    head = "## 1. T199 試作 **反例待ち**\n"
    request = "**反例の担当へ（30・50・9b）**: 読みが残るか。"
    answer = "**反例（portfolio-cd・2026-11-23）**: 反例なし。"
    cases = [
        (head, [waiting]),
        (head + request, [waiting]),  # THIRD-CLARITY-TRIAL の T127 で使う依頼ラベル
        (head + "**反例の担当に当ててほしい点**（7f・cb）: 確認を頼む。", [waiting]),
        (head + "**反例の種**: 探す場面。", [waiting]),
        (head + "**反例の結果を教えてください**: 依頼。", [waiting]),
        (head + answer, [stale]),
        (head + "**反例の結果**: 反例あり。未解決。", [stale]),
        (head + "**反例の結果（30・50）**: 反例なし。", [stale]),
        (head + "**反例の 2 巡目（portfolio-cd・2026-11-23）—— 採らない理由が 2 つ増えた**: 反例あり。", [stale]),
        (head + request + "\n" + answer, [stale]),
        (head + request + " **反例の結果**: 反例なし。", [stale]),
        (head + request + "\n## 2. 別の試作\n" + answer, [waiting]),
        ("## 0. 前の試作\n" + answer + "\n" + head + request, [waiting]),
        (head + request + "\n### 2. 別の試作 **反例待ち**\n" + answer, [waiting, stale]),
        ("**先に登録する反例**: 読みが残るか。 **反例の結果**: 無い。", []),
    ]
    with tempfile.TemporaryDirectory() as directory, patch.object(sys.modules[__name__], "L", Path(directory)):
        fixture = L / "ACD-1.9-CLARITY-TRIAL.md"
        for index, (text, want) in enumerate(cases, 1):
            fixture.write_text(text + "\n", encoding="utf-8")
            got = [(row[1], row[3]) for row in _trial_items()]
            if got != want:
                raise AssertionError(f"trial case {index}: {got!r} != {want!r}")
    print(f"trial self-test: {len(cases)} passed")


def advisory_warning(line: str) -> tuple[str, str] | None:
    """完了済み報告の annotation を、ラベルの文字種で落とさずに読む。

    区切りは producer の最初の ': '。ラベル内の中黒等は内容であり、区切りではない。

    >>> advisory_warning('  ::warning::Check 503 (日付つきの追記・ADVISORY): 英語の行に §1.70 が無い')
    ('Check 503 (日付つきの追記・ADVISORY)', '英語の行に §1.70 が無い')
    >>> advisory_warning('  ::warning::Check 470d (ADVISORY・逆側): missing reverse reference')
    ('Check 470d (ADVISORY・逆側)', 'missing reverse reference')
    >>> advisory_warning('::warning::Check 470 (問いの引用・ADVISORY): 引用を読む')
    ('Check 470 (問いの引用・ADVISORY)', '引用を読む')
    >>> advisory_warning('::warning::Check 499 (ADVISORY): review needed')
    ('Check 499', 'review needed')
    >>> advisory_warning('::warning::Check 470d: missing: §1.70: source')
    ('Check 470d', 'missing: §1.70: source')
    >>> advisory_warning('::warning::Check 503 (日付/引用—候補): [B1] | §1.70')
    ('Check 503 (日付/引用—候補)', '[B1] | §1.70')
    >>> advisory_warning('::warning::Check 499: review needed')
    ('Check 499', 'review needed')
    >>> advisory_warning('WARNING: Check 503: intermediate output') is None
    True
    >>> advisory_warning('  ::error::Check 503: blocking error') is None
    True
    >>> advisory_warning('Repository consistency check passed — all invariants hold.') is None
    True
    >>> advisory_warning('  ::warning::Check 503 missing delimiter')
    Traceback (most recent call last):
        ...
    RuntimeError: consistency の warning annotation を読めない: Check 503 missing delimiter
    >>> advisory_warning('  ::warning::Check 503: ')
    Traceback (most recent call last):
        ...
    RuntimeError: consistency の warning annotation を読めない: Check 503:
    """
    line = line.lstrip()
    if not line.startswith('::warning::'):
        return None
    annotation = line[len('::warning::'):]
    label, delimiter, message = annotation.partition(': ')
    if not delimiter or not label.startswith('Check ') or not message.strip():
        raise RuntimeError(f"consistency の warning annotation を読めない: {annotation.rstrip()}")
    return label.removesuffix(' (ADVISORY)'), message


def advisory_items() -> list[tuple[str, str, str, str]]:
    output = checked_output('check_repository_consistency.py', report=True)
    seen, out = set(), []
    for ln in output.splitlines():
        warning = advisory_warning(ln)
        if warning and warning[1] not in seen:
            label, message = warning
            seen.add(message)
            out.append((label, "ADVISORY", message[:110], "9b"))
    return out


# 2026-11-15〜18 の割り振りの記録 (この file・measure_legal_uncertainty.BAND・合成の文書) はセッションの名で書かれている。
# 名を書き換えると記録の側 (BAND は 1 巡目に誰が当たったかの記録) が偽になるので、出す所でだけ役の名へ読み替える
ROLE_OF = {"1c": "本文", "30": "ドシエ", "50": "統合", "2f": "採掘", "9b": "機械層"}
_ROLE_RE = re.compile(r"(?<![0-9A-Za-z#§.])(" + "|".join(ROLE_OF) + r")(?![0-9A-Za-z.])")


def reflection_target(section: str, body: str, others: dict[str, str]) -> str | None:
    r"""読みの節の反映の欄を返す —— 欄が「なし」以外で、others のどの冊も節の番号を引いていないときだけ (引いていれば None)。

    >>> b = "## 1.300 x\n\n**反映**: 1c（§2.3 の試作へ）\n"
    >>> reflection_target("1.300", b, {"T.md": "§1.30 と 1.3001"})
    '1c（§2.3 の試作へ）'
    >>> reflection_target("1.300", b, {"T.md": "読み §1.300 から"}) is None, reflection_target("1.300", b, {"T.md": "(1.300)"}) is None
    (True, True)
    >>> reflection_target("1.300", "## 1.300 x\n\n**反映**: なし（記録だけ）\n", {}) is None
    True
    """
    m = re.search(r"(?m)^\*\*反映\*\*: ?(.*)$", body)
    field = m.group(1).strip() if m else ""
    if not field or field.startswith("なし"):
        return None
    return None if any(section in _cited_numbers(t) for t in others.values()) else field


_NUMBER = re.compile(r"(?<![\d.])1\.\d+")


@functools.lru_cache(maxsize=None)
def _cited_numbers(text: str) -> frozenset[str]:
    r"""text が書く「1.N」の番号の集合 (2026-12-23・機械層)。節ごとに正規表現を作って全冊を探し直す形 (188 節 × 約 500 冊) が
    list_open_items の 1 回の約 8 秒だった。冊ごとに 1 回だけ数を集めて集合で引く。

    元の照らし `(?<![\d.])1\.300(?!\d)` と同じ所に当たる: 番号の前が数字でも点でもない所から、1. と数字の続きを最後まで取る
    (数字を全部取るので、後ろが数字でないことは保たれる)。前の番号に重なる所は、その前が数字か点なので元の照らしも当たらない。

    >>> sorted(_cited_numbers("§1.300 と 1.3001、21.300、1.1.300、(1.300)"))
    ['1.1', '1.300', '1.3001']
    """
    return frozenset(_NUMBER.findall(text))


def reflection_items() -> list[tuple[str, str, str, str]]:
    """§1.242 以降の読みの節で、反映の欄が在るのに、ほかの冊が番号で引いていない節 (Check 501 の穴・採掘の案・2026-12-21)。"""
    texts = {p.name: p.read_text(encoding="utf-8") for p in sorted(L.glob("*.md")) + sorted(L.glob("*.txt"))}
    out = []
    for book in sorted(n for n in texts if n.startswith("ACD-1.0.review-readings")):
        t = texts[book]
        secs = list(re.finditer(r"(?m)^## (1\.(\d+)) ", t))
        others = {n: x for n, x in texts.items() if n != book}
        for i, m in enumerate(secs):
            if int(m.group(2)) < 242:
                continue
            field = reflection_target(m.group(1), t[m.start(): secs[i + 1].start() if i + 1 < len(secs) else len(t)], others)
            if field:
                out.append((f"§{m.group(1)}", "反映の行き先が番号を引いていない (中身だけ入った節もある・読んで確かめる)",
                            f"{book}: {field[:80]}", "欄が名指す役"))
    return out


def closed_basis_items() -> list[tuple[str, str, str, str]]:
    """台帳の「閉じた」行のうち、根拠の引用 (「**根拠**:」の後の *"…"*) が作業中の草案に無い行 (Check 504 の ADVISORY の枝と同じ数え方・
    2026-12-13・統合とドシエ): 採用の PR は台帳の便を後に回すので、便が来ないと外れが残る —— heartbeat の 1 回の一覧で見えるように。"""
    from moved_clauses import clauses, working_draft
    from _lib_legal_holes import closed_basis_missing_frags, ledger_notes, ledger_text, note_mark
    draft = working_draft()
    ver = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", draft.name).group(1)
    missing = closed_basis_missing_frags(ledger_text(L, ver), clauses(draft.read_text(encoding="utf-8")))
    gone = gone_in(missing, draft)
    noted = ledger_notes(L, ver)[0]  # 注が続きの冊に在る行は「注あり」と出す (議題 154: 行だけを読む人が訂正を見落とさないように)
    return [(note_mark(lh, noted), "閉じた根拠の引用が草案に無い", f"*{frags[0][:70]}* —— {gone.get(lh, '経緯不明')}",
             "ドシエ (根拠の引用を採用の語へ当て直す)") for lh, frags in missing]


def gone_in(missing: list[tuple[str, list[str]]], draft: Path, limit: int = 600) -> dict[str, str]:
    """{LH: 「消えた commit …」}: 草案を触った first-parent の commit を新しい方から辿り、その行の断片が全部草案 (区切り線より下・空白を均す)
    に在った最後の commit の 1 つ新しい commit を「消えた commit」とする (2026-12-13・統合の照らし: 初版は引用の頭の 3 語で `git log -S`
    を引き、頭が今も在る引用 6 行中 5 行の帰属を外した —— 当て直し待ちを「古い採用＝放置」と逆向きに読ませた)。
    浅い clone (CI) や辿りきれないときは「経緯不明」。"""
    import subprocess
    try:
        rel = str(Path(draft).resolve().relative_to(ROOT.resolve()))
    except ValueError:  # 合成の repo の self-test では草案が ROOT の外に在る —— 辿らずに「経緯不明」
        return {}
    log = subprocess.run(["git", "log", "--first-parent", f"-{limit}", "--format=%H %cs %s", "--", rel], cwd=ROOT,
                         capture_output=True, text=True)
    commits = [ln.split(" ", 2) for ln in log.stdout.splitlines() if ln.strip()] if log.returncode == 0 else []
    texts: dict[str, str] = {}

    def body(sha: str) -> str:
        if sha not in texts:
            cp = subprocess.run(["git", "show", f"{sha}:{rel}"], cwd=ROOT, capture_output=True, text=True)
            raw = cp.stdout if cp.returncode == 0 else ""
            texts[sha] = " ".join(raw.split("-" * 80, 1)[-1].split())
        return texts[sha]
    out = {}
    for lh, frags in missing:
        for i, (sha, day, subj) in enumerate(commits):
            if all(f in body(sha) for f in frags):
                if i > 0:
                    n_sha, n_day, n_subj = commits[i - 1]
                    out[lh] = f"消えた commit {n_sha[:9]} {n_day} {n_subj[:50]}"
                break
    return out


def github_rows(issues: list[dict], prs: list[dict]) -> list[tuple[str, str, str, str]]:
    """gh の JSON (issue: number・title、PR: number・title・headRefName) を一覧の行にする。担当の候補は branch の頭 (役の名でなく
    作った人の印 —— セッションの名は替わるので、統合が読み替える)。

    >>> github_rows([{"number": 7, "title": "持ち越し: 468ah の mutation"}],
    ...             [{"number": 9, "title": "feat: x", "headRefName": "c203/x-1210"}])
    [('issue #7', '開いている issue', '持ち越し: 468ah の mutation', '統合 (閉じる PR に Closes #N)'), ('PR #9', '開いている PR', 'feat: x', 'c203 (列)')]
    """
    out = [(f"issue #{i['number']}", "開いている issue", i["title"][:100], "統合 (閉じる PR に Closes #N)") for i in issues]
    out += [(f"PR #{x['number']}", "開いている PR", x["title"][:100], f"{x.get('headRefName', '').split('/')[0] or '?'} (列)") for x in prs]
    return out


def github_items() -> list[tuple[str, str, str, str]]:
    """GitHub の開いている issue と PR (オーナーの依頼「issue も PR も常に 0 に」・2026-12-10・採掘と機械層の提案)。gh が読めなければ、
    0 と言わずに「数えていない」の 1 行を返す (無いと黙る gate にしない)。

    Check 489 の中 (env CHECK489_OFFLINE=1) では gh を呼ばずに「数えていない」の 1 行を返す (2026-12-23・機械層): 489 は手元の
    consistency の 1 回ごとに本体を回すので、GitHub の API を 4 回呼んでいた (issue と PR がどちらも 200 を越え、上限 2,000 で
    取り直す)。手元で約 5.6 秒、5 人の手元の回数だけ API の上限を食う。CI は gh の認証が無く、もとから「数えていない」だった。
    """
    import json
    import os
    import subprocess
    if os.environ.get("CHECK489_OFFLINE"):
        return [("gh", "数えていない", "Check 489 の中では gh を呼ばない (CHECK489_OFFLINE) —— 0 とは言わない",
                 "統合 (gh の在る手元で回す)")]
    try:
        rows, capped = [], []
        for kind, fields in (("issue", "number,title"), ("pr", "number,title,headRefName")):
            # 上限ちょうどが返ったら、上限を上げて取り直し、それでも上限ちょうどなら「上限に当たった」と名指す (2026-12-12・統合の指摘:
            #   既定の 30 の罠は 200 で避けたが、200 ちょうどを 200 件と言うと「多いと黙る」—— 外の PR の波は 12-11 に 105 まで来た)
            for limit in (200, 2000):
                cp = subprocess.run(["gh", kind, "list", "--state", "open", "--limit", str(limit), "--json", fields], cwd=ROOT,
                                    capture_output=True, text=True, timeout=60)
                if cp.returncode != 0:
                    raise RuntimeError(cp.stderr.strip()[:80] or f"rc={cp.returncode}")
                got = json.loads(cp.stdout or "[]")
                if len(got) < limit:
                    break
            rows.append(got)
            note = capped_note(kind, len(got), limit)
            if note:
                capped.append(note)
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as exc:
        return [("gh", "数えていない", f"gh で issue と PR を読めない ({exc}) —— 0 とは言わない", "統合 (gh の在る手元で回す)")]
    return capped + github_rows(*rows)


def capped_note(kind: str, n: int, limit: int) -> tuple[str, str, str, str] | None:
    """取った数が上限ちょうどなら、「上限以上」と名指す行 (多いと黙る形にしない)。

    >>> capped_note("pr", 2000, 2000)[1]
    '上限に当たった'
    >>> capped_note("issue", 12, 200) is None
    True
    """
    if n < limit:
        return None
    return (kind, "上限に当たった", f"開いている {kind} が {limit} 以上 (gh の --limit {limit} を返した) —— 数は {limit} 以上として読む",
            "統合 (gh で数え直す)")


def as_role(who: str) -> str:
    """担当の欄のセッションの名を役の名へ (「材料は 30」→「材料は ドシエ」)。項目や内容の欄には当てない (30 日・§30 などを壊す)。"""
    return _ROLE_RE.sub(lambda m: ROLE_OF[m.group(1)], who)


def table(title: str, rows: list[tuple[str, str, str, str]]) -> None:
    print(f"\n## {title}（{len(rows)} 件）\n")
    if not rows:
        print("なし")
        return
    print("| 項目 | 状態 | 内容 | 担当の候補 |\n| :-- | :-- | :-- | :-- |")
    for r in rows:
        r = (*r[:3], as_role(r[3]))
        print("| " + " | ".join(c.replace("|", "\\|") for c in r) + " |")


def main(argv: list[str]) -> int:
    if argv == ['--self-test-advisory']:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed} passed; {result.failed} failed")
        return 1 if result.failed else 0
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if "--self-test-trials" in argv:
        _self_test_trials()
        return 0
    if argv == ["--self-test-legal-sources"]:
        _self_test_legal_sources()
        return 0
    if argv == ["--self-test-pass-fail"]:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed} passed; {result.failed} failed")
        return 1 if result.failed else 0
    advisory = None
    if '--advisory' in argv:
        try:
            advisory = advisory_items()
        except (OSError, RuntimeError) as exc:
            print(f'STOP: {exc}', file=sys.stderr)
            return 2
    try:
        require_sources()
    except ValueError as exc:
        print(f"ERROR: 未完了の集計は表示しません: {exc}", file=sys.stderr)
        return 2
    ours, external = register_items()
    groups = [("我々が手を打てる register の行（TEXT・DOSSIER・OPEN・UNTRIAGED）", ours),
              ("閉じていない errata", errata_items()), ("決着していない B", b_items()),
              ("確定のゲートの満たしていない条件", gate_items()), ("答えていない問い", asof_items()),
              ("合成の文書 §6 の残り（読みの側）", synthesis_items()),
              ("合否の未充足・未審査が明示された register の行", pass_fail_items()),
              ("合議の記録の議題番号の抜け", agenda_gap_items()),
              ("オーナーにしかできない行為", owner_items()), ("法律家と実務家への問い（未回答）", question_items()),
              ("法的解釈の台帳で手を打てる行（§18 の法源・② の未着手・③ の行き先なし、§19 の開いている試作）", legal_uncertainty_items()),
              ("閉じた印の無い SELF-AUDIT の 🔴 と、答えの記録の無い先に登録した反例", candidate_items()),
              ("台帳の閉じた行で、根拠の引用が草案に無いもの（Check 504 の ADVISORY・ドシエの便で当て直す）", closed_basis_items()),
              ("反映の欄が在るのに、どの冊も番号で引いていない読みの節（Check 501 の穴・ADVISORY・偽の当たりあり）", reflection_items()),
              ("GitHub で開いている issue と PR（オーナーの依頼: 常に 0）", github_items())]
    if advisory is not None:
        groups.append(("ADVISORY の警告", advisory))
    groups.append(("外部に依る register の行（EXTERNAL・我々の側でできることは行の「潰し方」に在る）", external))
    print("# ACD の開いている項目（list_open_items.py の出力・現物から導いた数）")
    print("\n" + " / ".join(f"{t.split('（')[0]} {len(r)}" for t, r in groups))
    for t, r in groups:
        table(t, r)
    return 0


def _self_test_legal_sources() -> None:
    """実 count→一覧→表を通し、参照先の欠落と正常な出典を一時資料で対照する。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    import measure_legal_uncertainty as mlu
    import measure_law_coverage as mlc
    from _lib_dossier import AGAINST_FILES, ERRATA_FILES
    a, b = (f"2026-01-01-law-{x}-snapshot.txt" for x in ("a", "b"))
    table_row = f"| §8.1 | Synthetic proposition | rounds/{a} | ② |\n"
    line_row = f"- §8.1 | 命題: Synthetic proposition | ③ | 状態: 出典あり | 法源: rounds/{a}\n"
    cases = [
        ("table complete", table_row, [a], []),
        ("table missing", table_row, [], [a]),
        ("table partial", table_row.replace(f"rounds/{a}", f"rounds/{a}・rounds/{b}"), [a], [b]),
        ("line complete", line_row, [a], []),
        ("line missing", line_row, [], [a]),
        ("line unnamed", line_row.split(" | 法源:")[0] + "\n", [], ["(空)"]),
        ("restored", table_row, [a], []),
    ]
    # 無関係な一覧の供給元だけを空の対照にする。法源の読取り・検査・一覧・表示は実関数を通す。
    #   github_items も空にする (2026-12-23・機械層): 7 つの場合のそれぞれで本体が gh を呼んでいた (一時の木は git の木でないので
    #   すぐ落ちていただけ)
    empty_groups = {name: (lambda: []) for name in (
        "errata_items", "b_items", "gate_items", "asof_items", "synthesis_items", "pass_fail_items",
        "owner_items", "question_items", "candidate_items", "github_items")}
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        (lic / "rounds").mkdir(parents=True)
        for name in (*AGAINST_FILES, *ERRATA_FILES, "ACD-OSI-BOTTLENECKS.md", "AS-OF.md",
                     "READINGS-SYNTHESIS.md", "OSI-APPROVAL-PLAN.md", "QUESTIONS-FOR-COUNSEL.md",
                     "QUESTIONS-FOR-PRACTITIONERS.md"):
            (lic / name).write_text("# Synthetic record\n", encoding="utf-8")
        (lic / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n", encoding="utf-8")
        with patch.multiple(sys.modules[__name__], ROOT=root, L=lic, register_items=lambda: ([], []), **empty_groups), \
                patch.multiple(mlu, ROOT=root, L=lic), patch.multiple(mlc, ROOT=root, L=lic):
            for label, row, existing, missing in cases:
                for p in (lic / "rounds").iterdir():
                    p.unlink()
                for name in existing:
                    (lic / "rounds" / name).write_text("Synthetic source.\n", encoding="utf-8")
                (lic / "ACD-1.4-THIRD-CLARITY-TRIAL.md").write_text("## 18. Synthetic sources\n" + row, encoding="utf-8")
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    code = main([])
                shown = [line for line in output.getvalue().splitlines() if "| 法源の記録が不整合 |" in line]
                if code or len(shown) != len(missing) or any(not any(name in line for line in shown) for name in missing):
                    raise AssertionError(f"legal source case {label}: rc={code}, rows={shown!r}, missing={missing!r}")
                if label.startswith("line") and "| ③ の行き先なし |" not in output.getvalue():
                    raise AssertionError(f"legal source case {label}: existing unresolved destination disappeared")
    print(f"legal source self-test: {len(cases)} passed")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

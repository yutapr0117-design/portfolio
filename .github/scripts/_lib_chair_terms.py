"""License Committee の委員長の在任の表と、発言の月の役と合わない「委員長」を拾う Check 505 の本体 (2026-12-23・機械層が
_lib_dossier.py から逐語で移した)。

_lib_dossier.py は予算 975 の 973 行だった (Check 52)。在任の表の根拠の注は委員長が替わるたびに伸びる (2026-12-22 にも 3 行を
足した) ので、表と照合を 1 本にした。_lib_dossier が同じ名で re-export するので、`from _lib_dossier import chair_term_misses`
と `_lib_dossier.CHAIR_TERMS` はそのまま引ける。委員長が替わった日に直すのはこの file。
"""
import re
from pathlib import Path


# License Committee の委員長の在任 (YYYY-MM・両端を含む)。根拠 (2026-11-25 に引き直した):
#   Fontana     — 2019-01-10 の license-review に "the License Committee Chair (currently me)"。始まりは確かめていない。
#   Chestek     — 自分の署名 "Chair, License (Review) Committee" が 2019-05-24〜2025-02-14 に 191 通 (license-review / -discuss の写し)。
#                 退いた後の 2026-04-23 の license-review に "When I was chair of the License Committee, succeeding Richard Fontana" (過去形・
#                 Fontana 氏の後を継いだ —— 上の Fontana の終わりと並ぶ)。
#                 議事録 2025-01-17 "appoint a new License committee chair as Pam's term on the board ends on April 1st"。
#   Berkus      — 任命は議事録 2025-01-17 "Anne-Marie moves to appoint Josh Berkus as the new chair of the License Review Committee."
#                 (Second: Tracy・"All others approve.")。効力の日は書いていない (同じ議事録は Chestek 氏の理事の任期が "ends on April 1st")。
#                 Chestek 氏の署名は 2025-02-14 まで在るので、始まりの月 2025-03 は動かさず境目にする (2026-12-22・統合と機械層が
#                 議事録を web-fetch で読んで直した。旧注は「始まりは直接の記録が無い推定」)。終わりは 2026-02-20 "his leadership as
#                 Chair of the License Committee" (過去形で労う)。在任中の自署: 2025-12-10 の license-review (josh.berkus) の署名
#                 "OSI Board Member / License Committee Chair" (写しの 2025〜2026 で引用でない自署はこの 1 通。2025-04-12 の返信が同じ署名を引く)。
#   McCoy Smith — 議事録 2026-03-20 "McCoy reports for the Licensing Committee"、2026-02-20 も同氏が状況を報告。**委員長と名乗った
#                 記録・任命の記録は未確認** (報告は委員でもできる。Berkus 氏の終わりと並ぶので始まり 2026-01 は推定)。2025〜2026 の写し
#                 (~/osi-archive-cache・2026-12-22 の取得・最後の通は 2026-12-03) の同氏の 98 通で、引用でない行に "chair" は 0 (採掘の census・機械層が当て直した・
#                 2026-12-22)。2026-08-27 の license-review は "[on behalf of the Licensing Committee]" と結ぶ —— 委員会の名で書くが委員長とは名乗らない。
#                 **役の出所はリストの外に在る**: OSI のブログ "ATO 2026: Open Source Licensing 101" (2026-11-24・Nick Vidal 氏の掲載) の前書きが同氏を
#                 "Chair of OSI’s License Committee" と書く (readings-7 の §1.488・ドシエが指摘)。読みなのは始まりの月だけ (Berkus 氏を労う
#                 2026-02-20 と同氏の報告の 2026-03-20 の間・2026-01 は境目を広く取った値)。
#   Nelson      — 2003-04 の license-discuss "License Approval Committee" で委員会を作り "I'd like it if somebody would step forward to
#                 serve as the Committee chair" (このとき委員長ではない)。本人が報告の冒頭に "I'm the chair of the license approval
#                 committee. This is my report" と書いた通が 2004-02〜2010-12 に在る (census_board_self_identification.py・2026-11-27)。
#                 2007-09 の受領文 (rounds/2007-09-…-ms-pl-decision-makers-…) も "the License Committee chair (Russ Nelson)"。
#                 始まり (2003-05〜2004-01) と終わり (2011 以降) は確かめていない。
# 境目 (2003-05〜2004-01・2019-02〜05・2025-03・2026-01〜02) は記録が月を決めないので、両方の人を許して止めない。委員長が替わった日に、根拠と一緒に直す
CHAIR_TERMS = {"Fontana": ("0000-00", "2019-05"), "Chestek": ("2019-02", "2025-03"), "Berkus": ("2025-03", "2026-02"),
               "McCoy Smith": ("2026-01", "9999-99"), "Nelson": ("2003-05", "2010-12")}


def chair_term_misses(files: list[Path]) -> tuple[int, list[str]]:
    """発言の月に委員長でなかった人を「委員長」「chair」と、委員長だった人を「のちの委員長」「元委員長」と書いた文。返り値: (拾った数, 誤り)。

    2026-11-25 (#4148 と同じ型の再発)。役・名・発言日が隣り合う形だけを見る (3 つ。2026-12-17 に「委員会の長」「Committee の長」の語と、
    括弧の最後の区切り・英文の役が先・—— で離れる・表のセルの「・委員長」の 4 つを足した)。役の直後に別の人の名が続く形 (日付の括弧の中の
    「委員長 Chestek 氏の…」)、役を否定する形 (委員長ではない)、「」で囲んだ言及は外す。日付が名から離れた文と、名の無い「委員長は」は
    見えない。「元・のちの」は境目の月を除いた在任のまっただ中だけを誤りにする。

    架空の表で前のセルの former を現在の肩書に掛けない。

    >>> from unittest.mock import Mock
    >>> doc = Mock()
    >>> doc.read_text.return_value = "former|委員長 Chestek 2024-06"
    >>> chair_term_misses([doc])
    (1, [])
    """
    name = "|".join(CHAIR_TERMS)
    role = r"(?:委員長(?!では|でな|職)|(?:(?:License |Licensing )?Committee ?の|委員会の)(?:議)?長(?!官)|(?:as |the )?(?:(?:Licens(?:e|ing)(?: Review)? |the )?[Cc]ommittee )?[Cc]hair(?:ing|man|person)?\b)"
    day = r"(?P<d>(?:19|20)\d\d-\d\d)(?:-\d\d)?"
    forms = [
        re.compile(rf"{role}(?:の|・|（|\(|は|、|, | |「|Pamela|Josh)*\**(?P<n>{name})[^|。]{{0,12}}?{day}"),
        re.compile(rf"(?P<n>{name})(?: 氏)?[（(、・, ]*(?:のちの|後の|当時の|元|former )?{role}[^|。.]{{0,24}}?{day}"),
        re.compile(rf"(?P<n>{name})\**(?: 氏)?(?: の)?[ 、]*{day}[（(][^）)]{{0,12}}?{role}(?! ?(?:の )?(?:Pamela |Josh )?(?:{name}))"),
        # 以下 4 つは 2026-12-17 (ドシエと採掘の指摘・#9002 と main の 4 か所)。どれも足す前に対象の冊の全数で、増えた拾いが正しい
        #   記述か誤りかを確かめた (窓を一律に広げると「2025-03 まで委員長」の時の限定まで拾うので、形ごとに狭く足す)。
        # 括弧の最後の区切りが役の語だけ (「Chestek 氏 2026-06-21（`license-discuss` "…"・License Committee の長）」)
        re.compile(rf"(?P<n>{name})\**(?: 氏)?(?: の)?[ 、]*{day}[（(][^（()）]{{0,200}}・{role}[）)]"),
        # 英文で役が先、名と日付が引用の後の括弧 ("the chair called one licence *"…"* (Pamela Chestek, 2026-01-24")
        re.compile(rf"\b[Tt]he (?:(?:License |Licensing )?[Cc]ommittee )?[Cc]hair\b[^()。]{{0,160}}?\((?:Pamela |Josh )?(?P<n>{name}), {day}"),
        # 役と名が —— で離れる (「委員長自身が … を出していた** —— Pamela Chestek 氏 2026-04-11」)
        re.compile(rf"委員長(?!では|でな|職)[^。|()（）]{{0,60}}?——\s*(?:Pamela |Josh )?(?P<n>{name})(?: 氏)?\s*{day}"),
        # 表のセルで日付の直後の「・委員長」 (「Chestek 氏 2025-07-19・委員長」)
        re.compile(rf"(?P<n>{name})(?: 氏)?\s*{day}・{role}(?!の|まで|から|では|でな)"),
    ]
    border = {"2003-05", "2003-06", "2003-07", "2003-08", "2003-09", "2003-10", "2003-11", "2003-12", "2004-01",
              "2019-02", "2019-03", "2019-04", "2019-05", "2025-03", "2026-01", "2026-02"}
    # どの型も名 (?P<n>) と日付 (?P<d>) を持つので、どちらかが無い行は型に当たらない —— 先に飛ばす (2026-12-23・機械層: 505 は
    #   quotation の module の時間の 5 分の 1 で、行の大半は名も日付も持たない)
    has_name, has_day = re.compile(name), re.compile(r"(?:19|20)\d\d-\d\d")
    n, bad = 0, []
    for f in files:
        for i, ln in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
            if not (has_name.search(ln) and has_day.search(ln)):
                continue
            for m in (m for p in forms for m in p.finditer(ln)):
                if ln[:m.start()].endswith("「") and "」" in ln[m.end():m.end() + 12]:
                    continue
                n += 1
                lo, hi = CHAIR_TERMS[m["n"]]
                inside = lo <= m["d"] <= hi
                # 前のセルや前の文に付いた「元」等を次の肩書に引き継がない。
                prefix = re.split(r"[|。]", ln[max(0, m.start() - 8):m.start()])[-1]
                other = re.search(r"元 ?委員長|のちの|後の ?委員長|former", prefix + m.group())
                if (other and inside and m["d"] not in border) or (not other and not inside):
                    bad.append(f"{f.name}:{i} 「{m.group(0)[:50]}」")
    return n, bad

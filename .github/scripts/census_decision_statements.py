#!/usr/bin/env python3
"""決める側の発言から、規則の形の文と未読のスレッドを全期間で取り出す。

**全期間の実集計は CI には入れない** —— 手で走らせる道具で、入力は公開アーカイブの写しである。
CI では保存済みの公開 3 通と一時的な合成文脈で、話題と決定の語の折返しを実際の `threads` 出力に当てる。
キャッシュ先は `archive_census.py` と同じ形（`<list>-<YYYY>-<Month>.txt` を並べた
ディレクトリ）。

使い方:
    DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_decision_statements.py rules <out.json>
    DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_decision_statements.py threads <out.json> [--pin]
    DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_decision_statements.py noreview <out.json>

`rules`: 下の DECIDERS の差出人の本文から、承認や適合について規則の形をした文を
抜き出す。`reviewer-positions.md` §1.140 はこの出力を読んだ記録である。

`threads`: 決める側の語数と通数の閾値を満たし、ドシエとの 8 語連鎖の一致が少ない会話を候補にする。
固定済みの候補は残し、同じ通数・語数の条件を満たす読了済みの会話も、語連鎖が増えただけでは外さない。
読了は READ-THREADS の記録から数える。rounds に通があるだけでは読了にせず、
「rounds に在るが READ-THREADS に無い」候補を別に出す。未読の候補であって、未読の証明ではない。
`threads` は隣に `<out>.unquoted-decider.json` も出す (2026-11-15): 候補の外 (会話全体のドシエ一致が閾値以上) の
会話のうち、決める側の通で、その通単独ではドシエに 8 語連鎖が 1 つも無いもの (40 語以上) を会話ごとに並べる。
**「引いていない」であって「読んでいない」ではない** —— 読んでも引かなかった通も出る。母数 (候補・読了・AS-OF の数) は
動かさない。ドシエが一部だけ引いた大きな会話 (ModelGo 約 120 通) の残りの通が、どの一覧にも出なかった穴を埋める。
各通は [日付, 差出人, 語数, 写しの file 名, Message-ID, 点, 当たった B] (file 名と Message-ID は 2026-11-16・2f の依頼: 件名を
書き換えた通を写しから引く。点と B は 2026-11-23・d7 の依頼)。**点 = B_TOPICS の語に当たった回数** (読む順の目安)。
段落内の折返しと空白を畳んで数え、空段落・除いた引用行・通の境界は越えない。
隣に `<out>.unquoted-decider.ranked.tsv` (通ごとの順位表・点の降順・日付・Message-ID で決定的) も出す。読んだ節は
「ranked.tsv の 1〜N 位」と書けば、次の人が同じ通を引き直せる。

`noreview` の会話は review の通だけを件名ごとに日時順で並べ、直前の通から90日を超える空白で分ける。
同じ件名の別年の提出を最初の1件へ潰さず、各会話の最初の通だけを見る。日付不明なら出力前に止まる。
会話の分割は提出の同一性を認定しない。結果は原文で確かめる。以下の13件/23件は過去の測定で、再測の値ではない。

`noreview`: `license-review` の提出 (件名が For Approval / Approval / Submission の
スレッドの最初の通) から、法的レビューの不在を述べた可能性のある文を抽出する。
作者が「弁護士ではない」「IANAL」と述べたことや、弁護士が起草していないことだけでは、
他の人によるレビューの不在を導けない。その形を不在の代わりには数えない。
2026-11-08 の旧パターンは提出200件から13件を拾ったが、作者の職業・起草者の形も含んでいた。
これは当時の候補数で、レビュー不在の確認済みの下限ではない。現在のパターンで全アーカイブを
再測定した数ではない。`review-rules.md` §1.141 の手読みの記録は別の測定である。
不在を別の言い回しで書いた提出、後続の通でだけ述べた提出、件名に提出の語を持たない提出は
拾わない。語が一致しても引用・否定・時点の文脈を人が確かめる。自動出力は確認済み件数ではない。

**候補は網羅ではない。** 正規表現なので言い回しが違う文は取りこぼす。差出人の名前は
議事録の出席者と主な審査者から手で選んだ。
"""
import collections
import datetime
import email.errors
import email.header
import email.utils
import hashlib
import glob
import json
import os
import pathlib
import re
import subprocess
import sys
from _lib_mbox_envelope import ENVELOPE

CACHE = pathlib.Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", "archive-cache"))
REPO = pathlib.Path(__file__).resolve().parents[2]
SPLIT = ENVELOPE
# 名前は語の境で照らす (2026-11-23・d7 の報告・fc): 部分一致だったので "Randal" (Allison Randal 氏) が Randall Burns 氏
#   (randall_burns at yahoo.com・2002 の RPL) を、"Rosen" が Jon Rosenberg 氏・Dave Rosenberg 氏を、"Villa" が Villan 氏を決める側に
#   数えていた (全 508 か月で 3 人・計 31 通)。"Mallet" は Steve Mallett 氏の綴りの誤りで、部分一致で当たっていた (**2026-11-24 訂正**: 旧文は Mallett 氏を「理事」と書いたが根拠は無かった。
#   d7 の調べでは webmaster at opensource.org の署名だけが在る —— 下の「根拠の状態」を見よ)
# 根拠の状態 (2026-11-24・d7 が archive の本人の文と署名・rounds の議事録で当てた。OSI のページは取っていない):
#   外した —— Sado (OSI の委員ではない・ドシエ L711・#4011)・Dolan (Linux Foundation・OpenMDW の提出側)・Wheeler (David A. Wheeler と
#   別人の 2 人に当たり、どちらにも OSI の役の文が無い)・Oliver (66 通に OSI の役の自称が無い)。
#   根拠あり —— Weerawarana ("Director; Open Source Initiative"・2006)・Asay ("I'm an OSI board member"・2006-11)・Colannino と
#   Blondelle (理事会の議事録の "Board members:")・Mathur ("I used to be one"・2008-08。在任の年は不明)・Vidal (事務局・moderator。
#   委員・理事ではない)。
#   2026-11-24 の 2 回目 (6c が全 508 か月で当てた) —— 外した: Greant (OSI Editor・2007-11。本人の Editor's Handbook は役を
#   "primarily an administrative, ombuds" と言い、決めるのは理事会)・Mallett (webmaster・2001〜02。Nelson 氏 "Steve Mallett, our
#   webmaster")・Langel (2020 年の理事選の候補で落選・2020-03 の license-discuss)。根拠あり (弱い): Souza (license-discuss 2005-08-22 に
#   「理事ではない」と言われての本人の返信 "not everyone on the board will be directly involved in every activity …")。
#   根拠も別の役の根拠も見つけられない (推測で外さず残す) —— Garbee (From は 2007-09-05 の 1 通で役の文が無い)。Gune・Freund・Nwakanma は
#   From に当たる通が 0。ここに名前を足すときは、在任の根拠 (本人の文・署名・議事録) を 1 行で書く
DECIDERS = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in [
    "Tiemann", "Danese Cooper", "Coar", "Radcliffe", "Rishab", "Souza", "Nelson", "Nwakanma",
    "Alolita", "Tracy Hinds", "Maracke", "Piana", "Aniszczyk", "Choudhury", "Carrez", "Majerus",
    "Prabhakar", "Blondelle", "Berkus", "Gune", "Garbee", "Suehle", "Michlmayr",
    "Asay", "Weerawarana", "Deb Bryant", "Colannino", "Maffulli", "Freund", "Raymond",
    "DiBona", "Mathur", "Chestek", "Fogel", "Chris Lamb", "Nicholson", "Phipps",
    "Hashman", "Liambotis", "Josh Simmons", "Vignoli", "Zacchiroli", "Villa", "Rosen", "Perens",
    "Fontana", "McCoy", "Behlendorf", "Vidal", "Kuhn", "Randal",
    "Milinkovich",
    # 2026-11-16 (2f の発見): OSI の公の宛名 (opensource.org) で書いていた 3 人が漏れていた —— Jim Jagielski 氏 (理事)、
    #   Patrick Masson 氏 (General Manager & Director)、VM (Vicky) Brasseur 氏 (理事)。足すと候補が 4 本増え、「未読 0」は
    #   漏れのぶん狭い範囲の 0 だった
    "Jagielski", "Masson", "Brasseur",
]) + r")\b")
# 決める側の宛名 (2026-11-23・d7 の実測): DECIDERS は表示名を大小文字を区別して照らすので、表示名が小文字・アドレスだけ・
#   MIME 符号化の通 (全 508 か月で約 224 通: "bruce at perens.com (bruce at perens.com)" 121・"(Josh berkus)" 72・
#   "lrosen at rosenlaw.com" 9・"carlo at piana.eu (Carlo)" 9 ほか) が落ち、候補と unquoted-decider の外にいた。名前を re.I に
#   すると短い姓 (Villa・Oliver・Dolan …) の誤検出が増えるので、本人のアドレスで照らし、MIME の表示名は decode してから照らす
DECIDER_ADDRS = re.compile(r"\b(?:bruce at perens\.com|josh at postgresql\.org|lrosen at rosenlaw\.com|carlo at piana\.eu"
                           r"|osi-review at piana\.eu|nelson at crynwr\.com|mdtiemann at gmail\.com|bkuhn at ebb\.org"
                           r"|coar at opensource\.org|massonpj at \S+|pamela at chesteklegal\.com|mccoy at lexpan\.law)\b", re.I)


def decode_sender(sender: str) -> str:
    """From の MIME 符号化 (=?utf-8?…?=) を解いた文字列。解けなければそのまま。"""
    try:
        return str(email.header.make_header(email.header.decode_header(sender)))
    except (ValueError, LookupError, email.errors.HeaderParseError):
        return sender


def is_decider(sender: str) -> bool:
    d = decode_sender(sender)
    return bool(DECIDERS.search(d) or DECIDER_ADDRS.search(d))


FP_LINE = "# census-definition: "
INPUT_LINE = "# census-input-sha256: "
INPUTS_NAME = "THREAD-CANDIDATES-INPUTS.json"


def archive_input_hashes(cache=None):
    """候補の生成に使う月次fileの集合と、その全bytesのhash。"""
    paths = sorted(pathlib.Path(cache or CACHE).glob("license-*.txt"))
    if not paths:
        raise ValueError("候補を作るアーカイブ入力が無い")
    return {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}


def archive_input_digest(hashes):
    return hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def pin_candidate_inputs(licenses, hashes):
    """実際に読んだ入力集合を保存する。候補分冊には返したdigestを同時に記録する。"""
    target = licenses / INPUTS_NAME
    target.write_text(json.dumps({"schemaVersion": 1, "files": hashes}, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    mirror = licenses.parent / "docs/files/LICENSES" / (INPUTS_NAME + ".md")
    if not mirror.exists():
        mirror.parent.mkdir(parents=True, exist_ok=True)
        mirror.write_text("---\nfile: LICENSES/" + INPUTS_NAME + "\naudience: ai, human, auditors\nlast-updated: "
                          + datetime.datetime.now(datetime.timezone.utc).date().isoformat()
                          + "\ncanonical-ref: .github/scripts/census_decision_statements.py\n---\n\n# 候補一覧を作った取得入力\n\n"
                          "## What\n\nthreads --pin が実際に読んだ月次file名とSHA-256。候補分冊もこの集合のdigestを持つ。\n\n"
                          "## Why\n\n提出の日に、候補を作った入力と現在のcacheが同じかを確かめる。\n\n"
                          "## How\n\ncacheを更新したらthreads --pinを実行し、候補分冊・この記録・mirrorを一緒に保存する。\n\n"
                          "## Constraints\n\n取得元の真正性や読了を証明しない。手でhashを合わせずcensusを実行する。\n\n"
                          "## Change impact\n\n未読数と読了記録は別であり、この記録を更新しても読了にはならない。\n", encoding="utf-8")
    print(f"候補の取得入力 {len(hashes)} file: {target} とそのmirrorを候補分冊と一緒に保存する")
    return archive_input_digest(hashes)


def candidate_input_problems(licenses=None, cache=None):
    """候補の入力記録・分冊の印・現在cacheの集合と内容を照合する。旧一覧は未確認とする。"""
    licenses = licenses or (REPO / "LICENSES")
    target = licenses / INPUTS_NAME
    try:
        record = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"候補を作った取得入力の記録が無いか読めない ({target.name}: {exc})。threads --pin で実入力から再作成する"]
    hashes = record.get("files") if isinstance(record, dict) else None
    if (not isinstance(hashes, dict) or not hashes or record.get("schemaVersion") != 1
            or any(not isinstance(name, str) or pathlib.Path(name).name != name or not name.startswith("license-")
                   or not name.endswith(".txt") or not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value)
                   for name, value in hashes.items())):
        return [f"{target.name} の入力集合/hashを確認できない。threads --pin で再作成する"]
    digest, bad = archive_input_digest(hashes), []
    files = set(split_files("THREAD-CANDIDATES", licenses)) | {
        split_file_for("THREAD-CANDIDATES", start, licenses) for start in ("0000", READ_THREADS_SPLIT)}
    for path in sorted(files):
        try:
            marks = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith(INPUT_LINE)]
        except (OSError, UnicodeError) as exc:
            bad.append(f"{path.name} の入力hashを読めない: {exc}")
            continue
        if marks != [INPUT_LINE + digest]:
            bad.append(f"{path.name} の入力hashが無い・重複する・取得入力の記録と違う。旧一覧は確認不能なのでthreads --pinを実行する")
    try:
        current = archive_input_hashes(cache)
    except (OSError, ValueError) as exc:
        return bad + [f"現在のcacheを候補の取得入力と照合できない: {exc}"]
    missing, added = sorted(hashes.keys() - current.keys()), sorted(current.keys() - hashes.keys())
    changed = sorted(name for name in hashes.keys() & current.keys() if hashes[name] != current[name])
    if missing or added or changed:
        bad.append(f"候補生成後に取得入力が変わった (欠落 {missing[:5]} / 追加 {added[:5]} / 本文変更 {changed[:5]})。"
                   "同じcacheでthreads --pinを回し直してから未読を確かめる")
    return bad


def definition_fingerprint() -> str:
    """候補の定義 (決める側・会話の切り方・閾値) の指紋。THREAD-CANDIDATES の見出しに書き、定義を変えたのに一覧を作り直して
    いない形を Check 498 (h2) が止める (2026-11-23・6d: 古い一覧を読んで「未読 0」を返す gate は「無いと黙る」と同じ形)。"""
    parts = [DECIDERS.pattern, DECIDER_ADDRS.pattern, SPLIT.pattern, str(GAP_DAYS), str(CANDIDATE_MIN), str(UNQUOTED_MIN)]
    # 2026-12-01 (ec91d6): 定数だけの指紋は、件名の正規化 (strip_subject_history / subject_key / title_key)・通の切り出し
    # (messages / own_text)・会話の切り方 (conversations / _iso)・候補の選び方 (candidate_rows) の code を変えても動かなかった。
    # 別の AI の PR 5411 (件名の "was …" の畳み込みを絞る) で候補が 848 → 850 に動いたのに指紋は同じで、Check 498 (h2) は
    # 黙っていた。関数の AST (docstring と注釈を除く) を指紋に含める —— 動きを変えない注釈の編集では変わらず、
    # 動きを変える編集では変わる。変えたら `threads --pin` で一覧の見出しを書き直す。
    # 関数の AST の dump は Python の版で文字列が変わる (3.9 と 3.12 で別の指紋になり、CI の 498 (h2) が赤くなった・12-01)。
    # 版に依らないよう、docstring と注釈だけの行を除いた source の文字列を hash する。
    import ast, inspect
    # 2026-12-02 (adopt-rest-A): 束で入った PR が件名の鍵・会話の切り方を helper へ出した (5141 の subject_key → decode_sender・
    # conversation_span、5420 の exceeds_conversation_gap)。列挙した関数の source だけを hash すると、helper を変えても指紋が
    # 動かない同じ穴に戻るので、その helper と通の切り出し (mailbox_messages) も含める。
    for fn in (messages, mailbox_messages, own_text, strip_subject_history, decode_sender, subject_key, title_key, _iso,
               conversation_span, exceeds_conversation_gap, conversations, candidate_rows):
        lines = inspect.getsource(fn).splitlines()
        tree = ast.parse("\n".join(lines))
        drop = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
                first = node.body[0]
                if isinstance(first, ast.Expr) and isinstance(getattr(first, "value", None), ast.Constant) and isinstance(first.value.value, str):
                    drop.update(range(first.lineno - 1, first.end_lineno))
        kept = [ln.rstrip() for i, ln in enumerate(lines) if i not in drop and ln.strip() and not ln.lstrip().startswith("#")]
        parts.append("\n".join(kept))
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:16]


RULE = re.compile(r"""(
 \b(?:osi|we|the\ board|the\ committee|lrc|board|committee)\b[^.?!\n]{0,60}\b(?:will\ not|won't|wouldn't|would\ not|cannot|can't|should\ not|shouldn't|must\ not|never|refuse[sd]?|reject(?:s|ed)?|decline[sd]?|don't|do\ not|does\ not|doesn't|did\ not)\b[^.?!\n]{0,60}\b(?:approv\w+|certif\w+|accept\w*|list\w*)\b
 |\b(?:should|must|cannot|can't|could)\ (?:not\ )?be\ (?:approved|rejected|disapproved|certified)\b
 |\b(?:not|isn't|never)\ (?:an?\ )?(?:open[- ]source|osd[- ](?:compliant|conformant)|approvable|osi[- ]approvable)\b
 |\b(?:violat\w+|fail\w*|conflict\w*|incompatible|inconsistent|contrar\w+|breach\w*)\b[^.?!\n]{0,50}\bOSD\b
 |\bOSD\s*(?:\#|section\s*|clause\s*|§\s*)?\d+\b
 |\bnot\ (?:an?\ )?(?:acceptable|permissible|allowed)\b[^.?!\n]{0,40}\b(?:licen[sc]e|OSD|open\ source)\b
 |\b(?:reason|grounds?|basis)\ (?:to|for)\ (?:reject\w*|disapprov\w*|den\w+|refus\w*)\b
 |\b(?:licen[sc]e|document|text)\b[^.?!\n]{0,40}\b(?:must|has\ to|needs?\ to|should\ have|is\ required\ to|may\ not|cannot)\b[^.?!\n]{0,60}
)""", re.I | re.X)
CONDITION = re.compile(
    r"copyleft|reciproc|source code|AGPL|\bGPL\b|network|SaaS|field of use|discriminat|commercial"
    r"|royalt|fee\b|export|military|endorse|SSPL|data portab", re.I)
# 候補の外で読む話題の語 (2026-11-12・portfolio-00 の依頼): 候補は「決める側が書いた会話」で選ぶので、撤回と放棄の
#   最も古い記録 (2000 年の "Wired Article on the GPL" 41 通など、理事が 1 人も書いていない会話) は語に関係なく外れる。
#   母数 (AS-OF の「候補 N 本」) は変えず、別の一覧として出す。irrevocable / non-revocability は revoc に含まれる
TOPIC = re.compile(r"revo[ck]|abandon", re.I)
TOPIC_MIN = 3   # 会話の本文 (引用を除く) で話題の語に当たる回数の下限
# register の論点 (ACD-OSI-BOTTLENECKS.md の B1〜B15) ごとの英語の語 (2026-11-12・portfolio-00 の (1))。語は portfolio-9b が
#   各 B の見出しから選んだもので、register の判断ではない。決める側が書いた文に当たった論点の数で未読を並べる
B_TOPICS = {
    "B1": r"legal review|lawyer|attorney|\bcounsel\b|drafted by",
    "B2": r"track record|adoption|\bin use\b|community of use|projects? (?:using|that use)|used by",
    "B3": r"\blength\b|too long|wordy|verbose|complexity",
    "B4": r"public domain|dedicat|waiver|fall-?back|\bcc0\b",
    "B7/B10": r"\bpatent",
    "B8": r"moral rights?",
    "B9": r"database|sui generis",
    "B10": r"proliferat|duplicat|redundan|substantially similar|already approved",
    "B11": r"\bspdx\b",
    "B12": r"\bsteward|upgrade clause|successor",
    "B14": r"ai[- ]generated|\bllm\b|chatgpt|generated by (?:an? )?ai|drafted by (?:an? )?ai|ai slop",   # 後の 2 つは 00 の #292 の型 (11-12)
    "B15": r"hardware|\bfonts?\b|non-software|scope of the osd|model weights|\bai model",
}
# 決める側の文書の形 (2026-11-12・portfolio-00 の依頼): 最初の通を決める側が書き、その本文に勧告・議決・承認・却下の
#   語がある会話。2004 年の委員会報告 3 本のように、未読のうちこの形の会話がいちばん基準を運んでいた
DECISION = re.compile(r"\bRecommend(?:ation|ed)?\s*:|\bboard (?:has )?(?:voted|approved|rejected|resolved|agreed)\b"
                      r"|\b(?:not )?approved\b|\brejected\b|\bmotion (?:to|carried|passed)\b|\bresolution\b"
                      r"|\bLicense Committee [Rr]eport\b", re.I)
# 途中の通にだけ当てる出来事の形 (2026-11-12・portfolio-00 の測定): bare の approved は「途中に決める側」82 本のうち 68 本を
#   "OSI-approved licenses" や仮定の "would be approved" だけで入れていた。最初の通が決める側という強い条件がある
#   「決める側の文書の形」は DECISION のまま (絞ると 6 本が落ちた)
DECISION_EVENT = re.compile(r"\bRecommend(?:ation|ed)?\s*:|\bboard (?:has |have |had )?(?:voted|approved|rejected|resolved|agreed)\b"
                            r"|\b(?:was|were|has been|have been|had been|got|is now)\s+(?:not\s+)?(?:approved|rejected)\b"
                            r"|\bwe (?:have |had )?(?:approved|rejected)\b|\b(?:the )?OSI (?:has|have|had) (?:approved|rejected)\b"
                            r"|\bthe OSI rejected\b|\bmotion (?:to|carried|passed)\b|\bboard resolution\b|\bresolved that\b"
                            r"|\bLicense Committee [Rr]eport\b", re.I)


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def _chrono(path):
    """`<list>-<YYYY>-<Month>.txt` を時系列で並べる鍵。名前の辞書順では April が March より前に来て、
    返信を「最初の通」と取り違えた (2026-11-08 に noreview の 23 件との照合で発覚)。"""
    m = re.search(r"-(\d{4})-([A-Za-z]+)\.txt$", path)
    return (path.rsplit("-", 2)[0], int(m.group(1)), MONTHS.index(m.group(2))) if m and m.group(2) in MONTHS else (path, 0, 0)


def mailbox_messages(text: str, source: str) -> list[tuple[str, str]]:
    r"""1か月の取得物が mbox として読めなければ、0通へ縮めず停止する。

    >>> mailbox_messages('', 'empty.txt')
    Traceback (most recent call last):
        ...
    ValueError: empty.txt: mbox の開始を読めない（空・不正な取得物）
    >>> mailbox_messages('<html>fetch failed</html>', 'error.txt')
    Traceback (most recent call last):
        ...
    ValueError: error.txt: mbox の開始を読めない（空・不正な取得物）
    >>> mailbox_messages('From a at example.invalid  Mon Jan  1 00:00:00 2024\nFrom: a@example.invalid\n\n', 'valid.txt')[0][1]
    ''
    >>> mailbox_messages('From a at example.invalid  Mon Jan  1 00:00:00 2024\n', 'truncated.txt')
    Traceback (most recent call last):
        ...
    ValueError: truncated.txt: 1通目のヘッダ/本文境界か From 欄を読めない
    """
    marks = [m.start() for m in SPLIT.finditer(text)]
    if not marks or text[:marks[0]].strip():
        raise ValueError(f"{source}: mbox の開始を読めない（空・不正な取得物）")
    out = []
    for i, (a, b) in enumerate(zip(marks, marks[1:] + [len(text)]), 1):
        head, separator, body = text[a:b].partition("\n\n")
        if not separator or not field(head, "From"):
            raise ValueError(f"{source}: {i}通目のヘッダ/本文境界か From 欄を読めない")
        out.append((head, body))
    return out


def messages(input_hashes=None):
    # 写しが無いか空なら止める (2026-11-23・d7 の報告): import して回すと DOSSIER_ARCHIVE_CACHE が無いとき CACHE が cwd 相対の
    #   "archive-cache" になり、黙って 0 通を返した (「該当 0」と読みかけた)。「無いと黙る」gate は RED にする
    paths = sorted(glob.glob(str(CACHE / "license-*.txt")), key=_chrono)
    if not paths:
        raise SystemExit(f"STOP: アーカイブの写しが無いか空 ({CACHE.resolve()})。DOSSIER_ARCHIVE_CACHE=<写しの dir> を付ける")
    for path in paths:
        data = pathlib.Path(path).read_bytes()
        if input_hashes is not None:
            input_hashes[os.path.basename(path)] = hashlib.sha256(data).hexdigest()
        text = data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
        try:
            parsed = mailbox_messages(text, path)
        except ValueError as exc:
            raise SystemExit(f"STOP: アーカイブの写しを完全に読めない: {exc}") from exc
        for head, body in parsed:
            yield os.path.basename(path), head, body


def field(head, name):
    r"""ヘッダ名の大小文字・コロン後の空白・折返しに依らず同じ欄を読む。

    RFC 5322 §§2.2.3 / 3.6 / 4.5 の構文。本文や X-From は From ではない。

    >>> field("from:Bruce Perens\nSubject: Test", "From")
    'Bruce Perens'
    >>> field("FROM:\tBruce Perens", "From")
    'Bruce Perens'
    >>> field("From:\n Bruce Perens", "From")
    'Bruce Perens'
    >>> field("From : Bruce\r\n\tPerens", "From")
    'Bruce Perens'
    >>> field("date:Mon, 01 Jan 2024 00:00:00 +0000", "Date")
    'Mon, 01 Jan 2024 00:00:00 +0000'
    >>> field("message-id:<one@example.test>", "Message-ID")
    '<one@example.test>'
    >>> field("X-From: Other\nSubject: Test\n\nFrom: Bruce Perens", "From")
    ''
    >>> field("Subject: First\n continuation\nDate: Later", "Subject")
    'First continuation'
    """
    header = head.replace("\r\n", "\n").split("\n\n", 1)[0]
    m = re.search(rf"^{re.escape(name)}[ \t]*:[ \t]*(.*(?:\n[ \t].*)*)", header, re.M | re.I | re.ASCII)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def own_text(body, *, preserve_gaps=False):
    kept = []
    for line in body.split("\n"):
        # Outlook の形 ("-----Original Message-----" の後に ">" の無い引用) は、引いた別人の文を本人の文として拾う
        #   (1c が 2026-11-15 に McCoy Smith 氏の通の中の Temeles 氏の文で踏んだ)
        if line.startswith("-------------- next part") or re.match(r"\s*-{3,}\s*Original Message\s*-{3,}", line, re.I):
            break
        if not re.match(r"\s*(>|\|)", line) and not re.match(r".*wrote:\s*$", line):
            kept.append(line)
        elif preserve_gaps:
            # 複語を探すとき、除いた引用・導入行の前後を隣り合う語へ変えない。
            kept.append("")
    return "\n".join(kept)


def strip_subject_history(subject):
    """明示された旧件名の印だけを外し、普通の英文の was を切らない。

    >>> strip_subject_history('Why the licence was approved')
    'Why the licence was approved'
    >>> strip_subject_history('Was the licence approved?')
    'Was the licence approved?'
    >>> strip_subject_history('New subject (was Old subject)')
    'New subject'
    >>> strip_subject_history('New subject WAS: Old subject')
    'New subject'
    >>> strip_subject_history('New subject [Was: Old subject]')
    'New subject'
    >>> strip_subject_history('OSI mark. was[Re: Backlog assistance?]')
    'OSI mark. was[Re: Backlog assistance?]'
    >>> strip_subject_history('MS-PL/GPL compatibility, was Re: For Approval: Microsoft Permissive License')
    'MS-PL/GPL compatibility'
    >>> strip_subject_history('was about Server-Side license but is about copyleft')
    'was about Server-Side license but is about copyleft'

    2026-12-01 (ec91d6・別の AI の PR 5411 を直して採る): 元の PR は「(was …」「[was …」「was: …」だけを旧件名の印と
    読んだが、2007-08-21 の "MS-PL/GPL compatibility, was Re: For Approval: …" のように「, was Re:」で件名を替える通が
    アーカイブに在り、PR のままだと旧い一覧で 1 本だった会話が 2 本に割れて「未読」が 1 増えた。コンマの後の
    "was Re:" / "was Fwd:" も印として外す。文頭の "was about …" は英文なので切らない (旧 regex はこれを空にして会話を落としていた)。
    """
    return re.sub(r"\s*(?:[\[(]\s*was\b|\bwas\s*:|,\s*was\s+(?:re|fwd?|aw)\s*:).*$", "", subject, flags=re.I).strip()


def own_paragraphs(body):
    """読む順の語を探す本人の段落。折返しは畳み、引用・空段落を越えない。"""
    text = own_text(body, preserve_gaps=True)
    return [" ".join(p.split()) for p in re.split(r"\n[ \t]*\n", text.replace("\r\n", "\n")) if p.strip()]


def b_topic_counts(body):
    """本人本文の段落ごとに、読む順の目安となる語の回数を数える。

    段落や別々の通の末尾と先頭をつないで複語を作らない。
    """
    paragraphs = own_paragraphs(body)
    return {b: sum(len(re.findall(rx, p, re.I)) for p in paragraphs) for b, rx in B_TOPICS.items()}


def subject_key(subject):
    """MIME 件名を復号してから返信・リストの印を除く。符号化された語を捨てない。

    >>> subject_key('[License-review] =?utf-8?q?For_Approval_=E2=80=93_CERN_OHL?=')
    'For Approval – CERN OHL'
    >>> title_key('=?utf-8?b?TGljZW5zZSByZXZpZXc=?=') == title_key('License review')
    True
    >>> subject_key('Re: [License-review] Plain subject')
    'Plain subject'
    """
    s = decode_sender(subject)  # From と同じ MIME ヘッダの復号を使う。
    s = re.sub(r"^((\[[^\]]*\]|Re:|RE:|Fwd:|FW:|Aw:|AW:)\s*)+", "", s)
    s = strip_subject_history(s)
    s = re.sub(r"^((\[[^\]]*\]|Re:|RE:)\s*)+", "", s).strip()
    return s


def rules(out):
    found, seen, total = [], set(), 0
    for name, head, body in messages():
        total += 1
        sender = field(head, "From")
        if not is_decider(sender):
            continue
        try:
            when = email.utils.parsedate_to_datetime(field(head, "Date")).date().isoformat()
        except (TypeError, ValueError):
            when = "?"
        flat = re.sub(r"\s+", " ", own_text(body))
        for sentence in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'(*])", flat):
            if 25 < len(sentence) and RULE.search(sentence):
                # 末尾の条件・否定や条番号の句読点も規則文の一部。先頭90字だけで同じ文にしない。
                key = " ".join(sentence.split()).casefold()
                if key not in seen:
                    seen.add(key)
                    found.append({"date": when, "from": sender, "subject": subject_key(field(head, "Subject")),
                                  "file": name, "sentence": sentence,
                                  "about_conditions": bool(CONDITION.search(sentence))})
    json.dump(found, open(out, "w"), ensure_ascii=False, indent=0)
    conditions = sum(1 for f in found if f["about_conditions"])
    print(f"messages {total}; sentences {len(found)}; about conditions {conditions}; others {len(found) - conditions}")


def grams(text, n=8):
    words = re.sub(r"[^a-z0-9]+", " ", text.lower()).split()
    return (hash(" ".join(words[i:i + n])) for i in range(max(0, len(words) - n + 1)))


def title_key(subject):
    """同じ先頭90字を持つ別件名も、完全な正規化鍵で区別する。

    >>> title_key('x' * 90 + ' Alpha') == title_key('x' * 90 + ' Beta')
    False
    >>> title_key('Re: [License-review] Full subject') == title_key('Full subject')
    True
    """
    return re.sub(r"[^a-z0-9]+", " ", subject_key(subject).lower()).strip()


CANDIDATES = REPO / "LICENSES" / "THREAD-CANDIDATES.txt"
CANDIDATE_MIN = (3, 120)  # 候補の会話: 通の数と、決める側の語数の下限
UNQUOTED_MIN = 40  # 決める側の未引用の通として数える最小の語数 (挨拶・受領の一言を除く)


def _list_keys(path):
    """READ-THREADS.txt / THREAD-CANDIDATES.txt の形 (`<日付>\\t<件名>`・# で始まる行は見出し) の件名の key。"""
    keys = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            if line.strip() and not line.startswith("#") and "\t" in line:
                date, title = line.rstrip("\n").split("\t", 1)
                k = title_key(title)
                if len(k) >= 6:
                    keys.setdefault(k, (date, title))
    return keys


def _when(date):
    """Date 欄を比べられる時刻にする (タイムゾーンの無いものは UTC と読む)。読めなければ None。"""
    try:
        t = email.utils.parsedate_to_datetime(date)
    except (TypeError, ValueError, IndexError):
        return None
    return t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)


def _iso(date):
    try:
        return email.utils.parsedate_to_datetime(date).date().isoformat()
    except (TypeError, ValueError, IndexError):
        return (date or "")[:10]


def listed_titles():
    """`LICENSES/READ-THREADS.txt` の件名 (候補の一覧から読んだもの・rounds を置かずに読んだものを含む・
    portfolio-00 が 2026-11-09 に置いた)。"""
    keys = set()
    for listed in read_threads_files():
        for line in open(listed, encoding="utf-8"):
            if line.strip() and not line.startswith("#") and "\t" in line:
                k = title_key(line.rstrip("\n").split("\t", 1)[1])
                if len(k) >= 6:
                    keys.add(k)
    return keys


def rounds_titles():
    """rounds/ に逐語で置いた通の件名。1 通だけ置いた別スレッドの件名も入るので、読了には数えない (2026-11-09)。"""
    keys = set()
    for path in (REPO / "LICENSES" / "rounds").glob("*.txt"):
        # 折り返した件名 (RFC 5322 の folding・次の行が空白で始まる) をつないで読む (2026-11-12): 1 行目だけを
        #   読むと "Draft of new OSI licenses landing page;⏎\tplease review." が "please review" を落とした別の鍵になり、
        #   rounds に置いた会話が「rounds に在るが READ-THREADS に無い」の照合から外れた (rounds の 100 file・408 件の件名)
        for m in re.finditer(r"^Subject:[ \t]*(.+(?:\n[ \t]+\S.*)*)", open(path, errors="replace").read(), re.M):
            k = title_key(" ".join(m.group(1).split()))
            if len(k) >= 6:
                keys.add(k)
    return keys


SUBMISSION = re.compile(r"for (?:legacy )?approval|\bapproval\b|submission|submitting", re.I)
NO_REVIEW = re.compile(r"""(
 \bno\ (?:formal\ |professional\ |external\ )?legal\ (?:reviews?|advice|counsel|analys[ie]s)\b
 |\b(?:has|have)(?:\ not|n't)\ (?:yet\ )?been\ (?:any\ |a\ )?(?:formal\ |external\ |professional\ )?legal\ (?:reviews?|analys[ie]s)\b
 |\b(?:has|have)(?:\ not|n't)\ (?:yet\ )?(?:had|undergone|received)\ (?:a\ |any\ )?(?:formal\ |external\ )?legal\ (?:reviews?|analys[ie]s)\b
 |\bnot\ (?:been\ |yet\ been\ )?(?:legally\ )?(?:reviewed|vetted|checked)\ by\ (?:a\ |an\ |any\ )?(?:lawyer|attorney|counsel|legal)
 |\bnot\ (?:been\ |yet\ been\ )?legally\ (?:reviewed|vetted)\b
 |\bwithout\ (?:any\ )?(?:legal|lawyer|attorney)\ (?:review|input|advice|help)\b
 |\blegal\ review\s*:\s*(?:none|no)\b
)""", re.I | re.X)


def no_review_sentences(text: str) -> list[str]:
    """レビュー不在の明示を探す。作者の職業や起草者だけから不在を導かない。

    >>> no_review_sentences('I am not a lawyer. This licence has been reviewed by counsel.')
    []
    >>> no_review_sentences('IANAL. External legal review was performed.')
    []
    >>> no_review_sentences('Drafted by lawyer: no. Reviewed by lawyer: yes.')
    []
    >>> no_review_sentences('This licence was not drafted by a lawyer, but counsel reviewed it.')
    []
    >>> no_review_sentences('Legal review: none.')
    ['Legal review: none.']
    >>> no_review_sentences('This licence has not been reviewed by a lawyer.')
    ['This licence has not been reviewed by a lawyer.']
    """
    return [x for x in re.split(r"(?<=[.?!])\s+", text) if NO_REVIEW.search(x)]


def submission_first_messages():
    """review の提出候補を会話ごとに分け、各会話で最初の通だけを返す。"""
    by_key = collections.defaultdict(list)
    for name, head, body in messages():
        if not name.startswith("license-review"):
            continue
        title = subject_key(field(head, "Subject"))
        if not SUBMISSION.search(title):
            continue
        when = _when(field(head, "Date"))
        if when is None:
            raise SystemExit(f"STOP: 提出候補の Date が読めず最初の通を選べない: {name}: {title}")
        by_key[title_key(title)].append((when, name, head, body))
    first = []
    for group in by_key.values():
        previous = None
        for when, name, head, body in sorted(group, key=lambda row: row[0]):
            # 空白は先頭からでなく、直前の通から測る。長いが続いている会話を再提出にしない。
            if previous is None or exceeds_conversation_gap(when - previous):
                first.append((name, head, body))
            previous = when
    return first


def noreview(out):
    first, found = submission_first_messages(), []
    for name, head, body in first:
        title = subject_key(field(head, "Subject"))
        flat = re.sub(r"\s+", " ", own_text(body))
        hits = no_review_sentences(flat)
        if hits:
            found.append({"date": field(head, "Date"), "from": field(head, "From"), "subject": title,
                          "file": name, "sentences": [h[:300] for h in hits[:3]]})
    json.dump(found, open(out, "w"), ensure_ascii=False, indent=0)
    print(f"submissions (first messages) {len(first)}; possible statements of no legal review {len(found)} (candidates; read the context)")


GAP_DAYS = 90


READ_THREADS_SPLIT = "2010"  # これより前に始まった会話は <stem>.txt、以後は <stem>-2010.txt


def split_files(stem, licenses=None):
    """年で分けた一覧の file (`LICENSES/<stem>*.txt`)。2026-11-16 に 1,000 行の上限 (Check 365) の手前で会話の始まりの年で
    2 つに分けた (READ-THREADS は 50 の報告、THREAD-CANDIDATES は 50 の勧め)。読む側はここを通し、書く側は split_file_for で選ぶ。"""
    base = licenses or (REPO / "LICENSES")
    return sorted(base.glob(f"{stem}*.txt"))


def split_file_for(stem, start, licenses=None):
    """会話の始まりの日付 start の行を置く file。"""
    base = licenses or (REPO / "LICENSES")
    return base / (f"{stem}.txt" if start < READ_THREADS_SPLIT else f"{stem}-{READ_THREADS_SPLIT}.txt")


def split_rows(stem, licenses=None):
    """年で分けた一覧の全 file の行 [(件名の key, 日付, 件名)]。"""
    return [r for f in split_files(stem, licenses) for r in _list_rows(f)]


def read_threads_files(licenses=None):
    return split_files("READ-THREADS", licenses)


def read_threads_file_for(start, licenses=None):
    return split_file_for("READ-THREADS", start, licenses)


def read_rows(licenses=None):
    """読了の全 file の行。"""
    return split_rows("READ-THREADS", licenses)


def candidate_rows(licenses=None):
    """候補の全 file (THREAD-CANDIDATES*.txt) の行。"""
    return split_rows("THREAD-CANDIDATES", licenses)


def _list_rows(path):
    """READ-THREADS.txt / THREAD-CANDIDATES.txt の行 [(件名の key, 日付, 件名)] (会話ごとに 1 行・同じ件名は複数行ありうる)。"""
    rows = []
    if path.exists():
        for line in open(path, encoding="utf-8"):
            if line.strip() and not line.startswith("#") and "\t" in line:
                date, title = line.rstrip("\n").split("\t", 1)
                if len(title_key(title)) >= 6:
                    rows.append((title_key(title), date, title))
    return rows


def reading_inventory_problems(licenses=None):
    """未読の差集合を数える前に、母数と読了の入力が揃い、現行定義で読めるか確認する。"""
    base, bad = licenses or (REPO / "LICENSES"), []
    for stem in ("THREAD-CANDIDATES", "READ-THREADS"):
        required = {split_file_for(stem, start, base) for start in ("0000", READ_THREADS_SPLIT)}
        files = set(split_files(stem, base)) | required
        seen = set()
        for path in sorted(files):
            if not path.is_file():
                bad.append(f"{path.name}: 必須の一覧が無い")
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeError) as exc:
                bad.append(f"{path.name}: 一覧を読めない ({exc})")
                continue
            if stem == "THREAD-CANDIDATES":
                stamps = [line[len(FP_LINE):].split() for line in lines if line.startswith(FP_LINE)]
                if len(stamps) != 1 or not stamps[0] or stamps[0][0] != definition_fingerprint():
                    bad.append(f"{path.name}: census の定義の指紋が欠ける・重複する・現行と違う。threads --pin で再作成する")
            for number, line in enumerate(lines, 1):
                if not line.strip() or line.startswith("#"):
                    continue
                date, sep, title = line.partition("\t")
                try:
                    valid_date = datetime.date.fromisoformat(date).isoformat() == date
                except ValueError:
                    valid_date = False
                key = title_key(title)
                if not sep or not valid_date or len(key) < 6:
                    bad.append(f"{path.name}:{number}: 日付と件名の行を読めない")
                    continue
                if split_file_for(stem, date, base) != path:
                    bad.append(f"{path.name}:{number}: 会話の始まりの年と分冊が違う")
                if (key, date) in seen:
                    bad.append(f"{path.name}:{number}: 同じ会話が重複している")
                seen.add((key, date))
        if stem == "THREAD-CANDIDATES" and not seen:
            bad.append("THREAD-CANDIDATES: 候補の母数を1件も読めない (未読0とは判断できない)")
    return bad


def inventory_selftest_errors():
    """一覧の消失・古い定義・壊れた行を未読0に見せないための対照。"""
    import tempfile
    failures = []
    for case in ("valid", "missing", "empty", "stale", "blank-stamp", "duplicate-stamp", "bad-date", "bad-row", "wrong-shard", "duplicate-row"):
        with tempfile.TemporaryDirectory() as td:
            base = pathlib.Path(td)
            for stem in ("THREAD-CANDIDATES", "READ-THREADS"):
                for date in ("2009-01-01", "2011-01-01"):
                    head = f"{FP_LINE}{definition_fingerprint()}\n" if stem == "THREAD-CANDIDATES" else "# read\n"
                    split_file_for(stem, date, base).write_text(head + f"{date}\tExample conversation\n", encoding="utf-8")
            path = split_file_for("THREAD-CANDIDATES", "2009", base)
            content = path.read_text(encoding="utf-8")
            if case == "missing":
                path.unlink()
            elif case == "empty":
                for p in split_files("THREAD-CANDIDATES", base):
                    p.write_text(f"{FP_LINE}{definition_fingerprint()}\n", encoding="utf-8")
            elif case != "valid":
                changes = {"stale": content.replace(definition_fingerprint(), "old"),
                           "blank-stamp": f"{FP_LINE}\n2009-01-01\tExample conversation\n",
                           "duplicate-stamp": content + f"{FP_LINE}{definition_fingerprint()}\n",
                           "bad-date": content.replace("2009-01-01", "2009-02-30"),
                           "bad-row": content + "not a row\n",
                           "wrong-shard": content.replace("2009-01-01", "2012-01-01"),
                           "duplicate-row": content + "2009-01-01\tExample conversation\n"}
                path.write_text(changes[case], encoding="utf-8")
            if bool(reading_inventory_problems(base)) != (case != "valid"):
                failures.append(f"inventory self-test: {case}")
    return failures


def conversation_span(group):
    """日付不明の通を末尾へ足しても、読める最後の時刻を失わない。

    >>> when = _when('Mon, 01 Jan 2024 12:00:00 +0000')
    >>> conversation_span([(when, 'Mon, 01 Jan 2024 12:00:00 +0000'), (None, 'unknown')])
    ('2024-01-01', datetime.datetime(2024, 1, 1, 12, 0, tzinfo=datetime.timezone.utc))
    >>> conversation_span([(None, 'unknown')])
    ('unknown', None)
    """
    return _iso(group[0][1]), max((message[0] for message in group if message[0] is not None), default=None)


def exceeds_conversation_gap(delta: datetime.timedelta) -> bool:
    """GAP_DAYS を越えた空白は、端数の日を切り捨てず別の会話にする。

    >>> exceeds_conversation_gap(datetime.timedelta(days=90, seconds=-1))
    False
    >>> exceeds_conversation_gap(datetime.timedelta(days=90))
    False
    >>> exceeds_conversation_gap(datetime.timedelta(days=90, seconds=1))
    True
    >>> exceeds_conversation_gap(datetime.timedelta(days=91))
    True
    """
    return delta > datetime.timedelta(days=GAP_DAYS)


def conversations(input_hashes=None):
    """件名 key ごとに通を時刻順に並べ、通と通の間が GAP_DAYS を越えるところで会話に切る (2026-11-11・portfolio-00 と
    決めた)。件名だけでまとめると、年をまたいで同じ件名の別の会話が 1 本になり、1 つを読むと別の会話まで読了に数えて
    未読を少なく出していた (候補の件名 778 本のうち 48 本が複数の会話を含み、23 本は読了と記録されていた)。
    戻り値は {key: [(会話の最初の通の日付 ISO, 最後に読める通の時刻 (全通不明なら None), [通…])]}。
    日付の読めない通は最初の会話に入れる。"""
    by_key = collections.defaultdict(list)
    for fname, head, body in messages(input_hashes):
        title = subject_key(field(head, "Subject"))
        key = title_key(title)
        if len(key) < 6:
            continue
        date = field(head, "Date")
        # 6・7 番目は通の在りか (写しの file 名と Message-ID・2026-11-16・2f の依頼): 件名を書き換えた通 (Re: の後の件名の
        #   変更・digest) は、件名と日付と差出人では写しから引けなかった (2021〜2023 年の 136 通のうち 71 通)
        by_key[key].append((_when(date), date, field(head, "From"), title, body, fname, field(head, "Message-ID")))
    convs = {}
    for key, v in by_key.items():
        groups, prev = [], None
        for x in sorted((x for x in v if x[0]), key=lambda x: x[0]):
            if prev is None or exceeds_conversation_gap(x[0] - prev):
                groups.append([])
            groups[-1].append(x)
            prev = x[0]
        undated = [x for x in v if not x[0]]
        if undated:
            (groups[0] if groups else groups.append([]) or groups[0]).extend(undated)
        convs[key] = [(*conversation_span(g), g) for g in groups]
    return convs


def message_key(sender, date, body, message_id):
    """通の重複は Message-ID で除く。無い通は差出人・時刻だけでは同一と決めない。

    >>> message_key('A', 'Mon, 01 Jan 2024 12:00:00 +0000', 'first', '<a@invalid>') == message_key('A', 'Mon, 01 Jan 2024 12:00:00 +0000', 'second', '<b@invalid>')
    False
    >>> message_key('A', 'Mon, 01 Jan 2024 12:00:00 +0000', 'body', '<a@invalid>') == message_key('A via another list', 'Mon, 01 Jan 2024 13:00:00 +0100', 'body plus list footer', '<a@invalid>')
    True
    >>> message_key('A', 'unknown', 'first', '') == message_key('A', 'unknown', 'second', '')
    False
    >>> message_key('A', 'Mon, 01 Jan 2024 12:00:00 +0000', 'same body', '') == message_key('A', 'Mon, 01 Jan 2024 13:00:00 +0100', 'same body', '')
    True
    >>> message_key('A', 'unknown', 'body', '(archive copy) <a@invalid>') == message_key('A', 'unknown', 'body', '<a@invalid>')
    True
    """
    mids = re.findall(r"<[^<>\s@]+@[^<>\s@]+>", message_id)
    if len(mids) == 1:
        return ("message-id", mids[0])
    return ("content", sender, _when(date) or date, " ".join(body.split()))


def threads(out):
    listed = subprocess.check_output(["git", "-C", str(REPO), "ls-files", "LICENSES"], text=True).split()
    seen_in_dossier = set()
    for rel in listed:
        if rel.endswith(".md") and "/rounds/" not in rel:
            seen_in_dossier.update(grams(open(REPO / rel, errors="replace").read()))
    input_hashes = {}
    convs = conversations(input_hashes)
    # 写しが無いと会話は 0 で、固定の行だけが「アーカイブに無い候補」として残り、AS-OF と同じ数 (候補 N 本のうち N 本) を
    #   それらしく出していた (2026-11-16・9b が DOSSIER_ARCHIVE_CACHE を渡さずに回し、誤った結論を 50 へ送った)。止まる
    if not convs:
        print(f"STOP: アーカイブの写しが読めない ({CACHE})。DOSSIER_ARCHIVE_CACHE=<写しの dir> を付ける")
        sys.exit(2)
    rows, topical = [], []
    for key, cs in convs.items():
        for start, _end, g in cs:
            seen, n, words, hits, topic, unquoted = set(), 0, 0, 0, 0, []
            for _t, date, sender, title, body, fname, msgid in g:
                identity = message_key(sender, date, body, msgid)
                if identity in seen:
                    continue
                seen.add(identity)
                n += 1
                text = own_text(body)
                own_hits = sum(1 for gm in grams(text) if gm in seen_in_dossier)
                hits += own_hits
                topic += len(TOPIC.findall(text))
                if is_decider(sender):
                    words += len(text.split())
                    # 決める側の通で、その通単独ではドシエに 8 語連鎖が 1 つも無いもの (2026-11-15・2f / 30 の報告):
                    #   候補の閾値は会話全体の一致で見るので、ドシエが一部だけ引いた大きな会話 (license-review の ModelGo・
                    #   約 120 通) は候補の外に出て、残りの決める側の通がどの一覧にも出なかった。短い通 (40 語未満) は除く
                    if own_hits == 0 and len(text.split()) >= UNQUOTED_MIN:
                        # 論点の点 (2026-11-23・d7 の依頼): B_TOPICS の語に当たった回数と、当たった B。§1.257 / §1.458 は
                        #   「論点の語で点数づけし上位から読んだ」と書いたが点の付け方が無く、上位 100 を再現できなかった
                        _bh = b_topic_counts(body)
                        unquoted.append((_iso(date), decode_sender(sender).split("<")[0].strip().strip('"'), len(text.split()), fname, msgid,
                                         sum(_bh.values()), sorted(b for b, n in _bh.items() if n)))
            # 通ごとの語の当たりの和集合。別の通どうしの境界で複語を作らない。
            row_b = sorted({b for x in g if is_decider(x[2])
                            for b, count in b_topic_counts(x[4]).items() if count})
            row = {"b_topics": row_b, "title": g[0][3], "first": g[0][1], "start": start, "key": key,
                   "messages": n, "decider_words": words, "dossier_hits": hits, "topic_hits": topic,
                   "decision_form": bool(g and is_decider(g[0][2])
                                         and any(DECISION.search(p) for p in own_paragraphs(g[0][4]))),
                   # 途中の通に決める側の文がある会話 (portfolio-00 の報告・11-12: 2013 の "License drafting quality and
                   #   process" の Berkus 氏、2005 の OSL 3.0 / AFL 3.0 の Nelson 氏。最初の通は提出者だった)
                   "decision_inside": any(is_decider(x[2])
                                          and any(DECISION_EVENT.search(p) for p in own_paragraphs(x[4])) for x in g[1:]),
                   "unquoted_decider": unquoted}
            if n >= CANDIDATE_MIN[0] and words >= CANDIDATE_MIN[1]:
                rows.append(row)
            elif n >= 3 and topic >= TOPIC_MIN:
                topical.append(row)
    # 読了行は件名と会話の始まりの日付で指す。旧い行の日付を含む会話は対応づけるが、
    #   期間外の日付を最も近い過去や最初の会話へ移して別の会話を読了にしない。
    def to_conv(key, date):
        """一覧の行が指す会話の始まり。開始日が一致するか日付を含む会話だけを返す。"""
        cs = convs.get(key, [])
        if not cs:
            return None
        hit = next((c for c in cs if c[0] == date), None) or next(
            (c for c in cs if c[1] is not None and c[0] <= date <= c[1].date().isoformat()), None)
        return hit[0] if hit else None

    read, off = set(), []
    for key, date, title in read_rows():
        start = to_conv(key, date)
        if start is not None and start != date:
            off.append(f"{date}\t{title} → {start}")
        elif start is None and key in convs:
            off.append(f"{date}\t{title} → 日付を含む会話なし（別の会話へ読了を移さない）")
        read.add((key, start or date))
    in_rounds = rounds_titles()
    pinned_rows = candidate_rows()
    # 固定も会話単位 (2026-11-11): 件名で固定すると、会話を 1 つ固定しただけで同じ件名の他の会話まで候補に入り、
    #   --pin のたびに一覧が増えて収束しなかった。件名単位で書かれた旧い行は、日付が指す会話に当てる
    pinned = {(k, to_conv(k, d) or d) for k, d, _t in pinned_rows}
    # 一度候補になった会話は外さない (THREAD-CANDIDATES.txt・2026-11-11): ドシエに語が入っただけで候補から外れ、
    #   読んでいないのに未読が減っていた
    candidates = [r for r in rows if r["dossier_hits"] < 8 or (r["key"], r["start"]) in read
                  or (r["key"], r["start"]) in pinned]
    pairs = {(r["key"], r["start"]) for r in candidates}
    # 一覧に在るのに閾値を満たさなくなった会話 (とアーカイブに件名の無い行) も母数に残す (portfolio-00 のレビュー)
    titles = {k: t for k, _d, t in pinned_rows}
    orphan = [{"title": titles[k], "first": d, "start": d, "key": k, "messages": 0, "decider_words": 0, "dossier_hits": 0}
              for k, d in sorted(pinned - pairs)]
    candidates += orphan
    is_read = lambda r: (r["key"], r["start"]) in read
    kept = [r for r in candidates if r["dossier_hits"] >= 8 and (r["key"], r["start"]) in pinned]
    new = [r for r in candidates if (r["key"], r["start"]) not in pinned]
    stale = [l for l in pinned_rows if (l[0], l[1]) not in pairs | pinned]
    if "--pin" in sys.argv:
        if archive_input_hashes(CACHE) != input_hashes:
            raise SystemExit("STOP: 読み取り中にアーカイブ入力の集合または本文が変わった。候補を固定せず、同じcacheでやり直す")
        input_digest = pin_candidate_inputs(REPO / "LICENSES", input_hashes)
        # 年で分けた 2 つの file へ、それぞれの見出しを残して書く (2026-11-16)。定義の指紋の行は毎回書き直す (2026-11-23):
        #   新しい候補が 0 でも、定義を変えて回し直したことを一覧が記録する (Check 498 (h2) が照らす)
        body = {f"{r['start']}\t{r['title']}\n" for r in candidates}
        for _f in {CANDIDATES, split_file_for("THREAD-CANDIDATES", READ_THREADS_SPLIT)}:
            head = [l for l in open(_f, encoding="utf-8") if l.startswith("#") and not l.startswith((FP_LINE, INPUT_LINE))] if _f.exists() else []
            head.append(f"{FP_LINE}{definition_fingerprint()} (census_decision_statements.py の候補の定義。変えたら --pin で回し直す)\n")
            head.append(INPUT_LINE + input_digest + "\n")
            mine = [l for l in body if split_file_for("THREAD-CANDIDATES", l[:10]) == _f]
            _f.write_text("".join(head) + "".join(sorted(mine, key=lambda l: (l[:10], l))), encoding="utf-8")
    unread = sorted((r for r in candidates if not is_read(r)), key=lambda r: -r["decider_words"])
    json.dump(unread, open(out, "w"), ensure_ascii=False, indent=0)
    rounds_only = sorted((r for r in candidates if r["key"] in in_rounds and not is_read(r)), key=lambda r: -r["decider_words"])
    json.dump(rounds_only, open(str(out) + ".rounds-only.json", "w"), ensure_ascii=False, indent=0)
    print(f"conversations with deciders {len(rows)} (件名 + {GAP_DAYS} 日の空白で切った会話); few or no dossier hits "
          f"{len(candidates)}; of those, not read {len(unread)}")
    print(f"rounds に在るが READ-THREADS に無い（候補内 {len(rounds_only)} 件）: {out}.rounds-only.json")
    print(f"閾値から外れたが一覧に在る会話（{len(orphan)} 件・母数に残した）")
    # 候補の外で話題の語に当たる会話 (母数に入れない・AS-OF の数は動かない)
    topic_out = sorted((r for r in topical if (r["key"], r["start"]) not in pairs | pinned),
                       key=lambda r: (is_read(r), r["start"]))
    json.dump(topic_out, open(str(out) + ".topic-outside.json", "w"), ensure_ascii=False, indent=0)
    print(f"話題の語 ({TOPIC.pattern}・本文で {TOPIC_MIN} 回以上・3 通以上) に当たる候補の外の会話 {len(topic_out)} 件"
          f"（未読 {sum(1 for r in topic_out if not is_read(r))} 件・母数に入れない）: {out}.topic-outside.json")
    for r in (r for r in topic_out if not is_read(r)):
        print(f"  話題・未読: {r['start']}\t{r['title']}  (通 {r['messages']}・話題の語 {r['topic_hits']}・決める側の語 {r['decider_words']})")
    print(f"いまの語では候補でないが一覧に在る（{len(kept)} 件・うち未読 {sum(1 for r in kept if not is_read(r))} 件）")
    # そのうち未読の会話の名も出す (portfolio-00 の依頼・2026-11-11): ドシエが引用するほど語の当たりが増え、未読の
    #   会話が「候補の外・一覧に在る」へ移る。母数は一覧で固定されるので数は動かないが、どれが移ったかを AS-OF に
    #   書けるようにする (語の当たりの数は、候補の閾値 8 を越えた分だけ「読まずにドシエに語が入った」ことを示す)
    for r in sorted((r for r in kept if not is_read(r)), key=lambda r: r["start"]):
        print(f"  候補の外・未読: {r['start']}\t{r['title']}  (ドシエの語 {r['dossier_hits']}・決める側の語 {r['decider_words']})")
    print(f"READ-THREADS の行で、日付が会話の始まりと違う {len(off)} 行（期間内の日付だけ会話へ対応づけた）" + ("" if not off else ""))
    for o in off:
        print(f"  {o}")
    # 新しい候補のうち、閾値では候補の外で、読んだので母数に入った会話 (2026-11-15・2f の問い): 読むと N と M が同じだけ
    #   増え K は動かない。N の増加を「候補が見つかった」と読まないよう、2 つを分けて出す
    inflow = [r for r in new if is_read(r) and r["dossier_hits"] >= 8]
    print(f"一覧 (THREAD-CANDIDATES.txt) に無い候補の会話 {len(new)} 件 (うち閾値では候補の外で、読んだので母数に入った "
          f"{len(inflow)} 件・N と M が同じだけ増え K は動かない)・日付が会話の始まりでない一覧の行 {len(stale)} 行"
          + ("（--pin で一覧を作り直した）" if "--pin" in sys.argv else "（--pin で一覧を作り直す）" if new or stale else ""))
    for r in sorted(new, key=lambda r: r["start"])[:20]:
        how = "読んで入った" if r in inflow else "新"
        print(f"  {how}: {r['start']}\t{r['title']}  (通 {r['messages']}・決める側の語 {r['decider_words']}・ドシエの語 {r['dossier_hits']})")
    # 候補の外 (ドシエの一致が閾値以上) で、決める側の通のうちドシエが 1 語連鎖も引いていない通を持つ会話
    #   (2026-11-15・2f の相談に 9b が (a) を選んだ)。母数 (候補・読了・AS-OF の数) は動かさない —— 会話を読んだかでなく、
    #   どの通をまだ引いていないかの一覧で、READ-THREADS に足すかは人が読んで決める
    known = pairs | pinned
    outside_unq = sorted((r for r in rows if (r["key"], r["start"]) not in known and r["unquoted_decider"]),
                         key=lambda r: (-len(r["unquoted_decider"]), r["start"]))
    json.dump(outside_unq, open(str(out) + ".unquoted-decider.json", "w"), ensure_ascii=False, indent=0)
    # 通ごとの順位表 (2026-11-23・d7 の依頼): 点 (B_TOPICS の語の回数) の降順・日付・Message-ID で決定的に並べる。
    #   読んだ節は「ranked.tsv の 1〜N 位 (点 ≥ X)」と書けば、次の人が同じ通を引き直せる。点は読む順の目安で、論点の判定ではない
    _flat = sorted(((m, r["title"]) for r in outside_unq for m in r["unquoted_decider"]),
                   key=lambda x: (-x[0][5], x[0][0], x[0][4] or ""))
    with open(str(out) + ".unquoted-decider.ranked.tsv", "w", encoding="utf-8") as fh:
        fh.write("rank\tscore\tdate\tsender\twords\tB\tfile\tmessage_id\ttitle\n")
        for i, (m, title) in enumerate(_flat, 1):
            fh.write(f"{i}\t{m[5]}\t{m[0]}\t{m[1]}\t{m[2]}\t{','.join(m[6])}\t{m[3]}\t{m[4]}\t{' '.join(title.split())[:120]}\n")
    print(f"通ごとの順位表 (点 = B_TOPICS の語に当たった回数・点の降順): {out}.unquoted-decider.ranked.tsv "
          f"({len(_flat)} 通・点 ≥ 5 は {sum(1 for m, _ in _flat if m[5] >= 5)} 通)")
    print(f"候補の外で、決める側の通のうちドシエに 8 語連鎖が無い通 ({UNQUOTED_MIN} 語以上) を持つ会話 {len(outside_unq)} 件・"
          f"その通 {sum(len(r['unquoted_decider']) for r in outside_unq)} 通: {out}.unquoted-decider.json")
    for r in outside_unq[:15]:
        first = ", ".join(f"{d} {s}" for d, s, _w, *_loc in r["unquoted_decider"][:3])
        print(f"  未引用の決める側の通 {len(r['unquoted_decider'])}: {r['start']}\t{r['title'][:60]}  (例: {first})")
    # ドシエが名を出しているのに未読の会話 (2026-11-12・portfolio-00 の依頼): 読んだのに READ-THREADS に足し忘れた
    #   会話 (0BSD-P は against #276 で読んだが行が無かった) を、件名 (3 語以上・Re: と [..] を除く) か件名の略称
    #   ("(0BSD-P)" の形) がドシエの本文 (rounds/ の外の LICENSES/*.md) に現れるかで拾う。一般的な件名
    #   ("License for approval" など) は別の文に一致しうるので、登録するかは人が読んで決める
    docs = {p.name: re.sub(r"\s+", " ", p.read_text(encoding="utf-8")) for p in sorted((REPO / "LICENSES").glob("*.md"))}
    cited = []
    for r in sorted((r for r in unread + topic_out if not is_read(r)), key=lambda r: r["start"]):
        core = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", re.sub(r"^\s*(?:re|fwd?)\s*:\s*", "", r["title"], flags=re.I))).strip()
        acr = [a for a in re.findall(r"\(([A-Za-z0-9][A-Za-z0-9.\- ]{2,30})\)", r["title"])
               if re.search(r"[A-Z]", a) and re.search(r"[-0-9]", a)]
        pats = ([re.escape(core)] if len(core.split()) >= 3 else []) + [r"(?<![\w-])" + re.escape(a) + r"(?![\w-])" for a in acr]
        # 一致した文の前後 200 字に会話の始まりの年が在るか (portfolio-00 の依頼・2026-11-12): 一般的な件名は別の会話を
        #   指す文に一致しうるので、年が近くに在る file に「年」の印を添える (印が無くても別の会話とは限らない)
        where, near = [], set()
        for name, d in docs.items():
            ms = [m for p in pats for m in re.finditer(p, d, re.I)]
            if ms:
                where.append(name)
                if any(r["start"][:4] in d[max(0, m.start() - 200):m.end() + 200] for m in ms):
                    near.add(name)
        if where:
            cited.append((r, sorted(where), near))
    print(f"ドシエに件名か略称が現れる未読の会話 {len(cited)} 件 (読んだなら READ-THREADS に足す・一般的な件名は別の文の一致がある・"
          "「年」は一致の前後 200 字に会話の始まりの年が在る file)")
    for r, where, near in cited:
        names = [f"{n}{' [年]' if n in near else ''}" for n in where]
        print(f"  名が在る・未読: {r['start']}\t{r['title']}  ({', '.join(names[:4])}{' ほか' if len(names) > 4 else ''})")
    # register の論点の語で並べた未読の上位 (母数の中の並べ替え・数は動かない)
    rank = sorted((r for r in unread if r.get("b_topics")), key=lambda r: (-len(r["b_topics"]), -r["decider_words"]))
    print(f"register の論点 (B1〜B15) の語が決める側の文に当たる未読 {len(rank)} 件 (論点の数の順・上位 20)")
    for r in rank[:20]:
        print(f"  論点・未読: {r['start']}\t{r['title']}  ({' '.join(r['b_topics'])}・決める側の語 {r['decider_words']})")
    # 決める側の文書の形の未読 (母数の中の並べ替え・数は動かない)
    dec = sorted((r for r in unread if r.get("decision_form")), key=lambda r: r["start"])
    print(f"決める側の文書の形 (最初の通が決める側・本文に勧告/議決/承認/却下の語) の未読 {len(dec)} 件")
    for r in dec:
        print(f"  決める側・未読: {r['start']}\t{r['title']}  (通 {r['messages']}・決める側の語 {r['decider_words']})")
    ins = sorted((r for r in unread if r.get("decision_inside") and not r.get("decision_form")), key=lambda r: r["start"])
    print(f"途中の通に決める側の文 (勧告/議決/承認/却下の語) がある未読 {len(ins)} 件 (最初の通は決める側でない・誤検出は増える)")
    for r in ins:
        print(f"  途中に決める側・未読: {r['start']}\t{r['title']}  (通 {r['messages']}・決める側の語 {r['decider_words']})")
    # AS-OF の「未読スレッドの残り」の行と同じ形 (Check 498 (h) が和を見る)
    print(f"AS-OF: 候補 {len(candidates)} 本のうち {len(candidates) - len(unread)} 本を読んだ。{len(unread)} 本は読んでいない")


def noreview_conversation_selftest_errors():
    """一時mboxの12対照。本文は全て合成で、実在の提出のレビュー状況を証明しない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    title, ordinary, absent = "License for approval", "Please review the submitted licence.", "No legal review."
    def row(date, sender, body=ordinary, subject=title, list_name="license-review"):
        return date, sender, body, subject, list_name
    first = row("2026-01-01T00:00:00+00:00", "first")
    # 最初の2組の件名と日付は READ-THREADS の記録から取り、本文と差出人は合成した。
    cases = (
        ("later year", [row("2001-07-24", "first"), row("2008-03-27", "later", absent)], 2, ["later"]),
        ("same title reused", [row("2011-05-24", "first", subject="FOR APPROVAL - Python License Changes"),
                              row("2011-08-28", "later", absent, "FOR APPROVAL - Python License Changes")], 2, ["later"]),
        ("reply only", [first, row("2026-01-02", "reply", absent, "Re: " + title)], 1, []),
        ("continuing conversation", [first, row("2026-03-22", "bridge"), row("2026-06-10", "reply", absent)], 1, []),
        ("exactly ninety days", [first, row("2026-04-01", "reply", absent)], 1, []),
        ("over ninety days", [first, row("2026-04-01T00:00:01+00:00", "later", absent)], 2, ["later"]),
        ("message order", [row("2026-01-02", "reply", absent), first], 1, []),
        ("discuss cannot bridge review", [first, row("2026-03-22", "discuss", list_name="license-discuss"),
                                           row("2026-06-10", "later", absent)], 2, ["later"]),
        ("timezone boundary", [first, row("2026-04-01T00:00:01+01:00", "reply", absent)], 1, []),
        ("separate subjects", [row("2026-01-01", "alpha", absent, "Alpha for approval"),
                               row("2026-01-02", "beta", absent, "Beta for approval")], 2, ["alpha", "beta"]),
        ("unknown chronology", [first, row("invalid", "unknown", absent)], None, []),
        ("quoted statement", [first, row("2026-06-10", "later", "> No legal review.")], 2, []),
    )
    errors = []
    for label, rows, count, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            cache = pathlib.Path(directory)
            for date, sender, body, subject, list_name in rows:
                when = datetime.datetime.fromisoformat(date) if date != "invalid" else datetime.datetime(2026, 1, 1)
                when = when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)
                date_header = email.utils.format_datetime(when) if date != "invalid" else date
                message = (f"From {sender} at example.org  {when:%a %b %d %H:%M:%S %Y}\n"
                           f"From: {sender}\nDate: {date_header}\nSubject: {subject}\n\n{body}\n\n")
                with (cache / f"{list_name}-{when:%Y-%B}.txt").open("a", encoding="utf-8") as stream:
                    stream.write(message)
            out = cache / "result.json"
            out.write_text("untouched", encoding="utf-8")
            stopped = None
            with patch.dict(noreview.__globals__, CACHE=cache), contextlib.redirect_stdout(io.StringIO()) as stdout:
                try:
                    noreview(out)
                except SystemExit as exc:
                    stopped = str(exc)
            if count is None:
                passed = bool(stopped and stopped.startswith("STOP:")) and out.read_text() == "untouched"
            else:
                passed = (stopped is None and f"submissions (first messages) {count};" in stdout.getvalue()
                          and [item["from"] for item in json.loads(out.read_text())] == expected)
            if not passed:
                errors.append(label)
    return errors


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'census_decision_statements.py (docstring なし)')
        _sys_help.exit(0)
    if sys.argv[1:] == ["--self-test-noreview"]:
        errors = noreview_conversation_selftest_errors()
        print(f"noreview-conversation-self-test: {errors or '12 passed'}")
        sys.exit(1 if errors else 0)
    if len(sys.argv) not in (3, 4) or sys.argv[1] not in ("rules", "threads", "noreview") or sys.argv[3:] not in ([], ["--pin"]):
        sys.exit(__doc__)
    {"rules": rules, "threads": threads, "noreview": noreview}[sys.argv[1]](sys.argv[2])

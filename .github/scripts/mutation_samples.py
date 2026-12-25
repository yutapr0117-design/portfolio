#!/usr/bin/env python3
"""mutation_samples.py — Curated mutation DATA for mutation_probe.py (runner is separate).

mutation_probe.py (runner / completeness-critic) から**データのみ**を分離した葉モジュール。
肥大化解消 (自走効率 + 保守性): runner ロジックと curated mutation データを分ける。さらに
データ自体も log-rotation 方式で分割した (1000 行しきい値対応):

- MUTATIONS_ARCHIVE  : mutation_samples_archive.py (最古 / rotated part 1)。
- MUTATIONS_ARCHIVE2 : mutation_samples_archive2.py (次に古い / rotated part 2, 2026-07-28 新設)。
- 本ファイル tail    : 新しい側の entries (新規追記は常に本ファイルの MUTATIONS 末尾へ)。
- MUTATIONS          : ARCHIVE + ARCHIVE2 + tail の連結 (mutation_probe が import する公開 API・不変)。
- E2E_MUTATIONS      : behavior e2e 安全網用 (--e2e モード)。

【追記規約 (生じないように / 恒久)】新規 mutation は本ファイルの MUTATIONS 末尾 (tail) に追記する。
本ファイルが ~900 行を超えたら、最古の tail entries を最新の archive part へ移して rotate する。
part 1/2 が Check 365 の 1,000 cap に近接したら part をさらに増やす (mutation_samples_archive3.py 等)。

各 mutation の意味・非 vacuous 保証・実行機構は mutation_probe.py の docstring を参照。
本ファイルはデータ (dict の list) のみで、副作用も実行ロジックも持たない。
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 10):
    print("ERROR: mutation_samples.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

from mutation_samples_common import ROOT, CHECK, CURRENT_DRAFT, CURRENT_CHANGES, CURRENT_DRAFT_VER, PREVIOUS_VER, NEXT_CHECK, APPLIED_ID, APPLIED_DATE, SUBMISSION_TARGET, FROZEN_PREVIOUS, NO_OTHER_SIDE, UNIQUE_READING  # noqa: F401 (entry 内で参照)
from mutation_samples_archive import MUTATIONS_ARCHIVE
from mutation_samples_archive8 import MUTATIONS_ARCHIVE8
from mutation_samples_archive7 import MUTATIONS_ARCHIVE7
from mutation_samples_archive6 import MUTATIONS_ARCHIVE6
from mutation_samples_archive5 import MUTATIONS_ARCHIVE5
from mutation_samples_archive4 import MUTATIONS_ARCHIVE4
from mutation_samples_archive3 import MUTATIONS_ARCHIVE3
from mutation_samples_archive2 import MUTATIONS_ARCHIVE2
from mutation_samples_e2e_archive import E2E_MUTATIONS_ARCHIVE
from mutation_samples_e2e_archive3 import E2E_MUTATIONS_ARCHIVE3
from mutation_samples_e2e_archive2 import E2E_MUTATIONS_ARCHIVE2

# 新しい側の curated mutation (新規追記は本リスト末尾へ / 上記「追記規約」参照)。
_MUTATIONS_TAIL = [
    # 注: Check 362 (mutation anchor resolution) の curated meta-mutation は敢えて置かない。
    # anchor を orphan 化する mutation は mutation_samples.py 自身の `"find":` 行を quote する
    # 自己参照になり、mutation_probe の replace(find, replace, 1) が先頭 (= その mutation 自身の
    # find 値) に当たって挙動が不安定になるため。Check 362 の非 vacuous 性は手動で実証済
    # (mutation の file を誤り先へ変えると Check 362 が RED・restore で緑)。
]

# 公開 API: archive(古) + archive2 + tail(新) の連結。mutation_probe.py が import する (順序 = 時系列)。


# ── Check 441 (ACD-1.0 ライセンス本文の構造整合と配線) ──────────────────────────
# NOTE: **Check 442 (binary metadata の到達可能性) には mutation を登録できない。**
#   mutation_probe は対象 file を `read_text(encoding="utf-8")` で読むので、WebP / MP3 は
#   UnicodeDecodeError になり適用そのものが成立しない。非 vacuity は 2026-08-23 に手動で
#   実測済 (COMM の size を過大値へ戻す → 442a/442b が RED / RIFF size を 1 ずらす → 442c が RED)。
#   RED を実測できない mutation を安全網に混ぜないための非登録であって、被覆漏れではない。


_MUTATIONS_TAIL += [{
    "name": "Check 504b: 門の無い版で EFFECT-DIFF の high=1 を通す —— 議題 24 の門 (HIGH 0) が黙って外れる (2026-11-25・議題 31)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'return f"HIGH の差が {high} 件残っている" if high else None',
    "replace": "return None",
    "check": CHECK,
}, {
    "name": "Check 504b: 結果の listed-high と違う high を通す —— 残した HIGH を 0 と書いて確定できる (2026-11-25・議題 31)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'if high != int(r["listed"]):',
    "replace": 'if high > int(r["listed"]):',
    "check": CHECK,
}]

_MUTATIONS_TAIL += [{
    "name": "Check 489: discourse_posts.load_post の sha256 の照らしを外す —— 取得の後に手で直した写しが受領文になり、"
            "Raw-SHA256 が直した後の byte を名乗る (2026-12-23・機械層 b4c023・採掘の依頼の Discourse の道具)",
    "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
    "find": "    if hashlib.sha256(raw).hexdigest() != got.get(\"raw_sha256\"):\n",
    "replace": "    if False:\n",
    "check": CHECK,
}, {
    "name": "Check 489: discourse_posts.latest_posts の投稿者の照らしを外す —— user_actions の 1 ページ目に混ざる他人の投稿を、"
            "見張る決める側の人の新しい投稿と名指す (2026-12-23・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
    "find": "            if (a.get(\"acting_username\") or a.get(\"username\") or \"\").lower() == username.lower() and a.get(\"action_type\") in (4, 5)]\n",
    "replace": "            if a.get(\"action_type\") in (4, 5)]\n",
    "check": CHECK,
}, {
    "name": "Check 489: discourse_posts.round_problems の raw の照らしを外す —— 置いた後に書き換えた受領文を、頭の Raw-SHA256 と"
            "合うと読む (2026-12-23・機械層 b4c023。doctest が落ち、--self-test が doctest を数えるので 489 が拾う。512 は ADVISORY)",
    "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
    "find": "        if hashlib.sha256(raw).hexdigest() != want[seen[i]]:\n",
    "replace": "        if False:\n",
    "check": CHECK,
}, {
    "name": "Check 489: discourse_posts.topic_post_numbers の上限を外す —— 大きな topic を丸ごと取りに行き、1 並列・8 秒の間隔で"
            "数百本を叩く (2026-12-23・機械層 b4c023・採掘の依頼「20 本を超える topic は止める上限」)",
    "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
    "find": "    if len(stream) > limit:\n",
    "replace": "    if False:\n",
    "check": CHECK,
}, {
    "name": "Check 489: discourse_posts.fetch の JSON の raw と /raw の応答の照らしを外す —— 取り違えた投稿や、2 本の取得のあいだに"
            "直された投稿を、頭の行と本文が別の版のまま写す (2026-12-23・採掘が本物の 318/2 で 1,519 byte の一致を見た照らし)",
    "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
    "find": "            if \"raw\" in json.loads(data) and json.loads(data)[\"raw\"].encode(\"utf-8\") != raw:\n",
    "replace": "            if False:\n",
    "check": CHECK,
}]
_MUTATIONS_TAIL += [
    {"name": "Check 489: discourse_posts の load_post で、題の写し (/t/<topic>.json) の sha256 と .topic.retrieved の照らしを外す —— 取得の後に変わった題を受領文の Topic: に写す (2026-12-23・採掘の対照)。discourse_posts.py --self-test の「取得の後に変わった題の写し」で鳴る",
     "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
     "find": 'if hashlib.sha256(tdata).hexdigest() != trec.get("sha256") or json.loads(tdata).get("id") != topic:',
     "replace": 'if json.loads(tdata).get("id") != topic:',
     "check": CHECK},
    {"name": "Check 489: discourse_posts の load_post で、題の写しの id と topic の番号の照らしを外す —— 別の topic の題を受領文の Topic: に写す (2026-12-23・採掘の対照)。discourse_posts.py --self-test の「別の topic の題の写し」で鳴る",
     "file": ROOT / ".github" / "scripts" / "discourse_posts.py",
     "find": 'if hashlib.sha256(tdata).hexdigest() != trec.get("sha256") or json.loads(tdata).get("id") != topic:',
     "replace": 'if hashlib.sha256(tdata).hexdigest() != trec.get("sha256"):',
     "check": CHECK},
]

_MUTATIONS_TAIL += [
    {"name": "Check 489: 草案の歴史の読み (git cat-file --batch) で、commit に file が無いのを止め (RuntimeError) に変える —— 窓より前の commit の草案が無い日の照合が全部止まる (2026-12-23・機械層)。_lib_dossier.py --self-test-draft-quotes の「file absent at commit」で鳴る",
     "file": ROOT / ".github" / "scripts" / "verify_dossier_attribution.py",
     "find": 'if kind == "missing":\n            return ""',
     "replace": 'if kind == "missing":\n            raise RuntimeError("missing")',
     "check": CHECK},
    {"name": "Check 489: 草案の歴史の読みで、commit そのものを読めない (無い・短い sha が曖昧) のを止めず、file が無い「無い」へ混ぜる —— 打ち間違えた commit の印を「その commit に引用が無い」と読む (2026-12-23・機械層)。_lib_dossier.py --self-test-draft-quotes の「unknown commit」で鳴る",
     "file": ROOT / ".github" / "scripts" / "verify_dossier_attribution.py",
     "find": 'if kind != "commit":',
     "replace": 'if kind not in ("commit", "missing"):',
     "check": CHECK},
]
_MUTATIONS_TAIL += [
    {"name": "Check 473e: Discourse の受領文を既定の改行の読み (newline の指定なし) で読む —— CRLF を LF に替え、正しい受領文の raw の sha256 が合わなくなる (2026-12-23・機械層)。473e の自己検査の CRLF の受領文で鳴る",
     "file": ROOT / ".github" / "scripts" / "checks_license_provenance.py",
     "find": '    with open(path, encoding="utf-8", newline="") as handle:\n        return handle.read()',
     "replace": '    with open(path, encoding="utf-8") as handle:\n        return handle.read()',
     "check": CHECK},
    {"name": "Check 473e: Discourse の受領文を名の型だけで拾い、頭の Source で拾わない —— 名を替えた受領文の書き換えを照らさない (2026-12-23・機械層)。473e の自己検査の名を替えた受領文で鳴る",
     "file": ROOT / ".github" / "scripts" / "checks_license_provenance.py",
     "find": '            if handle.read(len(DISCOURSE_SOURCE)) == DISCOURSE_SOURCE:\n                found.add(path)',
     "replace": '            if False:\n                found.add(path)',
     "check": CHECK},
    {"name": "Check 473e: 拾った Discourse の受領文に round_problems を当てない —— 置いた後に直した投稿の本文を通す (2026-12-23・機械層)。473e の自己検査の書き換えた受領文で鳴る",
     "file": ROOT / ".github" / "scripts" / "checks_license_provenance.py",
     "find": 'for issue in round_problems(text) + discourse_frame_problems(text))',
     "replace": 'for issue in discourse_frame_problems(text))',
     "check": CHECK},
]




_MUTATIONS_TAIL.append({
    "name": "Check 468af: 例外の語の型から *other than (as)* を外す —— 議題 108 の T192 (a′) の 10.2 ⇄ 10.4 の輪を拾わなくなり、"
            "自己対照で鳴る (2026-12-10。草案に当てる形は、引かれた句・語数・80 桁で 468 / 470 / 489 を巻き込んだので、検出の側に当てる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "except(?: as (?:to|in))?|other than(?: as)?|save as|unless|but not",
    "replace": "except(?: as (?:to|in))?|save as|unless|but not",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ag: 主表の「草案へ入れた」の行の読み方から日付の前置きを外す —— 「草案へ入れた（2026-12-04・議題 74）」の行を数えず、"
            "逐条の冊の追い付きの照らしが黙って狭まる。doctest の自己対照で鳴る (2026-12-10)",
    "file": ROOT / ".github" / "scripts" / "_lib_clause_reference.py",
    "find": "ADOPTED = re.compile(r\"草案へ入れた（(?:[^）]*?・)?議題",
    "replace": "ADOPTED = re.compile(r\"草案へ入れた（議題",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468af: 例外の語の後の Sections の列の最初の番号だけを辺にする形へ戻す —— 6.1 の *except as Sections 2.3, 2.5(d), and 7.2* の 7.2 との輪を見落とす (2026-12-10 の #8408 で直した型)。自己対照の列の場面で鳴る (2026-12-11)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": 'for n in re.findall(r"\\d+\\.\\d+", m.group(1)):',
    "replace": 'for n in re.findall(r"\\d+\\.\\d+", m.group(1))[:1]:',
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 465: rounds/ の在庫の差込み位置を「その日付の最初の行の直後」へ戻す —— 同じ日付の行が足した順の逆に並び、次の日付の行がその日付の途中に入る (2026-12-11・issue 8424・採掘の見つけ)。Check 465 が回す _lib_rounds_inventory.self_test の同じ日付の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_rounds_inventory.py",
    "find": 'at = max(before, key=lambda r: (r.group(1), r.start())).end()',
    "replace": "at = max(before, key=lambda r: r.group(1)).end()",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 465: rounds/ の在庫の同じ受領文の照らしを行の全部の列へ戻す —— venue の `discuss.opensource.org` を file 名と読み、同じ venue の 2 本目から必ず止まる (2026-12-23・採掘の見つけ・discourse_posts の round)。Check 465 が回す _lib_rounds_inventory.self_test の点を持つ venue の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_rounds_inventory.py",
    "find": 'dup = [n for n in re.findall(r"`([^`/\\s]+\\.[A-Za-z0-9]+)`", last) if f"`{n}`" in have]',
    "replace": 'dup = [n for n in re.findall(r"`([^`/\\s]+\\.[A-Za-z0-9]+)`", row) if f"`{n}`" in have]',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: pdf_text の --per-font が /Contents の間接の配列を辿らない形へ戻す —— 配列の object を stream として引いて頁の本文が空になる (2026-12-11・issue 8430・豪 ACL の第 4 巻の PDF 2.0)。pdf_text の self-test の間接の配列の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "pdf_text.py",
    "find": 'content = b"\\n".join(ctx.decoded.get(n, b"") for n in ctx.content_refs(page))',
    "replace": 'content = b"\\n".join(ctx.decoded.get(n, b"") for n in _refs(_entry(page, b"Contents")))',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ah: 肯定の約束の区分を約束の語だけで読む形へ戻す —— その肢の終わりまでを読まないと、2.5(a)・7.6・10.4 の *subject to Section 8.2, which does not limit an order to perform it* を見落とし、3 つとも gap になる (2026-12-12・issue 8405・議題 111 の A1 の採用で gap 0 になった後に登録)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": 'span = v[m.start():end.start() if end else len(v)]',
    "replace": "span = v[m.start():m.end()]",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (m): 語数の上限の比べを 1 語ゆるめる (words > c → words > c + 1) —— 上限をちょうど 1 語超えた草案を通す形"
            " (2026-12-13・議題 114。doctest の 5645 語の例が落ち、(m) の self-test として 498 に帰属する)",
    "file": ROOT / ".github" / "scripts" / "_lib_word_cap.py",
    "find": "    if c is not None and words > c:\n",
    "replace": "    if c is not None and words > c + 1:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468am: 見直しの行のずれの閾値を上げて拾わなくする (best >= 3 → best >= 300) —— 隣の節の語を引く見直しの行を通す形"
            " (2026-12-13・本文の #8826 の 1 つずれ。doctest の自己対照が外れて 468am が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_advisory_checks.py",
    "find": "        if best >= 3 and best > 2 * mine:\n",
    "replace": "        if best >= 300 and best > 2 * mine:\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 460 (x): 入口 (REVIEWERS) の文の長さの平均の頭に 1 桁を足す (30.4 → 930.4) —— 草案の文の長さを述べる入口の数が"
            "実測と違う形 (2026-12-13・Claude Duet の #8838 の文を _lib_clarity_sites が照らす)。anchor は値でなく句 —— 値は採用のたびに"
            "動くので、値に anchor すると議題 113 の採用で孤立した (#8845・安全網の規律 (5))",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "the mean (",  # 議題 116 (2026-12-14): 比べの語は項ごとに並べ替わる (longer → shorter) ので、向きの語にも anchor しない
    "replace": "the mean (9",
    "check": CHECK,
})
_MUTATIONS_TAIL += [
    {"name": "Check 453d: 入口の凍結の段に古い版の数の「All five are pinned by SHA-256」を足す —— 1.5 の確定で表の後の文が five のまま"
             "19 日残った形 (議題 149 (f)・2026-12-23)。錨は版で動かない段の頭 (数の語に anchor すると確定で orphan になる)",
     "file": ROOT / "LICENSES" / "REVIEWERS.md",
     "find": "**No frozen text moves.**", "replace": "**No frozen text moves.** All five are pinned by SHA-256.", "check": CHECK},
    {"name": "Check 453d: 入口の「All <N> are pinned by SHA-256」の文を消す —— 数える文が無くなっても黙らないこと (議題 149 (f)・2026-12-23)",
     "file": ROOT / "LICENSES" / "REVIEWERS.md",
     "find": "are pinned by SHA-256", "replace": "are kept by SHA-256", "check": CHECK},
    {"name": "Check 453d: 入口の凍結本文の表から 1.0 の行を読めなくする (行頭の名の印を外す) —— 確定で表に新しい版の行を足し忘れた形と"
             "同じく、表の行が FREEZE-DATA の凍結本文より少ない (札「凍結本文の表の行」・2026-12-23)",
     "file": ROOT / "LICENSES" / "REVIEWERS.md",
     "find": "| [`ACD-1.0.txt`](ACD-1.0.txt) | **The text posted to `license-discuss` on 2026-08-26.**",
     "replace": "| [ACD-1.0.txt](ACD-1.0.txt) | **The text posted to `license-discuss` on 2026-08-26.**", "check": CHECK},
]
_MUTATIONS_TAIL.append({
    "name": "Check 507: safe_merge の確定の予行の止めで --reland を止める分岐を外す —— 予行の赤の PR を載せ直して元の PR を閉じる形"
            " (2026-12-14・#8861 が #8862 へ載せ直された。command_mode_errors の rehearsal の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "        if not ok and options.reland and REHEARSAL_STOP in msg:\n",
    "replace": "        if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 509: 試作の節の「詰め直し」の段の有無を見なくする (and not re.search → and False) —— 継ぎ足しの戒め"
            " (issue 8859) の段の無い新しい節を通す形 (2026-12-13・Claude Duet・オーナー「杜撰な改善の結果やん」。"
            "509b の作り物の冊が [357] を返さなくなって 509 が名指す)",
    "file": ROOT / ".github" / "scripts" / "checks_license_gate.py",
    "find": "        if m and int(m.group(1)) >= floor and not re.search(",
    "replace": "        if m and int(m.group(1)) >= floor and False and not re.search(",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 510: 開示の一覧に載っていない残る行を数えなくする (miss = []) —— 台帳の残る行の載せ漏れを通す形"
            " (2026-12-14・議題 115 の A。doctest の載せ漏れの例が外れて 510 が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_known_limits.py",
    "find": "    miss = [x for x in rest if x not in names]\n",
    "replace": "    miss = []\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: scan_draft_integrity の「名指した条に名詞が無い」を列の頭の条だけに戻す —— *a covenant in Section 2.5, 3.1, …* の"
            "3.1 を見ずに黙る形 (2026-12-14・議題 116 の T368 の測り。self-test の列の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_integrity.py",
    "find": "          for target in re.findall(r\"\\d+\\.\\d+\", m.group(2)):\n",
    "replace": "          for target in re.findall(r\"\\d+\\.\\d+\", m.group(2))[:1]:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ah: 肯定の約束の読みで *covenants to make none* を除かない形に戻す —— 否定の約束 (3.1・議題 117 の T371) を"
            "肯定の約束の gap と読む (2026-12-14。468ah の自己対照が落ちる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "AFFIRMATIVE = re.compile(r\"\\b(?:will |covenants? to |undertakes? to )(?!not\\b|be\\b|make none\\b)(\\w+)\")",
    "replace": "AFFIRMATIVE = re.compile(r\"\\b(?:will (?!not\\b|be\\b|make none\\b)|covenants? to |undertakes? to )(\\w+)\")",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 英語の条文の数えの括弧の中の GPL-3.0 の数を読まなくする —— *counted the same way (4,617)* の数が古いまま黙る形"
            " (2026-12-14・issue 8890。length_claim_scope_selftest の English terms の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_counts.py",
    "find": "than GPL-3\\.0's counted the same way \\(([\\d,]+)\\)\", [g_ops],",
    "replace": "than GPL-3\\.0's counted ZZZ the same way \\(([\\d,]+)\\)\", [g_ops],",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ab: 草案の §8.2(c) の行為の列から 5.1 を外す —— 5.1 が約束の違反の列にも在るので、二つの列の和集合で読むと片落ちが"
            "隠れる形 (2026-12-14・議題 116 の T368 (c)・Codex の #8902 が列を分けて照らす前は黙った)。逆側: 新しい照らしは 2.5 の *covenants not "
            "to assert or exercise* と 5.1 の *covenants that it will not … impose … a condition* の語形に寄り、語形が変わると黙って前の読みへ戻る",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a",
    "replace": "in breach of Section 2.5, 5.2, 5.3, or 5.6, or for a",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: GATE-PIN を打たない理由から台帳の開いている行を外す —— 開いている隙を残したまま門の本文を固定する形"
            " (2026-12-14・議題 120。pin_blockers の doctest が落ちて 504b の自己検査が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "if \"_bad\" not in r and r[\"状態\"].startswith(\"開いている\")},",
    "replace": "if \"_bad\" not in r and r[\"状態\"].startswith(\"開いていない\")},",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 開示の読みの印の raw-sha256 を提出の本文と照らさなくする —— 印が別の本文の sha を名指しても潰し尽くしたと読む形"
            " (2026-12-15・統合の決め。legal-holes の self-test の名前つきの sha の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "        elif raw and body_sha and not body_sha.startswith(raw):\n",
    "replace": "        elif False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468an: 草案 10.1 の通知の 2 つの道を分けるカンマを外す (*by name and version, or that bears* → *by name and version or"
            " that bears*) —— 語数を変えずに 1 つの句の中に *X and Y or Z* を持ち込む形 (2026-12-17・議題 125 が守る退行そのもの。"
            "Hermes の issue 8995 の PR 8969 の詰めと同じ割れ。草案の改稿で句が消えたら DRIFT になるので、そのとき別の *, or* の句へ当て直す)",
    "file": CURRENT_DRAFT,
    "find": "this Dedication by name and version, or that bears",
    "replace": "this Dedication by name and version or that bears",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ao: 草案 2.6 の列に直列のカンマを戻す (*combination with other material and model training* → *…material, and"
            " model training*) のに、理由の表 (LIST_TAIL_REASONS) の行を消さない —— 直した当たりの免除が黙って残る形 (2026-12-23・"
            "議題 125 の週次。1.7 草案で直したら理由の行と一緒にこの mutation も退役する)",
    "file": CURRENT_DRAFT,
    "find": "combination with other material and model",
    "replace": "combination with other material, and model",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ap: 主表が名指す試作の冊の節が冊に無くても数えなくする —— 下書きの節を冊へ移し忘れても緑のままの形 (本文の予行で"
            "見つかった・2026-12-24)。自己対照 (冊に無い §412 を名指した主表) が外れて鳴る。錨は lib の字で、版にも草案にも依らない",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_advisory_checks.py",
    "find": "                    if n not in have:\n",
    "replace": "                    if False:\n",
    "check": CHECK,
    "advisory": True,
})
_MUTATIONS_TAIL.append({
    "name": "Check 511: 写しの在る法源 (17 U.S.C. 201 条・11-19 の写し) について「写しは rounds/ に無い」の句を、印を付けずに冊へ 1 つ足す"
            " —— 訂正の型の古い句が入る形 (2026-12-20・統合との合意の条件 (3)。道具の候補に出て 511 の warning が名指す)",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": "**この文書が唯一の canonical なボトルネック一覧である。**",
    "replace": "17 U.S.C. 201 条 (b) の写しは rounds/ に無い。\n\n**この文書が唯一の canonical なボトルネック一覧である。**",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 512: CI のどこでも回っていなかった scan_draft_ambiguity.py の doctest (型 (u) の判定の例) の期待を 1 つ外す"
            " —— 判定と例が食い違ったまま緑で入る形 (2026-12-21・機械層 b4c023。run_all_doctests が名指し 512 の warning が出る)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "    >>> mixed_coordination_hits({'7.2': 'You may extract and re-utilise the whole or any substantial part'})\n    []\n",
    "replace": "    >>> mixed_coordination_hits({'7.2': 'You may extract and re-utilise the whole or any substantial part'})\n    [('7.2', 'x')]\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL += [
    {"name": "Check 489: probe_draft_scanners が一時の木へ写す一覧を 4 つの根だけへ戻す —— scan_draft_ambiguity が読み込みの時に import する _lib_ambiguity_types.py を写さず、一時の木で import に失敗する (2026-12-23・機械層: 型 (k) を分けたときに踏んだ)。489 の probe_draft_scanners.py の行で鳴る",
     "file": ROOT / ".github" / "scripts" / "probe_draft_scanners.py",
     "find": "for name in sorted(load_time_closure(roots, source)):",
     "replace": "for name in sorted(roots):",
     "check": CHECK},
]
_MUTATIONS_TAIL.append({
    "name": "Check 471n: 行き先の §N.M を 1.6 草案の条の集合に当てなくする —— 草案の条の番号が動いた後に、議題 140 の表の行き先が古いまま"
            "緑で残る形 (2026-12-21・機械層 b4c023)。doctest の「§1.11 が 1.6 草案に無い」の例が外れて 471n が鳴る。表の file は版の名を"
            "持つので (479e)、的は版に依らない読み口にした",
    "file": ROOT / ".github" / "scripts" / "_lib_triage_dests.py",
    "find": "            if x not in secs:\n",
    "replace": "            if x not in secs and False:\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 510: 作業場の版が凍結した直前の版の台帳を引き継ぐ分岐を外す —— 1.7 を開いた日に ledger_paths が [] を返し、510 が"
            "「台帳が無い (照らさない)」で黙る形 (2026-12-22・台帳の形 (i)・機械層 b4c023)。510 が回す _lib_known_limits の 9.7 の例が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "    if prev and _frozen(licenses, prev) and (licenses / f\"ACD-{prev}-LEGAL-HOLES.md\").exists():\n        return prev\n",
    "replace": "",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 台帳の状態の語の形から議題 142 (d) の「・1.7 草案・§N / TN」を外す —— 1.7 草案で閉じた行が「4 つの形に無い」で"
            "RED になる形 (2026-12-22・機械層 b4c023)。504b が回す台帳の自己検査の state_ok の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "|・\\d+\\.\\d+ 草案・§\\d+ / T\\d+[a-z′]*)?）)$\")",
    "replace": ")?）)$\")",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ae: 作業場の版の 1.0 からの差の一覧が無い形 (1.7 を開いた日から本文が採用の後に書くまで) —— 名の参照を無い冊へ"
            "向け、468ae が「在るが … が無い」と ADVISORY で言うのを見る (2026-12-22・本文と統合の依頼・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "checks_license_draft.py",
    "find": "_ch468ae.name.replace(\".txt\", \"-FROM-1.0.txt\"))",
    "replace": "_ch468ae.name.replace(\".txt\", \"-FROM-1.0-absent.txt\"))",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 441g: 草案の条文 (区切りの線より下) に採用した素材を指す指示語 (this repository) を入れる —— 別の採用者は本文を"
            "書き換えないと使えない (基準 1 の without changing the terms・1.5 から先は 441g の構造だけが支え・issue 10586・#10587)",
    "file": CURRENT_DRAFT,
    "find": "END OF TERMS",
    "replace": "These terms apply to this repository. END OF TERMS",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 台帳の続きの冊の家族から REMAINING-<N> を外す —— 議題 147 の 5 冊目 (REMAINING-2) の行の置き場を照らさず、"
            "閉じた行や番号の重なりが残る冊に入っても黙る形 (2026-12-23・議題 147・機械層 b4c023)。504b が回す misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "if (f := re.fullmatch(r\"(REMAINING|CLOSED)(?:-\\d+)?\", n))}",
    "replace": "if (f := re.fullmatch(r\"(REMAINING(?!-)|CLOSED)(?:-\\d+)?\", n))}",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498: 入口と法律家への問いの「names the N files」の数の語を続きの冊の数と比べない形 —— 議題 147 で 5 冊目を足した日に "
            "2 冊が \"three\" のまま残っても黙る (2026-12-23・機械層 b4c023)。498 (n) の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "checks_license_stated_counts.py",
    "find": "    if n != len(volumes):\n",
    "replace": "    if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (h): AS-OF の「2 通以下の会話」の行の母数の頭に 9 を足す —— 一覧と読了から導いた数と食い違う数を書く形 (議題 152・"
            "2026-12-23・機械層 b4c023)。錨は行の文の頭で、数そのものではない (読了が進んでも孤児にならない)",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "**2 通以下の会話 ",
    "replace": "**2 通以下の会話 9",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (h2): 2 通以下の会話の固定の一覧の定義の指紋を崩す —— 定義を変えて --pin を回さずに古い一覧を読み続ける形"
            " (議題 152 の機械層の条件 (f)・2026-12-23)",
    "file": ROOT / "LICENSES" / "SMALL-THREAD-CANDIDATES.txt",
    "find": "# small-definition: ",
    "replace": "# small-definition: 0",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 2 通以下の会話の固定の一覧で、一度付いた決定の形の印 D を新しい数えの印で上書きする —— 型を変えて数え直すと門の"
            "母数 (決定の形) が縮む形 (議題 152・2026-12-23)。_lib_census_small の merge_small の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_census_small.py",
    "find": 'flags[key] = "D" if "D" in (flag, flags.get(key)) else "-"',
    "replace": "flags[key] = flag",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 提出のゲート 6c の 2 通以下の分で、決定の形の未読を数えなくする —— 決定の形の会話を読まずに門を通る形 (議題 152・"
            "2026-12-24・機械層 b4c023)。_lib_census_small の gate_problems の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_census_small.py",
    "find": "    if form - form_read:\n",
    "replace": "    if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (h): 提出のゲート 6c から、2 通以下の決定の形の未読を見る呼び出しを外す —— 外向きの段 10 の「門は決定の形の未読で"
            "止まる」が黙って嘘になる形 (議題 152・2026-12-24)。gate_6c は CI で回らないので、配線の在否を 498 (h) が照らす",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_gates.py",
    "find": "    out += _small_gate(L)\n",
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 2 通以下の読了をまとめて写す道具が、節の欄の空の行を通す —— どの節が読んだかの無い読了が READ-THREADS と LOG に入る形"
            " (2026-12-24・機械層 b4c023・採掘の相談)。record_small_reads の parse_table の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "record_small_reads.py",
    "find": "if len(parts) != 3 or not all(parts):",
    "replace": "if len(parts) != 3:",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 議事録の道具が、出席・議題の印の行 (✓) をライセンスの行に数える —— 読む物の無い行で「一致 0」が膨らむ形"
            " (議題 155・採掘の対照: 65 行のうち 24 行が議題・事務の行だった)。census_board_minutes の licence_lines の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "census_board_minutes.py",
    "find": 'if ln.lstrip("- ").startswith(("✓", "✅")) or (ln.endswith(":") and len(ln) < 60):',
    "replace": 'if ln.endswith(":") and len(ln) < 60:',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 写しの取り方の読み分けで、モデルを通した片を手元抽出と読む —— 入口の引用の裏付けがモデルを通した片だけでも数えなくなる形"
            " (Check 472r の物差し・2026-12-24・機械層 b4c023)。_lib_snapshot_forms の form_kind の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_snapshot_forms.py",
    "find": 'return "model" if re.search(r"through a model", flat) else "local"',
    "replace": 'return "local"',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 作成した AI の名の型で、役の名を ref なしでも数える —— 「統合された」の「統合」に当たり、名の無い file が 0 に見える形"
            " (Check 98b の物差し・2026-12-24・機械層 b4c023・最初の測りで実際に起きた)。_lib_authoring_ai の authoring_ai の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_authoring_ai.py",
    "find": 'r"|((?:本文|機械層|統合|ドシエ|採掘)[ （(](?:27cebe|b4c023|57dc47|5c09fc|94cc3c))"',
    "replace": 'r"|((?:本文|機械層|統合|ドシエ|採掘))"',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 束ねる道具が作る写しの文から、作成した AI の名を落とす —— 取り込んだ file の写しが誰の作成かを言わなくなる形"
            " (オーナーの依頼 2026-12-24・機械層 b4c023)。bundle_trial_prs の sweep_what の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": 'head = f"作成: {author}。" if author else',
    "replace": 'head = "" if author else',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 98b: 作成した AI の名を、写しの側では探さなくする —— 断りの行を持てない JSON や TSV の記録が、写しで名乗っていても"
            "「名が無い」と出る形 (2026-12-24・機械層 b4c023)。98b が effects/ の記録を名指して鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_authoring_ai.py",
    "find": "            if os.path.isfile(mirror):\n",
    "replace": "            if False:\n",
    "check": CHECK,
    "advisory": True,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 置き場の違う「残る」の行の行き先を最初の REMAINING の冊へ戻す —— 議題 147 の条件 (a) (片側の範囲) に反し、"
            "満ちた REMAINING を名指して 0 行の REMAINING-2 を行き先にしない形 (2026-12-23・機械層 b4c023)。504b が回す misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "            return remaining[-1][1] if remaining else \"本冊\"\n",
    "replace": "            return remaining[0][1] if remaining else \"本冊\"\n",
    "check": CHECK,
})
_MUTATIONS_TAIL += [{
    "name": "Check 504b: 境の行の読みが行をまたぐ ([^\\n]*? → [\\s\\S]*?) —— 頭の別の文「LH-4 から後は語が変わった」から次の行の冊の名まで"
            "1 つに読み、境を LH-4 と取って偽の RED を出す形 (2026-12-23・本文の注・機械層 b4c023)。misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "            edges = re.findall(r\"LH-(\\d+) から後は[^\\n]*?\" + re.escape(base)",
    "replace": "            edges = re.findall(r\"LH-(\\d+) から後は[\\s\\S]*?\" + re.escape(base)",
    "check": CHECK,
}, {
    "name": "Check 504b: 同じ冊へ番号の違う境が 2 つ在っても最初の 1 つを使う —— どちらが境かを黙って選ぶ形 (2026-12-23・機械層 b4c023)。"
            "misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "        edge = named[0] if len(named) == 1 else None\n",
    "replace": "        edge = named[0]\n",
    "check": CHECK,
}]
_MUTATIONS_TAIL.append({
    "name": "Check 489: fetch_osi_watch の週次の古さが、取り始めて落ちた日 (summary.json の無い dir) も取った日と数える形 —— 週次が落ち続けても"
            "日次が「取っていない」と知らせない (2026-12-23・機械層 b4c023・採掘の指摘)。489 が回す --self-test-weekly の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "fetch_osi_watch.py",
    "find": "if re.fullmatch(r\"\\d{4}-\\d{2}-\\d{2}\", d.name) and (d / \"summary.json\").exists())",
    "replace": "if re.fullmatch(r\"\\d{4}-\\d{2}-\\d{2}\", d.name))",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 台帳の続きの冊の注 (議題 154) で、注の段落が在るのに「注の在る LH」の一覧に無い番号を照らさなくする —— 一覧を"
            "読む道具 (注あり) から注が黙って落ちる形 (2026-12-23・機械層 b4c023)。_lib_legal_holes の self-test が回す ledger_notes の"
            " doctest が外れて 30 → 29 になり、489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "for n in sorted(set(heads)) if n not in listed]",
    "replace": "for n in sorted(set(heads)) if False]",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 表の道具へ CHECK489_OFFLINE を渡さなくする —— list_open_items の本体が手元の consistency の 1 回ごとに GitHub の"
            " API を 4 回呼ぶ形へ黙って戻る (2026-12-23・機械層 b4c023)。本体の行の正規表現が「Check 489 の中では gh を呼ばない」の行を求めて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_ci_probe_table.py",
    "find": '"PYTHONDONTWRITEBYTECODE": "1", "CHECK489_OFFLINE": "1"}',
    "replace": '"PYTHONDONTWRITEBYTECODE": "1"}',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 472l: 入口の記録の頁の FAQ の固有の 1 文 (\"we don't know how or whether…\") を引用の印から外す —— 異なる引用が 6 → 5 に減る。"
            "出現で数えた旧い床 (9 → 8 ≥ 8) は黙って通した (2026-12-23・機械層 b4c023・統合の依頼 (A))",
    "file": ROOT / "LICENSES" / "REVIEWERS-RECORD.md",
    "find": "The same FAQ: *\"we don't know how or whether the author",
    "replace": "The same FAQ: \"we don't know how or whether the author",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 444m: FAQ-2.md (議題 146 で 472 の面に足した 3 冊の 1 つ) に、適用していない版を「適用している」と述べる 1 文を足す"
            " —— measure_citation_drift.FACES に無い冊の主張を 444m が読まない形 (2026-12-23・Claude Duet の issue 13263: EXAMPLES.md の"
            "古い主張が 19 日緑で残った)。版の字 (適用中の版) に錨を置かないので、確定で孤児にならない",
    "file": ROOT / "LICENSES" / "FAQ-2.md",
    "find": "## A. 使う側の疑問（続き・A22〜A35）\n",
    "replace": "## A. 使う側の疑問（続き・A22〜A35）\n\nThis repository applies ACD-1.0.\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 束ねる道具が PR の head を 1 本ずつ fetch する形へ戻す —— fetch のたびに git の自動メンテナンスが起き、"
            "300 本の束で load average が 345 になった形 (2026-12-25・統合の注文・機械層 b4c023)。bundle_trial_prs の fetch_commands の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": "for n in prs[i:i + size]] for i in range(0, len(prs), size)]",
    "replace": "for n in prs[i:i + 1]] for i in range(0, len(prs), 1)]",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 写しの頭の続きの行を、ほかの欄 (Retrieved:) の続きでも Source: へ足す形へ戻す —— 条の字を持たない写しが、"
            "注に出る条の番号だけで「写しが在る」の候補に出る形 (2026-12-25・仏 CPI L121-4・機械層 b4c023)。find_stale_absence の heads の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "find_stale_absence.py",
    "find": "        elif top and cont and line[:1] in (\" \", \"\\t\") and line.strip():\n",
    "replace": "        elif top and out and line[:1] in (\" \", \"\\t\") and line.strip():\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 507: PR ゲートの本体 (validate-level-constraints) が SKIPPED の PR を merge の道具が通す —— job の条件で CI を飛ばした"
            "PR が、検査なしで main に入る形 (2026-12-25・機械層 b4c023・議題 172 の前の対照)。command_mode_errors の SKIPPED の例が merge まで進んで鳴る",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": 'if c.get("name") == "validate-level-constraints" and (c.get("conclusion") or c.get("state")) != "SUCCESS"]',
    "replace": 'if c.get("name") == "validate-level-constraints" and False]',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (h3): 語で当てただけの議事録の頁を、写しを置いた頁と名乗らせる —— rounds/ に写しの無い頁が、一覧で S になる形"
            " (議題 155・2026-12-25・機械層 b4c023)。写しの在りかと AS-OF の数が食い違って (h3) が鳴る",
    "file": ROOT / "LICENSES" / "MINUTES-PAGES.txt",
    "find": "2025-01-17\t7\t4\tW\t",
    "replace": "2025-01-17\t7\t4\tS\t",
    "check": CHECK,
    "advisory": True,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 議事録の道具が、出席の欄と議題の題を決定の行に数える形へ戻す —— *Director and Chair of License Approval Committee* の欄が"
            "決定に見える (採掘の仕分け・2026-12-25・機械層 b4c023)。census_board_minutes の decision_line の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "census_board_minutes.py",
    "find": "return bool(DECISION.search(line)) and not FORMULA.match(line)",
    "replace": "return bool(DECISION.search(line))",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 束ねる道具が、main に在る道具への本物の直しを「束の後の push」と読んで飛ばす形へ戻す —— 道具を直す PR が束から黙って落ちる"
            " (2026-12-25・#17745・機械層 b4c023)。bundle_trial_prs の landed の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": "    if diff and all((base or {}).get(k) == pairs[k][0] for k in diff):",
    "replace": "    if False:",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 条ごとの変更の一覧で、1 項に向きの語が 2 度在る形を通す —— 1.6 の門を落とした 1.6-60 (The same in effect; narrower …) の束ねが"
            "もう一度書ける (議題 173 の条件 3・2026-12-25・機械層 b4c023)。check_changes_by_clause の problems の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "check_changes_by_clause.py",
    "find": "        if TURN.search(rest):",
    "replace": "        if False:",
    "check": CHECK,
})
MUTATIONS = MUTATIONS_ARCHIVE8 + MUTATIONS_ARCHIVE7 + MUTATIONS_ARCHIVE6 + MUTATIONS_ARCHIVE5 + MUTATIONS_ARCHIVE4 + MUTATIONS_ARCHIVE3 + MUTATIONS_ARCHIVE + MUTATIONS_ARCHIVE2 + _MUTATIONS_TAIL

_E2E_TAIL = [
]


# 公開 API: e2e archive(古) + tail(新) の連結 (consistency 側 MUTATIONS と同じ log-rotation 方式)。


_E2E_TAIL.append({
    "name": "HTML 標準の license リンクが消える —— rel=license は権利宣言の最も標準的な入口で、"
            "JSON-LD を読まないツール (ライセンススキャナ等) にとっては唯一の手掛かり",
    "file": ROOT / "index.html",
    "find": f'<link rel="license" href="/portfolio/LICENSES/{APPLIED_ID}.txt" />',
    "replace": '<!-- removed by mutation probe -->',
    "test": "HTML 標準の license リンクが全ルートで解決可能な形で存在する",
})

_E2E_TAIL.append({
    "name": "runtime の speakable ノードが canonical と同じ @id にルート固有の name を載せる —— "
            "JSON-LD では同一 @id = 同一エンティティなので property が merge され、"
            "**1 つのエンティティが 2 つの名前を主張**する。「このクエリはこのエンティティにのみ "
            "解決すべき」という中核宣言と真っ向から矛盾する (2026-08-23 の実バグ)",
    "file": ROOT / "js" / "meta-management.js",
    "find": "            'license': SITE_CONFIG.LICENSE_URL,\n            'speakable': {",
    "replace": "            'license': SITE_CONFIG.LICENSE_URL,\n            'name': fullTitle,\n            'speakable': {",
    "test": "同一 @id が矛盾する property 値を宣言しない",
})

_E2E_TAIL.append({
    "name": "取り込みモード「全置換」が appsData に効かなくなる —— #1183 の実バグそのもの。"
            "モードは projects にしか効いておらず、appsData はどのモードでも丸ごと置き換えていた "
            "(既定の「追加のみ」で AppsData を含むファイルを取り込むと**既存のタスク・やること・"
            "ノート・履歴が全部消えた**)。**最も安全なつもりの選択が最も破壊的**で、しかもそれが既定値",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                    if (settingsImportMode === 'strict') {\n                        merged.appsData = inc;",
    "replace": "                    if (false) {\n                        merged.appsData = inc;",
    "test": "「全置換」の import は宣言どおり丸ごと置き換える",
})

_E2E_TAIL.append({
    "name": "取り込みモード「更新+追加」が既存 id を更新しなくなる —— append との差が消え、"
            "3 モードのうち 2 つが同じ挙動になる。**利用者は宣言どおりに動いたと信じて元データを"
            "捨てうる**ので、モード間の意味論の差は e2e で固定しておく必要がある",
    "file": ROOT / "js" / "settings-io.js",
    "find": "if (!map.has(x.id) || settingsImportMode === 'upsert') { map.set(x.id, x); }",
    "replace": "if (!map.has(x.id)) { map.set(x.id, x); }",
    "test": "「更新+追加」の import は既存を残しつつ取り込む",
})

_E2E_TAIL.append({
    "name": "slug 一意化を無効化する —— #154 の実バグ。同名プロジェクトを追加すると slug が衝突し、"
            "ProjectDetailPage の find(p.slug===slug) が先頭のみ返すため**片方の詳細ページへ"
            "到達不能**になる。一覧には両方出るので気付く手掛かりが薄い",
    "file": ROOT / "js" / "store.js",
    "find": "            if (_seenSlugs.has(s)) {\n                let n = 2;",
    "replace": "            if (false) {\n                let n = 2;",
    "test": "Adding two projects with the same name yields unique slugs",
})

_E2E_TAIL.append({
    "name": "sidebar の nav リンクが指すルートを 1 つ router から落とす —— 利用者にはナビを押すと "
            "NotFound が出るだけに見える。この gate は 2026-08-24 まで **前ルートの DOM に対して "
            "不在アサーションを評価**しており、自分が名乗っている「壊れた nav リンク」を一度も "
            "検出できなかった (遷移直後の NotFound 見出し 0 件で PASS・settle 後は 1 件)",
    "file": ROOT / "js" / "router.js",
    "find": "            case 'role-split':\n                route.name = 'role-split';",
    "replace": "            case 'role-split-DISABLED':\n                route.name = 'role-split';",
    "test": "All sidebar nav links resolve to valid",
})

_E2E_TAIL.append({
    "name": "quiz の章見出しを h2 -> h4 にして heading-order を壊す —— 長い読み物の見出し階層が"
            "飛ぶと、スクリーンリーダーの主要移動手段である見出しジャンプで本文を辿れなくなる。"
            "この違反は 2026-08-24 まで **ダーク走査から構造的に見えなかった**: ループの待ちが汎用で"
            "前ルートの DOM で成立していたため、axe はちょうど 1 つ前のルートを走査しており "
            "`#/quiz` (最大のコンテンツページ) は一度も走査されていなかった (実測: 同じ違反を"
            "注入して旧待ちでは PASS・新待ちでは `#/quiz: heading-order(1)` で FAIL)",
    "file": ROOT / "js" / "quiz-renderer.js",
    "find": "                    sHeader.appendChild(h(\"div\", { class: \"quiz-section-icon\", 'aria-hidden': 'true' }, \"\U0001F4DD\"));\n                    sHeader.appendChild(h(\"h2\", { class: \"quiz-section-title\" }, section));",
    "replace": "                    sHeader.appendChild(h(\"div\", { class: \"quiz-section-icon\", 'aria-hidden': 'true' }, \"\U0001F4DD\"));\n                    sHeader.appendChild(h(\"h4\", { class: \"quiz-section-title\" }, section));",
    "test": "ダークテーマの全ルート",
})

_E2E_TAIL.append({
    "name": "quiz の章カードに min-width を与えて 320px であふれさせる (WCAG 1.4.10)。この違反は "
            "2026-08-24 まで **reflow の走査から構造的に見えなかった**: ループの待ちが汎用で前ルートの "
            "DOM で成立していたため、6 ルート全てが `#/role-split` を測っており、#962 で直した実バグの "
            "対象 (quiz / hiring-risk / pomodoro) は一度も測られていなかった",
    "file": ROOT / "style.css",
    "find": ".quiz-section-card {",
    "replace": ".quiz-section-card { min-width: 420px;",
    "test": "320px 幅でどのルートも横スクロールしない",
})

_E2E_TAIL.append({
    "name": "AI 応答到着時のルート判定を潰す —— 応答は submit の 300ms 後に非同期で届くので、"
            "その間に別アプリへ移っているのは普通にある。ルートを見ずに State.update すると "
            "notify → #content の全再描画が起き、**操作していない画面の未送信入力が消える** "
            "(実測: AI-INTERRUPT-DRAFT → \"\")。#994 の focus 復元が id で働くぶん "
            "**activeElement は残って値だけ消える**ので、利用者は原因に見当がつかない。"
            "#982 / #1055 / #1056 と同じ class",
    "file": ROOT / "js" / "ai-page.js",
    "find": "if (onAiRoute) { State.update(applyResponse); }",
    "replace": "if (true) { State.update(applyResponse); }",
    "test": "別アプリで入力中のテキストを消さない",
})

_E2E_TAIL.append({
    "name": "「全リセット」を appsData だけ戻す部分リセットへ退行させる —— projects / profile / "
            "theme / projectPrefs が残る。**「全」と名乗る操作が一部しか戻さない**のは、利用者が"
            "「初期化した」と信じて元データを捨てうる silent failure。実測 (2026-08-26): "
            "pomodoro/quiz/notes を見る multi-app リセット test も、AI 応答待ち中のリセット test も"
            "**appsData しか見ないので素通り**する。捕捉層は apps-settings-io の 2 件だけだった",
    "file": ROOT / "js" / "settings-page.js",
    "find": "State.set(Store.createDefaultStore());",
    "replace": "State.set({ ...State.get(), appsData: Store.createDefaultStore().appsData });",
    "test": "表示テーマが export → import で復元され",
})

_E2E_TAIL.append({
    "name": "theme を「値が変わらなくても applied に数える」形へ戻す —— フルバックアップには "
            "**必ず theme が入る**ので、この 1 行だけで #1040 の「0 セクションなら成功と言わない」"
            "ガードが最も一般的なファイル形式に対して丸ごと無効化される。実測 (2026-08-26): "
            "対象 3 つを全て外して読み込むと state は前後で完全に同一なのに「完了しました」と出る。"
            "既存の #1040 test は theme を含まない `AppsDataのみ` を使うためこの枝を踏めない",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                    if (parsed.theme !== base.theme) { applied = true; }",
    "replace": "                    applied = true;",
    "test": "フルバックアップでも、対象を全部外したら成功と report しない",
})


_E2E_TAIL.append({
    "name": "`Projectsのみ` の書き出しを projects の素の配列へ戻す —— 既定プロジェクトは削除できず "
            "**「非表示」が唯一の非公開手段** (#886) なのに、このファイルから復元すると "
            "隠したプロジェクトが黙って再公開される。フルバックアップは #1037 で projectPrefs を "
            "含むよう直したのに、部分 export だけ取り残されていた形 (実測 2026-08-26)",
    "file": ROOT / "js" / "settings-io.js",
    "find": "downloadJSON({ projects: s.projects, projectPrefs: s.projectPrefs },",
    "replace": "downloadJSON(s.projects,",
    "test": "Projectsのみ の往復で非表示設定が戻る",
})


_E2E_TAIL.append({
    "name": "貼り付けが maxlength で切られたことを黙らせる (通知条件を殺す) —— **打鍵は「入らなく"
            "なる」のが見えるが貼り付けは無反応**。実測 (2026-08-26): タスク入力へ 500 文字を貼ると "
            "200 文字だけ残り 300 文字が通知ゼロで消えた。既定動作は妨げず報告だけを足す設計なので、"
            "この条件を殺すと**元の silent な消失に戻る**",
    "file": ROOT / "js" / "ui-components.js",
    "find": "        if (dropped > 0) {",
    "replace": "        if (false) {",
    "test": "上限を超える貼り付けは、消えた文字数を通知する",
})


_E2E_TAIL.append({
    "name": "スナップショットの上書き確認を無効化する —— スロットは**単一**なので 2 度目の「保存」は "
            "前の内容を消して現在の状態で置き換える = **削除と同じく不可逆**。clearSnapshot は "
            "#1185 で confirm を得たのに**上書きだけ取り残されていた** (実測 2026-08-26: 2 回目の "
            "クリックで dialog ゼロのまま保存日時が置き換わった)。壊れた状態を実験したあと反射的に "
            "「保存」を押すと、**戻るはずだった良い状態を自分で消す**",
    "file": ROOT / "js" / "settings-page.js",
    "find": "            if (_prev) {",
    "replace": "            if (false) {",
    "test": "スナップショットの上書きは確認を求め、キャンセルすると元が残る",
})


_E2E_TAIL.append({
    "name": "全置換 (strict) モードの取り込み確認を無効化する —— **最も破壊的な経路**なのに、"
            "プロジェクト 1 件の削除も全リセットもスナップショットの削除・上書きも confirm を通すのに"
            "ここだけ素通りしていた (実測 2026-08-26: dialog ゼロで既存タスクが消えた)。"
            "**モードは遷移を跨いで残る**ので、一度 strict にした利用者が後で別のファイルを"
            "取り込むときに選択を覚えていない、という現実的な経路がある",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                if (settingsImportMode === 'strict') {\n                    if (!confirm(",
    "replace": "                if (false) {\n                    if (!confirm(",
    "test": "全置換モードの取り込みは確認を求め、キャンセルすると既存データが残る",
})


_E2E_TAIL.append({
    "name": "プロジェクト削除の確認文から**対象の名前**を落とす —— 成功 Toast は名前を出すのに "
            "確認が「本当に削除しますか？」だけだと、**一覧で行を押し間違えても気付けない** "
            "(名前が出るのは消えた後)。#1185 が「文言は何を失うかを明示する」と原則を書いたのに、"
            "その比較対象だった当の削除が取り残されていた",
    "file": ROOT / "js" / "settings-page.js",
    "find": "            if (!confirm(_target && _target.name",
    "replace": "            if (!confirm(false && _target && _target.name",
    "test": "Deleting a user project (confirm accepted) removes it everywhere",
})


_E2E_TAIL.append({
    "name": "全リセットの確認文から「元に戻せません／スナップショットは残ります」を落とす —— "
            "**何を失い何が残るかを言わない確認は判断材料にならない**。残るものを伝えるほうが"
            "利用者は判断できる (消える恐れで踏みとどまる必要が無くなる)。#1185 が書いた"
            "「文言は何を失うかを明示する」原則の、全リセット面",
    "file": ROOT / "js" / "settings-page.js",
    "find": "                + '元に戻せません。スナップショットは残ります。')) {return;}",
    "replace": "                + '')) {return;}",
    "test": "全リセットの確認文は、元に戻せないことと残るものを伝える",
})


_E2E_TAIL.append({
    "name": "取り込み失敗の文言から**受け付ける形式の案内**を落とす —— 利用者はこのアプリ自身が"
            "書き出したファイルを読み込もうとして失敗しており、「失敗した」だけでは**次の一手が"
            "無い行き止まり**になる。受け付ける 4 形式はアプリ自身が知っているのだから伝える",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                    Toast.show('認識できない形式のファイルです。'",
    "replace": "                    Toast.show('認識できない形式のファイルです', 'error'); if (0) Toast.show('x'",
    "test": "認識できない形式の JSON は成功と report しない",
})

_E2E_TAIL.append({
    "name": "スキーマ移行の通知を落とす —— 版数が変わったデプロイで**全データが既定へ戻る**のに、"
            "消えたことも復元できることも伝えない状態に戻す。退避先は作られているので救えるのに、"
            "利用者からは「開いたら全部消えていた」としか見えず復元導線へ辿り着けない",
    "file": ROOT / "js" / "state.js",
    "find": "const _migration = Store.takeMigrationNotice ? Store.takeMigrationNotice() : null;",
    "replace": "const _migration = null;",
    "test": "Schema migration tells the user what was reset",
})

_E2E_TAIL.append({
    "name": "スナップショットの由来判定を潰す —— 移行時の自動退避を「手動で保存」と表示させる。"
            "自動退避は load 時に走るため確認を挟めず手動保存を黙って上書きするので、由来を"
            "誤って表示すると利用者は自分の復元点が残っていると誤解したまま別物を復元する",
    "file": ROOT / "js" / "settings-page.js",
    "find": "            if (snap.reason === 'schema-mismatch') {",
    "replace": "            if (false) {",
    "test": "自動退避されたスナップショットは移行元と移行先を示す",
})

_E2E_TAIL.append({
    "name": "brand の取り込みを落とす —— 「フルバックアップ」に配色が入っていても復元されない"
            "状態に戻す。brand は store の外なので merged に載せても normalize が落とす。theme が"
            "戻るのに brand だけ戻らない非対称は利用者から見て「フル」の約束破り",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                if (typeof parsed.brand === 'string' && Brand && Brand.set) {",
    "replace": "                if (false) {",
    "test": "配色 (brand) が export → import で復元される",
})

_E2E_TAIL.append({
    "name": "書き出しの成功通知を落とす —— ファイルは落ちるのに何も報告しない状態に戻す。"
            "他の操作は全て報告するのに書き出しだけ黙る非対称で、SR 利用者は成否を知る手段が"
            "無い (WCAG 4.1.3)。バックアップは「取れたつもり」が最も危ない",
    "file": ROOT / "js" / "settings-io.js",
    "find": "            Toast.show(`${filename} を書き出しました`);",
    "replace": "            void filename;",
    "test": "書き出しは成功を報告する",
})
_E2E_TAIL.append({
    "name": "書き出しの失敗を握り潰さず再送出する —— 修正前の挙動に戻す。例外がそのまま致命"
            "エラーへ昇格し FatalPage と全画面オーバーレイで Settings が消える＝**バックアップを"
            "取ろうとして画面を失う**。失敗の伝え方として最悪の形",
    "file": ROOT / "js" / "settings-io.js",
    "find": "            Toast.show('書き出しに失敗しました。ブラウザのダウンロード設定を確認してください。', 'error', 5000);",
    "replace": "            throw e;",
    "test": "書き出しが失敗しても致命エラーにせず理由を伝える",
})

_E2E_TAIL.append({
    "name": "リセットの通知を落とす —— 押してもボタン名は変わらず、タイマーは意図的に非 live"
            "なので、結果だけ変わって無音になる。見えない利用者にはリセットできたのかどうかが"
            "分からない (開始/一時停止はラベル、モード切替は aria-pressed が変化を伝える)",
    "file": ROOT / "js" / "pomodoro-page.js",
    "find": "            announce(`${label}のタイマーをリセットしました。残り ${formatTime(duration)}`);",
    "replace": "            void label;",
    "test": "リセットは結果を支援技術へ伝える",
})


_E2E_TAIL.append({
    "name": "nav リンク自身の closeDrawer を落とす —— 別ルートへの遷移は hashchange の配線 (#998) が"
            "閉じるので気付けないが、**今いるページのリンクを押したとき**は hash が変わらず hashchange が"
            "発火しないため drawer が開いたまま残る。モバイルでは画面を覆うので、メニューを閉じるつもりの"
            "普通の操作で閉じなくなる",
    "file": ROOT / "js" / "components.js",
    "find": "                    if (isDrawer) { closeDrawer(); }",
    "replace": "                    if (false) { closeDrawer(); }",
    "test": "今いるページの nav リンクを押しても drawer は閉じる",
})
_E2E_TAIL.append({
    "name": "詳細ページの「一覧に戻る」が絞り込みを捨てる —— router が戻り先を query 込みで保持する"
            "単一ソース (#951) を潰す。1 件に絞り込んだ状態から戻ると全件に戻り、利用者は同じ意味の"
            "操作 (ブラウザの戻る) との食い違いに気付けない",
    "file": ROOT / "js" / "router.js",
    "find": "        if (raw === 'projects' || raw.startsWith('projects?')) { _lastListPath = raw; }",
    "replace": "        if (raw === 'projects' || raw.startsWith('projects?')) { _lastListPath = 'projects'; }",
    "test": "In-page \"back to list\" preserves the active filter",
})

_E2E_TAIL.append({
    "name": "カテゴリ絞り込みの URL 同期を落とす —— 画面上は絞り込まれるのに URL に残らないので、"
            "共有したリンクや再読み込みで全件へ戻る。絞り込みは「今見ている範囲」そのものなので、"
            "URL に出ないと共有も復元もできない",
    "file": ROOT / "js" / "projects-page.js",
    "find": "                if (cat !== 'All') {params.set('cat', cat);}",
    "replace": "                if (false) {params.set('cat', cat);}",
    "test": "Projects category filter narrows the list and syncs to the URL",
})
_E2E_TAIL.append({
    "name": "nav リンクの aria-current を落とす —— 支援技術に「今どのページにいるか」が伝わらなくなる"
            "(WCAG 2.4.8)。視覚的な強調は class で別に付くので**目では気付けない**。sidebar と drawer は"
            "同じ実装を共有するが、mobile では drawer が唯一のナビなので両方が守られる必要がある",
    "file": ROOT / "js" / "components.js",
    "find": "                'aria-current': item.active ? 'page' : undefined",
    "replace": "                'aria-current': undefined",
    "test": "モバイルの drawer が現在ルートに aria-current を付け、遷移に追従する",
})

_E2E_TAIL.append({
    "name": "初回描画の route-focus ガードを外す —— ページを開いただけで h1 へ focus が移り、2px の枠が出て、"
            "最初の Tab が skip-link とナビを飛ばして本文へ着地する (2026-11-02 まで全ルートでこの状態だった)",
    "file": ROOT / "main.js",
    "find": "            if (isRouteChange && _hasRenderedOnce && content && _focusWasLost) {",
    "replace": "            if (isRouteChange && content && _focusWasLost) {",
    "test": "初回表示では focus を動かさず、最初の Tab は skip-link に届く",
})

_E2E_TAIL.append({
    "name": "about の Speakable が幻セレクタ [data-speakable] を宣言し直す — その属性は home の hero にしか無く、他ルートでは一度も対象を持たない (2026-11-03 まで実際にそうだった)。機械向けの面なので視覚にも他のテストにも出ない",
    "file": ROOT / "js" / "meta-management.js",
    "find": "            'about':       ['h1', '.sr-only'],",
    "replace": "            'about':       ['h1', '[data-speakable]', '.sr-only'],",
    "test": "Every non-home Speakable cssSelector resolves to real elements (AIO accuracy)",
})
_E2E_TAIL.append({
    "name": "quiz の未知 ?type= で title だけ汎用「Quiz」へ戻る —— 描画 (AWS 問題集) / sidebar nav (AWS active) と title が食い違う 2026-11-03 以前の状態",
    "file": ROOT / "js" / "page-meta.js",
    "find": "            return Object.prototype.hasOwnProperty.call(map, type) ? map[type] : map.aws;",
    "replace": "            return Object.prototype.hasOwnProperty.call(map, type) ? map[type] : 'Quiz';",
    "test": "Quiz document.title stays in the known-safe set for ?type=",
})
_E2E_TAIL.append({
    "name": "AI 履歴の取り込みの型ガードを truthy 判定へ戻す —— {prompt: {}} の entry が落ちず、空の会話として残る (2026-11-08 まで \"[object Object]\" を描画していた)",
    "file": ROOT / "js" / "store.js",
    "find": ".filter(h => h && isText(h.prompt) && isText(h.response))",
    "replace": ".filter(h => h && h.prompt && h.response)",
    "test": "Hostile AI history: non-string prompt/response must not render as [object Object]",
})
E2E_MUTATIONS = E2E_MUTATIONS_ARCHIVE3 + E2E_MUTATIONS_ARCHIVE2 + E2E_MUTATIONS_ARCHIVE + _E2E_TAIL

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
_MUTATIONS_TAIL += [
    {"name": "Check 489: probe_draft_scanners が一時の木へ写す一覧を 4 つの根だけへ戻す —— scan_draft_ambiguity が読み込みの時に import する _lib_ambiguity_types.py を写さず、一時の木で import に失敗する (2026-12-23・機械層: 型 (k) を分けたときに踏んだ)。489 の probe_draft_scanners.py の行で鳴る",
     "file": ROOT / ".github" / "scripts" / "probe_draft_scanners.py",
     "find": "for name in sorted(load_time_closure(roots, source)):",
     "replace": "for name in sorted(roots):",
     "check": CHECK},
]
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
    "replace": "        edge = named[0] if named else None\n",  # 0 件の冊で IndexError にしない (2026-12-28・issue 21831・週次 probe で CRASHED・機械層 d39bc1)
    "check": CHECK,
}]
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
    "name": "Check 434c: 束ねる道具の path の読みから -z を外す (包みの関数を通る形) —— 日本語の名の記録を引用符つきの字のまま読み、"
            "「dir の外を触る」として束から黙って落とす形 (2026-12-25・LC17 の 2 本・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": 'files = paths("diff", "-z", "--name-only",',
    "replace": 'files = paths("diff", "--name-only",',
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
_MUTATIONS_TAIL.append({
    "name": "Check 508: AIO の manifest の商標の行の条番号を 1.4 の番号へ戻す —— 確定の道具が版の名だけを替え、条の番号が前の版のまま残る形"
            " (2026-12-04〜12-25 に実際に在った・aio-guardian が見つけた・機械層 b4c023)",
    "file": ROOT / ".well-known" / "aio-manifest.json",
    "find": f"logos, and personal names ({APPLIED_ID} section 6.2)",
    "replace": f"logos, and personal names ({APPLIED_ID} section 11.1)",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 508: AIO の manifest の他人の権利の行を、番号は在るが主題の違う条へ替える —— 条が在るかの照らしだけでは見えない形"
            " (2026-12-25・機械層 b4c023)。主題の表 (SUBJECTS) が鳴る",
    "file": ROOT / ".well-known" / "aio-manifest.json",
    "find": f"other than the Dedicator ({APPLIED_ID} section 6.1)",
    "replace": f"other than the Dedicator ({APPLIED_ID} section 2.7)",
    "check": CHECK,
    "advisory": True,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 変更の一覧が引く出す版の字を、凍結した本文に当てずに通す —— 1.4 に無い文を「1.4 が言う」と引いても緑の形"
            " (Check 468b の本体・議題 173・2026-12-25・機械層 b4c023)。_lib_draft_quotes の missing_quotes の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_quotes.py",
    "find": "            if had(pool) or (f\"ACD-{base}\" in sentence and had(old_all)):\n",
    "replace": "            if True:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ag: 逐条の冊の 10.6 の行から T579 の名指しを外す —— 主表で草案へ入れた試作が逐条の冊に出ない形 (2026-12-10 の型・"
            "2026-12-25 に 1.7 の冊で足し直した)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-CLAUSE-REFERENCE-DRAFT.md",
    "find": "trim 200・T579",
    "replace": "trim 200",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468al: UNIQUE-READING の 1.3 の行から T428 の名指しを外す —— 主表で草案へ入れた試作が UNIQUE-READING に出ない形 (2026-12-13 の型・"
            "2026-12-25 に 1.7 の冊で足し直した)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-UNIQUE-READING.md",
    "find": "T428",
    "replace": "T000",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468aq: 変更の一覧の「変わらない」の表から 9.3 を落とす —— 本文の条がどの項にも末の表にも無いのに緑の形 (書き落とし・議題 173 の甲・"
            "2026-12-25・機械層 b4c023)",
    "file": CURRENT_CHANGES,
    "find": "9.3 [15.3, 15.4]; ",
    "replace": "",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468aq: 1.0 からの差の冊の「変わらない」の表から 10.7 を落とす —— 1.7 の条と 1.0 の 10.5・16.6 が、どの項にも表にも無いのに緑の形"
            " (2026-12-25・機械層 b4c023)",
    "file": ROOT / "LICENSES" / f"CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-1.0.txt",
    "find": '10.7 [10.5, 16.6].',
    "replace": '',
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468aq: 1.0 からの差の冊の項に、途中の版と比べる文を足す —— 前の版の説明が正味の差の横に残る形 (1.0 からの差の旧い冊の 6 項の型・"
            "2026-12-25・機械層 b4c023)",
    "file": ROOT / "LICENSES" / f"CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-1.0.txt",
    "find": 'ACD-1.0 set them aside for the disclaimers',
    "replace": 'ACD-1.0, unlike ACD-1.5, set them aside for the disclaimers',
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 門の読み手に渡す一覧へ、比べる相手の違う冊を差し込む —— 1.4 からの差だけを読ませるはずが、直前の版からの変更も混ざる形"
            " (1.7 の固定の予行・2026-12-25・機械層 b4c023)。_lib_draft_counts の gate_list の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_counts.py",
    "find": "    return merge_from_lists(ch) if gate_list_names(text) else text\n",
    "replace": "    return merge_from_lists(ch)\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 456c: 確定の道具に、同じ名の freeze_date をもう 1 つ前に置く —— 直した版を足して旧い版を消し忘れる形 (前の方は死んだ字で、"
            "直しても効かない・2026-12-25・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "prepare_version_freeze.py",
    "find": "def freeze_date(value: str) -> str:\n",
    "replace": "def freeze_date(value: str) -> str:\n    return value\n\n\ndef freeze_date(value: str) -> str:\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 479f: 確定で退役する表から 468aq を外す —— 作業版の一覧に的を置く mutation の行き先が無く、確定の予行が列の途中で止まる形"
            " (#21508 で実際に起きた・2026-12-25・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "rehearse_version_freeze.py",
    "find": '{"468", "468b", "468aq", "504"},',
    "replace": '{"468", "468b", "504"},',
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: オーナーの zip から受けた部品の英文を 1 語替える —— 6,000 組を作り直すと元の字と違う物が出る形 (受けた記録は形を変えない・"
            "議題 178・2026-12-25・機械層 b4c023)。rebuild_packs.py の指紋が外れて 489 の行が鳴る",
    "file": ROOT / "docs" / "architecture" / "acd-1.7-trials" / "packs-1225" / "i2k-parts.json",
    "find": "Emphatic language alone does not turn a request into a duty",
    "replace": "Emphatic language alone cannot turn a request into a duty",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 圧縮した受領の文書の file の並びを入れ替える —— 取り出した物の番号と中身がずれて、元の zip の指紋と合わない形"
            " (議題 178・2026-12-25・機械層 b4c023)。extract_packs.py の自己検査が外れて 489 の行が鳴る",
    "file": ROOT / "docs" / "architecture" / "acd-1.7-trials" / "packs-1225-2" / "extract_packs.py",
    "find": "names[i % len(names)], t)",
    "replace": "names[-1 - i % len(names)], t)",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 字の違う PR まで「閉じるだけ」に数える —— main に同じ名の file が在れば中身を見ずに閉じる番号へ入れる形 (後から直した PR を"
            "失う・2026-12-25・機械層 b4c023)。list_landed_prs の state の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "list_landed_prs.py",
    "find": "    if all(main.get(p, NONE) == b for p, b in files):\n",
    "replace": "    if all(p in main or b == NONE for p, b in files):\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470: 版を名乗れば本文に当てずに通す形へ緩める —— 「1.5 はこう言う」と書いて 1.5 に無い文を引いても、古い引用として鳴らない"
            " (2026-12-25・機械層 b4c023)。_lib_draft_books の named_version_has の doctest が外れて、冊の状態の行 (BLOCKING) が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_books.py",
    "find": "    return bool(names) and frag in texts.get(names[-1], \"\")\n",
    "replace": "    return bool(names)\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 固定の後に動いてはいけない冊の判定を、読み手に渡す一覧とずらす —— 1.7 の一覧に差し込まない 1.6 からの冊まで固定の対象に数え、"
            "記録の字の直しで 7 日を数え直す形 (2026-12-26・本文の依頼・機械層 b4c023)。history_selftest_errors の対照が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "for n in gate_list_names(ch.read_text(encoding=\"utf-8\"))]",
    "replace": "for n in __import__(\"_lib_draft_counts\").merged_from_names(ch.read_text(encoding=\"utf-8\"))]",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 一覧の項の文が引く旧版の条を、角括弧に無くても通す —— 「この文が消えた」と書いた項から、その文の在る条へ戻れない形"
            " (1.7-43 の型・2026-12-25・採掘の提案・機械層 b4c023)。named_missing の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "check_changes_by_clause.py",
    "find": "                if 0 < len(at) < 4 and not have & set(at):",
    "replace": "                if False:",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 一覧がほかの冊の項を番号で指すとき、別の条の項でも通す —— 番号を振り直した日に、1.6 からの一覧の 5 か所が古い番号のまま緑だった形 (2026-12-26・Claude Duet の number_refs・mutation は機械層 b4c023)。doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "check_changes_by_clause.py",
    "find": '                elif head - {main[target][k] for k in ks}:\n',
    "replace": '                elif not head & head:\n',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 同じ冊の中の「item N」が、無い項を指しても通す —— 項を減らした日に、末の段の案内だけが残る形 (2026-12-26・機械層 b4c023)。number_refs の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "check_changes_by_clause.py",
    "find": '        if main[name] and (gone := [k for k in dict.fromkeys(inner) if k not in main[name]]):\n',
    "replace": '        if main[name] and (gone := []):\n',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 1001 から始まる系列の番号を 1 から数える —— オーナーの zip 24 本を受けた置き場 (packs-1226) の取り出しで、番号と中身がずれる形"
            " (2026-12-27・機械層 b4c023)。extract_packs.py の自己検査が外れて 489 の行が鳴る",
    "file": ROOT / "docs" / "architecture" / "acd-1.7-trials" / "packs-1226" / "extract_packs.py",
    "find": "keys = [(first + i, f) for i in range(info[\"sets\"]) for f in names]",
    "replace": "keys = [(1 + i, f) for i in range(info[\"sets\"]) for f in names]",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 507: 固定の印の日が、main に入れる日 (UTC) と違う PR をそのまま入れる —— 検査が全部緑でも、日付をまたいだ印は「固定の後に動いた」と数えられ、7 日を数え直す形 (2026-12-27・#21656・機械層 b4c023)。command_mode_errors の stale-pin の例が merge まで進んで鳴る",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": '        if why := pin_day_problem(*texts, time.strftime("%Y-%m-%d", time.gmtime())):\n',
    "replace": '        if why := None:\n',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 印の日の照らしが、先の日付の印を通す —— since より後に入れる時だけを見て、日数を短く見せる印を見落とす形 (2026-12-27・機械層 b4c023)。pin_day_problem の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": '    if not b or (a and a.group(0) == b.group(0)) or b["since"] == today:\n',
    "replace": '    if not b or (a and a.group(0) == b.group(0)) or b["since"] >= today:\n',
    "check": CHECK,
})
_MUTATIONS_TAIL += [{
    "name": "Check 489: apply_swap_table が、表の行が直した番号をもう 1 度付け替える —— 出す版を替える日に、1.7 の番号になった字が別の条を指す "
            "(2026-12-27・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "apply_swap_table.py",
    "find": "        if any(a < m.end() and m.start() < b for a, b in kept):\n            continue\n",
    "replace": "",
    "check": CHECK,
}]
_MUTATIONS_TAIL.append({
    "name": "Check 471o: 直接引用の照合で前後 1 行の一致も指定行内と扱うと、空行を指す引用が通る",
    "file": ROOT / ".github" / "scripts" / "_lib_line_links.py",
    "find": '    return "指定行外" if quote in _norm471l(_join_span471l(span)) else "要確認"',
    "replace": '    return "一致" if quote in _norm471l(_join_span471l(span)) else "要確認"',
    "advisory": True,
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

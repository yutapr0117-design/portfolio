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
_MUTATIONS_TAIL.append({
    "name": "Check 477: 2026-08-26 に license-discuss へ送った控えの中の 1.0 の本文の 1 語を変える (ambiguous → unclear) —— 送った本文と凍結した正本が"
            "食い違う。2026-11-30 に名指す mutation の無い 28 件を当てて回ったとき、477 は試しで caught だった (登録だけが無かった)",
    "file": ROOT / "LICENSES" / "rounds" / "2026-08-26-license-discuss-sent.txt",
    "find": "       proved ambiguous in practice, and because a permission that an automated",
    "replace": "       proved unclear in practice, and because a permission that an automated",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 16: screenshot の test から baseline-skip guard の if を消す —— baseline の無い run で常に落ちる。旧版は関数の定義 "
            "(function baselineExists) で満たされ SURVIVED だった (2026-11-30・名指す mutation の無い 29 件の 1 つ)",
    "file": ROOT / "e2e" / "portfolio.spec.js",
    "find": "  if (!baselineExists('homepage-baseline') && !isSnapshotUpdateMode()) {\n"
            "    test.skip(true, 'No screenshot baseline found. Run update-playwright-snapshots workflow to generate.');\n  }\n",
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 41: aio-monitoring.yml の git add から .well-known/aio-manifest.json を外す —— 監視ログと digest が別の commit になる。"
            "旧版は注釈の「aio-manifest.json の」で満たされ、この mutation が SURVIVED だった (2026-11-30・名指す mutation の無い 32 件の 1 つ)",
    "file": ROOT / ".github" / "workflows" / "aio-monitoring.yml",
    "find": "              .well-known/aio-manifest.json \\\n",
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 48: update-playwright-snapshots.yml の pull-requests を read へ —— PR を作る step が権限を欠く (2026-11-30・名指す mutation の無い 32 件の 1 つ)",
    "file": ROOT / ".github" / "workflows" / "update-playwright-snapshots.yml",
    "find": "  contents: write\n  pull-requests: write",
    "replace": "  contents: write\n  pull-requests: read",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 55: architecture-validation.yml の node --check の step を、globstar も npm run lint:js も無い生の LINT_TARGET の展開へ戻す —— js/ の直下の file が"
            " lint から黙って外れる (Stage 5-j)。旧版は注釈の「`npm run lint:js` as the …」で満たされ SURVIVED だった (2026-11-30)",
    "file": ROOT / ".github" / "workflows" / "architecture-validation.yml",
    "find": "          shopt -s globstar\n          npm run lint:js\n          echo \"node --check: PASS (via npm run lint:js — package.json authoritative)\"",
    "replace": "          LINT_TARGET=\"js/**/*.js main.js\"\n          for f in $LINT_TARGET; do node --check \"$f\"; done\n          echo \"node --check: PASS\"",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 109: living doc の一覧に無い file の名を置く —— 改名した doc が走査から黙って外れる (2026-11-26)",
    "file": ROOT / ".github" / "scripts" / "checks_canon_config.py",
    "find": '        "Claude2Claude.md",\n',
    "replace": '        "Claude2Claude-renamed.md",\n',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 472: 条番号移行が小項目の空の行き先を親条で置き換える退行",
    "file": ROOT / ".github/scripts/renumber_refs.py",
    "find": "to = cmap[key] if key in cmap else cmap.get(m.group(\"num\"))",
    "replace": "to = cmap.get(key) or cmap.get(m.group(\"num\"))",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470: 読み合わせの小項目別の写像を条全体へ広げる — §5.2(a) に別の約束が混ざる退行",
    "file": ROOT / ".github/scripts/paraphrase_sheet.py",
    "find": "values = mapping[key] if key in mapping else mapping.get(key.split(\"(\")[0], [])",
    "replace": "values = mapping.get(key.split(\"(\")[0], [])",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 498 (j2): 英文の理由の 1 枚の 1.4#17 の文を源の箇条と違う語にする —— 写すだけの約束の 1 枚が黙って言い換わる形"
            " (議題 62・2026-12-03)。1.2〜1.4 は CHANGELIST の付録、1.1 は凍結した箇条の hash で照らす",
    "file": ROOT / "LICENSES" / "REASONS-1.0-TO-1.4.md",
    "find": '<a id="v14-17"></a>**1.4#17** — ',
    "replace": '<a id="v14-17"></a>**1.4#17** — Reworded: ',
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 471m: 索引の付表の名指し（議題 56 から）を、議題 56 の行も見出しも無い 3 冊目へずらす —— 合議の記録の冊を分けた後に"
            "名指しが古いまま残る形 (2026-12-03 に GATE.md・写し 4 つ・OSI-APPROVAL-PLAN で実測)。的は版の名を持たない冊 (確定の後も在る)。"
            "2026-12-04: 1.5 の確定で議題 31〜60 の行が CHANGELIST-3 へ移り、ずらす先の -3 が議題 56 を持つ冊になって SURVIVED —— "
            "ずらす先を議題の行の無い凍結した 1.4 の CHANGELIST へ",
    "file": ROOT / "LICENSES" / "README.md",
    "find": "（1.5・議題 56 から） | [`ACD-1.5-CHANGELIST-2.md`]",
    "replace": "（1.5・議題 56 から） | [`ACD-1.4-CHANGELIST.md`]",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 476f: 全数表の識別子を重複させる —— 行数が合っても同じ本を二度数えた母集団を受け付けない",
    "file": ROOT / "LICENSES" / "ACD-1.0.gap-census.md",
    "find": "| `AAL` | `0f4015683803` |",
    "replace": "| `0BSD` | `0f4015683803` |",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 507: frontmatter の日付の行だけの塊で古い日付の側を採る —— 載せ直しで写しの docs の last-updated が戻り、Check 461b が古い文書に見せる (2026-12-02・統合の依頼の対照)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "    return ours if mo.group(2) >= mt.group(2) else theirs",
    "replace": "    return ours if mo.group(2) <= mt.group(2) else theirs",
    "check": CHECK,
})

_MUTATIONS_TAIL.append({
    "name": "Check 489: §18 の行の法源の欄を空白なしの 1 語 (\\S+) へ戻す —— 法源の欄に読みの文や注を続けた 9 行が台帳から黙って落ちた形"
            " (2026-12-03・本文の指摘)。measure_legal_uncertainty --self-test の回帰の対照が捕まえる",
    "file": ROOT / ".github" / "scripts" / "measure_legal_uncertainty.py",
    "find": 'r"(?: \\| 法源: (.+?))?\\s*$", re.M)',
    "replace": 'r"(?: \\| 法源: (\\S+))?\\s*$", re.M)',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 463 (463b): 申請日の 1 枚に、法的レビューの相反する 2 つ目の行 (「独立した弁護士がレビュー済み」) を足す —— 旧版は辞書の"
            "先勝ちで後の行を消し、1 行が満たせば緑だった (#6019・2026-12-03 に書き直して入れた)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md",
    "find": "| 法的レビュー | **弁護士のレビューは無い**",
    "replace": "| 法的レビュー | 独立した弁護士が当版をレビュー済み |\n| 法的レビュー | **弁護士のレビューは無い**",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 法令の条番号 (EPTL §11-3.1) を ACD の条の範囲として読む形へ戻す —— 3.1 を ACD の §3.1 の引用に数え、11 → 3.1 を展開できない範囲として測定の道具を止める (2026-12-02・#6613 が main で RED)",
    "file": ROOT / ".github" / "scripts" / "measure_section4c.py",
    "find": "        if re.match(r\"\\d+-\\d+\\.\\d+\", value):\n            continue\n",
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 471l: 引用の鍵で強調 (**) を外さない形へ戻す —— objection-map の Fontana 氏・Mulan の勧告の引用が、写しの行は正しいのに"
            "「その行に無い」と出る (2026-12-03 にドシエが報告した誤検出 2 件)。自己対照 (引用の鍵の対照 1・2) と実物の 2 件で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_line_links.py",  # 2026-12-09 に部品を分けた
    "find": "return _norm471l(quote.replace(\"**\", \"\"))[:40]",
    "replace": "return _norm471l(quote)[:40]",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: checks_license_entry --self-test の memo から照合先 (load_sources) の差し替えを外す —— 16 回の consumer が 472n の照合を"
            "やり直す 2026-12-03 以前の形 (手元 48.5 秒・CI で 60 秒越え・run 47126052591)。自己検査の終わりの「照合先を 1 度だけ読む」で止まる",
    "file": ROOT / ".github" / "scripts" / "checks_license_entry.py",
    "find": 'patch.object(vdq, "load_sources", load_once), ',
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489d: 自己検査の経過の閾値を 0 秒にする —— どの行も「上限の半分を越えた」と出る形で、ADVISORY が名指して鳴ることを確かめる"
            " (2026-12-03・上限 60 秒に当たってから直すと列の PR が全部止まる)",
    "file": ROOT / ".github" / "scripts" / "_lib_ci_probe_table.py",
    "find": "SLOW_SECONDS = 30   #",
    "replace": "SLOW_SECONDS = 0   #",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 割り込みで止めた子の停止を 1 回の /proc の読みで決める形へ戻す —— 終了処理中の ESRCH の一瞬の空で待ちを抜け、"
            "次の読みで終了処理中の子を「止まらない」と数える (2026-12-03・run 47134672404 の「3028:?」)。どの OS でも走る settle の対照で止まる",
    "file": ROOT / ".github" / "scripts" / "_lib_mutation_interrupt.py",
    "find": "STABLE_READS = 3  #",
    "replace": "STABLE_READS = 1  #",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 門の文の区切りを、完成した組だけで数える形へ戻す —— 閉じ忘れの開き・孤立した閉じを足しても中身が読めてしまう (PR 5206 の書き直し・2026-12-03)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'if re.findall(rf"<!--\\s*(/?)\\s*{re.escape(tag)}(?=[\\s:>]|$)", text) != ["", "/"]:',
    "replace": "if False:",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 印と結果の marker を数えない形へ戻す —— 正しい結果の後ろに読めない形の結果を足しても、読めた 1 つだけで通る (PR 5206 の書き直し)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'raw_pins, raw_results = (len(re.findall(rf"<!--\\s*{tag}\\b", t)) for tag in ("GATE-PIN", "GATE-RESULT"))',
    "replace": "raw_pins, raw_results = 1, 1",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 固定期間の履歴の日を author の日だけで見る形へ戻す —— author の日が固定の前で committer の日が後の変更を見落とす (議題 59)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "day = max(datetime.datetime.fromisoformat(x).astimezone(datetime.timezone.utc).date() for x in (at, ct)).isoformat()",
    "replace": "day = datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).date().isoformat()",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 固定期間の履歴から門の文と指示文 (GATE.md) を外す —— 門の文を動かして戻す形が確定の道具を素通りする (PR 5206 の書き直し)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": ',\n                     (f"LICENSES/ACD-{v}-GATE.md", _gate_material_sha)):',
    "replace": "):",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 470b・506 の「型が空」の止めで、作業中の版の名の逐条らしい別の形 (改名の取りこぼし) が在っても下書きの型の空を許す形へ"
            " —— 確定から次版の逐条を作るまでの空だけを許す限定が消え、改名の取りこぼしで外向きの冊が黙って面から外れる (2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "_lib_quotation_faces.py",
    "find": "            if working and not stray:\n",
    "replace": "            if working:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: retire_freeze_orphans の「退役の数と同じ名の entry の数が合わなければ止まる」を外す —— 名の無い退役や、"
            "同じ名の別の entry まで消す形 (確定の後に修復の候補や生きた mutation を黙って消す・2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "retire_freeze_orphans.py",
    "find": "        if len(where) != count:\n",
    "replace": "        if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: prepare_effect_reading の「dir の名に not-a-gate」の止めを外す —— 門でない比べ読みの dir が門の読みの dir と"
            "同じ名で作れ、1 回きりの門の資料と混ざる (議題 70・2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "prepare_effect_reading.py",
    "find": '    if "not-a-gate" not in out.name:\n',
    "replace": '    if False:\n',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: list_open_items の議題番号の読みで「19・21.」のまとめ行の 2 つ目以降を数えない形へ —— まとめて記録した議題を"
            "抜けと数え、一覧に偽の抜けが出る (2026-12-04・議題 55 の決定の 1 行)",
    "file": ROOT / ".github" / "scripts" / "list_open_items.py",
    "find": 'for n in (m.group(1), *m.group(2).split("・")[1:])}',
    "replace": 'for n in (m.group(1),)}',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 508: 条が版の本文に在るかの照らしを外す —— 確定の道具が残した前の版の条番号 (「ACD-1.5 §11.2」) が、"
            "適用の面に緑のまま残る (2026-12-04 の 1.5 の確定で 62 か所・議題 69)",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "            if (cl is None and sec not in have[0]) or (cl is not None and f\"{sec}.{cl}\" not in have[1]):\n",
    "replace": "            if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: fetch_osi_watch --weekly-pages の要約から WordPress の modified-date の <time> の読みを外す —— common-reasons の頁は"
            "その形でしか日付を名乗らず、初回の比べが「日付が違う」と偽の変化を言う (2026-12-04 の試しの取得で実測・議題 72)",
    "file": ROOT / ".github" / "scripts" / "fetch_osi_watch.py",
    "find": "        found = re.findall(r\"Last modified on ([A-Za-z]+ \\d+, \\d{4})\", text) or re.findall(\n",
    "replace": "        found = re.findall(r\"Last modified on ([A-Za-z]+ \\d+, \\d{4})\", text) or [] and re.findall(\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: screen_pr_diff の SEC? で、版によって条の頭が違うかを見ずに版を名乗らない § を全部旗にする形へ —— どの版でも同じ条を"
            "指す § まで旗が立ち、採掘が見る旗が増えて本当に版で割れる § が埋もれる (2026-12-04・#7370 / #7371 の型)",
    "file": ROOT / ".github" / "scripts" / "screen_pr_diff.py",
    "find": "            if len(set(seen.values())) > 1:\n",
    "replace": "            if True:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470: 作業版の読みの冊が 0 冊のとき、草案が直前の凍結版と同文かを見ずに通す形へ —— 試作が入って草案が変わっても冊が無いまま、"
            "問いの引用の枝が空で通る (2026-12-04・1.5 の確定で 1.6 の冊が 0 冊・ドシエの指摘・本文の案)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_books.py",
    "find": "    if same:\n",
    "replace": "    if True:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: measure_clause_overlap の許可の声から「is or becomes entitled」の形を外す —— 試作の測定で、is と動詞の間に "
            "or becomes が入ると許可の声が増えた条を 0 と言う (2026-12-04・T185 (a′) で実測)",
    "file": ROOT / ".github" / "scripts" / "measure_clause_overlap.py",
    "find": "(?:is|are)(?: or (?:becomes?|will be|may become))? (?:permitted",
    "replace": "(?:is|are) (?:permitted",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470: 草案が動かした条ごとの UNIQUE-READING の「- §N」の行の照らしを外す —— 冊が在るだけで読みが追いつかない形 "
            "(11-19 の 468ac の型・議題 73 のドシエの条件・ADVISORY の本体を BLOCKING の自己検査で守る)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_books.py",
    "find": "    return changed, [c for c in changed if c not in rows]\n",
    "replace": "    return changed, []\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 444m: canonical-ref の注の照らしで、日付つきの経緯の除外を外し全部を現在の主張と読む —— 経緯の注 (applied here from … to …) "
            "まで古い主張と数え、確定のたびに正しい注を書き換えさせる形 (2026-12-04・ドシエの指摘の枝)",
    "file": ROOT / ".github" / "scripts" / "_lib_canonical_ref_claims.py",
    "find": "and not re.search(r\"\\d{4}-\\d\\d-\\d\\d\", note) and",
    "replace": "and",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 508: 適用の版について書く面で、版の名の無い文の § を適用の版に当てる枝を外す —— 確定の直後の LICENSE の "
            "「(§10.1, §16.4, §16.6)」のような 1.5 に無い条が素通りする (2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "        elif (sentence or bare) and not names and default and not _OTHER_DOC.search(sent) and not _JA_NAMED.search(sent):\n",
    "replace": "        elif False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 予行の consistency の失敗集計の読みを「Check N:」の形だけへ戻す —— 枝の名を括弧で添える RED (「Check 444m "
            "(canonical-ref):」) を番号の読めないエラーと見て、確定の予行を誤って止める (2026-12-04・議題 75 の採掘の条件)",
    "file": ROOT / ".github" / "scripts" / "rehearse_version_freeze.py",
    "find": "    if any(not re.match(r\"Check \\S+?(?: \\([^)]*\\))?:\", error) for error in errors):\n",
    "replace": "    if any(not re.match(r\"Check \\S+?:\", error) for error in errors):\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: screen_pr_diff の SEC~ で、適用を述べる文を弱めない限定を外す —— 「適用している版では §5.3 が効く」のような、適用の版で"
            "読むべき文まで弱い旗になり数えられない (2026-12-04・採掘の案の逆側)",
    "file": ROOT / ".github" / "scripts" / "screen_pr_diff.py",
    "find": "and not re.search(r\"適用|\\bappl(?:y|ies|ied)\\b\", s)",
    "replace": "and True",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: --new-gate の版の名の置換を、ACD- の付く形だけに戻す —— 門の文の「1.5 は草案として置く」が次の版の門に 1.5 のまま"
            "残る (2026-12-04・議題 76: 置換は版の名だけ、ただし裸の版も替える)",
    "file": ROOT / ".github" / "scripts" / "_lib_new_gate.py",
    "find": "    return re.sub(rf\"(?<![\\d.§\\w-]){re.escape(prev)}(?![\\d])\", v, s)\n",
    "replace": "    return s\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: quote_clause_binding で、同じ版の別の条に在る引用を結び違いと分けない形へ —— 「§8.5 は *…*」が §8.1 の語でも"
            "「どこにも無い」か「版違い」と読み、名指しの条を直す型が見えなくなる (2026-12-04・submission.md の §8.5 → §8.1)",
    "file": ROOT / ".github" / "scripts" / "quote_clause_binding.py",
    "find": "            elif any(has(b) for k, b in vc[v].items() if k != sec):\n",
    "replace": "            elif False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: prepare_effect_reading の --changes の冒頭の照らしを外す —— 1.4 からの差の一覧 (CHANGES-ACD-1.6.txt) を 1.0 との読みに"
            "渡しても止まらず、読み手が 1.4 に対する向きを 1.0 に対する向きと取り違える (2026-12-04・議題 80 の丙。議題 78 の --section の mutation の"
            "置き換え)",
    "file": ROOT / ".github" / "scripts" / "prepare_effect_reading.py",
    "find": "        if not re.match(rf\"ACD-{re.escape(v)} -- DIFFERENCES (?:IN EFFECT )?FROM ACD-{re.escape(from_v)}\\b\", head):\n",
    "replace": "        if False:\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 門の文の必須の句の「読み直さない」を 1.5 の言い回し (3 つ目の門は作らない) だけに戻す —— 1.6 の門の正しい言い回し"
            " (1.6 の門は 2 度読まない) を欠けと読み、門の文に別の版の事情の語を引用で入れさせる (2026-12-04・#7480)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "r\"3 つ目の門は作らない|門は 2 度読まない\",",
    "replace": "r\"3 つ目の門は作らない\",",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 条の参照の単位から項の印 (2.5(c)) を外す —— 「Sections 2.5(c) and 2.6」の 2 つ目の 2.6 を参照と数えず、試作の測りが"
            "2.6 を参照する 6.3・7.2(c) を落とす (2026-12-04・T177 (b′) の測り)",
    "file": ROOT / ".github" / "scripts" / "_lib_english_section_refs.py",
    "find": "_REF_UNIT = r\"\\d+(?:\\.\\d+)?(?:\\([a-z]\\))?\"",
    "replace": "_REF_UNIT = r\"\\d+(?:\\.\\d+)?\"",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470 (引用と条の結び): 入口の REVIEWERS の「§10.1 of ACD-1.4: *\"This Dedication imposes no condition …\"*」の条番号を §10.2 に"
            "ずらす —— 審査者が最初に確かめる「この条はこう書いてある」が別の条を指す (2026-12-04・機械層の献策)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "| §10.1 of ACD-1.4: *\"This Dedication impo",
    "replace": "| §10.2 of ACD-1.4: *\"This Dedication impo",
    "check": CHECK,  # 議題 83 (2026-12-05) から BLOCKING (最初に読む冊)
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: 確定の道具が 2 つ目の差の一覧を付録へ写さない形へ —— 1.0 からの差の別 file (議題 80) が確定の日に作業中の一覧のまま残り、"
            "凍結した版の記録から落ちる (2026-12-04・議題 80 の条件)",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_extra_lists.py",
    "find": "    return out + f\"\\n## 付録: 確定時点の {name}（逐語）\\n\\n```\\n{text.rstrip()}\\n```\\n\"\n",
    "replace": "    return out\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: CHANGELIST の付録の塊を読む見出しを別の語にする —— 470b の源から凍結した版の一覧の逐語が落ち、確定のたびに凍結した一覧を"
            "逐語で引く行が近い文として RED になる (2026-12-04・#7506 の予行で errata-2:55)",
    "file": ROOT / ".github" / "scripts" / "_lib_changelist_appendix.py",
    "find": "            if sec.startswith(\"付録: 確定時点の\"):\n",
    "replace": "            if sec.startswith(\"付録: 凍結時点の\"):\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 508 (冊の宣言・ADVISORY): 宣言の版と本文の § の番号のずれを数えない形へ —— 確定の道具が QFC の宣言だけを適用の版へ"
            "置換し、本文の 455 か所が前の版の番号のまま残った型 (2026-12-04・議題 84) を見逃す",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "        if miss[d] > 2 * miss[best] + 5:\n",
    "replace": "        if False:\n",
    "advisory": True,  # ADVISORY の枝 (warning で数える・2026-12-05 の週次 run 47460580378 で印の付け忘れが SURVIVED に見えた)
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 入口の台帳の数の照らしが、実測と違う数を書き直さない形へ —— 台帳の便ごとに入口の 3 冊の数が古いまま残り、"
            "Check 504 (入口の台帳の数) も --apply も黙る (2026-12-05・議題 82 の条件)",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "                              \"new\": str(new) if old != new else m.group(i), \"what\": f\"{name} の台帳の数の {w}\"})\n",
    "replace": "                              \"new\": m.group(i), \"what\": f\"{name} の台帳の数の {w}\"})\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: quote_clause_binding が理由つきの印 (binding-ok) を読まない形へ —— 道具の外れを印で外す逃げ口が効かず、"
            "正しい新しい書き方の行が BLOCKING の RED のまま PR を止める (2026-12-05・議題 83 の条件 2)",
    "file": ROOT / ".github" / "scripts" / "quote_clause_binding.py",
    "find": "    return any(MARK.search(lines[j]) for j in (i - 1, i) if 0 <= j < len(lines))\n",
    "replace": "    return False\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 453: FREEZE-DATA の行の形から確定時点の付録の冊 (-CHANGELIST-APPENDIX.md) を外す —— 確定の道具が pin した付録の冊の行で"
            "凍結の表が読めなくなり、確定の日に凍結の照らし全体が止まる (2026-12-05・議題 91 の条件 1)",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_data.py",
    "find": "(?:\\.(?:txt|spdx\\.xml|machine\\.json)|-CHANGELIST-APPENDIX\\.md))\", line)",
    "replace": "(?:\\.(?:txt|spdx\\.xml|machine\\.json)))\", line)",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 確定の予行が、凍結の冒頭と一覧の pointer が付録の冊を名指すかを見ない形へ —— 道具の文の型が古い CHANGELIST の付録を"
            "名指したまま確定しても予行が通る (2026-12-05・議題 91 の条件 2)",
    "file": ROOT / ".github" / "scripts" / "rehearse_version_freeze.py",
    "find": "        if named.exists() and volume not in \" \".join(named.read_text(encoding=\"utf-8\").split()):\n",
    "replace": "        if False:\n",
    "check": CHECK,
})

_MUTATIONS_TAIL.append({
    "name": "Check 468ab: 草案の §8.2 の一般の一文から「undertaking」を落とす —— 7.6・10.4 の約束 (That covenant / That undertaking) が"
            "履行の命令の例外から外れる。主語の型 (Dedicator covenants …) だけで約束を数えていた間は黙った (2026-12-05・統合の依頼・議題 90 の T209 の 3.1 の型。"
            "2026-12-14: Claude Duet の構造の書き直し T373・T374 が 7.4 の条の列と各条の「subject to Section 8.2」を一般の一文へ寄せたので付け替えた)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    # 議題 95 (2026-12-07・7.4 に 7.6)。2026-12-10: 議題 108 の T308 が 5.3 の後に 5.6 を足すので、前後で残る列の頭へ
    "find": "an order to perform a covenant or undertaking",
    "replace": "an order to perform a covenant or",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ab: 草案の §8.2(c) の留保の肢が名指す 3.1 を 5.3 に替える —— §7.4 が約束と名指す §3.1 (将来の留保をしない) の違反まで §8.2 が"
            "免責する形になる。主語の型で 3.1 を拾えないので、#7947 の前は黙った (2026-12-06・議題 90 の D)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "covenant in Section 3.1, 5.1, or 7.5",  # 議題 116 の T368 (c) (2026-12-14・約束の違反の列へ移った・362 のため 1 行の句)
    "replace": "covenant in Section 5.3, 5.1, or 7.5",
    "check": CHECK,
})

_MUTATIONS_TAIL.append({
    "name": "Check 468ae: 1.0 からの差の一覧から項 1.6-55 の名指しを外す —— 「every item」と言いながら CHANGES の 1 項を名指さない形へ "
            "(2026-12-08・議題 90 の後の採用で 20 項・議題 97 の後で 24 項が漏れていた型)",
    "file": ROOT / "LICENSES" / f"CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-1.0.txt",
    "find": "Dedicator controls it (item 1.6-55).",
    "replace": "Dedicator controls it (item 1.6-5).",
    "check": CHECK,
})

_MUTATIONS_TAIL.append({
    "name": "Check 468ae: 1.0 からの差の一覧から、ITEMS の冊へ移した項 1.5-36 の名指しを外す —— 項の集合を元の冊だけで組むと、移した項の"
            "名指しが消えても緑のまま (2026-12-09・議題 107 の分冊)",
    "file": ROOT / "LICENSES" / f"CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-1.0.txt",
    "find": "(items 1.5-36 and 1.6-8)",
    "replace": "(item 1.6-8)",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 468ae: (逆向き) 1.0 からの差の一覧に CHANGES に無い番号 1.6-999 の名指しを足す —— 項を消したか振り直したのに"
            "古い番号が残る形 (2026-12-08)",
    "file": ROOT / "LICENSES" / f"CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-1.0.txt",
    "find": "Dedicator controls it (item 1.6-55).",
    "replace": "Dedicator controls it (item 1.6-55, 1.6-999).",
    "check": CHECK,
})

_MUTATIONS_TAIL.append({
    "name": "Check 468: 変更の一覧の案内の行が無い冊を名指す —— merge_from_lists は案内の行を残すだけなので、冊の名を打ち間違えると冒頭の 1.5 からの"
            "変更が黙って草案の冒頭から落ちる (2026-12-09・議題 107 の道具の後・機械層)",
    "file": CURRENT_CHANGES,
    "find": f"  (The changes from ACD-{PREVIOUS_VER} are in LICENSES/CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-{PREVIOUS_VER}.txt.)\n",
    "replace": f"  (The changes from ACD-0.9 are in LICENSES/CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-0.9.txt.)\n",
    "check": CHECK,
})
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
    "name": "Check 468ag: 逐条の冊から 7.4 の行の T204 の名指しを外す —— 主表で草案へ入れた試作が逐条の冊に出ない形 (2026-12-10・#8391 が"
            "消した鳴り残りの 1 件を戻す。逐条の冊が議題 97 で止まっていた型)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-CLAUSE-REFERENCE-DRAFT.md",
    "find": "7.4 の句は T204 を含む —— 定義語の揺れの試作 T204 の 7.4 の分",  # 同じ文に 2 度出る (片方だけ外すと鳴らない)
    "replace": "7.4 の句は定義語の揺れを含む —— 定義語の揺れの試作の 7.4 の分",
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
    "name": "Check 468al: UNIQUE-READING の 7.4 の行から T204 を外す —— 主表で草案へ入れた試作が UNIQUE-READING に出ない形 (2026-12-13・ドシエの #8807 が閉じた 1 件を戻す。議題 94〜102 の採用で 25 件が落ちていた型)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-UNIQUE-READING.md",
    "find": '- §7.4（T170・T204） | 別の読み: *so far as* と *to the fullest extent* が違う限りを言う（7.4 だけが違う語で同じ限りを言うと、違う限りと読ませる —— 語形の揺れの試作 T204',
    "replace": '- §7.4（T170） | 別の読み: *so far as* と *to the fullest extent* が違う限りを言う（7.4 だけが違う語で同じ限りを言うと、違う限りと読ませる —— 語形の揺れの試作',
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
MUTATIONS = MUTATIONS_ARCHIVE7 + MUTATIONS_ARCHIVE6 + MUTATIONS_ARCHIVE5 + MUTATIONS_ARCHIVE4 + MUTATIONS_ARCHIVE3 + MUTATIONS_ARCHIVE + MUTATIONS_ARCHIVE2 + _MUTATIONS_TAIL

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

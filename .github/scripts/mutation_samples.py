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


_MUTATIONS_TAIL.append({
    "name": "Check 503: B6 の \"Other side:\" の句を残して中身を「—」にする —— 句が在るまま無効にする退行 (安全網の規律 (4)・d7 の条件)",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": "no rename Other side: all 58 licence names",
    "replace": "no rename Other side: — | all 58 licence names",
})
_MUTATIONS_TAIL.append({
    "name": "Check 470c: 採用者の入口に、1.3 にだけ在る §1.3 の文を版を名乗らずに現在形で引く —— 提出対象を 1.4 へ切り替えた後の against #110 の型 (cd・5e)",
    "file": ROOT / "LICENSES" / "ADOPTING.md",
    "find": "## What nobody can tell you yet\n",
    "replace": "## What nobody can tell you yet\n\nThe Work is the material to which *\"the Dedicator has applied this Dedication, in whole\"*.\n",
})
_MUTATIONS_TAIL.append({
    "name": "Check 479e: archive7 の mutation の file を作業中の版の名の literal にする —— 確定の日に Check は次版を読むのに mutation は"
            "前の版を打ち続け、find が残るので 362 は黙る (11-24 の全数の当て直しの 7 件と同じ型)",
    "file": ROOT / ".github" / "scripts" / "mutation_samples_archive7.py",
    "find": '    "file": CURRENT_DRAFT,\n    "find": "terminates or narrows, under this Dedication, for any reason",',
    "replace": (f'    "file": ROOT / "LICENSES" / "ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",\n'
                '    "find": "terminates or narrows, under this Dedication, for any reason",'),
})
_MUTATIONS_TAIL.append({
    "name": "Check 436: Claude2Claude の「（承認は要らない）」を「（承認待ち）」へ —— 禁句の列に「承認待ち」が無く、11-12 の監査まで素通りした",
    "file": ROOT / "Claude2Claude.md",
    "find": "に当たる反証を先に記録する（承認は要らない）",
    "replace": "に当たる反証を先に記録する（承認待ち）",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 436b: AI2AI の「横井雄太の依頼により」を「横井雄太の指示により」へ —— 呼び名の列に本人の名が無く、規範層に残っていた",
    "file": ROOT / "AI2AI.md",
    "find": "横井雄太の依頼により実行",
    "replace": "横井雄太の指示により実行",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 472q: 入口の frontmatter の clause-numbers を 1.0 にする —— 番号が在って中身が別の条を 472 は見ないので、条番号の版の名乗りが"
            "提出対象と違うまま通ると、審査者を別の条へ送る (2026-11-24・議題 25)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": f"clause-numbers: {SUBMISSION_TARGET}",
    "replace": "clause-numbers: ACD-1.0",
    "check": CHECK,
})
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
    "name": "Check 505: 2025-10 の Chestek 氏を「委員長」と書く —— 元委員長の発言が、決める側の長の発言として重く読まれる (2026-11-25・議題 33)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings-6.md",
    "find": "Pamela Chestek 氏 2025-10-16（委員・元委員長・PUWL",
    "replace": "Pamela Chestek 氏 2025-10-16（委員長・PUWL",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470c: 法律家への問いが 1.3 の文を 2 行にまたいで引く段落から、版の名乗り \"(in ACD-1.3)\" を消す —— 1 行ずつ探す旧版はこの引用を見ていなかった (2026-11-27)",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md",
    "find": "claims (in ACD-1.3) infringed by Computational Use",
    "replace": "claims infringed by Computational Use",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470b: 入口が 1.4 §1.7 として引く 2 行にまたがる逐語を、確定前の草案の語へ戻す —— 1 行ずつ探す旧版は行またぎを見ず、#4273 の欠陥を緑で通した (2026-11-27)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "or other\ndata that results from that processing\"*",
    "replace": "or other\ndata, in each case resulting from that processing\"*",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 505: 英語の入口の記録で、委員長の任期の後の日付に \"as chair\" を付ける —— 英語の形は日本語の形より先に審査者が読む (2026-11-26)",
    "file": ROOT / "LICENSES" / "REVIEWERS-RECORD.md",
    "find": "Pamela Chestek as chair, 2024-12-18:",
    "replace": "Pamela Chestek as chair, 2025-12-18:",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470b: 外向きの文書の型を何にも当たらない名へ変える —— FAQ の改名で古い型が空になり、FAQ が対象から黙って外れた (2026-11-26)",
    "file": ROOT / ".github" / "scripts" / "checks_license_quotation.py",
    "find": '"ACD-1.*.clause-reference*.md", "FAQ*.md",',
    "replace": '"ACD-1.*.clause-reference*.md", "ACD-1.0.faq*.md",',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 505: 委員会ができる前 (2002) の Nelson 氏を「委員長」と書く —— 2002 年の承認の窓口の発言が、委員長の報告として重く読まれる (2026-11-27)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings.md",
    "find": "Russell Nelson 氏（承認の窓口）2002-08-02",
    "replace": "Russell Nelson 氏（委員長）2002-08-02",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 506: 法律家への問いの判例 (Mission Product Holdings v. Tempnology) の段落から、rounds/ の写しの path を消す —— 記憶で書いた判例と区別がつかなくなる (2026-11-29・議題 39)",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL-LAW.md",  # 問い 8 の米国の段は 2026-11-30 に法の側の分冊へ移った (72・PR 72/qfc-law-split)
    "find": "rounds/2026-11-16-us-bankruptcy-tempnology-and-365n-snapshot.txt",
    "replace": "the bankruptcy snapshot",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 506: FAQ の根拠の無い段落に日本語の判例の形 (知財高裁 令和5年) を足す —— 外からの PR が出典の無い判例を足した型 (#4325・7f) を、日本語の引き方でも止める (2026-11-29・議題 39)",
    "file": ROOT / "LICENSES" / "FAQ.md",
    "find": "職務著作や譲渡で雇用主が持つ権利は、あなた自身の適用だけでは与えられない",
    "replace": "職務著作や譲渡で雇用主が持つ権利は（知財高裁 令和5年の判決のとおり）、あなた自身の適用だけでは与えられない",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 507: reland の表の衝突の行ごとの 3-way を外す —— main と PR が同じ塊の別々の行を変えると、PR 側の古い行まで足して行が 2 つずつになる (2026-11-29・#4367 の載せ直しで B1〜B3 が二重になった)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "if bl and len(o) == len(bl) == len(t):",
    "replace": "if False and bl and len(o) == len(bl) == len(t):",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 506: QFC の Vorschaubilder I（I ZR 69/08）の段から写しの在りか（rounds/ の path）を消す —— BGH の前置きの無い"
            "事件番号も判例として拾うので RED になるはず。それまでの 506 は ZR の番号を「BGH」の後ろでしか拾わず、仏の破毀院の番号"
            "（n° 05-19.294）・EU の C-30/14 も拾わなかった (2026-11-29・72 の依頼・閉じた PR 4433)。2026-11-30 に判決を読んで写しを置いたので、消す句を「未読」の明示から写しの在りかへ替えた（7f）",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md",
    "find": "(I ZR 69/08, *Vorschaubilder I*; read on 2026-11-30 from a publisher's PDF of the full judgment, passages in `rounds/2026-11-30-de-bgh-i-zr-69-08-vorschaubilder-einwilligung-snapshot.txt`: the consent gives the person consented to no right of any kind, needs no declaration of intent aimed at that effect, and in that case was read as addressed to an indefinite circle of persons)",
    "replace": "(I ZR 69/08, *Vorschaubilder I*)",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 474 (474c): 分冊 SUBMISSION-MATERIALS-OBJECTIONS.md の §2 の見出しを変える —— 474c が読む §2 は元の冊の見出しだけ"
            "（表の無い段落）になり、表の #N が 0 件。0 件を RED にする枝 (2026-11-29・7f の問い) が無ければ緑のまま通っていた形",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-OBJECTIONS.md",
    "find": "## 2. 先に自分から名指すと良い反論（審査者が見つける前に）",
    "replace": "## 2. 先に名指すと良い反論（審査者が見つける前に）",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470d: 外向きの面の一覧 _OUTWARD470B から QUESTION-INDEX.md を外す —— 冒頭で clause-numbers を宣言する文書が引用の照合の外に"
            "出るので RED になるはず (2026-11-30・PR 4575 の前は実際にこの形で、別の AI の PR 27 本が直しに来るまで見えなかった)",
    "file": ROOT / ".github" / "scripts" / "checks_license_quotation.py",
    "find": '"READY-TO-SUBMIT.md", "QUESTION-INDEX.md",',
    "replace": '"READY-TO-SUBMIT.md",',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470b: errata の E67 の引用の前の「1.4 draft as adopted on 2026-11-08」の日付を外す —— 引用はその日の 1.4 草案にだけ在り、"
            "どの凍結した版にも逐語で無いので RED になるはず。日付つきの草案の名乗りの例外 (議題 43・#4618) が、日付の無い「1.4 draft」まで通すほど"
            "広くないことを見る (2026-11-30)",
    "file": ROOT / "LICENSES" / "ACD-1.0.errata-2.md",
    "find": '**1.4 draft as adopted on 2026-11-08: *"Section 5 does not reach',
    "replace": '**1.4 draft: *"Section 5 does not reach',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470c: errata の E23 の行から「1.2 草案で閉じた」の版の名を外す —— 引用 *\"A transferee takes subject to them, Section 6 included.\"* は"
            " 1.2・1.3 にだけ在り、行が名乗る版は 1.0 / 1.1 だけになるので RED になるはず。errata の表の行が名乗る版の例外 (議題 43・#4618) が、"
            "行が名乗らない版まで通すほど広くないことを見る (2026-11-30)",
    "file": ROOT / "LICENSES" / "ACD-1.0.errata.md",
    "find": "（移転されるのは既に負担の付いた権利である） **1.2 草案で閉じた",
    "replace": "（移転されるのは既に負担の付いた権利である） **草案で閉じた",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 456b: sync_size_table.py の --help の guard を消す —— --help を渡すと予算表を書き換える本処理が走る (2026-11-30・議題 46・#4743 の 25 本の 1 つ)",
    "file": ROOT / ".github" / "scripts" / "sync_size_table.py",
    "find": "    import sys as _sys_help\n    if any(_a in (\"-h\", \"--help\") for _a in _sys_help.argv[1:]):\n        print(__doc__ or 'sync_size_table.py (docstring なし)')\n        _sys_help.exit(0)\n",
    "replace": "",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 464b: 適用中の版の逐条から errata E53 の引用を崩す (E53 → E-53) —— 題の範囲が適用中の版を含む errata を逐条が引かない形"
            " (2026-11-30 に 1.4 の逐条から 9 件が落ちていた・72 の観測)。file は適用中の ID から導く (確定の日に古い逐条を打ち続けない・479e)。"
            "2026-12-04 に 1.5 を適用し、1.5 の逐条が 1 度だけ引く E53 へ付け替えた (1.4 の逐条の「欠陥（errata E96」の形は 1.5 の逐条に無い)",
    "file": ROOT / "LICENSES" / f"{APPLIED_ID}.clause-reference.md",
    "find": "3 つだけが届かない（E53）",
    "replace": "3 つだけが届かない（E-53）",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 504b: 門の固定の後の履歴の照らし (history_problems) を空にする —— 日付の逆転・消した結果・git の失敗・浅い履歴を見逃す形 (2026-12-01・"
            "別の AI の #5064 を d7 が採った)。504b の自己検査 (一時の完全な git の 6 例) が名指しで捕まえる",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "def history_problems(v: str, since: str, result: re.Match) -> list[str]:\n",
    "replace": "def history_problems(v: str, since: str, result: re.Match) -> list[str]:\n    return []\n",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 489: paraphrase_sheet の範囲の展開を両端だけに戻す —— 「Sections 4.1 to 4.6」が 4.1 と 4.6 だけになり、言い換えの表から中間の条が"
            "黙って落ちる (2026-11-30 まで 88 件・36 冊・中間の条 228・#4993 / #5005)。--self-test (doctest) が Check 489 の道具の一覧で毎回回る (#5001 の案)",
    "file": ROOT / ".github" / "scripts" / "paraphrase_sheet.py",
    "find": 'candidates = [k for k in known if a <= numeric(k) <= b]',
    "replace": 'candidates = [k for k in known if numeric(k) in (a, b)]',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 470: comparison の段落の「Section 4.3 excludes」を「Section 4.9 excludes」にする —— §4.3 の語 (\"the identity, character, or purpose of the user\")"
            " を引く段落が、綴りの Section でしか条を挙げていない形。2026-12-01 まで 470 は § の形しか候補に数えず、この段落は候補 0 で黙って通っていた (7f の観測)",
    "file": ROOT / "LICENSES" / "ACD-1.0.comparison.md",
    "find": "Section 4.3 excludes",
    "replace": "Section 4.9 excludes",
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 471l: 行への link の行番号を、引用の無い行へずらす (submission-osd の Smith の OSD 2 の引用・L17-L19 → L1-L2) —— 書いた日の"
            "打ち間違いの形 (2026-12-01・統合の判断で ADVISORY・ChatGPT の link の PR が 1 日 60 本ほど足していた)",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission-osd.md",
    "find": "anti-ip-smith-source-code-osd-2-observed.txt#L17-L19)",
    "replace": "anti-ip-smith-source-code-osd-2-observed.txt#L1-L2)",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 495: バイト数の表に advisory を 1 バイトにした行 (LICENSE) を差し込む —— advisory を越えた file を ADVISORY で知らせる層 (495a の上限の手前)。"
            "2026-11-30 に ADVISORY を出す Check を数えると、495 の ADVISORY の層には名指す mutation が無かった (probe が warning で帰属できるようになった後の穴)",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "<!-- BYTE-BUDGET-DATA\n",
    "replace": "<!-- BYTE-BUDGET-DATA\nLICENSE | 1 | 9999999\n",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 60: ESLint の baseline の marker の名を崩す —— marker が読めなくなると CI の比較の層 (architecture-validation の ESLint の step) が"
            " 止まる前に ADVISORY で知らせる層。2026-11-30 に probe が ADVISORY を帰属できるようになるまで、479 の免除に残っていた",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "<!-- ESLINT-BASELINE-DATA ",
    "replace": "<!-- ESLINT-BASELINE-DATX ",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 52: main.js の行数の予算を実測より小さくする (1500 → 1000) —— 予算を超えた file を ADVISORY で知らせる層 (2026-11-30・probe の ADVISORY の帰属)",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "main.js | 1500 | strong-advisory",
    "replace": "main.js | 1000 | strong-advisory",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 34: AI2AI.md の Last-Updated の前に違う日付の行を置く —— 文書の名乗る日付と sitemap の lastmod が食い違う (honest dating・WARNING)。"
            "find は日付を含まない (AI2AI.md の日付が変わっても anchor が残る)",
    "file": ROOT / "AI2AI.md",
    "find": "Last-Updated     :",
    "replace": "Last-Updated     : 1999-01-01\nOld-Updated      :",
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 36: sitemap.xml の先頭の lastmod の前に未来の日付を置く —— 未来の lastmod (WARNING)。BLOCKING の層 (311 ほか) も鳴るが、36 自身の warning が出ることを数える",
    "file": ROOT / "sitemap.xml",
    "find": "<lastmod>",
    "replace": "<lastmod>2099-01-01</lastmod><!-- probe --><lastmod>",
    "first_occurrence": True,
    "advisory": True,
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 64: 対象の map を無い file へ向ける —— 対象が無いときの枝。議題 45 (2026-11-30) まで warning で skip して緑だった"
            " (§7 の安全網の規律 (3))。fail-soft の RED (以降の Check は走る) を名指しで測る —— 型 1「file が無い」の代表",
    "file": ROOT / ".github" / "scripts" / "checks_aio_config.py",
    "find": '    _map64 = (check_map_paths(ROOT) or [ROOT / "docs" / "architecture" / "check-repository-consistency-map.md"])[0]',
    "replace": '    _map64 = ROOT / "docs" / "architecture" / "absent-consistency-map.md"',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 455: 予算の対象の file を読む所で OSError を投げる —— 走査の例外の枝。議題 45 まで warning で skip して緑だった。"
            "型 2「走査の例外」の代表",
    "file": ROOT / ".github" / "scripts" / "checks_size_budget.py",
    "find": "                _n455 = len(_p455.read_text(",
    "replace": '                raise OSError("mutation"); _n455 = len(_p455.read_text(',
    "check": CHECK,
})
_MUTATIONS_TAIL.append({
    "name": "Check 362: mutation の登録の import を落とす (archive7 の頭で ImportError) —— import の失敗の枝。議題 45 まで 362・379・380・397・409 は"
            " warning で skip して緑だった (手で測ると 5 本とも名指しの RED・traceback なし・以降の Check は走る)。型 3「import の失敗」の代表",
    "file": ROOT / ".github" / "scripts" / "mutation_samples_archive7.py",
    "find": "\nMUTATIONS_ARCHIVE7 = [",
    "replace": '\nraise ImportError("mutation")\nMUTATIONS_ARCHIVE7 = [',
    "check": CHECK,
})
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
    "file": ROOT / ".github" / "scripts" / "checks_license_references.py",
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
    "find": "        elif sentence and not names and default and not _OTHER_DOC.search(sent) and not _JA_NAMED.search(sent):\n",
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

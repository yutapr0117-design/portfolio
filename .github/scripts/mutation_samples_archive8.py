"""mutation_samples_archive8.py — rotate 先 (自動生成)。

rotate_mutation_samples.py が受け皿の余裕を実測して選び、埋まったら次を起こす。
**新しい mutation は mutation_samples.py の tail へ足すこと** (ここは退避先)。
"""
from mutation_samples_common import ROOT, CHECK, CURRENT_DRAFT, CURRENT_DRAFT_VER, CURRENT_CHANGES, CURRENT_CHANGES_LIST, PREVIOUS_VER, FROZEN_PREVIOUS, UNIQUE_READING, APPLIED_ID, APPLIED_DATE, SUBMISSION_TARGET, NEXT_CHECK, NO_OTHER_SIDE  # noqa: F401 (entry 内で参照)

MUTATIONS_ARCHIVE8 = [

    {
    "name": "Check 477: 2026-08-26 に license-discuss へ送った控えの中の 1.0 の本文の 1 語を変える (ambiguous → unclear) —— 送った本文と凍結した正本が"
            "食い違う。2026-11-30 に名指す mutation の無い 28 件を当てて回ったとき、477 は試しで caught だった (登録だけが無かった)",
    "file": ROOT / "LICENSES" / "rounds" / "2026-08-26-license-discuss-sent.txt",
    "find": "       proved ambiguous in practice, and because a permission that an automated",
    "replace": "       proved unclear in practice, and because a permission that an automated",
    "check": CHECK,
},
    {
    "name": "Check 16: screenshot の test から baseline-skip guard の if を消す —— baseline の無い run で常に落ちる。旧版は関数の定義 "
            "(function baselineExists) で満たされ SURVIVED だった (2026-11-30・名指す mutation の無い 29 件の 1 つ)",
    "file": ROOT / "e2e" / "portfolio.spec.js",
    "find": "  if (!baselineExists('homepage-baseline') && !isSnapshotUpdateMode()) {\n"
            "    test.skip(true, 'No screenshot baseline found. Run update-playwright-snapshots workflow to generate.');\n  }\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 41: aio-monitoring.yml の git add から .well-known/aio-manifest.json を外す —— 監視ログと digest が別の commit になる。"
            "旧版は注釈の「aio-manifest.json の」で満たされ、この mutation が SURVIVED だった (2026-11-30・名指す mutation の無い 32 件の 1 つ)",
    "file": ROOT / ".github" / "workflows" / "aio-monitoring.yml",
    "find": "              .well-known/aio-manifest.json \\\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 48: update-playwright-snapshots.yml の pull-requests を read へ —— PR を作る step が権限を欠く (2026-11-30・名指す mutation の無い 32 件の 1 つ)",
    "file": ROOT / ".github" / "workflows" / "update-playwright-snapshots.yml",
    "find": "  contents: write\n  pull-requests: write",
    "replace": "  contents: write\n  pull-requests: read",
    "check": CHECK,
},
    {
    "name": "Check 55: architecture-validation.yml の node --check の step を、globstar も npm run lint:js も無い生の LINT_TARGET の展開へ戻す —— js/ の直下の file が"
            " lint から黙って外れる (Stage 5-j)。旧版は注釈の「`npm run lint:js` as the …」で満たされ SURVIVED だった (2026-11-30)",
    "file": ROOT / ".github" / "workflows" / "architecture-validation.yml",
    "find": "          shopt -s globstar\n          npm run lint:js\n          echo \"node --check: PASS (via npm run lint:js — package.json authoritative)\"",
    "replace": "          LINT_TARGET=\"js/**/*.js main.js\"\n          for f in $LINT_TARGET; do node --check \"$f\"; done\n          echo \"node --check: PASS\"",
    "check": CHECK,
},
    {
    "name": "Check 109: living doc の一覧に無い file の名を置く —— 改名した doc が走査から黙って外れる (2026-11-26)",
    "file": ROOT / ".github" / "scripts" / "checks_canon_config.py",
    "find": '        "Claude2Claude.md",\n',
    "replace": '        "Claude2Claude-renamed.md",\n',
    "check": CHECK,
},
    {
    "name": "Check 472: 条番号移行が小項目の空の行き先を親条で置き換える退行",
    "file": ROOT / ".github/scripts/renumber_refs.py",
    "find": "to = cmap[key] if key in cmap else cmap.get(m.group(\"num\"))",
    "replace": "to = cmap.get(key) or cmap.get(m.group(\"num\"))",
    "check": CHECK,
},
    {
    "name": "Check 470: 読み合わせの小項目別の写像を条全体へ広げる — §5.2(a) に別の約束が混ざる退行",
    "file": ROOT / ".github/scripts/paraphrase_sheet.py",
    "find": "values = mapping[key] if key in mapping else mapping.get(key.split(\"(\")[0], [])",
    "replace": "values = mapping.get(key.split(\"(\")[0], [])",
    "check": CHECK,
},
    {
    "name": "Check 498 (j2): 英文の理由の 1 枚の 1.4#17 の文を源の箇条と違う語にする —— 写すだけの約束の 1 枚が黙って言い換わる形"
            " (議題 62・2026-12-03)。1.2〜1.4 は CHANGELIST の付録、1.1 は凍結した箇条の hash で照らす",
    "file": ROOT / "LICENSES" / "REASONS-1.0-TO-1.4.md",
    "find": '<a id="v14-17"></a>**1.4#17** — ',
    "replace": '<a id="v14-17"></a>**1.4#17** — Reworded: ',
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 471m: 索引の付表の名指し（議題 56 から）を、議題 56 の行も見出しも無い 3 冊目へずらす —— 合議の記録の冊を分けた後に"
            "名指しが古いまま残る形 (2026-12-03 に GATE.md・写し 4 つ・OSI-APPROVAL-PLAN で実測)。的は版の名を持たない冊 (確定の後も在る)。"
            "2026-12-04: 1.5 の確定で議題 31〜60 の行が CHANGELIST-3 へ移り、ずらす先の -3 が議題 56 を持つ冊になって SURVIVED —— "
            "ずらす先を議題の行の無い凍結した 1.4 の CHANGELIST へ",
    "file": ROOT / "LICENSES" / "README.md",
    "find": "（1.5・議題 56 から） | [`ACD-1.5-CHANGELIST-2.md`]",
    "replace": "（1.5・議題 56 から） | [`ACD-1.4-CHANGELIST.md`]",
    "advisory": True,
    "check": CHECK,
},
]

"""mutation_samples_archive8.py — rotate 先 (自動生成)。

rotate_mutation_samples.py が受け皿の余裕を実測して選び、埋まったら次を起こす。
**新しい mutation は mutation_samples.py の tail へ足すこと** (ここは退避先)。
"""
from mutation_samples_common import ROOT, CHECK, CURRENT_DRAFT, CURRENT_DRAFT_VER, CURRENT_CHANGES, CURRENT_CHANGES_LIST, PREVIOUS_VER, FROZEN_PREVIOUS, UNIQUE_READING, APPLIED_ID, APPLIED_DATE, SUBMISSION_TARGET, NEXT_CHECK, NO_OTHER_SIDE, TRIALS_DRAFT  # noqa: F401 (entry 内で参照)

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

    {
    "name": "Check 476f: 全数表の識別子を重複させる —— 行数が合っても同じ本を二度数えた母集団を受け付けない",
    "file": ROOT / "LICENSES" / "ACD-1.0.gap-census.md",
    "find": "| `AAL` | `0f4015683803` |",
    "replace": "| `0BSD` | `0f4015683803` |",
    "check": CHECK,
},
    {
    "name": "Check 507: frontmatter の日付の行だけの塊で古い日付の側を採る —— 載せ直しで写しの docs の last-updated が戻り、Check 461b が古い文書に見せる (2026-12-02・統合の依頼の対照)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "    return ours if mo.group(2) >= mt.group(2) else theirs",
    "replace": "    return ours if mo.group(2) <= mt.group(2) else theirs",
    "check": CHECK,
},
    {
    "name": "Check 489: §18 の行の法源の欄を空白なしの 1 語 (\\S+) へ戻す —— 法源の欄に読みの文や注を続けた 9 行が台帳から黙って落ちた形"
            " (2026-12-03・本文の指摘)。measure_legal_uncertainty --self-test の回帰の対照が捕まえる",
    "file": ROOT / ".github" / "scripts" / "measure_legal_uncertainty.py",
    "find": 'r"(?: \\| 法源: (.+?))?\\s*$", re.M)',
    "replace": 'r"(?: \\| 法源: (\\S+))?\\s*$", re.M)',
    "check": CHECK,
},
    {
    "name": "Check 463 (463b): 申請日の 1 枚に、法的レビューの相反する 2 つ目の行 (「独立した弁護士がレビュー済み」) を足す —— 旧版は辞書の"
            "先勝ちで後の行を消し、1 行が満たせば緑だった (#6019・2026-12-03 に書き直して入れた)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md",
    "find": "| 法的レビュー | **弁護士のレビューは無い**",
    "replace": "| 法的レビュー | 独立した弁護士が当版をレビュー済み |\n| 法的レビュー | **弁護士のレビューは無い**",
    "check": CHECK,
},
    {
    "name": "Check 489: 法令の条番号 (EPTL §11-3.1) を ACD の条の範囲として読む形へ戻す —— 3.1 を ACD の §3.1 の引用に数え、11 → 3.1 を展開できない範囲として測定の道具を止める (2026-12-02・#6613 が main で RED)",
    "file": ROOT / ".github" / "scripts" / "measure_section4c.py",
    "find": "        if re.match(r\"\\d+-\\d+\\.\\d+\", value):\n            continue\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 471l: 引用の鍵で強調 (**) を外さない形へ戻す —— objection-map の Fontana 氏・Mulan の勧告の引用が、写しの行は正しいのに"
            "「その行に無い」と出る (2026-12-03 にドシエが報告した誤検出 2 件)。自己対照 (引用の鍵の対照 1・2) と実物の 2 件で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_line_links.py",  # 2026-12-09 に部品を分けた
    "find": "return _norm471l(quote.replace(\"**\", \"\"))[:40]",
    "replace": "return _norm471l(quote)[:40]",
    "advisory": True,
    "check": CHECK,
},

    {
    "name": "Check 489: checks_license_entry --self-test の memo から照合先 (load_sources) の差し替えを外す —— 16 回の consumer が 472n の照合を"
            "やり直す 2026-12-03 以前の形 (手元 48.5 秒・CI で 60 秒越え・run 47126052591)。自己検査の終わりの「照合先を 1 度だけ読む」で止まる",
    "file": ROOT / ".github" / "scripts" / "checks_license_entry.py",
    "find": 'patch.object(vdq, "load_sources", load_once), ',
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 489d: 自己検査の経過の閾値を 0 秒にする —— どの行も「上限の半分を越えた」と出る形で、ADVISORY が名指して鳴ることを確かめる"
            " (2026-12-03・上限 60 秒に当たってから直すと列の PR が全部止まる)",
    "file": ROOT / ".github" / "scripts" / "_lib_ci_probe_table.py",
    "find": "SLOW_SECONDS = 30   #",
    "replace": "SLOW_SECONDS = 0   #",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 489: 割り込みで止めた子の停止を 1 回の /proc の読みで決める形へ戻す —— 終了処理中の ESRCH の一瞬の空で待ちを抜け、"
            "次の読みで終了処理中の子を「止まらない」と数える (2026-12-03・run 47134672404 の「3028:?」)。どの OS でも走る settle の対照で止まる",
    "file": ROOT / ".github" / "scripts" / "_lib_mutation_interrupt.py",
    "find": "STABLE_READS = 3  #",
    "replace": "STABLE_READS = 1  #",
    "check": CHECK,
},
    {
    "name": "Check 504b: 門の文の区切りを、完成した組だけで数える形へ戻す —— 閉じ忘れの開き・孤立した閉じを足しても中身が読めてしまう (PR 5206 の書き直し・2026-12-03)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'if re.findall(rf"<!--\\s*(/?)\\s*{re.escape(tag)}(?=[\\s:>]|$)", text) != ["", "/"]:',
    "replace": "if False:",
    "check": CHECK,
},
    {
    "name": "Check 504b: 印と結果の marker を数えない形へ戻す —— 正しい結果の後ろに読めない形の結果を足しても、読めた 1 つだけで通る (PR 5206 の書き直し)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": 'raw_pins, raw_results = (len(re.findall(rf"<!--\\s*{tag}\\b", t)) for tag in ("GATE-PIN", "GATE-RESULT"))',
    "replace": "raw_pins, raw_results = 1, 1",
    "check": CHECK,
},
    {
    "name": "Check 504b: 固定期間の履歴の日を author の日だけで見る形へ戻す —— author の日が固定の前で committer の日が後の変更を見落とす (議題 59)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "day = max(datetime.datetime.fromisoformat(x).astimezone(datetime.timezone.utc).date() for x in (at, ct)).isoformat()",
    "replace": "day = datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).date().isoformat()",
    "check": CHECK,
},
    {
    "name": "Check 504b: 固定期間の履歴から門の文と指示文 (GATE.md) を外す —— 門の文を動かして戻す形が確定の道具を素通りする (PR 5206 の書き直し)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": ',\n                     (f"LICENSES/ACD-{v}-GATE.md", _gate_material_sha)):',
    "replace": "):",
    "check": CHECK,
},
    {
    "name": "Check 489: 470b・506 の「型が空」の止めで、作業中の版の名の逐条らしい別の形 (改名の取りこぼし) が在っても下書きの型の空を許す形へ"
            " —— 確定から次版の逐条を作るまでの空だけを許す限定が消え、改名の取りこぼしで外向きの冊が黙って面から外れる (2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "_lib_quotation_faces.py",
    "find": "            if working and not stray:\n",
    "replace": "            if working:\n",
    "check": CHECK,
},
    {
    "name": "Check 489: retire_freeze_orphans の「退役の数と同じ名の entry の数が合わなければ止まる」を外す —— 名の無い退役や、"
            "同じ名の別の entry まで消す形 (確定の後に修復の候補や生きた mutation を黙って消す・2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "retire_freeze_orphans.py",
    "find": "        if len(where) != count:\n",
    "replace": "        if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 489: prepare_effect_reading の「dir の名に not-a-gate」の止めを外す —— 門でない比べ読みの dir が門の読みの dir と"
            "同じ名で作れ、1 回きりの門の資料と混ざる (議題 70・2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "prepare_effect_reading.py",
    "find": '    if "not-a-gate" not in out.name:\n',
    "replace": '    if False:\n',
    "check": CHECK,
},
    {
    "name": "Check 489: list_open_items の議題番号の読みで「19・21.」のまとめ行の 2 つ目以降を数えない形へ —— まとめて記録した議題を"
            "抜けと数え、一覧に偽の抜けが出る (2026-12-04・議題 55 の決定の 1 行)",
    "file": ROOT / ".github" / "scripts" / "list_open_items.py",
    "find": 'for n in (m.group(1), *m.group(2).split("・")[1:])}',
    "replace": 'for n in (m.group(1),)}',
    "check": CHECK,
},
    {
    "name": "Check 508: 条が版の本文に在るかの照らしを外す —— 確定の道具が残した前の版の条番号 (「ACD-1.5 §11.2」) が、"
            "適用の面に緑のまま残る (2026-12-04 の 1.5 の確定で 62 か所・議題 69)",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "            if (cl is None and sec not in have[0]) or (cl is not None and f\"{sec}.{cl}\" not in have[1]):\n",
    "replace": "            if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 489: fetch_osi_watch --weekly-pages の要約から WordPress の modified-date の <time> の読みを外す —— common-reasons の頁は"
            "その形でしか日付を名乗らず、初回の比べが「日付が違う」と偽の変化を言う (2026-12-04 の試しの取得で実測・議題 72)",
    "file": ROOT / ".github" / "scripts" / "fetch_osi_watch.py",
    "find": "        found = re.findall(r\"Last modified on ([A-Za-z]+ \\d+, \\d{4})\", text) or re.findall(\n",
    "replace": "        found = re.findall(r\"Last modified on ([A-Za-z]+ \\d+, \\d{4})\", text) or [] and re.findall(\n",
    "check": CHECK,
},
    {
    "name": "Check 489: screen_pr_diff の SEC? で、版によって条の頭が違うかを見ずに版を名乗らない § を全部旗にする形へ —— どの版でも同じ条を"
            "指す § まで旗が立ち、採掘が見る旗が増えて本当に版で割れる § が埋もれる (2026-12-04・#7370 / #7371 の型)",
    "file": ROOT / ".github" / "scripts" / "screen_pr_diff.py",
    "find": "            if len(set(seen.values())) > 1:\n",
    "replace": "            if True:\n",
    "check": CHECK,
},
    {
    "name": "Check 470: 作業版の読みの冊が 0 冊のとき、草案が直前の凍結版と同文かを見ずに通す形へ —— 試作が入って草案が変わっても冊が無いまま、"
            "問いの引用の枝が空で通る (2026-12-04・1.5 の確定で 1.6 の冊が 0 冊・ドシエの指摘・本文の案)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_books.py",
    "find": "    if same:\n",
    "replace": "    if True:\n",
    "check": CHECK,
},
    {
    "name": "Check 489: measure_clause_overlap の許可の声から「is or becomes entitled」の形を外す —— 試作の測定で、is と動詞の間に "
            "or becomes が入ると許可の声が増えた条を 0 と言う (2026-12-04・T185 (a′) で実測)",
    "file": ROOT / ".github" / "scripts" / "measure_clause_overlap.py",
    "find": "(?:is|are)(?: or (?:becomes?|will be|may become))? (?:permitted",
    "replace": "(?:is|are) (?:permitted",
    "check": CHECK,
},
    {
    "name": "Check 470: 草案が動かした条ごとの UNIQUE-READING の「- §N」の行の照らしを外す —— 冊が在るだけで読みが追いつかない形 "
            "(11-19 の 468ac の型・議題 73 のドシエの条件・ADVISORY の本体を BLOCKING の自己検査で守る)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_books.py",
    "find": "    return changed, [c for c in changed if c not in rows]\n",
    "replace": "    return changed, []\n",
    "check": CHECK,
},
    {
    "name": "Check 444m: canonical-ref の注の照らしで、日付つきの経緯の除外を外し全部を現在の主張と読む —— 経緯の注 (applied here from … to …) "
            "まで古い主張と数え、確定のたびに正しい注を書き換えさせる形 (2026-12-04・ドシエの指摘の枝)",
    "file": ROOT / ".github" / "scripts" / "_lib_canonical_ref_claims.py",
    "find": "and not re.search(r\"\\d{4}-\\d\\d-\\d\\d\", note) and",
    "replace": "and",
    "check": CHECK,
},
    {
    "name": "Check 508: 適用の版について書く面で、版の名の無い文の § を適用の版に当てる枝を外す —— 確定の直後の LICENSE の "
            "「(§10.1, §16.4, §16.6)」のような 1.5 に無い条が素通りする (2026-12-04)",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "        elif (sentence or bare) and not names and default and not _OTHER_DOC.search(sent) and not _JA_NAMED.search(sent):\n",
    "replace": "        elif False:\n",
    "check": CHECK,
},
    {
    "name": "Check 504b: 予行の consistency の失敗集計の読みを「Check N:」の形だけへ戻す —— 枝の名を括弧で添える RED (「Check 444m "
            "(canonical-ref):」) を番号の読めないエラーと見て、確定の予行を誤って止める (2026-12-04・議題 75 の採掘の条件)",
    "file": ROOT / ".github" / "scripts" / "rehearse_version_freeze.py",
    "find": "    if any(not re.match(r\"Check \\S+?(?: \\([^)]*\\))?:\", error) for error in errors):\n",
    "replace": "    if any(not re.match(r\"Check \\S+?:\", error) for error in errors):\n",
    "check": CHECK,
},
    {
    "name": "Check 424d: BUDGET-DATA の js/ai-page.js の予算を 300 → 301 にし、§2 表の 300 と食い違わせる —— 表を読む人と Check 52 が"
            "違う予算を見る形 (2026-12-23・js/apps.js が表 650 / BUDGET-DATA 950 で、650 は一度も効かなかった)。議題 144 で BLOCKING に上げたので、gate の RED を名指しで数える",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "\njs/ai-page.js | 300 | advisory\n",
    "replace": "\njs/ai-page.js | 301 | advisory\n",
    "check": CHECK,
},

    {
    "name": "Check 489: screen_pr_diff の SEC~ で、適用を述べる文を弱めない限定を外す —— 「適用している版では §5.3 が効く」のような、適用の版で"
            "読むべき文まで弱い旗になり数えられない (2026-12-04・採掘の案の逆側)",
    "file": ROOT / ".github" / "scripts" / "screen_pr_diff.py",
    "find": "and not re.search(r\"適用|\\bappl(?:y|ies|ied)\\b\", s)",
    "replace": "and True",
    "check": CHECK,
},
    {
    "name": "Check 489: --new-gate の版の名の置換を、ACD- の付く形だけに戻す —— 門の文の「1.5 は草案として置く」が次の版の門に 1.5 のまま"
            "残る (2026-12-04・議題 76: 置換は版の名だけ、ただし裸の版も替える)",
    "file": ROOT / ".github" / "scripts" / "_lib_new_gate.py",
    "find": "    return re.sub(rf\"(?<![\\d.§\\w-]){re.escape(prev)}(?![\\d])\", v, s)\n",
    "replace": "    return s\n",
    "check": CHECK,
},
    {
    "name": "Check 489: quote_clause_binding で、同じ版の別の条に在る引用を結び違いと分けない形へ —— 「§8.5 は *…*」が §8.1 の語でも"
            "「どこにも無い」か「版違い」と読み、名指しの条を直す型が見えなくなる (2026-12-04・submission.md の §8.5 → §8.1)",
    "file": ROOT / ".github" / "scripts" / "quote_clause_binding.py",
    "find": "            elif any(has(b) for k, b in vc[v].items() if k != sec):\n",
    "replace": "            elif False:\n",
    "check": CHECK,
},
    {
    "name": "Check 489: prepare_effect_reading の --changes の冒頭の照らしを外す —— 1.4 からの差の一覧 (CHANGES-ACD-1.6.txt) を 1.0 との読みに"
            "渡しても止まらず、読み手が 1.4 に対する向きを 1.0 に対する向きと取り違える (2026-12-04・議題 80 の丙。議題 78 の --section の mutation の"
            "置き換え)",
    "file": ROOT / ".github" / "scripts" / "prepare_effect_reading.py",
    "find": "        if not re.match(rf\"ACD-{re.escape(v)} -- DIFFERENCES (?:IN EFFECT )?FROM ACD-{re.escape(from_v)}\\b\", head):\n",
    "replace": "        if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 504b: 門の文の必須の句の「読み直さない」を 1.5 の言い回し (3 つ目の門は作らない) だけに戻す —— 1.6 の門の正しい言い回し"
            " (1.6 の門は 2 度読まない) を欠けと読み、門の文に別の版の事情の語を引用で入れさせる (2026-12-04・#7480)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "r\"3 つ目の門は作らない|門は 2 度読まない\",",
    "replace": "r\"3 つ目の門は作らない\",",
    "check": CHECK,
},
    {
    "name": "Check 489: 条の参照の単位から項の印 (2.5(c)) を外す —— 「Sections 2.5(c) and 2.6」の 2 つ目の 2.6 を参照と数えず、試作の測りが"
            "2.6 を参照する 6.3・7.2(c) を落とす (2026-12-04・T177 (b′) の測り)",
    "file": ROOT / ".github" / "scripts" / "_lib_english_section_refs.py",
    "find": "_REF_UNIT = r\"\\d+(?:\\.\\d+)?(?:\\([a-z]\\))?\"",
    "replace": "_REF_UNIT = r\"\\d+(?:\\.\\d+)?\"",
    "check": CHECK,
},

    {
    "name": "Check 470 (引用と条の結び): 入口の REVIEWERS の「§10.1 of ACD-1.4: *\"This Dedication imposes no condition …\"*」の条番号を §10.2 に"
            "ずらす —— 審査者が最初に確かめる「この条はこう書いてある」が別の条を指す (2026-12-04・機械層の献策)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "| §10.1 of ACD-1.4: *\"This Dedication impo",
    "replace": "| §10.2 of ACD-1.4: *\"This Dedication impo",
    "check": CHECK,  # 議題 83 (2026-12-05) から BLOCKING (最初に読む冊)
},
    {
    "name": "Check 473e: 投稿の頭の URL の /T/N を投稿の印と照らさない (URL の行が在るかだけを見る) —— 別の投稿の頭を置いた受領文を"
            "通す (議題 150 の任意の点・2026-12-23・self-test の「URL が別の投稿を指しても拾わない」が落ちる)",
    "file": ROOT / ".github" / "scripts" / "checks_license_provenance.py",
    "find": "if not url or (int(url.group(1)), int(url.group(2))) != seen[i]:",
    "replace": "if not url:",
    "check": CHECK,
},
    {
    "name": "Check 489: 確定の道具が 2 つ目の差の一覧を付録へ写さない形へ —— 1.0 からの差の別 file (議題 80) が確定の日に作業中の一覧のまま残り、"
            "凍結した版の記録から落ちる (2026-12-04・議題 80 の条件)",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_extra_lists.py",
    "find": "    return out + f\"\\n## 付録: 確定時点の {name}（逐語）\\n\\n```\\n{text.rstrip()}\\n```\\n\"\n",
    "replace": "    return out\n",
    "check": CHECK,
},
    {
    "name": "Check 489: CHANGELIST の付録の塊を読む見出しを別の語にする —— 470b の源から凍結した版の一覧の逐語が落ち、確定のたびに凍結した一覧を"
            "逐語で引く行が近い文として RED になる (2026-12-04・#7506 の予行で errata-2:55)",
    "file": ROOT / ".github" / "scripts" / "_lib_changelist_appendix.py",
    "find": "            if sec.startswith(\"付録: 確定時点の\"):\n",
    "replace": "            if sec.startswith(\"付録: 凍結時点の\"):\n",
    "check": CHECK,
},
    {
    "name": "Check 508 (冊の宣言・ADVISORY): 宣言の版と本文の § の番号のずれを数えない形へ —— 確定の道具が QFC の宣言だけを適用の版へ"
            "置換し、本文の 455 か所が前の版の番号のまま残った型 (2026-12-04・議題 84) を見逃す",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_clause_refs.py",
    "find": "        if miss[d] > 2 * miss[best] + 5:\n",
    "replace": "        if False:\n",
    "advisory": True,  # ADVISORY の枝 (warning で数える・2026-12-05 の週次 run 47460580378 で印の付け忘れが SURVIVED に見えた)
    "check": CHECK,
},
    {
    "name": "Check 504b: 入口の台帳の数の照らしが、実測と違う数を書き直さない形へ —— 台帳の便ごとに入口の 3 冊の数が古いまま残り、"
            "Check 504 (入口の台帳の数) も --apply も黙る (2026-12-05・議題 82 の条件)",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "                              \"new\": str(new) if old != new else m.group(i), \"what\": f\"{name} の台帳の数の {w}\"})\n",
    "replace": "                              \"new\": m.group(i), \"what\": f\"{name} の台帳の数の {w}\"})\n",
    "check": CHECK,
},
    {
    "name": "Check 489: 470d の §N.M の数えが 2 桁の §1.M (採掘の節) を外さない形 —— 線を 1 にした宣言の無い面の ADVISORY が §1.46 だけを"
            "引く冊を名指す (2026-12-23・機械層 b4c023・採掘の注)。489 が回す宣言の境の自己検査の数えの doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_quotation_faces.py",
    "find": "if part1 is None or a != \"1\" or int(b) <= part1)",
    "replace": "if True)",
    "check": CHECK,
},
    {
    "name": "Check 489: 470d の宣言の無い面の ADVISORY が名に版を持つ冊を外さない形 —— 版の名でその版の番号を名乗る冊 (ACD-1.4.clause-reference など) "
            "まで「宣言が無い」と名指し、候補が理由の表の外で膨らむ (2026-12-23・議題 148・機械層 b4c023)。489 が回す宣言の境の自己検査の「版を名に持つ面」が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_quotation_faces.py",
    "find": "                or re.match(r\"ACD-\\d+\\.\\d+[.-]\", p.name)):\n",
    "replace": "                ):\n",
    "check": CHECK,
},

    {
    "name": "Check 489: quote_clause_binding が理由つきの印 (binding-ok) を読まない形へ —— 道具の外れを印で外す逃げ口が効かず、"
            "正しい新しい書き方の行が BLOCKING の RED のまま PR を止める (2026-12-05・議題 83 の条件 2)",
    "file": ROOT / ".github" / "scripts" / "quote_clause_binding.py",
    "find": "    return any(MARK.search(lines[j]) for j in (i - 1, i) if 0 <= j < len(lines))\n",
    "replace": "    return False\n",
    "check": CHECK,
},
    {
    "name": "Check 453: FREEZE-DATA の行の形から確定時点の付録の冊 (-CHANGELIST-APPENDIX.md) を外す —— 確定の道具が pin した付録の冊の行で"
            "凍結の表が読めなくなり、確定の日に凍結の照らし全体が止まる (2026-12-05・議題 91 の条件 1)",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_data.py",
    "find": "(?:\\.(?:txt|spdx\\.xml|machine\\.json)|-CHANGELIST-APPENDIX\\.md))\", line)",
    "replace": "(?:\\.(?:txt|spdx\\.xml|machine\\.json)))\", line)",
    "check": CHECK,
},
    {
    "name": "Check 504b: 確定の予行が、凍結の冒頭と一覧の pointer が付録の冊を名指すかを見ない形へ —— 道具の文の型が古い CHANGELIST の付録を"
            "名指したまま確定しても予行が通る (2026-12-05・議題 91 の条件 2)",
    "file": ROOT / ".github" / "scripts" / "rehearse_version_freeze.py",
    "find": "        if named.exists() and volume not in \" \".join(named.read_text(encoding=\"utf-8\").split()):\n",
    "replace": "        if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 468ab: 草案の §8.2(c) の留保の肢が名指す 3.1 を 5.3 に替える —— §7.4 が約束と名指す §3.1 (将来の留保をしない) の違反まで §8.2 が"
            "免責する形になる。主語の型で 3.1 を拾えないので、#7947 の前は黙った (2026-12-06・議題 90 の D)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "covenant in Section 3.1, 5.1, or 7.5",  # 議題 116 の T368 (c) (2026-12-14・約束の違反の列へ移った・362 のため 1 行の句)
    "replace": "covenant in Section 5.3, 5.1, or 7.5",
    "check": CHECK,
},

    {
    "name": "Check 468af: 例外の語の型から *other than (as)* を外す —— 議題 108 の T192 (a′) の 10.2 ⇄ 10.4 の輪を拾わなくなり、"
            "自己対照で鳴る (2026-12-10。草案に当てる形は、引かれた句・語数・80 桁で 468 / 470 / 489 を巻き込んだので、検出の側に当てる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "except(?: as (?:to|in))?|other than(?: as)?|save as|unless|but not",
    "replace": "except(?: as (?:to|in))?|save as|unless|but not",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 468ag: 主表の「草案へ入れた」の行の読み方から日付の前置きを外す —— 「草案へ入れた（2026-12-04・議題 74）」の行を数えず、"
            "逐条の冊の追い付きの照らしが黙って狭まる。doctest の自己対照で鳴る (2026-12-10)",
    "file": ROOT / ".github" / "scripts" / "_lib_clause_reference.py",
    "find": "ADOPTED = re.compile(r\"草案へ入れた（(?:[^）]*?・)?議題",
    "replace": "ADOPTED = re.compile(r\"草案へ入れた（議題",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 468af: 例外の語の後の Sections の列の最初の番号だけを辺にする形へ戻す —— 6.1 の *except as Sections 2.3, 2.5(d), and 7.2* の 7.2 との輪を見落とす (2026-12-10 の #8408 で直した型)。自己対照の列の場面で鳴る (2026-12-11)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": 'for n in re.findall(r"\\d+\\.\\d+", m.group(1)):',
    "replace": 'for n in re.findall(r"\\d+\\.\\d+", m.group(1))[:1]:',
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 465: rounds/ の在庫の差込み位置を「その日付の最初の行の直後」へ戻す —— 同じ日付の行が足した順の逆に並び、次の日付の行がその日付の途中に入る (2026-12-11・issue 8424・採掘の見つけ)。Check 465 が回す _lib_rounds_inventory.self_test の同じ日付の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_rounds_inventory.py",
    "find": 'at = max(before, key=lambda r: (r.group(1), r.start())).end()',
    "replace": "at = max(before, key=lambda r: r.group(1)).end()",
    "check": CHECK,
},
    {
    "name": "Check 465: rounds/ の在庫の同じ受領文の照らしを行の全部の列へ戻す —— venue の `discuss.opensource.org` を file 名と読み、同じ venue の 2 本目から必ず止まる (2026-12-23・採掘の見つけ・discourse_posts の round)。Check 465 が回す _lib_rounds_inventory.self_test の点を持つ venue の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_rounds_inventory.py",
    "find": 'dup = [n for n in re.findall(r"`([^`/\\s]+\\.[A-Za-z0-9]+)`", last) if f"`{n}`" in have]',
    "replace": 'dup = [n for n in re.findall(r"`([^`/\\s]+\\.[A-Za-z0-9]+)`", row) if f"`{n}`" in have]',
    "check": CHECK,
},
    {
    "name": "Check 489: pdf_text の --per-font が /Contents の間接の配列を辿らない形へ戻す —— 配列の object を stream として引いて頁の本文が空になる (2026-12-11・issue 8430・豪 ACL の第 4 巻の PDF 2.0)。pdf_text の self-test の間接の配列の場面で鳴る",
    "file": ROOT / ".github" / "scripts" / "pdf_text.py",
    "find": 'content = b"\\n".join(ctx.decoded.get(n, b"") for n in ctx.content_refs(page))',
    "replace": 'content = b"\\n".join(ctx.decoded.get(n, b"") for n in _refs(_entry(page, b"Contents")))',
    "check": CHECK,
},
    {
    "name": "Check 468ah: 肯定の約束の区分を約束の語だけで読む形へ戻す —— その肢の終わりまでを読まないと、2.5(a)・7.6・10.4 の *subject to Section 8.2, which does not limit an order to perform it* を見落とし、3 つとも gap になる (2026-12-12・issue 8405・議題 111 の A1 の採用で gap 0 になった後に登録)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": 'span = v[m.start():end.start() if end else len(v)]',
    "replace": "span = v[m.start():m.end()]",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 498 (m): 語数の上限の比べを 1 語ゆるめる (words > c → words > c + 1) —— 上限をちょうど 1 語超えた草案を通す形"
            " (2026-12-13・議題 114。doctest の 5645 語の例が落ち、(m) の self-test として 498 に帰属する)",
    "file": ROOT / ".github" / "scripts" / "_lib_word_cap.py",
    "find": "    if c is not None and words > c:\n",
    "replace": "    if c is not None and words > c + 1:\n",
    "check": CHECK,
},
    {
    "name": "Check 468am: 見直しの行のずれの閾値を上げて拾わなくする (best >= 3 → best >= 300) —— 隣の節の語を引く見直しの行を通す形"
            " (2026-12-13・本文の #8826 の 1 つずれ。doctest の自己対照が外れて 468am が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_advisory_checks.py",
    "find": "        if best >= 3 and best > 2 * mine:\n",
    "replace": "        if best >= 300 and best > 2 * mine:\n",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 460 (x): 入口 (REVIEWERS) の文の長さの平均の頭に 1 桁を足す (30.4 → 930.4) —— 草案の文の長さを述べる入口の数が"
            "実測と違う形 (2026-12-13・Claude Duet の #8838 の文を _lib_clarity_sites が照らす)。anchor は値でなく句 —— 値は採用のたびに"
            "動くので、値に anchor すると議題 113 の採用で孤立した (#8845・安全網の規律 (5))",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "the mean (",  # 議題 116 (2026-12-14): 比べの語は項ごとに並べ替わる (longer → shorter) ので、向きの語にも anchor しない
    "replace": "the mean (9",
    "check": CHECK,
},
    {
    "name": "Check 507: safe_merge の確定の予行の止めで --reland を止める分岐を外す —— 予行の赤の PR を載せ直して元の PR を閉じる形"
            " (2026-12-14・#8861 が #8862 へ載せ直された。command_mode_errors の rehearsal の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "        if not ok and options.reland and REHEARSAL_STOP in msg:\n",
    "replace": "        if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 509: 試作の節の「詰め直し」の段の有無を見なくする (and not re.search → and False) —— 継ぎ足しの戒め"
            " (issue 8859) の段の無い新しい節を通す形 (2026-12-13・Claude Duet・オーナー「杜撰な改善の結果やん」。"
            "509b の作り物の冊が [357] を返さなくなって 509 が名指す)",
    "file": ROOT / ".github" / "scripts" / "checks_license_gate.py",
    "find": "        if m and int(m.group(1)) >= floor and not re.search(",
    "replace": "        if m and int(m.group(1)) >= floor and False and not re.search(",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 510: 開示の一覧に載っていない残る行を数えなくする (miss = []) —— 台帳の残る行の載せ漏れを通す形"
            " (2026-12-14・議題 115 の A。doctest の載せ漏れの例が外れて 510 が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_known_limits.py",
    "find": "    miss = [x for x in rest if x not in names]\n",
    "replace": "    miss = []\n",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 489: scan_draft_integrity の「名指した条に名詞が無い」を列の頭の条だけに戻す —— *a covenant in Section 2.5, 3.1, …* の"
            "3.1 を見ずに黙る形 (2026-12-14・議題 116 の T368 の測り。self-test の列の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_integrity.py",
    "find": "          for target in re.findall(r\"\\d+\\.\\d+\", m.group(2)):\n",
    "replace": "          for target in re.findall(r\"\\d+\\.\\d+\", m.group(2))[:1]:\n",
    "check": CHECK,
},
    {
    "name": "Check 468: 変更の一覧の案内の行が無い冊を名指す —— merge_from_lists は案内の行を残すだけなので、冊の名を打ち間違えると直前の版からの"
            "変更が黙って草案の冒頭から落ちる (2026-12-09 の型・2026-12-25 に足し直した)",
    "file": CURRENT_CHANGES,
    "find": f"  (The changes from ACD-{PREVIOUS_VER} are in LICENSES/CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-{PREVIOUS_VER}.txt.)\n",
    "replace": f"  (The changes from ACD-0.9 are in LICENSES/CHANGES-ACD-{CURRENT_DRAFT_VER}-FROM-0.9.txt.)\n",
    "check": CHECK,
},

    {
    "name": "Check 468ah: 肯定の約束の読みで *covenants to make none* を除かない形に戻す —— 否定の約束 (3.1・議題 117 の T371) を"
            "肯定の約束の gap と読む (2026-12-14。468ah の自己対照が落ちる)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "AFFIRMATIVE = re.compile(r\"\\b(?:will |covenants? to |undertakes? to )(?!not\\b|be\\b|make none\\b)(\\w+)\")",
    "replace": "AFFIRMATIVE = re.compile(r\"\\b(?:will (?!not\\b|be\\b|make none\\b)|covenants? to |undertakes? to )(\\w+)\")",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 489: 英語の条文の数えの括弧の中の GPL-3.0 の数を読まなくする —— *counted the same way (4,617)* の数が古いまま黙る形"
            " (2026-12-14・issue 8890。length_claim_scope_selftest の English terms の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_counts.py",
    "find": "than GPL-3\\.0's counted the same way \\(([\\d,]+)\\)\", [g_ops],",
    "replace": "than GPL-3\\.0's counted ZZZ the same way \\(([\\d,]+)\\)\", [g_ops],",
    "check": CHECK,
},
    {
    "name": "Check 468ab: 草案の §8.2(c) の行為の列から 5.1 を外す —— 5.1 が約束の違反の列にも在るので、二つの列の和集合で読むと片落ちが"
            "隠れる形 (2026-12-14・議題 116 の T368 (c)・Codex の #8902 が列を分けて照らす前は黙った)。逆側: 新しい照らしは 2.5 の *covenants not "
            "to assert or exercise* と 5.1 の *covenants that it will not … impose … a condition* の語形に寄り、語形が変わると黙って前の読みへ戻る",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a",
    "replace": "in breach of Section 2.5, 5.2, 5.3, or 5.6, or for a",
    "check": CHECK,
},
    {
    "name": "Check 504b: GATE-PIN を打たない理由から台帳の開いている行を外す —— 開いている隙を残したまま門の本文を固定する形"
            " (2026-12-14・議題 120。pin_blockers の doctest が落ちて 504b の自己検査が名指す)",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "if \"_bad\" not in r and r[\"状態\"].startswith(\"開いている\")},",
    "replace": "if \"_bad\" not in r and r[\"状態\"].startswith(\"開いていない\")},",
    "check": CHECK,
},
    {
    "name": "Check 489: 開示の読みの印の raw-sha256 を提出の本文と照らさなくする —— 印が別の本文の sha を名指しても潰し尽くしたと読む形"
            " (2026-12-15・統合の決め。legal-holes の self-test の名前つきの sha の例が落ちる)",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "        elif raw and body_sha and not body_sha.startswith(raw):\n",
    "replace": "        elif False:\n",
    "check": CHECK,
},
    {
    "name": "Check 468an: 草案 10.1 の通知の 2 つの道を分けるカンマを外す (*by name and version, or that bears* → *by name and version or"
            " that bears*) —— 語数を変えずに 1 つの句の中に *X and Y or Z* を持ち込む形 (2026-12-17・議題 125 が守る退行そのもの。"
            "Hermes の issue 8995 の PR 8969 の詰めと同じ割れ。草案の改稿で句が消えたら DRIFT になるので、そのとき別の *, or* の句へ当て直す)",
    "file": CURRENT_DRAFT,
    "find": "this Dedication by name and version, or that bears",
    "replace": "this Dedication by name and version or that bears",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 468ap: 主表が名指す試作の冊の節が冊に無くても数えなくする —— 下書きの節を冊へ移し忘れても緑のままの形 (本文の予行で"
            "見つかった・2026-12-24)。自己対照 (冊に無い §412 を名指した主表) が外れて鳴る。錨は lib の字で、版にも草案にも依らない",
    "file": ROOT / ".github" / "scripts" / "_lib_draft_advisory_checks.py",
    "find": "                    if n not in have:\n",
    "replace": "                    if False:\n",
    "check": CHECK,
    "advisory": True,
},
    {
    "name": "Check 511: 写しの在る法源 (17 U.S.C. 201 条・11-19 の写し) について「写しは rounds/ に無い」の句を、印を付けずに冊へ 1 つ足す"
            " —— 訂正の型の古い句が入る形 (2026-12-20・統合との合意の条件 (3)。道具の候補に出て 511 の warning が名指す)",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": "**この文書が唯一の canonical なボトルネック一覧である。**",
    "replace": "17 U.S.C. 201 条 (b) の写しは rounds/ に無い。\n\n**この文書が唯一の canonical なボトルネック一覧である。**",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 512: CI のどこでも回っていなかった scan_draft_ambiguity.py の doctest (型 (u) の判定の例) の期待を 1 つ外す"
            " —— 判定と例が食い違ったまま緑で入る形 (2026-12-21・機械層 b4c023。run_all_doctests が名指し 512 の warning が出る)",
    "file": ROOT / ".github" / "scripts" / "scan_draft_ambiguity.py",
    "find": "    >>> mixed_coordination_hits({'7.2': 'You may extract and re-utilise the whole or any substantial part'})\n    []\n",
    "replace": "    >>> mixed_coordination_hits({'7.2': 'You may extract and re-utilise the whole or any substantial part'})\n    [('7.2', 'x')]\n",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 471n: 行き先の §N.M を 1.6 草案の条の集合に当てなくする —— 草案の条の番号が動いた後に、議題 140 の表の行き先が古いまま"
            "緑で残る形 (2026-12-21・機械層 b4c023)。doctest の「§1.11 が 1.6 草案に無い」の例が外れて 471n が鳴る。表の file は版の名を"
            "持つので (479e)、的は版に依らない読み口にした",
    "file": ROOT / ".github" / "scripts" / "_lib_triage_dests.py",
    "find": "            if x not in secs:\n",
    "replace": "            if x not in secs and False:\n",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 510: 作業場の版が凍結した直前の版の台帳を引き継ぐ分岐を外す —— 1.7 を開いた日に ledger_paths が [] を返し、510 が"
            "「台帳が無い (照らさない)」で黙る形 (2026-12-22・台帳の形 (i)・機械層 b4c023)。510 が回す _lib_known_limits の 9.7 の例が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "    if prev and _frozen(licenses, prev) and (licenses / f\"ACD-{prev}-LEGAL-HOLES.md\").exists():\n        return prev\n",
    "replace": "",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 504b: 台帳の状態の語の形から議題 142 (d) の「・1.7 草案・§N / TN」を外す —— 1.7 草案で閉じた行が「4 つの形に無い」で"
            "RED になる形 (2026-12-22・機械層 b4c023)。504b が回す台帳の自己検査の state_ok の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "|・\\d+\\.\\d+ 草案・§\\d+ / T\\d+[a-z′]*)?）)$\")",
    "replace": ")?）)$\")",
    "check": CHECK,
},
    {
    "name": "Check 468ae: 作業場の版の 1.0 からの差の一覧が無い形 (1.7 を開いた日から本文が採用の後に書くまで) —— 名の参照を無い冊へ"
            "向け、468ae が「在るが … が無い」と ADVISORY で言うのを見る (2026-12-22・本文と統合の依頼・機械層 b4c023)",
    "file": ROOT / ".github" / "scripts" / "checks_license_draft.py",
    "find": "_ch468ae.name.replace(\".txt\", \"-FROM-1.0.txt\"))",
    "replace": "_ch468ae.name.replace(\".txt\", \"-FROM-1.0-absent.txt\"))",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 441g: 草案の条文 (区切りの線より下) に採用した素材を指す指示語 (this repository) を入れる —— 別の採用者は本文を"
            "書き換えないと使えない (基準 1 の without changing the terms・1.5 から先は 441g の構造だけが支え・issue 10586・#10587)",
    "file": CURRENT_DRAFT,
    "find": "END OF TERMS",
    "replace": "These terms apply to this repository. END OF TERMS",
    "check": CHECK,
},

    {
    "name": "Check 504b: 台帳の続きの冊の家族から REMAINING-<N> を外す —— 議題 147 の 5 冊目 (REMAINING-2) の行の置き場を照らさず、"
            "閉じた行や番号の重なりが残る冊に入っても黙る形 (2026-12-23・議題 147・機械層 b4c023)。504b が回す misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "if (f := re.fullmatch(r\"(REMAINING|CLOSED)(?:-\\d+)?\", n))}",
    "replace": "if (f := re.fullmatch(r\"(REMAINING(?!-)|CLOSED)(?:-\\d+)?\", n))}",
    "check": CHECK,
},
    {
    "name": "Check 498: 入口と法律家への問いの「names the N files」の数の語を続きの冊の数と比べない形 —— 議題 147 で 5 冊目を足した日に "
            "2 冊が \"three\" のまま残っても黙る (2026-12-23・機械層 b4c023)。498 (n) の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "checks_license_stated_counts.py",
    "find": "    if n != len(volumes):\n",
    "replace": "    if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 498 (h): AS-OF の「2 通以下の会話」の行の母数の頭に 9 を足す —— 一覧と読了から導いた数と食い違う数を書く形 (議題 152・"
            "2026-12-23・機械層 b4c023)。錨は行の文の頭で、数そのものではない (読了が進んでも孤児にならない)",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "**2 通以下の会話 ",
    "replace": "**2 通以下の会話 9",
    "check": CHECK,
},
    {
    "name": "Check 498 (h2): 2 通以下の会話の固定の一覧の定義の指紋を崩す —— 定義を変えて --pin を回さずに古い一覧を読み続ける形"
            " (議題 152 の機械層の条件 (f)・2026-12-23)",
    "file": ROOT / "LICENSES" / "SMALL-THREAD-CANDIDATES.txt",
    "find": "# small-definition: ",
    "replace": "# small-definition: 0",
    "check": CHECK,
},
    {
    "name": "Check 489: 2 通以下の会話の固定の一覧で、一度付いた決定の形の印 D を新しい数えの印で上書きする —— 型を変えて数え直すと門の"
            "母数 (決定の形) が縮む形 (議題 152・2026-12-23)。_lib_census_small の merge_small の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_census_small.py",
    "find": 'flags[key] = "D" if "D" in (flag, flags.get(key)) else "-"',
    "replace": "flags[key] = flag",
    "check": CHECK,
},
    {
    "name": "Check 489: 提出のゲート 6c の 2 通以下の分で、決定の形の未読を数えなくする —— 決定の形の会話を読まずに門を通る形 (議題 152・"
            "2026-12-24・機械層 b4c023)。_lib_census_small の gate_problems の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_census_small.py",
    "find": "    if form - form_read:\n",
    "replace": "    if False:\n",
    "check": CHECK,
},
    {
    "name": "Check 498 (h): 提出のゲート 6c から、2 通以下の決定の形の未読を見る呼び出しを外す —— 外向きの段 10 の「門は決定の形の未読で"
            "止まる」が黙って嘘になる形 (議題 152・2026-12-24)。gate_6c は CI で回らないので、配線の在否を 498 (h) が照らす",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_gates.py",
    "find": "    out += _small_gate(L)\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 489: 2 通以下の読了をまとめて写す道具が、節の欄の空の行を通す —— どの節が読んだかの無い読了が READ-THREADS と LOG に入る形"
            " (2026-12-24・機械層 b4c023・採掘の相談)。record_small_reads の parse_table の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "record_small_reads.py",
    "find": "if len(parts) != 3 or not all(parts):",
    "replace": "if len(parts) != 3:",
    "check": CHECK,
},
    {
    "name": "Check 489: 議事録の道具が、出席・議題の印の行 (✓) をライセンスの行に数える —— 読む物の無い行で「一致 0」が膨らむ形"
            " (議題 155・採掘の対照: 65 行のうち 24 行が議題・事務の行だった)。census_board_minutes の licence_lines の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "census_board_minutes.py",
    "find": 'if ln.lstrip("- ").startswith(("✓", "✅")) or (ln.endswith(":") and len(ln) < 60):',
    "replace": 'if ln.endswith(":") and len(ln) < 60:',
    "check": CHECK,
},
    {
    "name": "Check 489: 写しの取り方の読み分けで、モデルを通した片を手元抽出と読む —— 入口の引用の裏付けがモデルを通した片だけでも数えなくなる形"
            " (Check 472r の物差し・2026-12-24・機械層 b4c023)。_lib_snapshot_forms の form_kind の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_snapshot_forms.py",
    "find": 'return "model" if re.search(r"through a model", flat) else "local"',
    "replace": 'return "local"',
    "check": CHECK,
},
    {
    "name": "Check 489: 作成した AI の名の型で、役の名を ref なしでも数える —— 「統合された」の「統合」に当たり、名の無い file が 0 に見える形"
            " (Check 98b の物差し・2026-12-24・機械層 b4c023・最初の測りで実際に起きた)。_lib_authoring_ai の authoring_ai の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_authoring_ai.py",
    "find": 'r"|((?:本文|機械層|統合|ドシエ|採掘)[ （(](?:27cebe|b4c023|57dc47|5c09fc|94cc3c))"',
    "replace": 'r"|((?:本文|機械層|統合|ドシエ|採掘))"',
    "check": CHECK,
},
    {
    "name": "Check 489: 束ねる道具が作る写しの文から、作成した AI の名を落とす —— 取り込んだ file の写しが誰の作成かを言わなくなる形"
            " (オーナーの依頼 2026-12-24・機械層 b4c023)。bundle_trial_prs の sweep_what の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": 'head = f"作成: {author}。" if author else',
    "replace": 'head = "" if author else',
    "check": CHECK,
},
    {
    "name": "Check 489: LICENSE の履歴の段の条番号を、どの版でも最初の版の条に均す形へ戻す —— ACD-1.5 の撤回不能は §7.1 なのに §2.2 (許諾の条) を引く"
            " (2026-12-25・確定の日に統合が手で直した・機械層 b4c023)。_lib_freeze_history の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_history.py",
    "find": "groups.setdefault(clause_of[v], []).append",
    "replace": "groups.setdefault(\"2.2\", []).append",
    "check": CHECK,
},
    {
    "name": "Check 346: PR ゲートの job を飛ばす条件に、5 人の branch の頭 (b4c/) を足す —— 検査なしの PR が GitHub の画面で緑に見える形"
            " (議題 172・2026-12-25・機械層 b4c023)。飛ばしてよいのは、merge しない外の AI の個別の PR だけ",
    "file": ROOT / ".github" / "workflows" / "architecture-validation.yml",
    "find": "|| startsWith(github.head_ref, 'acd17/')) }}",
    "replace": "|| startsWith(github.head_ref, 'acd17/') || startsWith(github.head_ref, 'b4c/')) }}",
    "check": CHECK,
},
    {
    "name": "Check 507: merge の道具が、外の AI の個別の PR を断らない —— CI を回していない PR が、check の色だけで main に入りうる形"
            " (議題 172 の条件・2026-12-25・機械層 b4c023)。command_mode_errors の codex/ の例が merge まで進んで鳴る",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": 'if info["headRefName"].startswith(INDIVIDUAL_HEADS):',
    "replace": 'if False:',
    "check": CHECK,
},
    {
    "name": "Check 98b: 作成した AI の名を、写しの側では探さなくする —— 断りの行を持てない JSON や TSV の記録が、写しで名乗っていても"
            "「名が無い」と出る形 (2026-12-24・機械層 b4c023)。98b が effects/ の記録を名指して鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_authoring_ai.py",
    "find": "            if os.path.isfile(mirror):\n",
    "replace": "            if False:\n",
    "check": CHECK,
    "advisory": True,
},
    {
    "name": "Check 504b: 置き場の違う「残る」の行の行き先を最初の REMAINING の冊へ戻す —— 議題 147 の条件 (a) (片側の範囲) に反し、"
            "満ちた REMAINING を名指して 0 行の REMAINING-2 を行き先にしない形 (2026-12-23・機械層 b4c023)。504b が回す misplaced_rows の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "            return remaining[-1][1] if remaining else \"本冊\"\n",
    "replace": "            return remaining[0][1] if remaining else \"本冊\"\n",
    "check": CHECK,
},
    {
    "name": "Check 489: fetch_osi_watch の週次の古さが、取り始めて落ちた日 (summary.json の無い dir) も取った日と数える形 —— 週次が落ち続けても"
            "日次が「取っていない」と知らせない (2026-12-23・機械層 b4c023・採掘の指摘)。489 が回す --self-test-weekly の doctest が外れて鳴る",
    "file": ROOT / ".github" / "scripts" / "fetch_osi_watch.py",
    "find": "if re.fullmatch(r\"\\d{4}-\\d{2}-\\d{2}\", d.name) and (d / \"summary.json\").exists())",
    "replace": "if re.fullmatch(r\"\\d{4}-\\d{2}-\\d{2}\", d.name))",
    "check": CHECK,
},
    {
    "name": "Check 489: 台帳の続きの冊の注 (議題 154) で、注の段落が在るのに「注の在る LH」の一覧に無い番号を照らさなくする —— 一覧を"
            "読む道具 (注あり) から注が黙って落ちる形 (2026-12-23・機械層 b4c023)。_lib_legal_holes の self-test が回す ledger_notes の"
            " doctest が外れて 30 → 29 になり、489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_legal_holes.py",
    "find": "for n in sorted(set(heads)) if n not in listed]",
    "replace": "for n in sorted(set(heads)) if False]",
    "check": CHECK,
},
    {
    "name": "Check 489: 表の道具へ CHECK489_OFFLINE を渡さなくする —— list_open_items の本体が手元の consistency の 1 回ごとに GitHub の"
            " API を 4 回呼ぶ形へ黙って戻る (2026-12-23・機械層 b4c023)。本体の行の正規表現が「Check 489 の中では gh を呼ばない」の行を求めて鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_ci_probe_table.py",
    "find": '"PYTHONDONTWRITEBYTECODE": "1", "CHECK489_OFFLINE": "1"}',
    "replace": '"PYTHONDONTWRITEBYTECODE": "1"}',
    "check": CHECK,
},
    {
    "name": "Check 472l: 入口の記録の頁の FAQ の固有の 1 文 (\"we don't know how or whether…\") を引用の印から外す —— 異なる引用が 7 → 6 に減る (2026-12-28 に床を 7 へ・前は 6 → 5)。"
            "出現で数えた旧い床 (9 → 8 ≥ 8) は黙って通した (2026-12-23・機械層 b4c023・統合の依頼 (A))",
    "file": ROOT / "LICENSES" / "REVIEWERS-RECORD.md",
    "find": "The same FAQ: [*\"we don't know how or whether the author",
    "replace": "The same FAQ: [\"we don't know how or whether the author",
    "check": CHECK,
},
    {
    "name": "Check 444m: FAQ-2.md (議題 146 で 472 の面に足した 3 冊の 1 つ) に、適用していない版を「適用している」と述べる 1 文を足す"
            " —— measure_citation_drift.FACES に無い冊の主張を 444m が読まない形 (2026-12-23・Claude Duet の issue 13263: EXAMPLES.md の"
            "古い主張が 19 日緑で残った)。版の字 (適用中の版) に錨を置かないので、確定で孤児にならない",
    "file": ROOT / "LICENSES" / "FAQ-2.md",
    "find": "## A. 使う側の疑問（続き・A22〜A35）\n",
    "replace": "## A. 使う側の疑問（続き・A22〜A35）\n\nThis repository applies ACD-1.0.\n",
    "check": CHECK,
},
    {
    "name": "Check 489: 束ねる道具が PR の head を 1 本ずつ fetch する形へ戻す —— fetch のたびに git の自動メンテナンスが起き、"
            "300 本の束で load average が 345 になった形 (2026-12-25・統合の注文・機械層 b4c023)。bundle_trial_prs の fetch_commands の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "bundle_trial_prs.py",
    "find": "for n in prs[i:i + size]] for i in range(0, len(prs), size)]",
    "replace": "for n in prs[i:i + 1]] for i in range(0, len(prs), 1)]",
    "check": CHECK,
},
    {
    "name": "Check 489: 写しの頭の続きの行を、ほかの欄 (Retrieved:) の続きでも Source: へ足す形へ戻す —— 条の字を持たない写しが、"
            "注に出る条の番号だけで「写しが在る」の候補に出る形 (2026-12-25・仏 CPI L121-4・機械層 b4c023)。find_stale_absence の heads の doctest が外れて 489 の行が鳴る",
    "file": ROOT / ".github" / "scripts" / "find_stale_absence.py",
    "find": "        elif top and cont and line[:1] in (\" \", \"\\t\") and line.strip():\n",
    "replace": "        elif top and out and line[:1] in (\" \", \"\\t\") and line.strip():\n",
    "check": CHECK,
},
    {
    "name": "Check 507: PR ゲートの本体 (validate-level-constraints) が SKIPPED の PR を merge の道具が通す —— job の条件で CI を飛ばした"
            "PR が、検査なしで main に入る形 (2026-12-25・機械層 b4c023・議題 172 の前の対照)。command_mode_errors の SKIPPED の例が merge まで進んで鳴る",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": 'if c.get("name") == "validate-level-constraints" and (c.get("conclusion") or c.get("state")) != "SUCCESS"]',
    "replace": 'if c.get("name") == "validate-level-constraints" and False]',
    "check": CHECK,
},
    {
    "name": "Check 513: 1.8 の試しの草案の本文に義務語 must を入れる —— LICENSES/ の外の trials の草案は 468 系が読まないので、"
            "採用した字が「本文に shall と must は 0 回」を破っても緑で入る形 (2026-12-28・機械層 d39bc1)。--guard の 468g が拾い 513 の warning が出る",
    "file": TRIALS_DRAFT,
    "find": "constitute no condition",
    "replace": "must constitute no condition",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 441e: SPDX tag の reader から名を略さない形 LicenseRef-Autonomous-Commons-Dedication-N.M を外す —— 議題 196 乙で"
            "識別子を替えた日に、LICENSE の新しい tag を読めず配線が切れる形 (2026-12-28・機械層 d39bc1)。正負対照の long form が外れて 441e が鳴る",
    "file": ROOT / ".github" / "scripts" / "_lib_applied_license.py",
    "find": "LicenseRef-(ACD|Autonomous-Commons-Dedication)-",
    "replace": "LicenseRef-(ACD)-",
    "check": CHECK,
},
    {
    "name": "Check 513: 1.8 の 2.3 末段から「only as Section 10.4 states」を消す —— 10.4 の道の限りが落ち、版ごとの置き換えの目印 (議題 202) が欠ける形"
            " (2026-12-28・機械層 d39bc1)。markers_for が 1.8 に新しい字を返さないと、--guard は古い字の欠けしか言わず、この削除を見逃す",
    "file": TRIALS_DRAFT,
    "find": "Contribution only as\n       Section 10.4 states, the only material in paragraph (a) with which",
    "replace": "Contribution,\n       the only material in paragraph (a) with which",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 513: 1.8 の見本の通知の Full text: の行を前の行に繋げる —— 議題 208 の +9 語の折り直しで起きうる形"
            " (2026-12-29・機械層 d39bc1)。445e は `Full text:` で始まる行だけを可変部として除くので、繋がると確定の日に XML の header と食い違う",
    "file": TRIALS_DRAFT,
    "find": "the full text governs.\n           Full text:",
    "replace": "the full text governs. Full text:",
    "advisory": True,
    "check": CHECK,
},
]

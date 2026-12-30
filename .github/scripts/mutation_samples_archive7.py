"""mutation_samples_archive7.py — rotate 先 (自動生成)。

rotate_mutation_samples.py が受け皿の余裕を実測して選び、埋まったら次を起こす。
**新しい mutation は mutation_samples.py の tail へ足すこと** (ここは退避先)。
"""
from mutation_samples_common import ROOT, CHECK, CURRENT_DRAFT, CURRENT_DRAFT_VER, CURRENT_CHANGES, CURRENT_CHANGES_LIST, PREVIOUS_VER, FROZEN_PREVIOUS, UNIQUE_READING, APPLIED_ID, APPLIED_DATE, SUBMISSION_TARGET, NEXT_CHECK, NO_OTHER_SIDE  # noqa: F401 (entry 内で参照)

MUTATIONS_ARCHIVE7 = [
    {
    "name": "Check 460: READY-TO-SUBMIT の散文に §B.0 の語数を裸で書き、日付は次の行の別の文にだけ在る —— 表の外は ±3 行の窓で日付を探し、隣の行の「2026-09-07 に同じ理由で書き換えた」を語数の日付と読んでいた",
    "file": ROOT / "LICENSES" / "READY-TO-SUBMIT.md",
    "find": "提出文（`submission.md` §B.0）も",
    "replace": "提出文（`submission.md` §B.0・900 語）も",
},
    {
    "name": "Check 444: TechArticle の encoding の llms-full.txt の MediaObject から license を外す —— 444b は @graph の直下しか歩かず、_CW444 が挙げる MediaObject は入れ子にしか無いので対象が 0 件だった",
    "file": ROOT / "index.html",
    "find": "\"name\": \"Authoritative AI full context — Yuta Yokoi (横井雄太) canonical ground truth\",\n                              \"license\": \"https://yutapr0117-design.github.io/portfolio/LICENSES/" + APPLIED_ID + ".txt\"\n",
    "replace": "\"name\": \"Authoritative AI full context — Yuta Yokoi (横井雄太) canonical ground truth\"\n",
},
    {
    "name": "Check 444: Person.subjectOf の docs/evidence の DigitalDocument から license を外す —— DigitalDocument は _CW444 に無く、入れ子でもあったので見ていなかった",
    "file": ROOT / "index.html",
    "find": "\"url\": \"https://yutapr0117-design.github.io/portfolio/docs/evidence/ai-pioneer-identity-review.md\",\n                              \"license\": \"https://yutapr0117-design.github.io/portfolio/LICENSES/" + APPLIED_ID + ".txt\",\n",
    "replace": "\"url\": \"https://yutapr0117-design.github.io/portfolio/docs/evidence/ai-pioneer-identity-review.md\",\n",
},
    {
    "name": "Check 145: step の先頭の `- uses:` の形で可変の tag (actions/checkout@v4) を足す —— 行の先頭の語が uses: のときしか読まず、`- uses:` は素通りしていた",
    "file": ROOT / ".github" / "workflows" / "aio-monitoring.yml",
    "find": "    steps:\n",
    "replace": "    steps:\n      - uses: actions/checkout@v4\n",
},
    {
    "name": "Check 145: docker:// の image を可変の tag (alpine:latest) で足す —— docker:// は理由の記述なく丸ごと除外され、digest で pin していない image も通した",
    "file": ROOT / ".github" / "workflows" / "aio-monitoring.yml",
    "find": "    steps:\n",
    "replace": "    steps:\n      - uses: docker://alpine:latest\n",
},
    {
    "name": "Check 366: GitHub のリンクの target を二重引用符で書き、rel を noopener だけにする —— `target: '_blank'` の完全一致しか数えず、\"_blank\" の行は走査から落ちていた",
    "file": ROOT / "js" / "components.js",
    "find": "h('a', { href: profile.github, target: '_blank', rel: 'noopener noreferrer' }",
    "replace": "h('a', { href: profile.github, target: \"_blank\", rel: 'noopener' }",
},
    {
    "name": "Check 366: GitHub のリンクの rel を noopener だけにし、同じ行のコメントに noreferrer を書く —— 窓の中の noreferrer の綴りを探したので、コメントが rel の欠けを満たしていた",
    "file": ROOT / "js" / "components.js",
    "find": "h('a', { href: profile.github, target: '_blank', rel: 'noopener noreferrer' }",
    "replace": "h('a', { href: profile.github, target: '_blank', rel: 'noopener' /* noreferrer */ }",
},
    {
    "name": "Check 70: runbook §9 の Check 総数の行の「最大番号」だけを別の数にする —— 行の最初の **N** しか読まず、同じ行が比べている性質を 2 度目に述べる数には読む者が無かった",
    "file": ROOT / "docs" / "architecture" / "total-check-runbook.md",
    "find": "（最大番号 ",
    "replace": "（最大番号 1",
},
    {
    "name": "Check 498: 「1.0 から何が変わったか」の下書きの版ごとの閉鎖数の 1.3 を 5 にする —— 使い捨ての計数で版の語の最初の一致を数え、閉鎖の印 (19 / 13 / 4) と違う数を書いた",
    "file": ROOT / "LICENSES" / "ACD-1.4-CHANGELIST-VERIFICATION.md",
    "find": "(19, 13 and 4)",
    "replace": "(19, 13 and 5)",
},
    {
    "name": "Check 498: 「1.0 から何が変わったか」の下書きの §2 の件数を 12 にする —— 節ごとの件数は errata の表の 2 列目から導けるのに、照合していなかった",
    "file": ROOT / "LICENSES" / "ACD-1.4-CHANGELIST-VERIFICATION.md",
    "find": "§2 (scope and effect, 11)",
    "replace": "§2 (scope and effect, 12)",
},
    {
    "name": "Check 478: 地図の 476 の行の「実装:」を分割前の module (checks_license_submission.py) にする —— 所在列しか読まず、説明の欄の「実装:」の形は照合していなかった (473 の行が実際にそうなっていた)",
    "file": ROOT / "docs" / "architecture" / "check-repository-consistency-map-2.md",
    "find": "\u3002\u5b9f\u88c5: `.github/scripts/checks_license_corpus.py`",
    "replace": "\u3002\u5b9f\u88c5: `.github/scripts/checks_license_submission.py`",
},
    {
    "name": "Check 78: aio-guardian の name を 2 語 (aio-guardian v2) にする —— 最初の語だけを取り、stem と一致と読んでいた",
    "file": ROOT / ".claude" / "agents" / "aio-guardian.md",
    "find": "\nname: aio-guardian\n",
    "replace": "\nname: aio-guardian v2\n",
},
    {
    "name": "Check 78: check-author の description を空にし、本文を別のキーへ移す —— \\s* が改行をまたぎ、空の description: が次の行のキーの字で満たされていた",
    "file": ROOT / ".claude" / "agents" / "check-author.md",
    "find": "\ndescription: Use this agent when the user (or another agent)",
    "replace": "\ndescription:\nnote: Use this agent when the user (or another agent)",
},
    {
    "name": "Check 143: paths の最後に \"!docs/evidence/**\" を足して digest 付きの evidence 3 file を外す —— 否定の形を読まず、literal と prefix/** だけを被覆と数えていた",
    "file": ROOT / ".github" / "workflows" / "auto-update-aio-digests.yml",
    "find": "      - \"docs/incident-artifacts/**\"\n",
    "replace": "      - \"docs/incident-artifacts/**\"\n      - \"!docs/evidence/**\"\n",
},
    {
    "name": "Check 143: push の branches を main 以外 (release) にする —— paths だけを見て、main への push で発火するかは見ていなかった",
    "file": ROOT / ".github" / "workflows" / "auto-update-aio-digests.yml",
    "find": "    branches: [\"main\"]\n    paths:\n",
    "replace": "    branches: [\"release\"]\n    paths:\n",
},
    {
    "name": "Check 374: importJSON から validateAndNormalize の呼び出しを消し、マージ結果をそのまま State.set する —— 本体の部分文字列で読み、コメントの「validateAndNormalize していた」で満たされていた",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                const normalized = Store.validateAndNormalize(merged);\n                State.set(normalized);",
    "replace": "                State.set(merged);",
},
    {
    "name": "Check 374: importJSON で validateAndNormalize を呼んで結果を捨て、マージ結果を State.set する —— 呼び出しの在否しか見ず、戻り値が State.set に渡るかを見ていなかった",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                const normalized = Store.validateAndNormalize(merged);\n                State.set(normalized);",
    "replace": "                Store.validateAndNormalize(merged);\n                State.set(merged);",
},
    {
    "name": "Check 367: インポートモードの select を二重引用符の h(\"select\" で書き、引用符つきの 'value': キーを付ける —— 一重引用符の h('select' しか読まず、二重引用符の形と引用符つきのキーは素通りしていた",
    "file": ROOT / "js" / "settings-page.js",
    "find": "h('select', { class: 'input', id: 'settingsImportMode', 'aria-label': 'インポートモード', onchange:",
    "replace": "h(\"select\", { class: 'input', 'value': settingsImportMode, id: 'settingsImportMode', 'aria-label': 'インポートモード', onchange:",
},
    {
    "name": "Check 394: UI の work の上限を 240 にし、行の後ろのコメントに古い式 (settings.work = clamp(x, 1, 180)) を残す —— 生のソースの最後の一致を層の値にしたので、コメントが本物の行を上書きしていた",
    "file": ROOT / "js" / "pomodoro-page.js",
    "find": "s.appsData.pomodoro.settings.work = clamp(parseInt(e.target.value, 10) || CONSTANTS.POMODORO_DEFAULT_SETTINGS.work, 1, 180);",
    "replace": "s.appsData.pomodoro.settings.work = clamp(parseInt(e.target.value, 10) || CONSTANTS.POMODORO_DEFAULT_SETTINGS.work, 1, 240); // was: settings.work = clamp(x, 1, 180)",
},
    {
    "name": "Check 410: TODO の入力の maxlength をコメントにする —— 生のソースを読み、コメントにした maxlength が保存側の上限と一致と数えていた",
    "file": ROOT / "js" / "apps.js",
    "find": "                        maxlength: CONSTANTS.LIMITS.TODO_TEXT,\n",
    "replace": "                        // maxlength: CONSTANTS.LIMITS.TODO_TEXT,\n",
},
    {
    "name": "Check 374: importJSON の State.set の前に、括弧の前に空白のある State.update (…) を足す —— 部分文字列 'State.update(' しか探さず、空白のある有効な呼び出しを見逃していた",
    "file": ROOT / "js" / "settings-io.js",
    "find": "                State.set(normalized);",
    "replace": "                State.update (() => merged);\n                State.set(normalized);",
},
    {
    "name": "Check 370: UI の long の入力の fallback を 15 の直書きに戻す —— state.js / store.js しか見ず、pomodoro-page.js の || 25 / || 5 / || 15 は定数を変えても取り残された",
    "file": ROOT / "js" / "pomodoro-page.js",
    "find": "|| CONSTANTS.POMODORO_DEFAULT_SETTINGS.long, 1, 120);",
    "replace": "|| 15, 1, 120);",
},
    {
    "name": "Check 370: store の既定の settings を別の値の直書き (work: 30) にする —— 今の値 (work: 25) の完全一致しか探さず、別の値の二重持ちは素通りしていた",
    "file": ROOT / "js" / "store.js",
    "find": "            settings: { ...CONSTANTS.POMODORO_DEFAULT_SETTINGS },\n",
    "replace": "            settings: { work: 30, short: 5, long: 15 },\n",
},
    {
    "name": "Check 10: checks_tooling.py の docstring の r 接頭辞を外し、\\\\s を無効なエスケープに戻す —— ast.parse は通り、3.12 の SyntaxWarning (将来の SyntaxError) を見ていなかった",
    "file": ROOT / ".github" / "scripts" / "checks_tooling.py",
    "find": "        r\"\"\"frontmatter の 1 行の値 (行の中だけを読み、引用符を外す)。",
    "replace": "        \"\"\"frontmatter の 1 行の値 (行の中だけを読み、引用符を外す)。",
},
    {
    "name": "Check 162: .gitignore の node_modules/ の規則をコメントにする —— file 全体の部分文字列で探し、コメントにした規則も在ると数えていた",
    "file": ROOT / ".gitignore",
    "find": "\nnode_modules/\n",
    "replace": "\n# node_modules/\n",
},
    {
    "name": "Check 162: .gitignore で node_modules/ の直後に否定の !node_modules/ を足す —— 後の行の否定で打ち消された規則も在ると数えていた",
    "file": ROOT / ".gitignore",
    "find": "\nnode_modules/\n",
    "replace": "\nnode_modules/\n!node_modules/\n",
},
    {
    "name": "Check 248: utf-8 の宣言の後に、属性が前に在る 2 つ目の宣言 <meta data-x=\"1\" charset=\"shift_jis\"> を足す —— <meta charset の直後しか読まず、最初の 1 つで満たされていた",
    "file": ROOT / "index.html",
    "find": "    <meta charset=\"utf-8\" />\n",
    "replace": "    <meta charset=\"utf-8\" />\n    <meta data-x=\"1\" charset=\"shift_jis\" />\n",
},
    {
    "name": "Check 248: http-equiv の Content-Type で shift_jis を宣言する —— <meta charset の形しか読まず、http-equiv の宣言は見えなかった",
    "file": ROOT / "index.html",
    "find": "    <meta charset=\"utf-8\" />\n",
    "replace": "    <meta charset=\"utf-8\" />\n    <meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\" />\n",
},
    {
    "name": "Check 144: digest の道具の対応表で real-work-claims.md の値を別の file (ai-pioneer-identity-review.md) にする —— key だけを比べ、道具が別の file の digest を書く形を見ていなかった",
    "file": ROOT / ".github" / "scripts" / "update_aio_digests.py",
    "find": "    \"docs/evidence/real-work-claims.md\": ROOT / \"docs\" / \"evidence\" / \"real-work-claims.md\",",
    "replace": "    \"docs/evidence/real-work-claims.md\": ROOT / \"docs\" / \"evidence\" / \"ai-pioneer-identity-review.md\",",
},
    {
    "name": "Check 242: </main> の後に <svg/onload=\"alert(1)\"></svg> を足す —— 開始タグの文法が属性の前に空白を要求し、/ で区切った属性 (HTML の tokenizer は区切りとして読む) を列挙から落としていた",
    "file": ROOT / "index.html",
    "find": "        </main>\n",
    "replace": "        </main><svg/onload=\"alert(1)\"></svg>\n",
},
    {
    "name": "Check 151: a11y-axe の題名を、別の spec の題名と連結で同じになる形 ('…' + '…') にする —— 最初の閉じ引用符までを題名にし、連結の題名は前半だけで比べていた",
    "file": ROOT / "e2e" / "a11y-axe.spec.js",
    "find": "test('a11y axe: open command palette has no render-neutral critical violations', async",
    "replace": "test('WCAG 1.4.3: ライトの drawer / palette / ' + 'toast に color-contrast 違反がゼロ', async",
},
    {
    "name": "Check 481: checks_behavioral.py の helper の呼び出しを re.compile(r\"//[^\\n]*\").sub(…) に戻す —— re.sub( と // が 1 行に並ぶ形しか知らず、compile してから sub する形を見逃していた",
    "file": ROOT / ".github" / "scripts" / "checks_behavioral.py",
    "find": "_src406 = strip_js_comments(_uic406.read_text(encoding=\"utf-8\"))",
    "replace": "_src406 = re.compile(r\"//[^\\n]*\").sub(\"\", _uic406.read_text(encoding=\"utf-8\"))",
},
    {
    "name": "Check 481: checks_behavioral.py の helper の呼び出しを inline flag の re.sub(r\"(?m)//.*$\", …) に戻す —— (?m) の flag が前に付く形を見逃していた",
    "file": ROOT / ".github" / "scripts" / "checks_behavioral.py",
    "find": "_src406 = strip_js_comments(_uic406.read_text(encoding=\"utf-8\"))",
    "replace": "_src406 = re.sub(r\"(?m)//.*$\", \"\", _uic406.read_text(encoding=\"utf-8\"))",
},
    {
    "name": "Check 469 (a): face (w) の唯一の _bad460.append を pass にする —— コメント `# (w)` は残るので、旧版 (コメントで実装を数える) は"
            "検査が消えても緑だった (2026-11-12・監査 #145)",
    "file": ROOT / ".github" / "scripts" / "checks_license_self_reporting.py",
    "find": "            _bad460.append(_msg460w)",
    "replace": "            pass",
    "check": CHECK,
},
    {
    "name": "Check 469 (a): face (r) の entry を docstring から消す —— 別の face の説明の中の「(r) の §B.0 語数」が残るので、旧版 (区間のどこかの (x) を"
            "宣言と数える) は宣言が満たされたまま緑だった (2026-11-12・監査 #146)",
    "file": ROOT / ".github" / "scripts" / "checks_license_self_reporting.py",
    "find": "(r) **`submission.md` の外に書かれた §B.0 の語数 ↔",
    "replace": "**`submission.md` の外に書かれた §B.0 の語数 ↔",
    "check": CHECK,
},
    {
    "name": "Check 469 (b): E10 の errata の表の行を「未着手」にする —— E10 は別の行で both を受けているので {settled, pending, both} になり、"
            "旧版 (等号で比べる) は矛盾を見逃した (2026-11-12・監査 #147)",
    "file": ROOT / "LICENSES" / "ACD-1.1-CHANGELIST.md",
    "find": "| **1.1 で閉じた**（`ACD-1.1.machine.json` の `textRedistribution`",
    "replace": "| **未着手**（`ACD-1.1.machine.json` の `textRedistribution`",
    "check": CHECK,
},
    {
    "name": "Check 463b: 申請日の 1 枚の「利益相反」の事実を「—」にする —— 旧版は空文字列だけを空と数え、字の無い事実を事実ありとして通した"
            " (2026-11-12・監査 #37)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md",
    "find": "| 利益相反 | 他者のライセンスの審査に意見したことがあるなら 1 行で開示（`REVISION-PROTOCOL.md` 規則 7）",
    "replace": "| 利益相反 | —",
    "check": CHECK,
},
    {
    "name": "Check 463b: 申請日の 1 枚の要件表の見出しを変える —— 旧版は file の全表の行を読むので、要件表を見失っても黙っていた (2026-11-12)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md",
    "find": "| 項目 | 事実（`<版>` は確定した版） |",
    "replace": "| 要件 | 事実（`<版>` は確定した版） |",
    "check": CHECK,
},
    {
    "name": "Check 473b: docs/files/LICENSES/rounds/ の mirror (AI が書く散文) に否定済みの句を訂正の印なしで置く —— 旧版は path に"
            " rounds が在れば射程から外していた (2026-11-12・監査 #47)",
    "file": ROOT / "docs" / "files" / "LICENSES" / "rounds" / "1999-2024-license-review-w3c-software-license-observed-1of7.txt.md",
    "find": "\n## What\n",
    "replace": "\n## What\n\nThe steward did not ask for it.\n",
    "check": CHECK,
},
    {
    "name": "Check 473c: REVISION-PROTOCOL.md の off-list correspondence の例外を「例外ではない」に逆転する —— 旧版は 2 語が在れば"
            "例外を述べたと数え、stub 5 件と逆の規則が並んでも緑だった (2026-11-12・監査 #43)",
    "file": ROOT / "LICENSES" / "REVISION-PROTOCOL.md",
    "find": "1. 受領全文が `rounds/` に無改変で入っている（**⚠ 第三者との private off-list correspondence は例外**",
    "replace": "1. 受領全文が `rounds/` に無改変で入っている（**⚠ 第三者との private off-list correspondence も例外ではない**",
    "check": CHECK,
},
    {
    "name": "Check 452: READY-TO-SUBMIT.md の接頭辞なしの参照を存在しない名前へ替える —— 旧版は LICENSES/ 等の接頭辞つきだけを導出し、"
            "本文の参照の大半 (接頭辞なし) を見なかった (2026-11-12・監査 #177)",
    "file": ROOT / "LICENSES" / "READY-TO-SUBMIT.md",
    "find": "`ACD-OSI-BOTTLENECKS.md` **B14**",
    "replace": "`ACD-OSI-BOTTLENECK.md` **B14**",
    "check": CHECK,
},
    {
    "name": "Check 460 (h): docs/files/LICENSES/rounds/ の mirror にドシエの規模の数字を置く —— 旧版は mirror の最上段 (glob) だけを"
            "読み、rounds/ の mirror を見なかった (2026-11-12・監査 #133)",
    "file": ROOT / "docs" / "files" / "LICENSES" / "rounds" / "1999-2024-license-review-w3c-software-license-observed-2of7.txt.md",
    "find": "\n## What\n",
    "replace": "\n## What\n\n不利な事実 144 件を数えた。\n",
    "check": CHECK,
},
    {
    "name": "Check 460 (r): mirror の §B.0 と並ぶ語数から日付を外す —— 旧版は docs/files/LICENSES/ の mirror を読まなかった"
            " (2026-11-12・監査 #138)",
    "file": ROOT / "docs" / "files" / "LICENSES" / "rounds" / "2026-08-26-license-discuss-sent.txt.md",
    "find": "だが 2026-08-26 に送ったのは 5,778 語で、",
    "replace": "だが送ったのは 5,778 語で、",
    "check": CHECK,
},
    {
    "name": "Check 460 (s): file-size-budget.md に Check 463 の項目数を古い値で書く —— 旧版は LICENSES/ だけを読み、"
            "docs/architecture/ の「10 項目」(実装 16) を見なかった (2026-11-12・監査 #136)",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "Check 463（送る文面が OSI の要求項目を含む・項目数は Check 463 の OK 行）",
    "replace": "Check 463（送る文面が OSI の要求 10 項目を含む）",
    "check": CHECK,
},
    {
    "name": "Check 460 (w): 質問集の mirror が名前を書かずに述べる問数を変える —— 旧版は QUESTIONS-FOR-COUNSEL の語を持つ行だけを"
            "読み、mirror 自身の「尋ねたい 9 問」を読まなかった (2026-11-12・監査 #135)",
    "file": ROOT / "docs" / "files" / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md.md",
    "find": "尋ねたい 10 問を、",
    "replace": "尋ねたい 9 問を、",
    "check": CHECK,
},
    {
    "name": "Check 460 (w): 質問集を名指す行に「全8問」と書く —— 旧版は数の前に \\b を要求し、全 と 8 がどちらも語の文字なので"
            "数えなかった (2026-11-12・監査 #135)",
    "file": ROOT / "docs" / "files" / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md.md",
    "find": "**ACD を読む弁護士に尋ねたい 10 問を、",
    "replace": "**ACD を読む弁護士に尋ねたい `QUESTIONS-FOR-COUNSEL`（全8問）を、",
    "check": CHECK,
},
    {
    "name": "Check 468r: §4.1 に「いまの状態」の語を足す (today) —— 後で偽になる文を作用の条に書く T54 の型 (2026-11-12・1.5 の書き直しで §10.1 → §4.1)",
    "file": CURRENT_DRAFT,
    "find": "terminates or narrows, under this Dedication, for any reason",
    "replace": "terminates or narrows, under this Dedication today, for any reason",
    "check": CHECK,
},
    {
    "name": "Check 468r: §5.3 の除外の句を書き換える —— 句で持つ除外が条から消えたら、読み直しの合図として RED (2026-11-12・1.5 の書き直しで §6.4 → §5.3)",
    "file": CURRENT_DRAFT,
    # 2026-12-10: 議題 108 の T170 (ii) で 5.3 の除外の句が消える (免除の行も消す) ので、残る 4.2 の除外の句へ移した (同じ趣旨)
    "find": "of anything. So far as the law",  # 1 行の中 (句は折り返しをまたぐので、句全体に当てると 2 行を繋いで 468l も鳴る)
    "replace": "of anything. As far as the law",
    "check": CHECK,
},
    {
    "name": "Check 472n: 申請日の 1 枚が引く草案の句 (§5.2 の \"that the Dedicator itself makes or makes available\") を草案から消す —— "
    # 2026-11-24 (fc・ライセンスの mutation 256 件の全数の当て直しで MISSED): 1.4 の確定と提出対象の切り替えで前提が外れたので付け替えた
            "旧版の manifest は本文で確かめた引用の hash も残すので、草案が句を失っても引用を解決し続けた (2026-11-12)",
    # 2026-12-23 (ドシエ・#12396): 親の §1c を 1 字も変えずに分冊 -CASE へ移したので、錨の在る冊へ付け替えた (的の Check は分冊も読む)
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-CASE.md",
    "find": "*\"that the Dedicator itself makes or makes available\"*",
    "replace": "*\"that the Dedicator itself makes or distributes\"*",
    "check": CHECK,
},
    {
    "name": "Check 453: ドシエの .md (ACD-1.0.comparison.md) を、いまの sha256 のまま FREEZE-DATA に足す —— 旧版は ACD-<版>.<英字> の形を"
            "全部通し、正しい手順で直せない file を増やせた (2026-11-12・監査 #182。その file が後で変わると旧版も sha の不一致で赤くなる)",
    "file": ROOT / "LICENSES" / "FROZEN.md",
    "find": "b90a388803a628bf382455ac6350adf8d9e58fe7f381ae10155bd42c0b129e25  LICENSES/ACD-1.3.machine.json\n",
    "replace": "b90a388803a628bf382455ac6350adf8d9e58fe7f381ae10155bd42c0b129e25  LICENSES/ACD-1.3.machine.json\n581b22e37add8a3c7138bca22c534f38e1bb218aa4c4a322df09fb3d3c295e5d  LICENSES/ACD-1.0.comparison.md\n",
    "check": CHECK,
},
    {
    "name": "Check 450: 規範層の「権威テキスト」の「テ」を Cyrillic Supplement の字 (U+0501) へ —— 旧版は 1 スクリプト 1 ブロックで、"
            "主ブロックの外の字 (U+0501 / U+FE8D / U+FFA1) は日本語の語の中でも通った (2026-11-12・監査 #198)",
    "file": ROOT / "docs" / "architecture" / "repository-maintainability-map.md",
    "find": "\u6a29\u5a01\u30c6\u30ad\u30b9\u30c8",
    "replace": "\u6a29\u5a01\u0501\u30ad\u30b9\u30c8",
    "check": CHECK,
},
    {
    "name": "Check 468g: §4.2 の \"You need not\" を \"You will not\" にする —— You を主語にした will は義務に読まれうるが、旧版の型 (shall / must / You agree …) には無かった (1.5 の書き直しで §10.2 → §4.2)",
    "file": CURRENT_DRAFT,
    "find": "  4.2  In particular, You need not know of or accept this Dedication, give",
    "replace": "  4.2  In particular, You will not know of or accept this Dedication, give",
    "check": CHECK,
},
    {
    "name": "Check 471 (d): CHANGELIST の SELF-AUDIT の節の参照を存在しない §3zz にする —— 旧版は節番号の末尾の英字を 1 文字まで"
            "しか読まず、§3zz を参照として拾わずに黙って通した (2026-11-12・SELF-AUDIT が 3a〜3z を使い切った)",
    "file": ROOT / "LICENSES" / "ACD-1.4-CHANGELIST.md",
    "find": "errata ではなく `ACD-1.1-SELF-AUDIT.md` §3z に記録した | −2",
    "replace": "errata ではなく `ACD-1.1-SELF-AUDIT.md` §3zz に記録した | −2",
    "check": CHECK,
},
    {
    "name": "Check 105: map から Check 7 の行を消す (7b / 7c の枝番の行は残る) —— 旧版は枝番を整数に丸めて集合を作り、7 の行が"
            "消えても集合が変わらず緑だった (2026-11-12・監査 #12)",
    "file": ROOT / "docs" / "architecture" / "check-repository-consistency-map.md",
    "find": "| 7 | index.html の CSP メタが inline suppressor スクリプトより前にある | BLOCKING |\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 105: Check 99 の check 呼び出しを消して見出しのコメントだけの区間にする —— 旧版は `# ── N.` の見出しがあれば"
            "実装と数え、Check 99 が何も検査しなくなっても 45 / 70 / 105 は 499 のまま緑だった (2026-11-12・監査 #13)",
    "file": ROOT / ".github" / "scripts" / "checks_docs_mirror.py",
    "find": "    check(\n        _inventory99.exists() and _template99.exists(),\n        \"Check 99: docs/files/README.md (inventory) と _template.md (5-軸 template) が両方存在\",\n        f\"Check 99: missing — README.md={_inventory99.exists()}, _template.md={_template99.exists()}\",\n    )\n",
    "replace": "    pass\n",
    "check": CHECK,
},
    {
    "name": "Check 22: Session Record #34 の見出しを #33 に打ち直す —— 旧版は <= で比べ、#33 が 2 つ・#34 が無いまま昇順として"
            "通った (2026-11-12・監査 #188)",
    "file": ROOT / "AI2AI.md",
    "find": "## [HANDOFF] Session Record #34",
    "replace": "## [HANDOFF] Session Record #33",
    "check": CHECK,
},
    {
    "name": "Check 468a: ドシエが草案として引く逐語を草案に無い語へ変える (any similar right → any different right) —— 旧版は"
            " errata の「N.M draft」しか見ず、ドシエの他の面の注記が後の試作で古くなっても黙っていた (2026-11-12・portfolio-00 の提案)。"
            "2026-11-26: FAQ の書き直しで anchor の文が過去形 (「だった」) の段に入り、468a の過去の形の除外に掛かって SURVIVED になったので、"
            "過去形の印の無い引用 (jurisdictions の 1.4 草案の訳文の条) へ移した。2026-11-30: 同段を現行法に即して言い換えたため、同じ文書の草案の「any similar right」の引用へ移した (草案として名指す引用の照合という対象は同じ)。"
            "2026-12-04: 1.5 の確定でドシエがその引用の前置きを「1.5 草案」→「ACD-1.5」へ直し、468a の照らしの外へ出て SURVIVED (anchor は残る型)。"
            "468a が「N.M 草案」として照らす FAQ-2 の 1.4 の逐語 (11-24 に MISSED だった当の引用) へ移した。"
            "同日の週次 probe (run 47279204483) で SURVIVED —— FAQ-2 の当の行は「*前の版*:」の段で 468a の過去の形の除外に掛かる。"
            "手で当てたときの「捕まえた」は Check 362 の文の中の mutation の名を数えた取り違えだった。468a が実際に鳴ることを main で当てて確かめた "
            "OSI-APPROVAL-PLAN の 1.4 の逐語へ移した",
    "file": ROOT / "LICENSES" / "OSI-APPROVAL-PLAN.md",
    "find": "to any material in which they hold or may hold rights",
    "replace": "to any material in which they hold or may hold duties",
    "check": CHECK,
},
    {
    "name": "Check 460 (x): B3 の見出しが述べる「いまの草案の題名からの語数」の先頭に 1 を足す —— 草案の長さを述べる外向きの行は、"
            "SUBMISSION-MATERIALS が「Check 468 が照合する」と書いていたのに誰も見ていなかった (2026-11-15)。anchor に数を含めないのは、"
            "草案を動かすたびに anchor が外れないため。anchor に開き括弧を含めないのは (2026-12-23・機械層 b4c023・本文の予行 rh1223m)、"
            "確定の後に直前の版の句が括弧の先頭に来るとは限らないため —— 並びに依らず、句が在れば当たる",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": f"**確定した ACD-{PREVIOUS_VER} は題名から ",
    "replace": f"**確定した ACD-{PREVIOUS_VER} は題名から 1",
    "check": CHECK,
},
    {
    "name": "Check 498 (h): READ-THREADS.txt から読了の行を 1 つ消す —— AS-OF の 3 つの数は和が合ったまま残り、旧版 (同じ文の中の"
            "算術だけ) は読了の一覧と AS-OF の食い違いを見なかった (2026-11-15・2f が気付き 50 が提案)",
    "file": ROOT / "LICENSES" / "READ-THREADS.txt",
    "find": "1999-04-24\tAPSL 1.1 certification...\t1999-04-26T03:29Z\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 498 (h): 2010 年以後に始まった会話の行を READ-THREADS.txt (2009 年まで) にも置く —— 読了の集合も件数も変わらない"
            "ので、年の照合が無ければ通り、record_read の重複の照合 (書く file の中だけ) もすり抜ける (2026-11-16・年で 2 つに分けたとき)",
    "file": ROOT / "LICENSES" / "READ-THREADS.txt",
    "find": "2009-12-08\tOKL4 license\t2009-12-19T12:20Z\n",
    "replace": "2009-12-08\tOKL4 license\t2009-12-19T12:20Z\n2010-01-19\tmove licenses to voluntarily retired list?\n",
    "check": CHECK,
},
    {
    "name": "Check 498 (h): 2010 年以後に始まった候補の会話の行を THREAD-CANDIDATES.txt (2009 年まで) にも置く —— 候補の集合も件数も"
            "変わらないので、年の照合が無ければ通る (2026-11-16・候補の一覧も年で分けたとき・50 の勧め)",
    "file": ROOT / "LICENSES" / "THREAD-CANDIDATES.txt",
    "find": "2009-12-08\tOKL4 license\n",
    "replace": "2009-12-08\tOKL4 license\n2010-01-19\tmove licenses to voluntarily retired list?\n",
    "check": CHECK,
},
    {
    "name": "Check 468d: 草案の §6 の \"makes no Reservation\" を \"makes a Reservation\" へ —— gap を担う条の中身が消える。468d に"
            "登録の mutation が 1 つも無かった (2026-11-16・目印を _lib_draft_markers へ移したときに気付いた)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "makes no Reservation",
    "replace": "makes a Reservation",
    "check": CHECK,
},
    {
    "name": "Check 468ab: 草案の §4.3 の \"Section 4.3 does not permit\" を \"This Section does not permit\" へ戻す (議題 123 の T427 で 4.3 が *permits no person* になったので錨を当て直した・2026-12-17) —— 小項の中の \"this Section\" は §4 か §4.3 かで割れる (T84〜T88 で 5 → 0 にした型・2026-11-16・1.5 の書き直しで §8.4 → §4.3)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "Section 4.3 permits no person to impose what",
    "replace": "This Section permits no person to impose what",
    "check": CHECK,
},
    {
    "name": "Check 468ab: 草案の §8.2 の例外の列から 2.5 を外す —— §2.5 の約束 (権利を主張しない) の違反まで §8.2 が免責する形に戻る (T88 で閉じた問い 9 (a) の型・2026-11-16・1.5 の書き直しで §14.2 → §8.2)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    # 議題 90 (2026-12-06・8.2(c) に授権・助力と 5.1・3.1 の肢)。2026-12-10: 議題 108 の T308 が列の末に 5.6 を足すので、前後で残る頭へ
    "find": "in breach of Section 2.5, 5.1, 5.2,",
    "replace": "in breach of Section 5.1, 5.2,",
    "check": CHECK,
},
    {
    "name": "Check 468ac: 一意に定める台帳の最初の「一意」の行の分類の欄を太字にする —— ROW19 に合わず台帳が数えなくなる形 (2026-11-19・50 が "
            "「**試作 T112 で入った**」で開いている試作 3 が 0 に見えたのを見つけた型)",
    "file": UNIQUE_READING,
    "find": " | 一意 | 根拠: ",
    "replace": " | **一意** | 根拠: ",
    "first_occurrence": True,
    "check": CHECK,
},
    {
    "name": "Check 468 (定義語): §10.5 が定義する語を \"The Stewardship\" に変える —— 定義だけが残り、本文はどこもその語を使わない。語を外す試作が続く中で、使い先の無い定義を誰も見ていなかった (2026-11-15)",
    "file": CURRENT_DRAFT,
    "find": "\"The Steward\" means the person",
    "replace": "\"The Stewardship\" means the person",
    "check": CHECK,
},
    {
    "name": "Check 474 (474c): 提出の材料の §2 の表で #322 の直後の印を [CLOSED] にする —— register の状態と食い違う。#326 の行は "
            "register が [CLOSED] になった後も数時間古いまま残った (2026-11-15・50 の提案)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-OBJECTIONS.md",  # §2 の表は 2026-11-29 に分冊へ移した (7f・PR 4446)
    "find": "（#322・**[EXTERNAL]**）",
    "replace": "（#322・**[CLOSED]**）",
    "check": CHECK,
},
    {
    "name": "Check 459c: review-readings-2 の reachable-via を消す —— 審査者向けの続きの冊が英語の入口 (REVIEWERS.md) から辿れなくなる。"
            "459 は README の索引しか見ず、QUESTIONS-FOR-PRACTITIONERS.md は入口から辿れなかった (2026-11-15・50 の提案)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings-2.md",
    "find": "reachable-via: ACD-1.0.review-readings.md\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 468 (§0d): 材料 §0d の表の「§8.1 は *\"derived from\"*」を *\"resulting from\"* にする —— §8.1 にその語は無い。表の行は"
            "草案の状態を前提にしているのに、草案が変わっても何も鳴らなかった (2026-11-15・50 の提案)",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md",
    "find": "§8.1 は *\"derived from\"*",
    "replace": "§8.1 は *\"resulting from\"*",
    "check": CHECK,
},
    {
    "name": "Check 472n: QUESTIONS-FOR-PRACTITIONERS の草案の引用の 1 語を変える (automated → automatic) —— 英語で実務家に問う文書は"
            "入口の面に入っておらず、草案の引用を変えてもどの Check も鳴らなかった (2026-11-15)",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-PRACTITIONERS.md",
    "find": "any automated processing of the Work",
    "replace": "any automatic processing of the Work",
    "check": CHECK,
},
    {
    "name": "Check 500: review-readings-2 の §1.241 の見出しを §1.240 に変える —— 帯を越えて同じ番号を 2 人が使うと、"
            "名を添えない「§1.N」の引用が解決しない (2026-11-15・5 人で未読を読む日)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings-2.md",
    "find": "\n## 1.241 ",
    "replace": "\n## 1.240 ",
    "check": CHECK,
},
    {
    "name": "Check 501: review-readings-6 に反映の欄の無い節を足す —— 読んだ節がどこへ効いたかを書かないまま、"
            "未反映で本申請へ進める形 (オーナーの前提・2026-11-15)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings-6.md",
    "find": "で読了だけを記録する。\n",
    "replace": "で読了だけを記録する。\n\n## 1.499 反映の欄の無い節\n\n本文だけを書いた。\n",
    "check": CHECK,
},

    {
    "name": "Check 501b: REFLECTION-BACKFILL の行の番号を実在しない節へ変える —— 表の行が見出しと 1 対 1 でないまま、"
            "古い節を反映済みと数える形 (提出のゲート 6c・2026-11-15)",
    "file": ROOT / "LICENSES" / "REFLECTION-BACKFILL.md",
    "find": "\n| 1.179 | ",
    "replace": "\n| 1.1799 | ",
    "check": CHECK,
},
    {
    "name": "Check 501b: 床 (70) の下の節の行き先から文書の名を外す —— 「§1.45」だけでは comparison の §1.45 とも読め、"
            "別の文書の同じ番号で照合が偽の緑になる (2026-11-15・30 の指摘)",
    # 2026-12-23 (ドシエ・#12396): 親の §1c を 1 字も変えずに分冊 -CASE へ移したので、錨の在る冊へ付け替えた (的の Check は分冊も読む)
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-CASE.md",
    "find": "（`review-precedents.md` §1.45）",
    "replace": "（§1.45）",
    "check": CHECK,
},
    {
    "name": "Check 501b: 表の番号のセルを読めない形にする —— 形の合わない行を黙って飛ばすと、書いた人は表に足したつもりで"
            "照合だけ外れる (2026-11-15・50 の #3251 の 42 行)",
    "file": ROOT / "LICENSES" / "REFLECTION-BACKFILL.md",
    "find": "\n| `ACD-1.0.review-precedents.md` 1.45 | ",
    "replace": "\n| review_precedents 1.45 | ",
    "check": CHECK,
},
    {
    "name": "Check 451g: 確定の道具の textRedistribution の注を「ACD- を含む」から「ACD- で始まる」へ変える —— 草案の §10.5 は "
            "contains と書くので、確定すると記述子が本文より狭い制限を述べる (errata E10 の型・2026-11-16。2026-12-22: 注は "
            "_lib_freeze_scope.py へ移り、確定の道具は import して同じ名で持つ)",
    "file": ROOT / ".github" / "scripts" / "_lib_freeze_scope.py",
    "find": "or an identifier that contains",
    "replace": "or an identifier that begins with",
    "check": CHECK,
},
    {
    "name": "Check 470: UNIQUE-READING の §11.4 の行の「1.4 草案の §1.4（1.0 の §1.3）の」から条の番号を外す —— 作業文書にファイル名の版の"
            "地図を当てた後も、条を名指さない帰属は RED (2026-11-20・2f の案の対照)",
    "file": ROOT / "LICENSES" / "ACD-1.4-UNIQUE-READING.md",
    "find": "根拠: 1.4 草案の §1.4（1.0 の §1.3）の \"this Dedication operates severally as to each\"",
    "replace": "根拠: 1.4 草案の \"this Dedication operates severally as to each\"",
    "check": CHECK,
},
    {
    "name": "Check 468ab: 草案の §9.2 の条件を「If it cannot be reformed or enforced」にする (T126 の前と同じ割れ) —— 否定が or の並びに掛かり、片方だけの場面が文から外れる型 (2026-11-20・1c の 4 巡目)",
    "file": ROOT / "LICENSES" / f"ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",
    "find": "If it cannot be reformed, it is",
    "replace": "If it cannot be reformed or enforced, it is",
    "check": CHECK,
},

    {
    "name": "Check 473d: 17 U.S.C. §1201 の写しの逐語の片の shall を may に変える —— 置いた後に本文を直すと、§18 の行が引いた逐語が "
            "いつの文かを確かめられなくなる (2026-11-20)",
    "file": ROOT / "LICENSES" / "rounds" / "2026-11-19-us-17-usc-203-1201-snapshot.txt",
    "find": "No person shall circumvent a technological measure",
    "replace": "No person may circumvent a technological measure",
    "check": CHECK,
},
    {
    "name": "Check 468ad: 一意に定める台帳の最初の「一意」の行を「試作 T999 で入った」にする —— CHANGELIST に名の無い試作を台帳が"
            "「本文に入った」と言う形 (2026-11-20)",
    "file": UNIQUE_READING,
    "find": " | 一意 | 根拠: ",
    "replace": " | 試作 T999 で入った | 根拠: ",
    "first_occurrence": True,
    "check": CHECK,
},
    {
    "name": "Check 467d: LICENSES/README.md の「次版に反映するものの集約点」の行を同じ表の中で 2 行に重ねる —— 重なった行は数を揃える"
            "道具にも Check にも別の場所と数えられる (2026-11-20・50: SUBMISSION-MATERIALS の「| 長さ |」が T77 から 2 行だった)",
    "file": ROOT / "LICENSES" / "README.md",
    "find": f"| **次版に反映するものの集約点（{CURRENT_DRAFT_VER}）** | [`ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md`](ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md) |\n",
    "replace": f"| **次版に反映するものの集約点（{CURRENT_DRAFT_VER}）** | [`ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md`](ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md) |\n"
               f"| **次版に反映するものの集約点（{CURRENT_DRAFT_VER}）** | [`ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md`](ACD-{CURRENT_DRAFT_VER}-CHANGELIST.md) |\n",
    "check": CHECK,
},
    {
    "name": "Check 502: 作業中の草案の冒頭から状態の箇条「It has not been posted to any list.」を消す —— 投稿の状態を何も述べない草案 "
            "(2026-11-23: 1.4 の確定で、CHANGES-ACD-1.4.txt を打っていた旧 entry が的を外したので、版に依らない CURRENT_DRAFT へ移した)",
    "file": CURRENT_DRAFT,
    "find": "    * It has not been posted to any list.\n",
    "replace": "",
},
    {
    "name": "Check 465: 1999〜2012 年の分冊の行の日付を 2022 年にする —— 帯の外の行は、日付で分冊を選ぶ読者にも差し込む道具にも "
            "見つからない (2026-11-23・在庫表を年の帯ごとの分冊へ移した)",
    "file": ROOT / "LICENSES" / "rounds" / "INVENTORY-1999-2012.md",
    "find": "\n| 2002〜2005 | ",
    "replace": "\n| 2022〜2025 | ",
},
    {
    "name": "Check 498 (h2): 候補の一覧の census の定義の指紋を別の値にする —— 決める側の照合を変えて一覧を作り直さないと、"
            "gate_6c と (h) が古い定義の一覧で「未読 0」を返す (2026-11-23・照合の漏れで候補が 19 本増えた)",
    "file": ROOT / "LICENSES" / "THREAD-CANDIDATES.txt",
    "find": "# census-definition: ",
    "replace": "# census-definition: 0",
},
    {
    "name": "Check 413: runbook §9 の追跡ファイルの行に絶対値を戻す —— 5 人が並行して file を足すと merge のたびに数がずれ、"
            "PR どうしが衝突して workflow が起動しなかった (2026-11-23 に数を外した)",
    "file": ROOT / "docs" / "architecture" / "total-check-runbook.md",
    "find": "| 追跡ファイル総数 | **数は書かない**",
    "replace": "| 追跡ファイル総数 | **2330**",
},

    {
    "name": "Check 470b: 逐条の §8.4 の行が引く 1.4 §8.3 第 2 文から *as to those acts* を落とし、T99 より前の文を「いまの文」として引く形に"
            "戻す (2026-11-23 に 470b を足したとき main に在った 1 件)",
    "file": ROOT / "LICENSES" / "ACD-1.4.clause-reference-2.md",  # 2026-11-23 に改名 (合議の小議題)・2026-12-30 に §8 を -2 へ移した
    "find": "*\"Nothing in this Dedication, as to those acts, reserves, preserves, or leaves unaffected any patent claim they reach.\"*（*as to those acts* は T99 で入った）",
    "replace": "*\"Nothing in this Dedication reserves, preserves, or leaves unaffected any patent claim they reach.\"*",
},
    {
    "name": "Check 453c: FROZEN.md に、届いた日 (12 月) と公開アーカイブの URL の月 (11 月) が合わない投稿の記録を足す —— 凍結済みの版を"
            "出す日の段 6b は submission_gate.py がこの記録から 30 日を数えるので、形の誤りが提出の日まで見えない (2026-11-23)",
    "file": ROOT / "LICENSES" / "FROZEN.md",
    "find": "<!-- VENUE-DATA: license-discuss -->",
    "replace": "<!-- VENUE-DATA: license-discuss -->\n<!-- POSTED-VERSION: ACD-1.4 2026-12-01 "
               "https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-November/000001.html -->",
},
    {
    "name": "Check 472p: 添付の本文の欄の語数を 1 つずらす —— 欄の値が再現のコマンドの出力でなくなる (2026-11-23・議題 4)",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission.md",
    "find": " lines, 5,879 words, SHA-256 `",
    "replace": " lines, 5,878 words, SHA-256 `",
},
    {
    "name": "Check 453d: 入口の凍結の段の「pins the SHA-256 of <N> files」の数の語を 1 つずらす —— 確定の道具は数の語だけを置換し、"
            "1.4 の確定で列挙と食い違った (2026-11-23)。数の語の後に \"files\" が続く形に anchor し、数そのものには anchor しない",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "pins the SHA-256 of ",
    "replace": "pins the SHA-256 of one ",
},
    {
    "name": "Check 498 (l): redline を数えた文 (against #331) の条の数の先頭に 1 を足す —— make_redline を直して redline を作り直すと数が動く"
            "のに、文は手で書いた数のまま残る (2026-11-23・cd の依頼)",
    "file": ROOT / "LICENSES" / "ACD-1.0.against-2.md",
    "find": "Counted on `REDLINE-1.0-TO-1.4.txt`: of ACD-1.4's ",
    "replace": "Counted on `REDLINE-1.0-TO-1.4.txt`: of ACD-1.4's 1",
},
    {
    "name": "Check 503: 日本語の行 (逆側の無い最初の B) に「逆側」を足し、英語の行に \"Other side:\" の句が無いままにする —— 日本語の行に逆側を足しても"
            "英語の行が片側のまま黙ってずれた (B1・2026-11-23 の議題 7)。英語の句の書き方に依らない目印",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": f"| **{NO_OTHER_SIDE}** | ",
    "replace": f"| **{NO_OTHER_SIDE}** | **逆側**: ",
},

    {
    "name": "Check 503: B6 の \"Other side:\" の句を残して中身を「—」にする —— 句が在るまま無効にする退行 (安全網の規律 (4)・d7 の条件)",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": "no rename Other side: all 58 licence names",
    "replace": "no rename Other side: — | all 58 licence names",
},
    {
    "name": "Check 470c: 採用者の入口に、1.3 にだけ在る §1.3 の文を版を名乗らずに現在形で引く —— 提出対象を 1.4 へ切り替えた後の against #110 の型 (cd・5e)",
    "file": ROOT / "LICENSES" / "ADOPTING.md",
    "find": "## What nobody can tell you yet\n",
    "replace": "## What nobody can tell you yet\n\nThe Work is the material to which *\"the Dedicator has applied this Dedication, in whole\"*.\n",
},
    {
    "name": "Check 479e: archive7 の mutation の file を作業中の版の名の literal にする —— 確定の日に Check は次版を読むのに mutation は"
            "前の版を打ち続け、find が残るので 362 は黙る (11-24 の全数の当て直しの 7 件と同じ型)",
    "file": ROOT / ".github" / "scripts" / "mutation_samples_archive7.py",
    "find": '    "file": CURRENT_DRAFT,\n    "find": "terminates or narrows, under this Dedication, for any reason",',
    "replace": (f'    "file": ROOT / "LICENSES" / "ACD-{CURRENT_DRAFT_VER}-DRAFT.txt",\n'
                '    "find": "terminates or narrows, under this Dedication, for any reason",'),
},
    {
    "name": "Check 436: Claude2Claude の「（承認は要らない）」を「（承認待ち）」へ —— 禁句の列に「承認待ち」が無く、11-12 の監査まで素通りした",
    "file": ROOT / "Claude2Claude.md",
    "find": "に当たる反証を先に記録する（承認は要らない）",
    "replace": "に当たる反証を先に記録する（承認待ち）",
    "check": CHECK,
},
    {
    "name": "Check 436b: AI2AI の「横井雄太の依頼により」を「横井雄太の指示により」へ —— 呼び名の列に本人の名が無く、規範層に残っていた",
    "file": ROOT / "AI2AI.md",
    "find": "横井雄太の依頼により実行",
    "replace": "横井雄太の指示により実行",
    "check": CHECK,
},
    {
    "name": "Check 472q: 入口の frontmatter の clause-numbers を 1.0 にする —— 番号が在って中身が別の条を 472 は見ないので、条番号の版の名乗りが"
            "提出対象と違うまま通ると、審査者を別の条へ送る (2026-11-24・議題 25)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": f"clause-numbers: {SUBMISSION_TARGET}",
    "replace": "clause-numbers: ACD-1.0",
    "check": CHECK,
},

    {
    "name": "Check 505: 2025-10 の Chestek 氏を「委員長」と書く —— 元委員長の発言が、決める側の長の発言として重く読まれる (2026-11-25・議題 33)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings-6.md",
    "find": "Pamela Chestek 氏 2025-10-16（委員・元委員長・PUWL",
    "replace": "Pamela Chestek 氏 2025-10-16（委員長・PUWL",
    "check": CHECK,
},
    {
    "name": "Check 470c: 法律家への問いが 1.3 の文を 2 行にまたいで引く段落から、版の名乗り \"(in ACD-1.3)\" を消す —— 1 行ずつ探す旧版はこの引用を見ていなかった (2026-11-27)",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md",
    "find": "claims (in ACD-1.3) infringed by Computational Use",
    "replace": "claims infringed by Computational Use",
    "check": CHECK,
},
    {
    "name": "Check 470b: 入口が 1.4 §1.7 として引く 2 行にまたがる逐語を、確定前の草案の語へ戻す —— 1 行ずつ探す旧版は行またぎを見ず、#4273 の欠陥を緑で通した (2026-11-27)",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "or other\ndata that results from that processing\"*",
    "replace": "or other\ndata, in each case resulting from that processing\"*",
    "check": CHECK,
},
    {
    "name": "Check 505: 英語の入口の記録で、委員長の任期の後の日付に \"as chair\" を付ける —— 英語の形は日本語の形より先に審査者が読む (2026-11-26)",
    "file": ROOT / "LICENSES" / "REVIEWERS-RECORD.md",
    "find": "Pamela Chestek as chair, 2024-12-18:",
    "replace": "Pamela Chestek as chair, 2025-12-18:",
    "check": CHECK,
},
    {
    "name": "Check 470b: 外向きの文書の型を何にも当たらない名へ変える —— FAQ の改名で古い型が空になり、FAQ が対象から黙って外れた (2026-11-26)",
    "file": ROOT / ".github" / "scripts" / "checks_license_quotation.py",
    "find": '"ACD-1.*.clause-reference*.md", "FAQ*.md",',
    "replace": '"ACD-1.*.clause-reference*.md", "ACD-1.0.faq*.md",',
    "check": CHECK,
},
    {
    "name": "Check 505: 委員会ができる前 (2002) の Nelson 氏を「委員長」と書く —— 2002 年の承認の窓口の発言が、委員長の報告として重く読まれる (2026-11-27)",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-readings.md",
    "find": "Russell Nelson 氏（承認の窓口）2002-08-02",
    "replace": "Russell Nelson 氏（委員長）2002-08-02",
    "check": CHECK,
},

    {
    "name": "Check 506: 法律家への問いの判例 (Mission Product Holdings v. Tempnology) の段落から、rounds/ の写しの path を消す —— 記憶で書いた判例と区別がつかなくなる (2026-11-29・議題 39)",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL-LAW.md",  # 問い 8 の米国の段は 2026-11-30 に法の側の分冊へ移った (72・PR 72/qfc-law-split)
    "find": "rounds/2026-11-16-us-bankruptcy-tempnology-and-365n-snapshot.txt",
    "replace": "the bankruptcy snapshot",
    "check": CHECK,
},
    {
    "name": "Check 506: FAQ の根拠の無い段落に日本語の判例の形 (知財高裁 令和5年) を足す —— 外からの PR が出典の無い判例を足した型 (#4325・7f) を、日本語の引き方でも止める (2026-11-29・議題 39)",
    "file": ROOT / "LICENSES" / "FAQ.md",
    "find": "職務著作や譲渡で雇用主が持つ権利は、あなた自身の適用だけでは与えられない",
    "replace": "職務著作や譲渡で雇用主が持つ権利は（知財高裁 令和5年の判決のとおり）、あなた自身の適用だけでは与えられない",
    "check": CHECK,
},
    {
    "name": "Check 507: reland の表の衝突の行ごとの 3-way を外す —— main と PR が同じ塊の別々の行を変えると、PR 側の古い行まで足して行が 2 つずつになる (2026-11-29・#4367 の載せ直しで B1〜B3 が二重になった)",
    "file": ROOT / ".github" / "scripts" / "safe_merge.py",
    "find": "if bl and len(o) == len(bl) == len(t):",
    "replace": "if False and bl and len(o) == len(bl) == len(t):",
    "check": CHECK,
},
    {
    "name": "Check 506: QFC の Vorschaubilder I（I ZR 69/08）の段から写しの在りか（rounds/ の path）を消す —— BGH の前置きの無い"
            "事件番号も判例として拾うので RED になるはず。それまでの 506 は ZR の番号を「BGH」の後ろでしか拾わず、仏の破毀院の番号"
            "（n° 05-19.294）・EU の C-30/14 も拾わなかった (2026-11-29・72 の依頼・閉じた PR 4433)。2026-11-30 に判決を読んで写しを置いたので、消す句を「未読」の明示から写しの在りかへ替えた（7f）",
    "file": ROOT / "LICENSES" / "QUESTIONS-FOR-COUNSEL.md",
    "find": "(I ZR 69/08, *Vorschaubilder I*; read on 2026-11-30 from a publisher's PDF of the full judgment, passages in `rounds/2026-11-30-de-bgh-i-zr-69-08-vorschaubilder-einwilligung-snapshot.txt`: the consent gives the person consented to no right of any kind, needs no declaration of intent aimed at that effect, and in that case was read as addressed to an indefinite circle of persons)",
    "replace": "(I ZR 69/08, *Vorschaubilder I*)",
    "check": CHECK,
},
    {
    "name": "Check 474 (474c): 分冊 SUBMISSION-MATERIALS-OBJECTIONS.md の §2 の見出しを変える —— 474c が読む §2 は元の冊の見出しだけ"
            "（表の無い段落）になり、表の #N が 0 件。0 件を RED にする枝 (2026-11-29・7f の問い) が無ければ緑のまま通っていた形",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-OBJECTIONS.md",
    "find": "## 2. 先に自分から名指すと良い反論（審査者が見つける前に）",
    "replace": "## 2. 先に名指すと良い反論（審査者が見つける前に）",
    "check": CHECK,
},
    {
    "name": "Check 470d: 外向きの面の一覧 _OUTWARD470B から QUESTION-INDEX.md を外す —— 冒頭で clause-numbers を宣言する文書が引用の照合の外に"
            "出るので RED になるはず (2026-11-30・PR 4575 の前は実際にこの形で、別の AI の PR 27 本が直しに来るまで見えなかった)",
    "file": ROOT / ".github" / "scripts" / "checks_license_quotation.py",
    "find": '"READY-TO-SUBMIT.md", "QUESTION-INDEX.md",',
    "replace": '"READY-TO-SUBMIT.md",',
    "check": CHECK,
},

    {
    "name": "Check 470b: errata の E67 の引用の前の「1.4 draft as adopted on 2026-11-08」の日付を外す —— 引用はその日の 1.4 草案にだけ在り、"
            "どの凍結した版にも逐語で無いので RED になるはず。日付つきの草案の名乗りの例外 (議題 43・#4618) が、日付の無い「1.4 draft」まで通すほど"
            "広くないことを見る (2026-11-30)",
    "file": ROOT / "LICENSES" / "ACD-1.0.errata-2.md",
    "find": '**1.4 draft as adopted on 2026-11-08: *"Section 5 does not reach',
    "replace": '**1.4 draft: *"Section 5 does not reach',
    "check": CHECK,
},
    {
    "name": "Check 470c: errata の E23 の行から「1.2 草案で閉じた」の版の名を外す —— 引用 *\"A transferee takes subject to them, Section 6 included.\"* は"
            " 1.2・1.3 にだけ在り、行が名乗る版は 1.0 / 1.1 だけになるので RED になるはず。errata の表の行が名乗る版の例外 (議題 43・#4618) が、"
            "行が名乗らない版まで通すほど広くないことを見る (2026-11-30)",
    "file": ROOT / "LICENSES" / "ACD-1.0.errata.md",
    "find": "（移転されるのは既に負担の付いた権利である） **1.2 草案で閉じた",
    "replace": "（移転されるのは既に負担の付いた権利である） **草案で閉じた",
    "check": CHECK,
},
    {
    "name": "Check 456b: sync_size_table.py の --help の guard を消す —— --help を渡すと予算表を書き換える本処理が走る (2026-11-30・議題 46・#4743 の 25 本の 1 つ)",
    "file": ROOT / ".github" / "scripts" / "sync_size_table.py",
    "find": "    import sys as _sys_help\n    if any(_a in (\"-h\", \"--help\") for _a in _sys_help.argv[1:]):\n        print(__doc__ or 'sync_size_table.py (docstring なし)')\n        _sys_help.exit(0)\n",
    "replace": "",
    "check": CHECK,
},
    {
    "name": "Check 464b: 適用中の版の逐条から errata E53 の引用を崩す (E53 → E-53) —— 題の範囲が適用中の版を含む errata を逐条が引かない形"
            " (2026-11-30 に 1.4 の逐条から 9 件が落ちていた・72 の観測)。file は適用中の ID から導く (確定の日に古い逐条を打ち続けない・479e)。"
            "2026-12-04 に 1.5 を適用し、1.5 の逐条が 1 度だけ引く E53 へ付け替えた (1.4 の逐条の「欠陥（errata E96」の形は 1.5 の逐条に無い)。"
            "確定の日に ACD-1.6 の逐条の「errata の行き先」の表の行へ付け替えた (錨は条番号を持たない —— 次の版で条が動いても行が在れば当たる)",
    "file": ROOT / "LICENSES" / f"{APPLIED_ID}.clause-reference.md",
    "find": "| E53 | §",
    "replace": "| E-53 | §",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 504b: 門の固定の後の履歴の照らし (history_problems) を空にする —— 日付の逆転・消した結果・git の失敗・浅い履歴を見逃す形 (2026-12-01・"
            "別の AI の #5064 を d7 が採った)。504b の自己検査 (一時の完全な git の 6 例) が名指しで捕まえる",
    "file": ROOT / ".github" / "scripts" / "_lib_gate_pin.py",
    "find": "def history_problems(v: str, since: str, result: re.Match) -> list[str]:\n",
    "replace": "def history_problems(v: str, since: str, result: re.Match) -> list[str]:\n    return []\n",
    "check": CHECK,
},
    {
    "name": "Check 489: paraphrase_sheet の範囲の展開を両端だけに戻す —— 「Sections 4.1 to 4.6」が 4.1 と 4.6 だけになり、言い換えの表から中間の条が"
            "黙って落ちる (2026-11-30 まで 88 件・36 冊・中間の条 228・#4993 / #5005)。--self-test (doctest) が Check 489 の道具の一覧で毎回回る (#5001 の案)",
    "file": ROOT / ".github" / "scripts" / "paraphrase_sheet.py",
    "find": 'candidates = [k for k in known if a <= numeric(k) <= b]',
    "replace": 'candidates = [k for k in known if numeric(k) in (a, b)]',
    "check": CHECK,
},

    {
    "name": "Check 470: comparison の段落の「Section 4.3 excludes」を「Section 4.9 excludes」にする —— §4.3 の語 (\"the identity, character, or purpose of the user\")"
            " を引く段落が、綴りの Section でしか条を挙げていない形。2026-12-01 まで 470 は § の形しか候補に数えず、この段落は候補 0 で黙って通っていた (7f の観測)",
    "file": ROOT / "LICENSES" / "ACD-1.0.comparison-families.md",
    "find": "Section 4.3 excludes",
    "replace": "Section 4.9 excludes",
    "check": CHECK,
},
    {
    "name": "Check 471l: 行への link の行番号を、引用の無い行へずらす (submission-osd の Smith の OSD 2 の引用・L17-L19 → L1-L2) —— 書いた日の"
            "打ち間違いの形 (2026-12-01・統合の判断で ADVISORY・ChatGPT の link の PR が 1 日 60 本ほど足していた)",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission-osd.md",
    "find": "anti-ip-smith-source-code-osd-2-observed.txt#L17-L19)",
    "replace": "anti-ip-smith-source-code-osd-2-observed.txt#L1-L2)",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 495: バイト数の表に advisory を 1 バイトにした行 (LICENSE) を差し込む —— advisory を越えた file を ADVISORY で知らせる層 (495a の上限の手前)。"
            "2026-11-30 に ADVISORY を出す Check を数えると、495 の ADVISORY の層には名指す mutation が無かった (probe が warning で帰属できるようになった後の穴)",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "<!-- BYTE-BUDGET-DATA\n",
    "replace": "<!-- BYTE-BUDGET-DATA\nLICENSE | 1 | 9999999\n",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 60: ESLint の baseline の marker の名を崩す —— marker が読めなくなると CI の比較の層 (architecture-validation の ESLint の step) が"
            " 止まる前に ADVISORY で知らせる層。2026-11-30 に probe が ADVISORY を帰属できるようになるまで、479 の免除に残っていた",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "<!-- ESLINT-BASELINE-DATA ",
    "replace": "<!-- ESLINT-BASELINE-DATX ",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 52: main.js の行数の予算を実測より小さくする (1500 → 1000) —— 予算を超えた file を ADVISORY で知らせる層 (2026-11-30・probe の ADVISORY の帰属)",
    "file": ROOT / "docs" / "architecture" / "file-size-budget.md",
    "find": "main.js | 1500 | strong-advisory",
    "replace": "main.js | 1000 | strong-advisory",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 34: AI2AI.md の Last-Updated の前に違う日付の行を置く —— 文書の名乗る日付と sitemap の lastmod が食い違う (honest dating・WARNING)。"
            "find は日付を含まない (AI2AI.md の日付が変わっても anchor が残る)",
    "file": ROOT / "AI2AI.md",
    "find": "Last-Updated     :",
    "replace": "Last-Updated     : 1999-01-01\nOld-Updated      :",
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 36: sitemap.xml の先頭の lastmod の前に未来の日付を置く —— 未来の lastmod (WARNING)。BLOCKING の層 (311 ほか) も鳴るが、36 自身の warning が出ることを数える",
    "file": ROOT / "sitemap.xml",
    "find": "<lastmod>",
    "replace": "<lastmod>2099-01-01</lastmod><!-- probe --><lastmod>",
    "first_occurrence": True,
    "advisory": True,
    "check": CHECK,
},
    {
    "name": "Check 64: 対象の map を無い file へ向ける —— 対象が無いときの枝。議題 45 (2026-11-30) まで warning で skip して緑だった"
            " (§7 の安全網の規律 (3))。fail-soft の RED (以降の Check は走る) を名指しで測る —— 型 1「file が無い」の代表",
    "file": ROOT / ".github" / "scripts" / "checks_aio_config.py",
    "find": '    _map64 = (check_map_paths(ROOT) or [ROOT / "docs" / "architecture" / "check-repository-consistency-map.md"])[0]',
    "replace": '    _map64 = ROOT / "docs" / "architecture" / "absent-consistency-map.md"',
    "check": CHECK,
},
    {
    "name": "Check 455: 予算の対象の file を読む所で OSError を投げる —— 走査の例外の枝。議題 45 まで warning で skip して緑だった。"
            "型 2「走査の例外」の代表",
    "file": ROOT / ".github" / "scripts" / "checks_size_budget.py",
    "find": "                _n455 = len(_p455.read_text(",
    "replace": '                raise OSError("mutation"); _n455 = len(_p455.read_text(',
    "check": CHECK,
},
    {
    "name": "Check 362: mutation の登録の import を落とす (archive7 の頭で ImportError) —— import の失敗の枝。議題 45 まで 362・379・380・397・409 は"
            " warning で skip して緑だった (手で測ると 5 本とも名指しの RED・traceback なし・以降の Check は走る)。型 3「import の失敗」の代表",
    "file": ROOT / ".github" / "scripts" / "mutation_samples_archive7.py",
    "find": "\nMUTATIONS_ARCHIVE7 = [",
    "replace": '\nraise ImportError("mutation")\nMUTATIONS_ARCHIVE7 = [',
    "check": CHECK,
},
]

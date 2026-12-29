"""mutation_samples_archive6.py — rotate 先 (自動生成)。

rotate_mutation_samples.py が受け皿の余裕を実測して選び、埋まったら次を起こす。
**新しい mutation は mutation_samples.py の tail へ足すこと** (ここは退避先)。
"""
from mutation_samples_common import ROOT, CHECK, CURRENT_DRAFT, CURRENT_CHANGES, CURRENT_DRAFT_VER, PREVIOUS_VER, FROZEN_PREVIOUS, APPLIED_ID, APPLIED_DATE, SUBMISSION_TARGET, NEXT_CHECK  # noqa: F401 (entry 内で参照)
from _lib_mutation_premise import no_section_numbered  # noqa: E402 (mutation の前提・2026-12-05)

MUTATIONS_ARCHIVE6 = [
    {
    "name": "Check 123a: 運用モデルの節の見出しから「現在の運用モデル」を外す —— 直前の行コメントがその語を持つので通っていた",
    "file": ROOT / "js" / "ai-knowhow-page.js",
    "find": "                class: 'card card--accent-left', 'data-accent': 'primary', role: 'region', 'aria-label': '現在の運用モデル：AI自走運用への進化'\n            },\n                h('div', { class: 'card-body flex flex-col gap-3' },\n                    sectionHeader('🔄', '現在の運用モデル — 対話型から AI 自走運用への進化', C.primary),",
    "replace": "                class: 'card card--accent-left', 'data-accent': 'primary', role: 'region', 'aria-label': '運用の記録：AI自走運用への進化'\n            },\n                h('div', { class: 'card-body flex flex-col gap-3' },\n                    sectionHeader('🔄', '運用の記録 — 対話型から AI 自走運用への進化', C.primary),",
},
    {
    "name": "Check 463: 送る文面の法的レビューの段落を HTML コメントに隠す —— 描画されず送られないのに、生の markdown で照合して通っていた",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission.md",
    # 2026-11-23 (議題 3b の C′): §B.0 は送る手紙から材料の表になった。材料の表 / §A の行を打つ
    "find": "| Any legal review, including whether a lawyer drafted it | None. No lawyer has drafted or reviewed any version |",
    "replace": "<!-- | Any legal review, including whether a lawyer drafted it | None. No lawyer has drafted or reviewed any version | -->",
},
    {
    "name": "Check 463: 送る文面から「新規か legacy か」の行を消す —— 申請日の 1 枚は要件に持つのに、§B.0 の照合には無かった",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission.md",
    # 2026-11-23 (議題 3b の C′): §B.0 は送る手紙から材料の表になった。材料の表 / §A の行を打つ
    "find": "| Legacy or new | New |\n",
    "replace": "",
},
    {
    "name": "Check 468: §2.3 (b) の末文の does not by itself show を shows へ —— 処理しただけ・起点にしただけの特徴まで許諾に入る (468u の目印)",
    "file": CURRENT_DRAFT,
    # 2026-12-10: 議題 108 の T193 で §2.3 の末文が *A feature is not learned or extracted from the Work merely because …* になった
    "find": "A feature is not learned or extracted",
    "replace": "A feature is learned or extracted",
},
    {
    "name": "Check 444n: REUSE.toml の全 file への宣言を前の版へ戻す —— 2026-09-23〜11-08 に実際にこの状態だった (どの Check も読んでいなかった)",
    "file": ROOT / "REUSE.toml",
    # 2026-12-29: rounds/ の自分の file にも同じ行を置いたので、全 file の宣言の次の行まで錨にする
    "find": f'SPDX-License-Identifier = "LicenseRef-{APPLIED_ID}"\n\n# The received texts',
    "replace": 'SPDX-License-Identifier = "LicenseRef-ACD-1.0"\n\n# The received texts',
},
    {
    "name": "Check 238: og:image の 2 本目を属性の順序を変えて足す —— 先頭しか読まない Check 153 には見えず、旧 238 は属性順を固定していた",
    "file": ROOT / "index.html",
    "find": '    <meta property="og:image" content="https://yutapr0117-design.github.io/portfolio/yuta-yokoi-ai-pm-orchestration-system.webp" />',
    "replace": ('    <meta property="og:image" content="https://yutapr0117-design.github.io/portfolio/yuta-yokoi-ai-pm-orchestration-system.webp" />'
                '<meta content="https://example.com/other.webp" property="og:image" />'),
},
    {
    "name": "Check 238: ai:canonical の 2 本目を別の URL で足す —— 先頭しか読まない Check 282 には見えない",
    "file": ROOT / "index.html",
    "find": '    <meta name="ai:canonical" content="https://yutapr0117-design.github.io/portfolio/" />',
    "replace": ('    <meta name="ai:canonical" content="https://yutapr0117-design.github.io/portfolio/" />'
                '<meta name="ai:canonical" content="https://example.com/" />'),
},
    {
    "name": "Check 17: SITE_CONFIG の直前のコメントに旧い値を残したまま LAST_UPDATED を進める —— コメント込みの先頭一致で読むと、コメントの値が比べられて通っていた (値は v74 の間は変わらない)",
    "file": ROOT / "main.js",
    "find": "        const SITE_CONFIG = {\n            VERSION:       'v74',\n            LAST_UPDATED:  '2026-05-31',",
    "replace": "        // 旧: LAST_UPDATED:  '2026-05-31', VERSION:       'v74',\n        const SITE_CONFIG = {\n            VERSION:       'v74',\n            LAST_UPDATED:  '2026-06-01',",
},
    {
    "name": "Check 2: SITE_CONFIG の直前のコメントに旧い値を残したまま VERSION を進める —— 同じ形で版数の同期が見えなかった (Check 177 も同じ理由で発火する)",
    "file": ROOT / "main.js",
    "find": "        const SITE_CONFIG = {\n            VERSION:       'v74',",
    "replace": "        // 旧: VERSION:       'v74',\n        const SITE_CONFIG = {\n            VERSION:       'v75',",
},
    {
    "name": "Check 444a: 旧い版を指す rel=license を先頭に足す —— 先頭の 1 本が実 file へ解決するかだけを見ていた頃は通った (1.0 の全文も実在する)",
    "file": ROOT / "index.html",
    "find": f'<link rel="license" href="/portfolio/LICENSES/{APPLIED_ID}.txt" />',
    "replace": f'<link rel="license" href="/portfolio/LICENSES/ACD-1.0.txt" /><link rel="license" href="/portfolio/LICENSES/{APPLIED_ID}.txt" />',
},
    {
    "name": "Check 444c: manifest の SPDX 式だけを前の版へ戻す —— spdx_id と url しか比べず、同じブロックの中で版が 2 つになっても通った",
    "file": ROOT / ".well-known" / "aio-manifest.json",
    "find": f'"conforming_spdx_expression": "LicenseRef-{APPLIED_ID}",',
    "replace": '"conforming_spdx_expression": "LicenseRef-ACD-1.0",',
},
    {
    "name": "Check 444d: robots.txt で全文を Disallow する —— 全文は sitemap の <loc> しか見ておらず、robots を読まなかった",
    "file": ROOT / "robots.txt",
    "find": f"Allow: /portfolio/LICENSES/{APPLIED_ID}.txt\n",
    "replace": f"Disallow: /portfolio/LICENSES/{APPLIED_ID}.txt\n",
},
    {
    "name": "Check 444e: llms-full.txt の宣言の文だけを別の版にする —— 識別子が file のどこかに 1 回あれば通った",
    "file": ROOT / "llms-full.txt",
    "find": f"Dedication {APPLIED_ID.split('-')[1]} ({APPLIED_ID})**",
    "replace": "Dedication 1.0 (ACD-1.0)**",
},
    {
    "name": "Check 444f: route 追従ノードの license を前の版にする —— SITE_CONFIG の定義行が常に満たしたので、ノードの値は見られていなかった",
    "file": ROOT / "main.js",
    "find": f"'license': SITE_BASE + 'LICENSES/{APPLIED_ID}.txt',",
    "replace": "'license': SITE_BASE + 'LICENSES/ACD-1.0.txt',",
},
    {
    "name": "Check 444h: sitemap の唯一の <image:license> を消す —— 0 件のとき else が無く、画像のライセンス宣言が消えても通った",
    "file": ROOT / "sitemap.xml",
    "find": f"<image:license>https://yutapr0117-design.github.io/portfolio/LICENSES/{APPLIED_ID}.txt</image:license>",
    "replace": "",
},
    {
    "name": "Check 451c: manifest の attribution_required の鍵を改名する —— manifest 側が欠けると比較を飛ばし、答えが消えても OK だった",
    "file": ROOT / ".well-known" / "aio-manifest.json",
    "find": '"attribution_required": false,',
    "replace": '"attribution_required_x": false,',
},
    {
    "name": "Check 441b: 草案の Section 5 への参照を存在しない Section 19 にする —— 凍結した 1.0 しか読まず、動く唯一の本文を見ていなかった",
    "file": CURRENT_DRAFT,
    "find": "Section 5 forbids that person to impose.",
    "replace": "Section 19 forbids that person to impose.",
},
    {
    "name": "Check 441c: 草案の定義語を改名して未使用にする —— 定義が残骸になっても、1.0 だけを読む頃は通った",
    "file": CURRENT_DRAFT,
    "find": "  1.5  \"Moral Rights\" means",
    "replace": "  1.5  \"Author Rights\" means",
},
    {
    "name": "Check 441g: 草案に組織名を英語の通称で書く —— Nihon Keiei / nkgr の綴りしか見ていなかった",
    "file": CURRENT_DRAFT,
    "find": "terms of the Work and impose nothing upon You in respect of the Work.",
    "replace": "terms of the Work and impose nothing upon Japan Management.",
},
    {
    "name": "Check 441g: 草案に複数語の置換テキスト <your name> を入れる —— 置換テキストの照合が空白で止まり、§16.1 の例外も正規表現の偶然で通っていた",
    "file": CURRENT_DRAFT,
    "find": "new version that the Steward publishes",
    "replace": "new version that <your name> publishes",
},
    {
    "name": "Check 468u: §10.2 の通知が及ぶ先を「それが特定する素材」から「どの素材」へ広げる —— タグを残しただけの取り込み手の素材まで通知の適用に入る (468u の目印)",
    "file": CURRENT_DRAFT,
    "find": "material it identifies, whether by",
    "replace": "material, whether by",
},
    {
    "name": "Check 496: CHANGELIST の表の見出しから「件数」の列を外す —— 行は 4 セルのままなので、GFM は 4 列目を描かずに捨てる (2026-11-08 まで実際にこの状態だった)",
    # 表は 1.4 の記録に在る。確定の道具が作る次版の CHANGELIST は空で始まるので、草案の版で引くと確定の日に Check 362 が RED になる (2026-11-08 の予行)
    # 2026-11-20 にこの表の節を CHANGELIST の分冊 (…-CHANGELIST-REVIEWS.md) へ移した (本体のバイト数の上限・Check 495a)
    "file": ROOT / "LICENSES" / "ACD-1.4-CHANGELIST-REVIEWS.md",
    "find": "| レンズ | やったこと | 結果 | 件数 |",
    "replace": "| レンズ | やったこと | 結果 |",
},
    {
    "name": "Check 472n: register の英語の索引で、B1 を述べる Piana 氏の引用を読みやすく動かす —— register は入口の照合の外だった (2026-11-08 に加えた)",
    "file": ROOT / "LICENSES" / "ACD-OSI-BOTTLENECKS.md",
    "find": '*"OSI requires prior review by a lawyer"*',
    "replace": '*"OSI requires a prior review by a lawyer"*',
},
    {
    "name": "Check 468u: §1.7 の「if, and only if」を「if」へ縮める —— controlled の定義が片方向の条件になり、§2.3 が及ぶ請求項が広がる (468u の目印)",
    "file": CURRENT_DRAFT,
    "find": "right if, and only if, at the time in question, the Dedicator has the",  # 議題 86 の E (1.7 を claim or right へ・2026-12-05)
    "replace": "right if, at the time in question, the Dedicator has the",
},
    {
    "name": "Check 472n: 内側に引用符を持つ Fontana 氏の引用の語を動かす —— 取り出しが内側の \" で切れ、照合から黙って漏れていた (portfolio-00 の指摘)",
    "file": ROOT / "LICENSES" / "ACD-1.0.objection-map.md",
    "find": '*"How do you know what the "covered work" is?"*',
    "replace": '*"How do we know what the "covered work" is?"*',
},
    {
    "name": "Check 473: 来歴の見出しを「人間は起草を指示していない」だけにする —— 失敗文が名指しする「指示していない」の形を、否定の一覧が持っていなかった",
    "file": ROOT / "LICENSES" / "ACD-1.0.review-responses-meta.md",
    "find": "| **起草そのものは AI。方向の決定には本人が関与した** |",
    "replace": "| **起草そのものは AI。人間は起草を指示していない** |",
},
    {
    "name": "Check 473b: 否定済みの文を米綴りの license で戻す —— 句の照合が英綴り・大文字小文字の完全一致だけだった",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "They decided\n  to have a licence of their own and said it should aim at external approval;",
    "replace": "The agent determined that the repository needed a license and\n  the owner said it should aim at external approval;",
},
    {
    "name": "Check 468u: §10.2 の「in a comment within a file」を落とす —— ファイルの中のタグが及ぶ範囲が消え、取り込んだ他人のファイルまで通知の適用に入る (468u の目印・#2645)",
    "file": CURRENT_DRAFT,
    "find": "by its place in a comment",
    "replace": "by its place in a part",
},
    {
    "name": "Check 472: 送る文面の §8.4 を、どの版にも無い §8.9 にする —— 提出対象が 1.0 の間、472 は一度も RED になりえなかった (後の版の条番号は 1.0 の部分集合)",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission.md",
    "find": "outputs of computational use (§8.4), with no condition",
    "replace": "outputs of computational use (§8.9), with no condition",
},
    {
    "name": 'Check 472f: 提出パケットの Version を 1.4-rc1 にする —— 欄の形が崩れると照合から黙って外れていた',
    "file": ROOT / 'LICENSES/ACD-1.0.submission.md',
    # 2026-11-23: 提出対象を 1.4 へ切り替えた (議題 3)。§A.0 の欄を提出対象の版から組み立てる (次の切り替えでも外れない)
    "find": f"Version:                        {SUBMISSION_TARGET[4:]}\nShort Identifier:               {SUBMISSION_TARGET}\nCopyleft:                       No\nLegacy or New:                  New License\nDrafted By Lawyer:              No\nApproved or Used by Projects:   One — the submitter's own repository",
    "replace": f"Version:                        1.4-rc1\nShort Identifier:               {SUBMISSION_TARGET}\nCopyleft:                       No\nLegacy or New:                  New License\nDrafted By Lawyer:              No\nApproved or Used by Projects:   One — the submitter's own repository",
},
    {
    "name": 'Check 472i: 入口の表の日本語の文書の行を #節 付きのリンクにして、日本語であることを消す —— #付きのリンクの行は読まれていなかった (2026-12-22・機械層: 的を register の行から READY-TO-SUBMIT の行へ移した。PR 10979 で register の日本語が 30% を割り、register の行は Japanese と書かなくても止まらなくなった —— 合わせ直した anchor では鳴らない空振りだった)',
    "file": ROOT / 'LICENSES/REVIEWERS.md',
    "find": '[`READY-TO-SUBMIT.md`](READY-TO-SUBMIT.md) | **Mostly Japanese.** Stated by us',
    "replace": '[`READY-TO-SUBMIT.md`](READY-TO-SUBMIT.md#b) | Stated by us',
},
    {
    "name": 'Check 472k: objection-map の §10.4 を空白入りの § 8.9 にする —— 空白入りの形を読んでいなかった',
    "file": ROOT / 'LICENSES/ACD-1.0.objection-map.md',
    "find": '**§10.4** terminates nothing, and §4.1 is irrevocable and perpetual',
    "replace": '**§ 8.9** terminates nothing, and §4.1 is irrevocable, perpetual',
},
    {
    "name": "Check 460 (e): against.md の総括の文を言い換える —— 文の形が変わると、何も比べないまま緑だった",
    "file": ROOT / "LICENSES" / "ACD-1.0.against.md",
    "first_occurrence": True,  # 先頭の出現が「have produced **N adverse facts」の総括の文 (2026-11-08 に位置で確認)
    "find": "adverse facts, ",
    "replace": "negative findings, ",
},
    {
    "name": "Check 460 (k): 入口の errata 参照を 3 桁の E124 にする —— E(\\d{1,2}) は 3 桁を読まず、存在しない番号が通った",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "(errata E24)",
    "replace": "(errata E124)",
},
    {
    "name": "Check 460: face が名指す triage の file 名だけを変える —— 改名すると、その face は `if X.exists():` で黙って飛ばされた",
    "file": ROOT / ".github" / "scripts" / "checks_license_self_reporting.py",
    "find": '_L460 / "ACD-1.4-ADVERSARIAL-TRIAGE.md"',
    "replace": '_L460 / "ACD-1.4-EXTERNAL-TRIAGE.md"',
},
    {
    "name": "Check 497: JSON-LD の script タグを引用符の無い type 属性にする —— 有効な HTML だが、JSON-LD を読む Check はどれも完全一致で塊を探す",
    "file": ROOT / "index.html",
    "first_occurrence": True,  # 先頭の JSON-LD の塊 (2026-11-08 に確認・どちらの塊でも 497 が拾う)
    "find": '<script type="application/ld+json">',
    "replace": '<script type=application/ld+json>',
},
    {
    "name": "Check 497: 主の Person ノードの @type を配列にする —— @type を文字列として読む Check (245 / 247 / 266 ほか) を素通りする",
    "file": ROOT / "index.html",
    "find": '                  "@type": "Person",',
    "replace": '                  "@type": ["Person"],',
},
    {
    "name": "Check 497: jobTitle を型付きの値 (@value) にする —— 値を素の文字列として読む Check を素通りする",
    "file": ROOT / "index.html",
    "find": '"jobTitle": "AI-Driven Project Manager / IT Consultant / KERNEL Framework Designer",',
    "replace": '"jobTitle": {"@value": "AI-Driven Project Manager / IT Consultant / KERNEL Framework Designer", "@language": "en"},',
},
    {
    "name": "Check 497: creator の Person ノードに、主のノードに無い別名を足す —— 同じ @id の最初のノードしか読まない Check 275 / 276 には見えない",
    "file": ROOT / "index.html",
    "first_occurrence": True,  # 先頭の creator のノード (2026-11-08 に確認)
    "find": '"alternateName": ["横井雄太", "Yokoi Yuta"]',
    "replace": '"alternateName": ["横井雄太", "Yokoi Yuta", "Someone Else"]',
},
    {
    "name": "Check 468u: §4.1 から「other than in Your capacity」を落とす —— Dedicator の役の約束まで §4.1 が外す読みが戻る (T120・1.5 の書き直しで §6.4 の目印から付け替えた)",
    "file": CURRENT_DRAFT,
    "find": "in respect of Covered Material, other than in Your capacity as a",  # 議題 118 の T376 (2026-12-14)
    "replace": "in respect of Covered Material, as a",
},
    {
    "name": 'Check 161: robots.txt に Disallow: /portfolio/ を足す —— サイトは /portfolio/ の下に在るので全サイトの拒否なのに、/ と /* だけを全拒否と見ていた',
    "file": ROOT / 'robots.txt',
    "find": 'Allow: /googlea7059bedc6fe8bdc.html\n\n# ─── TIER 1',
    "replace": 'Allow: /googlea7059bedc6fe8bdc.html\nDisallow: /portfolio/\n# ─── TIER 1',
},
    {
    "name": 'Check 166: sitemap に CDATA の <loc> で別の origin の URL を足す —— <loc>([^<]+)</loc> は CDATA を読まなかった',
    "file": ROOT / 'sitemap.xml',
    "find": '<!-- Canonical SPA root — primary entry point for all crawlers -->',
    "replace": '<!-- Canonical SPA root — primary entry point for all crawlers --> <url><loc><![CDATA[https://yutapr0117-design.github.io/portfolio2/about]]></loc></url>',
},
    {
    "name": 'Check 160: sw.js の AIO_FILES をコメントに残して、生きた方の接頭辞を外す —— コメントの中の path が「/portfolio/ の下に在る」を満たしていた',
    "file": ROOT / 'sw.js',
    "find": "const AIO_FILES = ['/portfolio/llms.txt', '/portfolio/llms-full.txt'];",
    "replace": "/* const AIO_FILES = ['/portfolio/llms.txt', '/portfolio/llms-full.txt']; */ const AIO_FILES = ['/llms.txt', '/llms-full.txt'];",
},
    {
    "name": 'Check 160: sw.js に別の project の path をテンプレートリテラルで足す —— 文字列の正規表現がテンプレートリテラルを読まなかった',
    "file": ROOT / 'sw.js',
    "find": "const AIO_FILES = ['/portfolio/llms.txt', '/portfolio/llms-full.txt'];",
    "replace": "const AIO_FILES = ['/portfolio/llms.txt', '/portfolio/llms-full.txt']; AIO_FILES.push('/.well-known/llms.txt');",
},
    {
    "name": 'Check 279: robots.txt に小文字の sitemap: で http の行を足す —— フィールド名の大文字小文字を区別していた',
    "file": ROOT / 'robots.txt',
    "find": '# Therefore, this file is an AIO routing signal and sitemap-submitted policy artifact,\n',
    "replace": 'sitemap: http://yutapr0117-design.github.io/portfolio/sitemap.xml\n',
},
    {
    "name": 'Check 309: manifest の説明の文の中に http:// の URL を入れる —— 値の先頭が http:// のときしか読まなかった',
    "file": ROOT / '.well-known/aio-manifest.json',
    "find": '"role": "full AI context",',
    "replace": '"role": "full AI context (mirror http://yutapr0117-design.github.io/portfolio/llms-full.txt)",',
},
    {
    "name": 'Check 148: ARTICLE_ROUTES の旧い値をコメントに残して、本物に存在しないルートを足す —— コメント込みの先頭一致を読んでいた',
    "file": ROOT / 'main.js',
    "find": "ARTICLE_ROUTES: ['ai-knowhow'],   // og:type = article を適用するルート",
    "replace": "/* ARTICLE_ROUTES: ['ai-knowhow'], */ ARTICLE_ROUTES: ['ai-knowhow', 'whitepaper'],",
},
    {
    "name": 'Check 308: sitemap の先頭のコメントに旧い urlset タグを残し、本物の image 名前空間の URI を変える —— コメントの中の旧いタグを読んでいた',
    "file": ROOT / 'sitemap.xml',
    "find": '-->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    "replace": '  was: <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"> -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:image="http://www.example.com/schemas/sitemap-image/9.9">',
},
    {
    "name": 'Check 474: 本文に `\\|` を持つ EXTERNAL の行 (#162) から「我々にできること」を消す —— `[^|]*` が `\\|` で止まり、この行だけ 474b が読んでいなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against.md',
    "find": '(#87) **潰し方**: **数は verdict ではなく分類が verdict であり、分類するのは審査者である。** 我々にできるのは「29 箇所は*変数が名指しされて閉じられている*箇所であって、MIT の 0 は沈黙である」と述べ切ることで、それは実行済み。 |',
    "replace": '(#87) |',
},
    {
    "name": 'Check 474: TRADE の行の state token を Status 欄の途中へ動かし、合否を消す —— token の位置を見ておらず、474b からも外れていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against.md',
    "find": '| **[TRADE]** **Accepted.** Submission §4a disclaims any request for a broader designation **合否**: ',
    "replace": '| **Accepted.** **[TRADE]** Submission §4a disclaims any request for a broader designation ',
},
    {
    "name": 'Check 474: 番号を太字にした token の無い行を足す —— `| N |` の形しか読まず、集計から黙って落ちていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against-2.md',  # 2026-11-15 に #223〜 を 2 冊目へ分けた
    "find": '\n| 296 | ',
    "replace": '\n| **900** | An adverse fact added with no state token at all | nothing here |\n| 296 | ',
},
    {
    "name": 'Check 474: 開いた entry の番号を次の番号と重ねる —— dict が後の行で上書きし、開いた #8 が集計から消えていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against.md',
    "find": '| 8 | **Jurisdictional effectiveness is unverified',
    "replace": '| 9 | **Jurisdictional effectiveness is unverified',
},
    {
    "name": 'Check 474: 凡例から使っていない OPEN を落とす —— 使っている token が凡例に在るかしか見ておらず、凡例と語彙の一致を見ていなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against.md',
    "find": '| **`[OPEN]`** |',
    "replace": '| **OPEN** |',
},
    {
    "name": 'Check 475: 反証表の行の状態の印から日付を離す —— 行のどこかに日付が在れば (引用の日付でも) 緑だった',
    "file": ROOT / 'LICENSES' / 'AS-OF.md',
    "find": '**⚪ 未充足（',
    "replace": '**⚪ 未充足 —— 下の McCoy 氏の文で読む（',
},
    {
    "name": 'Check 475: 反証表の行の先頭に空白を 1 つ入れる —— `|` で始まらない行で走査が止まり、その行から下が「全 N 行」から外れていた',
    "file": ROOT / 'LICENSES' / 'AS-OF.md',
    "find": '\n| **B1 は提出の産物である**（審査者は pro bono の弁護士）',
    "replace": '\n | **B1 は提出の産物である**（審査者は pro bono の弁護士）',
},
    {
    "name": 'Check 475: 反証表の状態の日付を暦に無い日にする —— 数字が 4-2-2 桁なら通っていた',
    "file": ROOT / 'LICENSES' / 'AS-OF.md',
    "find": '<br>**⚫ 前提未成立（',
    "replace": '<br>**⚫ 前提未成立（2026-13-45 確認・',
    "first_occurrence": True,
},
    {
    "name": 'Check 491: 英語の索引の上に古い B3 の行を重ねる —— dict が後の行で上書きし、重複も古い重大度も見えなかった',
    "file": ROOT / 'LICENSES' / 'ACD-OSI-BOTTLENECKS.md',
    "find": '| B1 | No legal review | Highest |',
    "replace": '| B3 | Length | Low | Stale duplicate row | Us |\n| B1 | No legal review | Highest |',
},
    {
    "name": 'Check 496b: map の表の行のコードの中の `\\|` を素の `|` へ戻す —— セルの数が見出しを超えないので 496 には見えず、描かれた行の中身がそこで切れていた (2026-11-08 まで実際にそうだった)',
    "file": ROOT / 'docs' / 'architecture' / 'check-repository-consistency-map-2.md',
    "find": '`(全\\|計)N本`',
    "replace": '`(全|計)N本`',
},
    {
    "name": 'Check 451f: 1.3 の記述子の note が本文に無い section を引く —— 451a は `clause` の key しか照合せず、散文の中の section 番号を読んでいなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.3.machine.json',
    "find": 'except by the Steward (section 16.5)',
    "replace": 'except by the Steward (section 16.9)',
},
    {
    "name": 'Check 451f: 1.3 の記述子の note の引用を本文に無い名前へ変える —— 散文の引用は本文と照合されていなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.3.machine.json',
    "find": 'under the name \\"Autonomous Commons Dedication\\"',
    "replace": 'under the name \\"Autonomous Commons Licence\\"',
},
    {
    "name": 'Check 460 (f): Q の見出しを、句点の無い register 風の B 見出しへ変える —— `### B1（法的レビュー）` のような見出しも worked entry に数えていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.review-responses-meta.md',
    "find": '### Q34. ライセンススキャナが検出できるテキストなのか（SPDX matching guidelines）',
    "replace": '### B5 補足: ライセンススキャナについて（問いではない）',
},
    {
    "name": 'Check 460 (g): 入口が against.md を本文の「2 倍の長さ」と述べる —— 同じ行の倍数を読んでおらず、six のまま実測は約 20 倍だった',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": 'the largest document here — about',
    "replace": 'the largest document here — two times the length of the licence, about',
},
    {
    "name": 'Check 460 (h): mirror が worked entry の総数を「118 の worked entry」と述べる —— 禁止の綴りに無く、実際に stale のまま残っていた',
    "file": ROOT / 'docs' / 'files' / 'LICENSES' / 'QUESTION-INDEX.md.md',
    "find": 'ドシエには多数の worked entry があるが',
    "replace": 'ドシエには 118 の worked entry があるが',
},
    {
    "name": 'Check 460 (o): 入口が register の項目数を少なく述べる —— 最高 severity の件数しか読まず、fourteen のまま B15 まで在った',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": 'blocks approval** — ',
    "replace": 'blocks approval** — two entries with severity; ',
},
    {
    "name": 'Check 460 (q): errata の検証コマンドの期待値を空白入りの `8 × OK` で書く —— `(\\d+)× OK` の綴りしか読まず、読めなくても黙っていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.errata.md',
    "find": 'shasum -a 256 -c   # expect ',
    "replace": 'shasum -a 256 -c   # expect 8 × OK, ',
},
    {
    "name": 'Check 460 (q): AS-OF の検証コマンドの期待値を 3× OK に戻す —— REVIEWERS と errata しか読まず、AS-OF と mirror は 3× OK のまま実際は 9 だった',
    "file": ROOT / 'LICENSES' / 'AS-OF.md',
    "find": 'shasum -a 256 -c` → ',
    "replace": 'shasum -a 256 -c` → 3× OK, ',
},
    {
    "name": 'Check 474: 不利な事実の番号を 900 へ飛ばす —— 重複も欠番も無いまま最大だけが飛び、「最新 #N」を読む面が狂う',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.against-2.md',  # 2026-11-15 に #223〜 を 2 冊目へ分けた
    "find": '\n| 283 | ',
    "replace": '\n| 900 | ',
},
    {
    "name": 'Check 471 (e): 法令名の直後でない §01 を足す —— 法令名を条件にした免除 (2026-11-08) が、隣に法令名の無い節参照まで通さないこと'
            ' (2026-12-05: 前は §42 だったが、試作の冊に「## 42.」(T217) が増えて §42 がそこへ解決し SURVIVED —— どの文書にも無い番号へ。'
            '2026-12-15: §98 も試作の冊の「## 98.」で STALE —— 10〜99 の 2 桁はどれも、どこかの冊の見出しに在る (_allnum471 で解決する) ので、'
            '先頭 0 の §01 へ。逆側: 471 (e) は、どの冊にも在る 2 桁の番号を文書の外へ指しても名指せない —— 確かめる手は見出しの冊を同じ文書に限ること)',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.jurisdictions.md',
    "find": '終了権（17 U.S.C. §203）',
    "replace": '終了権（17 U.S.C. §203、§01）',
    "premise": no_section_numbered("01"),  # 前提: どの冊の見出しも節 01 を持たない (無いと SURVIVED に見える・STALE で名指す)
},
    {
    "name": 'Check 498 (a): errata 冒頭の 2 つ目の数を 2 にする —— 460 (l) は "N items are recorded" の N しか読まず、動機の失敗は 2 つ目の数だった',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.errata.md',
    "find": 'items are recorded, and all ',
    "replace": 'items are recorded, and all two are unrepaired; all ',
},
    {
    "name": 'Check 498 (b): comparison §1.35 を "the remaining two" に戻す —— 460 (j) は総数の語しか読まず、この節が記録している元の欠陥が戻っても黙っていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.comparison.md',
    "find": 'narrows to the remaining ',
    "replace": 'narrows to the remaining two, then the remaining ',
},
    {
    "name": 'Check 498 (c): FAQ mirror のプロセスの問数を 99 にする —— 460 (d) は「A. 使う側」しか読んでいなかった',
    "file": ROOT / 'docs' / 'files' / 'LICENSES' / 'FAQ.md.md',
    "find": '**B. プロセス**（',
    "replace": '**B. プロセス**（99 問）（',
},
    {
    "name": 'Check 498 (d): §4c の条の行の分母を 81 にする —— 460 (n) は分子だけを掴み、分母は読み捨てていた',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.submission-reference.md',
    # 2026-11-23: 提出対象を 1.4 にし、§4c の条の行は 1.4 の 80 / 80 になった (議題 3)。数に anchor しない (数は版で動く)
    "find": '**, no gaps either way',
    "replace": '1**, no gaps either way',
},
    {
    "name": 'Check 498 (e): register の集計行に「解消済み 4」を書く —— 460 (m) は解消済みを読まず、有利な向きの偽が通った',
    "file": ROOT / 'LICENSES' / 'ACD-OSI-BOTTLENECKS.md',
    "find": '/ 解消済み ',
    "replace": '/ 解消済み 4 / 解消済み ',
},
    {
    "name": 'Check 498 (f): 逐条リファレンスの「82 条すべてを収録」を 83 にする —— 460 (c) は題の「全 X 節 Y 条」しか読んでいなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.clause-reference.md',
    "find": '82 条すべてを収録',
    "replace": '83 条すべてを収録',
},
    {
    "name": 'Check 498 (g): submission.md の分冊の名指しから -boilerplate を外す —— 2026-11-08 まで実際にそうだった ("three files" で 13 件を持つ分冊を名指していなかった)',
    "file": ROOT / 'LICENSES' / 'ACD-1.0.submission.md',
    "find": ' / `-boilerplate` companions',
    "replace": ' companions',
},
    {
    "name": 'Check 472c: 入口の期待値を "→ expected 16" に言い換える —— 形が合わない期待値は黙って照合から外れ、本数が減っても緑だった',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '→ expect 16',
    "replace": '→ expected 16',
},
    {
    "name": 'Check 472d: 入口の "In one screen" の見出しを ### へ下げる —— 文字列の先頭一致で探しており、### の中の "## In one screen" を見出しとして測っていた',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '\n## In one screen\n',
    "replace": '\n### In one screen\n',
},
    {
    "name": 'Check 472e: 無限定の "0 placeholders" を書く —— 数字が先の綴りは読んでいなかった',
    "file": ROOT / 'LICENSES' / 'ADOPTING.md',
    "find": 'audience: anyone thinking of applying ACD to their own work',
    "replace": 'audience: anyone thinking of applying ACD to their own work (0 placeholders to fill)',
},
    {
    "name": 'Check 472h: 入口の検証コマンドに ./LICENSES/ の綴りで別の版を足す —— `grep .* LICENSES/` の形しか読まず、照合から外れていた',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '```sh\n',
    "replace": '```sh\ngrep -c Dedication ./LICENSES/ACD-1.1.txt\n',
    "first_occurrence": True,
},
    {
    "name": 'Check 472i: 入口の表の言語の表示を Bilingual にする —— English / Japanese 以外の表示は黙って照合から外れていた',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '| Mixed; each answer has an English block |',
    "replace": '| Bilingual; each answer has an English block |',
},
    {
    "name": 'Check 498 (e): B4 の分類に 12 を足す —— 集計行の「構造的拒否候補 0」は分類の列から導出できるのに、読む層が無かった',
    "file": ROOT / 'LICENSES' / 'ACD-OSI-BOTTLENECKS.md',
    "find": '| 10 | **OSI 判断依存**（12 候補として',
    "replace": '| 10 / 12 | **OSI 判断依存**（12 候補として',
},
    {
    "name": 'Check 444k: README の英語節に 1.0 の本文へのリンクを足す —— ACD-1.0 を常に許していたので、英語節を 1.0 へ戻しても日本語節が満たしていた',
    "file": ROOT / 'README.md',
    "find": 'names and nothing to edit in the text ([`LICENSES/',
    "replace": 'names and nothing to edit in the text ([`LICENSES/ACD-1.0.txt`](LICENSES/ACD-1.0.txt), [`LICENSES/',
},
    {
    "name": 'Check 444k: README の英語の宣言の文が別の版を適用していると述べる —— README の宣言の文はどの面にも読まれていなかった',
    "file": ROOT / 'README.md',
    "find": 'this repository applies its',
    "replace": 'this repository applies ACD-1.0, not its',
},
    {
    "name": 'Check 444e: LICENSE 本文の宣言の文が別の版を述べる —— 444e は llms 層しか読まず、SPDX の識別子の下の文が食い違っても緑だった',
    "file": ROOT / 'LICENSE',
    "find": 'This work is released under the Autonomous Commons Dedication ',
    "replace": 'This work is released under the Autonomous Commons Dedication 1.2 (ACD-1.2); formerly the Autonomous Commons Dedication ',
},
    {
    "name": 'Check 444m: 文頭の "This repository applies ACD-1.2." —— 小文字の完全一致しか読まず、文頭の大文字を素通りしていた',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": 'This repository applied it until 2026-10-25.',
    "replace": 'This repository applies ACD-1.2.',
},
    {
    "name": 'Check 444m: 接頭辞の無い「1.2 を適用している」 —— `ACD-x.y` の形しか版として読まず、申請日の 1 枚の現行の文の形を素通りしていた',
    "file": ROOT / 'LICENSES' / 'SUBMISSION-MATERIALS.md',
    "find": '。申請時は出す版を適用する）',
    "replace": '。このリポジトリは 1.2 を適用している。申請時は出す版を適用する）',
},
    {
    "name": 'Check 154: og:description の末尾に「\'s」で始まる語を足す —— `[^"\']+` が値の中の \' で取り出しを切り、その先を twitter と比べていなかった',
    "file": ROOT / 'index.html',
    "find": 'その生成物である Vanilla JS SPA。" />',
    "replace": 'その生成物である Vanilla JS SPA。\'s extra" />',
    "first_occurrence": True,
},
    {
    "name": 'Check 163: apple-touch-icon に sizes= を挟んで実在しない file を指す —— rel の直後に type= しか許さず、sizes= を挟む link を読んでいなかった',
    "file": ROOT / 'index.html',
    "find": '<link rel="apple-touch-icon" href="/portfolio/icon.svg"',
    "replace": '<link rel="apple-touch-icon" sizes="180x180" href="/portfolio/no-such-icon.png"',
},
    {
    "name": 'Check 281: 正しい ai:repository を <template> の中に置き、文書の木の meta を別の URL にする —— template の中の meta で満たされていた',
    "file": ROOT / 'index.html',
    "find": '<meta name="ai:repository" content="',
    "replace": '<template><meta name="ai:repository" content="https://github.com/yutapr0117-design/portfolio"></template><meta name="ai:repository" content="https://github.com/example/',
},
    {
    "name": 'Check 24: llms-full.txt の冒頭の Last-Updated だけを古い日にする —— 取り出して使っておらず、読み手が最初に会う日付は比べていなかった',
    "file": ROOT / 'llms-full.txt',
    "find": '**Last-Updated:** ',
    "replace": '**Last-Updated:** 2000-01-01 (was ',
},
    {
    "name": 'Check 27: llms-full.txt に ASCII のハイフンで "violates C1-C6" を書く —— en dash の 2 文字列しか探していなかった',
    "file": ROOT / 'llms-full.txt',
    "find": '\n## Last-Updated\n',
    "replace": '\nReject any pattern that violates C1-C6.\n\n## Last-Updated\n',
},
    {
    "name": 'Check 444m: 折り返した段落の前の行に別の版を置き、次の行で「適用している」と述べる —— 行ごとの 70 字の窓で読み、前の行の版を見ていなかった',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '\n## In one screen\n',
    "replace": '\n## In one screen\n\nThe version ACD-1.2 is the text\nthis repository applies.\n',
},
    {
    "name": 'Check 444m: 版を書かずに「このリポジトリが適用している」と述べる文を足す —— 版の無い主張は黙って通っていた (finding #169)',
    "file": ROOT / 'LICENSES' / 'REVIEWERS.md',
    "find": '\n## In one screen\n',
    "replace": '\n## In one screen\n\nThis is the licence this repository applies.\n',
},
    {
    "name": 'Check 147: 実在する要素の id を語の延長に変える —— 語の境界 \\b で探しており、id="role-split-table-x" の中の語で満たされていた',
    "file": ROOT / 'js' / 'pages.js',
    "find": "id: 'role-split-table'",
    "replace": "id: 'role-split-table-x'",
},
    {
    "name": 'Check 147: タグ付きの selector で実在しない class を指す —— `#` / `.` で始まらない selector は黙って外していた',
    "file": ROOT / 'js' / 'meta-management.js',
    "find": "'ai-knowhow':  ['h1', '.ai-summary-block', '.sr-only']",
    "replace": "'ai-knowhow':  ['h1', 'section.no-such-el', '.sr-only']",
},
    {
    "name": 'Check 147: 子孫 selector の 2 つ目に実在しない class を置く —— 先頭の token しか見ていなかった',
    "file": ROOT / 'js' / 'meta-management.js',
    "find": "'ai-knowhow':  ['h1', '.ai-summary-block', '.sr-only']",
    "replace": "'ai-knowhow':  ['h1', '.sr-only .no-such-el', '.sr-only']",
},
    {
    "name": 'Check 147: id でしか無い要素を class の selector で指す —— 記号を捨てた語で探しており、.x が id="x" で満たされた (この bug の実例が同 file の [FIX] にある)',
    "file": ROOT / 'js' / 'meta-management.js',
    "find": "'role-split':  ['h1', '#role-split-table', '.sr-only']",
    "replace": "'role-split':  ['h1', '.role-split-table', '.sr-only']",
},
    {
    "name": 'Check 147: 実在する要素の class だけを変え、宣言は JSON-LD に残す —— index.html の静的 JSON-LD が同じ cssSelector を宣言しており、それ自体が語を満たしていた',
    "file": ROOT / 'index.html',
    "find": 'class="sr-only ai-summary-block"',
    "replace": 'class="sr-only ai-summary-blocks"',
},
    {
    "name": 'Check 447: mcp.json の制約の列挙で C1 と C2 の名前を入れ替える —— 名前が description のどこかに在れば通り、番号との対を見ていなかった',
    "file": ROOT / '.well-known' / 'mcp.json',
    "find": '（C1 Boring Technology / C2 IIFE / ',
    "replace": '（C1 IIFE / C2 Boring Technology / ',
},
    {
    "name": 'Check 26a: archive の範囲の中の Session Record #22 の見出しを崩す —— 両端の番号しか比べず、中の 1 件が消えても role の #15-#30 のまま緑だった',
    "file": ROOT / 'docs' / 'session-records' / 'AI2AI-archive-2.md',
    "find": '## [HANDOFF] Session Record #22 — ',
    "replace": '## [HANDOFF] Session Record (twenty-two) — ',
},
    {
    "name": 'Check 389: sidebar の葉でダークとライトの名前を入れ替える —— 3 語が窓に在れば通り、同じ状態で 2 面が別の名前を読み上げても緑だった',
    "file": ROOT / 'js' / 'components.js',
    "find": "state.theme === 'dark' ? 'ダーク' : 'ライト') + '）'",
    "replace": "state.theme === 'dark' ? 'ライト' : 'ダーク') + '）'",
},
    {
    "name": 'Check 123b: llms-full.txt の現運用モデルの段落を対話型へ巻き戻す —— 3 語を file 全体の別々の場所で探しており、見出しとほかの節の語で通った',
    "file": ROOT / 'llms-full.txt',
    "find": 'The *current* operation has evolved into autonomous self-driving by Claude Code — the agentic form of Claude.',
    "replace": 'The *current* operation remains conversational use of Claude, as in the construction phase.',
},
    {
    "name": 'Check 417: AI 履歴の filter を括弧つきの引数で truthy 判定へ戻す —— 変数は t、欄は title / text しか読まず、AI 履歴の h && h.prompt を見ていなかった',
    "file": ROOT / 'js' / 'store.js',
    "find": '.filter(h => h && isText(h.prompt) && isText(h.response))',
    "replace": '.filter((h) => h && h.prompt && h.response)',
},
    {
    "name": 'Check 249: 2 つ目の viewport を後ろに足す —— 最初の 1 つしか読まず、ブラウザが使う最後の tag を見ていなかった',
    "file": ROOT / 'index.html',
    "find": '<meta name="viewport" content="width=device-width, initial-scale=1" />',
    "replace": '<meta name="viewport" content="width=device-width, initial-scale=1" />\n    <meta name="viewport" content="width=900" />',
},
    {
    "name": 'Check 249: initial-scale を 1.5 にする —— `1(\\.0+)?\\b` の語の境界で 1.5 が通っていた',
    "file": ROOT / 'index.html',
    "find": 'content="width=device-width, initial-scale=1" />',
    "replace": 'content="width=device-width, initial-scale=1.5" />',
},
    {
    "name": 'Check 157: viewport を <noscript> の中へ入れる —— script の動くブラウザでは noscript の中は素のテキストなのに、tag として数えていた',
    "file": ROOT / 'index.html',
    "find": '<meta name="viewport" content="width=device-width, initial-scale=1" />',
    "replace": '<noscript><meta name="viewport" content="width=device-width, initial-scale=1" /></noscript>',
},
    {
    "name": 'Check 158: dns-prefetch を <noscript> の中へ入れる —— 157 と同じく noscript の中の link を数えていた',
    "file": ROOT / 'index.html',
    "find": '<link rel="dns-prefetch" href="https://fonts.googleapis.com" />',
    "replace": '<noscript><link rel="dns-prefetch" href="https://fonts.googleapis.com" /></noscript>',
},
    {
    "name": 'Check 304: theme-color の属性を content が先の順にして値を色の名前にする —— name= が先の形しか読まず、見えていなかった',
    "file": ROOT / 'index.html',
    "find": '<meta name="theme-color" content="#6366f1" media="(prefers-color-scheme: light)" />',
    "replace": '<meta content="red" name="theme-color" media="(prefers-color-scheme: light)" />',
},
    {
    "name": "Check 468u: §5.4 (d) の自社素材の除外から「including a Result」を落とす —— 自社のモデルの条件まで §5.1 が禁じる読みが戻る (aa の依頼・2026-11-08・1.5 の書き直しで §5.2 → §5.4)",
    "file": CURRENT_DRAFT,
    "find": "Dedicator makes or makes available, including a Result; or",
    "replace": "Dedicator makes or makes available; or",
},
    {
    "name": "Check 498 (h): AS-OF の未読スレッドの行で、読んだ数の頭に 1 を足す —— 3 つの数を手で数えており、和が合わなくても通っていた (2026-11-08 に手で 362 / 409 を直した)",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "本のうち ",
    "replace": "本のうち 1",
},
    {
    "name": "Check 25: 監視ログの確認された引用の件数を 1 と書く —— run に引用の観測が 1 件も無いのに、key の在否しか見ていなかった (捏造が通る)",
    "file": ROOT / "docs" / "evidence" / "aio-monitoring-log.json",
    "find": '"confirmed_citation_events": 0',
    "replace": '"confirmed_citation_events": 1',
},
    {
    "name": "Check 159: 主ブロックの @context を外す —— 値を全面で pool して 1 件でも在れば通り、別のブロックの値で満たされていた",
    "file": ROOT / "index.html",
    "find": '"@context": "https://schema.org",',
    "replace": '',
    "first_occurrence": True,
},
    {
    "name": "Check 268: 実行時に注入する Article の元の題を 110 字を越える長さにする —— 静的な index.html しか読まず、ARTICLE_ROUTES のルートで meta-management.js が作る Article の headline を見ていなかった",
    "file": ROOT / "js" / "page-meta.js",
    "find": "'ai-knowhow': { title: 'AI開発ノウハウ',",
    "replace": "'ai-knowhow': { title: 'AI開発ノウハウ — KERNEL フレームワーク・6 エージェントの役割分担・LLM のコスト管理・検証の自動化・人間の判断の範囲・mutation による安全網の自己検証・週次の確定の予行・AIO の公開面の整合までを全部まとめた長い記事',",
},
    {
    "name": 'Check 469: 1.2 の CHANGELIST で E34 の一方の行を「未着手」にする —— 決着の語に「入った」が無く、もう一方の行の「入った」を決着と読めずに矛盾を見逃していた',
    "file": ROOT / 'LICENSES' / 'ACD-1.2-CHANGELIST.md',
    "find": '引用側を後継へ合わせた** | **入った** |',
    "replace": '引用側を後継へ合わせた** | **未着手** |',
},
    {
    "name": 'Check 469: 1.1 の CHANGELIST で E12 を「未反映」にする —— 未着手の語に「未反映」が無く、1.2 の決着と食い違っても読めなかった',
    "file": ROOT / 'LICENSES' / 'ACD-1.1-CHANGELIST.md',
    "find": '**E3 と同じ 1 文の前半** | **草案に反映済み** |',
    "replace": '**E3 と同じ 1 文の前半** | **未反映** |',
},
    {
    "name": 'Check 469: errata が閉じたと述べる E42 の、ただ 1 つの状態の行を「未着手」にする —— 状態の行が 1 つの E-ID は矛盾の組が作れず、errata とも照合していなかった',
    "file": ROOT / "LICENSES" / "ACD-1.4-CHANGELIST.md",
    "find": '上の表の §8.6 行と同じ変更） | **反映済み**（2026-11-01）|',
    "replace": '上の表の §8.6 行と同じ変更） | **未着手**（2026-11-01）|',
},
    {
    "name": "Check 469 (c): READY-TO-SUBMIT の部数を全角の括弧で 9 部と書く —— 半角の `Check N (M 部)` しか読まず、全角の行は黙って照合から落ちていた",
    "file": ROOT / "LICENSES" / "READY-TO-SUBMIT.md",
    "find": "| Check 445 (5 部) |",
    "replace": "| Check 445（9 部）|",
},
    {
    "name": "Check 444o: index.html の RAG 用の Licence: 行を 1.0 の本文へ戻す —— 版を述べるのにどの面にも読まれておらず、緑のままだった",
    "file": ROOT / "index.html",
    "find": "      Licence: https://yutapr0117-design.github.io/portfolio/LICENSES/",
    "replace": "      Licence: https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.0.txt (was LICENSES/",
},
    {
    "name": "Check 444o: agent-skills の index.json の licensing を 1.0 と述べる —— skill の description の版は誰も照合していなかった",
    "file": ROOT / ".well-known" / "agent-skills" / "index.json",
    "find": "licensing (ACD-",
    "replace": "licensing (ACD-1.0: was ACD-",
    "first_occurrence": True,
},
    {
    "name": "Check 499: 入口の最後に読んだ時刻を 2000-01-01 にする —— 取得のたびに書き換えないと、古い時刻のまま「返信は無い」と言い続ける",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "when last read, ",
    "replace": "when last read, 2000-01-01 00:00 UTC (was ",
},
    {
    "name": "Check 499: 入口の最後に読んだ時刻を、記録の無い先の日時にする —— 取得していない時刻を名乗っても、照合が無ければ通った",
    "file": ROOT / "LICENSES" / "REVIEWERS.md",
    "find": "when last read, ",
    "replace": "when last read, 2099-01-01 00:00 UTC (was ",
},
    {
    "name": "Check 472f: 送る件名の名前の版だけを別の版にする —— 括弧の識別子しか比べず、名前の \"Dedication 1.0\" は照合していなかった",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission.md",
    # 2026-11-23 (議題 3b の C′): §B.0 は送る手紙から材料の表になった。材料の表 / §A の行を打つ
    "find": "| Subject line | The list uses the form For Approval: followed by the licence name and version; here, Autonomous Commons Dedication ",
    "replace": "| Subject line | The list uses the form For Approval: followed by the licence name and version; here, Autonomous Commons Dedication 9",
},
    {
    "name": "Check 472j: ADOPTING が版で別の条を指す §1.3 を引く —— 番号が全部の版に在るかしか見ず、§1.3 が 1.0 では Dedicator、1.1 からは Work を定義していても通った",
    "file": ROOT / "LICENSES" / "ADOPTING.md",
    "find": "1. **Identify the rightsholder and your authority.**",
    "replace": "1. **Identify the rightsholder and your authority in the Work (§1.3).**",
},
    {
    "name": "Check 146: relatedProjectIds の 1 つを綴りの崩れた id (pO4) にする —— 全要素が pNN の配列しか拾わず、配列ごと参照から消えて dangling が 0 と出ていた",
    "file": ROOT / "js" / "store.js",
    "find": '["p02", "p03", "p04"], [], "task"',
    "replace": '["p02", "p03", "pO4"], [], "task"',
},
    {
    "name": "Check 472b: 版を示さずに 1.1 の語句 \"except by the Steward\" を引き、直前に §1.2 だけが在る —— 条番号の中の 1.2 を版の目印と読み、明示して引いたと数えていた",
    "file": ROOT / "LICENSES" / "ACD-1.0.submission-osd.md",
    "find": "preamble's first sentence is *\"Software and the works that surround it\"*, and the work the",
    # 2026-11-24 (fc・ライセンスの mutation 256 件の全数の当て直しで MISSED): 1.4 の確定と提出対象の切り替えで前提が外れたので付け替えた
    #   ("except by the Steward" は 1.4 の本文に在るので、1.1 に在り 1.4 に無い §2.5 の句にした)
    "replace": "preamble's first sentence is *\"Software and the works that surround it\"*, §1.2 reads *\"and will not assert that it is revocable\"*, and the work the",
},
    {
    "name": "Check 472b: 1.1 の語句を平の二重引用符で、版を示さずに引く —— 斜体の *\"…\"* しか読まず、アスタリスク無しの同じ引用が見えなかった",
    # 2026-11-24 (fc・ライセンスの mutation 256 件の全数の当て直しで MISSED): 1.4 の確定と提出対象の切り替えで前提が外れたので付け替えた
    "file": ROOT / "LICENSES" / "ACD-1.0.submission-osd.md",
    "find": "preamble's first sentence is *\"Software and the works that surround it\"*, and the work the",
    "replace": "preamble's first sentence is *\"Software and the works that surround it\"*, §2.5 reads \"and will not assert that it is revocable\", and the work the",
},
    {
    "name": "Check 469: E12 の行の状態を「未着手（E3 は反映済み）」にする —— 行ごとに分類していたので、両方の語を持つ行は全 E-ID が both になり、E12 の未着手が矛盾の組から消えていた",
    "file": ROOT / "LICENSES" / "ACD-1.1-CHANGELIST.md",
    "find": "**E3 と同じ 1 文の前半** | **草案に反映済み** |",
    "replace": "**E3 と同じ 1 文の前半** | **未着手**（E3 は反映済み）|",
},
    {
    "name": "Check 498: AS-OF の答えていない問いの件数だけを 1 件にする —— 件数は手で書き、状態の欄の件の数とは照合していなかった",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "| **0 件** | ACD への返信は",
    "replace": "| **1 件** | ACD への返信は",
},
    {
    "name": "Check 498: AS-OF の答えていない問いに件を 1 つ足し、件数を 0 件のままにする —— 件を足して件数を直し忘れると、答えていない問いを 0 件と言い続けた",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "| **0 件** | ACD への返信は",
    "replace": "| **0 件** | **Q1** 2026-11-11・発言者・`rounds/README.md`・§2.1・未回答；ACD への返信は",
},
    {
    "name": "Check 498: AS-OF の答えていない問いの件が、在らない rounds の file を指す —— 件数が合っていれば、受領文の置き場所は見ていなかった",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "| **0 件** | ACD への返信は",
    "replace": "| **1 件** | **Q1** 2026-11-11・発言者・`rounds/no-such-file.txt`・§2.1・未回答；ACD への返信は",
},
    {
    "name": "Check 498: AS-OF の答えていない問いの件が、私信の stub でない file を指して条を「—」で書く —— 最後の件が行の説明文まで伸び、説明文の § が件の § の代わりになっていた",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "| **0 件** | ACD への返信は",
    "replace": "| **1 件** | **Q1** 2026-11-11・発言者・`rounds/README.md`・—・未回答；ACD への返信は",
},
    {
    "name": "Check 498: AS-OF の答えていない問いの件が、私信の stub を指して問われた条 (§) を書く —— 私信の中身の一部を公開の文書に出す形を止めていなかった",
    "file": ROOT / "LICENSES" / "AS-OF.md",
    "find": "| **0 件** | ACD への返信は",
    "replace": "| **1 件** | **Q1** 2026-11-11・moderator・`rounds/2026-09-18-offlist-nick-vidal-round4.txt`・§2.1・未回答；ACD への返信は",
},
    {
    "name": "Check 469: 451e の違反の文を消し、コメントと 451d の OK 行の言及だけを残す —— 区間の全文から 451e の綴りを拾っていたので、実装が無くても 6 部のまま緑だった",
    "file": ROOT / ".github" / "scripts" / "checks_license_surfaces.py",
    "find": "            if _lack451e:\n                _bad451d.append(f\"451e: {_md.name} が gap を担う §{'/§'.join(_lack451e)} を 1 つも引いていない \"\n                                \"(PREAMBLE の 3 つの gap が記述子から見えない)\")\n",
    "replace": "            if _lack451e:\n                pass\n",
},
    {
    "name": "Check 476c: 材料表の「承認済みに無い仕掛け」の表で、作品を超える許諾を 6 本と書く —— 476c は入口の段の 1 か所しか読まず、同じ数を繰り返す表は census と照合されていなかった",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-DEVICES.md",
    "find": "141 本のうち 0 本（作品を超える許諾の 7 本はすべて条件を持つ",
    "replace": "141 本のうち 0 本（作品を超える許諾の 6 本はすべて条件を持つ",
},
    {
    "name": "Check 476c: 材料表の表で、AI を名指す承認済みの本を 1 本と書く —— 「名指す本は 0」は census の結論文に依るのに、表の側の数は照合していなかった",
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-DEVICES.md",
    "find": "承認済みで AI を名指す本は 0（gap (a) と同じ測定）",
    "replace": "承認済みで AI を名指す本は 1（gap (a) と同じ測定）",
},
    {
    "name": "Check 476c: 材料表の 2 か所目の「承認済みライセンスは、141 本のうち」を 140 本にする —— search は最初の 1 か所しか見ず、繰り返しの側が古いまま残った",
    # 2026-12-23 (ドシエ・#12396): 親の §1c を 1 字も変えずに分冊 -CASE へ移したので、錨の在る冊へ付け替えた (的の Check は分冊も読む)
    "file": ROOT / "LICENSES" / "SUBMISSION-MATERIALS-CASE.md",
    "find": "承認済みライセンスは、141 本のうち 0 本である",
    "replace": "承認済みライセンスは、140 本のうち 0 本である",
},
    {
    "name": "Check 476c: census の (a) の結論文で ml の誤命中を 0 件にする —— 結論文は生成器が固定の形で書き、ml 列の数と照合していなかった",
    "file": ROOT / "LICENSES" / "ACD-1.0.gap-census.md",
    "find": "`ml` は誤命中 1 件のみ）",
    "replace": "`ml` は誤命中 0 件のみ）",
},
    {
    "name": "Check 476c: census の誤命中の判定の行から ml の件数を消す —— 「AI を名指す本は 0」は ml の 1 件を誤命中と判定した行に依るのに、その行が在るかを見ていなかった",
    "file": ROOT / "LICENSES" / "ACD-1.0.gap-census.md",
    "find": "- `ml` の 1 件 —— `Multics`",
    "replace": "- `ml` の判定 —— `Multics`",
},
    {
    "name": "Check 476d: estoppel の ACD の向き (estopped / will not assert) を読めなくする —— 向きの仕分けは正規表現で、崩れても「それらしい数」のまま出ていた",
    "file": ROOT / ".github" / "scripts" / "measure_gap_claim.py",
    "find": "r\"\\bestopped\\b|\\bwill not assert\\b\"",
    "replace": "r\"\\bestoppedX\\b\"",
},
    {
    "name": "Check 476d: 信頼を目的と述べる向きに reliance の語そのものを足す —— GPL の「in reliance on」が ACD の向きに数えられ、承認済みに無いはずの向きが在ると出る",
    "file": ROOT / ".github" / "scripts" / "measure_gap_claim.py",
    "find": "r\"\\b(?:intend\\w*|purpose)\\b\"",
    "replace": "r\"\\b(?:intend\\w*|purpose|reliance)\\b\"",
},
    {
    "name": "Check 421: 明示の smooth をテンプレートリテラル (`smooth`) で、reduced-motion を問い合わせない file に書く —— 引用符 2 種しか見ず、バッククォートの値は素通りしていた",
    "file": ROOT / "js" / "ai-page.js",
    "find": "export function createAIPage({ h, createIcon, State, Router, CONSTANTS, announce }) {",
    "replace": "export function createAIPage({ h, createIcon, State, Router, CONSTANTS, announce }) {\n    const _scrollOpts = { behavior: `smooth` };",
},
    {
    "name": "Check 422: TODO の絞り込みの select の onchange を onChange にし、id を外す —— h() はイベント名を小文字にするので働くハンドラなのに、小文字の onchange しか見ず走査から落ちていた",
    "file": ROOT / "js" / "apps.js",
    "find": "                            id: 'todo-filter',\n                            'aria-label': 'TODO を絞り込み',\n                            onchange: (e) => {",
    "replace": "                            'aria-label': 'TODO を絞り込み',\n                            onChange: (e) => {",
},
    {
    "name": "Check 422: インポートモードの select の id を外し、ハンドラの本体に { id: 1 } を置く —— props の全文から id: を探したので、ハンドラの中の object の id をコントロールの id と読んでいた",
    "file": ROOT / "js" / "settings-page.js",
    "find": "h('select', { class: 'input', id: 'settingsImportMode', 'aria-label': 'インポートモード', onchange: (e) => { settingsImportMode = e.target.value; } },",
    "replace": "h('select', { class: 'input', 'aria-label': 'インポートモード', onchange: (e) => { const o = { id: 1 }; settingsImportMode = e.target.value; } },",
},
    {
    "name": "Check 476e: census の誤命中の行から param の 1 本 (LGPL-3.0-or-later) を落とす —— (c) の「モデル・パラメータを名指しする許諾は 0 本」は判定した集合に依るのに、判定の行と表の列を照合していなかった",
    "file": ROOT / "LICENSES" / "ACD-1.0.gap-census.md",
    "find": "`LGPL-2.1-or-later`、`LGPL-3.0-only`、`LGPL-3.0-or-later`: *\"numerical parameters",
    "replace": "`LGPL-2.1-or-later`、`LGPL-3.0-only`: *\"numerical parameters",
},
    {
    "name": "Check 476e: 生成器の READ_MISHITS の art4 から IPA を外す —— 生成器は取得し直した日にしか走らないので、読んだ集合の定数と census の判定の行がずれても気付かなかった",
    "file": ROOT / ".github" / "scripts" / "generate_gap_census.py",
    "find": "\"art4\": {\"CECILL-2.1\", \"IPA\"},",
    "replace": "\"art4\": {\"CECILL-2.1\"},",
},
    {
    "name": "Check 266: JSON-LD の AudioObject の description を 3 字 (BGM) にする —— 型の一覧が 4 型の完全一致で、description を持つ AudioObject / DigitalDocument / Article / PropertyValue を見ていなかった",
    "file": ROOT / "index.html",
    "find": "\"description\": \"AI-generated portfolio background music asset for the AI-Driven PM Portfolio by Yuta Yokoi.\",",
    "replace": "\"description\": \"BGM\",",
},
    {
    "name": "Check 468w: errata の 1 件の \"as adopted on 2026-11-03\" を外し、採った日の文をいまの草案の文として引く —— 草案の文が試作で変わったのに、errata は採った日の文を「1.4 draft」として引き続けていた",
    "file": ROOT / "LICENSES" / "ACD-1.0.errata.md",
    "find": "1.4 draft as adopted on 2026-11-03: *\"Permission under the Covered Rights stands here on three foo",
    "replace": "1.4 draft: *\"Permission under the Covered Rights stands here on three foo",
},
    {
    "name": "Check 468w: 草案の前文の 1 語を変える (Covered Rights → Covered Right) —— errata が「1.4 draft」として引く逐語が、いまの草案に在るかを照合していなかった",
    # 2026-11-24 (fc・ライセンスの mutation 256 件の全数の当て直しで MISSED): 1.4 の確定と提出対象の切り替えで前提が外れたので付け替えた
    "file": ROOT / "LICENSES" / "ACD-1.0.errata.md",
    "find": "*\"Section 3 surrenders the Covered Rights\"*",
    # 1 字を落とす形 (Rights → Right) は部分文字列として本文に在り続けるので、動詞を変える
    "replace": "*\"Section 3 waives the Covered Rights\"*",
},
]

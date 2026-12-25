# check-repository-consistency-map.md

```
Last-Updated  : 2026-06-16
Maintained-By : AI agents under Yuta Yokoi (横井雄太) orchestration
Track         : v80+ staged major update (Phase 2 — 「Docs 7 Phase」全完了 + Final audit 漏れ 4 補完 で 全 137 ファイル 1-to-1 docs)
Subject       : .github/scripts/check_repository_consistency.py（≈4,000 行・全 Check）の構造地図（Check 総数の正値は total-check-runbook.md §9）
Canonical-Ref : AI2AI.md (canonical) / docs/architecture/total-check-runbook.md / repository-maintainability-map.md
Status        : 本 increment で新設。物理分割はまだ行わない（本文書は分割の準備＝カテゴリ化と helper 識別）。
```

> **正本階層:** `AI2AI.md` が canonical、`llms-full.txt` が ground truth。本ファイルはそれらに従属するアーキテクチャ文書であり、矛盾時は上位を正とする。
> **本文書の目的:** `check_repository_consistency.py` は検証基盤の中核でありながら約 4,000 行へ肥大化している。将来この巨大スクリプトを安全に分割するための **準備地図** として、(1) 全 Check を機能カテゴリへ分類し、(2) 共有ユーティリティ（helper）と抽出候補を識別し、(3) 分割の際に守るべき不変条件を明文化する。**本 increment では物理分割は行わない**（`改善文書.md` §5.4 の推奨順「いきなり分割しない → map を作る → その後 lib 抽出可否を判断」に従う）。

---

## 0. このスクリプトを「いきなり分割してはいけない」理由

> **2026-07-05 更新**: owner 合意 C-first で **check.py 分割トラックを開始**（Phase 1 PoC = PR #577 完了）。ただし本節の「雑に分割するな」原則は不変で、**段階分割（1 カテゴリずつ・verify で 45/70/105 緑を確認・一撃分割厳禁）**で進める。確立した安全パターンは §4「更新（2026-07-05）」を参照。以下は分割時に守る原則。

`check_repository_consistency.py` は、このリポジトリの安全性の前提そのものである。AI が実装し人間が統制するという運用は、`npm run verify`（全 BLOCKING/ADVISORY 整合チェック + lint + CSS lint + 構文チェック。総数の正値は total-check-runbook.md §9）が緑であることに全面的に依存している。ここを雑に分割すると、CI の信頼性が静かに崩れ、「壊れていないつもりで壊れている」状態を招く。したがって分割は、(a) まず本マップで全チェックの責務とカテゴリを把握し、(b) 共有 helper を識別し、(c) helper だけを `lib/` へ切り出せるかを Python import path・GitHub Actions・ローカル実行の三者で検証し、(d) 既存入口 `python3 .github/scripts/check_repository_consistency.py` を維持する、という順序を厳守する。

加えて、このスクリプト自身が **Check 45** によって自己整合を機械強制されている点に注意が要る。Check 45 は「docstring の番号付きインベントリ」と「コード本体の `# ── N.` セクション見出し」が 1..N で連続一致することを BLOCKING で検査する。したがって分割で個別チェックを別ファイルへ移すと、Check 45 の前提（インベントリと本体セクションが同一ファイル内で対応する）が変わる。分割を行うなら Check 45 の検査対象も同時に再設計する必要があり、これが「helper（番号を持たない補助関数）の抽出から始めるのが安全」である理由でもある——helper は Check 45 の番号体系の外にあるため、抽出しても 45 の前提を壊さない。

---

## 1. 共有ユーティリティ（helper）— 番号を持たない基盤関数

スクリプト冒頭に、全チェックが依拠する小さな helper 群がある。これらは Check 番号を持たず、`lib/` への最初の抽出候補である（Check 45 の番号体系の外にあるため、抽出が 45 の自己整合を壊さない）。

| helper | 役割 | 抽出容易性 |
|---|---|---|
| `check(condition, msg_ok, msg_fail, blocking=True)` | 全チェックの結果記録器。`errors`/`warnings` リストへ積み、`blocking` で BLOCKING/ADVISORY を分ける | 中（グローバル `errors`/`warnings` への副作用があるため、状態を引数化するか collector オブジェクト化が要る） |
| `read(path)` | テキストファイル読み取り（UTF-8） | 高（純関数に近い） |
| `read_bytes(path)` | バイナリ読み取り | 高 |
| `extract(pattern, text)` | 正規表現で最初のグループを取り出す | 高（純関数） |
| `_csp_sri_hash(content)` | CSP 用 SHA-256 ハッシュ計算（Check 7b/7c が依拠） | 高（純関数。`hashlib` のみ） |
| `_repo_member_paths()` | 追跡対象パスの列挙（Check 37 が依拠） | 中（ファイルシステム走査） |
| モジュール定数 `ROOT` | リポジトリルート（`Path(__file__).resolve().parents[2]`） | — （全チェックの基準点。`lib/` 化時は引数で渡す設計が要る） |

**抽出順の指針:** `read` / `read_bytes` / `extract` / `_csp_sri_hash` のような純関数を最初に `.github/scripts/lib/` へ切り出すのが最も安全である。`check()` は副作用（グローバルリストへの追記）を持つため、抽出するなら collector を明示的に渡す形へ設計変更が要る。`ROOT` は全チェックの基準点なので、分割時は各モジュールへ引数注入する。

---

## 2. 全 Check の機能カテゴリ分類

全チェックを 6 つの機能カテゴリへ分類する。各カテゴリは、将来 `lib/` 分割を行う場合の自然なモジュール境界の候補でもある（例: `lib/version_checks.py` / `lib/aio_checks.py` …）。ただし前述の通り、本 increment では分割しない。

### カテゴリ A — バージョン整合（version sync）

ポートフォリオのバージョン番号が、HTML・JS・manifest・SW・sitemap の全所で一致していることを守る。version bump を atomic に行うための単一ソース整合の核。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 1 | `ai:version`（index.html）== `Pipeline-Version`（AI2AI.md） | BLOCKING |
| 2 | `ai:version` == `SITE_CONFIG.VERSION`（main.js） | BLOCKING |
| 3 | `mcp.json` の `server.version` メジャー == `ai:version` | BLOCKING |
| 17 | `ai:last-modified`（index.html）== `SITE_CONFIG.LAST_UPDATED`（main.js） | BLOCKING |
| 18 | `sitemap.xml` root `<lastmod>` == `ai:last-modified` | BLOCKING |
| 19 | `sw.js` の `CACHE_NAME` バージョン == `ai:version` | BLOCKING |
| 21 | llms エイリアス各ファイルの `Last-Updated` 同期 | BLOCKING |

### カテゴリ B — AIO 正本層 invariants（AIO canon integrity）

`llms*` / `AI2AI.md` / JSON-LD / manifest / canary など、AIO 正本層の byte 同一性・構造妥当性・クロス整合を守る。AIO 戦略の機械可読な権威性を支える。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 4 | llms 4 エイリアスが byte-identical | BLOCKING |
| 5 | `.well-known/index.json` == `.well-known/agent-skills/index.json`（byte-identical） | BLOCKING |
| 11 | `aio_monitoring.py` summary に `enabled_engines` / `total_cited_count` | BLOCKING |
| 14 | v1→v74 canonical 宣言が index.html か AI2AI.md に存在 | BLOCKING |
| 15 | Project Pages の robots/.well-known 制約が文書化されている | BLOCKING |
| 22 | AI2AI.md の Session Record 見出しが昇順（2026-11-12・監査 #188: 番号が 1 ずつ増えることを見る。`<=` だったので重複が通った） | BLOCKING |
| 24 | llms-full.txt の `Last-Updated` が AI2AI.md の 7 日以内かつ v75-v78 floor 以上。**2026-11-08**: llms-full.txt の冒頭の `**Last-Updated:**` も `## Last-Updated` の節と同じ日であることを見る（取り出して使っていなかった）。日付が読めなければ warning ではなく RED | BLOCKING |
| 25 | `aio-monitoring-log.json` に `evidence_policy` キー（attempt_log_only honesty）。**2026-11-08（Check の監査 #191）**: 宣言の値も同じ file の run から導いて照合する（`confirmed_citation_events` = status が ok で cited が true の結果の数、`current_status` が `attempt_log_only` なのはそれが 0 のときだけ）。key の在否しか見ず、件数を捏造しても、実際に観測されて 0 のままでも緑だった。file が無い・読めないときは warning ではなく RED | BLOCKING |
| 26 | `aio-manifest.json` の archive role #1-#N が AI2AI-archive.md の最大 Session Record と一致。**26a（2026-11-08）**: 範囲の中の欠番と重複も RED（両端しか比べず、中の 1 件が消えても role の範囲のまま緑だった） | BLOCKING |
| 27 | llms-full.txt の現行制約文脈に stale な C1–C6 が無い（C1–C7 であるべき）。**2026-11-08**: 範囲の記号を問わず読む（en dash の 2 文字列しか探さず、`C1-C6` や `C1〜C6` を素通りしていた） | BLOCKING |
| 31 | `Claude2Claude.md` が AI2AI.md の現行最大 Session Record を参照 | BLOCKING |
| 32 | index.html の `application/ld+json` ブロックが妥当な JSON | BLOCKING |
| 33 | Zenn featuring 層が canonical な記事 slug 集合 + PRIMARY を共有 | BLOCKING |
| 44 | AIO provenance canary トークンの published 面と monitor 面のクロス整合（44a/44b/44c） | BLOCKING |
| 49 | index.html JSON-LD の `Person.worksFor` ↔ Organization linkage 整合（宙吊り防止） | BLOCKING |

### カテゴリ C — 配信・SEO・クローラ面（delivery / SEO / crawler surface）

sitemap・robots・CSP メタ・og メタ・GitHub Pages 配信制約など、公開面の妥当性を守る。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 6 | `style.css` に stale な "Current release: v73" / "NEXT_PLANNED_RELEASE" マーカーが無い | BLOCKING |
| 7 | index.html の CSP メタが inline suppressor スクリプトより前にある | BLOCKING |
| 7b | index.html CSP が inline suppressor を hash で許可（live 内容から再計算） | BLOCKING |
| 7c | index.html CSP が inline speculation rules を hash で許可（live 内容から再計算） | BLOCKING |
| 8 | index.html に `<meta http-equiv="X-Content-Type-Options">` が無い（ヘッダ専用制御） | BLOCKING |
| 9 | `sitemap.xml` が妥当な XML | BLOCKING |
| 20 | index.html に `og:image:width` / `:height` / `:alt` | BLOCKING |
| 34 | doc の `Last-Updated` がその sitemap `<lastmod>` と一致（honest dating） **2026-11-02**: `<loc>` は `<canonical>/<path>` の完全一致で照合（旧形は末尾一致で `/llms.txt` が `.well-known/llms.txt` にも一致し、正しい方が先に並んでいたので偶然合っていた）。 | WARNING |
| 35 | `robots.txt` が sitemap.xml へ解決する `Sitemap:` ディレクティブを宣言 | BLOCKING |
| 36 | `sitemap.xml` に未来日付の `<lastmod>` が無い | WARNING |
| 39 | 同一プロジェクトの sitemap `<loc>` がすべて commit 済みファイルへ解決（crawler 404 防止）。さらに project `<loc>` が **1 件以上存在**することを強制（`_sm_checked > 0` ガード＝gutted/空 sitemap が「all 0 URLs resolve」で vacuous pass するのを防ぐ・AIO/SEO 中身消失検出） | BLOCKING |
| 53 | index.html の全 `modulepreload` href がリポジトリ実体ファイルへ解決（dangling preload 404 防止） | BLOCKING |

### カテゴリ D — 歴史記述・honesty（historical-claim hygiene）

「72 回」「70 超」など、過去の主張・回数表現が現行記述に紛れ込まないことを守る。proof-of-work の事実性を保つ。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 12 | 現行記述ファイルに stale な "72回/72回以上" が無い（履歴行は除外） | BLOCKING |
| 13 | "70超" が履歴/ログ文脈にのみ出現 | BLOCKING |

### カテゴリ E — 構造パース・CI 配線・ツール整合（structural parse / CI wiring / tooling）

JSON/YAML/XML/Python の構文妥当性、package.json ↔ lockfile、lint 配線、ESLint flat-config、Playwright 版数など、ビルドレス配信を支えるツールチェーンの整合を守る。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 10 | `.github/scripts/*.py` と、追跡されたほかのすべての `*.py`（2026-12-22 から・`.github/scripts` の外の道具 —— Codex の `check_boundaries.py` が最初）が構文エラーなくパース。**2026-11-11**: compile して SyntaxWarning（文字列の無効なエスケープ・将来の版で SyntaxError）も誤りにする（ast.parse は通る。checks_tooling.py の docstring の `\s` がこれだった） | BLOCKING |
| 23 | `.github/workflows/*.yml` と `dependabot.yml` が YAML 構文エラーなし | BLOCKING |
| 37 | 生成物/キャッシュ（node_modules / __pycache__ / *.pyc / test-results 等）が追跡されていない | BLOCKING |
| 38 | package.json ↔ package-lock.json 整合（lockfileVersion 3・名前・版・devDeps・private・runtime 依存ゼロ） | BLOCKING |
| 40 | CSS lint 実行経路の衛生（40a: devDeps に stylelint / 40b: check_css_stylelint.py が node_modules/.bin 参照 / 40c: npx を documented fallback に保持） | BLOCKING |
| 41 | AIO monitoring log ↔ manifest の atomic-commit 不変条件 | BLOCKING |
| 46 | package.json `lint`/`lint:js` が同一 JS ファイル集合を被覆し、ディスク上 root ∪ js/ と一致（46a/46b）。加えて `lint:js` が syntax-gate runner `.github/scripts/check_js_syntax.mjs` に配線されていること（46c＝存在≠配線）と、bare `node --check <file>` の形へ戻していないこと（46d）を強制。**46d の根拠は実測**: bare 形式は 40 file 中 35 file（ESM 構文を持つ全 file）で構文エラーを報告せず exit 0 する（node が .js を CommonJS として parse し、失敗後の module 再 parse の SyntaxError を報告しないため）。`"type":"module"` を足す一行修正は e2e spec 62 file が `require()` 依存のため採れない | BLOCKING |
| 47 | main.js ⇄ js/ 各モジュールの ESM import/export bijection と葉性（47a/47b/47c・現行 **24 モジュール**（Stage 5-c〜5-s + 5-l + 5-q + 5-r で最終完遂）をループ検査・named-list export 対応） | BLOCKING |
| 48 | `update-playwright-snapshots.yml` が PR 作成ステップを含む場合に `contents:write` + `pull-requests:write` を宣言（権限結合） | BLOCKING |
| 50 | ESLint flat-config 移行不変条件（50a: eslint.config.mjs 存在 / 50b: lint が旧 eslintrc フラグ非使用 / 50c: .eslintrc.json 不在） | BLOCKING |
| 51 | active runbook の Playwright baseline 生成版数が `@playwright/test` pin と一致 | BLOCKING |
| 54 | package.json の `eslint` と `@eslint/js` が同一メジャー（ESLint v10 系での解決衝突防止） | BLOCKING |
| 55 | architecture-validation.yml の lint 対象が package.json と整合（`shopt -s globstar` 有効化または `npm run lint(:js)` 利用 — Stage 5-j vacuous-gate 防止） | BLOCKING |
| 56 | js/ 葉モジュールの factory パターン引数被覆（factory export → main.js で createXxx 呼出を機械強制・Stage 5-j 隠れ ReferenceError class 防止） | BLOCKING |
| 57 | index.html modulepreload 集合 と `_modules47` 集合の完全一致（modulepreload 漏れ／余計 preload の双方向 drift 検出） | BLOCKING |
| 58 | e2e/portfolio.spec.js の ALL_ROUTES と main.js の switch case 集合一致（未訪問ルートに残る hidden runtime error class 防止） | BLOCKING |
| 59 | file-size-budget.md §2 表 と §4 BUDGET-DATA の集合一致（人間可読／機械可読のドキュメント drift 防止） | BLOCKING |
| 60 | ESLint warning baseline 回帰監視（file-size-budget.md の `<!-- ESLINT-BASELINE-DATA <N> -->` を真値に） | **ADVISORY** |
| 61 | 各 js/ 葉モジュールが factory pattern を export する場合、docstring に "factory pattern" マーカーを含む（抽出経緯のドキュメント drift 防止） | BLOCKING |
| 62 | aio-manifest.json `entity.canonical_url` と llms-full.txt の `Canonical URL:` 値完全一致（AIO entity identifier の cross-surface 整合性） | BLOCKING |
| 63 | robots.txt `Sitemap:` URL origin・aio-manifest entity origin・sitemap.xml 全 `<loc>` origin の完全同一化（crawler discovery alignment） | BLOCKING |
| 64 | check-repository-consistency-map.md Check 番号がカテゴリ間で一意（番号衝突 / Stage 5-l クラス防止） | BLOCKING |
| 65 | docs/architecture/*.md `Last-Updated:` + docs/files/*.md mirror `last-updated:` (YAML) 値が ISO-8601 `YYYY-MM-DD` 形式厳守（honest-dating 強化。143 ミラー全面へ scope 拡張・Check 97 が presence、本 Check が format を担う責務分離） | BLOCKING |
| 66 | index.html `<title>` に entity primary identifier（`yuta` または `横井`）を含む（AIO branding anchor） | BLOCKING |
| 67 | 全 .github/workflows/*.yml に top-level `permissions:` ブロック明示（CWE-275 防止 / security baseline） | BLOCKING |
| 68 | .github/dependabot.yml が `npm` + `github-actions` 両 ecosystem を update 対象に含む（月次更新の保証） | BLOCKING |
| 69 | Node-version 3 宣言の整合: package.json `engines.node`（許容範囲）が CI workflow の `node-version` pin を含み、**かつ `.nvmrc`（nvm use のローカル開発版）が CI pin と同 major で一致**することを強制。3 宣言のいずれかが drift すると nvm ローカルと CI で実行 Node が分裂する silent env mismatch（eslint/playwright で顕在化しうる）を防ぐ | BLOCKING |
| 70 | total-check-runbook.md §9 「consistency Check 総数」値が実装の最大 Check 番号と一致（cross-document 整合）。**2026-11-11（監査 #15）**: 同じ行の「（最大番号 N。」も読み、`**N**`・最大番号・実装の最大値の 3 つが一致することを見る（比べている性質を 2 度目に述べる数に読む者が無く、Check 109 は §9 を走査から外すので、行を上げたときに黙って古くなった） | BLOCKING |
| 71 | file-size-budget.md §4 BUDGET-DATA の各 path が実在（Check 52 silent-skip 防止） | BLOCKING |
| 72 | file-size-budget.md ESLint baseline 値が sanity ceiling 200 以下（Plan A 絶対防衛線） | BLOCKING |
| 73 | index.html の accessibility / Core Web Vitals の HTML 属性の契約（下の 73a〜73c の 3 部） | BLOCKING |
| 73a | index.html `<link rel="preload">` に `as=` 属性必須（preload 仕様準拠） | BLOCKING |
| 73b | index.html 全 `<img>` に `alt=` 属性必須（WCAG 1.1.1 Level A） | BLOCKING |
| 73c | hero image preload に `fetchpriority="high"`（LCP 契約） | BLOCKING |
| 74 | `.github/scripts/_lib_io.py` が 4 public 関数（read / read_bytes / extract / csp_sri_hash）を export | BLOCKING |
| 75 | docs/incident-artifacts/README.md が配下 artifact を全て列挙（inventory governance） | BLOCKING |
| 76 | .claude/settings.json が完全自走の安全境界 denies（AI2AI.md STEP 3「越えない安全境界」）を宣言: self-permission-widening 防止 `Edit/Write(.claude/settings.json)` / 破壊的操作 `git push --force`・`-f`・`rm -rf` / 全 stage 事故防止 `git add .`・`-A`・`--all` / C6 binary 保護 `*.webp`・`*.mp3`。とりわけ settings 自己編集 deny が消えると AI が自己権限拡張でき人間の制御境界が崩壊するため最重要。**2026-11-11（監査 #124〜#126）**: deny の要素の部分文字列ではなく、「その境界を越える見本の操作（`git push --force origin some-branch`・`rm -rf build`・`Write` で `yuta.webp` など）に deny の規則が当たるか」で見る（Edit / Write を別々に、settings.local.json も）。規則を狭めても（`Bash(git push --force origin main)`）、Edit と Write の片方を消しても通っていた。settings.json は mutation で書き換えない（権限の設定は一時的にも触らない）ので、非 vacuity は一時ディレクトリの写しで 3 通り（force-push を main に狭める / `Write(*.webp)` を消す / settings.local.json の deny を消す）がすべて RED になることを確かめた | BLOCKING |
| 77 | .claude/commands/*.md 全 slash-command に frontmatter + description。**2026-11-11（監査 #127〜#130）**: frontmatter の値を 1 行の中だけで読み、引用符を外して空なら欠落とする（`^description:\s*\S` は改行をまたぎ、空の `description:` が次の行のキーの字で満たされていた） | BLOCKING |
| 78 | .claude/agents/*.md 全 sub-agent に frontmatter + name + description、かつ `name` == ファイル名 stem（docs がファイル名で参照する agent を Claude が name で解決できる identifier-coherence。dangling reference 防止）。**2026-11-11（監査 #127〜#130）**: frontmatter の値を 1 行の中だけで読み、引用符を外して空なら欠落とする（`^description:\s*\S` は改行をまたぎ、空の `description:` が次の行のキーの字で満たされていた）。name は値の全体が stem / ディレクトリ名と一致すること（最初の語だけを取り、`name: aio-guardian v2` を一致と読んでいた） | BLOCKING |
| 79 | .mcp.json が JSON parse 可能かつ mcpServers dict を含む（存在時 BLOCKING、不在 ADVISORY） | BLOCKING |
| 80 | .claude/skills/*/SKILL.md 全 skill に frontmatter + name + description、かつ `name` == 親ディレクトリ名（Check 78 と同型の identifier-coherence）（存在時 BLOCKING、不在 ADVISORY）。**2026-11-11（監査 #127〜#130）**: frontmatter の値を 1 行の中だけで読み、引用符を外して空なら欠落とする（`^description:\s*\S` は改行をまたぎ、空の `description:` が次の行のキーの字で満たされていた）。name は値の全体が stem / ディレクトリ名と一致すること（最初の語だけを取り、`name: aio-guardian v2` を一致と読んでいた） | BLOCKING |
| 81 | WebP XMP に `aio:OrganizationName` / URL / Role / StartDate 4 field（binary AIO layer Organization 強制） | BLOCKING |
| 82 | MP3 ID3 に `AIO:Organization` / URL / Role / StartDate TXXX frame 4 件（binary AIO layer Organization 強制） | BLOCKING |
| 83 | aio-manifest.json `entity.affiliation` に 5 field（organization_name / url / named_position / role_name / start_date） | BLOCKING |
| 84 | README.md に Organization 名（`日本経営` または `Nihon Keiei`）を含む | BLOCKING |
| 85 | Claude2Claude.md 「現在状態」セクションに Organization handoff 記述 | BLOCKING |
| 86 | aio-manifest.json `entity` に 9 field (name/name_ja/name_alt/role/canonical_url/authoritative_context/disambiguation/architecture/affiliation) | BLOCKING |
| 87 | CLAUDE.md + Claude2Claude.md 両方に entity name + canonical URL + Organization 名 | BLOCKING |
| 88 | LICENSE に Copyright + entity name + canonical URL + Organization | BLOCKING |
| 89 | CONTRIBUTING.md + CODEOWNERS + CHANGELOG.md 3 ファイル存在 + entity name | BLOCKING |
| 90 | .claude/CLAUDE.md + .claude/README.md 両方に entity name + Organization 名 | BLOCKING |
| 91 | WebP XMP `ModifyDate`/`MetadataDate` + MP3 `AIO:MetadataLastModified` + manifest `last_metadata_update` の 4 日付フィールドが全て同一日 (C6 derived-value 同期契約) | BLOCKING |
| 92 | CLAUDE.md + AI2AI.md C6 文言に「derived-value auto-update」or「derived value」例外条項記載 | BLOCKING |
| 93 | aio-manifest.json top-level `last_metadata_update` が ISO-8601 で存在 (central anchor) | BLOCKING |
| 94 | `update_aio_digests.py` + `update_binary_aio_organization.py` が `_lib_io` 日付 helper を import (B1/B2 責務契約) | BLOCKING |
| 95 | `_lib_io.py` が `now_iso8601` / `update_webp_xmp_dates` / `update_mp3_metadata_date` の 3 helper を export (6 案 共通実装) | BLOCKING |
| 96 | Phase 1 shipped code 33 件が `docs/files/<path>.md` で 1 対 1 doc 化（Phase 7 骨格・新規追加時の漏れ防止） | BLOCKING |
| 97 | `docs/files/*.md` 各 doc に必須 frontmatter (file / audience / last-updated / canonical-ref)、かつ `file:` 値が mirror 自身の派生ソースパス (docs/files/<path>.md → <path>) と一致（copy-paste で `file:` を更新し忘れ「別ファイルを指す mirror」が通過する silent drift を防ぐ identifier-coherence。Check 78/80 と同型） | BLOCKING |
| 98 | `docs/files/*.md` 各 doc に必須 6 セクション見出し (What/Why/How/Constraints/Change impact/Audience-specific notes) | BLOCKING |
| 99 | `docs/files/README.md` (inventory) と `docs/files/_template.md` (template) が両方存在 | BLOCKING |
| 100 | theme-init.js ハードコード storage キー ↔ js/constants.js STORAGE_KEY / js/brand.js KEY 一致（100a/100b。FOUC 防止 pre-paint が main.js ESM ロード前に走るため import 不可ゆえの意図的複製・silent first-paint drift 防止） | BLOCKING |
| 101 | style.css に forced-colors (Windows HCM) の outline-based focus fallback 存在（HCM で box-shadow 非描画ゆえ box-shadow のみの focus 表示消失 = WCAG 2.4.7/1.4.1 違反を防止。render-neutral ゆえ §3 baseline ゲート非該当） | BLOCKING |
| 102 | 核心運用ポリシー（AI 自走全振り / 人間は制御・監査のみ）が canon に明記（102a: AI2AI.md STEP 3 Operating Model marker / 102b: CLAUDE.md §7 参照 / 102c: 「AI proposes, human disposes」献策ポリシー / 102d: 「No terminal "done" state」継続改善ポリシー＝AI の自発停止・完了宣言を禁止 / 102e: 「Infinite improvement＝改善は無限・完璧は存在しない」真理＝AI が「収束/枯渇」の自己判断を下すことを禁止・padding ガードは増分粒度のみ / 102f: 「reflect-then-organize」＝非自明増分前に簡潔な見解(pros/cons・レンズ確認)を出す品質ステップを AI2AI.md Operating Model + CLAUDE.md §5 に明記＝枯渇誤謬(102e)の打破。2026-06-21 に人間ゼロ入力で AI が 10 案自己生成→6 案自走可能と判明し実証）。核心ガバナンス契約の silent drift を防止 | BLOCKING |
| 103 | style.css に `@media (prefers-contrast: more)` 高コントラスト fallback 存在（WCAG 1.4.11 強化。render-neutral ゆえ §3 baseline ゲート非該当） | BLOCKING |
| 104 | npm から呼ばれる全 `.github/scripts/*.py`（package.json `scripts` から導出・hardcode せず）が `sys.version_info < (3, 10)` guard を持つ（PEP 604 `str \| None` 等の 3.10+ 構文を使うため、guard 無しでは Python 3.9 で cryptic な `TypeError` が import 時に出る。明示エラーで止める guard の silent 除去を防止＝AI-agnostic onboarding 保護） | BLOCKING |
| 105 | check-repository-consistency-map.md ↔ 実装の Check 番号 bijection（map の `\| N \|` 行が実装 `# ── N.` セクションと完全一致。alpha sub-check は整数に正規化）。Check 45（docstring↔section）の cross-document 版で、新 Check 追加時の map 行足し忘れ drift を構造的に防止 **2026-11-12（監査 #12 / #13）**: 実装は本体から `checks_docs_mirror.py` へ移した（本体は予算 950 行ちょうどだったため）。実装した番号はどれも枝番でない `\| N \|` の行を持つこと（7b / 7c が 7 の行の代わりになっていた。73 の行を足した）、各区間が自分の番号を名指す check 呼び出しを AST 上に持つこと（見出しのコメントだけの区間も実装と数えていた・499 区間すべて満たす）を足した。mutation 2 件・旧版は MISATTR / SURVIVED。 | BLOCKING |
| 106 | `.nvmrc`（ローカル dev 契約）の Node major が全 `.github/workflows/*.yml` の `node-version` pin と一致し、pin 同士も単一 major に揃う。Check 69（engines が pin を許容するか）を補完し、ローカルと CI の interpreter 分裂を防止 | BLOCKING |
| 107 | total-check-runbook.md §11「CI workflows overview」が全 `.github/workflows/*.yml`（backtick 引用の filename）を過不足なく列挙（doc ↔ ディスク bijection）。workflow 追加/削除時の索引 drift を防止。Check 75（incident README）/ 105（check-map）の CI workflow 面版 | BLOCKING |
| 108 | 全追跡ファイル（`git ls-files`・docs/files 自身除く）が `docs/files/<path>.md` の 1-to-1 ミラーを持ち、各ミラー（README.md inventory / _template.md 除く）が実 source を持つ（完全 bijection）。Check 96 は Phase-1 shipped-code 33 件のみ強制ゆえ、残り ~100 ミラーの欠落/orphan drift を本 Check が構造的に閉じる | BLOCKING |
| 109 | 現在状態を語る living 文書の全面（root CLAUDE.md / README.md / CHANGELOG.md / Claude2Claude.md / .claude/CLAUDE.md / .claude/README.md / .claude/agents/*.md / .claude/skills/*/SKILL.md / .claude/commands/*.md / runbook §9 以外 / 本 map）が、現在の Check タリーを prose にハードコードする drift（「総数」直書き / 「総数は _N_ まで成長」/ 「all _N_ Checks」/ 「consistency _N_ Check」/ 「Check count」直書き）を禁止。歴史層（per-increment changelog の maintainability-map / extraction-map・Session Record・improvement-notes・decision・docs/files ミラー）は point-in-time 記録ゆえ対象外。PR #68 が runbook/map を drift-proof 化した後も再発（PR #68 自身が §11 に新 stale 値を混入）したため機械強制化。正値は §9（Check 70 強制）を単一権威とし他所は §9 への pointer に置換 | BLOCKING |
| 110 | e2e の `A11Y_ROUTES`（axe a11y テストの対象）の hash 集合が `ALL_ROUTES`（route-render の網羅集合）の hash 集合と完全一致。新ルートを ALL_ROUTES に足したのに A11Y_ROUTES へ足し忘れる「a11y 未検証ルート」coverage gap を防ぐ（Check 58 の a11y 面版） | BLOCKING |
| 111 | e2e/portfolio.spec.js が `waitForLoadState('networkidle')` を screenshot regression テスト以外で使わない（許容は直後数行に `toHaveScreenshot` がある screenshot テストのみ）。networkidle は外部 Google Fonts / service worker SWR の background fetch で idle 到達せず CI で 30s ハングする flake クラス（PR #132 で root-fix）の再導入を防ぎ、behavior テストは `domcontentloaded` + expect auto-wait で同期させる | BLOCKING |
| 112 | Shipped-JS IME composition guard。112a（精密）=js/apps.js の全 Enter-submit ハンドラ（task/todo/ai 入力）が `e.key === 'Enter'` を判定する行に `Composing`（`!e.isComposing` または `!todoComposing`）を併記（task=PR #151 / ai=PR #152 で修正）。112b（一般網）=apps.js 以外も含む全 shipped JS module で `e.key === 'Enter'` を持つ file は同 file 内で IME ガード（isComposing/Composing）を参照する。日本語 IME 変換確定の Enter が未確定テキストの誤 submit や画面遷移を起こす footgun を全 shipped JS で構造封じ（拡張時に command-palette.js の未ガード Enter を発見・修正）。Enter ハンドラ 0 個は vacuous-gate として fail | BLOCKING。**検出は記法の族**（receiver 名を問わず `.key ===/!== 'Enter'` / `.code ===/!== 'Enter'\|'NumpadEnter'` / `.keyCode ===/!== 13`）で行い、走査対象に root の `main.js` も含む。初版はリテラル `e.key === 'Enter'` 1 綴りだけを見ており、**同義の別綴りハンドラを丸ごと見逃していた**（実測: `if (ev.key !== 'Enter') { return; }` を leaf module に注入しても 112a/112b とも GREEN だった）。honest な射程: `['Enter'].includes(x.key)` 等の集合判定や 中間変数経由の比較は追わない（静的 regex の限界）。**Enter 判定・ガード参照の双方をコメント除去後のコードで判定**する（112b は file 単位で `Composing` の出現を見るため、実ハンドラを無ガード記法へ書き換えても直上の WHY コメントが `isComposing` に言及していると GREEN のままだった＝実測。Check 403 の changelog コメントと同じ「説明文が Check を vacuous にする」class） |
| 113 | model-agnostic 正典 AI2AI.md（STEP 5.5）と Claude router CLAUDE.md（§5）の**双方**が handoff-first commit/PR 規律（テーマ束ね PR ×`gh pr merge --rebase` ×commit 数は OUTPUT）をマーカー（rebase + no-padding 条項）で保持。オーナーがリポジトリ核として正式採用したルールが、どちらかの canon から silent に消えて squash/粗 commit へ退行するのを防ぐ | BLOCKING |
| 114 | e2e/portfolio.spec.js に `test.only` / `describe.only` が無い。`.only` が残ると Playwright がその 1 件のみ実行し他を全 skip → CI が緑のまま suite 空洞化（false-green footgun = vacuous-gate の裏返し）。デバッグ用 `.only` の commit 漏れを禁止 **114b（2026-11-02）**: `playwright.config.cjs` が `forbidOnly: !!process.env.CI` を持つ —— 静的検査は綴りを探すので `test .only(` 等を素通りする。runner は実際の使用で止める（CI 条件で exit 1・非 CI で通常実行を実測）。 | BLOCKING |
| 115 | index.html CSP meta が hardening baseline を維持: `script-src` 等に `'unsafe-inline'`/`'unsafe-eval'` が無く（inline は sha256 hash + `'unsafe-hashes'` で許可）、`default-src 'self'` / `object-src 'none'` / `base-uri 'self'` が存在。CSP 弱体化（XSS 防御無効化）の高影響セキュリティ退行を防ぐ（Check 7 の position/hash に対する runtime-policy 面） | BLOCKING |
| 116 | playwright.config.cjs の `reuseExistingServer` が `false`（`: true` 不在）。true だと既存 dev server を再利用し commit 前の stale 状態を検証 → CI が false-green 化する vector を防ぐ | BLOCKING |
| 117 | playwright.config.cjs の `toHaveScreenshot.maxDiffPixelRatio` が sanity ceiling 0.05 以下。§3 baseline ゲートの許容を silent に緩めて本物の視覚 regression を見逃す退行を防ぐ | BLOCKING |
| 118 | 全 shipped route（e2e ALL_ROUTES の name を正規化＝Check 58 が main.js と結ぶ権威）が js/page-meta.js の PAGE_META に metadata を持つ（PAGE_META keys ⊇ routes）。route が PAGE_META に無いと applyMeta が early-return し title/desc/JSON-LD が出ない silent AIO/SEO gap を防ぐ（PAGE_META↔ALL_ROUTES↔main.js coherence 三角形を閉じる） | BLOCKING |
| 119 | 各葉 factory `createX({ ...deps })` が署名で受け取る全依存名が、同ファイル冒頭 docstring の【依存（引数で注入）】節に列挙されている（word-boundary 照合）。Session #20 で手修正した factory docstring 依存 drift（aidk-rails/apps/components/pages が注入依存を docstring から欠落）の class を再発防止。docstring は次 AI の onboarding substrate（低 onboarding コスト＝トークン持続性の柱）で、署名↔docstring 乖離は誤った依存契約を読ませる onboarding 税＝flywheel 劣化要因 | BLOCKING。**119a = 署名 ⟹ docstring / 119b = docstring ⟹ 署名（逆方向）**。119 単独では「docstring が実在しない依存を宣言している」drift を素通りしていた（実測: #908 で編集スクリプトが途中失敗し docstring だけ先に `announce` を宣言・署名は未更新のまま GREEN だった）。次の AI は docstring を onboarding substrate として読むため、架空依存の宣言は実装を読むまで気付けない誤った契約を教える。119b は箇条書き先頭の識別子のみを見るので、除去済み依存の括弧書きや「window グローバル経由」等の非識別子は無視する（現行 repo で false-positive 0 を実測してから導入） |
| 120 | shipped JS+CSS の byte-weight 合計（main.js + js/**/*.js + style.css）が file-size-budget.md の PERF-BUDGET-DATA ceiling 以下。§3(B) で pixel screenshot を advisory 化し page-weight 保護が薄くなったのを byte-weight 軸で補う（行数予算 Check 52 とは別軸 byte≠line）。runaway bloat（巨大ファイル誤コミット等）= download/parse 負荷（LCP/CWV）増を BLOCKING 捕捉。正当成長は rationale 付きラチェット | BLOCKING |
| 121 | owner-facing STATUS.md（スマホ用 BLUF・「オーナーが repo を見ない」gap を埋める）が generate_status.py で authoritative ソースから機械生成された内容と byte 一致（regenerate-compare・AIO digest と同思想）。hand-edit/stale な dashboard = 誤情報＝flywheel 劣化を防ぐ。修正は `npm run status` | BLOCKING |
| 122 | private source document（office/文書/アーカイブ形式 = pdf/docx/doc/xlsx/pptx/rtf/odt/ods/odp/pages/key/numbers/csv + zip/7z/rar/tar/gz/tgz）が一切 tracked されない（`git ls-files` 権威・画像 png/jpg/webp は正規利用ゆえ対象外）。本人の経歴書類原本は抽象化済み docs/evidence/real-work-claims.md 生成のためのローカル入力に過ぎず、commit すると機微 PII（実名以外の個人特定情報・顧客/案件名・年収・労働条件）漏洩になる。.gitignore のブランケット ignore と二重防御で、明示 add の取りこぼし・将来の再投入を BLOCKING 捕捉 | BLOCKING |
| 123 | 運用モデル記述の coherence（site↔AIO）。123a=js/components.js が現運用モデル marker（現在の運用モデル + Claude Code + 自走）を保持、123b=llms-full.txt が（Current Operating Model + Claude Code + self-driving）を保持。Session #21 で是正した「対話型 Claude」drift が公開 surface で旧記述へ巻き戻るのを防ぐ（canon は 102a-f が別途強制・本 Check はその公開 surface 版）。**123b（2026-11-08）**: 2 語は「Current Operating Model」の段落の中で探す（file 全体の別々の場所で探しており、段落を対話型へ巻き戻しても通った） | BLOCKING |
| 124 | site 視覚テキストの匿名性ガード。124a=視覚 page renderer（js/components.js / pages.js / apps.js）で実名「横井雄太」が属性 context（alt/data-entity/data-ai-entity/aria-）以外の bare な h() テキスト行に出ない。124b=同 renderer が実名系 entity 定数（AUTHORITATIVE_NAME/JAPANESE_NAME）を参照しない（js/identity.js の「UI→DISPLAY_NAME only」契約を機械強制し識別子経由の漏れ path を封じる）。サイト UI は一般向けに「yuta」へ匿名化し実名は AIO/entity 層（sr-only/JSON-LD/meta/属性/llms-full・meta-management の AUTHORITATIVE_NAME 等）のみ、という二層を保つ（Session #21 で AI が視覚本文へ実名漏れ→即是正した class を構造封じ）。**走査範囲は導出**（全 `js/*.js` + `main.js` − 役割 allowlist: 定数を定義する `js/identity.js` と AIO meta 層の `js/meta-management.js`）。旧実装は `["js/components.js","js/pages.js","js/apps.js"]` のハードコード 3 file で、Stage 5 の葉抽出以降に視覚 renderer が home-page / projects-page / project-detail-page / hiring-risk-page / ai-knowhow-page / settings-page / ai-page / pomodoro-page / quiz-renderer / ui-components / command-palette / mobile-drawer へ広がっても追従せず、**匿名性ガードが守るべき面のほとんどを見ていなかった**（実測: 実名リテラルを持つ `js/home-page.js` が対象外。そこでの出現は alt/data-entity の正当な AIO 属性ゆえ実漏洩は無かったが、bare テキストで書けば GREEN のまま通っていた。走査対象 3 → 28 file）。導出化で「**新規 renderer は既定で守られる**」極性へ反転（Check 361 の exists⟹registered と同じ反転）。契約を説明する WHY コメントが識別子名を含むだけで違反になる false-positive を避けるためコメントを除去してから走査する（実測: main.js の責務分離コメント 3 行が該当）。行コメント除去の正規表現は `(?<!:)` 付きで URL の `https://` を削らない（Check 412 で踏んだ罠） | BLOCKING |
| 125 | dead-constant guard。js/constants.js の各キー（top-level + nested `[A-Z_]+:`）が他 shipped JS から最低 1 回参照される。Session #21 で除去した never-activated 定数（POMODORO_LOCK_TTL/SAVE_INTERVAL）class の再蓄積を防ぐ。ALL-CAPS snake ゆえ参照 grep は誤マッチしにくく、コメント言及も "not dead" 扱い（保守的 under-flag） | BLOCKING |
| 126 | ESLint bug-catcher safety-net presence。eslint.config.mjs が recommended pure bug-catcher の代表 safety-net 集合（no-import-assign/no-unsafe-finally/no-invalid-regexp/no-const-assign/valid-typeof/use-isnan/no-fallthrough/no-cond-assign/getter-return 等）を保持する。recommended 非継承方針ゆえ bug-catcher の silent 欠落が実バグを CI に素通させる #186 class（no-dupe-keys 欠落で quiz バグ流出）を、Check 50d の単体保護に加え安全網全体で構造封じ | BLOCKING |
| 127 | AIO digest tool binary re-bake guard。update_aio_digests.py が WebP/MP3 の内部日付メタ（XMP/ID3）再書き込みを `_binary_edited()`（`git diff --quiet HEAD -- <path>` による実編集判定）でガードすることを presence で強制。旧実装は binary entry の存在だけで毎回発火し、無関係なテキスト digest（週次 aio-monitoring ログ）更新のたびに binary hash を変えて manifest に記録する一方ワークフローは書き換えた binary を git add しないため commit 境界で manifest↔binary が毎週 desync し次 PR の BLOCKING digest gate を赤化させていた class（f2335ce 根治）を構造封じ | BLOCKING |
| 128 | Command palette ↔ router app-route bijection。command-palette（js/command-palette.js）の `hash: 'apps/<app>'` NAV と router（js/router.js）app whitelist（task/todo/pomodoro/ai/notes）を**双方向一致**強制。(a)欠落(router-palette)=Cmd/Ctrl+K から到達不能（Markdown notes app が本 Check 追加まで欠落）/ (b)余剰(palette-router)=router 未登録 entry の選択が not-found へ飛ぶ dead Cmd+K entry（旧 Check は片側のみで本方向を素通し・#788 class）。router whitelist を source of truth に set-equality を強制 | BLOCKING |
| 129 | Topbar data-action button double-fire guard。topbar の menuBtn/themeBtnTop/bgm-btn-top は data-action を持ち AIDK ActionDelegator が単一 delegated click で処理するため、main.js init がこれらに直接 `addEventListener('click')` を付けないことを presence-negative で強制。両方付けると 1 クリックで二重発火し theme 2 段送り / drawer 二重 open による scroll 先頭ジャンプ / BGM 二重 toggle になる実バグだった。ActionDelegator 単一経路契約を守る | BLOCKING |
| 130 | Live-input oninput focus-loss guard。shipped JS の `oninput:` ハンドラ本体を brace-balance で抽出し `State.update(` を呼ばないことを強制（`State.updateSilently(` は許可）。State.update→notify→render() の全再描画が #content を clear し focused input を毎キーストローク破棄する focus-loss class（quiz 検索 / Markdown notes 使用不能の実バグ）を、per-input e2e に加え全 oninput で構造封じ。高頻度 live-input は updateSilently + sub-DOM 手動更新 | BLOCKING。**検出は 2 記法（h() prop `oninput:` と `addEventListener('input', …)`）を、コメント除去後のコードで**行い、名前付きハンドラ参照（`oninput: handleSearch`）は同 file 内の定義本体を解決して解析する。走査対象に root の `main.js` も含む。初版はリテラル `oninput` だけを見ており **同義の addEventListener 記法を丸ごと見逃し**（実測: 毎キーストローク全再描画で focus を破棄する実バグそのものが GREEN）、さらに**コメント中の `oninput` 言及まで数えて**無関係な関数本体を誤解析していた（実測: ハンドラ実数 4 に対し 8 と報告）。honest な射程: 別 module で定義されたハンドラや動的生成は追わない |
| 131 | Service-worker decodeURIComponent guard。sw.js は全 fetch を intercept し各 pathname を normalizePath→decodeURIComponent に通すため、不正な % エスケープ URL（`/portfolio/%`）で URIError を throw すると SW fetch ハンドラが uncaught error になる。normalizePath が decodeURIComponent を try/catch でガードすることを brace-balance + presence で強制。SW は e2e 困難ゆえ e2e/Check ガードが無かった修正の回帰ガード | BLOCKING |
| 132 | AIO evidence ↔ sitemap discoverability（2026-11-01: コメントを除いた sitemap の `<loc>` 値と正規 URL の**完全一致**で照合。旧形の部分文字列照合はコメント内の散文と `.well-known/llms.txt` の末尾で満たされ、llms.txt / llms-full.txt のエントリを消しても緑だった）。aio-manifest.json に authoritative evidence として登録された text doc（.md/.txt/.json）が sitemap.xml の `<loc>` にも掲載されることを強制。manifest は doc を権威宣言するが sitemap 未掲載だと sitemap 経由の crawler が到達できない silent discoverability gap（real-work-claims.md / AI2AI-archive.md が登録済なのに sitemap 欠落だった）を構造封じ。binary（.webp/.mp3）は除外 | BLOCKING |
| 133 | AIO guard script wiring。aio-guard.js（AIO asset-anchor の lifecycle monitor & self-repair）が index.html から `<script src="./aio-guard.js">` で実際に load されることを強制。mirror-bijection は FILE 存在しか見ないため script タグを消すと file は残り verify 緑のまま monitor だけが silent 無効化される（従来は非ブロック CI advisory のみ捕捉）。「guard file 存在 ⟹ guard 配線済」を invariant 化し AIO self-repair monitor の回帰を構造封じ | BLOCKING |
| 134 | Root script wiring completeness。index.html が依存する root script（theme-init.js / karte-init.js / main.js）を `<script src>` で load し続けることを強制。Check 133 と同様 mirror-bijection は FILE 存在しか見ず、タグ除去は silent に劣化する（theme-init.js=FOUC 防止・screenshot advisory ゆえ e2e 非捕捉 / karte-init.js=analytics 無音停止 / main.js=SPA entry）。error-suppressor.js は inline ゆえ Check 7/7b、aio-guard.js は Check 133 が担当。「root script 存在 ⟹ 配線済」を残る外部 root script へ invariant 化 | BLOCKING |
| 135 | Stylesheet wiring。index.html がローカル stylesheet style.css を `<link rel="stylesheet" href="./style.css">` で load し続けることを強制。Check 133/134 と同 class で最も影響大 — link 除去でサイト全体が未スタイル化するが behavior e2e は content presence しか見ず screenshot は §3(B) advisory ゆえ silent。style.css 存在（Check 108）と byte 予算（Check 52/120）は強制済だが `<link>` 配線は未被覆だった。外部 font stylesheet は graceful degradation ゆえ対象外。「style.css 存在 ⟹ link 済」を invariant 化 | BLOCKING |
| 136 | demoRoute ↔ router app whitelist coherence。store.js normalizeProject の demoRoute whitelist が router.js の `[...].includes(app)` app whitelist と集合一致することを強制。router に app が増えた（A 群 notes 追加）のに store 側が未更新だと、その app を demoRoute に持つプロジェクトを import した際に silent に null 化しデモボタンが消える（Check 128 / #139 と同じ data-fidelity loss）。両配列を parse し「router が app X をサポート ⟹ X は有効な demoRoute」を invariant 化 | BLOCKING |
| 137 | router app whitelist ↔ main.js render switch coherence。router.js が `apps/<app>` を route.name `app-<app>` に解決する whitelist と、main.js renderer switch の `case 'app-<app>':` 集合が bijection であることを強制。Check 128(cmdk)/136(store) は router whitelist の「提供側」を縛るが「消費側」の main.js switch は ALL_ROUTES 経由(Check 58)でしか間接的に縛られず、router+cmdk+store だけ更新して main.js/ALL_ROUTES を忘れると全 Check 緑のまま apps/<app> が silent に 404 化する gap を直接 edge で封じる。「router が app X を route 可能 ⟹ main.js が app X を描画可能」を invariant 化（app-route coherence mesh の欠落 edge） | BLOCKING |
| 138 | Sidebar app-nav ↔ router app whitelist bijection。Sidebar(js/components.js) lab-nav の `path: 'apps/<app>'` と router whitelist を**双方向一致**強制。(a)欠落(router-sidebar)=常設左ナビから到達不能（A 群で notes を AppsPage/palette #257 に足したが sidebar 足し忘れの実 UX バグ）/ (b)余剰(sidebar-router)=router 未登録 link のクリックが not-found へ飛ぶ dead nav link（旧 Check は片側のみ・#788 class）。set-equality 強制（Check 128 の sidebar 版） | BLOCKING |
| 139 | AppsPage app index ↔ router app whitelist bijection。canonical「アプリ一覧」index である AppsPage(js/components.js) の `const apps = [...]` 配列(`id: '<app>'`)が router whitelist と**双方向一致(bijection)**することを強制。palette(128)/sidebar(138) と並ぶ 3 つ目の app-route producer。(a)欠落(router-AppsPage)= app が route 可能なのに canonical index から発見不能 / (b)余剰(AppsPage-router)= router 未登録 card の「開く」が not-found へ飛ぶ dead 404 card（旧 Check は (a) 片側のみで (b) を素通していた）。3 producer 面(palette/sidebar/AppsPage)を全て router whitelist に追従させ app-route coherence mesh を閉じる | BLOCKING |
| 140 | Settings demo selector ↔ router app whitelist coverage。Settings の手動追加フォーム(js/apps.js SettingsPage)の Demo `<select>`(onchange が settingsNewDemo を書き込む)の非空 `value: '<app>'` オプションが router whitelist と集合一致することを強制。これは「手動作成プロジェクトが demoRoute に持てる app」を決める WRITE 面で、store(Check 136)/router/main.js/cmdk/sidebar/AppsPage に新 app を足してもここを忘れると、その app は demo として silent に選択不能になる(notes が #257/#292/#293 で忘れられたのと同一再発クラス)。空の「Demoなし」option は許可。全 routable app をプロジェクト demo として選択可能に保つ | BLOCKING |
| 141 | Default-project slug & id uniqueness。store.js の defaultProjects(`proj("pNN","slug",…)` seed)の id 集合と slug 集合がともに衝突無しであることを強制。ProjectDetailPage は `find(p.slug===slug)` で先頭のみ返すため重複 slug は後者の詳細ページを silent に到達不能化する(#154 class)。user-added は addProjectManual が runtime で slug-suffix dedup するが hardcoded defaults は無保護で、将来のデータ編集で重複を入れると silently-unreachable なプロジェクトを出荷してしまう gap を機械封じ | BLOCKING |
| 142 | Playwright e2e gate covers its own toolchain。playwright-regression.yml(BLOCKING behavior e2e gate)の pull_request paths filter に package.json + package-lock.json が含まれることを強制。e2e ツールチェーン(@playwright/test runner / @axe-core/playwright a11y + transitive deps)は manifest にあり、その bump は shipped-site ファイルを変えずに e2e 挙動を変えうるが、trigger に manifest が無いと dep bump 時に behavior gate が skip され未検証で出荷される(実例 PR #318)。file-exists≠file-wired class の CI-trigger 版(cf. Check 133/134/135) | BLOCKING |
| 143 | Auto-digest workflow covers every digested manifest file。.well-known/aio-manifest.json が sha256 付きで登録する全 evidence file(source_of_truth/supporting_evidence/observational_evidence の repo-relative path)が auto-update-aio-digests.yml の push paths に literal か `prefix/**` glob で被覆されることを強制。digested file が paths に無いと main 上で編集しても digest が自動再生成されない producer/consumer drift(実例: real-work-claims.md が Session #21 で manifest 追加されたが workflow paths 未追加)。file-exists≠file-wired class(cf. Check 132/142)。**2026-11-11（監査 #57 / #58）**: paths を GitHub の path filter の意味で読む（上から順に当て、最後に当たった形が決める・`!` は除外・`*` は / を越えず `**` は越える）。以前は否定の形を読まず literal と `prefix/**` だけを被覆と数え、`!docs/evidence/**` を足しても緑だった。あわせて push の branches が main を含むことを見る | BLOCKING |
| 144 | Digest-regen tool's file map matches the manifest。update_aio_digests.py の MANIFEST_PATH_TO_LOCAL dict(digest 再生成 tool が refresh できる file 集合の正本)の key 集合が manifest の digested-path 集合と bijection であることを強制。143 が workflow の発火を保証する一方、発火後 tool が refresh できるのは本 dict の file のみ。manifest entry に sha256 があり dict key が無いと該当 digest が再計算されず BLOCKING check_aio_digests.py が auto-fix 不能になる。digest-automation chain(paths→tool-dict→manifest)の consumer 側エッジ(cf. Check 143)。**2026-11-11（監査 #59）**: 対応表の値も見る —— 値は `ROOT / "a" / "b"` の形で、つないだ path が key と一致すること（key だけを比べると、値が別の file を指していても通り、道具はその別の file の digest を manifest の key へ書いた） | BLOCKING |
| 145 | GitHub Actions are pinned to a full commit SHA。.github/workflows/*.yml の全 `uses: owner/repo@ref` の ref が 40-hex commit SHA に pin されている(mutable tag @v6 / branch @main なし)ことを強制。版数タグは可変で上流の tag 移動・侵害で repo を変えずに別コードが実行されうる supply-chain risk を封じる(第三者 action が最大 attack surface)。local `./` action は exempt。`# vN` コメントは残り dependabot(Check 68)が pin を最新化。Check 67/76/115 と同 security-baseline の supply-chain 版。**2026-11-11（監査 #55 / #56）**: step の先頭の `- uses:` の形と引用符で囲んだ ref も読む（行の先頭の語が `uses:` のときしか読まず、`- uses: owner/action@v1` は素通りしていた）。`docker://` の image は除外せず `@sha256:<64 hex>` の digest で pin することを求める（理由の記述なく丸ごと除外し、`docker://alpine:latest` も通していた）。今日の workflow は 22 件とも従来の形で緑 | BLOCKING |
| 146 | Default projects' relatedProjectIds are referentially intact。defaultProjects(store.js)の各エントリの relatedProjectIds に列挙される全 id が実在 default project id を参照することを強制。dangling 参照は SILENT — 関連プロジェクト UI が autoRelatedCandidates(類似度 fallback)で欠落を埋め section は populated に見えるため curator の明示的関連付けが無症状で失われる(graceful-fallback が bug を masking する class)。project-id 集合と relatedProjectIds 配列内 pNN 参照を収集し dangling 0 かつ参照>0(非 vacuous)を検証。Check 141(uniqueness)の兄弟で referential integrity を守る。**2026-11-11（Check の監査 #183）**: proj() の呼び出しを括弧の深さで引数に分け、13 番目の relatedIds の配列の要素を全部読む（全要素が整った `pNN` の配列しか拾わず、1 つでも綴りの崩れた id があると配列ごと参照から消え、dangling 0 と出ていた）。文字列でない要素と、引数の数が足りない呼び出しも RED | BLOCKING |
| 147 | Speakable cssSelector tokens point to live shipped elements。js/meta-management.js の SPEAKABLE_SELECTORS (JSON-LD SpeakableSpecification の route ごとの AIO 配線) の各 selector が指す #id / .class token が、shipped DOM 面 (index.html ∪ js/*.js ∪ main.js のうち meta-management.js 自身を除く) に literal で実在することを強制。dangling は SILENT (SpeakableSpec は配信されるが voice assistant が node を見つけられず抽出空振り＝console error なし・behavior e2e 非検出の AIO 精度劣化)。同ファイル L152-156 [FIX] コメントが過去の手動修正履歴(.hero-tagline/.core-thesis 除去/.role-split-table→#role-split-table)を残す demonstrated bug-class だが未 systematize だった。配列リテラル内文字列のみを抽出 (route 名 key を取り込まない)、generic catch-all (h1 / [data-speakable] / .sr-only / .sr-only[data-ai-entity] と属性のみセレクタ) を exempt、非 generic 0 件なら vacuous-fail。dead selector の class を構造封じ。**2026-11-08（Check の監査）**: selector の全部の `#id` / `.class` を記号どおりに見る（id は `id: 'x'` / `id="x"`、class は class 属性の語か classList）。複合・子孫・タグ付きの selector も読む。index.html の静的 JSON-LD と JS のコメントは読まない（JSON-LD は同じ cssSelector を宣言していて、それ自体が語を満たしていた）。旧版は先頭の 1 つを記号を捨てた語の境界で探しており、5 つの形を素通りしていた | BLOCKING |
| 148 | SITE_CONFIG.ARTICLE_ROUTES ⊆ PAGE_META keys (Article JSON-LD route coherence)。main.js SITE_CONFIG.ARTICLE_ROUTES の全 route 名が js/page-meta.js の PAGE_META top-level keys に存在することを強制。dangling は SILENT — applyMeta が早期 return し fullTitle/desc が空のまま、injectStructuredData は (PAGE_META を参照せず) Article JSON-LD を空 headline/description で注入する不整合 AIO surface (console error 無し・behavior e2e 非検出)。Check 147 (dangling Speakable selector) と同 AIO 配線軸の兄弟で、Article 注入 route が必ず PAGE_META 由来 metadata を持つことを保証。ARTICLE_ROUTES が空 / 抽出不可 / PAGE_META が空 / dangling >0 なら fail | BLOCKING |
| 149 | Canonical URL three-way coherence。canonical URL の 3 declaration surface (index.html `<link rel=canonical>` href / aio-manifest.json entity.canonical_url / main.js SITE_CONFIG.CANONICAL_URL) が byte-identical であることを強制。drift は SILENT に AIO entity identity を破壊 — AI crawler が複数 canonical signal を見て entity を一つの URL に anchor できず AIO surface 全体が崩れる。Check 62 (manifest ↔ llms-full.txt) が既存ゆえ残る 2 edge (link[rel=canonical] と SITE_CONFIG) を本 Check が固定し canonical 配線を triangle で閉じる。trailing slash / origin も完全一致必須 | BLOCKING |
| 150 | og:url ↔ canonical URL coherence。index.html `<meta property=og:url>` content と `<link rel=canonical>` href が byte-identical であることを強制。drift は SILENT — OG/social card preview (LinkedIn/Slack unfurl/Twitter/Discord) が canonical link と別 URL を提示し AI/social crawler の entity 識別に drift。Check 149 の canonical-URL invariant を最も外部 mention の多い OG surface に拡張 (149 が internal 3 surface・150 が external 1 surface)。og:url か canonical が抽出不可 / drift なら fail | BLOCKING |
| 151 | e2e test() title uniqueness。e2e/portfolio.spec.js の全 `test('...')` title が一意であることを強制。重複 title は Playwright reporter で silent 上書き / 同名混在で結果区別不能になり vacuous-test-pair を生む (片方の fail が他方の pass で masked / 期待の出処不明)。test() 直接呼び出しのみ対象 (.skip/.fixme/.describe は対象外)。e2e 空 / 重複 >0 で fail。Check 111/114 と同じ test-health 軸 (vacuous-gate 防止) の補強。題名抽出は引用符リテラルに加え backtick テンプレート（パラメタライズド loop）も対象で、後者は `${…}` を正規化したパターン 1 件として数える（旧実装はテンプレートが不可視で、同一パターンの loop を 2 つ書いても重複を検出できなかった）。**2026-11-11（監査 #108）**: 題名は `test(` の後の最上位のカンマまでの式を読み、`+` でつないだ文字列を連結する（最初の閉じ引用符までを題名にすると、`'…' + '…'` の題名は前半だけで比べられた。e2e/quiz.spec.js も連結で書く）。文字列でない項と `${…}` は `${}` にする。今日の 435 件は同じ数で一意 | BLOCKING |
| 152 | `<html lang>` ↔ JSON-LD inLanguage coherence。index.html の `<html lang>` 属性と全 JSON-LD `"inLanguage"` 宣言 (index.html ∪ main.js ∪ js/meta-management.js) が同一の言語コードであることを強制。drift は SILENT — AI/SEO crawler が conflicting な言語 signal を見て primary language を誤分類し、言語スコープ検索 (Google site: lang filter / AI search) と AIO で discovery が劣化する。全 surface から値を集めて単一集合の cardinality 1 を検証 (canonical 言語が一つに保たれる)。<html lang> 抽出不可 / inLanguage 0 件 / 集合サイズ ≠ 1 で fail | BLOCKING |
| 153 | og:image / twitter:image origin uses canonical URL prefix。index.html の `<meta property=og:image>` と `<meta name=twitter:image>` content URL が `<link rel=canonical>` href を prefix として持つことを強制。drift は SILENT — social/OG card preview が別 origin の image を提示し entity-asset coupling を破壊・stale や third-party image を見せうる。Check 149/150 の canonical-URL invariant を image surface (OG/Twitter card の視覚部分) に拡張。両 meta 必須・片方でも canonical prefix から外れたら fail | BLOCKING |
| 154 | description 3-way presence + og/twitter coherence。index.html の og:description と twitter:description が byte-identical (card preview 同尺)、`<meta name=description>` も presence 必須。drift は SILENT — LinkedIn/Slack 等 OG consumer と Twitter 等 twitter: consumer が同じ page を別 card text で見せ entity narrative が split する。`<meta name=description>` は SERP/AI crawler 向けに intentionally 長文ゆえ og/twitter と一致は強制しない (presence のみ vacuous-guard)。3 meta のいずれか欠落 / og≠twitter なら fail。**2026-11-08**: 3 つの description を `_lib_io.html_tags` で属性の順と引用符を問わず読む（`[^"']+` は値の中の `'` で取り出しを切り、その先を比べていなかった） | BLOCKING |
| 155 | og:title ↔ twitter:title byte-identical。index.html の og:title と twitter:title content が byte-identical であることを強制 (card preview 同尺 title)。drift は SILENT — LinkedIn/Slack OG consumer と Twitter で別 headline を見せ entity の見え方が split する。Check 154 (description coherence) の title 軸兄弟。`<title>` tag は SERP vs card で intentionally 異なる尺ゆえ scope 外で og/twitter pair のみ強制。両 meta 必須・drift で fail | BLOCKING |
| 156 | og:type valid enumeration + og:site_name presence。index.html の og:type が valid OG type enumeration ('website' or 'article'・meta-management.js dynamic injection / SITE_CONFIG.ARTICLE_ROUTES で扱う唯一の type 集合) であり、og:site_name meta が presence + 非空 であることを強制。og:site_name 欠落 = card preview から site 識別子が消える / og:type invalid = article-vs-page 区別が失われ social crawler が generic fallback。presence + enumeration sanity の二段。Check 148 (ARTICLE_ROUTES) の dynamic 注入軸を補完する static surface 検証 | BLOCKING |
| 157 | Mobile / PWA baseline meta presence。index.html の `<head>` に非交渉 baseline meta 5 件すべて存在 (`<meta charset>` / `<meta name=viewport>` / `<meta name=theme-color>` / `<link rel=icon>` / `<link rel=apple-touch-icon>`) を強制。silent 削除で behavior e2e にほぼ非検出のまま劣化する: viewport=モバイルズーム破綻 / icon=タブ globe / apple-touch-icon=iOS ホーム追加が screenshot / theme-color=アドレスバー default / charset=文字化けリスク。presence-only (内容 scope 外) の vacuous-removal guard。**2026-11-08**: `html_tags` で読み、`<noscript>` / `<template>` の中のタグを数えない（script の動くブラウザでは素のテキスト）。属性の順と rel の複数の語も問わない | BLOCKING |
| 158 | Google Fonts preconnect / dns-prefetch presence (CWV first-paint guard)。index.html が Google Fonts への preconnect 2 件 (fonts.googleapis.com + fonts.gstatic.com) + dns-prefetch 1 件 (fonts.googleapis.com) を保持することを強制。silent 除去は LCP/FCP を ~100-200ms 劣化させる (DNS+TLS+handshake 分) が、console error も behavior-test signal も出ず、後で bisect しづらい (壊れていない・ただ遅い)。3 marker いずれか欠落で fail。**2026-11-08**: 157 と同じく文書の木に入る link だけを、属性の順を問わず読む | BLOCKING |
| 159 | JSON-LD `@context` cross-surface coherence。全 JSON-LD `@context` 値 (index.html 静的 ∪ main.js 動的 ∪ js/meta-management.js 動的) が canonical 値 'https://schema.org' 単一に揃うことを強制。drift (trailing slash / http: / 別 vocabulary URL) は SILENT — JSON 自体は parse できるが AI/SEO crawler が schema vocabulary を recognize できず structured-data signal 全体が unknown 扱いで崩壊する。全 surface から値を抽出し set cardinality 1 + 期待値一致を検証。0 件 / drift で fail。**2026-11-08（Check の監査 #95）**: index.html の静的な JSON-LD はブロックごとに `@context` が `https://schema.org` であることも見る。値を全面で pool して 1 件でも在れば通る形では、主ブロック（Person / Organization / WebSite …）が `@context` を失っても別のブロックの値で満たされ、どの Check にも捕まらなかった | BLOCKING |
| 160 | sw.js hardcoded paths share the canonical URL pathname。sw.js の hardcode する `/<segment>/...` 形式の絶対パス (AIO_FILES 等) が、index.html `<link rel=canonical>` href の pathname と同じ first segment を使うことを強制。drift は SILENT — GitHub Pages の project rename / canonical URL の path 変更で SW は登録され続けるが hardcoded paths が incoming request URL と一致せず SW 介入層を silent に miss する。文字列リテラル中の `/foo/...` quoted のみ対象。literal `/` (root) は skip。canonical pathname 抽出不可 / drift >0 で fail | BLOCKING |
| 161 | robots.txt User-agent: * baseline (no full-site disallow)。robots.txt が `User-agent: *` を持ち、そのブロック内に `Disallow: /` (全 site 拒否) が無いことを強制。silent な `Disallow: /` 化は全 generic crawler (AI + search) からの deindex を意味し AIO-first サイトには category-collapse。behavior e2e は localhost に走るため crawl policy の劣化を検出できない。robots.txt を RFC 9309 のグループの意味で読み (`_lib_io.parse_robots_groups`: 連続する `User-agent:` 行は 1 グループ / `#` は行のどこからでもコメント)、`*` を含むグループに全サイト Disallow (`/` `/*` `/*$`) が無いことを強制する。2026-11-02 まで「次の `User-agent:` 行で閉じる」読み方で、`User-agent: *` の直後に別 agent 行を足すだけで素通りしていた | BLOCKING |
| 162 | `.gitignore` baseline ignore-rules for CI/build artifacts。`.gitignore` が node_modules/ / __pycache__/ / /test-results/ / /playwright-report/ / /blob-report/ の 5 ルール全て宣言することを強制。silent 削除は偶発 `git add` で CI artifact (数百 MB 級) や node_modules を staging に載せうる。Check 37 は tracked 後の artifact 検出だが本 Check は upstream gate 保護で artifact が staging に着く前に防ぐ。**2026-11-11（監査 #81）**: 規則の部分文字列ではなく、.gitignore を git の規則どおりに読み（コメントと空行を除き、最後に当たった行が決める・`!` は除外・`/` を含む形は根からの path）、見本の path（`node_modules/a.js` など）が無視されるかを見る。コメントにした規則も、後の否定で打ち消した規則も在ると数えていた。`git check-ignore` に問う形は、worktree が共有する `.git/info/exclude` の規則で .gitignore の欠けが隠れ、ローカルと CI で結果が割れたので使わない | BLOCKING |
| 163 | `<link rel=icon>` / `<link rel=apple-touch-icon>` href resolves to actual file。index.html の `<link rel=icon>` / `<link rel=apple-touch-icon>` の非 data: href が実在 repo file に resolve することを強制。dangling は SILENT — ブラウザ default globe icon に fall back / iOS Add-to-Home が縮小 screenshot にfallback。data: URI (inline SVG fallback) は exempt。canonical URL pathname を href から strip し repo-relative path に map。**2026-11-08**: link を `_lib_io.html_tags` で読み（`sizes=` を挟む link と `rel="shortcut icon"` を読んでいなかった）、href が file であることを見る（ディレクトリで通っていた） | BLOCKING |
| 164 | og:image / twitter:image content URL resolves to actual file。index.html の og:image / twitter:image content URL が実 repo file に resolve することを強制。dangling は SILENT — social/OG card preview が broken image を提示し console error も behavior-test signal も出ない。Check 153 (canonical URL prefix) と Check 163 (icon href resolves) を OG image surface に拡張 | BLOCKING |
| 165 | `.well-known/api-catalog` JSON + anchor canonical origin。`.well-known/api-catalog` が valid JSON + linkset array (≥1 entry) + 最初 entry の anchor URL が `<link rel=canonical>` href を prefix として持つことを強制。drift は SILENT に AI crawler の API endpoint discovery を破壊 (catalog は mcp.json / agent-skills / aio-manifest / llms-full への entry-point pointer)。JSON parse 失敗 / linkset 不在 / anchor drift で fail | BLOCKING |
| 166 | sitemap.xml `<loc>` URLs all start with canonical URL prefix。sitemap.xml の全 `<loc>` URL が `<link rel=canonical>` href を full prefix として持つことを強制。Check 63 は origin-only 整合だが、本 Check は canonical URL の full prefix (origin + base path) で揃える。drift (sibling project path 等) は SILENT — sitemap crawler が 404 する URL を index する。canonical / locs 抽出不可 / drift で fail | BLOCKING |
| 167 | `aio-monitoring.yml` weekly schedule presence。AIO 監視 workflow が `schedule.cron:` trigger を持つことを強制。silent 削除で週次 AIO discovery / citation observability loop が停止し observability データが stale 化 (workflow が単に発火しない silent 劣化)。schedule または cron rule 欠落で fail | BLOCKING |
| 168 | aio-manifest entity.architecture references C1/C2/C3 markers。aio-manifest.json `entity.architecture` 文字列が C1/C2/C3 constraint markers ("Vanilla JS", "IIFE", "ErrorBoundary") を含むことを強制。drift は SILENT に AIO entity の architectural identity 宣言を弱体化 (AI crawler が manifest 経由で本 site を Boring-Technology Vanilla JS SPA と認識できなくなる)。CLAUDE.md §1 architecture statement の manifest 側 mirror。marker 欠落で fail | BLOCKING |
| 169 | aio-manifest entity.role contains canonical role markers。aio-manifest.json `entity.role` list が CLAUDE.md §1 の canonical role identifier 3 件 ("AI-Driven PM", "IT Consultant", "KERNEL Framework Designer") を含むことを強制。drift は SILENT に AIO entity の professional role 宣言を弱体化 (AI crawler の entity disambiguation 精度劣化)。marker 欠落で fail | BLOCKING |
| 170 | aio-manifest entity.disambiguation negative-identity markers。aio-manifest.json `entity.disambiguation` 文字列が CLAUDE.md §1 の canonical negative-identity markers ("academic researcher", "diplomat", "artist", "patent inventor") を含むことを強制。drift は SILENT に disambiguation signal を弱体化 (AI crawler が学術研究者など同名の他 entity と conflate)。marker 欠落で fail | BLOCKING |
| 171 | index.html `ai:*` meta URL tags share canonical URL prefix。index.html の URL を持つ 4 つの `<meta name="ai:*">` (ai:context / ai:entrypoint / ai:canonical / ai:aio-manifest) が canonical URL prefix で始まり、ai:canonical は canonical 完全一致を強制。drift は SILENT に AIO meta layer を canonical URL family から desync させ AI crawler が ai:context / ai:aio-manifest を fetch して 404 で discovery 効果が崩壊する。canonical / 4 meta tag いずれかの欠落 / drift で fail | BLOCKING |
| 172 | aio-manifest entity name variants cover canonical identifiers。aio-manifest.json の entity.name + entity.name_ja + entity.name_alt が CLAUDE.md §1 canonical name identifier 4 件 ("Yuta Yokoi", "横井雄太", "Yokoi Yuta", "yuta") を網羅することを強制。drift は SILENT に AIO entity matching を弱体化 (AI crawler が drop された name variant で query しても本 entity が hit しない)。variant 欠落で fail | BLOCKING |
| 173 | js/identity.js AUTHOR canonical values。js/identity.js の AUTHOR constants が canonical 値を保持: DISPLAY_NAME='yuta' (視覚層 anonymity Check 124)・JAPANESE_NAME='横井雄太'・AUTHORITATIVE_NAME に "Yuta Yokoi" + "横井雄太" 含む。drift で entity-bearing JSON-LD (Person @type) や sr-only entity anchor が silent に壊れる。Check 172 (aio-manifest 側) の shipped JS 側 mirror | BLOCKING |
| 174 | `<meta name=theme-color>` values exist in style.css。index.html の全 theme-color content 値が style.css に literal で存在することを強制。drift は SILENT に OS chrome (モバイルアドレスバー / OS card) を visual brand から desync させ、アドレスバーが site が使わない色を表示する。theme-color 0 件 / 欠落で fail | BLOCKING |
| 175 | package.json `private: true` + name baseline。package.json が `"private": true` と `"name": "portfolio-aio"` を保持することを強制。silent 削除は `npm publish` を成功させ内部 dev config を public npm registry に流出させる security regression (console error 無し)。name は npm tool 識別の anchor。drift で fail | BLOCKING |
| 176 | index.html JSON-LD @id own-origin canonical prefix。index.html 静的 JSON-LD の全 `"@id": "URL"` のうち、URL が本サイト origin (yutapr0117-design.github.io) を含むものは canonical URL prefix で始まることを強制。external origin (例 nkgr.co.jp) は exempt。drift は SILENT に JSON-LD entity graph linking を破壊 (canonical path 変更時に #person/#webpage anchor が旧 prefix を引きずり AI crawler が graph を辿れない) | BLOCKING |
| 177 | llms-full.txt `**Version:**` matches main.js SITE_CONFIG.VERSION。llms-full.txt authority header の `**Version:**` 値が main.js SITE_CONFIG.VERSION と一致することを強制。drift は SILENT に AI-authoritative context の version 宣言を live site から desync させる (AI/agent が llms-full.txt を読み込んでも deploy 中の version と違う番号を信じる)。Check 1/2/3/19 の version-coherence mesh を llms-full.txt に拡張。version 抽出不可 / drift で fail | BLOCKING |
| 178 | `<meta name=ai:repository>` derives from canonical URL。`<meta name=ai:repository>` content URL が canonical URL から派生する GitHub repo URL (`https://github.com/<owner>/<repo>`) と一致することを強制。owner+repo は canonical URL の hostname 第 1 segment と URL path 第 1 segment から導出。drift は SILENT に AI crawler を別 repo へ誘導する | BLOCKING |
| 179 | `<meta name=ai:version>` matches main.js SITE_CONFIG.VERSION。index.html `<meta name=ai:version>` content と main.js SITE_CONFIG.VERSION が byte-identical であることを強制。drift は SILENT に AI-facing version signal を deploy 中の version から desync (AI agent が ai:version を読んで旧 release の挙動を期待し crawl)。Check 1/2/3/19/177 の version-coherence mesh を ai:* meta 軸に拡張 | BLOCKING |
| 180 | `<meta name=ai:last-modified>` matches main.js SITE_CONFIG.LAST_UPDATED。index.html `<meta name=ai:last-modified>` content と main.js SITE_CONFIG.LAST_UPDATED が byte-identical であることを強制。drift は SILENT に AI crawler の freshness signal を壊し recency-weighted retrieval (AI search ranking) に stale-view または不当に新しい view を見せる。Check 179 (ai:version) の timestamp 軸版 | BLOCKING |
| 181 | main.js SITE_CONFIG.LAST_UPDATED is strict ISO-8601 (YYYY-MM-DD)。LAST_UPDATED が strict `YYYY-MM-DD` かつ実在カレンダー日付であることを強制。free-form ('2026/05/31', '5/31/26' 等) は Check 180 (byte-identical) を素通りし ai:last-modified へ伝播するが AI/SEO crawler は ISO-8601 期待ゆえ freshness signal を drop / 誤 parse。中心 (SITE_CONFIG) で format を縛り downstream coherence (Check 91/180) が自動継承 | BLOCKING |
| 182 | ai:* meta URL endpoints resolve to actual repo files。index.html の `<meta name=ai:context>` / `<meta name=ai:entrypoint>` / `<meta name=ai:aio-manifest>` content URL が canonical URL prefix を strip した repo-relative path で実在 file に resolve することを強制。Check 171 (prefix のみ) は素通る path drift (file rename + meta 未更新) を捕捉し AI crawler の fetch 404 silent discovery 崩壊を防ぐ。Check 163/164 (icon/og:image resolves) の ai:* meta 軸版 | BLOCKING |
| 183 | sitemap.xml `<lastmod>` values are strict ISO-8601 YYYY-MM-DD。sitemap.xml の全 `<lastmod>` 値が strict `YYYY-MM-DD` regex + 実在カレンダー日付であることを強制。W3C Datetime / sitemap protocol は liberal format 許容だが locale-specific 形式は crawler の parser を silent に壊す。Check 65 (docs ISO-8601) / Check 181 (SITE_CONFIG.LAST_UPDATED ISO-8601) の sitemap 軸版 | BLOCKING |
| 184 | sw.js AIO_FILES paths resolve to actual repo files。sw.js の `AIO_FILES = [...]` 内の絶対パス全てが canonical URL pathname を strip した repo-relative path で実在 file に resolve することを強制。Check 160 (pathname 第 1 segment 整合) は素通る path tail drift (file rename + sw.js 未更新) を捕捉し SW が rename 後 endpoint を SWR で fetch して silent 404 する class を防ぐ。Check 182 (ai:* meta endpoint resolves) の SW 軸版 | BLOCKING |
| 185 | Canonical URL uses HTTPS scheme。index.html `<link rel=canonical>` href が `https://` で始まることを強制。`http://` drift は SILENT に SEO/security signal 劣化 (browser 'Not Secure' / crawler entity split / Mixed Content block)。Check 149 は 3-surface 一致を保証するが 3 surface 同時 HTTP 化を素通る scheme 自体の anchor | BLOCKING |
| 186 | `<meta name=author>` content contains canonical entity identifiers。index.html `<meta name=author>` content が canonical entity name 2 件 ("Yuta Yokoi" + "横井雄太") を共に含むことを強制。drift は SILENT に HTML 層 author signal を entity identity から desync させ generic SEO/HTML crawler が別 entity を見る。Check 173 (js/identity.js AUTHOR) / Check 172 (manifest entity name variants) の HTML <meta name=author> 軸版 | BLOCKING |
| 187 | og:locale language sub-tag matches `<html lang>`。index.html `<meta property=og:locale>` の language sub-tag (例 ja_JP → ja) が `<html lang>` 属性 (例 ja) と一致することを強制。drift は SILENT に OG crawler (LinkedIn/Slack/Facebook unfurl) と browser/SEO crawler へ別言語 signal を送り preview card が page と別 audience へ localize される。Check 152 (lang ↔ JSON-LD inLanguage) の og:locale 軸版 | BLOCKING |
| 188 | robots.txt Sitemap URL resolves to actual repo file。robots.txt `Sitemap:` directive URL が canonical URL pathname を strip した repo-relative path で実在 file に resolve することを強制。Check 63 は origin 整合のみで path tail drift (sitemap.xml rename + robots 未更新) を素通る。crawler は sitemap pointer を 404 で skip し sitemap 宣言 URL を index しない。Check 182/184 (ai:* / sw.js endpoint resolves) の robots.txt 軸版 | BLOCKING |
| 189 | crawler 宛て meta に noindex / none が無い。index.html のコメント外の**全ての** `<meta name=robots>` と bot 名の meta (`googlebot` / `bingbot` …・その crawler には robots より優先) の content をカンマ区切り token で読み、`noindex` / `none` を含まないことを強制 (negative invariant)。2026-11-02 まで先頭の robots meta 1 本だけを部分文字列で見ており、2 本目の robots meta と googlebot / bingbot 宛ての noindex は無検査だった。silent な noindex drift は全 search engine (Google/Bing/DuckDuckGo + AI search) からのサイト全 deindex = AIO discovery 致命傷で、browser/console/behavior e2e に non-visible。Check 161 (robots.txt full-site disallow guard) の HTML meta robots 軸版 | BLOCKING |
| 190 | `.nojekyll` file presence (GitHub Pages Jekyll bypass)。repo root の `.nojekyll` file 存在を強制。GitHub Pages は本 file が無いと Jekyll 処理を稼働させ `_` 始まりの file/directory (例 `docs/files/_template.md`、`_assets/`) を silent に skip し underscore-prefix path が 404 化する。homepage は描画されるため browser/console/behavior e2e に non-visible | BLOCKING |
| 191 | CNAME file absence (canonical URL is github.io subdomain)。repo root に `CNAME` file が存在しないことを強制 (negative invariant)。canonical URL は GitHub Pages subdomain ゆえ CNAME 追加は silent に deployment を custom domain へ redirect する (未所有→全 site 404 / 所有未設定→AIO entity canonical URL ↔ 実 URL 分裂で URL coherence Check が cascade 崩壊)。Check 190 (.nojekyll) と並ぶ GitHub Pages canonical deployment baseline | BLOCKING |
| 192 | JSON-LD Person `url` matches canonical URL。index.html 静的 JSON-LD の Person block の `url` property が canonical URL (`<link rel=canonical>` href) と一致することを強制。drift は SILENT に entity の declared homepage を canonical page から desync させ AI/social crawler の entity-to-page linking を破壊する。Check 176 (@id own-origin canonical prefix) の `url` property 軸版 | BLOCKING |
| 193 | JSON-LD WebSite `url` matches canonical URL。index.html 静的 JSON-LD の WebSite block の `url` property が canonical URL と一致することを強制。drift は SILENT に WebSite entity の declared URL を canonical page から desync し JSON-LD WebSite-to-page anchor 破壊 + Search Console "About this result" enrichment 混乱。Check 192 (Person.url) の WebSite 軸版 | BLOCKING |
| 194 | JSON-LD WebPage `url` matches canonical URL。index.html 静的 JSON-LD の WebPage block の `url` property が canonical URL と一致することを強制。drift は SILENT に page entity の declared URL を canonical page から desync し AI/search-engine の page-to-canonical 解決を破壊する。Check 192/193 と並ぶ Person/WebSite/WebPage URL coherence triangle 完成 | BLOCKING |
| 195 | JSON-LD Person `alternateName` contains canonical variants。index.html 静的 JSON-LD の primary Person block の `alternateName` array が CLAUDE.md §1 canonical name variants ("横井雄太" + "Yokoi Yuta") を共に含むことを強制。drift は SILENT に AI entity-matching を弱体化 (Google/AI search で 横井雄太 / Yokoi Yuta query が本 Person entity に anchor しない)。Check 172 (manifest entity.name_alt) / 173 (identity.js AUTHOR) の JSON-LD Person.alternateName 軸版 | BLOCKING |
| 196 | JSON-LD Organization (nkgr.co.jp) `name` = 株式会社日本経営。index.html 静的 JSON-LD の `@id` が `nkgr.co.jp/#organization` を含む Organization block の `name` が "株式会社日本経営" (CLAUDE.md §1 canonical affiliation 名) と一致することを強制。drift は SILENT に JSON-LD Organization entity を canonical affiliation 宣言 (Check 81-85 の multi-surface) から desync。affiliation-name coherence mesh を JSON-LD surface まで拡張 | BLOCKING |
| 197 | JSON-LD Organization (nkgr.co.jp) `url` = https://nkgr.co.jp/。index.html 静的 JSON-LD の Organization block (Check 196 と同 block) の `url` property が "https://nkgr.co.jp/" (CLAUDE.md §1 canonical Organization URL) と一致することを強制。drift は SILENT に AI/social crawler を別 Organization home へ誘導し employee→employer URL 解決を破壊。Check 196 (name 軸) の URL 軸版 | BLOCKING |
| 198 | JSON-LD Person `jobTitle` contains canonical role markers。index.html 静的 JSON-LD の primary Person block の `jobTitle` string が CLAUDE.md §1 canonical role markers ("IT Consultant" + "KERNEL Framework Designer") を共に含むことを強制。drift は SILENT に AI/search-engine entity panel 上の professional role 宣言を弱体化。Check 169 (manifest entity.role) の JSON-LD Person.jobTitle 軸版 | BLOCKING |
| 199 | JSON-LD Person `knowsAbout` contains technical positioning anchors。index.html 静的 JSON-LD の primary Person block の `knowsAbout` array が unique 技術 positioning anchor ("KERNEL Framework" + "Vanilla JavaScript SPA") を共に含むことを強制。drift は SILENT に AI search discovery (KERNEL Framework / Vanilla JavaScript SPA AI 等の query) と Knowledge Panel の expert-topic 紐付けを弱体化 | BLOCKING |
| 200 | JSON-LD Person `@id` derives from canonical URL。index.html 静的 JSON-LD の primary Person block の `@id` が canonical URL + "#person" と一致することを強制。drift は SILENT に JSON-LD entity graph を分断 (secondary Person references が string-equality で primary @id を引くため primary だけ drift すると孤立 node を生む)。Check 176 (own-origin canonical prefix) の Person @id 完全一致軸版 | BLOCKING |
| 201 | JSON-LD WebSite/WebPage `@id` derive from canonical URL。index.html 静的 JSON-LD の primary WebSite block の `@id` が canonical URL + "#website"、primary WebPage block の `@id` が canonical URL + "#webpage" と一致することを強制。drift は entity graph 分断 (isPartOf / mainEntity の dead anchor)。Person/WebSite/WebPage @id anchor triangle 完成 | BLOCKING |
| 202 | Canonical URL pathname ends with `/`。index.html `<link rel=canonical>` href の pathname が `/` で終わることを強制。trailing slash の喪失は Check 153/164/166/171/182/184/188 が暗黙に依存する prefix-strip 契約を破壊する (startswith は通るが repo-relative path stripping が壊れる) | BLOCKING |
| 203 | JSON-LD Person `givenName`/`familyName` canonical decomposition。index.html 静的 JSON-LD の primary Person block の `givenName` が "雄太"・`familyName` が "横井" であることを強制 (CLAUDE.md §1 canonical 日本語名 decomposition)。drift は SILENT に Schema.org-aware AI/SEO crawler へ誤名前要素を送り Knowledge Panel name display を破壊。Check 195 (alternateName) の structured name-decomposition 軸版 | BLOCKING |
| 204 | JSON-LD WebSite `name` contains site brand markers。index.html 静的 JSON-LD の primary WebSite block の `name` string が site brand marker ("yuta" + "AI-Driven PM") を共に含むことを強制。drift は SILENT に WebSite-level brand signal を canonical title (Check 66) から desync させ AI/SEO crawler の site identity 認識を弱体化。Check 156 (og:site_name) の JSON-LD WebSite.name 軸版 | BLOCKING |
| 205 | JSON-LD `url` fields all use HTTPS。index.html 静的 JSON-LD 内の全 `"url": "<URL>"` の値が `https://` で始まることを強制 (negative invariant)。drift は SILENT に AI/SEO crawler の URL signal を downgrade (Mixed Content block / search insecure penalty / scheme split)。Check 185 (canonical link HTTPS) の JSON-LD 全 entity url field 軸版 | BLOCKING |
| 206 | JSON-LD `@id` URI fields all use HTTPS。index.html 静的 JSON-LD 内の全 `"@id": "<URI>"` の値が `https://` で始まることを強制 (URN/other scheme は本 site で未使用)。drift は SILENT に entity graph を分断 (string-equality 参照で http vs https が別 entity 扱い)。Check 205 (url HTTPS) の @id 軸版・Check 176 (own-origin canonical prefix) の external-origin 補完 | BLOCKING |
| 207 | index.html 外部 `src=`/`href=` 属性 all use HTTPS。index.html の `src=`/`href=` で absolute URL (scheme 付き) の全てが `https://` で始まることを強制 (negative invariant)。drift は SILENT に Mixed Content blocking で sub-resource load 失敗 (production で console error 抑制化されると気付きにくい)。Check 205/206 (JSON-LD url/@id HTTPS) の HTML 属性 axis 版 属性は `_lib_io.html_attributes` で読む（2026-11-02・大文字の `SRC=` と `HTTP://` を素通りしていた）。 | BLOCKING |
| 208 | JSON-LD date fields are strict ISO-8601 YYYY-MM-DD。index.html 静的 JSON-LD 内の全 `"datePublished"`/`"dateModified"`/`"dateCreated"` 値が strict `YYYY-MM-DD` regex かつ実在カレンダー日付であることを強制。drift は SILENT に Schema.org / Search Console の recency-weighted ranking 用 freshness signal を corruption (locale 形式は parse 失敗 / 誤 parse)。Check 183 (sitemap lastmod ISO-8601) の JSON-LD date 軸版 | BLOCKING |
| 209 | JSON-LD potentialAction `target` URLs share canonical URL prefix。index.html 静的 JSON-LD 内の全 `potentialAction` block の `target` URL が canonical URL prefix で始まることを強制。drift は SILENT に AI/voice assistant の action を間違った page (404 等) へ誘導。Check 153/171 の potentialAction.target 軸版 | BLOCKING |
| 210 | manifest.webmanifest `start_url` / `scope` が canonical URL pathname と一致。PWA install が canonical URL と異なる URL を home に持つ entity authority 二分 drift を BLOCKING で阻止。Check 150 (og:url ↔ canonical) / 138 (entity url) の manifest install 軸 | BLOCKING |
| 211 | JSON-LD `contentUrl` / `thumbnailUrl` 全 URL が canonical URL prefix で始まる。ImageObject/MediaObject/AudioObject の asset URL が非 canonical に drift し AI/SEO crawler が non-canonical asset を取得 entity authority 二分を BLOCKING で阻止。Check 153/171/209 と同 canonical-prefix family の JSON-LD media-asset 軸 | BLOCKING |
| 212 | manifest.webmanifest `icons[].src` 全 URL が canonical pathname で始まり、map した file が repo に実在。PWA install が icon を 404 で取得失敗する drift を BLOCKING で阻止。Check 210 / 39 の manifest icon 軸 | BLOCKING |
| 213 | HTML `<link rel=icon>` / `<link rel=apple-touch-icon>` の non-data: href が canonical URL pathname で始まる。production GitHub Pages で 404 化する drift を BLOCKING で阻止。Check 163 (file 実在) を補完する canonical-pathname-prefix 軸。Check 210/212 の HTML head icon-link 軸 | BLOCKING |
| 214 | JSON-LD `sameAs` array 内の全 URL が HTTPS。non-HTTPS drift が AI/SEO authenticity-grade を下げる (mixed-content / 認証低下) のを BLOCKING で阻止。Check 206 (@id HTTPS) / 207 (HTML src/href HTTPS) と同 family の JSON-LD sameAs external-link 軸 | BLOCKING |
| 215 | `<meta name=ai:last-modified>` と main.js SITE_CONFIG.LAST_UPDATED 共に strict ISO-8601 YYYY-MM-DD (format + 実在日付)。Check 180 (byte-equality) を補完する format invariant で両者同時の非 ISO drift を BLOCKING で阻止。Check 208 の ai:* / SITE_CONFIG 軸版 | BLOCKING |
| 216 | JSON-LD 参照系 property (author/about/isPartOf/mainEntity/creator/reviewedBy/publisher/primaryImageOfPage) の `{"@id":...}` 参照が同 graph 内 `@type`+`@id` 定義 node に解決。dangling drift が entity graph を断片化し AI/知識グラフ consumer が dead anchor を踏むのを BLOCKING で阻止。Check 200/201 (primary @id derivation) を補完する referential integrity 軸 | BLOCKING |
| 217 | JSON-LD 各 `@graph` 配列の top-level defining node (`@type`+`@id`) で @id が block 内 unique。同一 graph 内の @id 重複が AI/知識グラフ consumer の参照解決を非決定化するのを BLOCKING で阻止。Block を跨いだ context-redundant Person 再定義は許容。Check 141 の JSON-LD entity 軸 | BLOCKING |
| 218 | JSON-LD node で datePublished と dateModified を両方持つ場合 datePublished <= dateModified を BLOCKING で強制。順序違反が AI/SEO crawler に "publish 前に modify" 矛盾信号を流し recency/trust を破壊するのを阻止。Check 208 (ISO-8601 format) の date 順序 semantic 軸 | BLOCKING |
| 219 | aio-manifest.json の `source_of_truth`/`supporting_evidence`/`observational_evidence` の全 `path` が check_aio_digests.py の `MANIFEST_PATH_TO_LOCAL` dict key に登録されることを BLOCKING で強制。aio-guardian が新 evidence 追加して digest 登録忘れた silent digest gap を阻止 | BLOCKING |
| 220 | manifest.webmanifest `lang` field が index.html `<html lang>` 属性と strict 一致。drift が PWA install で OS/screen reader/AI/SEO に異なる言語信号を流すのを BLOCKING で阻止。Check 152/187 と同 family の manifest install 軸 | BLOCKING |
| 221 | JSON-LD `image` / `primaryImageOfPage` の `{"@id":...}` 参照が同 graph 内 `@type=="ImageObject"` の node に解決。type 不一致 drift が AI/SEO で non-image entity を image slot で取得し card rendering を破壊するのを BLOCKING で阻止。Check 216 (referential integrity) の type-safety 拡張 | BLOCKING |
| 222 | JSON-LD `author`/`creator`/`reviewedBy`/`copyrightHolder`/`employee` の `{"@id":...}` 参照が同 graph 内 `@type in {Person,Organization}` の node に解決。type 不一致 drift が AI/SEO で著者帰属を non-agent entity に誤帰属し knowledge-graph を破壊するのを BLOCKING で阻止。Check 221 の agent-slot 軸版 | BLOCKING |
| 223 | JSON-LD `isPartOf` の `{"@id":...}` 参照が同 graph 内 `@type in {WebSite,WebPage,CreativeWork}` の node に解決。type 不一致 drift が AI/SEO で page/article を非構造 entity へ contain させ階層を破壊するのを BLOCKING で阻止。Check 221/222 の isPartOf 構造軸版 | BLOCKING |
| 224 | `<meta name=description>` content の character length が SEO-sane band [30, 300] に収まる。<30 (SERP snippet 抑制) / >300 (silent truncate) を BLOCKING で阻止。Check 154 (presence + og/twitter 一致) を補完する length sanity 軸 | BLOCKING |
| 225 | HTML `<title>` content の character length が SEO-sane band [10, 70] に収まる。<10 (sparse 過ぎ表示不適) / >70 (SERP 末尾 truncate) を BLOCKING で阻止。Check 66 (canonical 名 presence) を補完する length sanity 軸 | BLOCKING |
| 226 | `og:title` length [10, 90] かつ `og:description` length [30, 250]。Facebook/LinkedIn/Slack/Discord の social card preview で短すぎ抑制 / 長すぎ silent truncate を BLOCKING で阻止。Check 155 (og↔twitter byte-id) により twitter にも同時適用。Check 224/225 の Open Graph 軸版 | BLOCKING |
| 227 | JSON-LD Person.name が canonical entity name (Yuta Yokoi / 横井雄太 / Yokoi Yuta) のいずれかに一致。drift が AI/SEO entity identity を block 跨ぎで断片化するのを BLOCKING で阻止。Check 195 (alternateName) / 203 (givenName/familyName) の primary name 軸 | BLOCKING |
| 228 | sitemap.xml 全 `<changefreq>` 値が Sitemap Protocol 規定 7 値 (always/hourly/daily/weekly/monthly/yearly/never) のいずれか。typo/不正値で crawler freshness hint が silent 無視されるのを BLOCKING で阻止 | BLOCKING |
| 229 | sitemap.xml 全 `<priority>` 値が float [0.0, 1.0]。spec 外値で crawler が default 0.5 へ fallback し priority hint 喪失するのを BLOCKING で阻止。Check 228 の priority 軸 | BLOCKING |
| 230 | sitemap.xml で `<priority>1.0</priority>` を持つ `<url>` がちょうど 1 件、かつその `<loc>` が canonical URL に一致。複数 1.0 や non-canonical 1.0 で primary entry point signal が分散し canonical authority が希釈するのを BLOCKING で阻止 | BLOCKING |
| 231 | main.js SITE_CONFIG.ROLE_TITLE が canonical role (AI-Driven PM / IT Consultant / KERNEL Framework Designer) のいずれかに一致。drift で SPA renderer 出力 (title/meta) の entity 役割誤表現を BLOCKING で阻止。Check 169 (aio-manifest entity.role) の SITE_CONFIG 軸 | BLOCKING |
| 232 | `<meta name=ai:*>` content の absolute URL が全て https:// で始まる。http:// drift で AI crawler が Mixed Content blocking で AIO routing 喪失するのを BLOCKING で阻止。Check 207 (HTML src/href HTTPS) の ai:* content 軸 | BLOCKING |
| 233 | `<meta name=asset:*>` content の absolute URL が全て https:// で始まる。http:// drift で AI/SEO crawler が Mixed Content blocking で asset fetch 失敗・authenticity 劣化を BLOCKING で阻止。Check 232 の asset:* 軸 | BLOCKING |
| 234 | `<meta name=asset:*>` content の absolute URL が canonical URL prefix で始まる。非 canonical drift で AI/SEO crawler が non-canonical asset を正規扱いし entity authority 二分を BLOCKING で阻止。Check 171 (ai:* canonical prefix) の asset:* 軸 | BLOCKING |
| 235 | JSON-LD Article/TechArticle の `@id` 付き full definition が Schema.org 必須 field (headline+author+datePublished) を持つ。silent 欠落で Google rich-result 失格 + AI search Article snippet 劣化を BLOCKING で阻止。subjectOf/citation 外部参照 (`@id` 無し) は exempt | BLOCKING |
| 236 | aio-manifest.json `generated_at` が RFC 3339 (YYYY-MM-DDTHH:MM:SSZ) かつ `entity.affiliation.start_date` が YYYY-MM-DD で実在 datetime/date。drift で recency/雇用 timeline 信号 corruption するのを BLOCKING で阻止。Check 93 (last_metadata_update format) の generated_at+start_date 軸補完 | BLOCKING |
| 237 | js/*.js (および js/quiz/*.js) 全 leaf module が top-level `import` を 0 (zero coupling)。leaf↔leaf 依存で循環依存の入口・hidden coupling・bundling 複雑化が起こるのを BLOCKING で阻止。main.js のみ orchestrator | BLOCKING |
| 238 | index.html head 内 singleton tag (`<title>` / canonical link / meta description / og:url / og:title) がそれぞれ exactly 1 件。複数 instance で browser/crawler が非決定選択し canonical signal が希釈するのを BLOCKING で阻止 | BLOCKING |
| 239 | shipped JS (main.js + sw.js + js/**/*.js + root scripts) に `eval(` / `new Function(` / `Function(` 呼び出しが 0。drift で CSP `unsafe-eval` を要求し runtime 破壊する security baseline gap を BLOCKING で阻止。Check 115 (CSP anti-weakening) の JS source-level 軸 | BLOCKING |
| 240 | shipped JS に setTimeout/setInterval の文字列第 1 引数が 0。eval-equivalent semantics で CSP unsafe-eval 要求する security gap を BLOCKING で阻止。Check 239 の timer-callback 軸 | BLOCKING |
| 241 | shipped JS に document.write/writeln 呼び出しが 0。deprecated/HTML5 parser sniff 破壊/XSS vector の legacy API 混入を BLOCKING で阻止。Check 239/240 の document-write 軸 | BLOCKING |
| 242 | index.html の全 inline on*= 属性 (comment 外) が CSP unsafe-hashes 許可の 1 パターン onload="this.media='all'" のみ。drift で CSP script-src bypass の XSS entry vector を BLOCKING で阻止。Check 239/240/241 と同 family の inline handler 軸 属性は `_lib_io.html_attributes` で読む（2026-11-02・小文字 + 二重引用符の正規表現で `ONLOAD="…"` / `onclick='…'` / `onclick=x` を素通りしていた）。。**2026-11-11（監査 #49）**: `_lib_io` の開始タグの文法で、属性の区切りに空白に加えて `/` を受ける（HTML の tokenizer は属性名の前の `/` を区切りとして読むので、`<svg/onload=…>` は onload を持つ要素になる。空白だけを区切りにするとこのタグは文法に合わず列挙から落ちた）。同じ部品を使う全 Check の OK 行は変わらない | BLOCKING |
| 243 | main.js SITE_CONFIG.LAST_UPDATED と ai:last-modified が共に today より未来でない。未来日 drift で AI/SEO recency-weighted retrieval が「未来 content」誤認 ranking corruption するのを BLOCKING で阻止。Check 36 (sitemap lastmod 未来 WARNING) の canonical-version date 軸 (BLOCKING 化) | BLOCKING |
| 244 | index.html JSON-LD <script> block の top-level `@graph` 配列の全 element に非空 `@type` がある (anonymous node 不在)。drift で AI/SEO が無 type node 無視し Schema.org graph traversal 破壊を BLOCKING で阻止。Check 217 (top-level @id uniqueness) の @type presence 軸 | BLOCKING |
| 245 | JSON-LD FAQPage の mainEntity 配列が Schema.org Q&A 構造 (Question+name+acceptedAnswer(Answer+text)) を満たす。drift で Google FAQ rich-result 失格 + AI FAQ ingestion 破壊を BLOCKING で阻止。Check 235 の FAQPage 軸 | BLOCKING |
| 246 | JSON-LD BreadcrumbList の itemListElement が Schema.org 構造 (ListItem + position int + name 非空 + item) を満たす。drift で Google breadcrumb rich-result 失格 + AI site-structure ingestion 破壊を BLOCKING で阻止。Check 245 と同 family の BreadcrumbList 軸 | BLOCKING |
| 247 | JSON-LD `@type in {ImageObject, AudioObject, VideoObject}` の node が name + (contentUrl OR url) を持つ。drift で Google Image/Audio rich-result 失格 + AI/SEO entity-asset linkage 破壊を BLOCKING で阻止。Check 245/246 と同 family の MediaObject 軸 | BLOCKING |
| 248 | index.html `<meta charset>` 値が utf-8 (case-insensitive)。drift で Japanese mojibake → canonical entity 名表示破壊を BLOCKING で阻止。Check 157 (presence) を補完する value canonicality 軸。**2026-11-11（監査 #61）**: 属性の順に依らず、index.html のすべての文字コードの宣言（`<meta charset>` と http-equiv の Content-Type）を html_tags で読み、1 つ以上在ってすべて utf-8 であること（`<meta charset` の直後しか読まず、属性が前に在る 2 つ目の宣言や http-equiv の宣言は見えなかった。noscript / template の中は数えない） | BLOCKING |
| 249 | index.html `<meta name=viewport>` content が `width=device-width` AND `initial-scale=1` を含む。drift で mobile rendering 破壊 (zoom 固定/content cropped) を BLOCKING で阻止。Check 157 (presence) の content 軸補完。**2026-11-08**: `_lib_io.html_tags` で読み、ブラウザが使う最後の viewport を見る。値は key=value として読み、initial-scale は数として 1（`1.5` が語の境界で通っていた）。viewport が 2 つ以上なら RED | BLOCKING |
| 250 | index.html `<html lang="...">` 値が BCP-47 regex `^[a-zA-Z]{2,3}(?:-[a-zA-Z0-9]{1,8})*$` に一致。drift (jp/JAPANESE/ja_JP 等) で browser/screen reader/AI/SEO 言語信号破壊を BLOCKING で阻止。Check 152/187/220 (inter-surface 一致) の syntactic 軸補完 | BLOCKING |
| 251 | JSON-LD `potentialAction` block が `@type` (Schema.org Action subclass) + `target` を持つ。drift で AI/voice assistant action invocation 破壊を BLOCKING で阻止。Check 209 (target canonical prefix) の required-fields 軸 | BLOCKING |
| 252 | sw.js が `install` / `activate` / `fetch` 3 event handler を全て登録。silent 欠落で SW lifecycle (precache/cleanup/offline+SWR) 破壊を BLOCKING で阻止。Check 19 (CACHE_NAME version) の SW handler presence 軸 | BLOCKING |
| 253 | main.js が `navigator.serviceWorker.register('./sw.js'...)` 呼び出しを持つ。silent 欠落で sw.js handler は存在しても install されず offline+SWR 機能停止を BLOCKING で阻止。Check 252 の register call-site 軸 | BLOCKING |
| 254 | .well-known/index.json の `skills[]` 各 entry が name 非空+block 内 unique かつ digest が `sha-256:<64-hex>` regex に一致。drift で agent-skills discovery 破壊を BLOCKING で阻止。Check 5 (byte-identical mirror) の schema structural validity 軸 | BLOCKING |
| 255 | index.html が `<!DOCTYPE html>` (HTML5 declaration、case-insensitive、leading BOM/whitespace 無視) で始まる。drift で browser quirks mode → CSS box model 退行 / layout 破壊を BLOCKING で阻止。Check 157 の document-mode declaration 軸 | BLOCKING |
| 256 | primary JSON-LD WebPage node (`@id == canonical+#webpage`) が `dateModified` + `inLanguage` + `isPartOf` を持つ。drift で recency/language/hierarchy 信号 silent 喪失を BLOCKING で阻止。Check 235 (Article 必須 fields) の primary WebPage 軸版 | BLOCKING |
| 257 | primary JSON-LD Person node (`@id == canonical+#person`) が jobTitle + image + sameAs + worksFor + description 5 fields を持つ。drift で entity-rich profile 喪失 → knowledge-graph card 縮小を BLOCKING で阻止。Check 256 の primary Person 軸版 | BLOCKING |
| 258 | primary JSON-LD WebSite node (`@id == canonical+#website`) が inLanguage + potentialAction を持つ。drift で site-level 言語 / action descriptor 喪失を BLOCKING で阻止。Check 256/257 の primary WebSite 軸版 | BLOCKING |
| 259 | primary JSON-LD Organization node (`@id == https://nkgr.co.jp/#organization`) が name + url + alternateName + description + employee 5 fields を持つ。drift で employer-rich data 喪失 → knowledge-graph Organization card 縮小を BLOCKING で阻止。Check 257 の Organization 軸版 | BLOCKING |
| 260 | primary hero ImageObject node (`@id == canonical+#hero-image`) が caption (str) + width (numeric) + height (numeric) + encodingFormat (str) 4 fields を持つ。drift で Google Image rich-result + CWV LCP preload + accessibility 劣化を BLOCKING で阻止。Check 247 の hero-image 軸版 | BLOCKING |
| 261 | primary BGM AudioObject node (`@id == canonical+#portfolio-bgm`) が encodingFormat (str) + creator (dict/str) を持つ。drift で AI search audio classification + attribution 喪失を BLOCKING で阻止。Check 260 の audio 軸版 | BLOCKING |
| 262 | shipped JS (main.js + sw.js + js/**/*.js + root scripts) に `console.log(` 呼び出しが 0 (console.error/warn/info/debug は許可)。production debug-statement leak を BLOCKING で阻止。Check 239/240/241 の production-cleanliness 軸 | BLOCKING |
| 263 | shipped JS に `debugger;` statement / `alert(` 呼び出しが共に 0 (confirm() は許可)。dev-debug pattern leak で production UX-break を BLOCKING で阻止。Check 262 の dev-debug 軸 | BLOCKING |
| 264 | shipped JS の comment 内に dev-cruft marker (TODO/FIXME/HACK/XXX) が 0 (string literal の "TODO" は exempt)。incomplete dev-time note leak を BLOCKING で阻止。Check 262/263 と同 family の comment-cruft 軸。**2026-11-11**: コメントの範囲を、共有の字句 helper で消したものとの差分から取り出す（文字列を消してから `/* */` と `//[^\n]*` を finditer する 2 段の正規表現をやめた・Check 481） | BLOCKING |
| 265 | shipped JS が strict equality (===/!==) のみ使用 (loose `==`/`!=` 0、string/comment 内は exempt)。type coercion bugs (`'0'==0===true` 等) を BLOCKING で阻止。Check 262/263/264 の equality-strictness 軸 | BLOCKING |
| 266 | JSON-LD で Person/Organization/ImageObject/CreativeWork node の description 値長が [20, 1000] 内。too brief (AI/SEO 不足) / too long (copy-paste 過剰) を BLOCKING で阻止。Check 224 (meta description length) の JSON-LD 軸版。**2026-11-11（監査 #101）**: 型の一覧（Person / Organization / ImageObject / CreativeWork の完全一致）をやめ、`@type` を持つ全ノード（配列の形も）を見る。index.html の AudioObject / DigitalDocument / Article / PropertyValue の description を見ていなかった（5 件 → 10 件） | BLOCKING |
| 267 | JSON-LD で @id + name 両備の entity (Person/Org/Image/WebSite/WebPage/TechArticle/CreativeWork/AudioObject) の name 値長が [3, 200] 内。<3=stub/empty / >200=copy-paste over-long を BLOCKING で阻止。Check 266 の entity name 軸版 | BLOCKING |
| 268 | JSON-LD Article/TechArticle/NewsArticle/BlogPosting の headline 値長が [10, 110] 内 (Schema.org / Google rich-result spec)。drift で SERP card truncate / sparse を BLOCKING で阻止。Check 235 (Article 必須 fields) の headline length 軸版。**2026-11-08（Check の監査 #104）**: 実行時の Article も見る。ARTICLE_ROUTES のルートでは js/meta-management.js が headline = fullTitle（PAGE_META の title + ' \| ' + DISPLAY_NAME + ' - ' + ROLE_TITLE）の Article を注入するので、同じ式で組み立てて [10, 110] を見る。式・ARTICLE_ROUTES・ROLE_TITLE・DISPLAY_NAME が読めなければ RED | BLOCKING |
| 269 | canonical hero.webp <= 200_000 bytes AND BGM.mp3 <= 1_000_000 bytes (CWV LCP / mobile bandwidth budget)。drift で LCP/CWV 劣化を BLOCKING で阻止。Check 120 (JS byte weight) の binary asset 軸版 | BLOCKING |
| 270 | style.css <= 100_000 bytes AND index.html <= 200_000 bytes。silent file bloat (copy-paste / dead-code 累積) を BLOCKING で阻止。Check 120 (JS) / 269 (binary) の text asset 軸版 | BLOCKING |
| 271 | main.js <= 100_000 / sw.js <= 20_000 / 4 root scripts each <= 10_000 bytes。silent script bloat を BLOCKING で阻止。Check 120 (JS 総 weight) の per-file 軸版 | BLOCKING |
| 272 | js/**/*.js 全 leaf module が <= 100_000 bytes。leaf bloat で Stage 5 factory 抽出 goal 崩壊を BLOCKING で阻止。Check 271 の leaf 軸版 | BLOCKING |
| 273 | JSON-LD 全 `datePublished`/`dateModified`/`dateCreated` 値が today 以下。未来日で AI/SEO recency-weighted retrieval が corrupt するのを BLOCKING で阻止。Check 243/218 の JSON-LD date not-future 軸版 | BLOCKING |
| 274 | .well-known/aio-manifest.json entity.name が index.html JSON-LD primary Person.name (`@id == canonical+#person`) と strict 一致。両者 drift で entity identity split を BLOCKING で阻止。Check 172 (name variants combined) の direct-equality 軸版 | BLOCKING |
| 275 | .well-known/aio-manifest.json entity.affiliation.organization_name が index.html JSON-LD primary Organization (`@id == https://nkgr.co.jp/#organization`) name と strict 一致。両者 drift で employer identity split を BLOCKING で阻止。Check 274 の Organization 軸版 | BLOCKING |
| 276 | .well-known/aio-manifest.json entity.affiliation.organization_url が index.html JSON-LD primary Organization url と strict 一致。両者 drift で canonical URL split を BLOCKING で阻止。Check 275 の url 軸版 | BLOCKING |
| 277 | .well-known/aio-manifest.json entity.authoritative_context が canonical URL + "llms-full.txt" と strict 一致。drift で AI/agent authoritative-context ingestion 誤 route を BLOCKING で阻止。Check 274/275/276 の authoritative-context 軸版 | BLOCKING |
| 278 | sitemap.xml 全 `<loc>` URL が `https://` で始まる。http:// drift で crawler が insecure transport fetch するのを BLOCKING で阻止。Check 206/207/214 と同 family の sitemap loc HTTPS 軸 | BLOCKING |
| 279 | robots.txt 全 `Sitemap:` directive URL が `https://` で始まる。http:// drift で crawler が insecure transport で sitemap fetch を BLOCKING で阻止。Check 278 の robots.txt sitemap-directive HTTPS 軸版 | BLOCKING |
| 280 | main.js SITE_CONFIG CANONICAL_URL + REPO_URL 両 URL literal が `https://` で始まる。JS 側 URL emission が insecure に drift するのを BLOCKING で阻止。Check 279 の JS SITE_CONFIG URL-scheme 軸版 | BLOCKING |
| 281 | main.js SITE_CONFIG.REPO_URL 値と index.html `<meta name=ai:repository>` content が strict 一致。両者 drift で JS 側 code URL と AI 側 discovery が split するのを BLOCKING で阻止。Check 280 の direct-equality 軸版。**2026-11-08**: ai:repository を `_lib_io.html_tags` で読み、`<template>` の中の meta を数えない | BLOCKING |
| 282 | main.js SITE_CONFIG.CANONICAL_URL 値と index.html `<meta name=ai:canonical>` content が strict 一致。両者 drift で JS 側 canonical と AI 側 discovery が split するのを BLOCKING で阻止。Check 281 の canonical URL 軸版 | BLOCKING |
| 283 | index.html `<meta name=ai:aio-manifest>` content が canonical URL + `.well-known/aio-manifest.json` と strict 一致。drift で AIO discovery が canonical .well-known/ 外を参照するのを BLOCKING で阻止。Check 184 (path resolves) の exact derivation 軸版 | BLOCKING |
| 284 | index.html `<meta name=ai:context>` == canonical+"llms-full.txt" AND `<meta name=ai:entrypoint>` == canonical+"llms.txt" と strict 一致。drift で AI/agent discovery 経路が canonical exact location から drift するのを BLOCKING で阻止。Check 283 の ai:context/entrypoint 軸版 | BLOCKING |
| 285 | main.js SITE_CONFIG.VERSION が `^v\d+$` regex (小文字 v + 数字) に一致。V74/v74.1/v-74 等 format drift で downstream regex/parser 破壊を BLOCKING で阻止。Check 2 (ai:version parity) の format 軸版 | BLOCKING |
| 286 | sw.js CACHE_NAME が `^portfolio-aio-v\d+$` regex に一致。portfolio-cache-v74 等 semantic contract 崩壊 drift を BLOCKING で阻止。Check 19 (version parity) の format 軸版 | BLOCKING |
| 287 | .well-known/aio-manifest.json manifest_version が `^\d+\.\d+$` regex (major.minor) に一致。非 semver drift で schema consumer parse 失敗を BLOCKING で阻止。Check 285/286 の manifest_version 軸版 | BLOCKING |
| 288 | main.js SITE_CONFIG.ARTICLE_ROUTES 配列の全 string 要素が js/router.js の `case '<route>':` に出現。ghost route (og:type=article dead pointer) を BLOCKING で阻止。Check 137 (router↔switch case coverage) の ARTICLE_ROUTES 軸版 | BLOCKING |
| 289 | aio-manifest.json source_of_truth (>=3) + supporting_evidence (>=1) + observational_evidence (>=1) 各 minimum count + list 内 path 一意性。accidental shrinkage / duplicate ingestion を BLOCKING で阻止。Check 219 (path ⊆ MANIFEST_PATH_TO_LOCAL) の structural axis 版 | BLOCKING |
| 290 | .well-known/aio-manifest.json entity.role が canonical 3 role の set (AI-Driven PM / IT Consultant / KERNEL Framework Designer) と strict 一致。extras/missing/duplicates を BLOCKING で阻止。Check 169 (substring presence) の strict set-equality 軸版 | BLOCKING |
| 291 | .well-known/aio-manifest.json entity.name_alt が canonical variant set (Yokoi Yuta / yuta) と strict 一致。extras/missing/duplicates を BLOCKING で阻止。Check 172 (combined name-variants) の strict set-equality 軸版 | BLOCKING |
| 292 | .well-known/aio-manifest.json entity.name_ja が canonical Japanese 名 '横井雄太' と strict 一致。drift を BLOCKING で阻止。Check 290/291 の name_ja strict-equality 軸版 | BLOCKING |
| 293 | .well-known/aio-manifest.json entity.disambiguation が 5 academic domains (agriculture/chemistry/medicine/entomology/computer science) を全て含む。学術系 Yuta Yokoi との分離弱化 drift を BLOCKING で阻止。Check 170 の academic-domain 軸版 | BLOCKING |
| 294 | .well-known/aio-manifest.json entity.disambiguation が 4 non-academic markers (diplomat/artist/musician/patent inventor) を全て含む。非学術系 Yuta Yokoi との分離弱化 drift を BLOCKING で阻止。Check 293 の non-academic 軸版 | BLOCKING |
| 295 | index.html `<meta name=publisher>` content が 両 canonical name ("Yuta Yokoi" AND "横井雄太") を含む。drift で publisher meta entity 帰属が弱まるのを BLOCKING で阻止。Check 186 (author meta) の publisher 軸版 | BLOCKING |
| 296 | index.html に `<link rel=alternate>` で AIO discovery 文書 4 本（`./llms.txt` / `./llms-full.txt` / `./.well-known/llms.txt` / `aio-manifest.json`）が存在。2026-11-01 まで守っていたのは前 2 本だけで、後 2 本は消しても全層が緑だった（workflow はファイルの存在しか見ない・manifest は digest チェーンの根）。コメントは除いて探す。silent 削除で AIO discovery entrypoint 喪失を BLOCKING で阻止。Check 283/284 (ai:* exact URL derivation) の alternate link 軸版 | BLOCKING |
| 297 | sitemap.xml で `<priority>1.0</priority>` を持つ canonical entry が loc/lastmod/changefreq/priority + `<image:image>` 全 5 要素を含む。structural completeness 崩壊 drift を BLOCKING で阻止。Check 230 (canonical priority=1.0 uniqueness) の structural 軸版 | BLOCKING |
| 298 | index.html `<meta property=og:image:width>` / `og:image:height` content が positive integer に parse できる。numeric drift で social card layout collapse を BLOCKING で阻止。Check 20 (presence) の numeric-value 軸版 | BLOCKING |
| 299 | index.html `<meta name=twitter:card>` content が Twitter spec 4 値 (summary / summary_large_image / player / app) のいずれか。drift で Twitter link-preview default fallback を BLOCKING で阻止。Check 155 の twitter:card 軸版 | BLOCKING |
| 300 | index.html `<meta property=og:image:alt>` content が "横井雄太" AND "AI-Driven PM" 両 marker を含む。accessibility alt-text から entity attribution / role signal 喪失を BLOCKING で阻止。Check 20 (presence) の content-value 軸版 | BLOCKING |
| 301 | index.html に `<link rel=preconnect href=https://fonts.googleapis.com>` AND `href=https://fonts.gstatic.com>` 両方が存在。silent 削除で CWV LCP / font waterfall 劣化を BLOCKING で阻止。Check 73a (preload as=) の preconnect 軸版 | BLOCKING |
| 302 | index.html `<body data-canonical>` 属性が `<link rel=canonical>` href と strict 一致。JS reader hydration の canonical drift を BLOCKING で阻止。Check 149 の body attribute 軸版 | BLOCKING |
| 303 | index.html `<html data-theme>` == "system" AND `<html data-brand>` ∈ {"indigo","classic"}。FOUC-prevention initial paint / brand fallback drift を BLOCKING で阻止。Check 302 の html root attribute 軸版 | BLOCKING |
| 304 | index.html 全 `<meta name=theme-color>` content が `^#[0-9a-fA-F]{6}$` regex に一致。mobile browser chrome default fallback drift を BLOCKING で阻止。Check 174 (style.css literal) の value-format 軸版。**2026-11-08**: `html_tags` で読み、属性の順を問わない（name= が先の形しか見ていなかった） | BLOCKING |
| 305 | index.html に `<meta name=theme-color media="(prefers-color-scheme: light)">` AND `dark` 両 media variant 存在。OS-level light/dark mode 遷移で inconsistent 化を BLOCKING で阻止。Check 304 の media-coverage 軸版 | BLOCKING |
| 306 | index.html の trailing 空白行を除いた最終行が `</html>` で終わる。truncated HTML / build error による incomplete markup を BLOCKING で阻止。Check 255 (DOCTYPE opening) の structural-closure 軸版 | BLOCKING |
| 307 | sitemap.xml が `<?xml version="1.0" encoding="UTF-8"?>` で始まり `</urlset>` で終わる。structural malformation で crawler 全 sitemap drop を BLOCKING で阻止。Check 306 (index.html) の sitemap.xml structural 軸版 | BLOCKING |
| 308 | sitemap.xml の `<urlset>` tag が `xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"` AND `xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"` 両 namespace 宣言を含む。欠落で `<image:image>` block が unknown parse し Google Image sitemap coverage 崩壊を BLOCKING で阻止 | BLOCKING |
| 309 | .well-known/aio-manifest.json に `http://` URL が 0 (HTTPS-only)。AIO discovery transport downgrade drift を BLOCKING で阻止。Check 232/233/234 の aio-manifest.json 軸版 | BLOCKING |
| 310 | 全 shipped asset (index.html + style.css + all root JS + all leaf JS + hero.webp + BGM.mp3) 合計 byte size が <= 2_000_000。per-file 通過でも total で mobile cell-network 圧迫する drift を BLOCKING で阻止。Check 269/270/271/272 の total 軸版 | BLOCKING |
| 311 | sitemap.xml の全 `<lastmod>` が strict `YYYY-MM-DD` 形式かつ future date を含まない。malformed date silent accept / crawl priority 不正操作 drift を BLOCKING で阻止。Check 208/273/243 の sitemap.xml `<lastmod>` 軸版 | BLOCKING |
| 312 | sitemap.xml の全 `<loc>` URL が unique (重複無し)。copy-paste drift / lastmod・priority silent overwrite を BLOCKING で阻止。Check 217 (@graph @id uniqueness) の sitemap.xml `<loc>` 軸版 | BLOCKING |
| 313 | aio-manifest.json の `generated_at` + `last_metadata_update` が today 以下 (未来日付なし)。TZ ずれ / 誤編集による未来 timestamp を BLOCKING で阻止。Check 243/273/311 の aio-manifest 日付軸版 | BLOCKING |
| 314 | manifest.webmanifest の `theme_color` が index.html の `<meta name="theme-color">` 集合に含まれる。PWA install screen と in-browser address bar の色 drift を BLOCKING で阻止。Check 304/305 の webmanifest ↔ meta cross-surface 軸版 | BLOCKING |
| 315 | manifest.webmanifest の `display` が W3C spec enum `{fullscreen,standalone,minimal-ui,browser}` かつ `background_color` が 6-digit hex。typo による PWA install prompt degradation / splash screen OS-default fallback を BLOCKING で阻止。Check 304/210 の webmanifest 構造正当性軸版 | BLOCKING |
| 316 | manifest.webmanifest の `icons[].purpose` トークンが W3C spec enum `{any,maskable,monochrome}` 内かつ `icons[].sizes` が `any` or `<W>x<H>` 形式。typo による adaptive-icon 使用不能 / UA icon reject を BLOCKING で阻止。Check 315/212 の webmanifest icons 構造正当性軸版 | BLOCKING |
| 317 | .well-known/aio-manifest.json の全 `sha256` field (source_of_truth / supporting_evidence / observational_evidence) が strict `^[0-9a-f]{64}$` (lowercase 64-hex)。truncated / uppercase / space-embedded digest 形式違反を BLOCKING で阻止。Check 42/236 の aio-manifest digest 構造正当性軸版 | BLOCKING |
| 318 | .well-known/aio-manifest.json の全 evidence entry (source_of_truth / supporting_evidence / observational_evidence) が `{path, role, sha256}` 3 field 完備 (present + non-empty)。missing role による unlabeled evidence / missing path による digest chain resolution 破損を BLOCKING で阻止。Check 289/317 の aio-manifest evidence-entry 構造完全性軸版 | BLOCKING |
| 319 | .well-known/aio-manifest.json の全 evidence entry の `path` が実際に ROOT/<path> に存在する。whitelist (Check 219) の drift / rename・deletion による phantom evidence を BLOCKING で阻止。Check 219/42 の evidence-path existence 軸版 | BLOCKING |
| 320 | robots.txt の `Sitemap:` directive 行が exactly 1 件。0=AIO discovery 喪失 / 2+=crawler 挙動不定 の drift を BLOCKING で阻止。Check 35/279 の robots.txt Sitemap-directive cardinality 軸版 | BLOCKING |
| 321 | style.css に CSS `@import` statement が 0 件 (Boring Technology 契約 C1 遵守)。外部 CSS load による render-blocking 依存 / CSP 拡張 drift を BLOCKING で阻止。Check 1 (no external framework CSS) の CSS 面 no-external-load 軸版 | BLOCKING |
| 322 | index.html に inline `<style>` element block が 0 件 (single-stylesheet 契約遵守)。style 断片が HTML に漏れると Check 52/174 が bypass され CSP style-src 'unsafe-inline' 化を招く drift を BLOCKING で阻止。Check 321/52 の CSS 単一 SSoT 軸版 | BLOCKING |
| 323 | index.html に `style="..."` HTML attribute が 0 件 (per-element inline style 完全 0-tolerance)。style.css SSoT 破綻 / CSP style-src 'unsafe-inline' 要求 drift を BLOCKING で阻止。Check 322 (`<style>` block) / Check 242 (`on*=` handler) の trio で HTML inline-CSS zero-tolerance 完成 属性は `_lib_io.html_attributes` で読む（2026-11-02・`STYLE="…"` / `style='…'` を素通りしていた）。 | BLOCKING |
| 324 | .well-known/aio-manifest.json の `entity.affiliation.start_date` が today (JST) 以下 (未来日付なし)。TZ ずれ / typo による「未来から来た所属」矛盾を BLOCKING で阻止。Check 313/236 の affiliation start_date recency 軸版 | BLOCKING |
| 325 | index.html の `<meta name="referrer">` が present かつ content が W3C Referrer Policy enum 内 (no-referrer 系 8 値)。missing/typo による browser default fallback → 古い browser で full URL leak リスクを BLOCKING で阻止。Check 115/249 の HTTP header 相当セキュリティ meta 軸版 | BLOCKING |
| 326 | index.html の全 `<link rel="preload" as="X">` の as 値が HTML5 preload destination enum 内 (audio/document/embed/fetch/font/image/object/script/style/track/video/worker の 12 値)。typo による preload spec 違反 → browser silent ignore → first-paint 回帰を BLOCKING で阻止。Check 73a (as= presence) の value 軸版 | BLOCKING |
| 327 | index.html に `<meta http-equiv="refresh">` element が 0 件。SEO 有害 (PageRank 転移損失) / a11y 有害 (WCAG 2.2.1 timing 違反) / AI crawler URL 混乱の drift を BLOCKING で阻止。Check 325 (referrer) / Check 322 (inline style) の HTML negative-invariant 軸版 | BLOCKING |
| 328 | index.html に `<base>` element が 0 件。SPA hash router / `./asset` 参照 / canonical semantics すべてが `<base href>` で silent 破綻する drift を BLOCKING で阻止。Check 327 (meta refresh) の HTML SPA-integrity negative-invariant 軸版 | BLOCKING |
| 329 | index.html に HTML4 deprecated tag (`<frame>` `<frameset>` `<applet>` `<font>` `<center>` `<blink>` `<marquee>` `<big>` `<strike>`) が 0 件。HTML5 validator 破綻 / UA 描画差 / Boring Technology 矛盾 / `<applet>` Java 攻撃面を BLOCKING で阻止。Check 328/327 の HTML modernity + hygiene 軸版 | BLOCKING |
| 330 | index.html に `<iframe>` / `<object>` / `<embed>` 要素が 0 件。click-jacking / CSP frame-src 拡張 / render 差 / SPA narrative 崩壊 drift を BLOCKING で阻止。Check 329/115 の HTML external-embed 攻撃面軸版 | BLOCKING |
| 331 | index.html に `attribute="javascript:..."` (href/src/formaction 等の JS URL scheme) が 0 件。CSP script-src bypass の XSS 永続 vector を BLOCKING で阻止。Check 239/242/323 の HTML JS-URL-scheme zero-tolerance 軸版 属性は `_lib_io.html_attributes` で読み、値は ASCII 空白・制御文字を除いて小文字化して判定（2026-11-02・一重引用符の `href='javascript:…'` を素通りしていた）。 | BLOCKING |
| 332 | root classic script (aio-guard/theme-init/karte-init/error-suppressor.js) に `import`/`export` statement が 0 件。<script type="module"> でなく classic script として load されるため ESM 文は silent parse error → theme FOUC / error suppress 破綻 / AIO monitor 停止 の drift を BLOCKING で阻止。Check 239/43d の shipped-JS module-boundary integrity 軸版 | BLOCKING |
| 333 | manifest.webmanifest の `name`/`short_name`/`description` に実名 (横井雄太/Yokoi Yuta/Yuta Yokoi) が漏れない (PWA 匿名契約)。PWA install prompt / app launcher は一般向け UI 面ゆえ実名は home screen に露出禁止。Check 124 (視覚 renderer anonymity) の PWA-surface 匿名軸版 | BLOCKING |
| 334 | manifest.webmanifest の `orientation` が W3C spec enum `{any,natural,landscape,landscape-primary,landscape-secondary,portrait,portrait-primary,portrait-secondary}` 内 (or 未設定)。typo による UA silent fallback を BLOCKING で阻止。Check 315/316 の webmanifest 構造正当性軸版 | BLOCKING |
| 335 | index.html の `<link rel="manifest">` が存在し href が実 manifest.webmanifest file に解決する。link tag 除去 / href drift で PWA install capability が全 gate に silent 無効化 (install prompt/icon/standalone 喪失) する drift を BLOCKING で阻止。Check 135/134 の webmanifest link-wiring 軸版 | BLOCKING |
| 336 | index.html の `<meta property="og:image">` と `<meta name="twitter:image">` の content URL が byte-identical。2 つの異なる valid image への drift で Twitter card と OG (LinkedIn/Slack/FB) が別画像を表示し entity visual identity が SNS ごとに分裂する drift を BLOCKING で阻止。Check 155 (og:title↔twitter:title) の social-card image-coherence 軸版 | BLOCKING |
| 337 | canonical binary assets (hero.webp / BGM.mp3) の magic bytes が拡張子と一致 (webp=RIFF....WEBP / mp3=ID3 or frame-sync)。拡張子を保ったまま中身が別 format に差し替わり Check 269 (byte budget) を通過する drift を BLOCKING で阻止。Check 269/42 の binary-asset format-integrity 軸版 | BLOCKING |
| 338 | `<meta property="og:image:width/height">` の宣言値が実 hero WebP の実寸 (VP8X/VP8/VP8L chunk から parse) と一致。hero 再エクスポートで実寸が変わったのに meta 未更新 → social-card 誤 aspect ratio/reject の drift を BLOCKING で阻止。Check 298/337 の hero-image dimension-truth 軸版 | BLOCKING |
| 339 | JSON-LD の hero ImageObject が宣言する `width`/`height` が実 hero WebP の実寸と一致。og:image (Check 338) は更新したのに JSON-LD が stale → AI crawler/knowledge graph が誤寸法を ingest する drift を BLOCKING で阻止 (2026-07-04 実 drift 1200×630→1536×1024 を C6 承認で是正して誕生)。Check 338 の JSON-LD ImageObject dimension-truth 軸版 | BLOCKING |
| 340 | JSON-LD の ImageObject/AudioObject の `encodingFormat` MIME が実 binary の magic-byte 由来 format と一致 (webp→image/webp, mp3→audio/mpeg)。JSON-LD が実バイナリと異なる MIME を宣言する drift を BLOCKING で阻止。Check 337/339 の binary-asset declaration-truth 軸版 | BLOCKING |
| 341 | index.html の全 `<meta property="og:*">` / `<meta name="twitter:*">` の content が非空。空 content で該当 social-card field (title/image/description) が silent 破壊される drift を BLOCKING で阻止。Check 155/336 の social-card field-presence 軸版 | BLOCKING |
| 342 | robots.txt の**全グループ**に破滅的 Disallow (全サイト block = `/` `/*` `/*$` / llms.txt・llms-full.txt・sitemap.xml・.well-known を狙う Disallow) が無い (名前付き bot は `*` グループを読まないので、Googlebot のグループの全サイト拒否は Google を落とす)。`_lib_io.parse_robots_groups` で読み、parser 自身の fixture も同じ Check で確かめる。2026-11-02 まで 1 行正規表現で読んでおり、行末コメント付きの `Disallow: / # tmp` と `Disallow: /*` を素通りしていた。AIO-first 戦略の生命線 (最大 crawl 可能性) を殺す drift を BLOCKING で阻止。Check 35/161 の robots.txt crawl-permission integrity 軸版 | BLOCKING |
| 343 | 全 `.well-known/**/*.json` (現在 4 件 + 将来追加) が valid JSON として parse できる。個別 check が触らない新規 discovery JSON の構文エラーを包括的に BLOCKING で阻止。Check 32/79 の discovery-layer JSON-parse-integrity 軸版 | BLOCKING |
| 344 | style.css の全 `@layer name {` ブロックが top-level `@layer a,b,c;` 宣言文に含まれる。未宣言 layer が first-use 位置 (末尾) で生成され cascade 順序が壊れ style precedence 回帰する drift を BLOCKING で阻止。Check 321 の CSS cascade-integrity 軸版 | BLOCKING |
| 345 | package.json の `verify` aggregate script が全 4 検証層 (`check`/`lint:css`/`lint`/`lint:js`) を `npm run <layer>` で連結する。1 link 欠落で該当層が npm run verify で silent skip される vacuous-gate drift を BLOCKING で阻止。Check 46/50b の verify-chain completeness 軸版 | BLOCKING |
| 346 | .github/workflows/architecture-validation.yml が `python3 .github/scripts/check_repository_consistency.py` を run: step で実行する。この 1 行が消えると全 consistency Check が silent 無効化される ultimate vacuous-gate を BLOCKING で阻止 (guard を守る meta-guard)。Check 55/345 の CI-invokes-the-guard 軸版。job の `if:` は、外の AI の個別の PR（`codex/`・`acd17/`）を飛ばす 1 つの式だけを通す（議題 172） | BLOCKING |
| 347 | .github/workflows/playwright-regression.yml が behavior e2e (`grep-invert "screenshot regression"`) を run: step で実行し、かつその step が continue-on-error でない (=BLOCKING) こと。behavior gate の除去 or advisory 化で機能性 gate が silent に無効化される drift を BLOCKING で阻止 (Check 346 の behavior-gate 双子)。Check 142/346 の CI-invokes-the-guard 軸版 **347b（2026-11-02）**: ADVISORY の screenshot step が `id` を持ち、`outcome == 'failure'` で `::warning::` と job summary を出す step が在ること —— continue-on-error の step は失敗しても API / バッジ上 success で、少なくとも 2026-09-10 から全 run（129,395 px / 15%・baseline は 2026-06-10）の失敗が見えていなかった。 | BLOCKING |
| 348 | 両 BLOCKING gate workflow (architecture-validation.yml + playwright-regression.yml) が `on:` に `pull_request`→`main` トリガを宣言する。トリガ除去で workflow が PR 発火せず run: step があっても実行されず PR が un-gated merge される drift を BLOCKING で阻止。Check 346/347 の CI-triggers-the-guard 軸版 | BLOCKING |
| 349 | icon.svg (favicon/PWA icon, `type="image/svg+xml"` 宣言) が well-formed SVG (先頭 `<?xml`/`<svg` + `</svg>` close + SVG namespace)。非 SVG を icon.svg 名で保存し declared MIME が実体と食い違う drift を BLOCKING で阻止。Check 337 の icon-asset format-integrity 軸版 | BLOCKING |
| 350 | inline event handler `onload="this.media='all'"` (font 非同期ロード) の実内容 SHA-256 hash が CSP `script-src` に存在する (unsafe-hashes)。handler 編集後 hash 未更新で Chrome が block しフォントロードが破綻する drift を BLOCKING で阻止。Check 7b/7c/242 の inline-CSP-hash integrity 軸版 | BLOCKING |
| 351 | sitemap.xml の全 `<url>` block が `<loc>` を厳密 1 個持つ。loc 欠落 block は crawler に silent drop され discovery から消える / 複数 loc は undefined drift を BLOCKING で阻止。Check 312/307 の sitemap url-block 構造完全性軸版 | BLOCKING |
| 352 | js/ui-components.js の h() が fail-closed innerHTML 禁止を保持 (`'html'` key branch が throw + `.innerHTML=` 代入が存在しない)。h() は全 render 経路の単一 DOM builder = XSS 境界ゆえ throw 除去で全 call site が XSS sink 化する drift を BLOCKING で阻止。Check 239/43 の shipped-JS XSS-boundary integrity 軸版 | BLOCKING |
| 353 | js/ui-components.js の実コード (コメント除く) に DOMParser 不在。createIcon が DOMParser.parseFromString に戻ると Trusted Types createHTML handler を呼び require-trusted-types-for CSP 違反を silent 再導入する drift を BLOCKING で阻止 (main.js の保護 sanitizer は正当使用ゆえ scope 外)。Check 352/43c の createIcon Trusted-Types-boundary 軸版 | BLOCKING |
| 354 | index.html の全外部 `<script src="https://...">` host (現在 KARTE cdn-edge.karte.io) が CSP `script-src` で authorize される。host が script-src から消え loader が Chrome に CSP-block され analytics が silent 死する drift を BLOCKING で阻止 (C7 契約の機械強制)。Check 63/115 の external-script CSP-authorization 軸版 | BLOCKING |
| 355 | index.html の全外部 `<script src="https://...">` host が CSP `connect-src` にも存在する。loader が LOAD 許可 (script-src) でも CONNECT 不許可だと XHR/fetch が CSP-block され analytics 半壊する drift を BLOCKING で阻止 (Check 354 の connect leg twin)。Check 354 の external-script connect-authorization 軸版 | BLOCKING |
| 356 | Google Fonts CSP pair: 外部 `<link rel=stylesheet href=https://host>` host が `style-src`、woff2 host `fonts.gstatic.com` が `font-src` で authorize される。style-src から消えると @font-face 全滅 / font-src から gstatic 消えると woff2 block で system font fallback する drift を BLOCKING で阻止 (354/355 の font 版)。Check 301 の external-font CSP-authorization 軸版 | BLOCKING |
| 357 | index.html の全 local `<link rel=preload>` href (相対/canonical、非 cross-origin) が実 file に解決する。hero asset rename 等で preload href が取り残され 404 preload=LCP miss する drift を BLOCKING で阻止。Check 53 (modulepreload resolution) の plain preload 版 | BLOCKING |
| 358 | sitemap.xml の全 `<image:loc>` が実 file 解決 + og:image content URL が image:loc 集合に含まれる (hero cross-surface 一致)。hero rename で og:image/image:loc の片方が取り残され Google Images が 404/別画像を指す drift を BLOCKING で阻止。Check 164/297 の image-sitemap resolution+coherence 軸版 | BLOCKING |
| 359 | index.html に `<audio id="bgm-audio">` が存在し src が実 mp3 file に解決する。id 除去で BGM manager (getElementById) が null→toggle silent no-op、src drift で playback 404 する drift を BLOCKING で阻止。Check 357/335 の BGM audio element-wiring 軸版 | BLOCKING |
| 360 | 全 `<meta name="asset:*:canonical">` content URL (asset:image:canonical→hero webp / asset:audio:canonical→BGM mp3) が実 file に解決する。Check 234 (canonical prefix) は通るが rename で 404 な AIO canonical asset を declare し AI crawler が dead link を fetch する drift を BLOCKING で阻止。Check 234/164 の AIO-asset-canonical resolution 軸版 | BLOCKING |
| 361 | 全 shipped JS leaf module (`js/*.js` ∪ `js/quiz/*.js`) が file-size-budget.md §4 BUDGET-DATA に行数予算として登録済みであることを強制。Check 71 の対称 (71=registered⟹exists / 361=exists⟹registered) で js-leaf 面の bijection を成す。bloat-reduction 抽出で生まれる新 leaf が silent に未予算化し Check 52 advisory を素通りして無制限成長する gap (file-size-budget.md §5 の deferred 拡張候補) を封じる。owner 受諾 1,000 行しきい値の機械強制 | BLOCKING |
| 362 | mutation_samples.py の全 mutation (MUTATIONS ∪ E2E_MUTATIONS) の `find` anchor が対象 file に実在することを強制。mutation-probe/-e2e は CI 非実行 (完全性検証は手動) ゆえ、leaf 抽出/リファクタで anchor の対象コードが別 file へ移動/消滅すると手動 probe まで silent に orphan 化し completeness-critic の網が穴だらけになる (実例 #558: PomodoroPage 分離で pomodoro E2E anchor が orphan 化)。anchor 整合を verify 時 BLOCKING gate へ昇華 **2026-11-15（9b・1c の依頼から一般化）**: 作業中の草案の本文（区切り線の後）を打つ mutation の anchor は改行を含まないこと。語を変えない詰め直しでも、行をまたぐ anchor は切れる（§6.4 / §16.4 の整形で 4 件が同時に切れ、草案の PR が止まった）。行の配置そのものが的の mutation（468l の 80 桁・題名の行）は名前で除く。導入時に 6 件を 1 行の句へ移した。 **2026-11-15（9b・確定の試走から）**: mutation の `"file":` に作業中の草案の版の名（`ACD-<版>-DRAFT.txt` / `-CHANGELIST.md` / `-CLAUSE-REFERENCE-DRAFT.md`）を直書きしないこと。試走で 12 件が確定の日に pointer や空の CHANGELIST を指した。`CURRENT_DRAFT` / `f"ACD-{CURRENT_DRAFT_VER}-…"` から組み立てる。 | BLOCKING |
| 363 | shipped JS *ロジック* leaf module (`js/*.js`・非再帰) の行数が JS-LEAF-CEILING marker (file-size-budget.md・現行 1,000) のハード上限を越えないことを強制。Check 52 (BUDGET-DATA) が per-file loose ADVISORY 予算で超過を warning するのみなのに対し、本 Check は owner 受諾 1,000 行しきい値を BLOCKING gate 化し越えたロジック leaf を merge 前に分割させる (Check 60 と同型の advisory 早期警告 + BLOCKING ハードゲート二層設計)。除外: js/quiz/*.js (純データ・設問追加は価値ある成長ゆえ advisory 観測) と main.js (保護 kernel・js/ 直下でない)。肥大化を「生じないように」する防止層で AI 無限改善自走を behavior-code 面で守る | BLOCKING |
| 364 | store.js の正規化子 (validateAndNormalize / normalizeAppsData / normalizeProject) に unsafe `(X \|\| []).<throwing array-method>` idiom が無いことを強制。これらは import/cross-tab/snapshot/load の untrusted 外部データを正規化する総関数で、X が非配列 truthy (文字列等) だと `\|\| []` が置換せず `.filter/.map/...` が TypeError を投げ全 ingestion 経路が FatalPage crash する (#568 ai/pomodoro history・#572 project tech/tags/links・#573 task.tags が実バグ)。安全形 `(Array.isArray(X) ? X : [])` を強制し per-instance fix を class 構造防止へ昇華 (肥大化 Check 363 と同じ「解消+再発防止」規律の ingestion-safety 版) | BLOCKING |
| 365 | Capstone: git ls-files でスキャンした全 committed text file（A 群 style.css/index.html/main.js・AIO/C6 層 llms-full.txt 等・npm lockfile package-lock.json・純データ js/quiz/*・.well-known/・binary 拡張子・e2e snapshot dirs を除く）が ≤1,000 行を BLOCKING 強制。check.py 分割（920行）・e2e spec 分割（max 647行）・B-track trim（AI2AI.md 951行・ChatGPT2ChatGPT.md 970行）が完了した 2026-07-08 に初めて通過できるようになった最上位の肥大化防止 gate。Check 363 (js/*.js) の全ファイル版として、AI 無限改善自走の持続可能性を守る Capstone 層 | BLOCKING **2026-12-05（議題 91 の甲′）**: `LICENSES/FROZEN.md` の FREEZE-DATA が sha256 で pin した file は除外する（凍結で書き換えられない記録 —— 確定時点の草案ヘッダの逐語の付録の冊 `ACD-<版>-CHANGELIST-APPENDIX.md` が版ごとの一覧で 1,000 行を越えうる）。OK / RED の文に除外した file の数と、上限を越える pin の file の名を出す（黙らせ放題にしない）。作業中の冊（CHANGES-ACD-<版>.txt ほか）は除外されない。 |
| 366 | shipped JS (js/*.js 非再帰) の h() props で `target: '_blank'` を含む行の ±2 行以内に `noreferrer` が現れることを BLOCKING 強制。runtime は ui-components.js:h() が全 a[target=_blank] に noopener+noreferrer を付与する二重防御だが、source レベルの省略は「意図的に noreferrer を省いた」と誤読されるコード drift を生む（実例: ContactPage LinkedIn の rel:'noopener' のみ push・#322）。secureExternalLinks の mutation test とは独立した静的ソース軸の防止層。**2026-11-11（監査 #63 / #64 / #65）**: 走査を `js/**/*.js` と `main.js` に広げ（非再帰の glob は main.js にも入れ子にも届かなかった）、target の書き方を引用符の種類・空白・引用符つきのキーまで読み、コメントを除いてから窓の中に rel の値としての noreferrer を求める（コメントの noreferrer が rel の欠けを満たしていた）。今日の 11 件は同じ数で緑 | BLOCKING |
| 367 | shipped JS (js/*.js 非再帰) の h('select', ...) 呼び出しで attrs オブジェクトに `value:` キーが現れないことを BLOCKING 強制。`<select>` 要素には HTML 仕様上 `value` content attribute が存在しない。h('select', { value: x }) は el.setAttribute('value', x) を呼び選択状態に一切反映されない (#7cbc4d9 class)。正しい実装は各 `<option>` に `selected: val === cur ? true : undefined` を付与すること。apps.js / settings-page.js / projects-page.js の全 h('select') を #668〜#670 + 本 increment で修正済、本 Check は再発防止の構造封じ。**2026-11-11（監査 #66）**: 二重引用符の `h("select"` と引用符つきの `'value':` キーも読み、コメントを除き、走査を `js/**/*.js` と `main.js` に広げた（一重引用符の `h('select'` だけを読み、js/quiz-renderer.js の `h("…")` の形と Check 422 が受ける形を見ていなかった） | BLOCKING |
| 368 | shipped JS の apps.js と store.js が notes 上限 20000 をマジックナンバーとして直接持たないことを BLOCKING 強制。NotesPage oninput (apps.js) と validateAndNormalize (store.js) の両方が `20000` を hardcode しており、片方だけ変更すると silently drift する class (#672)。`CONSTANTS.LIMITS.NOTES_TEXT` に定数化して単一ソースへ集約した。本 Check は `slice(0, 20000)` パターンの再注入を構造封じ | BLOCKING |
| 369 | shipped JS の AI/pomodoro 履歴保持件数上限をマジックナンバーで持たないことを BLOCKING 強制。AI 履歴の 80 は store.js (normalize) + ai-page.js (add) の 2 箇所、pomodoro 履歴の 200 は store.js (normalize) + pomodoro-page.js (complete) の 2 箇所で同じ値を参照し、片方だけ変更すると silently drift する (Check 368 の NOTES_TEXT と同型 class)。`CONSTANTS.LIMITS.AI_HISTORY` / `POMODORO_HISTORY` に定数化して各ペアを単一ソースへ集約。本 Check は `.slice(-80)` / `.slice(-200)` マジックの再注入を構造封じ | BLOCKING |
| 370 | shipped JS の pomodoro 既定状態 (settings {work:25,short:5,long:15} + runtime remainingSec 1500) を state.js (clone fallback) と store.js (default + normalize clamp fallback) がマジックリテラルで重複せず `CONSTANTS.POMODORO_DEFAULT_SETTINGS` / `POMODORO_DEFAULT_REMAINING_SEC` 経由で参照することを BLOCKING 強制。両ファイルが同じ既定値を独立に持つと片方だけ変更で既定状態が silently drift する (Check 369 と同型の cross-file default-object drift class)。定数化して単一ソースへ集約後、`work: 25` / `remainingSec: 1500` / `\|\| 1500` (runtime) および settings normalize clamp fallback `settings.work) \|\| 25` / `settings.short) \|\| 5` / `settings.long) \|\| 15` マジックの再注入を構造封じ (runtime remainingSec は定数参照するのに settings fallback だけ magic が残っていた非対称 gap を後から閉じた)。利用側は参照共有 mutation 回避のため spread 必須。**2026-11-11（監査 #68 / #69）**: 今の値（25 / 1500）の完全一致ではなく数の直書きで探す（`work: 30` も既定値の二重持ち）。UI の pomodoro-page.js も見る —— 入力が数でないときの `\|\| 25` / `\|\| 5` / `\|\| 15` を持っていたので `CONSTANTS.POMODORO_DEFAULT_SETTINGS.<field>` に直した（値は同じ）。コメントを除いてから読む | BLOCKING |
| 371 | docs/files mirror doc の Check 52 制約行が volatile な「現在行数」(`**Check 52**: N 行 ≤ M`) を hardcode しないことを BLOCKING 強制。現在行数はファイル編集ごとに drift するが未強制で、25 mirror doc + 17 「module (N 行)」self-ref が実際に stale 化していた drift-magnet。行数の権威は file-size-budget.md §4 BUDGET-DATA (Check 52/71) と `wc -l` であり mirror doc はそれを指すべき。`**Check 52**: 行数予算 ≤ M 行（現在値は file-size-budget.md / wc -l が権威）` 形式へ正規化し、volatile 現在行数引用の再注入を構造封じ | BLOCKING |
| 372 | 各 `js/*.js` factory `createXxx({...})` の全注入依存名 (単一文字 h を除く) が対応 mirror doc `docs/files/js/<x>.js.md` に whole-word 言及されることを BLOCKING 強制。Check 119 は docstring の【依存】節を強制するが mirror doc の依存記述は未強制で、#674 (pomodoro-page に CONSTANTS 注入 → mirror silent stale) 含め 9 mirror doc が stale/不完全 signature を持っていた (store.js.md `createStore({Storage})` ← 実 8 依存 / theme.js.md `createTheme({Storage})` ← 実 {State, Toast} 等)。Check 119 の docstring 面に対する mirror-doc 面 (Check asymmetry 是正) で、依存再注入時に mirror doc も同期させる | BLOCKING |
| 373 | `js/store.js` の `defaultAppsData` 全 top-level フィールドが `normalizeAppsData(data)` で `data.<field>` として読み戻されることを BLOCKING 強制。normalizeAppsData は全 ingestion 経路 (load/import/cross-tab/snapshot/settings 正規化) が通るチョークポイントで、`deepClone(defaultAppsData)` から再構築し各ユーザーフィールドを再適用する。あるフィールドが default (永続化 shape) にあるのに読み戻されないと、呼び出し側が永続化していても reload 毎に default へ silent リセットされる — QuizPage が検索語を `State.updateSilently(s => s.appsData.quizSearch = val)` で永続化書き込みし init で読み戻して復元するのに、normalizeAppsData が tasks/todos/pomodoro/ai/notes だけ preserve し `quizSearch` を drop していた実バグ (#294/#568 と同 producer/consumer drift class・「永続化された検索語を反映」が毎 reload silent 失敗) を封じる。defaultAppsData の top-level key を brace-parse し各 key の `data.<key>` 参照を normalizeAppsData 本体 (行コメント除去=comment-only vacuous pass 防止) に強制 | BLOCKING |
| 380 | `mutation_samples.py` の全 mutation（`MUTATIONS` ∪ `E2E_MUTATIONS`）の `replace` が `find` と**異なる**ことを BLOCKING 強制。find==replace の mutation は no-op で、適用しても何も変わらず gate が GREEN のままゆえ mutation_probe は SURVIVED（偽 coverage gap）と報告するが verify 時は完全 silent（Check 362 は find anchor 存在のみ、379 は test-field のみ）。no-op mutation は「バグ class を叩いているように見えて何も test しない」偽カバレッジを silent に提供し、編集ミスで容易に混入する（本 Check の契機も Check 379 の self-referential mutation 除去中に一時的に find==replace を作った実例）。mutation-integrity mesh（362=find anchor 解決 / 379=test-field 解決 / 380=replace が実 mutate）を閉じる | BLOCKING |
| 382 | command-palette NAV の**静的 top-level route** と router（js/router.js `_parseRoute` の `case '<name>':` = projects/apps/settings/about/resume/contact/quiz/hiring-risk/ai-knowhow/role-split）を**双方向一致（bijection）**強制。(a)欠落(router-palette)=新静的ページを router に足して palette への `hash: '<name>'` を忘れ Cmd/Ctrl+K から到達不能 / (b)余剰(palette-router)=palette の top-level `hash: '<x>'`（home '' と `apps/<x>` は除外）が router case に無く選択で not-found へ飛ぶ dead entry（旧 Check は片側のみ・#788/#789 class）。router case を source of truth に set-equality 強制（Check 128 の静的 route 版・両方向） | BLOCKING |
| 381 | `main.js` が `from './js/X.js'` で静的 import する全 js/ モジュールが `checks_esm.py` の `_modules47` 登録集合の部分集合であることを BLOCKING 強制。Check 47 は `_modules47` を反復して「`_modules47` ⟹ main.js import」方向を強制するが逆方向（main.js の js/ 静的 import ⟹ `_modules47` 登録）は未強制だった。この非対称ゆえ葉抽出で新モジュールを main.js import + lint + modulepreload に足しても `_modules47` への追加を忘れると Check 57（preload↔`_modules47`）/ 61（factory doc）が新モジュールを被覆せず、modulepreload 漏れ（初期ロード waterfall 遅延）が silent 発生する（#706 で 9 モジュール home-page/projects-page/project-detail-page/ai-knowhow-page/hiring-risk-page/ai-page/pomodoro-page/settings-page/command-palette がこの drift で漏れていた実バグ）。main.js の `from './js/X.js'` 集合 ⊆ `_modules47` を強制し、Check 57 の「登録 ⟹ modulepreloaded」と合わせ「import ⟹ preloaded」loop を構造的に閉じ #706 drift class の再発を防ぐ | BLOCKING |
| 383 | `style.css` に `@media (prefers-reduced-motion: reduce)` の **global reset**（universal selector `*` で `animation-duration` + `transition-duration` を ~0 に潰す規則）が存在することを BLOCKING 強制。前庭障害配慮（WCAG 2.3.3 Animation from Interactions）の CSS-layer 主防御で、main.js の View Transition API バイパス（reduced-motion 時）と対をなす dual-layer defense（改善文書b §13.1）。JS 層は VT のみ抑止し、サイト全体の他アニメ/トランジションを実際に無効化するのは CSS の universal-selector global reset。これが silently strip されると reduced-motion ユーザーに動きが戻るが behavior e2e は動きを検査せず screenshot は advisory ゆえ無検出。Check 101（forced-colors）/ 103（prefers-contrast）と同型で、当該 OS 設定が非アクティブな通常描画では inert（render-neutral・§3 baseline gate 非該当）。将来編集での silent strip を封じる | BLOCKING |
| 384 | `style.css` の @media ブロックを除去した top-level CSS に `:focus-visible { ... outline: <非 none/非 0> ... }` ルール（通常モードのキーボード focus indicator・WCAG 2.4.7 Focus Visible）が存在することを BLOCKING 強制。Check 101（forced-colors）/ 103（prefers-contrast）は @media 内の HCM/高コントラスト変種のみを守り、@media の外にある **base の focus outline** 自体は無保護だった。base はキーボード利用者の大半が依存する主 focus 指標で、silently strip されると通常描画でキーボード focus が不可視になり WCAG 2.4.7 違反になるが、behavior e2e は focus ring スタイルを検査せず screenshot advisory ゆえ無検出。Check 383/101/103 と同じ a11y-CSS presence class（base 指標は変種より重要） | BLOCKING |
| 385 | 分割 check module（`.github/scripts/checks_*.py`）の bare `warnings.append(...)` / `errors.append(...)` を AST で抽出し、Python の `symtable` でその式が参照する名前の字句上の束縛を確認する。helper の局所 list・引数を共有 ctx の未 unpack と誤認せず、別関数の局所 unpack・docstring の例を根拠に未束縛を見逃さない。同一行の条件分岐や式内の呼出しも対象とし、global・import・closure・nonlocal を区別する。40 の合成対照を既存 Check 内で毎回実行する。ソースは実行しない。これは実行順・全経路での代入・参照先の型・共有一覧への記録を保証する検査ではない | BLOCKING |
| 386 | `sitemap.xml` の全ページ `<loc>` URL（`<url><loc>`。`<image:loc>` は Check 358 が担当ゆえ除外）が canonical origin + `/portfolio/` base を剥がしたローカル path で実在 file に解決することを BLOCKING 強制。Check 311 は `<lastmod>` の format、Check 312 は `<loc>` の一意性のみを見てファイルシステムに触れず、Check 358 は `<image:loc>` のみを解決していたため、通常ページ `<loc>`（llms-full.txt / AI2AI.md / .well-known/* / docs/evidence/* 等 19 URL）が実 file に解決するかは無検証だった。file rename/deletion で sitemap.xml の更新を忘れると、sitemap が存在しない URL を advertise し AI crawler へ 404 を返す＝AIO discovery surface が壊れる（sitemap の存在目的そのものを毀損）。Check 358（image:loc 解決）/ Check 319（aio-manifest evidence.path 解決）/ Check 133-135（file-exists ⟹ wired）と同型の sitemap page-loc existence 軸 | BLOCKING |
| 387 | AIO discovery pointer files（`.well-known/api-catalog`＝RFC 9727 linkset ＋ `.well-known/mcp.json`）の全 same-origin（canonical origin + `/portfolio/`）URL 参照（href / service-meta / resource URL）が実在ローカル file に解決することを BLOCKING 強制。両者は AI エージェントが実際に **dereference** してサイトの機械可読リソースを discover する entry point で、宣言された URL が rename/deletion で dangling すると agent は 404 を受け取り agent-facing AIO discovery が silent に壊れる。Check 165 は api-catalog の構造（JSON/linkset/anchor canonical）のみを見て href 存在は無検証、Check 386 は sitemap（search-crawler 面）のみで、この agent 面 pointer の存在は盲点だった。各 JSON を parse し全 string 値を再帰走査、canonical origin の URL を実 file 解決する。Check 386（sitemap page-loc）/ 165（api-catalog 構造）/ 319（evidence.path）と同型の AIO agent-discovery pointer existence 軸 | BLOCKING **387b (2026-08-23 追加)**: 同一 origin の **SPA ルート fragment**（`#/role-split` 等）は file ではないので 387 の file 解決から分離し、**Check 439 と同じ router.js 由来の導出**で実ルートへ解決することを検証する。ただ除外すると**ルートの正しさが誰にも検証されなくなり**、agent が typo ルートを dereference して NotFound へ落ちる「淡々と緑になる壊れ方」（#96-99 の vacuous-hash class）を素通しする。動機: WebMCP ツールの `canonicalRoute` を mcp.json へ足した瞬間、387 が**正しい pointer を「404 する」と誤報告**した —— 「同一 origin URL = ファイル」という前提が SPA では狭すぎた。 |
| 388 | `sw.js` の `isBotRequest`（`BOT_UA_PATTERNS`）が、実際に URL を dereference する既知 AI エージェント UA（GPTBot / ChatGPT-User / OAI-SearchBot / ClaudeBot / Claude-User / Claude-SearchBot / PerplexityBot / Googlebot / Bingbot / Applebot / CCBot）を全て bot 判定することを BLOCKING 強制。sw.js は AIO ファイル（llms.txt/llms-full.txt）を bot には `no-store` で fresh、humans には SWR で提供するため、AI エージェント UA が BOT_UA_PATTERNS のどれにも substring 一致しないと SWR の stale なキャッシュ本文を受け取り AIO 戦略が silent に劣化する。BOT_UA_PATTERNS を parse し isBotRequest の substring 判定を再現、curated AI-fetch UA が全て検出されることを強制。**発見 drift**: `Claude-User`（Anthropic の on-demand fetch UA・robots.txt 宣言済）が旧パターンのどれにも非一致（'claudebot'⊄'claude-user' / bare 'claude' なし / 'bot' 部分文字列なし）で stale AIO を受け取っていた（→ 'claudebot'→'claude' で是正）。Check 252（sw.js handler 存在）の AI-agent freshness 軸 | BLOCKING |
| 390 | `js/router.js` の `_parseRoute()` が emit しうる全 route.name（`route.name = '<name>'` の literal 代入 + 初期 `{ name: 'home' }` + `['task','todo',...].includes(app)` whitelist を `app-<x>` に展開）が `js/page-meta.js` の PAGE_META top-level key に存在することを BLOCKING 強制。Check 118 は route 集合を e2e ALL_ROUTES から導くが、ALL_ROUTES は param 必須の動的 route（`project-detail`）を構造的に含まないため、project-detail の PAGE_META エントリはどの Check にも守られない盲点だった。project-detail が PAGE_META から落ちると applyMeta が early-return し、全プロジェクト詳細ページ（Case Study = ポートフォリオ #1 mission）が title/desc/JSON-LD なしで ship される silent AIO/SEO 回帰になる（#773 で announceRouteForAccessibility を唯一の a11y announcer にしたため route アナウンス完全欠落も意味する）。router↔PAGE_META を ALL_ROUTES 非経由で直結し param route を含む全 route を被覆、page-meta.js:15 の「不一致は MetaMgmt で silent fallback」を機械強制化。Check 377（router→main.js case）の PAGE_META twin | BLOCKING |
| 389 | theme toggle の accessible name `テーマを切り替える（現在: <state>）` が js/theme.js（topbar `#themeBtnTop` の `themeToggleAriaLabel`）と js/components.js（sidebar ボタン inline）で**独立に複製**されているのを coherence 強制。葉契約（Check 47c: import ゼロ）ゆえ共有できず in-code コメントのみで保護＝機械強制なしだった。片方の文言が drift すると同一機能ボタンが topbar/sidebar で異なる accessible name を announce する WCAG 4.1.2（Name/Role/Value）違反（behavior e2e は両面の name 文言を diff せず screenshot は advisory ゆえ silent）。両葉を parse し (a) aria-label 接頭辞 `テーマを切り替える（現在:` が両方に存在、(b) 3 state ラベル（システム設定/ダーク/ライト）が各葉の aria-label 近傍（接頭辞 ±window）に存在、を強制。Check 100（theme-init storage-key 重複）の theme cross-leaf string-duplication coherence 軸。**2026-11-08**: 2 葉の 3 項の連なりを読み、状態と名前の対が一致することも見る（3 語が窓に在れば通り、片方の葉でダークとライトを入れ替えても緑だった） | BLOCKING |
| 379 | `mutation_samples.py` の全 `E2E_MUTATIONS` entry の `test` フィールドが `e2e/*.spec.js` の実在 test タイトルの substring であることを BLOCKING 強制。E2E_MUTATIONS の `test` は mutation_probe `--e2e` runner が Playwright `-g` grep として渡し「mutated バグを捕捉すべき behavior test」を選ぶ。typo / rename・削除で `playwright -g "<typo>"` が **0 test マッチ**すると baseline も mutated も pass（0 test 実行）になり、その mutation の非 vacuity 検証が silent 無効化する。Check 362（`find` anchor 解決）は検証するが `test`-名参照は未強制で、mutation-probe-e2e は CI 非実行ゆえ typo は手動実行まで silent。「mutation が behavior test を名指す ⟹ その test が存在する」を invariant 化（Check 362 の find-anchor resolution の e2e-title twin）。**題名抽出は 2 記法**: 引用符リテラルに加え backtick テンプレート題名 (パラメタライズド loop) も解決する。literal のみの旧実装ではテンプレートが完全に不可視で、**リポジトリで最も重要な安全網**（security-proxy.spec.js の ALL_ROUTES route-render loop / a11y-axe の route loop）に mutation を一切登録できなかった（解決不能で false RED = safe-fail だが、カバレッジが最も効く場所に meta-QA の穴が残る）。テンプレートは `${…}` 境界で静的セグメントへ分解し、いずれかの部分文字列なら解決とみなす | BLOCKING |
| 378 | `CONSTANTS.MOBILE_BREAKPOINT`（JS・sidebar→drawer 切替判定）と `style.css` の唯一の `@media (max-width: Npx) { .sidebar { display: none } }` の N が一致することを BLOCKING 強制。sidebar→drawer レスポンシブ切替は 2 レイヤに二重エンコードされる: js/mobile-drawer.js が `matchMedia('(max-width: ${MOBILE_BREAKPOINT}px)')` で isMobile 判定し mobile topbar（drawer メニューボタン）を表示、style.css が `@media (max-width: N)` で desktop sidebar を隠す。両者が drift すると（JS 定数を 960 にしたが CSS を 920 のまま等）、JS が topbar を出すのに CSS が sidebar を残す（両表示=broken responsive layout）viewport 幅帯が生じ、behavior e2e も screenshot(advisory) も捕捉しない。magic-number single-source Check 368/369/370 の JS↔CSS cross-layer twin | BLOCKING |
| 377 | `js/router.js` の `_parseRoute()` が生成する全 literal route.name（`route.name = '<name>'` 代入 + 初期 `name: 'home'`。動的 `app-${app}` は Check 137 の担当ゆえ除外）が `main.js` の renderer switch に `case '<name>':` を持つことを BLOCKING 強制。Check 137 は app-route（`app-<app>`）版のこの edge だが、非 app route.name は Check 58（main.js cases ⟺ e2e ALL_ROUTES）経由でしか間接的に縛られない。router に新 route（例 `route.name = 'blog'`）を足して main.js の case と e2e ALL_ROUTES の両方を忘れると全 Check 緑（Check 58 は旧集合で set-equal）なのに /#/blog が switch default→NotFoundPage へ落ち silent 404 化する。「router が route X を解決 ⟹ main.js が X を描画可能」を非 app route に直接 invariant 化（route coherence mesh 58/137 の欠けた非 app edge） | BLOCKING |
| 376 | index.html + shipped JS の全 `data-action="X"` producer が `js/aidk-rails.js` の ActionDelegator `_handlers` キー（+ `register('X', ...)` 動的登録）に解決することを BLOCKING 強制。ActionDelegator は document 単一 click 委譲器で、未登録 action の click は `_handlers[X]` が undefined ゆえ **silent no-op**（throw も console error も e2e 失敗も無い）。typo した `data-action="drawr:open"` 等は menu/theme/BGM の critical control を無反応化するのに verify も behavior e2e も advisory screenshot も素通りする。Check 375（icon）/133/134 と同じ silent-wiring class を data-action 面「action が使われる ⟹ handler が定義済」へ適用。逆方向（handler ⟹ producer）は非強制（`drawer:close` は意図的 symmetric unused handler・drawer は直接 onclick/Escape/nav-click で閉じる）＝used⟹defined ガードで bijection ではない | BLOCKING。**producer の検出は記法族**（属性リテラル `data-action="X"` / h() prop `'data-action': 'X'` / DOM API の `setAttribute('data-action','X')` / `el.dataset.action = 'X'`）で行い、走査対象に root の `main.js` も含む。初版は前 2 綴りのみで、**DOM API 経由で typo した action を丸ごと見逃していた**（実測: 両 DOM-API 記法で typo 名を注入しても GREEN ＝ まさに本 Check が防ぐはずの silent no-op ボタンが素通り）。honest な射程: テンプレートリテラル/変数で動的合成される action 名は追わない |
| 393 | shipped JS（main.js + js/*.js）の全 `CONSTANTS.<KEY>`（および `CONSTANTS.LIMITS.<M>` / `CONSTANTS.POMODORO_DEFAULT_SETTINGS.<M>`）参照が `js/constants.js` の定義済み key に解決することを BLOCKING 強制。typo（例 `CONSTANTS.LIMITS.MAX_TASSK` / `CONSTANTS.DEBOUNCE_DELY`）は**合法な property access** ゆえ throw せず静かに `undefined` へ評価され、ESLint（定義済みオブジェクトへの property access は合法）も node --check も素通りする。`undefined` を `.slice(0, undefined)` bound に使うと切り詰めが無効化し（配列全体を返す=**DoS/bloat 切り詰めガード沈黙**）、`setTimeout(fn, undefined)` は即発火する **silent bug**。Check 375（icon）/376（data-action）/377（route→case）/391（getElementById）/392（aria idref）と同じ used⟹defined wiring レンズの CONSTANTS-access 面。top-level CONSTANTS key（4-space-indent `KEY:`）と object-valued key（LIMITS / POMODORO_DEFAULT_SETTINGS）の member を balanced-brace 抽出し、seg1（top key）は常に・seg2 は seg1 が既知 object key の時だけ検証する（scalar 定数への method chain `CONSTANTS.STORAGE_KEY.slice(...)` を誤検出しない）。値が IIFE/式（TAB_ID / DEBUG=先頭が `(` で `{` でない）の top key は object 扱いせず内部が valid-key を汚染しない。cross-namespace typo（`CONSTANTS.LIMITS.work`）は非対象＝主要な misspelled-key class のみ強制 | BLOCKING。**分割代入経由の参照も辿る**（`const { LIMITS } = CONSTANTS` / `const { LIMITS: L } = CONSTANTS` の alias を top key に対応付けて `alias.MEMBER` を検証）。初版は `CONSTANTS.` で始まる dotted access しか見ておらず、**分割代入すれば typo が素通り**した（実測: `const { LIMITS } = CONSTANTS; LIMITS.MAX_TASSK` を注入しても GREEN）。コメントは除去して説明文中の例示を実参照と誤認しない |
| 394 | pomodoro settings clamp *range*（work=[1,180] / short=[1,60] / long=[1,120]）が pomodoro-page.js（UI input onchange の即時 clamp）と store.js（normalizeAppsData の ingestion clamp）の 2 レイヤで field 毎に一致することを BLOCKING 強制。Check 370 は既定値（25/5/15）のマジック再注入を禁止するが range（180/60/120）は magic literal のまま両ファイルに重複しており未カバーだった。片方だけ range を変えると（例: UI work max を 240 にしたが store は 180 のまま）UI で入力できる値が reload/import 後に store normalize で再 clamp され silently 変わる（2 層 clamp-range drift）。behavior e2e は特定の境界値しか検査せず中間帯の range 差は捕捉しない。UI/store 双方から work/short/long の (min,max) を抽出し一致を強制する（Check 370 default-object drift の clamp-range twin・Check 378 の JS↔CSS cross-layer coherence と同じ 2 レイヤ一致軸）。**2026-11-11（監査 #70）**: コメントを除いてから読み、同じ field の clamp が層の中で 2 通りに書かれていたら RED（生のソースの dict 内包は最後の一致を残し、本物の行の後ろのコメントの古い式が層の値になっていた） | BLOCKING |
| 397 | `mutation_samples.py` の全 `E2E_MUTATIONS` `test` フィールドが **厳密に 1 つ**の e2e test title の substring であること（Check 379 の ≥1 を ==1 へ tighten）を BLOCKING 強制。mutation_probe `--e2e` は `test` を `playwright -g "<field>"` に渡し substring 一致する**全 test を実行**するため、2+ title に一致すると複数 test が走り mutation の非 vacuity 帰属が曖昧化する（意図 test が green でも co-match test の fail で「caught」誤報告 / 意図 test の fail が masked され false SURVIVED）。Check 379（≥1）と対で ambiguous-anchor 面を閉じ mutation-integrity mesh（362/379/380）を完成。実例: `"unique slugs"` は settings same-name test と resilience colliding-import test の 2 件に一致していた（本 Check 導入時に `"same name yields unique slugs"` へ限定）。self-reference trap（mutation_samples.py を検証する Check ゆえ consistency mutation 登録不可）は手動 revert→RED で非 vacuity 担保。題名抽出は Check 379 と共通の両記法対応。backtick テンプレートは **1 loop = 1 test** として数える（実行時は N ルートへ展開されるが本体は同一 assertion であり、co-match しても帰属は曖昧化しないため） | BLOCKING |
| 398 | `check_repository_consistency.py` の Result block が `warnings` を反復し各本文を `::warning::{w}`（GitHub Actions annotation）形式で印字することを BLOCKING 強制。従来は errors 側だけが `::error::{e}` で本文を列挙し、warnings 側は `passed with N warning(s)` と**件数のみ**を出して本文を捨てていた（「1 ケースだけ処理・他を忘れる」asymmetry）。ADVISORY Check は 56 箇所・13 module に及ぶが、drift を検出しても 本文が出ないためローカル実行でも CI ログでも「どの invariant が緩んでいるか」を読めず対処の起点が存在しない — **読めない advisory は実質 vacuous な助言層**で、BLOCKING でない Check 群（52 予算 / 60 ESLint baseline / 121 STATUS 鮮度 等）の早期警告価値がゼロになる。検証は loop 変数名に束縛して行う（`for w in warnings:` → `print(f"...::warning::{w}")`）— literal の有無だけを見るとループと無関係な固定文字列で vacuous に PASS しうるため。Check 385（advisory/error パスの latent crash 防止）と対で「助言層が実際に機能する」軸を守る **2026-11-02**: その出力が失敗時の `sys.exit(1)`（コード行）より前に在ること —— 後ろに置かれていたため、errors がある実行（CI が赤く人がログを読むとき）に `warnings.append` 由来の ADVISORY 本文が 1 件も出なかった。 | BLOCKING |
| 399 | `mutation_probe.py` の consistency mode が catch を **Check 362 (anchor orphan) 以外の error** で帰属することを BLOCKING 強制（`ANCHOR_ORPHAN_MARKER = "Check 362:"` 定数 + `caught_by_real_check()` の存在、かつ旧判定 `if run_gate() == 0:` の非残存）。probe は mutation を適用してから gate を走らせるが、適用によりその mutation 自身の find-anchor が対象 file から消えるため **Check 362 が必ず RED になる**。ゆえに gate の exit code だけで caught を判定すると、意図した Check が 1 つも発火しなくても全 mutation が Check 362 の副作用で自動的に caught と報告され、「安全網が本当に回帰を捕捉するか」を検証するはずの meta-QA が何も検証しない vacuous なツールへ退行する（Check 362 導入以降 実際にそうなっていた）。実証: どの Check も見ない inert prose を対象にした対照 mutation で gate は RED になり error は Check 362 の 1 件のみだった。`run_gate()` が (exit code, 出力) tuple を返すため旧判定の残存は常に False = 全件 SURVIVED へ静かに反転する — その退行実体も禁止する。Check 362/379/380/397（mutation データの整合）に対し本 Check は **probe の判定そのものの健全性**を守る（mutation-integrity mesh の runner 面） | BLOCKING |
| 396 | `js/router.js` `_parseRoute` が emit する全 route.name（literal `route.name = 'X'` + 初期 `{ name: 'home' }` default + `app-${app}` を app whitelist から展開）が `js/page-meta.js` の `PAGE_META` にエントリを持つことを BLOCKING 強制。`meta-management.js` `applyMeta` は `PAGE_META[routeName]` が無いルートで**早期 return** するため、登録漏れのルートは `<title>` 更新 / SEO meta（desc/og）/ route announcer title（**a11y 2.4.2**）を **silent に欠落**する（throw も console error も無い・behavior e2e は描画は見るが title/meta announcer は検査せず・screenshot advisory）。Check 377（route.name ⟹ main.js render case）の **consumer 面の双子** + Check 148（ARTICLE_ROUTES ⊆ PAGE_META）の補完で route mesh の meta 面を閉じる。新ルート（新 `app-*` subroute 含む）を PAGE_META 登録なしで追加すると title/meta 無しページを出荷する前に build を落とす。Check 375/376/377/391/392/393/395 と同じ used⟹defined wiring レンズの PAGE_META 面 | BLOCKING |
| 395 | shipped JS（main.js + js/*.js）の全 literal `Router.navigate('X')` の base path segment（X から `?query` を除き最初の `/` まで）が `js/router.js` `_parseRoute` の扱う top-level route segment（`case 'seg':` label、または空文字=home default）に解決することを BLOCKING 強制。router.js は未知の第1 segment を `name:'home'` として parse しホームを描画するため、typo した nav target（`Router.navigate('rolesplit')`・リネーム後の stale target）はユーザーを意図先でなく **silent にホームへ誤誘導**する（throw も console error も e2e 失敗も無い。behavior e2e は各ルートを直接訪問時の描画は見るが in-page nav ボタンが live ルートを指すかは検査せず・screenshot は advisory）。Check 377（route.name ⟹ main.js render case）の **producer 面の双子**（377 は consumer=parse 済ルートに renderer が在る、395 は producer=nav 呼び出しが parse 可能ルートを指す）。template literal target（`apps/${app}` / `projects/${slug}`）は構造上動的ゆえ除外し no-`$` の文字列 literal のみ強制、JS 行コメントは strip して doc 例の false-positive を防ぐ。Check 375（icon）/376（data-action）/391（getElementById）/392（aria idref）/393（CONSTANTS）と同じ used⟹defined wiring レンズの navigate 面（target ⊆ router-handled segments） **検出は 2 記法**: literal だけを見る旧実装は、本リポジトリでより一般的な**データ駆動記法**（`Router.navigate(<識別子>)` を呼ぶ file が nav 先をデータ配列の `path: '<route>'` で持つ — js/components.js のサイドバーと js/hiring-risk-page.js の CTA カードで、強制対象 19 種のうち 12 種）を見逃しており、そこでの typo（`path: 'setting'`）は GREEN のまま利用者を silent にホームへ送っていた。実測: `path: 'settings'` → `path: 'setting'` で本 Check が RED。Check 112 / 130 / 375 / 376 / 393 / 402 と同じ「静的 Check が 1 綴りしか見ていない」class。palette の宛先は `hash:` 記法で Check 128 / 382 の router bijection が既に被覆 | BLOCKING |
| 392 | 静的リテラルの a11y id 参照（`aria-labelledby` / `aria-describedby` / `aria-controls` / `aria-errormessage` + `<label for>`）が定義済み id に解決することを BLOCKING 強制。dangling な aria idref は Check 391（getElementById）より高 severity で、accessible name/description/control の関連付けが assistive tech 上で切れる実 **WCAG 1.3.1/4.1.2 欠陥**（screen reader が label 無しの control をアナウンス）。id を片方でリネームすると visual 無変化・behavior e2e も素通りで silent（#563 a11y 属性 leak / #728 label 関連付けと同 class）。Check 391 の DOM-id used⟹defined wiring の a11y-idref 面。動的 idref（`aria-activedescendant='cmdk-opt-'+i` template literal / setAttribute）は self-consistent ゆえ静的リテラルのみ強制、`for` は JS キーワード衝突を単一行 `[ \t]*` colon 固定で排除 | BLOCKING |
| 391 | shipped JS の全 `getElementById('X')` リテラル target が定義済み id（index.html の `id="X"` / shipped-JS の `id: 'X'` h() prop / 動的 `el.id = 'X'`・`setAttribute('id','X')`）に解決することを BLOCKING 強制。id を index.html や別モジュールでリネームしたのに `getElementById('old')` を残すと DOM lookup が null を返し button/feature が **silent no-op** 化する（behavior e2e は content 描画のみ・screenshot は advisory ゆえ全 gate 素通り。#257 palette NAV 欠落 / #262 topbar 二重発火と同じ wiring 系 discoverability 破壊 class）。Check 375（icon）/376（data-action）/377（route→case）の used⟹defined wiring レンズの DOM-id 面（target ⊆ defined）。逆方向（定義 ⟹ 使用）は非強制＝index.html には JS 未参照の a11y/構造 id が多数あり正当ゆえ used⟹defined ガードで bijection ではない | BLOCKING |
| 375 | shipped JS の全 literal icon 名（直接 `createIcon('X')` 呼び出し + `createIcon(item.icon)`/`createIcon(app.icon)` へ流れる data field `icon: 'X'`）が `js/ui-components.js` の `getIcons()` registry key に解決することを BLOCKING 強制。`createIcon(name)` は未定義 name で silent に空 text node を返す（throw も console error も e2e 失敗も無い）ため、typo した icon 名は icon-only ボタン（削除/閉じる/メニュー）のアイコンを不可視化するのに verify も behavior e2e も advisory screenshot も素通りする。Check 133/134 の「file 存在 ⟹ 配線済」silent-wiring class を icon 使用面「icon 名が使われる ⟹ 実際に定義済」へ適用。getIcons() body を brace-parse し registry key を、shipped JS 全体から createIcon へ届く literal 名を集めて突合する | BLOCKING。**第 1 引数式の全体**（top-level ',' まで）を見て三項の**両枝**を検証する（条件部＝top-level `?` より前のリテラルは除外し `state.theme === 'dark' ?` を icon 名と誤認しない）。初版は `createIcon(` 直後の単一リテラルしか見ておらず、**三項の片枝 typo を見逃していた**（実測: `createIcon(open ? 'chevronUp' : 'chevronDwn', 16)` を注入しても GREEN ＝ トグルの片状態だけアイコンが消える silent broken-icon が素通り）。コメント除去 + root の `main.js` も走査。**375b = 逆方向（定義 ⟹ 使用）**: registry に足したまま一度も使われないアイコンは**全ユーザーへ配信される dead weight**。導入時の実測で **50 key 中 16 件（1,996 bytes）が never-wired**（`git log -S "createIcon('<name>')"` が各々ゼロ commit ＝ lost-wiring でなく初版からの残骸）で、Check 120 の byte 予算を無言で圧迫していた。先行定義が必要になったら Check を落とさず、使用箇所を同 PR で足すか意図を明記して carve-out する | BLOCKING |
| 374 | `js/settings-page.js` の `importJSON` が外部 JSON を生のまま `State.update` で adopt せず、マージ結果を `Store.validateAndNormalize` してから単一 `State.set` で commit する (normalize-before-adopt) ことを BLOCKING 強制。生を State.update で commit すると notify→render() が正規化前の生データ (strict モードの `merged.projects = parsed.projects` 生代入が malformed entry を SettingsPage の p.name/p.id dereference へ通し crash させうる) を描画する。従来は render-abort ordering (State.set の 2 度目 render が 1 度目の生 render を SettingsPage 到達前に abort) で偶発的に守られていたが、data-safety を描画順に依存させず restoreSnapshot と同じ「外部 ingestion は adopt 前に正規化」(#295/#561) invariant へ整合させる。importJSON 関数本体を brace-parse し `State.update(` を含まず validateAndNormalize を通すことを強制 (Check 130 の oninput no-State.update と同型の ingestion 版)。**2026-11-11（監査 #208 / #216）**: 関数本体のコメントを除いて読み、`validateAndNormalize` の戻り値（代入した変数か、呼び出しそのもの）が `State.set(` に渡ることを求める（部分文字列ではコメントの「validateAndNormalize していた」で満たされ、呼び出しを消しても、呼んで結果を捨てても緑だった）。**同日（監査 #217）**: `State.update (` のように括弧の前に空白のある呼び出しも読む | BLOCKING |

**Check 400 以上の行は [`check-repository-consistency-map-2.md`](check-repository-consistency-map-2.md) へ移した**（2026-11-29・d7・行は無改変・108 行）。地図は 1 冊で 403 KB になり byte の advisory（380 KB・Check 495）を越え、大半がこの表の 400 番台以降の行だった。**新しい Check の行は map-2 の表の末尾へ足す**。64（番号の一意）・105（地図と実装の一対一）・478（所在の列）は `_lib_check_map.CHECK_MAP_FILES` で両方を読む。

### カテゴリ F — 自己統治・テスト健全性・保守ガバナンス（self-governance / test health / maintainability）

チェックスクリプト自身の自己整合、E2E テストの構造健全性、保守性アンカー文書の存在、肥大化予算など、リポジトリの自己統治機構を守る。

| # | 検査内容（要約） | 級 | 所在 |
|---|---|---|---|
| 16 | `e2e/portfolio.spec.js` の screenshot テストに baseline-skip ガードがある | BLOCKING |
| 28 | `e2e/portfolio.spec.js` に `test()` のネストが無い。**2026-11-11**: 入れ子の test() を数える前に、共有の字句 helper で file ごとコメントを消す（行ごとの `/* */` → `//.*$` の 2 段の正規表現をやめた・Check 481） | BLOCKING |
| 29 | Playwright baseline 生成リンク健全（snapshot workflow ↔ spec env signal） | BLOCKING |
| 30 | v80+ 保守性アンカー文書が存在（repository-maintainability-map / main-js-extraction-map） | BLOCKING |
| 42 | docs/ アーティファクト配置・命名衛生（42a: incident-artifacts 直下の命名規約 / 42b: decision・improvement-notes の配置） | BLOCKING |
| 43 | main.js AIDK Isolated Kernel の構造健全性（43a: ヘッダマーカー / 43b: startViewTransition proxy / 43c: Trusted Types default policy / 43d: 単一トップレベル IIFE）。**43a は枠線 (║) 内の見出しとして、43b / 43c はコメントを除いた実行コードで照合する** —— main.js の WHY コメント自身が 3 つの検査文字列を引用しており、素の部分文字列では実装を消しても緑だった（2026-09-29 に mutation で実測） | BLOCKING |
| 45 | 本チェックファイルの docstring インベントリ ↔ コードセクション見出しの自己整合（45a/45b/45c） | BLOCKING |
| 52 | file-size budget advisory（BUDGET-DATA ブロックと現行行数の照合・main.js は strong-advisory） | **ADVISORY** |

---

## 2.9 意図的に Check にしない面（brittle gate を足さないための記録）

### 「1.4 草案は … と述べる」の引用が、草案から消えた語でないか —— は Check にしない（2026-11-16 に測って決めた）

**穴**: Check 470 は、引用の語が段落の挙げる条に在れば通す。地図は 1.0 と、段落が名乗った版の両方を使う。だから「1.4 草案」と名乗る
段落が、草案から既に外した語を引いても、1.0 にその語が在れば通る（T77 で §11.3 の理由の文を外したとき、`review-readings-6.md` §1.453 と
`submission-osd.md` の OSD 5 の行がそうなった）。

**測った**: 470 に ADVISORY の枝を試作した。条件は、引用と同じ文の中に「1.N 草案」の名乗りがあり、1.0 の名乗りが無く、名乗った草案の
どの条にもその語が無いこと。main では 4 件当たり、4 件とも誤検出だった。1.0 の語を 1.0 として引く register と errata の行が、
同じ文の中で 1.4 草案に触れていた（たとえば「1.4 draft line 280」）。T77 の枝では、本物 2 件が加わって 6 件になった。

**決めた**: 入れない。誤検出 4 件を黙らせる例外は、文の書き方に依る脆い gate になる。本物は、merge 前の
`measure_clause_overlap.py --compare` の「外した文に依拠するドシエの箇所」が、外向きと記録を分けて挙げる（T77 では 2 件とも挙げた）。
**条を変える試作には --compare を当てる**という手順（CLAUDE.md §7「条文を変える手順」）が、この面の網である。

**逆側**: --compare は merge 前の 1 回きりで、後から書いた段落が消えた語を引いても鳴らない。版を確定するときに --compare を 1 つ前の
確定版と草案の間で回し直せば、拾える（`prepare_version_freeze.py` はまだ回していない）。

### 「未採掘と書いた `#N` が閉じていないか」は Check にしない（2026-10-04 に測って決めた）

**動機は実害から来た。** CLAUDE.md §7 の「次の未採掘」が挙げる 3 件のうち **2 件は既に閉じており**、
本セッションはそのうち 1 件（測定の provenance を Check にできるか）について**道具を書き始めてから**
本 §2.9 に決着が在ると気付いた。**1 サイクル分の実害**で、形は `against.md` #264 と同じ ——
**列挙は、項目を消化しているその瞬間こそ更新されない。**

**機械化できそうに見えた理由**: register（`against.md`）は各行に `[CLOSED]` / `[OPEN]` を持つので、
「未採掘」「未着手」「未解決」の近くに在る `#N` の状態は**導出できる**。Check 469 が守っている
「自己申告の列挙」の一種に見える。

**測ったら誤検出が 15 件中 14 件だった。** 検出器（`未採掘|未着手|未解決|次にやる|未対処` の直後
400 字の窓から `#(\d{1,3})` を取り、register が `[CLOSED]` なら報告）を `CLAUDE.md` +
`LICENSES/*.md` に当てると 15 件。**真陽性は 1 件（#272）だけ。** 残り 14 件の内訳:

| 形 | 例 | なぜ正当か |
| :-- | :-- | :-- |
| **歴史の記述** | `BLIND-SPOTS.md`「3 件挙げていたが 2 件は既に採掘済みだった」→ 続く #1〜#10 | **その誤りを記録した文**であって、繰り返している文ではない |
| **同じ窓に別の役割の番号が入る** | §7 の bullet 末尾（`次の未採掘` の 400 字以内に run 自身の register 番号 #265〜#273 が並ぶ） | 番号は「この run が出した不利な事実」で、未採掘項目ではない |
| **未解決の論点に付した参照** | `reviewer-positions.md` の #102 / #104 | **論点は未解決だが、その論点を記録した register 行は閉じている**（記録は済み・課題は残る） |

**窓を狭めても直らない。** 真陽性の #272 は `未採掘` から **約 60 字**、偽陽性の #267 は
**約 50 字**にあり、**距離では分離できない**（§7 の bullet は 1 行 14,000 字級で、行単位も使えない
—— Check 436b / 458b で踏んだのと同じ構造）。分離に必要なのは「この `#N` は未採掘項目の識別子か、
それ以外の役割か」という**意味の判断**である。

**#977 / #1212 / 上項と同じ判断** —— Check 化すると**正当な歴史記述と参照を消す圧力**が生まれる。
**規律は手順の側に置く**: **この欄の項目は、着手する前に 1 回 grep して閉じていないことを確かめる**
（§7 にその一文を書いた）。**⚠ 逆側**: 手順は守られないことがある。実際 2 件とも、消化した
セッションが同じ欄を更新していない。**ただし「守られない手順」より「正しい記述を消す Check」のほうが
costly** —— 前者は 1 サイクル、後者は記録そのものを失う。

### 「公表した測定に道具名と日付が付いているか」は Check にしない（2026-09-28 に測って決めた）

**動機は強かった。** 2026-09-27〜28 に手で回す道具 6 本を再実行して出た 4 件の欠陥は、
**すべて「公表された数字の、方法・窓・日付のどれかが欠けている / 古い」形**だった
（`AUDIT-LEDGER.md` の 1 表）。**唯一きちんとしていた `review-corpus.md` §1.85 は窓を明示しており、
だからこそ 3 か月 → 78 か月へ広げて誠実に比べられた。** ならば「道具名の近くに数字が在るなら
日付も在ること」を機械強制できそうに見える。

**測ったら誤検出が多すぎた。** `LICENSES/*.md` で **道具名 `*.py` と数字を同じ行に含む行は 43 件、
そのうち日付が無いのは 22 件**。中身を読むと **大半が測定ではない** ——
`#68` / `#154` の数字は register の番号、`generate_gap_census.py --fetch` は再現手順、
`check_deployed_freshness.py` の行は層の説明、`measure_list_verbosity.py` の行は再実行コマンド。
**本当に測定を述べていた 1 件**（`ACD-1.2-CHANGELIST.md` の分類件数）は、
**直上の見出しに日付が在る**ので行単位では捕まらない。

**したがって行単位は brittle で、段落単位は曖昧である。**
**#977 / #1212 と同じ判断** —— **Check 化すると正しい記述を直す圧力が生まれる**（再現手順から
数字を消す、など）。**規律は道具の側に置く**: 各道具の docstring が窓と定義を述べ、
`AUDIT-LEDGER.md` が実行条件と結果を日付つきで記録する（既にその形になっている）。

**⚠ 逆側**: この判断は「drift しない」を意味しない。**2026-09-28 の 4 件は、機械ではなく
「道具を回す」という手順が見つけた。** **次に守るとしたら、Check ではなく「道具を回す頻度」である。**

### 逐語引用の忠実さ（2026-09-20・実測して撤回）

**動機は実在する** ——同日の掃引で**出典と食い違う引用が 6 件**出た（`against.md` #166）。
**だが CI で当てられる形にならなかった。**

**試したこと**: 「`§N.M` の近傍に在る `*"…"*` は本文の逐語引用だろう」として、
凍結本文（1.0 / 1.1 / 1.2）と突き合わせた。**母数 540・不一致 343。**
**中身を見ると、その 343 のほぼ全部が「条番号に言及する段落の中で引かれた*人の発言*」**で、
**本文の引用ではなかった** ——**検出器が誤っているのであって、ドシエが誤っているのではない。**

**なぜ絞れないか**: 「この引用は*本文*を引いているのか、*人*を引いているのか」は
**書かれている文の意味で決まる**（「§4.4 は *"…"* と述べる」か「氏は §4.4 について *"…"* と述べた」か）。
**正規表現で分けると、正しい引用を大量に RED にする**（#977 と同じ結論）。

**代わりに在るもの**: **外部 corpus に当てる手動の道具**（`verify_dossier_quotations.py`）と、
**その実行結果の台帳**（`LICENSES/AUDIT-LEDGER.md` §2 第 2 回）。
**CI には入れない** ——外部アーカイブの定期取得は壊れやすい（CLAUDE.md §7）。
**⚠ したがってこの面は「機械強制されていない」。** 台帳が、いつ・どの corpus で・
何件確認したかを述べるだけである。

**⚠ ただし「外部の人の発言」と違い、*本文の引用*は機械で当てられる（同日に成立した）。**
**錨を変えるだけでよかった** ——「文脈から本文引用らしさを推測する」のをやめ、
**「凍結された `ACD-1.0.txt` に一致するか」で確定させる。** 一致すれば、それは定義により
本文の引用である。**意味の判断が 1 つも要らない。**
実測: **117 件が本文引用と確定 / うち 1.2 で成立しないのは 12 件 / うち 11 件は
意図的に旧文言を引いているもの**（`ACD-1.2-CHANGELIST.md` の E 節）。

**それでも Check にしない。** 残る 1 件を弾くには「意図的に旧文言を引いている 11 件」を
**除外する判断**が要り、その判断は**その引用が欠陥の記述なのか現在の主張なのか**という
意味の問題に戻る。**版が切り替わる日に 1 度回す道具として使う。**

### docstring の行数記述 / Check 文言が名指しする js file（2026-08-20 実測・非強制）

**動機となった実バグはある**: `js/settings-io.js` を抽出したとき Check 374 の走査先だけを
新 file へ移し、**docstring・section header・失敗メッセージは `settings-page.js` を名乗った
まま**残った。失敗メッセージは「問題の場所を探しているまさにその時」に読まれるので、
古い file 名は**もうコードが無い file** へ読み手を送る。これは per-instance で是正した。

**だが機械化はしない。** 実際に Check を書いて走らせたところ、3 module が RED になり
**すべて正当な参照**だった:

| module | 名指し | 実態 |
| :-- | :-- | :-- |
| `checks_app_route.py` | `apps.js` | 「Settings の手動追加フォーム (js/apps.js SettingsPage)」= 抽出前の**歴史的経緯**の説明 |
| `checks_canon_config.py` | `ai-page.js` | 「実測: ai-page.js の実ハンドラを書き換えても…」= **実測例**の言及 |
| `checks_behavioral.py` | `ai-page.js` / `components.js` | 同上（cross-reference と実測例） |

「自分が読む file」と「文脈として挙げる file」の区別は**意味の判断**で、正規表現では
分けられない。Check 化すると **正当な cross-reference や歴史的経緯を消す圧力**が生まれ、
説明が痩せて実態より悪くなる（§2.9 冒頭の #977 と同じ結論）。

**CLAUDE.md §7 が improvement-notes を全件参照すること、も Check にしない**（2026-08-27 に検討）。
実測すると 35 件中 21 件が §7 から参照されていないが、**これは正しい状態**である。§7 は
「現在の state of play」で、cold-start の AI が turn 1 に読む一次ハンドオフなので、
**古い run の記録が落ちていくのが設計どおり**。全件参照を強制すると §7 が無制限に膨らみ、
一次ハンドオフとしての価値（短時間で現在地が分かる）を失う。全件の目録は
`docs/incident-artifacts/README.md` が持ち、**Check 75 が「artifact ⟹ README に記載」を
BLOCKING で強制済み**なので、発見可能性はすでに担保されている。§7 と README は
「現在の状態」と「全履歴」で役割が違い、片方にもう片方の責務を負わせてはならない。

**docstring の行数記述も同様**: 30 葉を走査すると「抽出時 1,370 行だった」「837→461 行へ
縮小」等が大量に引っかかるが、**いずれも過去の記録として正しい**。現在値の主張は
`file-size-budget.md` §2 表が単一ソースで、そちらは Check 424 が `wc -l` 一致を強制している。

**代わりに何が守るか**: Check を retarget するときは走査先・docstring・section header・
失敗メッセージを**同じ commit で**直す、という規律（Check 45 が docstring↔section の
bijection を、Check 70/105 が総数と map の同期を強制するので、番号面の drift は機械が止める）。


新しい Check を足す前に読むこと。**「機械的に検査できる」と「機械的に強制すべき」は別**で、
ここに挙げた面は実測したうえで **Check にしないと決めた**。強制すると正しい記述を壊す。

### prose 中のパス参照（インラインコードで書かれた `path/to/file.ext`）

2026-08-10 に全 md 333 ファイルを走査し、パス様のインラインコード **494 箇所**のうち
**56 箇所が解決しない**ことを実測した。だが**その大半は正しい記述**である:

| 内訳 | 例 | なぜ正しいか |
| :-- | :-- | :-- |
| **歴史記述** | `js/quiz-data.js`（10 箇所） | Stage 3 で 1 ファイルへ抽出し Stage 3-b で 4 分割した**経緯**の記述。現存しないのは分割したからで、書き換えると**履歴を偽る** |
| **仮定の例示** | `lib/version_checks.py` / `lib/aio_checks.py` | 「将来 `lib/` 分割を行う場合の候補（例: …）」という**意図的に存在しない**名前 |
| **アーカイブ** | `docs/session-records/*` からの旧 incident-artifact 参照 | アーカイブは当時の状態を保存するもの |
| **プレースホルダ** | `docs/files/...md.md` | `...` は説明用の省略記号でパスではない |

**Check 化すると**、これらを「直す」圧力が生まれ、履歴の書き換え・例示の削除という
**実態より悪い状態**を招く。逆に例外リストで守ろうとすると、リストの保守コストが
守る価値を上回る（除外条件が「歴史か否か」という**意味の判断**で、機械には決められない）。

**では何を強制するか**: `docs/files/**/*.md` の frontmatter `canonical-ref:`（**Check 419**）。
こちらは「この file を理解するには次を読め」という**現在形の導線**しか書かれない面で、
歴史も仮定も混ざらないため、解決性を機械強制しても正しい記述を壊さない。

同じ走査で見つかった **1 件の genuine な不正確さ**（Check 5 の説明が
`.well-known/agent-skills/index.json` を `agent-skills/index.json` と prefix 落ちで書いていた）は
本 increment で修正済み。**「検査できる面すべてを gate にする」のではなく、
gate にして安全な面だけを選ぶ**のがこのリポジトリの方針。

### consistency mutation の anchor 一意性（Check 420 の consistency 側）は Check にしない（2026-11-01 に測って決めた）

**動機**: Check 468m の mutation の `find` が 1.4 草案に 2 回現れ（§16.4 の語句が冒頭の変更一覧にも
引用されていた）、`replace(find, replace, 1)` が**先頭 = 変更一覧**を打って §16.4 は無傷だった。
468m は §16.4 の節だけを読むので発火せず、作成時の帰属確認で気付いた。Check 420 は E2E 側にしか
一意性を求めておらず、根拠は「consistency 側は file 全体を走査する Check が受けるので非一意でも害が無い」。

**測ったら非一意の consistency mutation は 464 件中 19 件で、19 件とも週次 probe で捕捉されていた**
（2026-11-01 の dispatch・全 12 ジョブ success）—— 狙う Check が file 全体を読むので、どの出現を打っても
発火する。**害が出るのは「節だけを読む Check」を狙う mutation だけ**で、その場合は probe が
SURVIVED / MISATTRIBUTED として捕まえ、定期実行の失敗は Issue に出る（`mutation-probe.yml` の report job）。
一律に一意性を求めると、害の無い 19 件の anchor を書き換える churn だけが生まれる。
**規律として残すこと**: 節を読む Check に mutation を足すときは、`find` の出現回数を作成時に数える
（468m は直後の `,` まで含めて一意にした）。


## 3. 級別サマリ（BLOCKING / ADVISORY）

| 級 | チェック数 | 該当 |
|---|---:|---|
| BLOCKING（失敗で exit 1） | 114 | Check 52/60 を除く全カテゴリのチェック（Check 53〜59, 61〜118 を含む。サブチェックを持つものは全サブが BLOCKING） |
| ADVISORY/WARNING（exit に影響しない） | 4 | Check 34（honest dating）・Check 36（future-dated lastmod）・Check 52（file-size budget）・Check 60（ESLint warning baseline） |

注: Check 34/36 は元から WARNING 級として設計されている（公開面の軽微な日付ずれを観測するが、ビルドを止めない）。Check 52 は quiz-domain-split + bloat-governance increment で追加した advisory（肥大化予算は CI を止めるべきでないため）。Check 53（modulepreload 解決）・Check 54（eslint↔@eslint/js メジャー一致）は console-fix increment で追加（ともに BLOCKING）。Check 55（CI lint-target 整合）・Check 56（factory-pattern 引数被覆）は v80+ Stage 5-k CI hygiene fix で追加（Stage 5-j 隠れバグ再発防止・ともに BLOCKING）。Check 57（modulepreload ↔ _modules47 集合）・58（e2e ALL_ROUTES ↔ main.js switch 集合）・59（file-size-budget §2/§4 集合）・61（factory docstring marker）は post-Stage 5 「CI 更なる手厚化」増分で追加（structural coherence 強制・全 BLOCKING）。Check 60（ESLint warning baseline 回帰）は同 increment で追加した advisory。Check 62（AIO entity canonical_url cross-surface 一致）・63（crawler discovery origin alignment）・64（map table 昇順）・65（Last-Updated ISO-8601 形式）・66（title entity-identifier）・67（workflow permissions 明示）・68（dependabot 二 ecosystem）・69（engines.node ↔ CI pin）・70（runbook §9 cross-reference）・71（BUDGET-DATA path 実在）は post-Stage 5 「CI 更なる手厚化 v2」増分で追加した 10 件の構造整合性 BLOCKING（全て exit に影響）。残るチェックはすべて BLOCKING である。

---

## 4. 将来の `lib/` 分割に向けた指針（本 increment では実行しない）

第一段階として、§1 の純 helper（`read` / `read_bytes` / `extract` / `_csp_sri_hash`）を `.github/scripts/lib/io_utils.py` のような単一モジュールへ切り出す案が最も安全である。これらは Check 番号を持たず副作用も小さいため、Check 45 の自己整合（番号体系）を壊さない。切り出し後は、(a) `python3 .github/scripts/check_repository_consistency.py` をローカルで実行して同一結果になること、(b) GitHub Actions の `architecture-validation.yml` でも同じ import path が解決すること、の両方を確認する。Python の import path は、スクリプトが `.github/scripts/` 配下で実行される前提に依存するため、`sys.path` への追加か相対 import の設計を慎重に行う。

第二段階以降として、カテゴリ単位（A〜F）でのチェック本体の分割が考えられるが、これは Check 45 の前提（docstring インベントリとコードセクションが同一ファイル内で対応する）の再設計を伴うため、helper 抽出が安定し、かつ Check 45 を「複数ファイルにまたがるインベントリ」に対応させる設計が固まってから着手する。本マップは、その判断のための地図である。

### 更新（2026-07-05）— 分割トラック開始（owner 合意 C-first）

上記の前提（Check 45 の複数ファイル対応）は **`CHECK_SOURCE_FILES` list + `_aggregate_check_numbers()`**（#253 で敷いた横断集約 foundation）で既に満たされており、owner との議論タイム合意（`docs/incident-artifacts/decision-v80-phase4-bloat-reduction-1000-line-threshold.md` の Addendum）を受けて **check.py 分割トラックを開始した**。

- **Phase 1 PoC 完了（PR #577）**: maintainability/test-health 系の Check 361-364 を `.github/scripts/checks_maintainability.py` へ **`run(ctx)` 明示 context 注入方式**で抽出（monolith 15,913→15,749 行）。#253 が net-negative とした `exec` 方式を使わず、`ctx` に check/errors/warnings/ROOT を同一オブジェクト参照で渡すことで挙動 byte-equivalent を実証。自己整合 Check 45/70/105 が monolith + module を横断して成立。
- **確立した分割パターン**（Phase 2+ で踏襲）: ①孤立カテゴリ選定（monolith の共有 computed 変数に依存せず ctx 提供物のみ使う Check 群）→ ②`checks_<cat>.py` に `run(ctx)`（section は +4 indent・docstring inventory も移す）→ ③`CHECK_SOURCE_FILES` 登録 → ④`verify` で 45/70/105 緑を確認 → ⑤`docs/files` mirror（Check 108）。
- **不動点**: Check 45 自身（`_aggregate_check_numbers` を呼ぶ集約器）は monolith に残す。main.js/html 等の共有 global を直接読む Check は ctx へその content を足すか module 側で re-read する。

したがって「本 increment は分割を行わず」は Phase 0（#253 準備）時点の記述であり、現在は **段階分割を実行中**（sustained track・一撃分割は依然厳禁）。

### §2.10 「ドシエが名指しする実装 module」を Check にしなかった理由（2026-09-22 に測って退けた）

**動機**: `docs/files/LICENSES/ACD-1.0.submission-reference.md.md` が
「`checks_license_dossier.py` の Check 460」と述べていたが、**460 は
`checks_license_self_reporting.py` に在る**（過去の分割で置いていかれた）。
module 分割はこのリポジトリで繰り返し起きるので、drift は構造的に見えた。

**測った。そして自分の検出器が大量に誤報した。**

| 走査 | 主張数 | 「食い違い」 | 実際 |
|---|--:|--:|---|
| 近接マッチ（同じ行に module 名と `Check N`）| 104 | 93 | **ほぼ全部が誤検出**。大半は `docs/incident-artifacts/`＝**分割前に書かれた歴史記録**で、書き換えれば履歴を偽る（§2.9 と同じ線引き）|
| 同上・規範層に限定 | 61 | 52 | **まだ誤検出。** 大半は集約器 `check_repository_consistency.py` を名指す形で、**集約器は実際に全 Check を走らせる**ので誤りではない |
| 同上・集約器を除外 | —— | 12 | **現物を読んだら 4/4 が誤検出** —— 同じ行に module 名と `Check N` が**別件で**並んでいるだけ（例: 「Check 4/5 や `check_aio_digests.py` が赤化」）|
| **直接帰属の 3 形だけ**（`` `X.py` の Check N`` / `Check N … 実装: X.py` / 表の `実装:` 欄）| **6** | **0** | **clean。** 唯一の実欠陥は上の 1 件で、同じ増分で修正済み |

**結論: Check にしない。** 真に検証すべき主張は **6 件**しかなく、
**そのうち誤りは既に 0** である。一方、母数を広げた検出器は
**誤検出率 100%（4/4 を現物確認）** で、Check 化すれば
**正しい記述を「直す」圧力**を生む（§2.9 と同じ害）。

**この節の価値は結論ではなく経過である。** ——**「52 件が食い違う」と報告する 1 歩手前だった。**
止まったのは、**現物を 4 行読んだから**である。
**近接は帰属ではない。数を報告する前に、その数を作った道具で当たった現物を読め。**

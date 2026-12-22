# file-size-budget.md

```
Last-Updated  : 2026-06-16
Maintained-By : AI agents under Yuta Yokoi (横井雄太) orchestration
Track         : v80+ staged major update (Phase 3 — Check 110 a11y coverage bijection: check_repository_consistency.py 行数 4,300 / budget 4,400・_lib_io.py 217 / 250 へ同期)
Subject       : 主要ファイルの行数予算（line budget）と、肥大化の「許容」「抑制」分類
Canonical-Ref : AI2AI.md (canonical) / docs/architecture/repository-maintainability-map.md
Enforced-By   : check_repository_consistency.py Check 52（ADVISORY / 非ブロッキング）
Status        : 本 increment で新設。Check 52 が本ファイルの BUDGET-DATA ブロックを唯一のソースとして参照する。
```

> **正本階層:** `AI2AI.md` が canonical、`llms-full.txt` が ground truth。本ファイルはそれらに従属するアーキテクチャ文書であり、矛盾時は上位を正とする。

---

## 0. なぜ「予算」なのか — 行数を観測対象にする理由

肥大化解消（bloat reduction）を継続的に行うリポジトリでは、「大きいから分ける」という反射的な判断は、しばしば害になる。理由は、このリポジトリにおける行数の増加が、二つのまったく異なる性質を持つからである。

第一の性質は **抑制すべき肥大化** である。`main.js` のように、機能を直接書き足すことでファイルが膨らんでいく類のものを指す。これは保守性・可読性・レビュー負荷の観点から積極的に抑え込むべき増加であり、放置すると単一ファイルが「誰も全体を把握できない」状態へ漸進する。v80+ トラックが段階的な物理分割（Stage 2 で pure utility、Stage 3 で static data、Stage 3-b で quiz データのドメイン別細分化）を進めてきたのは、まさにこの第一の性質に対処するためである。

第二の性質は **価値として増えてよい肥大化** である。`docs/session-records/AI2AI-archive.md` のようなセッション記録、`docs/incident-artifacts/` 配下の decision record と improvement notes、そして `llms-full.txt` / `AI2AI.md` といった AIO 正本層がこれにあたる。これらは「証跡」「履歴」「機械可読な権威コンテキスト」そのものであり、行数が増えること自体が、proof-of-work としての価値の増加を意味する。ここに行数だけを根拠にした削減圧力をかけると、リポジトリが本来持つべき監査可能性・再現性・AIO 効果を、保守性という名目で毀損してしまう。

したがって、行数という単一の指標で「良し悪し」を判断するのは誤りである。必要なのは、**ファイルごとに「どちらの性質の増加なのか」を分類し、抑制すべきものにだけ上限（ceiling）を設けて観測する** 仕組みである。本ファイルはその分類と上限を単一ソースとして定義し、`check_repository_consistency.py` の Check 52 がこれを機械的に照合する。

重要な設計判断として、**Check 52 は ADVISORY（非ブロッキング）である**。上限を超えても CI は失敗しない。警告（warning）を出すだけである。これは、上で述べた「価値として増えてよい肥大化」を CI が誤ってブロックする事故を防ぐためであり、同時に「正当な理由のある増加（新しい安全コメントの追加、新しい証跡の追加など）」を、機械が一律に止めてしまわないためである。`main.js` だけは、オーナーがこの advisory を事実上ハードな制約として扱う——すなわち、`main.js` の上限超過の警告が出たら、それは「機能を直接書き足してはいないか」を必ず人間が確認すべきシグナルである。

---

## 1. 予算分類の定義

| 予算種別 | 意味 | 上限（ceiling）の有無 | 代表ファイル |
|---|---|---|---|
| `strong-advisory` | 強い抑制対象。減少方向が望ましく、増加は厳しく観測する | あり（現行行数に近い tight な上限） | `main.js` |
| `advisory` | 通常の抑制対象。分割候補だが、緩やかに観測する | あり（現行行数より少し上の loose な上限） | `js/pure-utils.js` / `js/quiz/*-quiz-data.js` / `style.css` / `check_repository_consistency.py` |
| `protected` | AIO 中核・正本層。安易に分割せず、行数で圧力をかけない | なし（`-`） | `index.html` / `llms-full.txt` / `AI2AI.md` |
| `archive-growth-ok` | 証跡・履歴。増えること自体が価値 | なし（`-`） | `docs/session-records/AI2AI-archive.md` / `ChatGPT2ChatGPT.md` / `docs/incident-artifacts/*` |

上限が `-`（なし）のファイルは、Check 52 の照合対象外である（行数をいくら増やしても警告は出ない）。上限が整数のファイルだけが、現行行数と照合され、超過時に advisory 警告を出す。

---

## 2. 現行予算と実測行数（bloat-reduction 反映: 2026-07-04 更新 / 一部行は 2026-06-10 スナップショット）

下表は人間可読な要約である。機械可読な真正ソースは §4 の `BUDGET-DATA` ブロックであり、Check 52 はそちらだけをパースする（本表が drift しても Check 52 の挙動は §4 に従う）。**本表の「実測行数」列は Check 424 (BLOCKING) が `wc -l` との一致を機械強制し（`LICENSES/` の行だけ ±50 行の幅を許す。隣り合う行の数字が PR どうしを衝突させていたため。上限の判定は実物の行数で行うので幅は上限を緩めない。直すときは `npm run sync-sizes`）、ファイル集合の一致は Check 59 (BLOCKING) が強制する。** 以前はどちらも「一致は人間レビューで保つ」としていたが、実測したところ 62 行中 44 行が stale (最大 366 行ズレ) で、列見出しが「実測行数」と名乗りながら 71% が実測でなかったため機械強制へ移した。2026-07-04 の bloat-reduction (owner 受諾の 1,000 行しきい値) で pages.js / apps.js / components.js を分割し、生じた葉モジュール (ai-page / pomodoro-page / hiring-risk-page / home-page / ai-knowhow-page / projects-page / project-detail-page / command-palette) と mutation_samples 分割ファイルを §4 に登録・本表へ追記した。分割で縮小した行 (apps/components/pages) は budget を実態へ tighten し、Check 52 advisory が実効化するようにした。

| ファイル | 実測行数 | 予算（上限） | 予算種別 | 方針 |
|---|---:|---:|---|---|
| `main.js` | 1361 | 1,500 | `strong-advisory` | Stage 5-q/r/s で 7,785→1,086 行（**−86%**）まで縮小。以降は葉抽出の factory 配線追加で微増（機能の直接追加ではない）。残部は AIDK Kernel + view-transition/render core (Check 43 で保護)。**2026-08-26 是正**: 予算が 7,785 行時代の 6,400 のまま残り、実測に対し **4.7 倍**で **advisory が永久に鳴らない**状態だった。main.js は Check 365 の hard ceiling 対象外ゆえ、**この予算が唯一のサイズ信号**であり、それが死んでいた。§1 の分類表が `strong-advisory` を「現行行数に近い tight な上限」と定義しているのに、実際にはリポジトリ最緩の予算になっていた（分類の宣言と実態が真逆）。実測 1,356 に対し 1,500（比 1.11・headroom 144 行）へラチェットダウンし、Check 455 が tightness を BLOCKING 強制する。同時に本行の散文が「現在 1,196 行」と実測 1,356 から drift していたのも是正した（Check 424 は「実測行数」列は強制するが散文は見ない） |
| `js/aidk-rails.js` | 437 | 550 | `advisory` | Stage 5-l (AIDK Rail) 新設。AIDK Rail 5 IIFE 合体 factory (RouteState/EffectRails/BindingRegistry/ActionDelegator/DiagnosticsRail)。closure-deps = none + 引数注入。命名: PR #37。Stage 5-l は本 entry (AIDK Rail) を指し、PR #33 の Meta Management は changelog 上では 5-k' と呼称（命名衝突を honest dating で記録） |
| `js/apps.js` | 672 | 650 | `advisory` | Stage 5-n 新設。Productivity Apps factory（TaskPage/TodoPage/NotesPage + private state）。**2026-07-04 bloat-reduction: AIPage → js/ai-page.js / PomodoroPage → js/pomodoro-page.js。2026-07-05: SettingsPage → js/settings-page.js へ分離し 837→458 行**。budget を実態 +headroom へ tighten |
| `js/settings-page.js` | 531 | 800 | `advisory` | 2026-07-05 bloat-reduction 分離 (js/apps.js より・最大 page ~373 行)。Settings factory（import/export/snapshot/手動追加/正規化）。private state = settings* (let × 7)。restore/import は Store.validateAndNormalize を通す (#93/#295/#561)。**2026-08-14: 記録値が 408 のまま drift していたのを実態 531 へ同期し advisory を 600 へラチェット**。**2026-08-20: #1178 (取り込んだ entry の中身が上限で削られる分の honest 報告) で 648 行となり advisory を 700 へラチェット**。**2026-08-20: import の「対象」モードを appsData にも効かせる修正 (既定の「追加のみ」が既存タスクを全消ししていた実バグ) で 716 行となり advisory を 800 へラチェット** —— 増分は id 併合ロジックと、なぜモード別の意味論が要るかの WHY。ハードゲートは Check 365 (1,000 行) のままで、次に大きく伸びるときは import 系を葉モジュールへ分離する —— 増分は照合ヘルパ 2 つと、なぜ entry 単位カウントでは足りないかを実測値付きで記録した WHY コメント —— 増分の大半は #1035〜#1040 の backup 契約バグ 6 件を記録した WHY コメントで、ロジックの肥大ではない。ハードゲートは Check 365 (1,000 行) のまま |
| `js/settings-io.js` | 353 | 400 | `advisory` | 2026-08-20 bloat-reduction 分離 (js/settings-page.js より・746→483 行)。Settings の入出力 factory（export 4 形 / import の形の正規化 / lossParts）。UI フラグは getter 注入で読み取り専用ゆえ closure を持ち出さない |
| `js/brand.js` | 65 | 120 | `advisory` | Stage 5-f 新設。Brand manager（primary palette/font switcher）factory。closure-deps = none（葉契約）+ Storage を引数注入 |
| `js/components.js` | 514 | 600 | `advisory` | Stage 5-m 新設。UI page components factory。**bloat-reduction: HomePage / ProjectsPage / ProjectDetailPage / AIKnowhowPage を個別葉モジュール (js/home-page.js 等) へ分離し 1,335→454 行**。budget を実態へ tighten |
| `js/ai-knowhow-page.js` | 327 | 450 | `advisory` | bloat-reduction 分離。AI 活用ノウハウページ factory。closure-deps = none + 引数注入 |
| `js/ai-page.js` | 221 | 300 | `advisory` | 2026-07-04 bloat-reduction 分離 (js/apps.js より)。AI アシスト（ローカル版）factory。private state = aiLoading 1 個 |
| `js/command-palette.js` | 279 | 300 | `advisory` | Command palette (Cmd+K omni-nav) factory。closure-deps = none + 引数注入 |
| `js/hiring-risk-page.js` | 414 | 550 | `advisory` | 2026-07-04 bloat-reduction 分離 (js/pages.js より)。採用リスク低減ページ + 専用 helper。static content |
| `js/home-page.js` | 358 | 450 | `advisory` | bloat-reduction 分離 (js/components.js より)。ホームページ factory |
| `js/pomodoro-page.js` | 364 | 400 | `advisory` | 2026-07-04 bloat-reduction 分離 (js/apps.js より)。ポモドーロタイマー factory。private state = pomodoroTimer 1 個。stale-closure 対策温存 |
| `js/project-detail-page.js` | 194 | 300 | `advisory` | bloat-reduction 分離 (js/components.js より)。プロジェクト詳細 + 関連推薦 factory |
| `js/projects-page.js` | 252 | 300 | `advisory` | bloat-reduction 分離 (js/components.js より)。プロジェクト一覧 + 検索 factory |
| `js/constants.js` | 94 | 150 | `advisory` | Stage 5-d 新設。実行時定数（STORAGE_KEY / LIMITS / timing / DEBUG / TAB_ID）。closure-deps = none |
| `js/fatal-overlay.js` | 231 | 300 | `advisory` | Stage 5-r 新設。Fatal overlay + Global Safety Net factory（エラー判定 + Shadow DOM フォールバック UI + setInterval ウォッチ）。closure-deps = none + render 注入 |
| `js/identity.js` | 36 | 80 | `advisory` | Stage 5-e 新設。AUTHOR（DISPLAY_NAME / AUTHORITATIVE_NAME / JAPANESE_NAME）純データ。closure-deps = none |
| `js/meta-management.js` | 218 | 280 | `advisory` | Stage 5-k' (Meta Management) 新設。Meta Management factory（updateDocumentHead/announceRouteForAccessibility/injectRouteEntityAnchor/injectStructuredData + applyMeta ファサード）。closure-deps = none + 引数注入。命名: PR #33。元 commit message では Stage 5-l と記録されたが、PR #37 で AIDK Rail も同名となったため、changelog 上では 5-k' として区別する（commit message は append-only で残置） |
| `js/mobile-drawer.js` | 257 | 280 | `advisory` | Stage 5-q 新設。Mobile Drawer factory（syncMobileDrawer / secureExternalLinks / __setAppInert / __lockBodyScroll / __trapFocus / __releaseFocusTrap / openDrawer / closeDrawer + state）。closure-deps = none + 引数注入 |
| `js/ui-components.js` | 349 | 400 | `advisory` | Stage 4 新設。DOM ビルダー・SVG アイコン・Toast・BGM の葉モジュール。安定 |
| `js/router.js` | 221 | 250 | `advisory` | Stage 5 新設。Hash-based SPA ルーター葉モジュール。安定 |
| `js/state.js` | 287 | 320 | `advisory` | Stage 5-h 新設。State factory（clone-on-update isolation + subscriber + cross-tab + auto-save）。closure-deps = none + 引数注入。旧 Proxy 型安全モニタは never-activated だったため除去済 |
| `js/page-meta.js` | 66 | 120 | `advisory` | Stage 5 新設。ページ SEO メタ単一ソース（AI SURFACE）。安定 |
| `js/pages.js` | 287 | 400 | `advisory` | Stage 5-b → Stage 5-j fix。factory pattern (createPages)。**2026-07-04 bloat-reduction: HiringRiskPage + 専用 helper を js/hiring-risk-page.js へ分離し 650→267 行** (残り RoleSplitPage / NotFoundPage)。budget を実態へ tighten |
| `js/perf-guards.js` | 89 | 250 | `advisory` | Stage 5-s 新設。Performance Guards factory（Layout Thrashing + Media Lifecycle 2 つの DOM API prototype hook）。closure-deps = none + 引数注入なし |
| `js/pure-utils.js` | 245 | 400 | `advisory` | Stage 2 抽出済みの純ユーティリティ。安定 |
| `js/quiz-renderer.js` | 407 | 450 | `advisory` | Stage 5-o 新設。Quiz Renderer factory（QuizPage + 4 domain lookup table）。closure-deps = none + 引数注入。**2026-08-23 ラチェット 400 → 450**: 407 行の内訳は コメント 132 / 空行 42 / **コード 233**。超過は冗長さではなく**実バグ修正 6 件の蓄積**（#186 重複 class によるデータ欠落 / #285 stakeholder 検索漏れ / #296 章見出し検索漏れ / #684 検索語の persist / #928 装飾絵文字の a11y ツリー露出 / #1243 読み込み中の検索語欠落と「未着を見つかりませんと偽る」）。**分割は net-negative と判断**: `_filterBy` は 35 行の純関数だが、新 module + mirror doc + 予算登録の churn に見合わず、#253 で同型の判断をしている。BLOCKING（1,000）までの余裕は大きい |
| `js/storage.js` | 74 | 120 | `advisory` | Stage 5-c 新設。Safe localStorage ラッパ。closure-deps = none |
| `js/store.js` | 748 | 750 | `advisory` | Stage 5-g 新設。Store factory（default data + load/validate/normalize/similarity）。closure-deps = none（葉契約）+ 引数注入。2026-08-10 に profile 正規化の型ガード（truthy な非文字列がフィールドを空にする ingestion バグの修正）と safeUrl の欠落時 fallback 是正 + WHY コメントで 659 行へ。1,000 行の BLOCKING 上限（Check 363/365）には十分な余裕がある |
| `js/theme.js` | 108 | 120 | `advisory` | Stage 5-i 新設。Theme factory（system/dark/light cycle + matchMedia listener）。closure-deps = none（葉契約）+ 引数注入 |
| `js/quiz/aws-quiz-data.js` | 819 | 900 | `advisory` | Stage 3-b 分割済み。AWS 問題集（最大データセット） |
| `js/quiz/pm-quiz-data.js` | 271 | 350 | `advisory` | Stage 3-b 分割済み。PM 問題集 |
| `js/quiz/quality-quiz-data.js` | 275 | 350 | `advisory` | Stage 3-b 分割済み。品質・プロセス問題集 |
| `js/quiz/architecture-quiz-data.js` | 137 | 250 | `advisory` | Stage 3-b 分割済み。v29 意思決定問題集 |
| `style.css` | 2412 | 2,500 | `advisory` | **単一 stylesheet は設計制約** (`docs/session-records/CLAUDE-handoff-archive.md` の 2026-07-04 の run が index.html / main.js と並べて「設計制約」と記録)。cascade は**順序に依存する**ので、section 分割は「行数を減らす」以上のリスクを持つ —— @layer / media query の順序が変わると**特異度を上げずに上書きしていた規則が効かなくなる** (実測 2026-08-20 #1171: media query を基本ルールより前に置いたら上書きが効かなかった)。予算は「無制限に伸ばさない」ための緩い天井として実態 +100 行程度に置く。**分割するなら** @layer 境界で切り、screenshot baseline 再生成 (§3 の dispatch → PR 経路) と対で行う |
| `.github/scripts/check_repository_consistency.py` | 942 | 950 | `advisory` | **2026-07 の check.py 分割トラックで実 Check ロジックを 53 個の `checks_*.py` module へ ctx 注入で分散済み**（15,913→796 行）。本体は薄い dispatcher（module 読み込み + 自己整合集約 Check 45/70/105 の不動点）に縮小した。ceiling 4,750 は分割前の +headroom 値で現状は大幅な余裕があり緩い（実効的な上限は Check 365 の全非 A テキスト ≤1,000 BLOCKING）。各カテゴリ Check は個別 `checks_*.py` 側の budget で管理する（**2026-08-26 是正**: この記述は長らく宣言だけで、実際には `checks_*.py` は 1 件も BUDGET-DATA に登録されて おらず Check 52 の advisory が構造的に鳴らなかった。危険域に達した module を登録し、Check 454 が「>800 行なら登録必須」を BLOCKING 強制する） |
| `.github/scripts/census_decision_statements.py` | 950 | 950 | `advisory` | OSI の 2 つのリストのアーカイブ全数から決める側の発言・未読の候補・法的レビュー不在の自己申告を数える census（Check 498 (h)/(h2) と提出のゲート 6c が読む候補一覧の作り手）。2026-12-01 に別の AI の訂正 7 本（census-b1・件名の正規化・重複の除き方・月次写しの検査・読了の転記）を採って 800 行を越えた（Check 454）。**2026-12-03 に 978 行で advisory を越えたので、読了と候補の一覧の file の選び方・行の読み方・入力の揃い（約 100 行）を `_lib_census_rows.py` へ無改変で分けた（re-export・定義の指紋は不変）**。次に伸びたら、候補の作り方（threads）と規則・レビュー不在（rules / noreview）を分ける |
| `LICENSES/ACD-1.0.review-responses.md` | 444 | 900 | `advisory` | OSI での議論・審査を想定した問答ドシエ（現在の投稿先は `license-discuss`）。**レビューで実際に指摘を受けたら追記する**設計なので、Q&A は今後も増える（＝ append-log 的に伸びる面）。advisory 900 に当たったら**テーマで分割する**（第 1 波=テキストの中身 / 第 2 波=起草の出自・名称・運用 / 以後=実際に受けた指摘）。時系列の log ではないので rotate ではなく主題分割が正しい。2026-08-26 に Check 454 が**この file 自身に発火**して登録された（早期警告の二層設計が意図どおり働いた実例）。**同日中に予告どおりテーマ分割を実施**（総論=本 file / 条項別=`-clauses` / 出自・名称・運用=`-meta`）。警告が出た時点で「後で考える」ではなく即座に分けたので、BLOCKING には一度も当たっていない |
| `.github/scripts/checks_governance_sync.py` | 847 | 950 | `advisory` | 統治文書の同期 Check 群（規範層の defer 理由 436 / venue の単一ソース 458 / ライセンス文書の到達性 459 / **自己申告件数** 460 ほか）。**2026-08-27 に Check 454（危険域 >800 行は登録必須）が本 file 自身へ発火して登録された** —— 同日に作った早期警告が、作った本人の module を最初に捕まえた実例 |
| `LICENSES/ACD-1.0.comparison.md` | 898 | 900 | `advisory` | 既存ライセンスとの逐条比較、および**外部レビューの実例から還元した節**（§1.45 AI-MIT / §1.46 PBZC / §1.47 MIT-I / §1.48 Modified 0BSD）。**2026-09-07 に 800 行を越え Check 454 が発火して登録された。** advisory は BLOCKING (1000) の 100 行手前。**分割の履歴**: §1.45〜§1.50 は 2026-09-08 に `ACD-1.0.review-precedents.md` へ（この欄はその後も「次に越えたら切り出す」と書いたまま古くなっていた）。**§1.96 / §1.97 / §1.104（gap の主張を本文に当てた測定）は 2026-09-25 に 893 行・advisory の手前で `ACD-1.0.gap-measurements.md` へ**切り出した。**次の候補**: §1.7（承認済みの「留保」・約 230 行）—— 条項比較の中で唯一「reach の限界」という別の問いを扱う |
| `LICENSES/REASONS-1.0-TO-1.4.md` | 840 | 900 | `advisory` | 議題 62 の英文の理由の 1 枚（2026-12-03）。源（凍結の各版の変更の一覧の付録・`bd5d71e3^`・errata・REDLINE・訳の JSON）から `acd-compact/tools-657c/a62/assemble.py` で組み立てる。出す版が 1.5 に替われば 1.4→1.5 の段を足して伸びるので、1,000 行に近づいたら版の段ごとに分冊する。 |
| `LICENSES/ACD-1.0.review-precedents.md` | 879 | 900 | `advisory` | `license-review` / `license-discuss` の記録から読み取った、ACD-1.0 に当たる指摘と当たらない指摘（切り出し時点で §1.45〜§1.50、以後 append）。**2026-09-08 に `comparison.md` が advisory を越えたので切り出した** —— 読者も用途も違う（前者は「どれを選ぶべきか」、本書は「この提出は何を言われるか」）。**節番号は変えていない**ので既存の `§1.4x` 参照はそのまま解決する。advisory は BLOCKING (1000) の 100 行手前 |
| `LICENSES/ACD-1.0.review-outcomes.md` | 653 | 700 | `advisory` | **OSI 側が何をしたか・何を述べたか**（理事会の議決とその理由 / 委員長の手続き運用 / 承認後の扱い / 決まらない場合の留め置き。§1.88 / §1.108 / §1.116 / §1.118）。**2026-09-27 に `review-precedents.md` が 1,002 行で Check 365 の上限を越えたので切り出した。** **割る線は行数ではなく主題** —— 残した側は「提出そのものの読み」、本書は「OSI 側の言動」。**`board-decisions.md` との違い**は資料の種類で、あちらは議事録、ここはメーリングリスト上の言動 |
| `LICENSES/THREAD-CANDIDATES.txt` | 499 | 950 | `advisory` | census（`census_decision_statements.py threads --pin`）が書く未読の母数の一覧。**2026-11-11 に会話単位（件名 + 90 日の空白）に改めて 778 → 800 行になり、800 行の危険域に入ったので登録した**。行は道具が足すだけで減らない（一度候補になった会話は外さない）。Check 365 の 1,000 行の手前で、年代ごとの file に分けるか見出しを `docs/files/` の mirror へ移す |
| `LICENSES/READ-THREADS.txt` | 566 | 980 | `advisory` | 読了した会話の一覧（`record_read.py` が 1 行ずつ足す）。**2026-11-15 に 5 人で未読を 0 にする作業で 852 行になり、800 行の危険域に入ったので登録した**（portfolio-2f）。行は読了ごとに増えるだけで減らない。候補 824 本を全部読み、候補の外の会話も足すと 1,000 行（Check 365）に届きうるので、届く前に年ごとの file に分けるか、Check 365 の対象から外す扱いを機械層（portfolio-9b）が決める |
| `LICENSES/READ-THREADS-2010.txt` | 379 | 980 | `advisory` | 読了した会話の一覧のうち 2010 年以後に始まった会話（`record_read.py` が始まりの年で file を選ぶ）。**2026-11-16 に READ-THREADS.txt が 941 行（上限 1,000 まで 59 行）になり、年で 2 つに分けた**（portfolio-50 の報告・portfolio-9b） |
| `LICENSES/THREAD-CANDIDATES-2010.txt` | 351 | 980 | `advisory` | census の候補の会話のうち 2010 年以後に始まった会話（`--pin` が始まりの年で file を選ぶ）。**2026-11-16 に THREAD-CANDIDATES.txt が 846 行で、決める側を 1 人足すと数十行増えるため、READ-THREADS と同じ型で年で 2 つに分けた**（portfolio-50 の勧め・portfolio-9b） |
| `LICENSES/READ-THREADS-LOG.md` | 227 | 950 | `advisory` | 読了の記録（`record_read.py` が 1 件ずつ先頭に足す・1 件 2 行）。**2026-11-16 に Taylor 氏の候補の外の 31 本を読む作業で 818 行になり、800 行の危険域に入ったので登録した**（portfolio-9b）。950 を越えたら、古い日付の節を `READ-THREADS-LOG-<日付>.md` へ移す（本文は無改変で、`AS-OF.md` の 65 件を移したときと同じ形）。 |
| `LICENSES/READ-THREADS-LOG-2026-11-15.md` | 763 | 950 | `advisory` | 読了の記録のうち 2026-11-15 以前の 2 節（書き足さない）。**2026-11-16 に READ-THREADS-LOG.md が 870 行になり、古い節を移した**（本文は無改変・portfolio-9b） |
| `LICENSES/ACD-1.0.review-doctrine.md` | 781 | 808 | `advisory` | リスト上で論じられた法理を **ACD-1.0 の特定の条へ当てた**もの（§1.84 / §1.100 / §1.101 / §1.109）。**2026-09-25 に `review-precedents.md` が 955 行で advisory (900) を越えたので切り出した。** **割る線は行数ではなく主題** —— 残した側は「他の提出に何が起きたか」（撤回・却下・承認・改名・議決）、本書は「その法理を我々の条に当てるとどうなるか」で、読み手の用途が違う。**節番号は変えていない**ので `§1.84` 等の参照は番号として解決し、file 名を添えた参照は向け直した **2026-11-29: 閉じた採掘の記録**（新しい節は `ACD-1.0.review-readings-8.md` の末尾へ・ここは置き換えの訂正だけ —— 7e と cb の取り決め）—— advisory をいまの行数に合わせ、伸びたら鳴るようにした（#4438 と同じ・教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印）。 |
| `LICENSES/ACD-1.1-SELF-AUDIT.md` | 343 | 900 | `advisory` | 草案（1.1〜1.4）が自分で持ち込んだ欠陥の記録（1.0 の本文に無い文の欠陥。1.0 に在る文は errata）。読みのたびに節を足す append 型で、**2026-11-08 に §3y を足して 800 行を越え、Check 454 の危険域に入ったので登録した**。**2026-11-27 に 936 行で advisory を鳴らしたので、2026-09 の 10 節（§3e〜§3m・§3k-2）を `ACD-1.1-SELF-AUDIT-2.md` へ無改変で移した**（参照は元の file の移転先の見出しで 1 ホップに解決する）。新しい節はこの file へ足す |
| `LICENSES/ACD-1.1-SELF-AUDIT-2.md` | 611 | 700 | `advisory` | `ACD-1.1-SELF-AUDIT.md` から 2026-11-27 に切り出した 2026-09 の 10 節（§3e〜§3m・§3k-2・本文は無改変）。新しい節は足さない（足すのは元の file）ので伸びない。伸びたら誤って足した印 |
| `LICENSES/ACD-1.0.review-responses-clauses.md` | 644 | 900 | `advisory` | **条項別の想定問答**（§1〜§16 を条ごとに、審査者が突いてくる順で並べる）。**2026-09-14 に Check 454 が「800 行を越えたのに予算が無い＝早期警告が存在しない」と検出して初めて登録した** —— それまで**この file だけ無登録**で、advisory も BLOCKING も効いていなかった。**審査の往復が続くかぎり育つ側の file**（1 つの指摘が 1 つの問答になる）。**次に advisory が鳴ったら、条の範囲で割る**（§1〜§9 / §10〜§16）—— テーマではなく**条番号**で割るのは、読み手が「どの条の話か」で探すからである |
| `LICENSES/ACD-1.0.review-responses-clauses-2.md` | 293 | 900 | `advisory` | **条項別の想定問答の 2 冊目**（2026-12-02 に 1 冊目が 900 を越えたので §12 MORAL RIGHTS 以降を無改変で移した）。 |
| `LICENSES/ACD-1.0.review-responses-boilerplate.md` | 468 | 700 | `advisory` | **想定問答の第 2 層**（Q22〜Q33・定型条項と解釈条項への攻撃）。2026-09-20 に条項別の分冊が advisory を超えたので、既にあった第 1 層 / 第 2 層の境界で切り出した。**Q 番号は動かしていない** ——他文書は番号で参照するので、振り直せば参照だけが静かに壊れる |
| `LICENSES/ACD-1.0.review-corpus.md` | 864 | 900 | `advisory` | **2026-09-28: 931 行で advisory を鳴らしたので、既存の規則の外側にあった §1.73（1 通の読み）と §1.89（誰が書いているか）を `review-venue.md` へ移した（件数の census §1.87 / §1.90 は前回の分割記録どおり残した）。** **`license-review` / `license-discuss` のアーカイブ全体を取得して測ったこと**（承認の基準 8 条・委員会が述べた規則・決議の分布・提出から決定までの所要・手続きの実態）。**2026-09-13 に `review-precedents.md` が Check 365 の 1,000 行に当たったので切り出した** —— **圧縮ではなくテーマ分割**で、**節番号は動かしていない**（既存参照を保つため）。**新しい節の行き先の規則**: 個別スレッドの読み → `review-precedents.md` / アーカイブ全体の測定 → 本 file |
| `LICENSES/ACD-1.0.review-rules.md` | 544 | 700 | `advisory` | **OSI が公表しているページを原典で読んだ記録**（§1.70 承認基準 8 条 / §1.76 要件リスト / §1.81 CoC 棚卸し / §1.82 本文変更の手続き / §1.86 CoC 逐条）。2026-09-15 に corpus が 1,000 行の BLOCKING に当たったので、**圧縮せず資料の種類で切り出した** —— 公表ページは規則を、リストは議論を、理事会は決定を残す |
| `LICENSES/BLIND-SPOTS.md` | 787 | 900 | `advisory` | **自分の欠陥を探すのに使った次元と、まだ使っていない次元の記録**。**盲点は「まだ探していない場所」ではなく「まだ使っていない測り方」に在る**という観察が中心で、増分ごとに 1 節ずつ伸びる。**2026-09-20 に 800 行を超えて Check 454 が「早期警告が存在しない」と止めた** ——予算が無い file は advisory にかからず、**OK からいきなり 1,000 行の BLOCKING へ飛ぶ**。次に advisory へ当たったら、使い終わった次元の記録を主題で切り出す |
| `LICENSES/BLIND-SPOTS-LOG.md` | 678 | 900 | `advisory` | **`BLIND-SPOTS.md` の適用の日次ログ**（いつ、どの次元を使い、何が出たか）。**2026-09-23 に分割** ——本体が Check 365 の1,000 行に当たったとき、**圧縮ではなく伸び続ける側を切り出した**（日次ログは増分ごとに必ず伸びるが、方法論は伸びない）。**越えたらまた同じ基準で割る** |
| `docs/architecture/check-repository-consistency-map.md` | 736 | 900 | `advisory` | 全 Check の守る invariant と所在を 1 行ずつ並べる map（Check 105 が実装との bijection を、Check 478 が所在列を強制）。**Check を 1 本足すたびに 1 行伸びる append 型**で、2026-11-02 に Check 484 の行を足して 801 行になり Check 454 が「危険域なのに予算が無い」と検出して登録した。advisory 900 に当たったら番号帯（例: 1〜299 / 300〜）で切り出す（行の順序は番号順なので境界が自然に取れる） |
| `docs/architecture/file-size-budget.md` | 892 | 900 | `advisory` | この予算表そのもの。§2 の表と §4 の BUDGET-DATA に、800 行を越えた file を 1 行ずつ足すので、2026-12-02 の機械層の結合の束（別の AI の道具の PR 207 本・新しい module と selftests の分冊を登録）で 805 行になり Check 454 に当たった。§2 の説明の列は長い歴史を持つので、次に伸びたら説明の列の古い経緯を `docs/session-records/` へ移す（表の行は削らない）。 |
| `LICENSES/ACD-1.0.board-decisions.md` | 753 | 753 | `advisory` | **OSI 理事会の決定**（議事録という一次資料からの分析）。**2026-09-13 に `review-corpus.md` が 908 行で advisory (900) を越えたので切り出した** —— 圧縮せず、いま触っている塊を出す方針。**分ける基準は「資料の種類」** ——リストのアーカイブ全体の測定は `review-corpus.md`、個別スレッドの読みは `review-precedents.md`、**理事会という別の発話主体の決定**はここ。**同じ出来事について、リストは議論を、理事会は決定を残す。** 公開議事録は毎月増えるので育つ側の file である **2026-11-29: 閉じた採掘の記録**（新しい節は `ACD-1.0.review-readings-8.md` の末尾へ・ここは置き換えの訂正だけ —— 7e と cb の取り決め）—— advisory をいまの行数に合わせ、伸びたら鳴るようにした（#4438 と同じ・教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印）。 **2026-12-03: 751 → 753** —— 別の AI の PR 7126・7128 が、§5 の表（公開議事録で読める決定）から漏れていた 2 件（2026-04-17 の FARCL-1.0 への委員会の勧告・2025-10-17 の固有名の置き換えの委任の採決）を議事録の写しの行で足した。新しい読みではなく表の漏れの訂正なので、閉じた記録のまま advisory を新しい行数に合わせた（採掘が議事録で照らした）。 |
| `LICENSES/ACD-OSI-BOTTLENECKS.md` | 351 | 700 | `advisory` | **承認を阻害する要因の唯一の canonical 一覧**（B1〜B14 + 2026-09-11 の掘削結果）。**2026-09-11 に 800 行を越え Check 454 が「早期警告が存在しない」と検出したので登録した** —— **黙らせるためではなく、BLOCKING (1,000) の手前で鳴らすため**に advisory を 900 に置く。越えたら**圧縮ではなくテーマ分割**で対処する（分析の切り出し先は `ACD-1.0.review-precedents.md`） **2026-09-13 に advisory を 900 → 950 へ上げた。理由を測ってから上げている** —— 当日の追加は B4 / B5 / B11 への「解消したときに失うもの」欄 **計 54 行**で、**それを除くと 860 行＝予算内**。つまり**超過は冗長さではなく分析の分**である。**圧縮も検討して退けた**: 冒頭 30 行の掘削サマリは「register の各項目はこれを前提に読む」という読み順を与えており、20 行を買うために削るのは**圧縮で黙らせる**ことにあたる。**分割も退けた** —— 本文が「**この文書が唯一の canonical なボトルネック一覧である**」と宣言しており、**割ると単一ソース性そのものを壊す**。**次に鳴ったときの分割線は決めてある**: **索引 + status（短い面）** と **bottleneck ごとの深い分析（長い面）** で割る |
| `LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md` | 594 | 800 | `advisory` | **register のうち「外の答えに依存する 7 項目」の深い分析**（B1+B2 / B4 / B5 / B7 / B10 / B11 / B14）。**2026-09-14 に register が 957 行で advisory (950) を鳴らしたので分割した。** **⚠ 分割線は前日に測らずに書いた線とは違う** —— 「索引+status / 深い分析」で割ると **85 / 871** で受け皿が即座に再び鳴る。**測ってから「行為主体で割る」へ変えた（370 / 586）。** **索引・分類・集計は分離しない** ——本文が「唯一の canonical なボトルネック一覧」と宣言しており、一覧＝索引の表だから |
| `LICENSES/PEER-REVIEW-WATCH.md` | 911 | 950 | `advisory` | 同時代 instrument（OpenMDW / ModelGo）の経過観察と、**アーカイブ取得の手順・取得済みの窓・そこで得たもの**。2026-09-15 に両アーカイブの全期間取得を実測したので、**窓は取得の制約ではなく「何を測ったか」の記録**になった |
| `LICENSES/rounds/README.md` | 107 | 900 | `advisory` | **`rounds/` の受領文の在庫表**（1 通 1 行・`add_round.py` が日付の位置へ行を差し込む）。**2026-11-23 に 803 行で Check 454（>800 行は登録必須）に当たったので登録した**（portfolio-d7・採掘で受領文を 1 日に 20 通足した）。受領文が増えるたびに 1 行ずつ育つ側の file で、1,000 行（Check 365）の手前で年の帯ごとの分冊へ移す（機械層の fc に分け方を依頼した） |
| `LICENSES/rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt` | 886 | 900 | `advisory` | **GPLv3 と LGPLv3 を OSI へ出した通の写し**（Chris DiBona 氏 2007-06-29・license-discuss・GPLv3 の最終の本文を転送で含む）。受領文は 1 通を無改変で置く決まりなので切らない。**2026-12-04 に 886 行で Check 454（>800 行は登録必須）に当たったので登録した**（採掘・1.6 の試作 T215 の前例）。写しは足しも削りもしない file なので行数は動かず、advisory はいまの値の 2% 弱の余りに置いた |
| `LICENSES/rounds/2026-12-license-review-mitncr-1-0-submission-observed.txt` | 833 | 850 | `advisory` | **MITNCR 1.0 の提出の通の写し**（提出者 2026-12-20・license-review・提案の全文を含む）。受領文は 1 通を無改変で置く決まりなので切らない。**2026-12-22 に 833 行で Check 454（>800 行は登録必須）に当たるので、置く PR で登録した**（採掘・§1.565・DiBona の写しの前例）。写しは行数が動かないので、advisory はいまの値の 2% の余りに置いた |
| `LICENSES/rounds/2026-01-license-review-project-tick-v2-chestek-30-days-hard-no-observed.txt` | 987 | 995 | `advisory` | **段 6b の唯一の出典の通の写し**（Pamela Chestek 氏 2026-01-23・license-review・Project Tick v2 の提出の全文を引用で含む）。受領文は 1 通を無改変で置く決まりなので切らない。**2026-12-22 に 987 行で Check 454（>800 行は登録必須）に当たったので登録した**（採掘・DiBona の写しの前例に倣う）。写しは行数が動かないが、advisory の上限は 995 に置いた（987 の 2% の余りは Check 365 の 1,000 を越え、Check 443 は advisory を 1,000 未満に求めるので） |
| `LICENSES/rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt` | 964 | 985 | `advisory` | **AGPLv3 with NonCommercial Exception の議論の写し**（license-discuss 2026-08-03〜06・14 通・提案の全文を含む）。受領文は無改変で置く決まりなので切らない。**2026-12-22 に 964 行で Check 454（>800 行は登録必須）に当たるので、置く PR で登録した**（採掘・§1.566・DiBona の写しの前例）。写しは行数が動かないので、advisory はいまの値の 2% の余りに置いた |
| `LICENSES/AUDIT-LEDGER.md` | 652 | 900 | `advisory` | 手で回す道具（引用照合・アーカイブ全数調査・文長測定など）を回した結果の台帳。**回すたびに 1 節伸びる追記型**なので、900 で早期警告し、1,000 の手前で古い節を archive へ分ける |
| `LICENSES/AUDIT-LEDGER-ARCHIVE.md` | 298 | 900 | `advisory` | **`AUDIT-LEDGER.md` から退避した日付つきの回**（2026-09-27 / 09-27〜28 / 10-10）。**2026-11-01 に本台帳が 898 行（advisory の 2 行手前）に達したので先回りで分けた**。本文は無改変で移しており、新しい回は本台帳へ足す |
| `LICENSES/ACD-1.4-CLARITY-TRIAL.md` | 884 | 900 | `advisory` | **1.4 草案の明瞭性の試作の記録**（Before / After・反例・比較）。試作の族ごとに節が増えるので、1,000 行の前に鳴らす。伸びたら節の単位で分ける |
| `LICENSES/ACD-1.4-SECOND-CLARITY-TRIAL.md` | 986 | 997 | `advisory` | 1.4 草案の明瞭性の試作の 2 冊目（§10 から・1 冊目と同じ規則）。**2026-11-12 に §14.32（T57〜T59）を足して 800 行を越え、Check 454 の危険域に入ったので登録した**。900 に近づいたら、節の単位で 3 冊目へ分ける **2026-11-29: 1.4 を確定した後の閉じた記録**（11-23 以後の commit は 0 / 訂正の差し替えだけで、新しい試作は `ACD-1.5-CLARITY-TRIAL.md` へ足す）—— advisory をいまの行数に合わせ、伸びたら鳴るようにした（教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印で、それを最も早く鳴らすのは今の値）。 |
| `LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md` | 877 | 950 | `advisory` | 1.6 草案の試作の 2 冊目（§28 から・束 L と議題 94・95 の材料）。**1,000 行の手前で 3 冊目へ分ける**（冊の冒頭の規則）—— 950 で早く鳴らす。 |
| `LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md` | 908 | 950 | `advisory` | 1.6 草案の試作の 3 冊目（§77 から・議題 97〜111 の材料）。**2026-12-10 に議題 111 の材料（§139〜§154・T309〜T324）を足して 800 行を越え、Check 454 の危険域に入ったので登録した**。2 冊目と同じく 950 で早く鳴らし、1,000 行の手前で 4 冊目へ分ける。 |
| `LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md` | 950 | 950 | `advisory` | 1.6 草案の試作の 5 冊目（§185 から・議題 116〜118 の材料）。**2026-12-14 に議題 118 の材料（Claude Duet の構造の書き直し §208〜§216）を足して 800 行を越え、Check 454 の危険域に入ったので登録した**。3 冊目と同じく 950 で早く鳴らし、1,000 行の手前で 6 冊目へ分ける。 |
| `LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md` | 813 | 982 | `advisory` | 1.4 草案の明瞭性の試作の 3 冊目（§15 から・同じ規則）と、法的解釈の不確実性（§18）と一意化（§19）の各帯の記録。**2026-11-18 に §19 の各帯の行で 800 行を越え、Check 454 の危険域に入ったので登録した**。900 に近づいたら、節の単位で 4 冊目へ分ける（§18・§19 は帯ごとの記録なので、まとめて移すのが自然） **2026-11-29: 1.4 を確定した後の閉じた記録**（11-23 以後の commit は 0 / 訂正の差し替えだけで、新しい試作は `ACD-1.5-CLARITY-TRIAL.md` へ足す）—— advisory をいまの行数に合わせ、伸びたら鳴るようにした（教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印で、それを最も早く鳴らすのは今の値）。 |
| `LICENSES/ACD-1.4-CLOSED-CLARITY-TRIAL.md` | 298 | 900 | `advisory` | 1.4 草案の明瞭性の試作の閉じた節（2026-12-02 に SECOND・THIRD から名指しの無い節を無改変で移した）。 |
| `LICENSES/ACD-1.4-UNIQUE-READING.md` | 201 | 900 | `advisory` | 1.4 草案の各条の最も強い別の読み（5 人の帯の小節に足す）。**2026-11-18 に THIRD の §19 から移した**（末尾の衝突と THIRD の行数・portfolio-9b） |
| `LICENSES/ACD-1.4-ADVERSARIAL-TRIAGE.md` | 287 | 400 | `advisory` | **外部の敵対的監査（172 観点）を 1 件ずつ仕分けた表**（2026-11-01）。行数は観点の数で固定され、伸びるのは分類欄の長さだけなので早めに鳴らす |
| `LICENSES/ACD-1.0.reviewer-positions.md` | 877 | 900 | `advisory` | 審査者が**主題**について述べたことの記録（§1.49 / §1.50 / §1.52 / §1.55 / §1.56 / §1.58〜§1.61）。**2026-09-09 に `review-precedents.md` を二分して作った** —— 境界は「1 つの提出の顛末か、複数の提出を横断する主題か」。**節番号は変えていない**ので既存参照は解決する。**分割の disposition**: 次に越えたら**条文の主題（人格権・特許・データベース権）と提出の作法（長さ・弁護士・構造）**で割る —— 前者は条文を読みに来た審査者、後者は提出の形を見に来た審査者が読む |
| `LICENSES/ACD-1.0.jurisdictions.md` | 725 | 900 | `advisory` | 法域ごとの読み（§2 日本〜§8、§9 外から届いた法源と §9a の原典）。**2026-11-08 に法定の撤回権の条文（UrhG 42 条・CPI L121-4 / L121-7・著作権法 84 条 3 項）を足して 800 行を越え、Check 454 で登録した。** 次に分けるなら §9a（外から届いた法源の原典の記録）が独立した塊である |
| `LICENSES/ACD-1.0.jurisdictions-sources.md` | 356 | 400 | `advisory` | `jurisdictions.md` の §9（外から届いた法源）と §9a（その原典の読み）。**2026-11-16 に元の文書から分けた** —— 法域ごとの読みに一次の法源を足し続けると元の文書が 1,000 行（Check 365）に届くため。 |
| `LICENSES/ACD-1.0.jurisdictions-sources-2.md` | 97 | 400 | `advisory` | 1 冊目の §9d 以降（2026-12-04 からの法域ごとの条文・判決の照合）。**2026-12-05 に 1 冊目が行の予算 400 を越えたので分けた**（予算を上げずに）。新しい照合の節はここの末尾へ。 |
| `LICENSES/ACD-1.0.gap-measurements.md` | 864 | 900 | `advisory` | 差の測定と、差を左右する審査の記録（§1.133〜§1.160）。**2026-11-08 に §1.160 を足して 800 行を越え、Check 454 で登録した。** 次に分けるなら、審査の記録を読んだ節（§1.143 以降）が独立した塊である |
| `LICENSES/ACD-1.0.review-readings.md` | 1021 | 989 | `advisory` | 未読のスレッドと審査の帰結を読んだ記録（§1.164 以降）。**2026-11-09 に、reviewer-positions と gap-measurements が予算に近づいたので新しい節の置き場として作った（既存の節は動かしていない）。** **2026-11-29: 閉じた採掘の記録**（新しい節は `ACD-1.0.review-readings-8.md` の末尾へ・ここは置き換えの訂正だけ —— 7e と cb の取り決め）—— advisory をいまの行数に合わせ、伸びたら鳴るようにした（#4438 と同じ・教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印）。**2026-12-04: 989 → 992** —— 別の AI の PR 7419・7423 が、読みの段落を「議論の記録」と「帰結」の 2 段に分けた（置き換えの訂正の内で、新しい節ではない・採掘の束 bc76/bundle-readings-7416-7425-1204 で照らした）。 |
| `LICENSES/ACD-1.0.review-readings-2.md` | 928 | 950 | `advisory` | portfolio-2f の読みの記録（§1.218〜・未読の会話、ドシエが引いていない決める側の通、法的解釈の不確実性を減らすためのリストの法律家の発言）。**2026-11-18 に §1.264 で 800 行を超えたので登録した**（portfolio-2f）。§1.2xx の番号の帯が尽きるか 950 行に近づいたら、新しい file（`review-readings-7.md` 以降）に節を置く |
| `LICENSES/ACD-1.0.review-readings-7.md` | 852 | 900 | `advisory` | 採掘の記録の続き（§1.473〜§1.510・新しい節は readings-8 へ・ここは置き換えの訂正だけ）。**2026-12-03 に readings-6 の末尾の §1.473〜§1.475 を無改変でこの冊の冒頭へ移し（readings-6 の byte の advisory を、引用を原資料の行へ結ぶ別の AI の直しが越えたため）、852 行で 800 行を越えたので登録した**（Check 454）。advisory 900。越えたら上げず、末尾の節を readings-8 の前の新しい冊へ分ける。 |
| `LICENSES/QUESTIONS-FOR-COUNSEL.md` | 882 | 900 | `advisory` | 法律家と実務家への問い（問い 1〜9）と、各問いを一次資料で狭めた段。**2026-11-20 に問い 8 へ Jaffé v. Samsung の判決の文を足して 800 行を越え、Check 454 で登録した**（portfolio-2f）。次に分けるなら、問いごとの「What the law already settles」の段を問いの番号ごとの別の file へ |
| `LICENSES/FAQ.md` | 528 | 900 | `advisory` | 使う人・採用する人・審査者の問いへの答え（A1〜）。**2026-11-30 に別の AI（ChatGPT）の 1.4 の当てはめの段 16 本を足して 800 行を越え、Check 454 で登録した**（portfolio-7f）。次に分けるなら、問いの番号の範囲で（errata・against と同じ「続きは 2 冊目へ」の形）。 |
| `LICENSES/ACD-1.0.review-labels.md` | 207 | 500 | `advisory` | **リストが我々の類型に付ける呼び名の記録（§1.98 クレヨン / §1.99 vanity）。**2026-09-19 に `reviewer-positions.md` が 1,000 行に当たったので切り出した —— 境界は「**特定の人・特定の提出についての記録か、呼び名についての記録か**」。**節番号は変えていない**ので既存参照は解決する。**分割の disposition**: 次に越えたら**呼び名ごと**に割る（呼び名は互いに独立で、読む動機も別々である）|
| `LICENSES/ACD-1.0.objection-map.md` | 149 | 300 | `advisory` | 既知の反論が ACD-1.0 に当たるかを 1 表にした文書（§1.62 のみ）。**2026-09-09 に `review-precedents.md` が advisory を越えたので切り出した** —— ただし理由は規模だけではない。**他の節の合成であって precedent の記録ではなく、審査者が最初に読むべきもの**なので、900 行の末尾に置いておくのは #6（長さ）への数少ない実務的対処を捨てることになる。**節番号 §1.62 は変えていない**ので既存の参照は解決する。**分割の disposition**: 表が 2 つ以上になったら「当たる」「当たらない」で割らない —— **並べて読めることがこの文書の唯一の機能**である |
| `LICENSES/ACD-1.0.submission.md` | 373 | 700 | `advisory` | OSI / SPDX へ送る提出パケット本体（§A 要求情報 / §B.0 送る本文 / §C SPDX / §D 送信前チェック / §E 追補）。**2026-09-06 に 800 行を越え Check 454 が発火して登録された。** **2026-09-09 に 976 行で advisory を越え、§B.1 の参考資料（§1〜§5・約 580 行）を `ACD-1.0.submission-reference.md` へ切り出した。** **⚠ これは本欄が事前に宣言していた分割計画とは違う。** 旧計画は「900 に達したら付録（§C / §D / §E）を出す。送る本文（§A / §B）は 1 つに保つ」だった。**旧計画の前提が不正確だった** —— §B を 1 つの塊として扱っていたが、**§B.0 は送る人が読む本文、§B.1 は審査者が読む参考資料**で、読み手が違う。付録 112 行を出せば 864 行になり数字の上では収まるが、**貼ってはいけない 580 行が送る本文と同居したまま**になる（§B.0 は「§1〜§5 を貼るな」と 3 度書いていた＝同居している限り必要な警告）。**事前計画から外れたので、黙って外れずにここへ書く。** 新 advisory は 700（BLOCKING 1000 の 300 行手前）—— 切り出し後 390 行なので、次に越えたときは付録を出す旧計画がそのまま使える |
| `LICENSES/ACD-1.0.submission-reference.md` | 851 | 900 | `advisory` | 提出文の背後にある参考資料（§1 なぜ新しいライセンスが要るか / §2 既存との差 / §3〜§3d は案内見出しのみ（本体は `ACD-1.0.submission-osd.md`）/ §4 意図的な不在 / §4a トラック / §4b 提出者専用でないこと / §4c 機械的検証 / §5 開示）。**2026-09-09 に `submission.md` から切り出した。** **節番号は変えていない**ので既存の `submission.md §4c` 等の参照は本書の同じ節へ解決する（`comparison.md` → `review-precedents.md` と同じ手）。**分割の disposition**: 宣言どおり **§3 系（OSD 逐条・§3b・§3c・§3d）を 2026-09-25 に `ACD-1.0.submission-osd.md` へ切り出した** —— **advisory を越える前に**（899 行・残り 1 行の時点で）。切り出し元に案内見出しを残したので、他文書の `submission-reference.md §3b` 等 21 参照は張り替えていない。次に越えたら **§4 系（§4〜§4c）** が同じ理由（「提出者専用でないか・機械検証」という単一の問いで読まれる）で候補 |
| `LICENSES/ACD-1.1-CHANGELIST.md` | 859 | 900 | `advisory` | **次版（1.1 草案）の変更記録** —— errata 由来の修正・縮小候補の実測・外部レビュー由来の角度・**この草案が自分で持ち込んだ欠陥（§3e）**。**2026-09-17 に 800 行を越え Check 454 が「早期警告が存在しない」と検出したので登録した。** **草案が動くかぎり育つ側の file** —— 1 つの改訂が 1 つの記録になる。**2026-09-28 注: 1.1 は 2026-09-17 に確定し、この file は閉じた（育つ側は `ACD-1.2-CHANGELIST.md` へ移った）。以後の増分は状態注記だけのはずである。****分割の disposition**: 次に advisory が鳴ったら **「本文をどう変えたか」（§0〜§2）と「外から来た材料を当てた結果」（§3 系）**で割る —— 前者は次の起草者が、後者は審査者が読む。**圧縮では対処しない** ——この file の行は大半が「なぜそう変えたか」で、削ると次の起草者が同じ検討をやり直す |
| `LICENSES/ACD-1.4-CHANGELIST.md` | 713 | 900 | `advisory` | 1.3 → 1.4 の変更の記録。2026-11-23 に提出対象を 1.4 へ切り替える PR（議題 3）で、1.0 → 1.4 の条項の対応表（portfolio-d7・全 82 条を照らし直した）を末尾に足して 800 行を越えた（Check 454）。確定した版の記録なので増えるのは対応表と確定後の注だけで、分冊は 1,000 行の手前で考える **2026-11-29: byte の advisory（BYTE-BUDGET-DATA）を 200000 → 247000 にした** —— 1.4 の確定の後の閉じた記録（11-23 以後は 124 行を消した 1 commit だけ）で、いまの値に合わせて伸びたら鳴るようにした。同じ日に `ACD-1.4.clause-reference.md` の byte の advisory も 160000 → 190000 にした —— こちらは提出対象の外向きの文書で、言い換えの訂正（11-23 以後 7 commit・+30 / −30 行）が差し替えで続くので閉じてはいない。190000 を越えたら、注釈を 1.5 の逐条へ移すか分ける（ceiling 200000 の手前で鳴らす）。 |
| `LICENSES/ACD-1.6-CHANGELIST.md` | 544 | 900 | `advisory` | 1.4 → 1.6 草案の変更の記録と合議の記録。**確定の日に、確定時点の草案ヘッダと変更の一覧が付録として逐語で入り、行数が跳ねる**（2026-12-05 の予行: 列の全部を重ねた tree で確定すると 211 → 849 行、予算に未登録のまま 800 行を越えて Check 454 が一覧の外の RED になった）。確定の前に予算に載せ、900 行の advisory で早く鳴らす。付録の大半は `CHANGES-ACD-1.6.txt`（いま 486 行）で、試作を採るたびに伸びる —— 予行で 1,000 行（Check 365）へ近づいたら、合議の記録を 1.5 と同じく `-2` の冊へ移すかを合議にかける。 |
| `LICENSES/CHANGES-ACD-1.6.txt` | 454 | 900 | `advisory` | 1.6 草案の英語の変更の一覧（1.4 からの差・議題 71）。**Check 365 は .txt にも当たる**（除外は拡張子が画像・音などと名の一覧だけ）—— 作業中の一覧は FREEZE-DATA の pin の外なので、1,000 行で止まる。束ごとに 30〜80 行伸びるので、900 の advisory で早く鳴らす（B3 の長さの目安としても）。鳴ったときの縮め方（1.6 で動かない 1.5-N の項を CHANGES-ACD-1.5.txt への名指しに縮める）は議題 71 の「1.4 からの単一の一覧」に触れるので、本文が合議にかける（議題 91 の条件 8）。 **2026-12-17 に 1.6-1〜1.6-50 を `CHANGES-ACD-1.6-ITEMS-1.6.txt` へ byte のまま分けた**（議題 127 の (b)・議題 123 の採用で 904 行）。次に 900 を越えたら、同じ型でもう一度分ける（案内の行を足すだけで、道具の直しは要らない）。 |
| `LICENSES/CHANGES-ACD-1.6-FROM-1.5.txt` | 708 | 950 | `advisory` | 1.6 草案の 1.5 からの変更の箇条（語数つき）。**2026-12-05 に CHANGES-ACD-1.6.txt の第 1 部を分けた**（議題 93・その冊が 1,000 行に届く前に）。**2026-12-13 に予算を 400 から 700 へ**（議題 113 の採用で 600 行に届いた —— 箇条は採用ごとに 1 項ずつ足す append の冊で、草案の語数の上限 5,644（議題 114）が箇条の数の上限にもなるので、700 で締めの議題を起こす）。逆側: 予算を上げると肥大の合図が遅れる —— 700 を越えるなら版の確定（1.6 の凍結）で冊を閉じる。 **2026-12-17 に 700 から 950 へ**（議題 127 の (a)・議題 123 の採用で 708 行）。**1.6 の凍結で冊を閉じる。950 を越えたら、その PR の前に CHANGES-ACD-1.6.txt と同じ型で byte のまま分ける**（議題 127 の条件 (i)・道具の直しは要らない・予行は issue 9041）。BLOCKING の 1,000 とは 50 行あける（統合の条件 (c1)）。 |
| `LICENSES/CHANGES-ACD-1.6-ITEMS-1.5.txt` | 376 | 400 | `advisory` | 1.6 草案の 1.4 からの差のうち 1.5 で入った項（1.5-1〜1.5-36）。**2026-12-09 に CHANGES-ACD-1.6.txt から byte のまま分けた**（議題 107・その冊が 1,000 行に届く前に）。この後は増えない。 |
| `LICENSES/CHANGES-ACD-1.6-ITEMS-1.6.txt` | 462 | 500 | `advisory` | 1.6 草案の 1.4 からの差のうち 1.6 で入った項の前半（1.6-1〜1.6-50）。**2026-12-17 に CHANGES-ACD-1.6.txt から byte のまま分けた**（議題 127・その冊が議題 123 の採用で 904 行になり advisory 900 を越えた）。この後は増えない（新しい項は元の冊へ）。確定の日に `merged_lists` が草案ヘッダへ戻すので、凍結した版の一覧は 1 本。 |
| `LICENSES/ACD-1.4-DRAFT.txt` | 12 | 900 | `advisory` | **次版の草案**（ヘッダの変更一覧 + 本文）。**節数・条数・語数は草案冒頭が自分で申告し、Check 468c が実測と照合する** ——ここへ書き写さない。ヘッダは変更 1 件ごとに理由まで書くので伸びる。**本文の語数は register B3 の費用として別に数える**（Check 468c が申告と実測の一致を強制）。900 に近づいたら、ヘッダの理由づけを草案と同じ版の CHANGELIST へ寄せて短くする（**2026-11-02 に実施**: 冒頭の変更一覧 29 項目を「何を変えたか」と語数の申告だけにし 173 → 93 行・草案 856 → 777 行。旧文は寄せ先を `ACD-1.2-CHANGELIST.md` と名指したまま 2 版古かった） |
| `LICENSES/ACD-1.2.txt` | 664 | 900 | `advisory` | **1.2 の確定テキスト**（2026-10-17 凍結・Check 453 が sha256 で pin）。本文は 1 byte も変えないので、行数も動かない |
| `LICENSES/ACD-1.2-DRAFT.txt` | 11 | 900 | `advisory` | **案内のみ**（1.2 を確定した後の旧い草案の file 名。凍結済みの `ACD-1.1.txt` が名指すので残した） |
| `LICENSES/ACD-1.3.txt` | 666 | 900 | `advisory` | **1.3 の確定テキスト**（2026-10-25 凍結・このリポジトリに適用中・Check 453 が sha256 で pin）。本文は 1 byte も変えないので、行数も動かない |
| `LICENSES/ACD-1.3-DRAFT.txt` | 11 | 900 | `advisory` | **案内のみ**（1.3 を確定した後の旧い草案の file 名。凍結済みの `ACD-1.2.txt` が名指すので残した） |
| `.github/scripts/checks_license_dossier.py` | 729 | 800 | `advisory` | ACD-1.0 ドシエ (LICENSES/) の自己整合 Check 群（投稿先 458 / 到達性 459 / **入口の言語 459b** / 自己申告件数 460 / 日付の鮮度 461b）。**2026-09-05 に `checks_governance_sync.py` が 966 行で advisory を鳴らしたので切り出した** —— 圧縮で黙らせず、いま触っている塊を出す。ドシエ側の Check は OSI 審査の往復が続くかぎり育つので、800 の登録義務ラインより手前で早期警告する。**2026-09-06 に 700 へラチェット** —— 超過分は Check 463（送る文面が OSI の要求項目を含む・項目数は Check 463 の OK 行）の追加そのもので、コメントを削っても収まらない ＝**冗長さではなく機構の分**。上げた以上は次に鳴ったとき「また上げる」でなく分割を検討する |
| `.github/scripts/checks_ci_verify.py` | 930 | 975 | `advisory` | CI と確定の日に手で回す道具が今の tree で動くことを確かめる Check 群（345・346・489 ほか）。489 の表は道具の自己検査の flag と期待の出力の行で、別の AI の道具の PR がほぼ全部この表に 1 行ずつ足す。2026-12-02 の結合（機械層・別の AI の道具の PR 約 250 本）で 958 行になり Check 454（800 行を越えたのに予算が無い）に当たったので登録した。次は 489 の表を `_lib_ci_probe_table.py` のような data module へ移して本体を薄くする（1,000 行の BLOCKING の手前で鳴らす）。 **2026-12-02 に 975 → 990（一時）**: 機械層の束 3 を 2 本に分けて出すので、1 本目（2b）の時点で 984 行になる。2 本目で Check 489 の表を `_lib_ci_probe_table.py` へ分け、975 へ戻す。 |
| `.github/scripts/checks_license_submission.py` | 800 | 900 | `advisory` | **審査者が受け取る面だけを検査する Check 群**（463 送る文面 / 468 次版草案 / 472 条項引用 / 473 来歴の開示）。**2026-09-22 に `checks_license_dossier.py` が 914 行で advisory (800) を越えたので切り出した** ——**圧縮ではなくテーマ分割**。**分ける基準は「対象が誰の手に渡るか」**で、残した側の損害は「記録が古い」、こちら側は「**審査者が誤った物を読む**」。越えたらまた同じ基準で割る |
| `.github/scripts/checks_license_draft.py` | 900 | 900 | `advisory` | **次版の草案（いまは `ACD-1.4-DRAFT.txt`）を検査する Check 468 だけを持つ split module**。2026-09-24 に `checks_license_submission.py` が 801 行で advisory (800) を越えたので、**予算を上げずに**「審査者がいま受け取る面」と「まだ誰にも渡していない草案」で割った。**2026-11-11 に 400 → 900 にして BUDGET-DATA へ登録した**: §2 の予算 400 は BUDGET-DATA に無く（Check 52 の advisory の対象外）、実測は 468n〜468x の面が足されて 817 行になっていた（Check 454 が危険域の未登録として止めた）。Check 468 は 1 つの `# ── 468.` 区間なので面を module 間で分けられない。分けるなら面を helper 関数へ移す **2026-11-15: 927 行で advisory (900) を越えた（9b の 468n 箇条ごと）。予算は上げず、468n（箇条ごと）・468s・新しい定義語の面の本体を `_lib_draft_counts.py` へ移して戻した**（区間とラベルと append は残すので 468 の照合の形は変わらない）。 |
| `.github/scripts/verify_dossier_quotations.py` | 968 | 975 | `advisory` | ドシエの逐語引用を公開アーカイブの写しと照らす手で回す道具（collect_quotes・入口の manifest・帰属の照合）。**2026-11-29 に行またぎの照合（#4301）と帰属の照合の段落化・表の「誰が」のセル（d7）で 807 行になり、800 行の危険域に入ったので登録した**。900 に近づいたら、帰属の照合（attribution）を別の module へ出す |
| `.github/scripts/prepare_version_freeze.py` | 900 | 900 | `advisory` | 版を確定する道具（草案 → 凍結した本文・記述子・次の草案・外向きの機械の面）。2026-11-24 に 1.5 の記述子の条の表（CLAUSES_1_5）を足して 800 行を越え、Check 454 が「予算が無い」と検出したので登録した。次に伸びたら `descriptor()` と条の表を別の module に分ける |
| `.github/scripts/find_stale_absence.py` | 773 | 900 | `advisory` | 「写しは無い」と書いた句のうち写しが rounds/ に在るものを並べる道具（Check 511 の本体・2026-12-19〜20）。鍵の形・段の主題・節の範囲・項の照らしを足して 2026-12-20 に 800 行を越え、Check 454 が「予算が無い」と検出したので登録した。国の照らし（2026-12-20・#9302）で 900 行の予算に達したので、同じ日に候補の下の出し方（`evidence`・`section`・`subsections`・`article_no`）を `_lib_stale_absence_evidence.py` へ移した（出力は byte で同じ）。次に伸びたら、鍵の読み（`LAW`・国の表・`keys`）を分ける |
| `.github/scripts/pdf_text.py` | 872 | 950 | `advisory` | 判決・法令の PDF から字を取り出す手で回す道具（標準ライブラリだけ）。**2026-12-03 に `--per-font`（font ごとの表で読む・頁の木・資源の継承・ObjStm・Form XObject）と自己検査 8 件を足して 562 → 869 行で 800 行を越え、Check 454 が登録を求めた**。2026-12-20 に LZWDecode と解けない filter の名指しを足して 1,053 行になり、Check 365 が止めた。同じ commit で、stream の境界と filter の解き手（`_lzw_decode`〜`object_streams`）を `_lib_pdf_streams.py` へ分けた。`--per-font` の読みとは別の層で、新しい filter はこちらに足すため。次に伸びたら、`--per-font` の読み方（`pdf_objects` から `text_per_font` まで）を `_lib_pdf_objects.py` へ分ける |
| `.github/scripts/checks_license_quotation.py` | 500 | 500 | `advisory` | **引用符の中身が帰属先に実在すること**だけを持つ split module（Check 470）。外部 source の引用は `verify_dossier_quotations.py`（外部 fetch ゆえ CI 非搭載）が持ち、本 module は**リポジトリ内に凍結された ACD-1.0 本文**だけを見るので offline で決定的。2026-09-14 に dossier module が advisory を越えたので切り出した |
| `.github/scripts/checks_license_references.py` | 607 | 650 | `advisory` | **ドシエが書いた矢印が、指した先に在るか**だけを持つ split module（Check 471・5 形）。台帳が「機械強制済」と宣言していた種類を壊して測ったら 7 形のうち 5 形が無防備だった、というのが出自。2026-09-15 に dossier module が advisory を越えたので切り出した **2026-12-03 に 600 → 650**: 471m（合議の記録の議題の名指し・本体は `_lib_agenda_refs.py`）の呼び出し 14 行。2026-12-21: 471n（議題 140 の表の行き先・本体は `_lib_triage_dests.py`）の呼び出し 16 行で 607（advisory 650 の下）。 |
| `.github/scripts/checks_license_entry.py` | 473 | 600 | `advisory` | **審査者が最初に開く入口の面**（472l〜472p・FAQ の引用・短い経路の語数・入口の引用・送る材料の版・添付の欄）だけを持つ split module。2026-11-26 に references module が advisory を越えたので無改変で移した |
| `.github/scripts/checks_license_self_reporting.py` | 875 | 875 | `advisory` | **2026-11-01 に 800 → 875**: face (t)（FAQ 項番と節）と (u)（172 観点の集計）がそれぞれ実例つきで足された分。Check 460 の face を module 間で分けると Check 469 の face 照合（1 module を読む）が壊れるので分割しない。**875 に達したら face 群を 1 つの helper module へ移し、469 の読み先を合わせて変える**。Check 460（ドシエの自己申告件数）と Check 469（自己申告の**列挙**が実装と一致すること）を持つ split module。**面の数はここに書かない** —— 実測 2026-09-13 に本欄が「12 面」、module の docstring inventory が「(a)〜(k) の 11 面」、実装が **16 面**と、3 つの数が 3 つとも違っていた。**単一ソースは module の docstring inventory で、Check 469 (a) がそれを実装と双方向照合する。****2026-09-09 に `checks_license_dossier.py` が advisory (800) を越えたので切り出した** —— face (l) を足した増分の中で、圧縮せず「いま触っているクラスタ」を出す方針（`checks_mutation_integrity.py` を `checks_maintainability.py` から切り出したのと同じ手）。**分割の disposition**: 面は増える一方なので、次に advisory を越えたら**入口ページ面 (g)(h) と本文の数値面 (a)〜(f)** で割る —— 前者は「読者が最初に見るページ」、後者は「文書群の規模」で、drift の起き方が違う  **2026-09-22: 732 行で advisory (700) を越えた。予算は上げない** ——規律は「全部消しても収まらない＝超過は機能の分」を確認してから上げることで、**実測するとコメントを全部消せば 599 行で収まる**＝条件を満たさない。**だが圧縮もしない**: 各 face の WHY は「その face がなぜ在るか」の唯一の記録で、消せば次のセッションが同じ drift を再発見する。**次に鳴ったときの分割線を先に決めておく** ——**Check 460（数の申告）と Check 469（列挙の申告）で割る**（469 は約 90 行で独立している）。**先に決めるのは、改訂の圧力下で決めると都合よく割るから。** **⚠ 2026-09-22 に予定していた分割を実行し、接触で反証されたので撤回した。** 先に決めてあった分割線は「Check 460（数の申告）/ Check 469（列挙の申告）」だったが、**切り出すと Check 469 が自分の仕事をできなくなる** ——469 は **`checks_license_self_reporting.py` の docstring から Check 460 の face 列挙を取り出して照合する**ので、469 の entry を抜くと**列挙ブロックの終端子が消えて抽出が失敗する**（実測: 抽出直後に RED）。抽出した block が他 module の局所変数 `_L460` を参照して `NameError` で suite ごと落ちもした（**握り潰されず止まったのは Check 400 の設計どおり**）。**この file には切れる継ぎ目が 1 つしか無く、その 1 つが結合している。** **したがって予算を 700 → 800 へ上げる。理由は「コメントが長い」ではなく「分割できないことを実測した」である** ——**上げる前に分割を試して失敗した記録がこの行の根拠**。BLOCKING (1,000) まで 269 行の余裕がある。**次に鳴ったら、分割ではなく Check 460 の face そのものを減らせるかを問うこと**（face は事故のたびに 1 つずつ足されており、統合できる組が在りうる）。 **2026-11-15: 931 行で advisory (875) を越えた（9b の face (x)）。予算は上げず、face (x) の本体を `_lib_draft_counts.py`、face (w) の本体を `_lib_dossier.py` へ移し、`# (x)` / `# (w)` のコメントと `_bad460.append` はこの module に残した**（469 (a) と 479c の解析はそのまま働く）。
| `.github/scripts/checks_behavioral.py` | 591 | 950 | `advisory` | shipped JS の behavioral invariant 群。**Check を 1 本足すたびに伸びる cohort** ゆえ最も肥大しやすい。2026-08-26 に Check 454 の導入で初めて予算登録された（それまで早期警告が構造的に不在） |
| `.github/scripts/checks_shipped_hygiene.py` | 693 | 950 | `advisory` | shipped code の衛生 Check 群。同上の cohort。advisory を超えたら圧縮でなく「いま触っているクラスタ」の切り出しで対処する |
| `.github/scripts/checks_seo_meta.py` | 942 | 950 | `advisory` | SEO/meta 面の Check 群。同上の cohort |
| `.github/scripts/checks_aio_config.py` | 375 | 950 | `advisory` | AIO 設定面の Check 群 (62-69)。同上の cohort。2026-10-26 にライセンス面 (444/445/451/452/453) を `checks_license_surfaces.py` へ分離 |
| `.github/scripts/checks_license_surfaces.py` | 862 | 900 | `advisory` | ライセンスの機械可読面と凍結の Check 群 (444/445/451/452/453)。2026-10-26 に `checks_aio_config.py` (980 行) から分離 |
| `docs/session-records/AI2AI-archive-old.md` | 832 | 900 | `advisory` | Session Record の最古 archive。rotate の受け皿で編集は rotate 時のみだが、**archive も無限には伸ばせない**（2026-08-17 に e2e mutation archive が 1,033 行で BLOCKING に到達した実例がある） |
| `.github/scripts/mutation_samples.py` | 961 | 975 | `advisory` | curated mutation データ (新しい側 tail + E2E)。**2026-07-04 log-rotation 分割: 1,597→870 行**。新規 mutation は本ファイル tail へ追記、~900 行超で最新の archive へ rotate（2026-07-12: Check 373-377 追加で 954→899 行。2026-07-23: 967→889 行へ Check 269-281 を rotate）。**2026-07-28: 2-file rotation 枯渇の恒久解として 3rd file (archive2) を新設し最古の連続ブロック Check 282-361 (80 entries) を rotate → 973→497 行へ縮小**。以後の新規 mutation は再び本 hot log tail へ余裕を持って追記できる。part 1/2 が 1,000 cap 近接したら archive3.py 等へさらに rotate。**2026-08-09: 955→896 行へ Check 366-372 系の最古 12 entries を archive2 へ rotate**（同日 2 回目: Check 375/376/393/402/403/112/130 系の mutation 追加で 985 行へ再到達したため最古 10 entries を追加 rotate。同日 3 回目: a11y/Check 404-407 系の mutation 追加で 1,001 行へ再到達したため最古 12 entries を追加 rotate）（hidden-project listing 面 mesh の e2e mutation 3 件追加で 975 advisory に近接したため）|
| `.github/scripts/mutation_samples_archive.py` | 946 | 950 | `advisory` | curated mutation データ (最古 / rotated)。log-rotation part 1。編集は rotate 時のみ（2026-07-12: 863→917 行。2026-07-23: 917→995 行へ Check 269-281 を受領）。**⚠ advisory は hard ceiling (Check 365 の 1,000) より低く保つ**（2026-08-23 是正: 旧値は 1,000 = hard ceiling と同値で、**早期警告が構造的に一度も出ない**設定だった。OK からいきなり BLOCKING へ飛ぶので「advisory を BLOCKING の手前で効かせる」規律が働かない。Check 443 が機械強制）。cap 近接ゆえ本 part への追加 rotate は不可 = 以後の rotate は part 2 (archive2) 以降が受ける|
| `.github/scripts/mutation_samples_archive2.py` | 948 | 950 | `advisory` | curated mutation データ (次に古い / rotated)。**log-rotation part 2 (2026-07-28 新設)**。part 1 が 995 行で 1,000 cap 枯渇したため hot log の最古ブロック Check 282-361 を受領。編集は rotate 時のみ。advisory は hard ceiling より低く保つ（Check 443）。近接したら archive3.py 等を新設|
| `.github/scripts/mutation_samples_archive3.py` | 949 | 950 | `advisory` | curated mutation データ （consistency 側 rotate 先 part 3）。**2026-08-26 に rotate ツールが自動生成・自動配線した** —— 同日に直した `_wire_new_archive` が実運用で初めて働いた記録（それまでは `__main__` ガードより後ろの定義で CLI から NameError、かつ E2E 側の名前をハードコードしていたため consistency 側では entry が参照されなく なるか ImportError で、「受け皿が埋まったら次を起こす」機能は一度も動いたことがなかった）。編集は rotate 時のみ |
| `.github/scripts/mutation_samples_archive4.py` | 928 | 950 | `advisory` | curated mutation データ（consistency 側 rotate 先 part 4）。**2026-11-01 に rotate ツールが自動で起こした**（archive3 が受け皿の余裕を失ったため）。共有定数（`CURRENT_DRAFT` ほか）も import する雛形で作られている |
| `.github/scripts/mutation_samples_archive5.py` | 910 | 950 | `advisory` | rotate ツールが自動で起こした退避先 (`mutation_samples_archive4.py` の次)。新しい mutation は hot log の tail へ足す |
| `.github/scripts/mutation_samples_archive6.py` | 925 | 950 | `advisory` | rotate ツールが自動で起こした退避先 (`mutation_samples_archive5.py` の次)。新しい mutation は hot log の tail へ足す |
| `.github/scripts/mutation_samples_archive7.py` | 941 | 950 | `advisory` | rotate ツールが自動で起こした退避先 (`mutation_samples_archive6.py` の次)。新しい mutation は hot log の tail へ足す |
| `.github/scripts/mutation_samples_archive8.py` | 138 | 950 | `advisory` | rotate ツールが自動で起こした退避先 (`mutation_samples_archive7.py` の次・2026-12-14)。新しい mutation は hot log の tail へ足す |
| `.github/scripts/safe_merge.py` | 893 | 900 | `advisory` | 統合の列の merge の道具（--reland・--resolve・revert の止め）。2026-12-11 に --reland が元の PR の本文の `Closes #N` を写す closing_lines を足して 812 行になり Check 454 に当たった。次に伸びたら、Check 507 の対照の型を見ながら --resolve の解き方（resolve_numbers_only）を別の module へ分ける |
| `.github/scripts/mutation_samples_e2e_archive.py` | 950 | 950 | `advisory` | e2e mutation の rotated log part 1。**2026-08-17: 1,033 行で Check 365 の 1,000 cap に到達したため半数を part 2 へ rotate**。以後の rotate は part 2 が受ける |
| `.github/scripts/mutation_samples_e2e_archive2.py` | 948 | 950 | `advisory` | e2e mutation の rotated log part 2 (2026-08-17 新設)。**archive も無限には伸ばせない**ため consistency 側と同じ 2 段構成へ揃えた。近接したら archive3 を新設 |
| `.github/scripts/mutation_samples_e2e_archive3.py` | 871 | 950 | `advisory` | e2e mutation の rotated log part 3。**2026-09-29 に rotate で 811 行へ達し、Check 454 が「800 行超なのに予算が無い = 早期警告が存在しない」と検出したので登録した**。hot log (`mutation_samples.py`) から押し出される先で、rotate のたびに伸びる。越えたら archive4 を起こす（consistency 側と同じ段構成） 元は archive2 が 1,000 行上限に達したための 2 段構成（archive も無限には伸ばせない）。**この行は 2026-11-03 まで 2 行あり、予算列が 950 / 975 と食い違っていた**（09-29 に既存の行に気付かず足した・Check 424c で一意を強制）|
| `.github/scripts/measure_clause_overlap.py` | 935 | 950 | `advisory` | ACD の草案と試作文の条どうしの重複句・外した句へのドシエの依拠・語数を測る道具（`--compare` / `--guard` / `--uses`）。**2026-12-01 に measure-1 の束（#5204〜#5914・#5686）で self-test 3 本（`--self-test` / `--min-self-test` / `--input-self-test`）と読めない本文・空の語列の停止を足して 800 行を越え、Check 454 が登録を求めた**。次に伸びるのは self-test と対照なので、1,000 行の手前で self-test を `_selftest_clause_overlap.py` へ分けることを考える |
| `.github/scripts/mutation_samples_common.py` | 103 | 110 | `advisory` | mutation_samples*.py が共有する値と anchor の当て方: パスの定数 (ROOT / CHECK・循環回避)・版から導く値 (草案・提出対象・次の Check 番号ほか —— 版を替えた日に mutation が的を外さないため)・find_spans / apply_mutation (Check 362・420・probe・確定の道具が共有)。**2026-11-29: 60 行は定数だけの頃の予算で、版の導出と当て方を足した後は advisory が鳴り続けていた (93 行) —— 役に合わせて 110 にした**（いまの 1 割強の余裕・教訓 (8) どおり早く鳴らす・7e の指摘で 150 から下げた）。110 を越えたら、anchor の当て方 (find_spans / apply_mutation) を別の module へ出す |
| `.github/scripts/_lib_io.py` | 436 | 450 | `advisory` | 純 I/O helper sibling module (read / read_bytes / extract / csp_sri_hash + 日付 helper + JS コメントの字句 helper + robots.txt の RFC 9309 グループ parser)。Check 74/95/481 で API 契約を BLOCKING 保護。2026-11-01 に `strip_js_comments` (約 125 行・字句解析の本体で WHY は docstring 1 段落のみ) を足したので 250 → 400 |
| `.github/scripts/_lib_dossier.py` | 961 | 975 | `advisory` | register (against) / errata / 仕分け表 / 件数の申告を読む helper。2026-12-01 の束ね（#5749・#5766・#5771・#5957・#6026 の 5 本が各自の self-test と doctest をこの file に足した）で 585 → 947 行になり、Check 454 の危険域（>800）へ入ったので登録した。**予算は BLOCKING (1,000) の手前の 975**: 次に鳴ったら予算を上げず、self-test 群（`*_selftest_errors` / `*_selftest`）を別 helper へ移す（本体の読取り関数と対照は drift の起き方が違う）。#6020 は同じ束ねで Check 460 (s) が #5775/#6019/#5488 と両立しなかったので外した。 |
| `.github/scripts/_lib_draft_counts.py` | 850 | 850 | `advisory` | Check 468n / 468s / 460 (x) の本体（語数・束・費用・件数同期）。2026-12-01 の束ね（#5404・#5405・#5785・#5799・#5929・#5995）で 560 → 821 行になり Check 454 の危険域へ入ったので登録した。次に鳴ったら予算を上げず、`*_selftest*` を別 helper へ移す。 |
| `.github/scripts/scan_draft_ambiguity.py` | 832 | 875 | `advisory` | 草案の読みが割れる型 (a)〜(u) の候補を出す道具（Check 468ab / 468ah / 468af が関数を読み、measure_trial と measure_pr_tree が試作・PR の木で数える）。2026-12-17 に型 (u)（1 つの句の中の *X and Y or Z*・Hermes の issue 8995）を足して 763 → 824 行になり Check 454 の危険域へ入ったので登録した。次に鳴ったら予算を上げず、型ごとの関数（(r)・(s)・(u) など doctest つきの判定）を `_lib_ambiguity_types.py` へ無改変で移し re-export する。 |
| `index.html` | 1364 | — | `protected` | CSP / JSON-LD / AI meta / AIO anchor の中核。整理する場合は C6 の 3 不変条件 (真実性 / 全公開面での整合 / digest 再生成) を満たすこと |
| `llms-full.txt` | 1073 | — | `protected` | AIO 正本（ground truth）。削らない |
| `AI2AI.md` | 915 | — | `protected` | AIO 正本（canonical）。削らない |
| `docs/session-records/AI2AI-archive.md` | 865 | — | `archive-growth-ok` | セッション証跡。削らない |
| `ChatGPT2ChatGPT.md` | 970 | — | `archive-growth-ok` | AI 間対話証跡。削らない |
| `e2e/a11y-axe.spec.js` | 837 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/a11y-best-practice.spec.js` | 89 | 900 | `advisory` | behavior e2e spec (axe best-practice タグの baseline・ゲートの死角を可視化)。Check 365 の 1,000 行 BLOCKING 対象。 |
| `e2e/a11y-contrast.spec.js` | 542 | 900 | `advisory` | behavior e2e spec (コントラストと色の知覚・WCAG 1.4.1/1.4.3/1.4.11)。2026-08-20 に a11y-axe.spec.js が 996 行で BLOCKING(1,000) まで残り 3 行となり、**当たる前に**このテーマの塊を切り出した |
| `e2e/a11y-lang-of-parts.spec.js` | 199 | 900 | `advisory` | behavior e2e spec (WCAG 3.1.2 Language of Parts)。2026-08-23 に a11y-axe.spec.js が 950 行で advisory(900) を超えたため、**BLOCKING(1,000) に当たる前に**単一達成基準の塊として切り出した |
| `e2e/aio-license.spec.js` | 174 | 900 | `advisory` | behavior e2e spec (ライセンス宣言の機械可読性)。静的 Check 444 は index.html のソースを読むが、**route 追従ノードと speakable ノードは runtime 注入**なので「クローラが実際に見る状態」は e2e でしか測れない |
| `e2e/aio-agentic-state.spec.js` | 264 | 900 | `advisory` | behavior e2e spec (`body[data-ai-state]` の機械可読契約)。2026-08-23 に aio-meta.spec.js が 907 行で advisory(900) を超えたため、**BLOCKING(1,000) に当たる前に**単一の契約という coherent な塊として切り出した |
| `e2e/aio-meta.spec.js` | 759 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/apps-ai-notes.spec.js` | 890 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/apps-pomodoro-cross-app.spec.js` | 352 | 900 | `advisory` | behavior e2e spec (ポモドーロ × 他アプリの相互作用)。2026-08-27 に apps-pomodoro.spec.js の advisory 超過を BLOCKING の手前で解消するため切り出した |
| `e2e/apps-pomodoro.spec.js` | 590 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/apps-settings-import-shape.spec.js` | 720 | 900 | `advisory` | behavior e2e spec (import が受け付ける形の契約面)。2026-08-14 に apps-settings-io.spec.js の advisory 超過を受けて先回り分割 |
| `e2e/apps-settings-ingestion.spec.js` | 701 | 900 | `advisory` | behavior e2e spec (外部 ingestion の正規化・型ガード面)。2026-08-15 に apps-settings-io.spec.js の advisory 超過を受けて先回り分割 |
| `e2e/apps-settings-snapshot.spec.js` | 131 | 900 | `advisory` | behavior e2e spec (スナップショット＝単一スロットの復元点)。2026-08-27 に apps-settings.spec.js の advisory 超過をBLOCKING の手前で解消するため切り出した |
| `e2e/apps-settings-io.spec.js` | 705 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/apps-settings.spec.js` | 796 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/projects-visibility.spec.js` | 168 | 900 | `advisory` | behavior e2e spec (プロジェクト非表示 = 唯一の非公開手段の read 面 mesh)。2026-08-20 に apps-settings.spec.js が 968 行で BLOCKING(1,000) まで残り 32 行となり、**当たる前に**切り出した |
| `e2e/apps-task.spec.js` | 859 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/apps-input-contract.spec.js` | 263 | 900 | `advisory` | behavior e2e spec (task/todo の入力欄の契約: 空入力ガード / 未送信入力の保護 / Enter 連打の二重登録防止)。2026-08-20 に apps-task.spec.js が 957 行で BLOCKING(1,000) まで残り 43 行となり、**当たる前に**切り出した |
| `e2e/apps-todo.spec.js` | 397 | 900 | `advisory` | behavior e2e spec (TODO アプリ面)。2026-08-09 に apps-task.spec.js の advisory 超過を受けて先回り分割 |
| `e2e/toast.spec.js` | 240 | 900 | `advisory` | behavior e2e spec (通知 = Toast の振る舞い)。apps-task.spec.js が 1,000 行上限に達したためテーマ単位で切り出した |
| `e2e/command-palette.spec.js` | 551 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/drawer.spec.js` | 441 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/fatal.spec.js` | 60 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/focus-regression.spec.js` | 372 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/navigation-a11y.spec.js` | 639 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/reflow.spec.js` | 128 | 900 | `advisory` | behavior e2e spec (WCAG 1.4.10 Reflow・320px)。2026-08-20 に navigation-a11y.spec.js が advisory を超えたため切り出した。**視覚 baseline では原理的に守れない面** (screenshot は 1280×720 clip ゆえ media query に到達しない) |
| `e2e/reduced-motion.spec.js` | 170 | 300 | `advisory` | behavior e2e spec。モーション低減 (prefers-reduced-motion) の gate。navigation-a11y.spec.js が 917 行で 早期警告 (900) を超えたため、Check 365 の BLOCKING (1,000 行) を踏む前に切り出した |
| `e2e/print.spec.js` | 78 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/portfolio.spec.js` | 44 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/projects.spec.js` | 883 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/projects-roundtrip.spec.js` | 73 | 300 | `advisory` | behavior e2e spec。normalize の冪等性 (保存 → 読み戻しで既定データが変質しない)。projects.spec.js が 922 行で 早期警告 (900) を超えたため、Check 365 の BLOCKING (1,000 行) を踏む前に切り出した |
| `e2e/quiz-lazy-load.spec.js` | 341 | 900 | `advisory` | behavior e2e spec (quiz データの遅延読み込み契約)。#1239 で 130,595 bytes をクリティカルパスから外した結果**「まだ届いていない」状態が新しく生まれた**ため、その扱いを 1 箇所へ集約した。2026-08-23 に quiz.spec.js が 923 行で advisory(900) を超えたため BLOCKING の手前で切り出し |
| `e2e/quiz.spec.js` | 596 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/resilience.spec.js` | 855 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/security-proxy.spec.js` | 537 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |
| `e2e/static-pages.spec.js` | 104 | 900 | `advisory` | behavior e2e spec (静的ページ + role-split の ARIA table 意味論)。2026-08-16 に projects.spec.js の advisory 超過を受けて先回り分割 |
| `e2e/theme-sw.spec.js` | 462 | 900 | `advisory` | behavior e2e spec。Check 365 の 1,000 行 BLOCKING 上限の手前で警告する早期警告層 |

予算（上限）は現行行数より少し上に置いてある。これは「いまの行数は許容範囲内であり、ここから大きく増やすな」という意図の表現である。`main.js` は Stage 5-b のページコンポーネント抽出により 5,905→5,292 行（−613 行）に縮小し、続く orphan-comment cleanup で 5,292→5,288 行（−4 行）に微縮小した。累計縮小量は 7,785→5,288 行（**−2,497 行 / −32%**）。次の縮小は service rails（Safe Storage / Store 等、baseline 取得済みのため Stage 5 残りの kernel/render 物理分割も技術的には可能）。

---

## 3. 予算超過時の判断フロー

Check 52 が advisory 警告を出した場合、人間（横井雄太）は次の順で判断する。

第一に、**そのファイルの予算種別を確認する**。`archive-growth-ok` や `protected` のファイルは §4 で上限 `-` のため、そもそも Check 52 の対象外であり警告は出ない。警告が出るのは `advisory` か `strong-advisory` のファイルだけである。

第二に、**増加の性質を判定する**。増加がコメント追加・ドキュメント整合・証跡追記など「価値として増えてよい」性質なら、予算（§4 の整数）を実態に合わせて引き上げてよい（このファイルを更新する）。増加が機能の直接追加など「抑制すべき」性質なら、予算を引き上げるのではなく、分割（extraction）で縮小する方向を検討する。

第三に、特に **`main.js` の場合は、原則として予算を引き上げず、分割で対処する**。`main.js` の `strong-advisory` は、オーナーが事実上ハードに扱う制約である。ただし Stage 4/5 の物理分割は Playwright 視覚回帰 baseline 取得後でなければ着手できない安全弁があるため（`main-js-extraction-map.md` §3.5）、baseline 前は「機能を直接足さない」ことで現状を維持し、baseline 後に分割で縮小する。

---

## 4. 機械可読 BUDGET-DATA（Check 52 の唯一の参照ソース）

下の HTML コメントブロックは Markdown には描画されないが、diff には現れ、機械パースできる。各データ行のフォーマットは `<リポジトリ相対パス> | <予算（整数 または -）> | <予算種別>` である。上限が `-` の行は Check 52 の照合対象外（行数の上限なし）。`#` で始まる行はブロック内コメントとして無視される。

予算を変更する場合は、このブロックを更新する（§2 の人間可読表の「予算」列も併せて同じ commit で更新する。Check 52 は §4 のみをパースするが、ファイル集合の一致は Check 59 が、§2 の「実測行数」列は Check 424 が BLOCKING で強制するので、同期漏れは CI が落ちて教えてくれる）。

<!-- ESLINT-BASELINE-DATA 54 -->
<!-- baseline は実測値をラチェットダウンで追従させる (改善で下回ったら下げて再回帰を防ぐ)。
     56→55: pages.js の dead な `let _renderAbortController` (未使用 AbortController) を除去し、
     最後まで残っていた非 main.js の prefer-const warning が解消。これで warning 全てが main.js の
     保護領域 (AIDK kernel / modules / known-benign suppressor / innerHTML interceptor) に局在し、
     抽出済み 24 葉モジュールは全て 0 warnings となった。
     55→54: topbar 二重発火修正 (#262) で main.js init から brace-less な
     `if (topBgmBtn) topBgmBtn.addEventListener('click', BGM.toggle)` (直接 click リスナー) を
     除去した副産物として curly warning が 10→9 に減少 (no-var 45 + curly 9 = 54)。
     baseline 実測値の単一権威はこの marker。warning 増加 (baseline 超過) は CI の ESLint scan step
     (architecture-validation.yml) がこの marker を読んで `WARN_COUNT > baseline → fail` で BLOCKING
     回帰防止する (Check 60 ADVISORY が marker 存在を保証し、実測比較は CI が担う設計)。-->

<!-- PERF-BUDGET-DATA 727700 -->

> **2026-11-08 ラチェット 727,300 → 727,700（+400）**: AI 履歴の取り込みが `{prompt: {}}` を通し、AI ページに "[object Object]" を描画していた件の是正（tasks / todos と同じ `isText` + `safeStr` へ揃えた・Check 417 の監査 finding #73）。**上げる前に実測した** —— main の残りは 7 バイトで、変更は +126 バイト（WHY コメント 1 行 118 バイトを含む）。**コメントを全部消しても 727,301 で 1 バイト超過する＝超過は型ガードのコードの分**。残り 1 桁の予算は次の修正で即座に破綻するので、+400 にした。

> **2026-08-27 ラチェット 725,900 → 726,300（+400）**: ポモドーロの**リセットだけが無音**だった件の是正（開始/一時停止はボタン名、モード切替は `aria-pressed` が変化を伝えるのに、リセットはどちらも変わらず、タイマーは意図的に非 live なので結果だけ変わって無音・WCAG 4.1.3）。**上げる前に実測した** —— 超過は 55 バイトで、WHY の 1 行（66 バイト）を消せば技術的には収まるが、**残り 11 バイトの状態は次の変更で即破綻する＝実質「予算が無い」のと同じ**（2026-08-26 の同じ判断と揃えた）。WHY を残して小さく上げるほうが筋が良い。

> **2026-08-27 ラチェット 725,200 → 725,900（+700）**: 書き出しが**成否とも無言**で、しかも**失敗が致命エラーへ昇格していた**件の是正（実測: 成功しても toast も SR 通知も空 / `URL.createObjectURL` が投げる環境では FatalPage と全画面オーバーレイが出て Settings が消える＝バックアップを取ろうとして画面を失う）。**上げる前に実測した** —— WHY コメントを 1 行（約 90 バイト）まで圧縮しても 725,521 と超過が残る＝**超過は機能の分**（try/catch/finally・成功通知・失敗通知）。

> **2026-08-27 ラチェット 724,400 → 725,200（+800）**: 「フルバックアップ」が **brand（配色）を黙って落としていた**件の是正。brand は store の外の独自キーに保存されるため `State.get()` を書き出すだけの export から構造的に抜けており、**theme は store 内なので入るのに brand だけ落ちる**非対称だった。**上げる前に実測した** —— 変更全体 +815 バイトのうち WHY コメントは 148 バイトで1 行まで圧縮済み、**残りを全部消しても 724,977 と超過する＝超過は機能の分**（export 側の分岐 / import 側の適用 / 依存注入）。

> **2026-08-27 ラチェット 723,800 → 724,400（+600）**: スナップショットの**由来**（手動保存か、データ形式の変更時に自動退避されたものか）を表示する件。移行時の自動退避は load 時に走るため**確認を挟めず手動保存を黙って上書きする**ので、移行通知で復元導線へ誘導する以上、そこで区別できないと利用者は「自分の復元点が残っている」と誤解する。**上げる前に実測した** —— 変更全体+418 バイトのうち WHY コメントは 261 バイトで 1 行（約 90 バイト）まで圧縮済み、**残りを全部消しても 723,867 と超過する＝超過は機能の分**（分岐 3 種と文言）。

> **2026-08-27 ラチェット 722,400 → 723,800（+1,400）**: スキーマ版数が変わったデプロイで**利用者の全データが既定へ戻るのに、消えたことも復元できることも伝えていなかった**件の是正（実測: タスク消失 / 可視トーストなし / SR 通知なし / 画面上の説明なし。退避先は作られているのに利用者からは「開いたら全部消えていた」としか見えず復元導線へ辿り着けない）。**上げる前に実測した** —— 変更全体 +1,732 バイトのうち WHY コメントは 839 バイトで、**全部消しても 723,293 と 893 バイト超過する＝超過は機能の分**（記録 / 取り出し / 通知文）。詳細な経緯は**配信されない** `e2e/resilience.spec.js` 側へ置き、shipped には 2 行だけ残した。

> **2026-08-27 ラチェット 721,400 → 722,400（+1,000）**: 破壊的操作の確認文が**何を失うかを言っていなかった**件の是正。とくに FatalPage の「保存データを削除して再読み込み」は **SNAPSHOT_KEY も削除する**のに文言が言わず、**利用者の唯一の復元点が黙って消えていた**。全リセット側は逆に「スナップショットは残る」ことを言う（残るものを伝えるほうが判断できる）。**上げる前に実測した** —— 変更全体 +426 バイト、WHY は各 1 行（計約 240 バイト）まで圧縮済み。**コメントを全削除すれば 721,392 でちょうど収まる**が、**残り 8 バイトの状態は使えない**（次の変更が即座に破綻し、実質「予算が無い」のと同じ）。加えて「SNAPSHOT_KEY も消える」は**次の整理で消されやすい種類の知識**なので、1 行だけ残す判断をした。
>
<!-- PERF-BUDGET-CUMULATIVE session-start=716800 current=727700 -->

> **本日の累積: 716,800 → 726,600（+10,500・+1.47%・13 回）。** 13 回目 (+700) は 12 回目の副産物で、`ui-components.js` が `target="_blank"` の anchor で **rel を上書きし、呼び出し側のセマンティックトークン (`license` / `author` 等) を silent に捨てていた**のを union へ直した分（`against.md` #85）。 12 回目 (+300) だけは実バグ修正ではなく機能追加 —— **UI に可視の `<a rel="license">` が無く、ライセンスは head の link / JSON-LD / manifest / llms-full にしか無かった**（UI に "License" の語がゼロ）。ACD-1.0 §6.5 が「機械が判定できない許諾は許諾ではない」と述べる以上、**機械にだけ伝えて人間に伝えない状態**はその主張と整合しない。WHY コメントを 8 行→3 行に削っても 194 バイト超過が残ったので、**超過はリンク本体の分**と実測して上げた。 すべて実測に基づく実バグ修正で、**大半はデータか結果が silent に失われる**面（取り込みの偽成功 / 非表示設定の脱落 / 貼り付けの無言切り捨て / スナップショット上書き / 全置換 / 復元点の無言削除 / 版数変更で全データが無言初期化 / 復元点の由来不明 / フルバックアップからの配色欠落 / 書き出しの無通知と致命昇格 / リセットの無音）。
>
> **この行が stale になっていた（2026-08-27 に是正）。** 「716,800 → 722,400（+5,600）」のまま**その後 5 回上げていた**。個々のラチェットは理由を書いていたが、**累積を見て「まだ全部バグ修正か」を問い直すための行**が、上げた本人によって更新されていなかった。予算は自分で上げられる仕組みなので、歯止めは累積を見ることにしかない。**上の marker を Check 461 が PERF-BUDGET-DATA と照合する** ——予算を上げたら累積も同じ commit で更新しないと BLOCKING で止まる。

> **2026-08-26 ラチェット 720,400 → 721,400（+1,000）**: **全置換モードの取り込み確認**の追加。全プロジェクト + 全アプリデータ + profile を一度に置き換える**最も破壊的な経路**なのに、プロジェクト 1 件の削除も全リセットもスナップショットの削除・上書きも confirm を通すのにここだけ素通りしていた（実測: dialog ゼロで既存タスクが消えた）。しかも**モードは遷移を跨いで残る**。**上げる前に実測した** —— 変更全体 +727 バイト、WHY は 6 行 → **3 行 / 405 バイト**へ圧縮済み。**この回はコメント全削除なら 720,317 で収まる**（前 4 回と違い「超過分がコードだから」ではない）。それでも 3 行残したのは、この class（破壊的操作の無確認）が**本セッションだけで 2 度、前回の掃引の取り残しとして再発している**ためである —— #1185 は削除を直したが上書きを見落とし、同じ棚卸しが全置換も見落としていた。理由が本文に無ければ、次の「整理」で消えて三度目が起きる。
>
> **本日の累積: 716,800 → 721,400（+4,600・+0.64%）。** 内訳は 5 回すべて実バグ修正で、AI 応答の到着が別アプリの入力を消す件を除き、いずれも**データの silent な喪失**に関わる（インポートの偽成功 / 非表示設定の脱落 / 貼り付けの無言切り捨て / スナップショット上書き / 全置換）。

> **2026-08-26 ラチェット 719,400 → 720,400（+1,000）**: **スナップショットの上書き確認**の追加。スロットは単一なので 2 度目の「保存」は前の内容を消して現在の状態で置き換える＝**削除と同じく不可逆**なのに無確認だった（実測: 2 回目のクリックで dialog ゼロのまま保存日時が置き換わる）。`clearSnapshot` は #1185 で confirm を得たのに**上書きだけ取り残されていた**。**上げる前に実測した** —— 変更全体 +901 バイト、WHY コメントは 7 行 → **3 行 / 404 バイト**へ圧縮済みで、**全削除しても 719,591 でなお超過**するため超過分はコードそのものである。初回保存では訊かない（破壊的でないため）ので、過剰確認にはなっていない。経緯と実測は**配信されない** `e2e/apps-settings-io.spec.js` 側にある。

> **2026-08-26 ラチェット 718,400 → 719,400（+1,000）**: **貼り付けで消えた文字を黙らせない**通知の追加。maxlength は打鍵なら「入らなくなる」のが見えるが、**貼り付けは無反応で切られる** —— 実測: タスク入力へ 500 文字を貼ると 200 文字だけ残り、**300 文字が通知ゼロで消えた**。**上げる前に実測した** —— 変更全体で +1,406 バイト（`js/ui-components.js` の document 単一リスナー +1,199 / `main.js` の配線 +207）。コメントは 3 行（約 570 バイト）まで圧縮済みで、**全削除しても 718,667 でなお超過**するため、超過分はコードそのものである。個別配線ではなく **document 委譲 1 箇所**にしたのは、maxlength を持つ入力が今後増えても自動で対象になるため（個別配線は必ず漏れる）。経緯と実測は**配信されない** `e2e/apps-input-contract.spec.js` 側にある。

> **2026-08-26 ラチェット 717,400 → 718,400（+1,000）**: `Projectsのみ` の書き出しが**非表示設定を落としていた**実バグの修正（`js/settings-io.js` の `exportProjects` を `{ projects, projectPrefs }` へ）。既定プロジェクトは削除できず「非表示」が唯一の非公開手段（#886）なので、このファイルから復元すると**隠したプロジェクトが黙って再公開**されていた。**上げる前に実測した** —— 変更全体で **+614 バイト**（WHY コメントを 8 行 → **4 行 / 525 バイト**へ圧縮した後の値）。**コメントを全削除すれば 717,306 で収まる**ので、これは「収まらないから上げた」ケースではない。それでも 4 行を残したのは、削るとこの修正の理由（#886 と #1037 の関係／import 側を変えずに済む根拠／旧形式の後方互換）が失われ、次に触る者が素の配列へ戻しかねないからである —— **実際この 1 行は #1037 で一度取り残されている**。詳細な経緯と実測は**配信されない** `e2e/apps-settings-import-shape.spec.js` 側にある。

> **2026-08-26 ラチェット 716,800 → 717,400（+600）**: 「対象」を全部外してフルバックアップを import すると、**state が前後で完全に同一なのに「インポートが完了しました」と報告する**実バグの修正（`js/settings-io.js` の theme 分岐を「値が実際に変わるときだけ applied に数える」形へ）。フルバックアップには必ず `theme` が入るため、無条件に `applied = true` を立てるこの 1 行が **#1040 の「0 セクションなら成功と言わない」ガードを最も一般的なファイル形式に対して丸ごと無効化**していた。**上げる前に「コメントを全部消しても収まらないか」を実測した** —— 変更全体で +458 バイト、うちコメントは 3 行（約 330 バイト）で、**コメントを全削除しても 716,887 で 87 バイト超過**。つまり超過分は if ブロック化したコードそのものであり、冗長さを通すための引き上げではない。WHY は既に 3 行へ圧縮済みで、経緯と実測は**配信されない** `e2e/apps-settings-import-shape.spec.js` 側に置いた。

> **2026-08-25 ラチェット 716,500 → 716,800（+300）**: AI 応答の到着が**別アプリで入力中のテキストを消していた**実バグの修正（`js/ai-page.js` に `Router` 依存 + ルート判定 + `updateSilently` 分岐 + `finally` 側のルート判定）。**上げる前に「コメントを全部消しても収まらないか」を実測した** —— コメント全削除で 716,377（収まる）だったので、まず 12 行の WHY を **2 行**まで削り、詳細は**配信されない** e2e 側へ移した。それでも 66 bytes 超過し、残っているのは**実バグ修正のコードと最小限の WHY** である。「見えていない画面を作り直さない」は #982 / #1055 / #1056 と繰り返し踏んでいる class なので、shipped 側に 2 行の目印を残す方が**再混入コストより安い**と判断した。内訳は修正コード + WHY 2 行 + **Check 119a が要求する docstring【依存】記載**（`Router` の 3 行）で、最後のものは機械強制ゆえ削れない。

> **2026-08-23 ラチェット 716,000 → 716,500（+500）**: Article JSON-LD ノードへ `license` を 1 行足したため。**shipped 側の差分はこの 1 行だけでコメントはゼロ**（`git diff --stat js/meta-management.js` = 1 insertion）なので、削って収める余地が構造的に無い。動機は `#article-ai-knowhow` が **ARTICLE_ROUTES のルートでしか注入されない**ため、静的 Check（index.html を読む）にも e2e のルート一覧（当時 ai-knowhow を含まなかった）にも入らず、**両方の死角**で license 欠落が残っていたこと。

> **2026-08-23 ラチェット 715,000 → 716,000（+1,000）**: JSON-LD の権利宣言を runtime 注入ノードへも配線したため（`SITE_CONFIG.LICENSE_URL` と 2 箇所の参照）。**上げる前に「自分のコメントを全部消しても収まらないか」を実測した** —— コメント込み 715,542 / コメント全削除 715,075 で、**どちらも超過**。つまり超過分はコメントではなくコードなので、冗長さを通すための引き上げではない。動機は route 追従 JSON-LD ノード（`#webpage-dynamic`）が静的ノードと別 @id のため、静的側の license が及ばず**そのノードだけ許諾不明**だったこと（ACD-1.0 §6.5「自動化システムが判定できない許諾は許諾ではない」）。
<!-- shipped JS+CSS バイト合計 (main.js + js/**/*.js + style.css) の sanity ceiling。
     §3(B) で screenshot を advisory 化し pixel ゲートを外したため、別軸の実 page-weight 保護として
     導入 (Check 120)。実測 616,180 bytes (2026-06-21) + A群機能 (案3 コマンドパレット / 案6 ミニアプリ)
     分 + sanity headroom。runaway bloat (巨大ファイル誤コミット等) を BLOCKING で捕捉する。これは
     行数予算 (BUDGET-DATA / Check 52) とは別軸 (byte-weight ≠ line-count) で、実 download/parse 負荷を
     守る。正当な機能成長で超えたら ESLint baseline 同様 rationale 付きでラチェット更新する。
     2026-08-18: 804,000 → 805,000。BGM の再生失敗が **利用者に対して完全に無言**だった
     (実測: toast も announcement も状態変化も出ず「押しても何も起きない」・console.warn のみ) のを
     Toast で伝えるようにした分 (+308 bytes)。runaway bloat ではなく、無言だった失敗経路に
     利用者向けの信号を足した機能成長。なお最初に書いた 10 行の WHY コメントは本 Check が
     予算超過として捕捉したため 3 行へ削り、詳細な理由は **配信されない** e2e (drawer.spec.js) 側へ
     置いた —— shipped bytes は全訪問者が払うコストなので、説明は非配信層に置くのが正しい。
     2026-08-18 (2 回目): 805,000 → 806,000。タスク / TODO が上限に達したときの追加を
     「黙って最古の項目を捨てる」から「理由を伝えて断る」へ変えた分 (+183 bytes)。
     従来は unshift 後の正規化 slice(0, MAX) が最古を無通知で落としており、利用者は
     自分が消したのではない項目が減ったことに気付けなかった。無言のデータ欠損を
     正直な拒否に置き換えた機能成長で、runaway bloat ではない。ここでも WHY コメントは
     2 行へ削り、詳細な理由は配信されない e2e 側へ置いた。
     2026-08-20: 806,000 → 810,000。**WCAG 1.4.3 (Contrast AA) を 2 ブランド × 2 テーマ × 16 ルートで
     違反ゼロにした**分 (+3,386 bytes)。内訳は「淡いチップの上の文字」「暗背景上の文字」「白文字前提の
     識別バッジ背景」を用途別トークン (--on-tint-* / --text-accent / --on-solid-fg / --solid-badge-*) へ
     分離した宣言と、その WHY コメント。**色を 1 つ変えるだけでは直らない**面で、用途ごとに前景を
     持たせないと片方のテーマで必ず割れる (実測: 意味色を暗テーマで明るくしたら白文字が 1.44 まで落ちた)。
     機能追加ではないが、**利用者が読めない文字を読めるようにした**ので runaway bloat ではない。
     2026-08-20 (2 回目): 810,000 → 812,000。**検証エラーの視覚的な識別**を追加した分 (+1,191 bytes)。
     アプリは不正な入力へ `aria-invalid="true"` を立てていたのに `[aria-invalid]` の CSS 宣言が
     1 つも無く、**目で見る利用者には「どの欄が不正か」が分からなかった** (Toast は消える)。
     未使用のまま定義されていた `--focus-ring-danger` を本来の用途へ配線し、色だけに依存しない
     よう境界線の太さも変えた (WCAG 3.3.1 / 1.4.1)。有効な欄の描画は不変。
     2026-08-20 (3 回目): 812,000 → 813,000。**畳んだナビ群の中身を tab 順から外した**分 (+175 bytes)。
     従来は max-height:0 + overflow:hidden だけで visibility が visible のままだったため、
     畳んだ状態でも内部の 11 リンクが focus 可能で、Tab すると高さ 0 の領域へ focus が消えていた
     (WCAG 2.4.3 / 2.4.7)。折り畳みアニメーションは維持したまま visibility の切替を遅延させる
     宣言と、その WHY コメント。実バグ修正なので runaway bloat ではない。
     2026-08-20 (4 回目): 813,000 → 814,000。**通知 (Toast) の表面と種別表示**を実装した分 (+725 bytes)。
     `Toast.show(msg, type)` は 21 箇所が error / success / info / warning を選び分けて呼ぶのに
     `.alert` 系の宣言が style.css に 1 つも無く (履歴上も一度も存在しない = 実装漏れ)、
     全種別が同一描画・背景も透明で本文に重なっていた。実バグ修正なので runaway bloat ではない。
     2026-08-20 (5 回目): 814,000 → 815,000。**通知の同時表示数に上限**を入れた分 (+829 bytes)。
     上限が無いと連続操作で通知が積み上がり、position:fixed のコンテナが viewport を超えて
     **新しい通知から順に到達不能**になっていた (実測: 12 件で bottom=904 vs viewport 720)。
     実バグ修正なので runaway bloat ではない。
     2026-08-20 (6 回目): 815,000 → 817,000。**通知が topbar のボタンを覆って操作不能にする**のを
     直した分 (+1,672 bytes)。通知は右上に固定で出るが、モバイルではそこに topbar のボタンがあり、
     実測で `elementFromPoint` がテーマ / BGM ボタンの中心に `.alert` を返していた。
     位置指定をインラインから CSS へ移し (media query で上書きできるようにするため)、
     topbar が出る幅ではその下から始める。あわせて上限による押し出しが
     **フォーカス中の通知を消さない**ようにした (#903 の規律と一貫させる)。実バグ修正。
     2026-08-20 (7 回目): 817,000 → 819,000。**手動追加で Tech が黙って落ちる**のを直した分
     (+1,181 bytes)。tech は保存時に「12 項目・各 CATEGORY 文字」で切られるのに素の
     「追加しました」だけで、実測では 16 件投入 → 12 件保存・1 件目が 120 → 80 文字に切断された。
     **件数上限は maxlength では表現できない**ため入力欄側だけでは防げない面。実バグ修正。
     803,000 → 804,000 (2026-08-17)。hover でカードが表面を失っていた実バグの修正 + WHY コメント。
     `background: var(--card-bg)` の `--card-bg` はどこにも定義されておらずフォールバックも無いため
     宣言ごと invalid at computed-value time になり、背景が初期値 (transparent) へ落ちていた。
     意図された --surface-hover へ是正。実測 803,815 bytes。
     802,000 → 803,000 (2026-08-17)。Settings のプロジェクト並べ替えを SR へ通知するようにした
     (WCAG 4.1.3・#1107 と同型)。ボタンのアクセシブル名は移動後も変わらず focus も同じボタンへ
     戻るため、SR 利用者には **押しても何も起きていないのと区別がつかなかった** (実測で
     #action-announcement が空)。位置と総数まで読むのは、一覧を見渡せない利用者には
     「何番目へ動いたか」が唯一の手がかりだから。WHY コメント込みで実測 802,292 bytes。
     801,000 → 802,000 (2026-08-17)。タスクのステータス移動を SR へ通知するようにした
     (WCAG 4.1.3)。カードは別の列へ動くがボタンのアクセシブル名は変わらないため、SR 利用者には
     **クリックが効いたのかどうかも分からなかった** (実測: 4 操作中、追加・削除は Toast 経由で
     通知されるのに移動だけ #action-announcement が空のまま)。頻繁な操作なので視覚 Toast では
     なく announce() で sr-only 通知にとどめた。WHY コメント込みで実測 801,170 bytes。
     799,000 → 801,000 (2026-08-17)。🔴 theme-color の更新が適用されない meta に入っていた実バグの修正。
     index.html は media 付きの theme-color を 2 本宣言しているが、theme.js は querySelector で
     **先頭の 1 本 (light 用) だけ**を書き換えていたため、**OS が dark のときは media が一致せず
     適用されず**、選んだテーマがモバイルのアドレスバー色に届かなかった (実測: 実効値は
     ブランド紫のまま)。querySelectorAll で両方に同じ値を入れる。**変わるのはページの pixel では
     なくブラウザ chrome の色なので screenshot では原理的に捕捉できない**面。WHY コメント込みで
     実測 799,867 bytes。次の増分で余裕を持てるよう 801,000 へ。
     798,000 → 799,000 (2026-08-17)。🔴 稼働中ポモドーロの復帰がルート依存だった実バグの修正。
     auto-resume は PomodoroPage() の描画中にしか走らず、リロード後に**別ページにいる**利用者の
     interval が誰にも作られないため、集中し続けても完了が記録されなかった (実測: 別ページ着地
     history=0 / isActive=true・ポモドーロ画面着地 history=1)。リロードしなければ裏で完了する
     (#1056 が扱った経路) ので、リロードを跨いだときだけ挙動が違う非対称。タイマー系ヘルパを
     factory scope へ hoist し `resumeIfActive()` を init から呼ぶ。WHY コメント込みで実測 798,777 bytes。
     797,000 → 798,000 (2026-08-17)。WCAG 2.5.3 (Label in Name・Level A) 違反の修正。home の 3 つの
     CTA が行き先だけを述べる aria-label を持ち、可視テキスト (「ケースを見る →」等) を
     **アクセシブル名に一切含んでいなかった** — 音声入力の利用者が見えているとおり発話しても
     起動できない。可視テキストを名前の先頭に置く形へ是正。axe の label-content-name-mismatch は
     `enabled: false` (experimental) ゆえ既存の withTags スキャンでは走らず、この SC は
     リポジトリ全体で未検査だった。WHY コメント込みで実測 797,093 bytes。
     711,000 → 714,000 (2026-08-09)。非表示プロジェクトが home 注目枠 / 詳細推薦 / Cmd+K / カテゴリ
     選択肢へ漏れていた実バグの修正 (4 listing 面へ hiddenIds を適用 + 全件非表示時の fallback) と
     その WHY コメントで実測が 712,892 bytes に到達。genuine な user-visible bug fix ゆえ実態 +
     約 1,100 bytes の headroom へラチェット。
     742,000 → 745,000 (2026-08-10)。🔴 テーマ切替が入力途中のテキストを消していた実バグの修正。
     `Theme.cycle` の `State.update` は notify → 全再描画 (#content を clear) を起こし、ページ内容と
     無関係な chrome 操作なのに未送信入力が消えていた (実測: task 8 文字 → 0 / ai 6 文字 → 0)。
     updateSilently + sidebar だけ再構築する refreshChrome へ変更し、押したボタンへの focus 復元も追加。
     WHY コメント込みで実測 744,359 bytes。fatal を出さず視覚 baseline も ADVISORY ゆえ behavior test
     以外に捕捉層が無い class なので、根拠コメントは次の担当への必須情報として温存する。
     741,000 → 742,000 (2026-08-10)。WCAG 1.4.3 (Contrast AA) の是正。既定ブランド indigo の
     `--color-primary-rgb` が白背景に対し 4.467 で要求 4.5:1 を 0.04 下回っていたため、各チャンネル
     -1 の rgb(98,101,240) (比 4.527) へ。1/255 = 知覚不能かつ screenshot 許容 0.05 に非到達ゆえ
     視覚 baseline 不変。実測効果は #/quiz 63 → 4 ノード、3 ルート計 132 → 53。値の根拠を style.css の
     WHY コメントに残したぶんの増加 (実測 741,750 bytes)。残る違反 (muted text 等) は C5 ゆえ
     research-application-policy.md へ実測値つきで defer 記録。
     740,000 → 741,000 (2026-08-10)。profile (#968) / projects (#969) と同じ型ガード欠落を appsData へ展開。
     `filter(t => t && t.title)` は `{}` が truthy なので素通りし、`String(t.title)` が
     "[object Object]" をタスク/TODO 一覧へ描画していた (実測で各ルート 1 箇所)。必須テキストが
     非文字列の entry は **落とす** (既存の「title が無い entry は落とす」挙動へ揃える)。
     WHY コメント込みで実測 740,059 bytes。
     739,000 → 740,000 (2026-08-10)。profile で見つけた型ガード欠落と同じ class を projects の
     正規化へ展開。`String(raw.name || 'Untitled')` は `{}` が truthy なので fallback が働かず、
     **"[object Object]" が一覧カードと詳細ページへそのまま描画されていた** (実測で一覧 3 箇所 /
     詳細 4 箇所)。tech/tags/highlights の `filter(Boolean)` も `{}` を素通りさせチップとして
     同じ文字列を出していた。safeStr / safeStrList を共有ヘルパへ引き上げ、links.label と
     outcome.metrics の label/value にも型を要求。WHY コメント込みで実測 739,399 bytes。
     fatal を出さず視覚 baseline も ADVISORY ゆえ behavior test 以外に捕捉層が無い class。
     738,000 → 739,000 (2026-08-10)。外部 JSON インポートの profile 正規化に型ガードを追加。旧実装の
     `String(v || fallback)` は `[]` / `{}` のような **truthy な非文字列** が `||` を素通りし
     `String([]) === ''` でフィールドを空にしていた (実測: `{"profile":{"email":[]}}` で ContactPage の
     宛先が消え「メールを作成」が宛先の無い `mailto:` を開く / `{"profile":{"name":{}}}` で表示名が
     "[object Object]" になる)。併せて safeUrl が受け取った fallback 引数を欠落時に使っていなかった
     非対称も是正。WHY コメント込みで実測 738,376 bytes。fatal を出さず視覚 baseline も ADVISORY ゆえ
     behavior test 以外に捕捉層が無い class なので、コメントは次の担当への必須情報として温存する。
     737,000 → 738,000 (2026-08-10)。WCAG 1.4.10 (Reflow) の 320px 横あふれを修正。`.app` が column flex に
     なる mobile media query 内で `.main-content` の左右 auto margin が cross 軸 auto margin となり
     `align-self: stretch` が無効化され、fit-content が min-content を下回れず item が viewport より
     広くなっていた (実測 role-split +51px)。`max-width: 100%` の 1 行 + なぜ stretch では直らないかの
     WHY コメントで実測 737,760 bytes。視覚 baseline では原理的に検出できない (screenshot は 1280x720
     clip で当該 media query に到達しない) 欠陥ゆえ、コメントは次の担当への必須情報として温存する。
     735,000 → 737,000 (2026-08-10)。ポモドーロの完了履歴は記録・永続化されているのに **画面のどこにも出ていなかった**
     (export JSON にしか現れない) ため、当日の要約 1 行 (集中セッション N 回 / 合計 M 分) を追加。履歴一覧 UI 全体では
     なく要約に留め過剰追加を避けた。当日境界と休憩除外の集計 + WHY コメント込みで実測 736,368 bytes。
     734,000 → 735,000 (2026-08-10)。タスク 0 件時の説明表示を追加 (TodoPage には空状態メッセージがあるのに task 側だけ
     欠けており、優先度フィルタで 0 件になると 3 列に「0」が並ぶだけでフィルタ由来か本当に空かが判別できなかった)。
     フィルタ由来/真に空で文言を分け解除方法まで示す。WHY コメント込みで実測 734,541 bytes。
     733,000 → 734,000 (2026-08-10)。破壊的操作の確認ガードの非対称是正。プロジェクト 1 件の削除と全リセットは
     confirm を通すのに **スナップショット削除だけ無確認**で、ユーザー唯一の復元点が確認なしに消えていた。
     保存日時を含む文言 (何を失うかが判る) + WHY コメントで実測 733,384 bytes。
     731,000 → 733,000 (2026-08-10)。詳細ページの「← 一覧に戻る」が絞り込み (?q= / ?cat=) を捨てて全件へ戻していた
     実 UX バグの修正 (実測: 1 件に絞って詳細を開き in-page back → 18 件。ブラウザ Back は保持するため同じ意味の操作で
     結果が食い違っていた)。router に直近の一覧ルートを query 込みで保持する単一ソース (_lastListPath /
     getLastListPath) と WHY コメントを追加し実測 732,168 bytes。
     730,000 → 731,000 (2026-08-10)。palette 開閉の scroll-clobber 修正 2 件。(1) closeDrawer に idempotency ガード
     (閉じている drawer を閉じるだけで __lockBodyScroll(false) が scrollTo(0,0) を実行し先頭へ飛んでいた・openDrawer 側
     #297 ガードの対)。(2) close の focus 復元を preventScroll 化 (lastFocused はしばしばページ冒頭の h1)。実測 730,892 bytes。
     728,000 → 729,000 (2026-08-10)。command palette 表示中に背景 (#app) が inert 化されていなかった a11y 非対称の修正
     (実測: drawer=inert true / palette=inert false)。aria-modal だけに頼ると AT の解釈揺れで背景を読み進められ、
     ポインタでも操作できる。drawer の __setAppInert を単一実装として公開・注入し、複製 drift を避けた。実測 729,177 bytes。
     727,000 → 728,000 (2026-08-10)。二重モーダル修正の **逆方向** (palette 表示中に menuBtn で drawer を開く経路。
     topbar は #app の inert 対象外ゆえクリック可能で、実測 visibleModals=2)。openDrawer から closePalette() を
     呼び、どちらの順序でも開くモーダルが常に 1 つになる。late-binding holder 配線と docstring 同期込みで実測 727,381 bytes。
     725,000 → 726,000 (2026-08-10)。**二重モーダル**の実バグ修正。mobile drawer が開いたまま Cmd/Ctrl+K を押すと
     aria-modal="true" の領域が 2 つ同時に有効になり (実測: drawer=open かつ palette=open)、SR にはどちらが現在の
     モーダルか判別できず、Escape 1 回で両方閉じていた (両者の Escape が同じ document keydown で走るため)。
     command-palette の open() で closeDrawer() を呼び「同時に開くのは常に 1 つ」を保証。docstring の依存契約同期 (Check 119a/372) 込みで実測 726,029 bytes。
     723,000 → 725,000 (2026-08-10)。cross-tab 更新が **編集中のテキストと focus を破壊していた** 実バグの修正
     (別タブでタスクを 1 件追加しただけで、こちらのタブの書きかけ notes が巻き戻り activeElement が body へ落ちた
     — #258 の「再描画が focused input を破棄する」class の外部イベント起点版)。state.js に採用延期機構
     (_adopt / _isEditingElement / _deferIfEditing) と WHY コメントを追加し実測 724,858 bytes。延期であって破棄では
     ないため cross-tab 更新自体は blur 時に採用される (e2e で両面を検証)。実バグ修正ゆえラチェット。
     722,000 → 723,000 (2026-08-10)。WebMCP (agentic accessibility) ツールの DOM 抽出が **一度も成功して
     いなかった** 実バグの修正。走査セレクタ `.role-split-item` / `[data-ai-role]` はどちらも querySelectorAll
     自身以外にリポジトリのどこにも存在せず、ツールは説明文で「現在の DOM 状態から抽出」と宣言しながら常に
     静的フォールバックを返していた。js/pages.js splitRow に機械向け安定フック data-ai-role を描画 (data 属性
     ゆえ視覚不変) + 幻セレクタ除去 + params 未指定ガード + WHY コメントで実測 722,410 bytes。約 600 bytes の
     headroom へ最小ラチェット。
     721,000 → 722,000 (2026-08-10)。quiz の装飾絵文字 (章アイコン 🏛️ 等 / ゾーンラベル接頭の 📋 💬 🎯) が
     アクセシビリティツリーへそのまま露出し、SR が全章・全問で「classical building」等の無意味な語を読んでいた
     WCAG 1.1.1 の実測 gap の修正。aria-hidden 属性 5 箇所 + 接頭絵文字を包む span 3 個 + WHY コメントで
     実測 721,415 bytes。描画は不変 (aria-hidden は視覚に影響しない)。約 600 bytes の headroom へ最小ラチェット。
     720,000 → 721,000 (2026-08-09)。UI 入力の maxlength 欠落による silent truncation の修正。保存側は
     LIMITS.<KEY> で slice するのに入力要素に上限が無く、超過分が黙って捨てられていた (notes editor は
     画面にもプレビューにも表示され続けたままリロードで初めて消失が判明する silent data-loss)。4 入力
     (task/todo/notes/ai) へ保存側と同一定数の maxlength + WHY コメントを追加し実測 720,182 bytes。
     コメントは 2 度圧縮した上での実測ゆえ、約 800 bytes の headroom へ最小ラチェット。
     718,000 → 720,000 (2026-08-09)。task/todo のフィルタ変更が **SR に完全に無音**だった a11y 実測 gap
     (WCAG 4.1.3・変更後も通知領域には直前のアクション文言が残り #content 内 live region は 0 個) の修正。
     ui-components に announce() を抽出 (Toast から再利用ゆえ net ほぼ 0) + apps.js に getFilteredTodos /
     announceFilter を追加し両フィルタへ配線。実測 719,517 bytes。コメント圧縮では収まらない実コード追加
     ゆえラチェット (直前の quiz 件数アナウンス増分は圧縮で予算内に収めており無条件ラチェットはしていない)。
     716,000 → 718,000 (2026-08-09)。toast の自動消滅が **フォーカス中の閉じるボタンを削除して focus を
     body へ落としていた** a11y 実バグ (WCAG 2.4.3・実測で activeElement=BODY) の修正 (focus 中は計時を
     止め blur で再開する timer 制御) と WHY コメントで実測 716,681 bytes に到達。コメント圧縮では収まらない
     実コード追加ゆえラチェット (直前の増分はコメント圧縮で予算内に収めており、無条件ラチェットはしていない)。
     714,000 → 716,000 (2026-08-09)。role-split 分担表への ARIA table roles 付与 (div グリッドで
     table 要素を持たず SR に平坦なテキスト列としてしか伝わらなかった WCAG 1.3.1 の是正・属性のみ
     ゆえ render-neutral) と WHY コメントで実測が 714,016 bytes に到達。genuine な a11y 改善ゆえ
     実態 + 約 2,000 bytes の headroom へラチェット。
     ラチェット履歴: 700,000 → 701,000 (2026-07-28)。多数の behavioral bug-fix (URL query cat 正規化・
     relatedProjectIds の String 正規化ほか) とその load-bearing な WHY コメント蓄積で実測が 700,183 bytes
     に到達。巨大ファイル誤コミットでなく genuine な機能/堅牢性の成長ゆえ、実態 + 約 800 bytes の headroom
     へラチェット (Check 120 メッセージの明示指示に従う)。
     701,000 → 702,000 (2026-07-29)。h() DOM builder の boolean 子 skip 実バグ修正 (`cond && h(...)` が
     false 時にリテラル "false" を可視描画していた・TodoPage 空状態条件で todo 存在時に発現) の fix コード +
     WHY コメントで実測が 701,234 bytes に到達。genuine な user-visible bug fix ゆえ実態 + 約 766 bytes の
     headroom へラチェット。
     702,000 → 703,000 (2026-08-05)。pomodoro タイマー表示の a11y 強化 (role="timer" + 人間可読 aria-label
     で SR に「集中 残り 25分00秒」の文脈を与える・従来は素の "25:00" で何のタイマーか不明・WCAG 1.3.1) の
     機能コード + WHY コメントで実測が 702,401 bytes に到達。genuine な accessibility 機能成長ゆえ実態 +
     約 599 bytes の headroom へラチェット。
     703,000 → 704,000 (2026-08-05)。pomodoro モード切替ボタン (集中/短休憩/長休憩) の選択状態 a11y 露出
     (aria-pressed で選択中モードを AT に露出・従来は btn-primary の色=C5 視覚のみで SR には選択不明・
     WCAG 4.1.2 Name/Role/Value) の機能コード + WHY コメントで実測が 703,306 bytes に到達。genuine な
     accessibility 機能成長ゆえ実態 + 約 694 bytes の headroom へラチェット。
     704,000 → 705,000 (2026-08-07)。TODO 項目 (#819) に続き task カンバンの各カード操作要素
     (削除ボタン・優先度 select・移動ボタン ←/→) の accessible name に task.title を suffix し、
     全カード同一名だった状態を項目一意化 (WCAG 4.1.2・SR がどのタスクの操作か区別可能に)。
     機能コード + WHY コメントで実測が 704,365 bytes に到達。genuine な accessibility 機能成長ゆえ
     実態 + 約 635 bytes の headroom へラチェット。
     705,000 → 706,000 (2026-08-07)。#821 に続き ProjectsPage の各カード操作ボタン (デモ・詳細を見る)
     の accessible name に p.name を suffix し、全カード同一名だった状態を一意化 (WCAG 4.1.2・SR が
     どのプロジェクトへ遷移するボタンか区別可能に)。機能コード + WHY コメントで実測が 705,423 bytes に
     到達。genuine な accessibility 機能成長ゆえ実態 + 約 577 bytes の headroom へラチェット。
     706,000 → 707,000 (2026-08-07)。AI アシストの応答完了を assertive aria-live 領域
     (#action-announcement) へアナウンス (WCAG 4.1.3 Status Messages・従来は非同期応答が SR に無通知)。
     機能コード + WHY コメントで実測が 706,154 bytes に到達。genuine な accessibility 機能成長ゆえ
     実態 + 約 846 bytes の headroom へラチェット。
     707,000 → 708,000 (2026-08-08)。store.js mergeProjectsWithDefaults の並べ替え永続化バグ修正
     (settings ↑↓ で default project 同士を並べ替えても reload の normalize round-trip で元の定義順へ
     silent に戻る data-fidelity バグ・incoming 順を defaults 元順より優先する最小 fix) の実装コード +
     load-bearing な WHY コメントで実測が 707,853 bytes に到達。genuine な user-visible bug fix ゆえ
     実態 + 約 147 bytes の headroom へラチェット。
     708,000 → 709,000 (2026-08-08)。ProjectsPage の検索入力を role='search' で ARIA search landmark
     化 (SR ユーザーが landmark ナビで検索領域へ直接ジャンプ可能・WCAG 1.3.1・ARIA APG) の role 属性 +
     WHY コメントで実測が 708,412 bytes に到達。genuine な accessibility 機能成長 (render-neutral) ゆえ
     実態 + 約 588 bytes の headroom へラチェット。
     709,000 → 710,000 (2026-08-08)。ProjectsPage の件数表示 (`合計 N 件`) を role=status + aria-live=
     polite の live region 化 (検索/カテゴリ絞り込みの件数変化を focus 移動なしに SR へアナウンス・
     WCAG 4.1.3 Status Messages・従来は非 0 件の件数変化が silent) の ARIA 属性 + WHY コメントで実測が
     709,313 bytes に到達。genuine な accessibility 機能成長 (render-neutral) ゆえ実態 + 約 687 bytes の
     headroom へラチェット。
     710,000 → 711,000 (2026-08-08)。QuizPage 模範解答フォームの お名前・メールアドレス (submit の JS
     バリデーションで必須) に aria-required='true' を付与 (SR ユーザーに必須状態を事前露出・WCAG 3.3.2
     Labels or Instructions / 4.1.2・従来は送信エラーまで必須不明) の ARIA 属性 + WHY コメントで実測が
     710,022 bytes に到達。genuine な accessibility 機能成長 (render-neutral・native validation 不変) ゆえ
     実態 + 約 978 bytes の headroom へラチェット。
     837000→838000 (2026-08-21): agentic surface の `filter` が **情報を一切運べていなかった**
     実バグの修正 (js/router.js に単一ソース `getFilterString` を新設し、main.js の render パス
     2 箇所のハードコード `''` を置換)。**冗長さを通すためのラチェットではない** —— 追加分の
     コメントは 2 度削り、詳細は配信されない e2e (aio-meta.spec.js 7.1c) 側へ寄せたうえで、
     残る増分が新規関数と呼び出し 2 箇所という機能そのものであることを確認して上げた。
     実測 837,496 bytes → ceiling 838,000。
     838000→838200 (2026-08-21): WCAG 3.3.1 の実バグ修正 —— 検証エラーの marking が
     **送信/追加時にしか付け外しされず**、直した後もフィールドが「不正」のまま残り
     SR 利用者は修正が効いたか判別できなかった。quiz (#1232) と Settings (#1233) の
     2 フォームに入力時の解除を追加。**冗長さを通すためのラチェットではない** ——
     コメントは各 file で削り、詳細は配信されない e2e 側へ寄せたうえで、
     残る増分が解除処理そのものであることを確認して上げた (コメントを全部消しても
     収まらない = 超過はコードの分)。実測 838,128 bytes → ceiling 838,200。
     838200→838500 (2026-08-21): quiz 検索欄の silent truncation 修正 (#1234)。store.js の
     normalize が `quizSearch` を `LIMITS.QUIZ_SEARCH` で slice するのに maxlength が無く、
     超過分は入力欄にも結果にも出たまま **reload で初めて消えていた** (実測: 260 → 200 文字)。
     単一ソースを保つため `CONSTANTS` を factory へ注入した分も含む。コメントは削り済みで、
     全部消しても収まらない = 超過は修正コードの分。
     **累積の注意 (2026-08-21 の 1 セッション)**: 837,000 → 838,500 (+1,500 bytes)。内訳は
     agentic filter の単一ソース化 / aria-invalid の入力時解除 2 件 / 本件で、いずれも
     実測に基づくバグ修正。**次に上げるときはこの累積を見て、機能追加が続いているのか
     runaway なのかを判断すること** (連続ラチェットは予算の形骸化につながる)。

     838500→838600 (2026-08-21・**同セッション 4 度目**): タスク移動ボタンの矢印を装飾化する
     `<span aria-hidden="true">` 2 つ分 = **22 bytes** の超過。**コメントを完全に除去しても
     収まらない**ことを確認済み (超過はマークアップそのもの)。詳細な WHY は配信されない
     e2e (apps-task.spec.js) 側に置いた。
     **累積 (2026-08-21 の 1 セッション): 837,000 → 838,600 = +1,600 bytes。**
     内訳は agentic filter の単一ソース化 / aria-invalid の入力時解除 2 件 / quiz maxlength /
     本件で、**すべて実測に基づくバグ修正か a11y 整合**であり機能追加ではない。
     4 度目なので改めて記す —— **次に上げる者はこの累積を見て、まだ「修正の積み上げ」なのか
     runaway なのかを判断すること。** 判断できないなら上げずに削る方を先に試すこと。

     **838600→715000 (2026-08-21・初のラチェットダウン)**: 2 つの変更をセットで行った。
     (1) quiz の問題集データ 4 ファイル (計 130,595 bytes) を **動的 import へ移した**。
         従来は main.js が静的 import し modulepreload まで宣言していたため、**quiz を一度も
         開かない訪問者も毎回 4 ファイルすべてを高優先度で取得**していた (実測: home 表示だけで
         4 件 fetch → 修正後は 0 件、quiz を開くと該当 1 件のみ)。
     (2) **Check 120 が測る対象をクリティカルパスへ是正**した。宣言された目的は「実 download /
         parse 負荷の保護」なのに、実装は**ディスク上の全 shipped ファイル**を足しており、
         遅延化しても数字が減らなかった (むしろ loader の分だけ増えた)。それでは「上げるか
         削るか」の判断材料にならない。main.js が静的 import するモジュールだけを数える
         (除外集合はハードコードせず main.js から導出＝次の遅延化にも自動追従)。
     実測 **840,932 → 710,337 bytes (−15.5%)**。ceiling は 715,000 (headroom 約 4,700)。
     これで本セッションの 4 回のラチェットアップ (837,000 → 838,600) は帳消しどころか
     **元より 12 万バイト以上軽い**状態になった。**次に上げたくなったら、まず
     「それは本当にクリティカルパスに要るのか」を問うこと。**
-->

**閉じた記録の byte の advisory（2026-11-30）**: `LICENSES/ACD-1.0.review-readings-6.md` は閉じた採掘の記録（新しい節は readings-8 へ・ここは置き換えの訂正だけ）なので、byte の advisory を 140000 → 183000（いまの 181,152 の 1% 弱の余り —— 置き換えの訂正で数十バイトは動くので、行の閉じた記録 #4438・#4455 のように「いまの値ちょうど」にはしない）。ceiling 200000 は変えない。

**同じ file の advisory の引き上げ（2026-12-05）**: 別の AI の訂正の束（#7819・#7842・7877〜7888 の 10 本）と、採掘が戻した有利の読みで、181,434 → 183,337 バイト（置き換えだけ・新しい節は入っていない）になり、183000 の advisory が鳴った。統合の判断（合議は要らない・11-30 と同じ注の形）で、いまの大きさの 1% 強の余り（185500）に置いた。ceiling 200000 は変えない。**ceiling までの余りは約 16,700 バイトで、この束の伸び方（1 本あたり約 190 バイト）なら訂正あと約 85 本分である。** 近づいたら、ceiling を上げるか file を分けるかを合議にかける（readings.md の 311000 の注と同じ段取り）。 **2026-12-06 の引き上げ**: 別の AI の訂正 20 本の束（7970〜8000）で 183,337 → 186,298 バイト（置き換えだけ）になり、185500 が鳴った。同じ注の形で 188500 に置いた。ceiling までの余りは約 13,700 バイト（訂正あと約 70 本分）。

**法域の読みの byte の登録（2026-12-02）**: `LICENSES/ACD-1.0.jurisdictions.md` は jurisdictions の冊の 2 本目の束の B の直し（別の AI の訂正の横に、消えた逐語・限界の記録・以前の読みを無改変で戻した 41 本分）で 260,891 バイト / 798 行・1 行の平均 327 バイトになり、Check 495c の登録の線（10 万バイト・平均 300）を越えたので登録した。advisory は 270000（いまの値の約 3.5% の余り）、ceiling は 320000。越えたら上げず、§9a と同じように国ごとの節（カナダ §8a・オーストラリア §9 など）を別の file へ分ける。

**法源の 2 冊目の byte の登録（2026-12-20）**: `LICENSES/ACD-1.0.jurisdictions-sources-2.md` は 142 行で 97,223 バイト（main・1 行の平均 685 バイト・`wc -lc`）になり、採掘の #9307（§9q・§9h の写しと補いの印）で 99,185 バイトになる。次の印で Check 495c の登録の線（10 万バイト・平均 300）を越えるので、越える前に登録した（採掘の知らせ・ドシエ）。advisory は 160000・ceiling は 200000（`ACD-1.0.review-readings-10.md` と同じ値・統合の答え）。行の予算（400）には遠いので、byte の advisory が鳴ったら上げず、末尾の節から 3 冊目へ分ける。

**束 L の台帳の byte の登録（2026-12-05・ドシエ）**: `LICENSES/ACD-1.6-LEGAL-HOLES.md`（議題 81 の台帳）は 64 行の表で、1 行に隙・発見元・一次の法源の逐語・案・状態を持つので 1 行の平均が約 1,000 バイトになり、101,351 バイト / 98 行で Check 495c の登録の床（10 万バイト）を越えた。行数（Check 454）より先に byte で大きくなる冊。advisory を 160000（いまの約 1.6 倍・新しい行と写しの結びで 1 便 5〜10 KB 伸びるので 6〜10 便で鳴る）、ceiling を 250000 にした。advisory が鳴ったら、「閉じた」と「残る」の行を別の冊（`ACD-1.6-LEGAL-HOLES-CLOSED.md` の形）へ移し、開いている行だけをこの冊に残す —— Check 504 の数えの対象の冊の一覧も同じ PR で直す（安全網の規律 (8)）。

**続きの冊の byte の登録（2026-12-07・ドシエ）**: `LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED.md` は閉じた行だけの冊で、行が閉じるたびに本冊から移るので増えるのが設計（2026-12-06 の 13 行 → 議題 90・94・95 の採用で 36 行・62,264 バイト）。advisory を 60,000 → 100,000、hard を 120,000 → 160,000 に置き直した。黙らせるためでなく、本冊（開いている・残る）が縮む分を受ける器の大きさで、hard の手前で閉じた行を年ごとや束ごとの冊へ分ける。

**4 冊に分けた登録（2026-12-13・ドシエ）**: 本冊が 192,550 バイトで advisory（160,000）を越え、その約 150 KB が状態「残る」の行（政策で残す・語で閉じない）だったので、残る 42 行を `LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md`（151,555 バイト）へ、閉じた冊の LH-61 以上の 40 行を `LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED-2.md`（73,179 バイト・495c の登録の床の下）へ、行の本文を変えずに移した。本冊は 42,735 バイト、閉じた冊は 73,168 バイトになる。REMAINING の advisory 200,000・hard 250,000 は、残る行が議題の政策の票と写しの到着で増える器の大きさ（いまの 1 行の平均は約 3,600 バイト —— 法源の逐語と当て直しの記録を持つため）。

**閉じた冊の続きの登録（2026-12-14・ドシエ）**: `LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED-2.md`（LH-61 からの閉じた行）は、議題 113〜117 で行が閉じるたびに本冊から移り、102,017 バイトで 495c の登録の床（10 万バイト）を越えた。advisory 140,000・hard 200,000 —— 閉じた行は当て直しの記録を足して 1 行あたり約 1,500 バイトで増えるので、hard の手前で番号の範囲で CLOSED-3 へ分ける（置き場所の照らし 504 は冊の順に範囲が重ならないことだけを見る）。

**採掘の記録の byte の登録（2026-12-04）**: `LICENSES/ACD-1.0.review-readings-8.md` は採掘の新しい節の置き場（§1.511〜）で、§1.527（授権した者と別の取り決めの下の寄与）を足して 101,813 バイト / 336 行・1 行の平均 303 バイトになり、Check 495c の登録の床（10 万バイト・平均 300 バイト）を越えた。表の行と長い引用で 1 行が長い冊なので、行数（Check 454 の 800 行）より先に byte で大きくなる。advisory を 160000（いまの約 1.6 倍・1 節が 5〜8 KB なので 10 節ほどで鳴る）、ceiling を 200000 にした。advisory が鳴ったら新しい節は readings-9 へ移し、この冊は置き換えの訂正だけにする（readings-6・-7 と同じ扱い）。**2026-12-04 に鳴った**（§1.533・§1.534 と別の AI の訂正の束で 161,639 バイト）ので、節 1.535 からは readings-9 に置く。既存の節は 7 つの写しの mirror が readings-8 §1.533・§1.534 を名指しているので動かさず、advisory を 166000（いまの値の約 2.7% の余り・置き換えの訂正だけで伸びる分）へ上げた。ceiling は 200000 のまま。

**閉じた採掘の記録の byte の登録（2026-12-04）**: `LICENSES/ACD-1.0.review-readings.md` は閉じた採掘の記録（新しい節は readings-8 へ・ここは置き換えの訂正だけ）で、別の AI の訂正の束（#7445）と、採掘の §8.3 の訂正の注で 297,830 バイト / 992 行・1 行の平均 300.2 バイトになり、Check 495c の登録の床（10 万バイト・平均 300 バイト）を越えた。readings-6 と同じく、advisory をいまの大きさの 1% 強の余り（301000）に置き、置き換えの訂正で伸びたら鳴るようにした。ceiling は 330000。

**同じ file の advisory の引き上げ（2026-12-05）**: 別の AI の訂正 44 本（#7625〜#7670 の readings 分）と、採掘が戻した有利・不利の読み 10 か所の束で、300,502 → 307,803 バイト（992 行のまま・置き換えだけ）になり、301000 の advisory が鳴った。鳴ったのは、置き換えの訂正が 1 本あたり約 166 バイト伸ばすからである。新しい節は入っていない。advisory を同じ形（いまの大きさの 1% 強の余り）で 311000 に置いた。**ceiling（330000）までの余りは約 22,000 バイトで、同じ伸び方なら訂正あと約 130 本分である。** そこに近づいたら、ceiling を上げるか file を分けるかを、合議にかける（分けるなら、この本文を見ている Check の対象の一覧を先に確かめる）。

**1.6 の変更の記録の byte の登録（2026-12-05）**: `LICENSES/ACD-1.6-CHANGELIST.md` は 1.4 → 1.6 草案の変更の記録と合議の記録（議題 68〜）で、議題 83・87 の行を足して 102,113 バイト / 225 行・1 行の平均 453 バイトになり、Check 495c の登録の床（10 万バイト・平均 300 バイト）を越えた。合議の 1 行が 3〜5 KB ある冊なので、行数より先に byte で大きくなる。1.5 の記録（`ACD-1.5-CHANGELIST.md`・-2・-3）と同じ advisory 140000・ceiling 200000 にした —— 1.5 は advisory が鳴ったところで合議の記録を次の冊へ移した（無改変）ので、同じ扱いにする。**確定の日の跳ね**: 確定で草案のヘッダと変更の一覧が付録として逐語で入る（2026-12-05 の予行で 211 → 849 行・増える 638 行は 80 桁なので上限 約 52 KB）。確定の前に advisory の手前で冊を分けておけば、確定の日も ceiling の内に収まる。

**1.6 の合議の記録の 2 冊目の byte の登録（2026-12-09）**: 1 冊目の合議の記録の冊が 145,219 バイトで advisory（140,000）を三たび越えたので、2026-12-06〜08 の決定の 9 行（35,510 バイト）を 1 字も変えずに `LICENSES/ACD-1.6-CHANGELIST-2.md` の 3 つ目の節へ移した。2 冊目は 116,495 バイト / 65 行・1 行の平均約 1,800 バイトになり、Check 495c の登録の床（10 万バイト）を越えたので、1 冊目と同じ advisory 140,000 / ceiling 200,000 で登録する。1 冊目は 115,649 バイトに戻った。

**1.6 の合議の記録の 3 冊目の byte の登録（2026-12-17）**: 1 冊目が議題 125 の決定の行で 167,182 バイトになり、決定の行は平均 4 KB で advisory（140,000）を一行ごとに鳴らし直すので、合議の記録の決定の行（議題 117〜125 の 8 行・31,746 バイト）を 1 字も変えずに `LICENSES/ACD-1.6-CHANGELIST-3.md` の表の末へ移し、以後の決定の行も 3 冊目へ足すことにした（統合の同意）。3 冊目は 101,388 バイト / 35 行になり Check 495c の登録の床（10 万バイト）を越えたので、1・2 冊目と同じ advisory 140,000 / ceiling 200,000 で登録する。1 冊目は 135,743 バイトで、以後は主表の追随でしか育たない。3 冊目が advisory に近づいたら 4 冊目を切る（同じ型）。 **4 冊目（2026-12-17・議題 130 の前）**: 3 冊目が議題 129 の決定の行で 143,095 バイトになり advisory（140,000）を越えたので、決定の行の議題 117〜129 の 13 行（61,289 バイト）を 1 字も変えずに `LICENSES/ACD-1.6-CHANGELIST-4.md` へ移し、以後の決定の行も 4 冊目へ足すことにした（統合の依頼・予算を上げて黙らせない）。3 冊目は 82,105 バイト（議題 104〜116 と頭の節「束 L」）、4 冊目は 62,569 バイトで、どちらも Check 495c の登録の床（10 万バイト）の下にある。3 冊目の行（140,000 / 200,000）は残す（束 L の表がまだ育つ）。4 冊目は床を越えたら同じ 140,000 / 200,000 で登録する。 **4 冊目の登録（2026-12-21）**: 議題 133〜140 の決定の行（PR 9316）で 4 冊目が 105,279 バイト / 42 行になり床を越えたので、上の取り決めどおり 140,000 / 200,000 で登録した（予算を上げたのではなく登録漏れの是正）。4 冊目が advisory に近づいたら 5 冊目を切る（同じ型）。

**採掘の記録の byte の登録（2026-12-17）**: `LICENSES/ACD-1.0.review-readings-9.md` は採掘の新しい節の置き場（§1.535〜）で、§1.547（census の順位表の点 3 の 48 通）を足して 100,800 バイト / 294 行・1 行の平均約 343 バイトになり、Check 495c の登録の床（10 万バイト・平均 300 バイト）を越えた。readings-8 と同じく表の行と長い引用で 1 行が長い冊なので、行数（Check 454 の 800 行）より先に byte で大きくなる。advisory を 160000（1 節が 5〜10 KB なので 6〜10 節ほどで鳴る）、ceiling を 200000 にした。advisory が鳴ったら新しい節は readings-10 へ移し、この冊は置き換えの訂正だけにする（readings-6・-7・-8 と同じ扱い）。

**採掘の記録の byte の登録（2026-12-19）**: `LICENSES/ACD-1.0.review-readings-10.md` は採掘の新しい節の置き場（§1.551〜）で、§1.560（CC0 の steward の法務責任者の 2 通と、§1.463 の母集団の残りを全数に当てた結果）を足して 111,271 バイト / 350 行・1 行の平均約 318 バイトになり、Check 495c の登録の床（10 万バイト・平均 300 バイト）を越えた。readings-9 と同じく表の行と長い引用で 1 行が長い冊なので、advisory を 160000、ceiling を 200000 にした。advisory が鳴ったら新しい節は readings-11 へ移し、この冊は置き換えの訂正だけにする（readings-6・-7・-8・-9 と同じ扱い）。

**閉じた記録の byte の advisory（2026-12-22）**: `LICENSES/ACD-1.0.review-readings-10.md` は §1.566 を足して 167,215 バイトになり advisory（160000）を越えたので、新しい節は `ACD-1.0.review-readings-11.md`（§1.569〜）へ移し、この冊は閉じた採掘の記録（置き換えの訂正だけ）にした。readings-6・readings・readings-8 と同じく、byte の advisory をいまの大きさ（11 冊目への行を足して 167,588）の 1% 強の余り（169500）に置き、閉じた冊に節を足したら鳴るようにした（教訓 (8) の例外: 閉じた file では「伸びた」が誤って足した印）。ceiling 200000 は変えない。

<!-- BYTE-BUDGET-DATA
CLAUDE.md | 60000 | 80000
.claude/CLAUDE.md | 20000 | 30000
LICENSES/ACD-1.0.against.md | 600000 | 1000000
LICENSES/ACD-1.0.against-2.md | 800000 | 1000000
LICENSES/ACD-1.0.errata.md | 160000 | 250000
LICENSES/ACD-1.0.errata-2.md | 160000 | 250000
LICENSES/ACD-1.4-CHANGELIST.md | 247000 | 300000
LICENSES/ACD-1.5-CHANGELIST.md | 140000 | 200000
LICENSES/ACD-1.5-CHANGELIST-2.md | 140000 | 200000
LICENSES/ACD-1.5-CHANGELIST-3.md | 140000 | 200000
LICENSES/ACD-1.6-CHANGELIST.md | 140000 | 200000
LICENSES/ACD-1.6-CHANGELIST-2.md | 140000 | 200000
LICENSES/ACD-1.6-CHANGELIST-3.md | 140000 | 200000
LICENSES/ACD-1.6-CHANGELIST-4.md | 140000 | 200000
LICENSES/ACD-1.4.clause-reference.md | 190000 | 200000
LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md | 330000 | 450000
LICENSES/ACD-1.4-UNIQUE-READING.md | 130000 | 200000
LICENSES/ACD-1.6-UNIQUE-READING.md | 160000 | 200000
LICENSES/ACD-1.5-CLARITY-TRIAL.md | 130000 | 200000
LICENSES/AS-OF.md | 130000 | 200000
LICENSES/OSI-EVENTS-2026-10.md | 130000 | 200000
LICENSES/OSI-EVENTS-2026-12.md | 130000 | 200000
LICENSES/SUBMISSION-MATERIALS.md | 120000 | 160000
LICENSES/ACD-1.0.review-readings-6.md | 188500 | 200000
LICENSES/ACD-1.0.review-readings.md | 311000 | 330000
LICENSES/ACD-1.0.review-readings-8.md | 166000 | 200000
LICENSES/ACD-1.0.review-readings-9.md | 160000 | 200000
LICENSES/ACD-1.0.review-readings-10.md | 169500 | 200000
LICENSES/ACD-1.6-LEGAL-HOLES.md | 160000 | 250000
LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED.md | 100000 | 160000
LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md | 200000 | 250000
LICENSES/ACD-1.6-LEGAL-HOLES-CLOSED-2.md | 140000 | 200000
LICENSES/ACD-1.0.jurisdictions.md | 270000 | 320000
LICENSES/ACD-1.0.jurisdictions-2.md | 180000 | 240000
LICENSES/ACD-1.0.jurisdictions-3.md | 180000 | 240000
LICENSES/ACD-1.0.jurisdictions-sources-2.md | 160000 | 200000
LICENSES/ACD-OSI-BOTTLENECKS.md | 200000 | 280000
docs/architecture/check-repository-consistency-map.md | 380000 | 500000
docs/architecture/check-repository-consistency-map-2.md | 300000 | 500000
docs/session-records/CLAUDE-handoff-archive.md | 450000 | 500000
docs/session-records/runbook-check-history.md | 240000 | 300000
-->
<!-- 行数で見えない肥大のバイト数の上限 (Check 495・BLOCKING)。各行は `<path> | <advisory> | <ceiling>`。
     Check 365 は行数を見るので、1 項目を 1 行で書く file は上限に近づかないまま伸びる。2026-11-07 に
     CLAUDE.md が 269 行で 443 KB、runbook §9 の 1 つのセルが 222 KB になっているのを実測した。
     CLAUDE.md は全 session と全 subagent が毎回読むので、ここが開始費用の上限になる (2026-11-08 に
     §7 を移して 47 KB になったので締めた)。archive は毎回は読まれないが、1 つの file が無制限に伸びると
     grep 以外で読めなくなるので、上限を超えたら 2 つ目の file を起こす (AI2AI-archive と同じ形)。
     超えたら上限を上げるのではなく、古い記録を別の file へ移す。-->

<!-- JS-LEAF-CEILING 1000 -->
<!-- shipped JS *ロジック* leaf module (`js/*.js`) の行数ハード上限 (Check 363・BLOCKING)。
     owner 受諾の「1,000 行を肥大化の目安とし『生じないように』する」規律 (memory
     feedback_bloat_1000_line_threshold) を、advisory ではなく BLOCKING gate として機械強制する層。
     Check 52 (BUDGET-DATA) が per-file の loose な advisory 予算で「緩やかに観測」するのに対し、本 marker は
     「どの js/*.js ロジック leaf も owner のしきい値を越えたら merge をブロックする」ハード床であり、
     両者は Check 60 と同型の二層設計 (advisory 早期警告層 + BLOCKING ハードゲート層) を成す。
     スコープは `js/*.js` (非再帰) の *ロジック* leaf のみ。除外:
       - `js/quiz/*.js` = 純データ (quiz 設問)。設問追加は「価値ある成長」ゆえハード上限で止めない (Check 52 advisory で観測)。
       - main.js = 保護 kernel (js/ 直下でない・Check 43 / strong-advisory で別途保護)。
     この上限は各 advisory 予算 (§4) より上に置く: advisory は「ここから増やすな」の早期信号、本 ceiling は
     「owner のしきい値を越えた = 分割してから merge せよ」の最終防衛線。正当な理由で恒久的に越えるべき
     ロジック leaf が生じた場合のみ、rationale を本 marker に添えて引き上げる（判断は AI が行い、理由を残す。承認ゲートではない）。-->

<!-- BUDGET-DATA
# path | budget(lines, or '-' for no ceiling) | kind
main.js | 1500 | strong-advisory
js/ai-knowhow-page.js | 450 | advisory
js/ai-page.js | 300 | advisory
js/aidk-rails.js | 550 | advisory
js/apps.js | 950 | advisory
js/brand.js | 120 | advisory
js/command-palette.js | 300 | advisory
js/components.js | 600 | advisory
js/constants.js | 150 | advisory
js/fatal-overlay.js | 300 | advisory
js/hiring-risk-page.js | 550 | advisory
js/home-page.js | 450 | advisory
js/identity.js | 80 | advisory
js/meta-management.js | 280 | advisory
js/mobile-drawer.js | 280 | advisory
js/ui-components.js | 400 | advisory
js/pomodoro-page.js | 400 | advisory
js/project-detail-page.js | 300 | advisory
js/projects-page.js | 300 | advisory
js/router.js | 250 | advisory
js/page-meta.js | 120 | advisory
js/pages.js | 400 | advisory
js/perf-guards.js | 250 | advisory
js/pure-utils.js | 400 | advisory
js/quiz-renderer.js | 450 | advisory
js/settings-io.js | 400 | advisory
js/settings-page.js | 800 | advisory
js/state.js | 320 | advisory
js/storage.js | 120 | advisory
js/store.js | 750 | advisory
js/theme.js | 120 | advisory
js/quiz/aws-quiz-data.js | 900 | advisory
js/quiz/pm-quiz-data.js | 350 | advisory
js/quiz/quality-quiz-data.js | 350 | advisory
js/quiz/architecture-quiz-data.js | 250 | advisory
style.css | 2500 | advisory
.github/scripts/check_repository_consistency.py | 950 | advisory
.github/scripts/measure_clause_overlap.py | 950 | advisory
.github/scripts/checks_behavioral.py | 950 | advisory
.github/scripts/checks_ci_verify.py | 975 | advisory
.github/scripts/checks_governance_sync.py | 950 | advisory
.github/scripts/verify_dossier_quotations.py | 975 | advisory
.github/scripts/checks_license_dossier.py | 800 | advisory
.github/scripts/checks_license_draft.py | 900 | advisory
.github/scripts/prepare_version_freeze.py | 900 | advisory
.github/scripts/find_stale_absence.py | 900 | advisory
.github/scripts/pdf_text.py | 950 | advisory
.github/scripts/checks_license_quotation.py | 500 | advisory
.github/scripts/checks_license_references.py | 650 | advisory
.github/scripts/checks_license_entry.py | 600 | advisory
.github/scripts/checks_license_self_reporting.py | 875 | advisory
LICENSES/ACD-1.0.comparison.md | 900 | advisory
LICENSES/REASONS-1.0-TO-1.4.md | 900 | advisory
LICENSES/ACD-1.0.review-precedents.md | 900 | advisory
LICENSES/ACD-1.0.review-outcomes.md | 700 | advisory
LICENSES/THREAD-CANDIDATES.txt | 950 | advisory
LICENSES/READ-THREADS.txt | 980 | advisory
LICENSES/READ-THREADS-2010.txt | 980 | advisory
LICENSES/THREAD-CANDIDATES-2010.txt | 980 | advisory
LICENSES/READ-THREADS-LOG.md | 950 | advisory
LICENSES/READ-THREADS-LOG-2026-11-15.md | 950 | advisory
LICENSES/ACD-1.0.review-doctrine.md | 808 | advisory
LICENSES/ACD-1.1-SELF-AUDIT.md | 900 | advisory
LICENSES/ACD-1.1-SELF-AUDIT-2.md | 700 | advisory
LICENSES/ACD-1.0.review-responses-clauses.md | 900 | advisory
LICENSES/ACD-1.0.review-responses-clauses-2.md | 900 | advisory
LICENSES/ACD-1.0.review-responses-boilerplate.md | 700 | advisory
LICENSES/ACD-1.0.review-corpus.md | 900 | advisory
LICENSES/ACD-1.0.review-rules.md | 700 | advisory
LICENSES/BLIND-SPOTS.md | 900 | advisory
LICENSES/BLIND-SPOTS-LOG.md | 900 | advisory
LICENSES/ACD-1.0.board-decisions.md | 753 | advisory
LICENSES/ACD-OSI-BOTTLENECKS.md | 700 | advisory
LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md | 800 | advisory
LICENSES/PEER-REVIEW-WATCH.md | 950 | advisory
LICENSES/rounds/README.md | 900 | advisory
LICENSES/rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt | 900 | advisory
LICENSES/rounds/2026-12-license-review-mitncr-1-0-submission-observed.txt | 850 | advisory
LICENSES/rounds/2026-01-license-review-project-tick-v2-chestek-30-days-hard-no-observed.txt | 995 | advisory
LICENSES/rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt | 985 | advisory
LICENSES/AUDIT-LEDGER.md | 900 | advisory
LICENSES/AUDIT-LEDGER-ARCHIVE.md | 900 | advisory
LICENSES/ACD-1.4-CLARITY-TRIAL.md | 900 | advisory
LICENSES/ACD-1.4-SECOND-CLARITY-TRIAL.md | 997 | advisory
LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md | 950 | advisory
LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md | 950 | advisory
LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md | 950 | advisory
LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md | 982 | advisory
LICENSES/ACD-1.4-CLOSED-CLARITY-TRIAL.md | 900 | advisory
LICENSES/ACD-1.4-UNIQUE-READING.md | 900 | advisory
LICENSES/ACD-1.4-ADVERSARIAL-TRIAGE.md | 400 | advisory
LICENSES/ACD-1.0.reviewer-positions.md | 900 | advisory
LICENSES/ACD-1.0.jurisdictions.md | 900 | advisory
LICENSES/ACD-1.0.jurisdictions-sources.md | 400 | advisory
LICENSES/ACD-1.0.jurisdictions-sources-2.md | 400 | advisory
LICENSES/ACD-1.0.gap-measurements.md | 900 | advisory
LICENSES/ACD-1.0.review-readings.md | 992 | advisory
LICENSES/ACD-1.0.review-readings-2.md | 950 | advisory
LICENSES/ACD-1.0.review-readings-7.md | 900 | advisory
LICENSES/QUESTIONS-FOR-COUNSEL.md | 900 | advisory
LICENSES/FAQ.md | 900 | advisory
LICENSES/ACD-1.0.review-labels.md | 500 | advisory
LICENSES/ACD-1.0.objection-map.md | 300 | advisory
LICENSES/ACD-1.0.submission.md | 700 | advisory
LICENSES/ACD-1.0.submission-reference.md | 900 | advisory
LICENSES/ACD-1.1-CHANGELIST.md | 900 | advisory
LICENSES/ACD-1.4-CHANGELIST.md | 900 | advisory
LICENSES/ACD-1.6-CHANGELIST.md | 900 | advisory
LICENSES/CHANGES-ACD-1.6.txt | 900 | advisory
LICENSES/CHANGES-ACD-1.6-FROM-1.5.txt | 950 | advisory
LICENSES/CHANGES-ACD-1.6-ITEMS-1.5.txt | 400 | advisory
LICENSES/CHANGES-ACD-1.6-ITEMS-1.6.txt | 500 | advisory
LICENSES/ACD-1.4-DRAFT.txt | 900 | advisory
LICENSES/ACD-1.3.txt | 900 | advisory
LICENSES/ACD-1.3-DRAFT.txt | 900 | advisory
LICENSES/ACD-1.2.txt | 900 | advisory
LICENSES/ACD-1.2-DRAFT.txt | 900 | advisory
LICENSES/ACD-1.0.review-responses.md | 900 | advisory
.github/scripts/checks_shipped_hygiene.py | 950 | advisory
.github/scripts/checks_seo_meta.py | 950 | advisory
.github/scripts/checks_aio_config.py | 950 | advisory
.github/scripts/checks_license_surfaces.py | 900 | advisory
.github/scripts/checks_license_submission.py | 900 | advisory
docs/session-records/AI2AI-archive-old.md | 900 | advisory
.github/scripts/mutation_samples.py | 975 | advisory
.github/scripts/mutation_samples_archive.py | 950 | advisory
.github/scripts/mutation_samples_archive2.py | 950 | advisory
.github/scripts/mutation_samples_archive3.py | 950 | advisory
.github/scripts/mutation_samples_archive4.py | 950 | advisory
.github/scripts/mutation_samples_archive5.py | 950 | advisory
.github/scripts/mutation_samples_archive6.py | 950 | advisory
.github/scripts/mutation_samples_archive7.py | 950 | advisory
.github/scripts/mutation_samples_archive8.py | 950 | advisory
.github/scripts/safe_merge.py | 900 | advisory
.github/scripts/mutation_samples_e2e_archive.py | 950 | advisory
.github/scripts/mutation_samples_e2e_archive2.py | 950 | advisory
.github/scripts/mutation_samples_e2e_archive3.py | 950 | advisory
.github/scripts/mutation_samples_common.py | 110 | advisory
.github/scripts/_lib_io.py | 450 | advisory
.github/scripts/_lib_dossier.py | 975 | advisory
.github/scripts/_lib_draft_counts.py | 850 | advisory
.github/scripts/census_decision_statements.py | 950 | advisory
.github/scripts/scan_draft_ambiguity.py | 875 | advisory
index.html | - | protected
llms-full.txt | - | protected
AI2AI.md | - | protected
docs/session-records/AI2AI-archive.md | - | archive-growth-ok
ChatGPT2ChatGPT.md | - | archive-growth-ok
# e2e spec は Check 365 の 1,000 行 BLOCKING 上限だけが効いており、超過するまで一切の予告が
# 無かった (2026-08-09 に apps-settings.spec.js で 2 度連続 BLOCKING を踏み、apps-task.spec.js は
# 上限まで残り 28 行だった)。900 行の advisory を敷き、BLOCKING の前に Check 52 が警告する二層に
# する (Check 398 で advisory 本文が読めるようになったため警告が実際に届く)。
e2e/a11y-axe.spec.js | 900 | advisory
e2e/a11y-best-practice.spec.js | 900 | advisory
e2e/a11y-contrast.spec.js | 900 | advisory
e2e/a11y-lang-of-parts.spec.js | 900 | advisory
e2e/aio-license.spec.js | 900 | advisory
e2e/aio-agentic-state.spec.js | 900 | advisory
e2e/aio-meta.spec.js | 900 | advisory
e2e/apps-ai-notes.spec.js | 900 | advisory
e2e/apps-pomodoro-cross-app.spec.js | 900 | advisory
e2e/apps-pomodoro.spec.js | 900 | advisory
e2e/apps-settings-import-shape.spec.js | 900 | advisory
e2e/apps-settings-ingestion.spec.js | 900 | advisory
e2e/apps-settings-snapshot.spec.js | 900 | advisory
e2e/apps-settings-io.spec.js | 900 | advisory
e2e/apps-settings.spec.js | 900 | advisory
e2e/projects-visibility.spec.js | 900 | advisory
e2e/apps-task.spec.js | 900 | advisory
e2e/apps-input-contract.spec.js | 900 | advisory
e2e/apps-todo.spec.js | 900 | advisory
e2e/toast.spec.js | 900 | advisory
e2e/command-palette.spec.js | 900 | advisory
e2e/drawer.spec.js | 900 | advisory
e2e/fatal.spec.js | 900 | advisory
e2e/focus-regression.spec.js | 900 | advisory
e2e/navigation-a11y.spec.js | 900 | advisory
e2e/reflow.spec.js | 900 | advisory
e2e/reduced-motion.spec.js | 300 | advisory
e2e/print.spec.js | 900 | advisory
e2e/portfolio.spec.js | 900 | advisory
e2e/projects.spec.js | 900 | advisory
e2e/projects-roundtrip.spec.js | 300 | advisory
e2e/quiz-lazy-load.spec.js | 900 | advisory
e2e/quiz.spec.js | 900 | advisory
e2e/resilience.spec.js | 900 | advisory
e2e/security-proxy.spec.js | 900 | advisory
e2e/static-pages.spec.js | 900 | advisory
e2e/theme-sw.spec.js | 900 | advisory
docs/architecture/check-repository-consistency-map.md | 900 | advisory
docs/architecture/file-size-budget.md | 900 | advisory
-->

---

## 5. この予算の射程と限界（honesty）

本予算は **行数のみ** を観測する。行数は肥大化の代理指標（proxy）であって、複雑度そのものではない。500 行の高凝集なデータ定義と、500 行の絡み合った制御フローは、保守性の観点ではまったく異なるが、行数予算は両者を区別しない。したがって本予算は「肥大化の早期警戒」には有効だが、「分割すべきか否か」の最終判断を代替するものではない。最終判断は、`main-js-extraction-map.md` の危険度別ゲート（§3.5）と、オーナーの設計判断が支配する。

また、本予算は静的な行数を見るだけで、ファイルの**役割**は見ない。役割の分類（protected / archive-growth-ok など）は人間が §4 に明示的に与えるものであり、Check 52 が自動推論するわけではない。新しいファイルが追加され、それが抑制対象になるべきなら、このファイルの §2 と §4 に明示的に追記する必要がある（追記を忘れても Check 52 は既存行のみを見るため沈黙する＝この点は将来、必要なら「shipped 主要ファイルが BUDGET-DATA に登録されているか」を検査する拡張で機械強制しうるが、本 increment では過剰と判断し見送った）。

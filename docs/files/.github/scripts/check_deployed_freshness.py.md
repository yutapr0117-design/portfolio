---
file: .github/scripts/check_deployed_freshness.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-29
canonical-ref: .github/workflows/aio-monitoring.yml / .github/scripts/generate_status.py / docs/architecture/check-repository-consistency-map.md
---

# .github/scripts/check_deployed_freshness.py

## What

公開サイト（GitHub Pages）が**リポジトリと同じ版を配信しているか**、そして**宣言している資産が
実際に配信されているか**を検証するスクリプト。2 つのパスから成る。

1. **版数の一致**: `main.js` の `SITE_CONFIG.VERSION` / `LAST_UPDATED` と、公開 `index.html` の
   `<meta name="ai:version">` / `<meta name="ai:last-modified">` を比較。
2. **資産の到達性**: 公開 `index.html` が宣言している同一オリジンの参照（`href` / `src` / 絶対 URL の
   `meta content`）と、`.well-known/` 配下の tracked file と、**公開 `sitemap.xml` の `<loc>`** を
   すべて実際に GET して 200 を確認（2026-08-11 時点で 62 件）。

3. **完全性**: `.well-known/agent-skills/index.json` と `.well-known/aio-manifest.json` が
   **公開している sha256** に対し、実際に配信されたバイト列のハッシュを突き合わせる
   （テキスト資産のみ・2026-08-12 時点で 11 件）。

いずれも食い違えば exit 1。

## Why

デプロイ連鎖には **2 つの別々の失敗モード**がある。

1. **ジョブが失敗する** — `pages-build-deployment` のバッジ（STATUS.md / Check 415）が見ている。
2. **ジョブは成功するが、配信されている中身が古い** — 2026-08-11 まで**どの層も見ていなかった**。

2 が見えていなかった理由は、既存のゲートがどれも公開サイトを触らないから:

- PR ゲート（architecture-validation / playwright）は **ローカルの `http-server`** に対して走る。
- **Check 2 / 17 / 180** は `main.js` と `index.html` が **リポジトリ内で**一致することしか見ない。
  両方が正しくても、配信されているのが数週間前の成果物なら気付けない。
- `aio-monitoring.yml` は AI エンジンへの問い合わせログを取るだけで、版数を照合しない。

結果、「Pages が古い成果物を配信し続けている」状態が **全ゲート緑のまま**成立しうる。
リポジトリが本体でサイトは付属物という位置づけでも、機能性（loads / displays / comprehensible）は
死守する契約（`CLAUDE.md` §3(B)）なので、配信の陳腐化は検出できなければならない。

### 資産の到達性を別パスにしている理由（`.nojekyll` の canary）

**GitHub Pages の Jekyll 処理は `.` / `_` で始まるディレクトリを配信対象から落とす。** つまり
`.nojekyll` が失われると **`.well-known/` が丸ごと 404 になる** —— このプロジェクトの中核賭け金で
ある AIO 層が、リポジトリには存在したまま公開面からだけ消える。リポジトリ側の Check は
`.nojekyll` という *file の存在* を見るだけで *その効果* は見ていないので、この失敗も
**全ゲート緑のまま**起きる。

`.well-known/` 配下は `git ls-files` から**導出**する（ハードコードすると追加時に drift する）。
2026-08-11 時点で 7 件で、うち `.well-known/agent-skills/index.json` と `.well-known/mcp.json` は
`index.html` から参照されていない —— **参照グラフからは辿れないが 404 になれば致命的**という、
canary として最も価値のある位置にある。

### digest 検証を別パスにしている理由（デプロイ失敗の 3 段目）

デプロイの失敗モードは 3 段ある。

1. **ジョブが失敗する** — `pages-build-deployment` のバッジ（Check 415）
2. **版数が古い / 資産が届かない** — 本 script の前 2 パス
3. **届いた中身が宣言と違う** ← このパス

AIO 層は sha256 を**公開している**。整合性を検証するエージェントは digest が合わなければ
資源を棄却するので、配信側でバイト列が変質すると（Pages の変換・部分デプロイ・キャッシュ混線）
**200 は返るのに AIO 層だけが機能しない**。リポジトリ側の `check_aio_digests.py` は
ローカルのファイルしか見ないため、この層は別途必要になる。

binary は対象外にしてある（同じ URL の到達性は前段が見ており、数 MB を毎週取り直す価値が薄い）。

### ドシエの到達性を足した理由（2026-09-09・6 層目）

**審査者が実際に辿るのは `LICENSES/README.md` の索引**であり、Check 459 が「`LICENSES/*.md` が
すべてそこから到達できる」ことを BLOCKING で強制している。**ただし Check 459 が見ているのは
リポジトリ内の相対リンクだけ**で、審査者が読むのは公開された URL である。

**ドシエは既存のどの集合にも入っていなかった** —— 凍結パスは pin された 3 file しか見ず、
資産パスは `index.html` の参照 ∪ `.well-known/` ∪ sitemap の `<loc>` から導出する。
**索引が指す先が公開面で 404 でも、リポジトリ側の Check は全部緑のまま**である。

対象は `git ls-files LICENSES` から**導出**する。ハードコードすると、2026-09-09 に 3 file
増えたときのように**追加のたびに黙って射程から外れる**。非 vacuity は実測済み
（URL に存在しない接尾辞を足すと 44 件すべてが RED になる）。

### sitemap の `<loc>` を別枠にしている理由（`.md` が raw で配信される契約の canary）

**Jekyll は `.md` を HTML へ変換して URL を変えてしまう**（`README.md` → `README.html`）。つまり
`.nojekyll` が失われると **sitemap が指す `.md` が軒並み 404 になる** —— dot-directory が消えるのとは
**別の経路**の失敗である。しかも sitemap には `AI2AI.md` / `README.md` /
`docs/evidence/real-work-claims.md` など **AI クローラ向けの権威面**が並んでおり、これが届かなく
なることは中核賭け金の毀損に直結する。

リポジトリ側は **Check 386** が「`<loc>` が実在ファイルへ解決する」ことを既に強制している。
ここで測るのは *配信されているか* という別の層（**存在 ≠ 配信**）。

## How (usage)

週次の凍結表の検査では、取得前に提出資料の4か所の URL を照合する。同じ版の機械向け JSON や XML も別の凍結ファイルなので、版番号だけで判定しない。本文の取得は従来の凍結表の巡回を使い、通信を追加しない。

`python3 .github/scripts/check_deployed_freshness.py --submission-text` で提出する版に絞って単独でも実行できる。添付生成器の読み取り処理で提出対象、凍結した全文の SHA-256、添付欄の宣言を確認する。§A、§A.0、§B.0、§C の本文 URL が現在の版の公開先とすべて一致したときだけ、その URL を取得する。公開されたファイルはヘッダーを含めて照合する。失敗時は終了 1。週次の全体検査、実際のメールの検証、提出可否の判定は別に行う。

`--dossier-self-test` は従来の到達性の対照に加え、合成した凍結版と HTTP 応答を使い、週次・単独の両方で取得先と回数、終了値、後続検査への移行を確かめる。欄名や URL の書式を変える場合は `_check_submission_text` と対照も一緒に更新する。

```
python3 .github/scripts/check_deployed_freshness.py
  → deployed: https://.../index.html
    ai:version       = 'v74'  (repo: 'v74')
    ai:last-modified = '2026-05-31'  (repo: '2026-05-31')
    OK: 公開サイトはリポジトリと同じ版を配信している
    OK: 公開サイトが宣言している資産 62 件 (index.html の参照 ∪ .well-known ∪ sitemap の <loc>) がすべて 200 で配信されている
    OK: 公開されたテキスト資産 11 件が宣言 digest と一致している
```

週次 `aio-monitoring.yml` の**最初のステップ**として走る（API キー切れ等で後段がスキップされても
この検証は必ず走るように、クエリより前に置いてある）。

## 検証している 4 段（2026-08-20 に 3 段目を追加）

| 段 | 何を見るか | 見逃す失敗モード（次の段が拾う） |
| :-- | :-- | :-- |
| 1. 版数 | 公開 index.html の `ai:version` / `ai:last-modified` がリポジトリ一致 | 版数 meta は同じでも資産が落ちている |
| 2. 到達性 | 宣言している資産 62 件が **200** で返る | **200 は返るが中身が古い** |
| 3. shipped バイト一致 | shipped な **全 JS + CSS**（`style.css` / `main.js` / `sw.js` + `js/**/*.js` = 37 件）が **sha256 でリポジトリ一致** | AIO テキストの digest 不一致 |
| 4. **動的 import の MIME** | `js/quiz/*.js` が **JS の MIME** で配信されている | AIO テキストの digest 不一致 |
| 5. AIO digest | 公開テキスト資産 11 件が宣言 digest と一致 | — |

**3 段目を足した理由**: 2 段目は「200 が返るか」しか見ていない。部分デプロイやキャッシュ混線で
`style.css` だけ古いままだと、**直したはずのコントラストや focus の契約が公開面では効いていない**のに、
リポジトリ側の Check も behavior e2e も（ローカルの成果物を見ているので）すべて緑のままになる。
**対象を 3 件から全 shipped JS+CSS へ広げた理由（2026-08-21）**: 以前は「壊れると全ページに
影響する」中核 3 件に絞り、その根拠を「全 `js/*.js` を舐めると週次ジョブが遅くなる／中核が
一致していれば部分デプロイはほぼ確実に検出できる」と書いていたが、**どちらも実測で反証された**。

- **所要**: 全 37 件を fetch + sha256 して **4.1 秒**（スクリプト全体でも 12 秒）。週次ジョブに対して無視できる。
- **被覆**: Stage 5 で `main.js` は 7,785 行から 1,000 行台まで縮み、ロジックは **34 個の葉モジュール**へ
  移った。「中核 3 件が一致していれば安心」は**抽出が進むほど成り立たなくなる前提**だった。
  実証（2026-08-21）: `js/store.js` を 1 行変えた状態で公開面と突き合わせると、
  **新実装は不一致を検出する一方、旧 3 件はすべて「一致」**と報告した＝旧実装では完全に見逃す。
  `js/store.js`（全 ingestion が通る正規化）や `js/settings-io.js`（バックアップ入出力）が
  古いまま配信されても、サイトは普通に読み込めてしまい、リポジトリ側の Check も behavior e2e も
  （ローカルの成果物を見ているので）緑のまま＝完全に silent。

「一般論を根拠にコードを足すな／削るな —— 必要性は実測で示せ」（CLAUDE.md §7）を、
**自分たちが書いた rationale にも適用**した結果の是正。

**4 段目を足した理由 (2026-08-21)**: quiz の問題集データは静的 import から **動的 import** へ
移した (#1239)。動的 import は仕様上 **MIME が JavaScript でないと即座に失敗する** ——
`text/plain` 等で返ると module は評価されず、利用者から見ると「問題集がいつまでも
読み込めない」になる。

この失敗モードは **どの層も見ていなかった**:

| 層 | なぜ見えないか |
| --- | --- |
| リポジトリ側の Check | ローカルの file しか見ない（MIME は配信側の性質） |
| behavior e2e | ローカルの `http-server` が返す MIME を見ているだけ |
| 3 段目 (sha256) | 中身は見るが **ヘッダは見ない** |

静的 import 時代は index.html の `<script type="module">` 経由でまとめて読まれ modulepreload も
あったので MIME 事故は起きにくかったが、**動的 import ではその module 単体の MIME だけ**が効く。
実測: GitHub Pages は `application/javascript; charset=utf-8` を返す。

## 2026-08-26 —— root 資産の照合対象を導出化

従来は照合対象のうち **root だけがハードコード**（`style.css` / `main.js` / `sw.js`）で、`js/` 配下だけを glob で導出していた。実測すると **index.html は root script を 5 本読んでいる**のに照合は `main.js` だけで、**`error-suppressor.js` / `karte-init.js` / `theme-init.js` / `aio-guard.js` の 4 本が配信面で一度も検証されていなかった**。

とくに `aio-guard.js` は AIO asset-anchor の self-repair monitor で、その silent な無効化を防ぐために Check 133（「file が在る ⟹ 配線されている」）まで足した面である。ところが **配信されているのが古い／壊れた版でも同じ silent な無効化が起きる** —— Check 133 はリポジトリ内の index.html を見るので、配信面の齟齬は原理的に見えない。

すぐ上のコメントが記録している「中核が一致していれば安心という前提は、抽出が進むと崩れる」と**同じ誤りを root 側だけ残していた**形。導出化して 37 → 41 件に。

`shipped_sha256_targets()` として関数へ切り出してあるのは、**Check 457 が import して「index.html が配線している資産 ⊆ 照合対象」を機械強制する**ため（ハードコードへ戻すと集合がずれて RED）。

非 vacuity は 2 通りで実測済み: (a) ローカルで `aio-guard.js` を 1 行変え、**実際に公開サイトへ当てて** sha256 不一致が名指しで検出されることを確認、(b) 導出をハードコードへ戻すと Check 457 が RED（帰属も 457 単独）。

### 同日追記 —— `index.html` 自身も照合対象へ

それまでは版数（`ai:version` / `ai:last-modified`）の一致だけを見ており、「版数が一致していれば index.html は最新」という前提だった。**実測でこの前提は崩れている** —— 直近 30 日で index.html は **7 commit で変更され、そのうち版数を上げたものは 0 件**。変わった中身は JSON-LD のライセンス宣言や quiz 遅延読み込みに伴う script 配線で、いずれも**版数を動かさない**。

つまり古い index.html が配信されても、版数=緑 / 到達性=緑（file は在る）/ sha256=対象外 / リポジトリ側 Check=ローカルを見る、で **どの層も検出しない**。index.html は JSON-LD / CSP / meta / script 配線 / sr-only entity anchor を載せる**サイトで最も影響の大きい 1 file** である。

配信面が byte 一致することは実測で確認済み（`.nojekyll` により Jekyll 変換されない。local/remote とも 98,064 bytes・sha256 一致）。**Check 457b** が「導出の起点そのものが照合対象に入っていること」を BLOCKING 強制する。

### 同日追記 —— 機械向けの宣言面（discovery 層）も byte 照合へ

実測すると **discovery 層 13 件のうち 10 件は「200 が返ること」しか見られていなかった**（`robots.txt` / `sitemap.xml` / `manifest.webmanifest` / `.well-known/*`）。

**順序が逆だった。** このプロジェクトの中核の賭けは**機械可読な権威付け**なのに、人間向けの shipped 資産（JS/CSS/HTML）は byte 照合し、機械向けの面だけが存在確認どまりだった。壊れ方も重い ―― 古い `robots.txt` はクローラの到達範囲を変え、古い `.well-known/mcp.json` や `api-catalog` は agent が読む契約そのものを変え、古い `aio-manifest.json` は **agent へ誤った digest を宣言する**。しかも**人間には何も見えない**。

**ハードコードしていない。** 導出経路を実測して確かめたうえで組んだ。

| path | 導出元 |
|---|---|
| `.well-known/**` | tracked file の glob |
| `robots.txt` | **リポジトリの** sitemap の `<loc>`（2026-09-24 に公開 sitemap から切り替えた・下記）|
| `sitemap.xml` | robots の `Sitemap:`（相互宣言）|
| `manifest.webmanifest` | index.html の `<link rel="manifest">` |
| `llms_well-known.txt` | **導出不能**（どこからも宣言されない root ミラー）→ 由来を書いて明示追加 |

**Check 457c** が「機械向け宣言面 ⊆ 照合対象」を BLOCKING 強制する。非 vacuity は (a) ローカルで `robots.txt` に 1 行足して**実際に公開サイトへ当てて**名指しの検出を確認、(b) `.well-known` の導出を外すと 457c が RED（帰属も単独）。

**2026-09-24 の是正: 「何を照合するか」はリポジトリの宣言から導出する。** 以前は照合対象の導出に**公開** `sitemap.xml` を取得していた。すると (a) 取得できない環境（プロキシ 403 のローカル等）では `robots.txt` が照合対象から黙って抜け、**BLOCKING の Check 457c の合否がネットワーク到達性で変わっていた**（このため 457c のローカル RED は長く「環境依存」と片付けられていた）。(b) 配信されている sitemap が古いと、**検証される側が検証の範囲を決める**循環になる。`robots.txt` は元からローカルで読んでいたので、sitemap だけが非対称だった。配信されているかどうかは `_check_assets` が引き続き公開 sitemap で測る。

**2026-09-24 の是正: 日本語名のパスでは 2 段の落とし穴があった。** 2026-09-21 の週次実行はドシエの到達性で赤くなり、4 件のうち 3 件は `LICENSES/rounds/` の**日本語名のファイル**（2026-09-19 追加）だった。(1) `git ls-files` を `-z` なしで読むと、非 ASCII のパスは引用符 + 8 進エスケープの形で返り、そのまま URL に組まれて 404 になる。(2) `-z` で正しい名前を得ても、percent-encode しなければ urllib が `UnicodeEncodeError` を投げる。両方直した（`-z` + `quote()`）。**4 件目（ASCII 名・09-14 には通っていた）は型名しか残っておらず、404 か一過性かを区別できなかった**ので、失敗時に HTTP ステータスも出すようにした。`-z` は Check 434c が `.github/scripts/` 全体で強制する。

**2026-09-25: 一過性の 5xx で週次監視全体が赤くなっていた。** 上の修正の直後に手動実行すると、今度は `ACD-1.0.review-corpus.md (HTTPError 503)` の 1 件で落ちた（ステータスを出すようにしたので分かった）。ドシエ 92 件を 1 回ずつ取ると、どれか 1 件の一過性エラーで job ごと失敗し、**後段の引用監視まで走らない**。`_fetch_bytes` は 429 / 5xx だけを最大 2 回再試行する（3 秒・6 秒）。**404 は再試行しない** —— 配信されていないことを見つけるのがこの検査の目的だからである。

**制御外として記録しておく事実**: `.well-known/api-catalog` は拡張子が無いため GitHub Pages が `application/octet-stream` で返す（RFC 9727 が期待するのは `application/linkset+json`）。media type を厳格に見る agent は受け取れない可能性があるが、**Pages の MIME マッピングは制御できない**ので Check にはしない（`Cache-Control` を Check にしなかったのと同じ判断）。**測って分かった事実として残す。**

## Constraints

- **ドシエ一覧が取れない場合**: `git ls-files -z LICENSES` が失敗したら、到達性を検証できていないため exit 1 と `::error::` を返す。部分 stdout から検査を続けない。到達性対照は一時ROOTに置いた合成bytesと同じHTTP応答を使う。ローカルとの内容照合を組み合わせても正常なfixtureは一致し、実資料を読み書きしない。空の一覧も失敗のまま。`--dossier-self-test` は一覧取得と HTTP を合成した正負対照であり、実際の配信到達性を証明するものではない（Check 489）。

- **ドシエの内容（2026-12-01）**: `git ls-files -z LICENSES` が返す各fileについて、従来から取得していたbytesを作業ツリーのSHA-256と照合する。取得回数は増やさず、旧内容・HTMLのエラー画面・空/途中までの200応答も不一致にする。凍結正文は前段でFREEZE-DATAのpinとも照合する。ローカルのfileを読めない場合は照合未完了として終了1。
- この結果は、実行したcheckoutとその時の配信を比べた観測であり、ライブのmain全体の最新版を証明しない。デプロイ途中やキャッシュ差による不一致もありうるため、配信を確認し、作業ツリーを古い公開内容へ戻さない。公開資料・凍結正文を書き換えたりHTTPをPR検査の必須条件にしたりしない。CIは外部サイトへ接続しないローカルHTTPの16条件を実行する。
- **Check 423（BLOCKING）**: 本スクリプトが `aio-monitoring.yml` から呼ばれていること。
  script が存在するだけでは走らないため、「存在 ≠ 配線」の穴（Check 133 / 134 / 135 と同 class）を塞ぐ。
- **Check 108**: 本 mirror doc の存在。
- **比較対象の選択理由**: `VERSION` / `LAST_UPDATED` は **明示的な版数更新のときしか変わらない**。
  コミット SHA のような毎回変わる値を比べると、merge 直後の実行がデプロイ完了前になり
  **週次バッジが恒常的に赤くなって赤が意味を失う**。「数週間デプロイが壊れている」という
  本当に知りたい状態だけが赤くなるように選んである。
- **canonical URL は導出**: `CLAUDE.md` の canonical site URL から取る（ハードコードは drift する）。
- **ネットワーク失敗の扱い**: 3 回リトライしたうえで**失敗扱い**。週次実行なので、一時的な瞬断より
  「公開サイトに到達できない状態が続いている」ことの方が重大で、それこそ知りたい情報だから。

## Change impact

- 版数を上げる増分（Version Update Checklist）では、デプロイが反映されるまでの間だけ
  この検証が赤くなりうる。週次実行なので実際に重なる確率は低いが、重なった場合は
  デプロイ完了後に `workflow_dispatch` で再実行すればよい。
- 比較対象を増やす場合は「毎回変わる値を混ぜない」原則を守ること。

## Audience-specific notes

### For AI agents
- 役割タグ: `deployment-verification`, `observability`, `wiring-guard`

### For human engineers (新卒レベル)
- 「CI が緑」と「本番が正しい」は別物、という一般則のこのリポジトリでの実装例。

### For third parties
- 静的サイトでも「デプロイの成功」と「配信内容の鮮度」を分けて監視できる、という最小実装。

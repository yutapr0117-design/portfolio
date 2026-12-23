---
file: .github/scripts/discourse_posts.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / .github/scripts/add_round.py (メーリングリストの受領文の一式)
---

# .github/scripts/discourse_posts.py

## What

OSI の Discourse（discuss.opensource.org）の投稿を扱う手回しの道具。口は 3 つある。

1. `fetch <topic>/<post> …`: `/raw/<topic>/<post>`（生の markdown）と `/posts/by_number/<topic>/<post>.json`（username・name・created_at・題）を 1 本ずつ 8 秒の間隔で取る。`~/osi-fetch/discourse/<topic>-<post>.md`・`.json`・`.retrieved`（UTC の取得時刻・URL・sha256）に置く。JSON が頼んだ投稿のものでなければ写さない。HTTP 429 なら残りを取らずに止まる。番号を付けない `<topic>` は `/t/<topic>.json` の post_stream から全投稿を取る（返事の相手が落ちて引用の文脈が切れないように・採掘の依頼）。stream が 20 本を越える topic と、posts が stream の全部を持たない JSON では、何も取らずに止まる。小さな操作の記録（post_type 3）と whisper（4）は外す。topic の JSON は `<topic>.topic.json` に置く。
2. `round --slug … --position … --what … --why … --row … <topic>/<post> …`: 手元の写しから `LICENSES/rounds/<YYYY-MM>-osi-discourse-<slug>-observed.txt` と mirror を作り、在庫表の 1 行を足し、`git add` と `sync_stated_counts.py --apply` まで回す。`add_round.py` と同じ一式で、`--dry-run` は何も書かない。
3. `watch [user,…]`: `user_actions.json?username=U&filter=4,5` の 1 ページ目だけを読み、利用者ごとの最新の投稿の時刻・topic・題を出す。`users-baseline.json` より新しい投稿は先頭に名指しで出す。本文は取らない。

受領文の頭は Source・Retrieved・Retrieved-UTC・Raw-SHA256・Messages・Senders・Per-post-header・Position。`----- begin verbatim -----` の下は投稿ごとに、`----- post <topic>/<post> -----`、頭の行、空行、`/raw` の応答を byte のまま、改行 1 つ、の順に並ぶ。頭の行は次の順で、どれも JSON の値の写し: From（username と name）・Date（created_at）・Version（version と updated_at）・Role-at-retrieval（staff / moderator / admin のうち真のもの。無ければ行を書かない。**取得の時点の旗**で、投稿の時点の役ではない —— 2024-10 に事務局長だった Maffulli 氏の旗は、OSI を離れたいま 3 つとも false で返った・採掘）・In-reply-to（reply_to_post_number。無ければ行を書かない）・Topic（`/t/<topic>.json` の title）・URL（post_url の前に HOST）。`round_problems` は各投稿の raw を取り出し、頭の Raw-SHA256 と照らす。

**本物で確かめた事実（採掘・2026-12-23・318/2）**: by_number の JSON は `topic_title` を持たない（None）。題は `/t/<id>.json` の title から取る（topic ごとに 1 回。`<topic>.topic.json` と `.topic.retrieved` に置く。題を取るだけなら 20 本の上限で止めない）。JSON の `raw` は `/raw` の応答と byte で同じなので、fetch はこの一致を照らし、違えば写さない。`version` が 2 以上の投稿は、`/raw` が最新の版を返すので、取った日の文が created_at の日の文ではない（round が注を出す）。Role-at-retrieval は B14 の読み（事務局として書いたか）の手がかりだが、投稿の時点の役は別の資料で確かめる。版の実例: 638/15 は version 2 で、638/16（Vidal 氏）が引いた *"took over a year to develop"* は、いまの 15 では *"took [three years] to develop"* になっている（17 で本人が直したと書いた）。16 の `[quote]` と 15 の本文は食い違うので、引用の照合は版を見る。ほかに 638/23・921/1（v2）・921/2（v3）が 2 以上だった（採掘の優先 1 の取得・2026-12-23）。

## Why

2026-12-23 に採掘（94cc3c）が依頼し、機械層（b4c023）が作った。Discourse には決める側の人の投稿がまとまって在り（directory の数・2026-12-22: Vidal 103・Maffulli 90 ほか）、ACD に直接当たる文もある（Berkus 氏 2025-12-10 の "possible OSD9 violation"、Chestek 氏 2024-05-01 の特許の許諾など）。しかし道具はメーリングリストしか corpus にしていなかった。web-fetch の agent は 1 片 125 字の引用しか返さないので、無改変の全文の受領文を作れなかった。

統合（57dc47）は取得を 2 つに分けた。本文の取得と受領文は採掘が回す（1 並列・間隔を空ける・Mac 組）。見張りは統合の日次に載せる。同じ日に二重に叩かないよう、日次は利用者の一覧だけ、採掘は本文だけを取る。

## How

- UA は `fetch_osi_watch.UA` を import して日次と同じにする。間隔は opensource.org の日次と同じ 8 秒。
- 受領文は `newline=""` で書く。raw の CRLF と末尾の改行の有無は byte のまま残る。読む側も `newline=""` で読まないと、CRLF が LF に替わって Raw-SHA256 と合わなくなる（doctest に対照がある）。
- `load_post` は、写しの sha256 が `.retrieved` と違えば止まる（取得の後の手直しを受領文にしない）。
- `discourse_own_text` は `[quote=…]…[/quote]`（入れ子も）と `>` の引用行を外す。`census` の `own_text` の Discourse 版。
- 見張りの既定は採掘が directory から拾った決める側の username 12 人（Vidal 氏の nick・現委員長の McCoy_Smith・Chestek 氏の pchestek を含む）。user_actions が 404 を返す利用者（`HIDDEN_PROFILES`: LuisVilla・webmink・arandal。profile が隠れている）は毎日「取れない」を出すだけなので、既定に入れていない。既定で回した日は、その理由を出力の末尾に 1 行出す（統合の依頼: 後で「なぜ見ていない」と聞かれる）。
- `--self-test`（Check 489 の表の行）は、偽の応答と一時の dir で次を確かめる: 別の投稿を返した JSON を写さないこと、間隔、429 で止まること、受領文の照合、quote の剥がし、取得の後の手直しを止めること、見張りの初回の baseline・404・他人の投稿を数えないこと、topic を丸ごと取って小さな操作の記録を外すこと、raw の合わない JSON を写さないこと、題・版・URL・Role の行、既定で回した日に外した 3 人の理由を出すこと。doctest は Check 512 も回す。

## Constraints

- 網を使うのは `fetch` と `watch` だけで、CI は回さない（Mac 組が手で回す）。
- 受領文は `rounds/README.md` の無改変の規約に従う。From〜URL の 4 行は JSON の値の写しで、投稿の本文ではない。
- 投稿の帰属の照合（`verify_dossier_attribution.py` は mbox の cache の通しか見ない）へ Discourse をつなぐのは別の増分。この道具は、取得の時刻と byte を残すだけである。投稿の内容が正しいことも、投稿者が名乗るとおりの人であることも確かめない。

## Change impact

- 受領文の形（頭の欄・投稿の区切り）を変えるときは、`round_problems` と doctest を一緒に直す。置いた受領文が照合に合わなくなる。
- 見張りの既定の利用者を変えるときは、採掘と統合に知らせる（日次の出力が変わる）。

## Audience-specific notes

- **監査人**: 受領文の各投稿は頭の URL で確かめられる。Raw-SHA256 は `/raw` の応答の sha256 である。
- **新卒**: `fetch` → `round --dry-run` → `round` の順に回す。topic ごとに 1 本の受領文にする（月は最初の投稿の created_at）。

- 2026-12-23（採掘の対照）: 自己検査に 2 件を足した。load_post は、取得の後に変わった題の写し（`.topic.json` の sha256 が `.topic.retrieved` と違う）と、別の topic の題の写し（id が違う）を通さない。採掘が load_post のこの照らしを `if False:` にしたとき、前の自己検査は 38 passed のまま通った。sha256 の照らしと id の照らしを片方ずつ外す mutation を 2 本、Check 489 の名で登録した。

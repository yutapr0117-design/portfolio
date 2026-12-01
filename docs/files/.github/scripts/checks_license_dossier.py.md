---
file: .github/scripts/checks_license_dossier.py
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / .github/scripts/checks_governance_sync.py (分割元) / LICENSES/README.md (対象ディレクトリの索引)
---

# .github/scripts/checks_license_dossier.py

## What

ACD-1.0 ドシエ（`LICENSES/`）が**自分自身について述べる事実**を実測と突き合わせる Check 群。
`checks_governance_sync.py` から 2026-09-05 に切り出した split module で、`run(ctx)` により monolith
から呼ばれる。内包する Check:

- **458**（a/b）— 投稿先 (venue) の記録が `LICENSES/FROZEN.md` の `VENUE-DATA` 単一ソースと一致し、
  宣言外の venue へ「投稿済み」と主張していないこと。
- **459** — `LICENSES/*.md` がすべて索引 `LICENSES/README.md` から到達できること。
- **459b** — その索引の**冒頭 20 行に英語の入口案内**があること（ディレクトリを開いた審査者が
  最初に見る自動描画ページなので、日本語しか無ければ英語の入口の存在自体を伝えられない）。
  459 / 459b は `_lib_dossier_navigation.document_references` が読む実際の相対リンク宛先を使う。
  表示名が正しくても別の文書・外部 URL を指すリンクは到達の根拠にならない。コメント・例示・未対応構文も数えない。
  既存の Check 459 から合成37対照を毎回実行する。459c は裸の file 参照を許す従来の契約を維持し、リンクは宛先だけで照らす。
- **461b**（ADVISORY）/ **461c** — `LICENSES/*.md` の frontmatter `last-updated` が 14 日以上
  stale でないこと / すべての file が `last-updated` を宣言していること。461b は git の最終 commit 日と比べるので、**shallow clone（CI の既定 fetch-depth 1）では測らず「測っていない」と OK 行で明示する**（git log が全ファイルで HEAD の日付を返し誤報しか出せないため・2026-11-02）。
- **463** — 提出パケットの「送る文面」が OSI の review-process が求める項目をすべて含むこと。
- **464** — `errata.md` の全 `E<n>` が次版の変更リストに現れること。
- **465** — `LICENSES/rounds/` の在庫申告が実 file と一致すること。共通の在庫更新も一時分冊の6対照で呼び、
  並行追加の消失・書込失敗時の既存表の破壊を拒否する。実 OS の書込上限と、正常/下見/ロック非対応/置換失敗を含む。
- **466** — 審査者への案内が `README.md` の先頭に在ること。
- **467** / **467b** — 発信の停止が単一ソースと一致すること / 凍結解除後に面が「凍結中」と
  言い続けないこと。
- **468**（+ **468d** / **468e**）— 次版の草案が自分を述べ内部的に健全であること。
- **471** — **ドシエ内の参照記法が解決すること**（`rounds/` パス / `B<n>` register 項目 /
  `Check <N>`）。2026-09-14 の敵対的検証で**参照記法を 1 つずつ壊して測った**ところ、
  **7 形のうち 5 形が誰にも見られていなかった**。**残る 2 形**（裸の `` `file.md` `` と
  ドシエ内部の `§N.M`）は意味の判断が要るので**意図的に強制しない** ——
  その穴は `LICENSES/AUDIT-LEDGER.md` §7 に書いてある。

**⚠ Check 460（自己申告件数）はこの module に無い。** 2026-09-09 に
`checks_license_self_reporting.py` へ切り出した。**この一覧は 2026-09-14 まで 460 を挙げ続けて
いた** ——**一覧は項目が動いたときに古くなり、動かした本人には見えない**（Check 469 が守るのは
self-reporting module 側の face 一覧であって、この mirror ではない）。

## Why

守っている invariant は 1 つの族である —— **ドシエは自分自身について事実を述べており、その事実は
実測と一致する**（投稿先 / 到達性 / 入口の言語 / 自己申告の件数 / 日付の鮮度）。ドシエは OSI 審査の
往復を短くするために「疑問はリポジトリを見れば潰せる」形で書かれており、**自分について述べた数字や
状態が古いと、網羅の主張そのものが嘘になる**（実測: 入口ページが不利な事実を 14 件と申告し実体
57 件だった 2026-09-05 の #58）。

分割の直接の動機は肥大化。同日にドシエ側の Check が育って `checks_governance_sync.py` が 966 行に
達し Check 52 の advisory (950) が鳴ったので、**圧縮で黙らせず、いま触っている塊を切り出した**
（CLAUDE.md §7 に繰り返し記録されている応答）。

## How

- monolith が `_ctx = SimpleNamespace(...)` を組み、**元の実行位置**（Check 458 があった位置）で
  `checks_license_dossier.run(_ctx)` を呼ぶ。
- `run()` は `ROOT` / `check` / `warnings` を ctx から unpack し、`re` / `json` / `subprocess` /
  `datetime` を module import する。
- `_aggregate_check_numbers()` が `CHECK_SOURCE_FILES`（本ファイルを含む）を横断集約する。

## Constraints

- Check 467d は CHANGELIST の「語数の内訳」で束名の重複も照合する。値や理由が違う同名の行は先頭150字の一致では見つからず、集計側が辞書の上書きで隠すためである。他の種類の表へ、第一セルを一律に一意とする条件は広げない。
- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- **module-global 結合なし**: 依存はすべて `ctx` 経由。`exec` 不使用。
- **自己整合（Check 45/70/105/431）**: docstring inventory と `# ── N.` section は 1 対 1、monolith と
  合わせて bijection。`CHECK_SOURCE_FILES` への登録と `run(_ctx)` の呼び出しがそろって初めて機能する。
- **凍結との関係**: 本 module は `LICENSES/ACD-1.0.txt` などの**本文を検査しない**。凍結中の本文は
  Check 453 が sha256 で pin しており、本文の性質を検査する Check は定義により vacuous になる。
  ここが見るのは本文の**周辺文書**が述べる事実である。

## Change impact

Check を足す / 面を足すときは、docstring inventory・`# ── N.` section header・実装の 3 つを同時に
更新する（Check 45 が bijection を BLOCKING 強制）。行数を変えたら
`docs/architecture/file-size-budget.md` §2 の実測行数も同 commit で同期する（Check 424）。

## Audience-specific notes

- **監査人**: 本 module が緑であることは「ドシエの記述が実測と一致する」ことの機械的な保証であり、
  内容の正しさの保証ではない。内容の反対材料は `LICENSES/ACD-1.0.against.md` にある。
- **学術研究者 / 第三者**: 自己申告の件数を検査する層が要る理由は `against.md` #52 / #55 / #58 に
  実例つきで記録されている（いずれも「書いた数字が翌日には古い」形で起きた）。

Check 458b の投稿済み表現は `_submission_claim458()` が読む。助詞の「へは」だけでは否定にせず、英語の大小文字をそろえ、`not submitted` と既知の日本語の直接の否定を受け入れる。文末または別の投稿先の開始で対象句を切り、別文の提出済み・未提出を混ぜない。31の肯定・否定対照を同じCheckへ接続する。従来の投稿先直後40字という範囲と「まだ出していない」等の否定は保ち、曖昧な散文の真偽を推定する範囲へ広げない。

## 2026-11-30: 465 の受領文への参照

在庫表の件数だけでなく、中身のセルが明示した具体的な受領文の実在と、1 ファイルを指す行の一意性を `_lib_rounds_inventory.reference_problems` で照らす。名前の無い説明行、略記、表の外の変更履歴は従来どおり許容する。複数のファイルを説明するセルは参照先の実在だけを見て、行の所属を決めつけない。同じ Check から正常・欠落・重複・略記の doctest を実行する。

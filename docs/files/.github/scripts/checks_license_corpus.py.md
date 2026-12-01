---
file: .github/scripts/checks_license_corpus.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / LICENSES/ACD-1.0.gap-census.md (数の権威) / docs/architecture/check-repository-consistency-map.md (476)
---

# .github/scripts/checks_license_corpus.py

## What

承認済みライセンスの母集団についての申告（本数・census の表・誤命中の判定）を実測に照らす Check 476（476c〜476e を含む）だけを持つ split module。2026-11-24 に `checks_license_dossier.py` から本文を無改変で移した。

## Why

「OSI 承認済みライセンスは N 本」は、審査者が自分で数え直せる数である。2026-09-19 に、偶然同じ値だった別の件数の一括更新が、この本数まで押し上げた。元の module は 843 行で advisory（800）を越えていた。

## How (usage)

`python3 .github/scripts/checks_license_corpus.py --self-test-public-equivalent` は、宣言数と ID 一覧の 16 対照と、11 条件を旧判定／修正後それぞれの実 `run(ctx)` に渡す 22 対照を実行する。Check 489 が終了コードと成功表示を確認する。一時ツリーには現行の census・立証表・入口・材料分冊の写しを置き、そこだけを書き換える。元の資料・正式な集計結果は変更しない。

`check_repository_consistency.py` が import し、`checks_license_dossier.run(_ctx)` の直後に `run(_ctx)` を呼ぶ。

## Constraints

- 476c の `public_equivalent_count` は「公有等価の N 本（`ID`、…）」の宣言数を読み捨てず、列挙数・一意な ID 数・全数表への所属を照合する。複数の宣言がある場合は同じ集合を要求し、その集合の大きさを REVIEWERS と材料の条件ゼロ件数へ渡す。
- 対応する ID 一覧は、バッククォート付きの識別子と読点／カンマ／空白で構成された生成器の形式。未解釈の文字を黙って飛ばして件数が合う扱いにしない。
- どのライセンスが公有等価・条件ゼロに該当するかという法的分類は、この件数検査で認定しない。比較資料の分類を変えるときは別に根拠を読み直す。

- 新しい版の SPDX を測ったら `_SPDX476` に版と値を足す。足さずに新しい数を書くと RED になるのは意図どおり。
- Check の番号・docstring の項・`# ── N.` の見出しは 1 対 1（Check 45）。

## Change impact

旧判定対照は新 consumer の集計 helper に従来の『最初の括弧内のコード数だけ数える』処理を注入する。旧 checkout の実行とは区別する。自己検査は宣言 3→99、宣言数の過少、ID の欠落・追加・重複・全数表外、順序変更、後の相矛盾する宣言、入口側の誤数を照合し、476c 以外の 476／476b／476d／476e が止めるかも観測する。

gap-census を作り直すと 476c〜476e が入口・材料の数と照らす。数が変わるなら、述べる文も同じ commit で直す。

## Audience-specific notes

- **新卒**: 数はここで測らない。`generate_gap_census.py` が測り、ここは申告と合うかだけを見る。
- **監査人**: 対象は `LICENSES/*.md` と mirror の本数の申告、入口と材料の全数の文。
- **エンジニア**: `ctx.ROOT` と `ctx.check` だけを使う。

## Touch points

読むだけ: `LICENSES/ACD-1.0.gap-census.md`・`LICENSES/REVIEWERS*.md`・`LICENSES/SUBMISSION-MATERIALS.md`・`.github/scripts/generate_gap_census.py`。

## Related

- `.github/scripts/checks_license_dossier.py`（切り出し元）
- `.github/scripts/checks_license_stated_counts.py`（自己申告の文の 2 つ目の数）

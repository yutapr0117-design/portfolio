---
file: .github/scripts/bundle_trial_prs.py
audience: ai, human, auditors
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137) / docs/architecture/acd-1.7-trials/README.md
---

# .github/scripts/bundle_trial_prs.py

## What

外の AI (OpenAI Codex) の「1.7 試案」の PR —— `docs/architecture/acd-1.7-trials/NNN-*.md` を 1 本ずつ足すもの —— を 1 本の束にする。元の PR の commit を作者ごと cherry-pick し、dir の README と docs/files の写し (無いものだけ) を 1 つの commit で作り、各 file の自己申告の数 (語数・45 語超の文・最長) と `measure_trial_book.py --select <file の節「## N.」>` の値を並べた表を出す。

## Why

Codex は 12-21 に 30 本超の比較案を 1 本 1 PR で送り、どれも docs/files の写しを持たないので Check 108 / 413 で赤かった。1 本ずつ列に流すと列が Codex で埋まる。議題 137 (5/0/0・2026-12-21) で、機械層がこの道具で束ねると決めた。束の PR は各 issue を Closes し、元の PR は束の merge の後に統合が束を指すコメントで閉じる。

## How

`python3 .github/scripts/bundle_trial_prs.py --open` (開いている PR のうち差が dir の中かその docs/files の写しだけのもの全部・Codex が足した写しは中身を保ち、議題 137 の条件の文「未採用の比較案…」が無ければ「## Why」の頭に足す) か、PR の番号を並べる。作業ツリーは origin/main の上の新しい branch で、汚れていないこと。dir の外を触る PR と cherry-pick が止まる PR は飛ばして名指す。`--self-test` は自己申告と道具の出力の読み取りの doctest。

## Constraints

自己申告の読み取りは 12-21 の Codex の書き方に合わせた正規表現で、書き方が変われば「読めない」と出す (一致とはしない)。道具の値は束の base の 1.6 草案に当てたもの。中身 (効果が同じか) は見ない —— 採否は 1.7 の作業場が議題 136 の物差しで決める。

## Change impact

README の表と写しの文は議題 137 の 4 人の条件 (未採用・人も法律家も起草していない・提出する本文の一部でない・1.7 は確定していない・名の 1.7 は作業場の名でない) を持つ。文を変えるときは議題 137 の行と照らす。

## Audience-specific notes

- 統合: 束の PR を列に入れ、merge の後に元の PR を閉じる。
- 機械層: 1.7 の全数の表を作る時に、各 file を 1.7 の草案で測り直す。

- 2026-12-21: 元の PR の file（docs/files の写しを除く）が全部 main に既に在れば束ねない（`landed`）。中身も同じなら「閉じてよい」、違えば「束の後の push —— --stale で見る」と出す。束ねる PR が 0 本なら README を作り直さずに rc=2 で止まる。束 4（#10101）の merge の後、閉じの列を待つ元の 22 本を `--open` がもう一度束ねかけた。

- 2026-12-21: README の上の段の番号の無い file の行は `side_line` が作る。この回の `--side` で置いた Codex の比較表だけに出どころを書き、他はいまの README の行を写す（無ければ出どころを決めつけない行）。本文の FIX-FORMS.md（PR 10129）が、次の束で「Codex の比較表」と書かれる形だった。

- 2026-12-22: 出力の末尾に、束の PR の本文へ貼る「Closes #N」の行（元の PR の本文から `closes_lines` が組む・番号の順・重複なし）と、Closes を持たない元の PR を出す。束 6a は Closes の行を手で組んで番号を落とし、GitHub が結んだ issue 0 本のまま merge された。

- 2026-12-22: README の一覧の表で、この束に無い file の行の出どころを古い README から引き継ぐ（`old_sources`）。それまでは束を重ねるたびに直前の束の PR 番号が「前の束」へ消えた（束 6d で 6c の 68 行が消える形を手で戻した）。既に「前の束」の行は戻らない（PR 番号は元の PR と束の PR の本文に在る）。

- **2026-12-23（本文が名指す道具）**: `named_scripts(body)` と、束ねた後の「本文が名指して束の木に無い道具 N」の段を足した。E 系の 4 本（#10964・#11001・#11076・#11208）の本文が、まだ届いていない `docs/architecture/acd-1.7-trials/check_effects.py` を再現のコマンドに書いていて、束 6f のときに手で見つけた（統合の依頼で、英文再構成の波から機械で見る）。対照: その 4 本の本文に当てると 4 本とも拾い、英文再構成の 83 本の本文（名指すのは `measure_trial_book.py` だけ）では 0。読むのは `python3 [-I …] <path>.py` の形だけで、`python3.12` や `-c` は拾わない。
- 2026-12-24（機械層・統合の頼み）: 既に在る README は作り直さず、`merge_readme` が、一覧の表に無い file の行と、上の段に無い番号の無い file の行だけを足す。既に在る行は触らない。作り直す形は、手で足した注（701・801 / 802・809 の行）を消した（12-23 の局所照合の束）。表の無い README（初めての束）は `readme_text` で作る。
- 2026-12-25（機械層・統合の指摘）: `sweep_mirrors` —— dir の全部の file（下の階を含む・.py や .json も）のうち、docs/files の写しの無いものだけに写しを作る。前は直下の *.md の写しだけを作り、Codex が写しを付けなかった波（QZ の記録 10 本と check_quote_options.py）で束の CI が赤くなった。既に在る写しは触らない。`sweep_what` が写しの What の 1 文を作る（doctest 3 例）。
- 2026-12-24（機械層・オーナーの依頼 12-24）: `sweep_what` が作る写しの文の頭に「作成: <名>」を入れる。名は file が名乗るもの（`_lib_authoring_ai.authoring_ai`）。前は「Codex の」と決め打ちで、Muse や Duet の file でも Codex と書いた。file が名乗らないときは、その旨を書く（Check 98b が拾う）。自己検査を Check 489 の表に足した（それまで表に無く、doctest は CI で回っていなかった）。
- 2026-12-25（機械層・統合の注文）: `fetch_heads` —— PR の head を、PR ごとの `git fetch` ではなく、200 本ごとに 1 回の fetch（refspec を並べる）で取る。自動メンテナンスもこの呼び出しでは切る。前の形は fetch のたびに `git maintenance run --auto --detach` を起こし、300 本の束で repack が 243 本重なって load average が 345 になった。
- 2026-12-25（機械層）: `landed` が PR の起点の中身も見る。main の中身が起点と同じなら、main に在る file への本物の直しとして束ねる。前は #17745（`check_boundaries.py` の直し）を「束の後の push」と読んで飛ばした。
- 2026-12-25（機械層）: path を `-z` で読む（`paths`）。日本語の名の記録 2 本（LC17）を「dir の外」と読んで飛ばしていた。`fetch_heads` は、head の ref が GitHub から消えた PR を外して続け、番号を名指す（#17233 の 1 本で 200 本の fetch が止まった）。

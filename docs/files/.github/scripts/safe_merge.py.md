---
file: .github/scripts/safe_merge.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: CLAUDE.md §5 (AI2AI handoff-first commit/PR discipline・rebase merge) / .github/scripts/check_repository_consistency.py (重ねた形で回す検査)
---

# .github/scripts/safe_merge.py

## What

PR を「いまの main に重ねた形」で consistency check に通してから、`gh pr merge --rebase` する手回しの道具。

1. PR の head と origin/main を取得する。
2. 一時的な worktree（detached）を origin/main に作り、PR の head を merge する。衝突したら止まる。
3. その worktree で `check_repository_consistency.py` を回す。成功終了と完了行の両方を要求し、赤または未完了なら診断を出して止まる。
   PR が確定の道具・草案の Check・LICENSES/ の文書（rounds/ を除く）を触るなら、同じ worktree で確定の予行（`rehearse_version_freeze.py`・約 36 秒）も回し、一覧の外で止まれば止まる（2026-11-24 に道具の面、2026-11-26 にドシエの文を足した・議題 36: 468a は「N.M の草案」と引いた逐語を確定の後に本文へ当てるので、文書だけの PR が次の確定を止めうる）。
   予行が赤のときは、main だけでも予行を回し、終了コード 1・空でない既知 ERROR・標準エラー無しが両方で揃い、現在の ERROR が main の集合内にある場合に限り「帰属は main」と書く（PR が足した赤だけで止まる・59 の条件）。止まった赤は、どの Check のどの行かを 1 行ずつ出す（3f・6c の条件）。
4. PR の CI が緑で、確かめている間に main が動いていなければ merge する。main が動いていたら新しい main に重ね直して回し直す（最大 3 回）。

`--dry-run` は 4 の merge をしない。書込みを伴う `--reland` との併用は引数エラーで停止する。`--resolve` はローカルの衝突ファイル専用で、PR 用のオプションとの併用を認めない。未知のオプション・省略形・不正な PR 番号は Git や GitHub を呼ぶ前に終了コード2で拒否する。`--help` もリポジトリへアクセスせず表示する。worktree は止まった場合も必ず消す。

`--reland`（2026-11-15・50 の依頼）は、3 で衝突したときに、安全に決められる衝突だけを解いて出し直す。手順は次のとおり。

1. いまの main から `<branch>-reland` を作り、PR の commit を cherry-pick する。
2. diff3 の元の行から片側だけの変更と分かる塊は、その変更を採る。`docs/architecture/file-size-budget.md` の第 2 セル（実測行数）だけの違いは main 側を採り、後で実測から書き直す。条番号・法令年・版・予算上限は自動選択しない。両側が独立して足した行は両方を残し、同じ key の意味が異なる表の行、削除と訂正、元の行を確認できない塊は止める。
3. 載せ直した形で consistency を回し、緑なら push して新しい PR を出し、元の PR を閉じる。merge はしない。新しい PR の CI を待ってから、もう一度 safe_merge で入れる。

同じ日に、50 の指摘で次の 3 点を足した。

- `--reland` の前に、`<branch>-reland` の local / remote の branch と、それを head にする open PR を見る。在れば「既に載せ直し中」と言って止まる（統合役と作者が同時に回すと、2 人目が traceback で落ちた・#3138）。
- merge が「Merge already in progress」で失敗したら、15 秒待って状態を読み直す（#3139 で 50 と重なった）。
- `validate-level-constraints` が checks に無ければ、「Architecture pipeline が起動していない」と言って止まる。trigger の取りこぼしがその日 4 回あり、CodeQL 系だけが緑だと「CI 緑」に見えた。

その日、5 本が rounds/README の在庫・長さの行・AS-OF の件数だけで衝突し、そのたびに手で載せ直した。push 済みの branch は rebase しないので、新しい branch と新しい PR を作る。古い main から runbook の数だけを変えた commit を作り、push と gh を差し替えて、最後まで通ることを確かめた。


2026-12-21: `--reland` は push の前に `reland_drift` で、載せ直した差（`git diff -U0 origin/main HEAD`）と元の PR の差を file ごとに比べ、数字以外で食い違えば STOP する。足した行と消した行を数字を均して数え、同じ形の +1 −1（数の行の同期）は打ち消す。#9308（CLAUDE.md の 1 行の置き換え）が #10037 に載せ直されたとき、衝突の解き方が置き換えを足しに変え、§7 の段が 2 重のまま緑で merge された（統合が Check 495 の byte の ADVISORY で気づいた）。対照: #9308 → #10037 は `['CLAUDE.md']`、#10094 → #10100（予算表の行数の同期だけ）は `[]`。逆側: 数字だけの差は見ない —— 条番号・errata の番号・取り置きの番号の取り違え（§5.5 → §5.6・E107 → E108）が載せ直しで落ちても、ここでは捕まらない（名で絞らないのは、AS-OF・在庫・長さの行の正しい載せ直しを止めないため）。
## Why

2026-11-15、5 人が並行して PR を merge していた。rounds/ に受領文を足す 2 本は、どちらも README の在庫見出しを「444」にしてそれぞれ緑で merge された。その結果 main の Check 465 が 444 / 445 で赤になり、その後に出た無関係な PR（#3060）の CI まで落ちた。PR の CI は PR を出した時点の main と重ねて回るので、merge の直前の main とは重ねていない。

## How (usage)

```bash
python3 .github/scripts/safe_merge.py 3060            # 確かめて merge する
python3 .github/scripts/safe_merge.py 3060 --dry-run  # 確かめるだけ
```

## Constraints
- 2026-12-23: git の呼び出し（`ROOT`・`run`）と巻き戻しの守り（`revert_check`・`revert_selftest_errors` と `_diff_lines`・`_sentences`・`_sentence_revert`）は `_lib_merge_git.py` へ無改変で移した（893 → 740 行）。ここは同じ名前で import し直すので、main・overlay_check・reland は呼ぶたびにここの globals から引き、`command_mode_errors` と `_selftest_writer_arguments` の差し替え（run・revert_check）は今までどおり効く。
- file の頭（40 行以内）の `last-updated:` の 1 行と空行だけの衝突の塊は、新しい日付の側を採る（同じなら main 側・`date_line_only`・2026-12-02・統合の依頼: 列の STOP の半分以上がこの型だった）。Check 507 が 4 例で、mutation 1 本が「古い側を採る」退行で守る。

- 未知オプションをGit/ghや衝突fileへ触れる前に exit 2 で拒否する。--resolve / --dry-run / --reland は択一で、--resolveには対象fileだけを渡す。確認指定と書込モードの混在を黙って優先しない。

- **`--reland` で新しい PR を出したら終了コードは 3**（最後の行 `RELANDED <旧> <新>`）。新しい PR は列に入っていないので、列を回す人が末尾に足す（2026-11-29・#4348 の載せ直しの #4360 が列から落ちた）。
- 回すのは consistency だけで、verify の全段（lint・e2e）は回さない。並行の merge で壊れるのは、数と参照の照合だからである。e2e は PR の CI が見る。
- force-push、rebase した branch の push、auto merge はしない。衝突したら、新しい branch へ cherry-pick して出し直す（PR branch へ main を merge しない規律と同じ）。
- 1 回の確認に 1〜2 分かかる。その間に main が 3 回続けて動いたら止まる。

## Change impact

- `check_repository_consistency.py` の出力の形（`ERROR:` で始まる行）を変えると、赤の判定と表示が変わる。

巻戻しの検出では、commit の件名を同一性の根拠にしない。同じ件名の PR が別の commit の修正を消しても、最近の main の追加行・削除行と PR の実差分を比較する。共通の履歴は merge-base で区切る。3 行以上・半分以上の双方向の置換、移動した行の除外、日数の範囲は従来どおりなので、すべての巻戻しを検出する保証ではない。`--allow-revert` による意図した巻戻しの扱いも保持する。

Check 507 から `revert_selftest_errors()` の実 Git 7 対照を実行する。同件名と別件名で同じ巻戻しを検出し、前向きの変更、変更なし、行の移動、別ファイルの追加、閾値未満の部分置換は除外する。一時リポジトリだけを使う。

## Audience-specific notes

### For AI agents（次担当）

- 他のセッションの PR が多い時間帯は、`gh pr merge` を直接呼ばずにこれを使う。

### For human engineers（新卒レベル）

「この PR を今の main に入れたら検査が通るか」を、一時的な作業コピーで試してから取り込む道具。

### For third parties / auditors

merge の直前の main との組み合わせを検査した記録は、出力の `OK: #N (head) をいまの main (base) に重ねて consistency は緑` の行に残る。

- **両側が同じ行を書き換えた衝突は止まる（2026-11-16・1c の報告）**: --reland は `merge.conflictStyle=diff3` で cherry-pick し、衝突の塊の元の行（base）を読む。元の行が main 側にも PR 側にも残っていなければ、両側が同じ行を書き換えたので「行を足した」とは扱わず STOP する。T77 の載せ直し（PR 3398）では、30 が PR 3396 で直した submission-osd の OSD 5 と §11.3 の行が、PR 側の古い理由の行と並んで残り、古い形が戻った。直した道具で同じ cherry-pick を再生すると STOP する（旧版は「解いた」）。現在の自動選択は実測行数の差に限定する。同じ path でも内容が異なる行は捨てずに止める。追加の判断には diff3 の元の行が必要で、空の base は新規追加、base の節自体が無い形は未確認として区別する。

## 衝突解決の回帰確認

Check 507 は条番号・法令年・予算上限・同じ根拠 path の異なる説明・削除と訂正・TSV の両側訂正を未解決として止めることを確かめる。片側だけの訂正・削除、予算表の実測行数、同じ月の異なる受領文の追加は正常対照として残す。`--resolve` は対象 path を repository 相対へ正規化し、解けない塊があれば file 全体を変更しない。
- **両側が同じ行を書き換えた衝突は止まる（2026-11-16・1c の報告）**: --reland は `merge.conflictStyle=diff3` で cherry-pick し、衝突の塊の元の行（base）を読む。元の行が main 側にも PR 側にも残っていなければ、両側が同じ行を書き換えたので「行を足した」とは扱わず STOP する。T77 の載せ直し（PR 3398）では、30 が PR 3396 で直した submission-osd の OSD 5 と §11.3 の行が、PR 側の古い理由の行と並んで残り、古い形が戻った。直した道具で同じ cherry-pick を再生すると STOP する（旧版は「解いた」）。数だけの違い・path の行（main 側）・元の行の無い追加は従来どおり解く。

## 未実行・途中停止を緑と扱わない

consistency と確定の予行は成功コードに加えて各道具の完了行を要求する。変更 file の取得失敗は予行不要として扱わずに止める。予行の traceback や空の ERROR 集合は main の既知エラーへ帰属させず、stderr と終了コードを表示する。載せ直しでも sync の失敗と consistency の途中停止を push / PR 作成の前に止める。Architecture の必須 job は `SUCCESS` を要求し、`SKIPPED` / `NEUTRAL` を実行済みとして扱わない。純粋な結果判定の対照は `python3 -m doctest .github/scripts/safe_merge.py` で実行できる。

**2026-11-30・操作モードの対照**: `command_mode_errors()` が実際の `main()` を20条件で呼ぶ。Git/GitHub の操作は差し替え、衝突解決だけは一時ファイルで確かめる。誤記やモードの併用で merge・PR 作成・ファイル書換えへ進まないことと、明示した正常な操作を保持することを Check 507 から検査する。

## 489 の時間切れを CI に委ねる口（議題 133・2026-12-20）

env `SAFE_MERGE_DEFER_489_TIMEOUT=1` のときだけ働く。重ねた consistency の赤が Check 489 の「60 秒で終わらない」だけで、head の SHA の CI の 489 が同じ本数で緑なら、STOP の代わりに `DEFERRED-489:` の行を出して先へ進む。merge の前に PR へコメントを残す。条件と閉じる時の数は `_lib_defer489.py` の docstring。既定では閉じている（env が無ければ、今までどおり STOP）。
- 2026-12-25（機械層）: 合成の対照（`command_mode_errors`・Check 507）に、PR ゲートの本体が SKIPPED と FAILURE の PR を足した。本体は SUCCESS 以外を全部止める（ほかの check は SKIPPED を通す）が、その形を当てる対照が無かった。job の条件で個別の PR の CI を飛ばす案（議題 172）の前に置く。
- 2026-12-25（機械層・議題 172）: 外の AI の個別の PR（head が `codex/`・`acd17/`）を、check の色を見ずに断る。`--reland` も断る（名を引き継ぐので）。
- 2026-12-27（機械層）: `LICENSES/ACD-*-GATE.md` の固定の印を打つ PR は、印の since が main に入れる日（UTC）と同じでなければ止める。rebase が commit の日を入れた日に書き換えるので、日付をまたぐと、固定した物が「後で動いた」と数えられて 7 日の数え直しになる（#21656 が、検査が緑のまま日付をまたいだ）。

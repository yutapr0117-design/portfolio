"""
checks_license_dossier.py — ACD-1.0 ドシエ (LICENSES/) の自己整合を守る Check 群

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES

**なぜ独立した module なのか**: `checks_governance_sync.py` (統治文書の同期) から 2026-09-05 に
切り出した。同日にドシエ側の Check が育って元 module が 966 行に達し Check 52 の advisory (950)
が鳴ったため —— **圧縮で黙らせず、いま触っている塊を切り出す**（CLAUDE.md §7 に繰り返し
記録されている応答）。守っている invariant は 1 つの族である: **ドシエは自分自身について
事実を述べており、その事実は実測と一致する**（投稿先 / 到達性 / 入口の言語 / 自己申告の件数 /
日付の鮮度）。

  458. **投稿先 (venue) の記録が単一ソースと一致すること** (BLOCKING): ライセンスの
       (FROZEN.md が無いときだけは ADVISORY の skip のまま —— 2026-11-30 の議題 45 で「対象が無いと skip する枝」を RED に
       揃えたとき外した。FROZEN.md はオーナーが結果を伝えたときに消して凍結を解く file で、無いことが正当な状態でありうる)
       「いまどこへ出しているか」は `LICENSES/FROZEN.md` の `VENUE-DATA` marker を単一ソースと
       し、状態を述べる各ファイルがそれと一致することを強制する。2026-08-26 の 1 日で venue の
       記録が **2 度 drift した** (「SPDX / OSI へ申請」→ `license-review` と誤記 →
       実際は `license-discuss`)。状態の記述が 10 ファイルに散らばっているため、1 箇所直しても
       残りが古いまま残る。**しかも venue の取り違えには実害がある** —— `license-discuss` は
       OSI の一般的な議論リストで**承認申請の窓口ではない**ので、「申請済み」と記録すると
       **まだ何も申請していない**ことに誰も気付けなくなる。
       458a = 宣言された venue が各 status ファイルに現れること。
       458b = **別の venue へ「投稿済み」と主張していないこと** (手順の記述や将来の窓口として
       名前が出るのは正当なので、`投稿済み` / `submitted` と同一行で結ばれている場合だけを
       違反とする)。(BLOCKING)
  459b. **索引の冒頭に英語の入口案内があること** (BLOCKING): `LICENSES/README.md` は GitHub が
       ディレクトリを開いたときに**自動描画する landing page** でありながら、実測 (2026-09-05) で
       **英語の文が 1 つも無かった**。英語の入口 `REVIEWERS.md` への言及は日本語の表のセルの中に
       あり、日本語を読めない審査者はそのセルを他と区別できない。#53 が同じ誤りを 1 階層下で
       直したのに、**審査者が実際に着地するページは誰も見ていなかった**。全訳はしない方針なので
       冒頭 20 行に英語ブロックが 1 つあることだけを縛る。(BLOCKING)

  459. **`LICENSES/*.md` が索引から到達できること** (BLOCKING): `LICENSES/README.md` を
       入口とし、同ディレクトリの `*.md` がすべて実際のリンク宛先であることを強制する。
       **到達できない文書は無いのと同じ**である —— ライセンス周辺文書は「疑問がリポジトリを
       見れば潰せる」ことを目的に増えており、**入口に載らない文書はその目的を果たさない**。
       実測 (2026-08-27) では orphan は 0 件だったが、**入口が存在しないため将来 orphan が
       生まれても誰も気付けない**状態だった。Check 361 / 408 / 454 と同じ
       「実在 ⟹ 登録」族の、ライセンス文書面。(BLOCKING)
  467d. **LICENSES/*.md の 1 つの表の中で、先頭 150 字が同じ行が 2 度出ないこと** (BLOCKING): SUBMISSION-MATERIALS §2 の
       「| 長さ |」の行が 11-16 の T77 から 2 行に重なり、sync_stated_counts が両方を揃え続けたので、Check 460 (x) は 13 か所として
       通っていた (2026-11-20・50 が #3818 で外した)。表は連続する "|" の行の塊で、見出しの行と区切りの行は数えない。別の表に
       同じ行が在るのは正しい (案と採用の文の 2 つの表など)。CHANGELIST の語数内訳では、異なる数を持つ同名の束も拒否する。
  467. **発信を止めているかどうかの記録が単一ソースと一致すること** (BLOCKING): 2026-09-09 に
       OSI Moderators が両リストへ「AI が全部または大半を書いたと疑われる投稿は拒否する」と
       投稿したため発信を止めた (`against.md` #119 / `ACD-OSI-BOTTLENECKS.md` B14)。
       停止は **4 面**に書かれている —— 提出パケット §B.0 の停止バナー / 入口ページ `REVIEWERS.md`
       の Status / `REVISION-PROTOCOL.md` のゲート 0 / `STATUS.md`（生成器が描画）。
       **単一ソースは `FROZEN.md` の `POSTING-STATUS` marker**（`active` / `paused <YYYY-MM-DD>`）。
       venue が 1 日で 2 度 drift した Check 458 と**同じ族**で、しかもこちらは**両方向に危険**である:
       止めたのに面が残っていなければ次のセッションが送りかねず、**再開したのにバナーが残れば
       送れるのに送らない**。marker が `paused` なら 3 面の marker 文字列の存在を、`active` なら
       不在を強制する。**文言の質は見ない**（それは散文の判断である）。**467b は同じ形を凍結に与える**
       —— **凍結は一度だけ解除される**（オーナーが結果を伝えたときに `FROZEN.md` を削除する）ので、
       その 1 回が面の掃き忘れの最も起きやすい瞬間である。`FROZEN.md` が無いのに「凍結中」と
       述べている面が在れば RED。**凍結中は何も要求しない**（Check 453 が pin を守っている）。(BLOCKING)
       **(467c・2026-09-24)** marker が `active` のあいだ、`LICENSES/` の文書と草案が発信の停止を
       **現在形で述べていない**こと。467 の状態の面は `REVIEWERS.md` の 1 面だけで、**再開から 7 日後も
       入口 `README.md`・議論ログ・PEER-REVIEW-WATCH の冒頭 3 面と 1.2 草案が「停止している」と
       述べていた**（`against.md` #195 が 3 面を直したが、同じ class の残りは面を列挙する方式では
       見えなかった）。**列挙ではなく文言で全体を掃く。** 過去の出来事として記録する file
       （against / BLIND-SPOTS-LOG / AUDIT-LEDGER / MACHINE-SURFACES-AUDIT）は対象外。

  466. **審査者への案内が、表紙の先頭に在ること** (BLOCKING): 送った文面は GitHub リポジトリを
       指しているので `README.md` は審査者の入口である。その「どこから読めばよいか」の案内は
       2026-09-07 まで **11,024 文字・214 行下**にあり、手前は 30 秒要約・日本語の実績節・
       AI エージェント向け 4 ブロック・宣言だった —— **どれもその読み手のために書かれていない**
       (`against.md` #94)。この族 (#58 / #66 / #93 / #94) は 2 日で 4 例出ており、機序が毎回同じ
       である: **入口ページは最後に書かれて最初に読まれ、読者層を 1 つ足すたびに前の読者層の
       pointer が下へ押される**。位置は宣言ではなく副作用として動くので人の注意では止まらない。
       **marker の有無と byte offset だけ**を見る (文言の質もリンク先の中身も見ない)。

  465. **`rounds/` の在庫申告が、実際に置かれている file と一致すること** (BLOCKING):
       `LICENSES/rounds/` は「何と言われたか / 何と言ったか」の記録が drift しないためだけに
       在るディレクトリなのに、その README は 2026-09-06 まで **「いまの状態: 空である」** と
       書き続けていた —— 送信文を置いた当日から偽で、記録の入口が中身について偽を述べていた
       (`against.md` #89)。原因は状態を *宣言* して *導出* していなかったことなので、文言では
       なく**導出との照合**で守る。見出しの件数と在庫表の行数の**両方**を実 file 数と突き合わせ、
       中身があるのに「空である」と述べていないことも見る。file 名の列挙までは求めない
       (在庫表は日付と相手で引けることに意味があり、列挙は読者価値のない列を増やす)。
       共通の在庫更新も一時分冊の6対照で検証し、並行追加や書込失敗で既存行を失う退行を止める。

  464. **`errata.md` の全 `E<n>` が、次版の変更リストに現れること** (BLOCKING):
       1.0 は凍結中で、欠陥を見つけても直さず記録する運用である。**その記録の行き先が
       4 か所以上に散っていた**（errata / review-responses-meta の「1.1 で足すかもしれない候補」/
       review-responses-clauses の「1.1 候補」/ discussion-log の帰結値）。オーナーの運用方針は
       「**届いた議論をそのまま全部取り込んだ改善版を出す**」で、**議論中に貯めたものも同じ入力**
       である。議論が終わってから 4 か所を回って集める手順は必ず落とすので、
       `ACD-<版>-CHANGELIST.md` を集約点とし、**errata の全件がいずれかの版の変更リストに現れること**を
       強制する（2026-09-18 から版に依らない形。1.1 を確定した後は 1.2 で閉じた errata が 1.1 の表に
       無いのが正しいため。旧 docstring は 1.1 決め打ちのまま残っていた —— 2026-09-29 訂正）。
       内容の複製は要求しない（複製は drift する）—— **落ちていないこと**だけを見る。(BLOCKING)
       **464b** (ADVISORY・2026-11-30・72 の観測・統合の判断): errata の題の版の範囲（「(1.0 to 1.4)」「(all versions)」
       「(1.4)」「from 1.4 on」「and in part 1.4」）が、いま適用している版（LICENSE の SPDX-License-Identifier）を含むのに、
       その版の逐条（`ACD-<版>.clause-reference.md`）が `E<n>` を引いていない行を数える。2026-11-30 に 1.4 の逐条から E87〜E96 の
       9 件が落ちていた（72 が手で見つけ #4781 で足した）。版は 1.4 と書かず適用中の ID から導く（確定の日に古い逐条を見続けない）。
       範囲を題の文字列で読むので、範囲の書き方が増えたら読みを足す。範囲の印の無い古い行は判定しない。

  461c. **`LICENSES/*.md` がすべて `last-updated` を宣言していること** (BLOCKING):
       461b（stale 検査）の被覆は「その項目を持つファイル」で定義されており、
       frontmatter を持たないファイルは**黙って対象外**になる。実測 (2026-09-05):
       20 件中 3 件が frontmatter を持たず、それが提出物そのもの / 凍結と venue の
       単一ソース / 提出可否の判断という、**最も鮮度が load-bearing な 3 件**だった。
       461b は 17 件しか見ずに「stale なし」と緑を出す —— skip-on-missing が被覆の穴を
       無音にする形。被覆は時間で動かない静的な性質なので BLOCKING にできる。(BLOCKING)

"""
import re
from _lib_applied_license import applied_acd_match
from _lib_dossier import AGAINST_FILES, errata_text  # register (against) の file の一覧は 1 か所
import json
import os
import subprocess
import datetime as _dt461


def _submission_claim458(window: str) -> bool:
    """投稿先の直後40字にある既知の投稿済み表現を読む。曖昧な文の真偽は推定しない。"""
    # 別の文・別の投稿先の提出済みを、この投稿先の状態へ結び付けない。
    window = re.split(r"[。！？]|[.!?](?=\s|$)|license-(?:discuss|review)", window, maxsplit=1, flags=re.I)[0]
    claim = re.search(r"投稿済み|提出済み?|submitted", window, re.I)
    if not claim:
        return False
    # 「へは」は話題を示す助詞で、否定ではない。not は submitted の直前の場合だけ読む。
    negative = re.search(r"まだ|出していない|未実施|未投稿|ではない|でもない|not sent|not yet|has not|nothing"
                         r"|\b(?:not|never)\s*$", window[:claim.start()], re.I)
    # 「提出済みではない」のように、既知の語の直後に付いた明示の否定も保持する。
    after = re.match(r"\s*(?:ではない|ではありません|でない|じゃない)", window[claim.end():])
    return not (negative or after)


def _submission_regressions458() -> list[str]:
    cases = [
        ("へは提出済み。", True), ("へ提出済み。", True), ("に投稿済み。", True),
        (": submitted on this date.", True), (": Submitted on this date.", True), (": SUBMITTED.", True),
        (": not submitted.", False), (": NOT SUBMITTED.", False), (": Not Submitted.", False),
        (": not yet submitted.", False), (": has not been submitted.", False), (": never submitted.", False),
        ("へはまだ出していない。", False), ("へは未投稿。", False), ("へはまだ提出済みではない。", False),
        ("へは提出済みではない。", False), ("へは提出済みではありません。", False),
        (" is the future venue.", False), ("", False),
        ("へは未提出。license-discuss へ提出済み。", False), ("へは未提出。補足資料は提出済み。", False),
        ("へは提出済み。license-discuss へ未提出。", True), ("へは提出済み。別件は未提出。", True),
        ("へは未提出、license-discuss へ提出済み。", False), ("へは提出済み、license-discuss へ未提出。", True),
        (": pending. Notes submitted.", False), (": Submitted. Notes not submitted.", True),
        (": pending! Notes submitted.", False), (": pending? Notes submitted.", False),
        (" 1.4 was submitted.", True), (" 1.4 was not submitted.", False),
    ]
    return [f"投稿済み表現の対照 {i} が不一致" for i, (text, expected) in enumerate(cases, 1)
            if _submission_claim458(text) != expected]


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    warnings = ctx.warnings

    # ── 458. 投稿先 (venue) の記録が単一ソースと一致すること (BLOCKING) ────────────────
    # FROZEN.md の `VENUE-DATA` marker を単一ソースにする。venue が変われば marker を変える
    # だけで、残りは CI が「ここも直せ」と指す。
    _frozen458 = ROOT / "LICENSES" / "FROZEN.md"
    if not _frozen458.exists():
        warnings.append("Check 458: LICENSES/FROZEN.md が無い (凍結解除済み?) — venue 整合を skip")
    else:
        _ftxt458 = _frozen458.read_text(encoding="utf-8")
        _m458 = re.search(r"<!--\s*VENUE-DATA:\s*(\S+?)\s*-->", _ftxt458)
        if not _m458:
            check(False, "", "Check 458: FROZEN.md に VENUE-DATA marker が無い "
                             "(投稿先の単一ソースが失われている)", blocking=True)
        else:
            _venue458 = _m458.group(1)
            _status458 = [
                "LICENSES/FROZEN.md",
                "LICENSES/READY-TO-SUBMIT.md",
                "LICENSES/REVIEWERS.md",  # 状態の節を持つ、最も読まれる面 (2026-11-07 まで一覧の外だった)
                "LICENSES/ACD-1.0.submission.md",
                "LICENSES/ACD-1.0.review-responses.md",
                "CLAUDE.md",
                # **`LICENSE` が「rationale はここ」と指している先**であり、header block で
                # status を述べている。2026-09-06 まで走査対象に入っておらず、その header は
                # **「本文はまだ freeze していない」と書いたまま**だった —— 同じ文書の本文が
                # 「凍結中で一切変更していない」と述べているのに、である。採用を検討する人が
                # `LICENSE` から辿る唯一の設計文書なので、status を述べる面として縛る。
                "docs/architecture/acd-license-rationale.md",
                # **リポジトリの表紙**。バッジ直下の呼びかけが「OSI の `license-discuss` の
                # スレッドから来たなら」と現在の venue を名指ししている。venue が動けばこの 1 行は
                # stale になり、**新しい窓口から来た審査者が、来ていないスレッドの名前を読む**。
                # 最も読まれるページなので、状態を述べる面として縛る。
                "README.md",
            ]
            _missing458, _false458 = [], _submission_regressions458()
            _others458 = {"license-discuss", "license-review"} - {_venue458}
            for _rel458 in _status458:
                _p458 = ROOT / _rel458
                if not _p458.is_file():
                    _missing458.append(f"{_rel458} (file 不在)")
                    continue
                _t458 = _p458.read_text(encoding="utf-8", errors="replace")
                if _venue458 not in _t458:
                    _missing458.append(_rel458)
                # 別 venue の名前が出ること自体は正当 (手順の記述・将来の窓口・対比)。
                # 違反は「別 venue **のすぐ後ろに**『投稿済み』が続く」形だけに限る。
                #
                # [FIX] 初版は「同一行に別 venue と『投稿済み』があり、行内に否定語が無ければ違反」
                #   としていたが、**非 vacuity 検証で素通りした** —— 誤 venue を『投稿済み』と
                #   書いた行に、無関係な否定語 (別の節の「でもない」) が同居していたため抑止された。
                #   行という単位が粗すぎたのが原因なので、**近接** (venue の直後 40 字以内) で見る。
                #   間に否定語が挟まる `license-review へはまだ出していない` は違反にしない。
                for _o458 in _others458:
                    for _mo458 in re.finditer(re.escape(_o458), _t458):
                        _win458 = _t458[_mo458.end():_mo458.end() + 40]
                        if not _submission_claim458(_win458):
                            continue
                        _ctx458 = _t458[max(0, _mo458.start() - 20):_mo458.end() + 40]
                        _false458.append(f"{_rel458}: …{_ctx458.strip()[:70]}…")
            check(
                not _missing458,
                f"Check 458a: 宣言された投稿先 '{_venue458}' が status を述べる "
                f"{len(_status458)} ファイルすべてに現れる",
                (f"Check 458a: 投稿先 '{_venue458}' を述べていないファイルがある: {_missing458}。"
                 "状態の記述が散らばっていると 1 箇所直しても残りが古いまま残る "
                 "(2026-08-26 に 2 度 drift した)。FROZEN.md の VENUE-DATA を単一ソースとして揃えよ"),
                blocking=True,
            )
            check(
                not _false458,
                f"Check 458b: 宣言外の venue へ「投稿済み」と主張しているファイルが無い",
                (f"Check 458b: 宣言された投稿先は '{_venue458}' なのに、別の venue へ投稿済みだと"
                 f" 述べている箇所がある: {_false458[:3]}。**venue の取り違えには実害がある** —— "
                 "`license-discuss` は議論リストで承認申請の窓口ではないので、「申請済み」と"
                 "記録すると**まだ何も申請していない**ことに誰も気付けなくなる"),
                blocking=True,
            )

    # ── 459. LICENSES/*.md が索引 (README) から到達できること (BLOCKING) ───────────────
    # 到達できない文書は無いのと同じ。周辺文書は「疑問がリポジトリを見れば潰せる」ために
    # 増えており、入口に載らなければその目的を果たさない。
    import subprocess as _sp459
    from _lib_dossier_navigation import document_references as _refs459, navigation_selftest_errors as _probe459
    _idx459 = ROOT / "LICENSES" / "README.md"
    if not _idx459.exists():
        check(False, "", "Check 459: LICENSES/README.md (索引) が無い — "
                         "周辺文書への入口が失われている", blocking=True)
    else:
        _txt459 = _idx459.read_text(encoding="utf-8")
        _targets459, _ = _refs459(_txt459, _idx459)
        try:
            _ls459 = _sp459.run(["git", "ls-files", "-z", "LICENSES"], cwd=str(ROOT),
                                capture_output=True, text=True, check=True)
            _docs459 = [ln for ln in _ls459.stdout.split("\0")
                        if ln.endswith(".md")]
            _miss459 = [d for d in _docs459
                        if d != "LICENSES/README.md" and (ROOT / d).resolve() not in _targets459]
            _miss459 += [f"索引参照の自己対照: {label}" for label in _probe459()]
            check(
                not _miss459,
                f"Check 459: LICENSES/*.md {len(_docs459) - 1} 件がすべて索引 (README.md) から到達できる",
                (f"Check 459: 索引に載っていないライセンス文書がある: {_miss459}。"
                 "**到達できない文書は無いのと同じ**で、「疑問がリポジトリを見れば潰せる」という"
                 "目的を果たさない。LICENSES/README.md の表に行を足せ"),
                blocking=True,
            )
        except (OSError, _sp459.CalledProcessError) as _e459:
            check(False, "", f"Check 459: LICENSES の走査に失敗 ({_e459}) — 索引到達性を skip" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 459b. 索引の冒頭に英語の入口案内があること (BLOCKING) ─────────────────────────
    # **459 は「索引に載っているか」しか見ない。** 実測 (2026-09-05): LICENSES/README.md は
    # GitHub がディレクトリを開いたときに自動描画する landing page でありながら、**英語の文が
    # 1 つも無かった** (日本語 885 字 / Latin 1,248 字はすべて識別子・ファイル名)。英語の入口
    # `REVIEWERS.md` への言及は 30 行目の**日本語の表のセル**の中にあり、日本語を読めない審査者は
    # そのセルを他のセルと区別できない —— ファイル名から当てるしかない。
    # against.md #53 が「入口が『読める文書を読めない言語だ』と案内していた」を 1 階層下で
    # 直したのに、**審査者が実際に着地するページは誰も見ていなかった**。全訳はしない方針なので、
    # 冒頭に英語の 1 ブロックだけを要求する。
    _hd459 = "\n".join(_txt459.splitlines()[:20]) if _idx459.exists() else ""
    _head_targets459, _ = _refs459(_hd459, _idx459)
    check(
        ((ROOT / "LICENSES/REVIEWERS.md").resolve() in _head_targets459) and ("English" in _hd459),
        "Check 459b: 索引の冒頭 20 行に英語の入口案内がある",
        ("Check 459b: LICENSES/README.md の冒頭 20 行に、英語で REVIEWERS.md を指す案内が無い。"
         "**このファイルはディレクトリを開いた審査者が最初に見る自動描画ページ**であり、"
         "日本語しか無ければ英語の入口があること自体を伝えられない (#53 の 1 階層上・#60)"),
        blocking=True,
    )

    # 459c: 審査者向けの文書が英語の入口 (REVIEWERS.md) から辿れること (2026-11-15・50 の提案)。459 は README の索引しか見ず、
    #   QUESTIONS-FOR-PRACTITIONERS.md が入口から辿れなかった。本体は _lib_dossier.reviewer_map_misses
    from _lib_dossier import reviewer_map_misses as _rmm459c
    _n459c, _bad459c = _rmm459c(ROOT / "LICENSES")
    check(not _bad459c, f"Check 459c: 審査者向けの文書 {_n459c} 件がすべて REVIEWERS.md から辿れる",
          f"Check 459c: {_bad459c}。**審査者は英語の入口から読む**ので、そこから辿れない英語の文書は審査者には無いのと同じ",
          blocking=True)
    # 459c の前倒し (ADVISORY・2026-11-23・fc): 作業中の版の文書は 459c の対象外なので、確定の日に初めて RED になる
    #   (2026-11-22 に本体から分けた ACD-1.4-CHANGELIST-REVIEWS.md が reachable-via を持たず、確定の予行でだけ止まった)。
    #   確定の道具が作る次版の CHANGELIST も audience を写すので、確定の直後はこの ADVISORY が鳴るのが正しい (入口に足す合図)
    _drafts459c = [p for p in (ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")
                   if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(_drafts459c) == 1:
        _wip459c = f"ACD-{_drafts459c[0].name.split('-')[1]}-"
        _bad459cw = [b for b in _rmm459c(ROOT / "LICENSES", include_wip=True)[1] if f": {_wip459c}" in b]
        check(not _bad459cw, f"Check 459c (作業中の版): {_wip459c}* の審査者向けの文書は確定の後も REVIEWERS.md から辿れる",
              f"Check 459c (作業中の版): {_bad459cw}。確定の日に 459c が RED になる", blocking=False)

    # ── 461b. LICENSES/*.md の last-updated が極端に古くないこと (ADVISORY) ──
    # **初版は BLOCKING で「git の最終更新日以上」を要求し、CI で落ちた。** 設計が誤って
    # いた —— 日付を直す commit 自身が git 日付を進めるので、**書いた瞬間に 1 日ずれる**。
    # さらに全ファイルへ footer を足すような一括変更は、内容を変えていないファイルの git
    # 日付まで進めるため、**触っていない文書が「古い」と報告される**。
    #
    # 直す方向は 2 つあった。(a) 許容差を設ける (b) BLOCKING をやめる。**両方採った** ——
    # frontmatter の日付が意味するのは「**内容を最後に見直した日**」であって「最後に
    # 1 バイト変わった日」ではない。footer の追加で見直し日が動くのは誤りである。
    # よって **14 日以上の乖離のみ ADVISORY** で報せる。実害（#55: 最大 10 日ずれ）は
    # 検出できるが、機械的な一括変更では鳴らない。
    #
    # **shallow clone では測らない (2026-11-02)。** CI の actions/checkout は既定で fetch-depth 1 で、
    # `git log -1 -- <file>` は**すべてのファイルについて HEAD の commit**を返す。そのため CI では
    # 「実際の最終更新」が全部 HEAD の日付になり、申告が 14 日以上前のファイルは内容が変わっていなくても
    # 毎回 stale と報告されていた (実例: gap-census.md 申告 09-25 / 実際の最終 commit 09-25 が CI では
    # 「11-02・38 日」)。誤報しか出せない環境では測らず、**測っていないことを OK 行で明示する**。
    # 完全な履歴を持つローカルの `npm run verify` (CLAUDE.md §5 で毎増分必須) が実際に測る。
    #
    # **git の日付は UTC の日で取る (2026-12-19)。** 初めは `--date=short` で、作者の手元の時刻 (+09:00) の日を
    # 取っていた。日付を書く規律は `date -u` で、touch_last_updated.py もそれに合わせて UTC の今日を書く。
    # 手元の日のままだと、JST の 0〜9 時の commit は UTC の明日に数えられ、申告との差が 1 日ずれる
    # (統合とドシエの指摘・#9249 で touch が UTC の明日 12-20 を書いた)。
    _lu461 = []
    _lic461 = ROOT / "LICENSES"
    try:
        _shallow461 = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], capture_output=True,
                                     text=True, cwd=str(ROOT), timeout=20).stdout.strip() == "true"
    except Exception:
        _shallow461 = False
    if _lic461.exists() and not _shallow461:
        for _f461 in sorted(_lic461.glob("*.md")):
            _m461 = re.search(r"^last-updated:\s*(\d{4}-\d{2}-\d{2})\s*$",
                              _f461.read_text(encoding="utf-8"), re.M)
            if not _m461:
                continue
            try:
                _git461 = subprocess.run(
                    ["git", "log", "-1", "--format=%ad", "--date=format-local:%Y-%m-%d", "--", str(_f461)],
                    capture_output=True, text=True, cwd=str(ROOT), timeout=20,
                    env={**os.environ, "TZ": "UTC"}).stdout.strip()
            except Exception:
                continue
            if not _git461:
                continue
            try:
                _d1 = _dt461.date.fromisoformat(_m461.group(1))
                _d2 = _dt461.date.fromisoformat(_git461)
            except ValueError:
                continue
            if (_d2 - _d1).days >= 14:
                _lu461.append(f"{_f461.name}: 申告 {_m461.group(1)} / 実際の最終更新 {_git461} "
                              f"({(_d2 - _d1).days} 日)")
    check(
        not _lu461,
        ("Check 461b (ADVISORY): shallow clone なので測っていない (git log が全ファイルで HEAD の日付を返す。"
         "測るのは完全な履歴を持つローカル verify)" if _shallow461 else
         "Check 461b (ADVISORY): LICENSES/*.md の last-updated が 14 日以上 stale でない"),
        f"Check 461b (ADVISORY): last-updated が 14 日以上古いファイルがある: {_lu461[:6]}。"
        f"**古い日付は「更新されていない文書」に見せる**。内容を見直したら日付も直せ "
        f"(branch が書き換えた冊は `python3 .github/scripts/touch_last_updated.py --apply` で上げられる) "
        f"(1〜13 日の乖離は一括変更で普通に起きるので鳴らさない — 初版が BLOCKING で "
        f"これを見落として CI を落とした)",
        blocking=False,
    )

    # ── 461c. LICENSES/*.md がすべて last-updated を宣言していること (BLOCKING) ──────
    # **461b の被覆は「その項目を持つファイル」で定義されていた。** `if not _m461: continue`
    # なので、frontmatter を持たないファイルは**黙って対象外**になる。実測 (2026-09-05):
    # 20 件中 3 件が frontmatter 自体を持っておらず、しかもそれが
    # `ACD-1.0.submission.md`（提出物そのもの）/ `FROZEN.md`（凍結と venue の単一ソース）/
    # `READY-TO-SUBMIT.md`（提出可否の判断）という、**最も鮮度が load-bearing な 3 件**だった。
    # 461b は 17 件しか見ていないのに「stale なし」と緑を出す —— #885 と同型の
    # 「skip-on-missing が被覆の穴を無音にする」形である。
    # 被覆そのものは時間で動かない静的な性質なので BLOCKING にできる（461b を BLOCKING に
    # 戻すのではない —— 動くのは日付の側であって、項目の有無ではない）。
    _nofm461 = []
    if _lic461.exists():
        for _f461c in sorted(_lic461.glob("*.md")):
            if not re.search(r"^last-updated:\s*\d{4}-\d{2}-\d{2}\s*$",
                             _f461c.read_text(encoding="utf-8"), re.M):
                _nofm461.append(_f461c.name)
    check(
        not _nofm461,
        f"Check 461c: LICENSES/*.md がすべて last-updated を宣言 (461b の被覆が完全)",
        (f"Check 461c: last-updated を持たないライセンス文書がある: {_nofm461}。"
         "**461b は項目を持つファイルしか見ない**ので、宣言が無いファイルは stale 検査から"
         "黙って外れる (実測 2026-09-05: 提出物・凍結マーカー・提出可否判断の 3 件が"
         "そうなっていた)。鮮度を見せない文書は「更新されていない」とも「されている」とも"
         "読めない"),
        blocking=True,
    )

    # ── 464. errata の全件が次版の変更リストに現れること (BLOCKING) ─────────────────────
    # 凍結中の運用は「直さず記録する」であり、**記録の行き先が散ると議論の最後に落ちる**。
    # 集約点を 1 つにしても、人手で同期するかぎり必ずずれるので機械強制する。
    # 内容は複製しない (複製は drift する) —— `E<n>` の**出現**だけを見る。
    # **2026-09-18: 版に依らない形へ直した。** 初版は `ACD-1.1-CHANGELIST.md` を決め打ちしており、
    # **1.1 を確定させて作業場が 1.2 へ移った瞬間に、1.2 で閉じた errata を「落ちている」と報告した。**
    # **確定手順 (§0.13) が列挙していた「版に紐づく Check」に 464 と 468e が入っていなかった** ——
    # **列挙は、列挙した時点で見えていたものしか含まない。**
    _er464 = ROOT / "LICENSES" / "ACD-1.0.errata.md"
    _cls464 = sorted((ROOT / "LICENSES").glob("ACD-*-CHANGELIST.md"))
    if _er464.exists():
        check(
            bool(_cls464),
            f"Check 464: 次版の変更リストが存在する ({len(_cls464)} 件)",
            ("Check 464: `LICENSES/ACD-<版>-CHANGELIST.md` が 1 つも無い。凍結中に見つけた欠陥の"
             "**行き先が無いと、議論の最後に 4 か所を回って集めることになり落ちる**"),
            blocking=True,
        )
        if _cls464:
            _ers = set(re.findall(r"^\| (E\d+) \|", errata_text(ROOT / "LICENSES"), re.M))
            # **どの版の変更リストに載っていてもよい。** 1.0 の欠陥は、1.1 で閉じたものも
            # 1.2 で閉じたものもあり、**行き先は版ごとに分かれる**。見たいのは
            # 「**どこにも載っていない entry が無いこと**」であって、特定の file への集約ではない。
            _clt = "\n".join(_p.read_text(encoding="utf-8") for _p in _cls464)
            _missing464 = sorted(_e for _e in _ers if not re.search(rf"(?<![A-Za-z0-9]){_e}(?![0-9])", _clt))
            check(
                not _missing464,
                f"Check 464: errata {len(_ers)} 件すべてが、いずれかの版の変更リストに現れる",
                (f"Check 464: どの版の変更リストにも現れない errata がある: {_missing464}。"
                 "**1.0 は凍結中で「直さず記録する」運用なので、記録が集約点に載らなければ"
                 "そのまま忘れられる**。errata に entry を足したら "
                 "`ACD-<版>-CHANGELIST.md` のいずれかへ同じ `E<n>` を足せ (内容の複製は不要)"),
                blocking=True,
            )
        # 464b: 適用中の版を範囲に含む errata が、その版の逐条に引かれていること (ADVISORY・docstring の 464b)
        _lm464b = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
        _v464b = int(_lm464b.group(3)) if _lm464b else None
        _cr464b = ROOT / "LICENSES" / (f"{_lm464b.group(1)}.clause-reference.md" if _lm464b else "ACD-UNRESOLVED")

        def _covers464b(head, v):
            if re.search(r"all versions", head, re.I) or re.search(rf"in part 1\.{v}\b", head):
                return True
            if any(int(a) <= v <= int(b) for a, b in re.findall(r"\(1\.(\d)\s*(?:to|–|-)\s*1\.(\d)", head)):
                return True
            if re.search(rf"\(1\.{v}\)", head):
                return True
            _mf = re.search(r"from 1\.(\d) on", head)
            return bool(_mf and int(_mf.group(1)) <= v)
        if _v464b is None or not _cr464b.exists():
            # 適用した日に逐条の下書きが改名されていない形を名指す (2026-11-30・7e): 確定の道具は逐条を改名しない (1.4 は 2026-11-23 に手で改名した)
            _dr464b = ROOT / "LICENSES" / (f"{_lm464b.group(1)}-CLAUSE-REFERENCE-DRAFT.md" if _lm464b else "ACD-UNRESOLVED")
            check(False, "", f"Check 464b (ADVISORY): 適用中の版の逐条 {_cr464b.name} が見つからない (LICENSE の SPDX-License-Identifier から導いた)"
                  + (f" —— 下書き {_dr464b.name} が在る。適用の日に {_cr464b.name} へ改名する (1.4 は 2026-11-23 に改名した)" if _dr464b.exists()
                     else " —— 確定・改名したなら導き方を直す (黙って skip しない)"), blocking=False)
        else:
            _rows464b = re.findall(r"^\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|\s*([^|]*)\|", errata_text(ROOT / "LICENSES"), re.M)
            _in464b = [_e for _e, _h in _rows464b if _covers464b(_h, _v464b)]
            # 逐条は冊を分けうる (2026-11-30・72: 1.4 の §9〜§16 を -2 の冊へ)。同じ版の冊を全部読む
            _crt464b = "\n".join(_p.read_text(encoding="utf-8")
                                  for _p in sorted(_cr464b.parent.glob(_cr464b.name.replace(".md", "") + "*.md")))
            _miss464b = [_e for _e in _in464b if not re.search(rf"(?<![A-Za-z0-9]){_e}(?![0-9])", _crt464b)]
            check(
                not _miss464b,
                f"Check 464b: 適用中の ACD-1.{_v464b} を題の範囲に含む errata {len(_in464b)} 件すべてを、{_cr464b.name} が引く",
                (f"Check 464b (ADVISORY): errata {_miss464b} の題が適用している ACD-1.{_v464b} を範囲に含むのに、{_cr464b.name} の条の行が"
                 " それを引いていない。条の行に「欠陥（errata EN）」と次版の草案での扱いを足す"),
                blocking=False,
            )
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 464: 対象ファイル",
              f"Check 464: 検査対象 {_er464.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")

    # ── 465. rounds/ の在庫申告が、実際に置かれている file と一致すること (BLOCKING) ──────
    # `LICENSES/rounds/` は「何と言われたか / 何と言ったか」の記録が drift しないためだけに
    # 存在するディレクトリである。にもかかわらず、その README は 2026-09-06 まで
    # **「いまの状態: 空である」** と書き続けていた —— 2026-08-26 の送信文が置かれた時点で
    # 偽になっており、記録の入口が中身について偽を述べていた (`against.md` #89)。
    #
    # 原因は「状態を *宣言* していて *導出* していなかった」ことなので、対処は文言の修正では
    # なく**導出との照合**に置く。README が名乗る件数と、実際の file 数を突き合わせる。
    #
    # なぜ 2 通りで測るか: 見出しの `N ファイル` だけを見ると「数字は直したが表は古い」形を
    # 素通りする (Check 460 が別の面で実際に踏んだ class)。表の行数も同時に照合する。
    #
    # 射程を README の在庫節に限る理由: file 名そのものの出現までは求めない。**在庫表は日付と
    # 相手で引けることに意味がある**ので、file 名の列挙を強制すると読者価値のない列が増える
    # (`docs/files/` mirror に規模の申告を禁じたのと同じ判断 — Check 460 face (h))。
    # 既に file 名を明示した行は、その実在と一意性も見る。件数が同じでも別の受領文への重複参照は誤る。
    _rd465 = ROOT / "LICENSES" / "rounds"
    _rm465 = _rd465 / "README.md"
    if not _rm465.exists():
        check(False, "", "Check 465: LICENSES/rounds/README.md が無い — "
                         "REVISION-PROTOCOL.md が 3 箇所で指す先の入口が失われている", blocking=True)
    else:
        # 在庫表は年の帯ごとの分冊 (2026-11-23・README が 800 行を越えた)。分冊は受領文ではないので数えない
        import _lib_rounds_inventory as _inv465
        _files465 = sorted(p.name for p in _rd465.iterdir()
                           if p.is_file() and not _inv465.is_inventory(p.name))
        _t465 = _rm465.read_text(encoding="utf-8")
        _bad465 = []
        try:
            _bad465 += [f"在庫更新の回帰: {x}" for x in _inv465.self_test()]
        except Exception as _e465:  # noqa: BLE001 — 自己検証が完了しない場合も拒否する
            _bad465.append(f"在庫更新の自己検証を完了できない: {type(_e465).__name__}: {_e465}")
        # 見出しの数は任意にした (2026-11-15・50 の提案): 5 人が並行して受領文を足すと、手書きの「N ファイル」が
        #   PR どうしで必ず衝突した (#3045 → #3048 で 2 回続けて 442 → 443)。数は下の OK 行が実測から出す。
        #   見出しに数を書くなら、従来どおり実測と照合する (書いた数が偽のまま残らないように)
        _mh465 = re.search(r"^##\s*いまの状態[^\n]*$", _t465, re.M)
        _mn465 = re.search(r"(\d+)\s*ファイル", _mh465.group(0)) if _mh465 else None
        if not _mh465:
            _bad465.append("README に「## いまの状態」の在庫見出しが無い (在庫表の範囲を決められない)")
        elif _mn465 and int(_mn465.group(1)) != len(_files465):
            _bad465.append(f"在庫見出しの申告 {_mn465.group(1)} / 実測 {len(_files465)}")
        # 在庫表の行数 — 見出し行と区切り行を除いた `| ... |` の数
        _sec465 = _t465[_mh465.start():] if _mh465 else ""
        _sec465 = _sec465.split("\n## ")[0]
        _rows465 = _inv465.rows(_sec465)
        for _a465, _b465, _n465 in _inv465.BANDS:
            _p465 = _rd465 / _n465
            if not _p465.exists():
                _bad465.append(f"在庫の分冊 {_n465} が無い")
                continue
            if _n465 not in _t465:
                _bad465.append(f"README の在庫節が分冊 {_n465} を名指していない (入口から辿れない)")
            _r465 = _inv465.rows(_p465.read_text(encoding="utf-8"))
            # 帯の外の日付の行 (手で差し込んで別の帯へ置いた行) は、日付で引く読者に見つからない
            _out465 = [ln[:40] for ln in _r465 if not (_a465 <= ln[2:6] <= _b465)]
            if _out465:
                _bad465.append(f"{_n465} に帯 ({_a465}〜{_b465}) の外の日付の行: {_out465[:3]}")
            _rows465 += _r465
        if _mh465 and len(_rows465) != len(_files465):
            _bad465.append(f"在庫表の行数 {len(_rows465)} / 実測 file 数 {len(_files465)}")
        _bad465 += _inv465.reference_problems(_rows465, _files465)
        import doctest
        if doctest.testmod(_inv465).failed:
            _bad465.append("在庫表の明示した受領文の対照が失敗")
        # 中身があるのに不在を主張していないか (#89 の literal)
        if _files465 and re.search(r"いまの状態[^\n]*\n+[^\n]*空である", _t465):
            _bad465.append("file が置かれているのに「空である」と述べている")
        check(
            not _bad465,
            f"Check 465: rounds/ の在庫申告が実測と一致 ({len(_files465)} file・更新6対照)",
            (f"Check 465: rounds/ の在庫申告が実測とずれている: {_bad465}。**このディレクトリは"
             "記録が drift しないためだけに在る**ので、その入口が中身について誤ると、"
             "審査者は証拠の量を誤って受け取る (2026-09-06: 送信文を置いた当日から README が"
             "「空である」と述べ続けていた = against.md #89)"),
            blocking=True,
        )

    # ── 466. 審査者への案内が、表紙の先頭に在ること (BLOCKING) ───────────────────────────
    # 送った文面は GitHub リポジトリを指しているので、`README.md` は審査者にとっての入口である。
    # その「どこから読めばよいか」の案内は 2026-09-07 まで **11,024 文字・214 行下**にあり、
    # 手前は 30 秒要約・日本語の実績節・AI エージェント向け 4 ブロック・宣言 —— **どれもその
    # 読み手のために書かれていない** (`against.md` #94)。
    #
    # なぜ Check にするか: この族 (#58 / #66 / #93 / #94) は 2 日で 4 例出ており、機序が毎回同じ
    # である —— **入口ページは最後に書かれて最初に読まれ、読者層を 1 つ足すたびに前の読者層の
    # pointer が下へ押される**。位置は宣言ではなく副作用として動くので、人の注意では止まらない。
    #
    # 何を見て、何を見ないか: **marker の有無と、その byte offset だけ**を見る。文言の質も、
    # リンク先の中身も見ない (それは Check 459 / 444 の担当)。閾値は「H1 と空行と callout」が
    # 収まる程度に緩く取り、**前に節を 1 つ足したら必ず超える**大きさにしてある。
    _rm466 = ROOT / "README.md"
    if not _rm466.exists():
        check(False, "", "Check 466: README.md が無い — 審査者の入口が失われている", blocking=True)
    else:
        _t466 = re.sub(r"<!--.*?-->", "", _rm466.read_text(encoding="utf-8"), flags=re.S)
        _MARK466 = "LICENSES/REVIEWERS.md"
        _LIMIT466 = 1500
        _i466 = _t466.find(_MARK466)
        check(
            _i466 != -1 and _i466 <= _LIMIT466,
            f"Check 466: 審査者への案内が README.md の先頭 {_LIMIT466} 字以内に在る "
            f"(実測 {_i466} 字)",
            (f"Check 466: README.md の審査者向け案内 (`{_MARK466}` への導線) が "
             + ("見つからない" if _i466 == -1 else f"{_i466} 字目にあり、先頭 {_LIMIT466} 字を超えている")
             + "。**位置は開示の一部である** —— 214 行下の pointer は、同じ文言でも上にあるものより"
             "開示していない (against.md #94)。読者層を足すときは、前の読者層の pointer を"
             "下へ押さないこと"),
            blocking=True,
        )

    # ── 467. 発信の停止が単一ソースと一致すること (BLOCKING) ──────────────────────────────
    #   Check 458 (venue) と同じ族。**両方向に危険**なので両方向を検査する。
    _fr467 = ROOT / "LICENSES" / "FROZEN.md"
    if _fr467.exists():
        _ft467 = _fr467.read_text(encoding="utf-8")
        _m467 = re.search(r"<!--\s*POSTING-STATUS:\s*(active|paused)(?:\s+(\d{4}-\d{2}-\d{2}))?\s*-->",
                          _ft467)
        if not _m467:
            check(False, "",
                  "Check 467: FROZEN.md に POSTING-STATUS marker が無い "
                  "(値は `active` か `paused <YYYY-MM-DD>`。発信を止めているかどうかは "
                  "4 面に散らばるので単一ソースが要る)",
                  blocking=True)
        else:
            _paused467 = _m467.group(1) == "paused"
            # **状態を述べている面は 1 つだけである。** 2026-09-17 に発信が再開したとき、
            # 初版は 3 面すべてを「停止の記述」として扱っており、**再開するには恒久的な手続きを
            # 削れと要求した** —— §B.0 のバナーは「**その節が AI 起草の文面であり、そのままでは
            # 送れない**」という*成果物についての*警告で、発信が再開しても真である。
            # ゲート 0 は「**AI は送る文面を完成品として提示しない**」という*恒久の手続き*で、
            # **オーナーが自分の言葉で送ったことは、ゲート 0 が満たされた例であって、削る理由ではない。**
            # **状態と手続きを 1 つの旗で表そうとしたのが誤り**だったので、面を 2 種類に分ける。
            _status_faces467 = (
                ("LICENSES/REVIEWERS.md", "Paused as of", "入口ページ REVIEWERS.md の Status"),
            )
            # **状態に依らず常に在るべき面。** 消えたら RED になる (再開を理由に消されないため)。
            _permanent_faces467 = (
                ("LICENSES/ACD-1.0.submission.md", "🛑 送る前に読む",
                 "提出パケット §B.0 の「そのままでは送れない」警告"),
                ("LICENSES/REVISION-PROTOCOL.md", "ゲート 0",
                 "REVISION-PROTOCOL のゲート 0 (AI は送る文面を完成品として提示しない)"),
            )
            _bad467 = []
            for _rel467, _marker467, _label467 in _status_faces467:
                _p467 = ROOT / _rel467
                _present467 = _p467.exists() and _marker467 in _p467.read_text(encoding="utf-8")
                if _paused467 and not _present467:
                    _bad467.append(f"{_label467} に停止の記述が無い (marker: {_marker467!r})")
                if (not _paused467) and _present467:
                    _bad467.append(f"{_label467} に停止の記述が残っている (POSTING-STATUS は active)")
            for _rel467, _marker467, _label467 in _permanent_faces467:
                _p467 = ROOT / _rel467
                if not (_p467.exists() and _marker467 in _p467.read_text(encoding="utf-8")):
                    _bad467.append(
                        f"{_label467} が消えている (marker: {_marker467!r})。"
                        "**これは状態の宣言ではなく恒久の手続きである** —— 発信の再開は削る理由にならない")
            check(
                not _bad467,
                f"Check 467: 発信の状態 ({_m467.group(1)}) が 3 面と一致している",
                (f"Check 467: 発信の状態が面と食い違っている: {_bad467}。"
                 "**両方向に危険である** —— 止めたのに面が残っていなければ次のセッションが送りかねず、"
                 "**再開したのにバナーが残れば送れるのに送らない**。"
                 "単一ソースは FROZEN.md の POSTING-STATUS で、そこを変えれば残りは CI が指す"),
                blocking=True,
            )

    # ── 467c. 発信が active のあいだ、停止を現在形で述べる文書が無いこと (BLOCKING) ───────────
    #   467 は状態の面を列挙して見るので、列挙に入っていない面は再開後も「停止している」と
    #   言い続けた（入口 README / 議論ログ / PEER-REVIEW-WATCH / 1.2 草案・再開から 7 日）。
    #   **面を足すのではなく、文言で LICENSES 全体を掃く。**
    _fr467c = ROOT / "LICENSES" / "FROZEN.md"
    if _fr467c.exists() and re.search(r"<!--\s*POSTING-STATUS:\s*active\s*-->",
                                        _fr467c.read_text(encoding="utf-8")):
        _pat467c = re.compile(r"(発信|投稿)は[^。\n]{0,25}停止している|停止中である|"
                              r"posting is paused|posting remains paused|posting is stopped|paused since|No — paused|still paused", re.I)
        _ex467c = set(AGAINST_FILES) | {"BLIND-SPOTS-LOG.md", "AUDIT-LEDGER.md", "AUDIT-LEDGER-ARCHIVE.md",
                   "MACHINE-SURFACES-AUDIT.md"}
        _bad467c = []
        _files467c = sorted((ROOT / "LICENSES").glob("*.md")) + sorted((ROOT / "LICENSES").glob("*-DRAFT.txt"))
        for _f467c in _files467c:
            if _f467c.name in _ex467c:
                continue
            for _i467c, _l467c in enumerate(_f467c.read_text(encoding="utf-8").splitlines(), 1):
                if _pat467c.search(_l467c):
                    _bad467c.append(f"{_f467c.name}:{_i467c}")
        check(
            not _bad467c,
            f"Check 467c: POSTING-STATUS が active のあいだ、LICENSES の {len(_files467c)} file に停止を現在形で述べる行が無い",
            (f"Check 467c: 発信は再開している (POSTING-STATUS: active) のに、停止を現在形で述べる行がある: {_bad467c}。"
             "**再開したのに『停止している』が残れば、読む人は送れるのに送らない** —— 467 の双方向の危険のうち、"
             "列挙した面の外で起きる側。過去の出来事なら過去形で書け"),
            blocking=True,
        )

    # ── 467b. 凍結が解除されたとき、面が「凍結中」と言い続けないこと (BLOCKING) ─────────────
    #   **凍結は一度だけ解除される**（オーナーが結果を伝えたときに FROZEN.md を削除する）。
    #   その 1 回が、面の掃き忘れが最も起きやすい瞬間である —— 「凍結中」と述べる面は
    #   ドシエ・router・入口に散らばっており、**解除した本人が全部を覚えている前提**になっていた。
    #   467 が発信について両方向を守るのと同じ形を、凍結について与える。
    #   **凍結中は何も要求しない**（Check 453 が pin を守っており、面の記述は正しい）。
    _frz467b = ROOT / "LICENSES" / "FROZEN.md"
    if not _frz467b.exists():
        _stale467b = []
        for _p467b in sorted((ROOT / "LICENSES").glob("*.md")) + [ROOT / "CLAUDE.md", ROOT / "STATUS.md"]:
            if not _p467b.exists():
                continue
            _t467b = _p467b.read_text(encoding="utf-8")
            if "凍結中" in _t467b or "is **frozen**" in _t467b:
                _stale467b.append(_p467b.relative_to(ROOT).as_posix())
        check(
            not _stale467b,
            "Check 467b: 凍結解除後に「凍結中」と述べている面は無い",
            (f"Check 467b: `FROZEN.md` が無い（＝凍結は解除された）のに、まだ「凍結中」と"
             f"述べている面がある: {_stale467b}。**解除は一度だけ起こり、その 1 回が"
             "掃き忘れの最も起きやすい瞬間である。** 面を直すか、解除が意図でないなら "
             "FROZEN.md を復元せよ"),
            blocking=True,
        )

    # ── 467d. 1 つの表の中で、先頭 150 字が同じ行が 2 度出ないこと (BLOCKING・2026-11-20・50 の依頼) ──────────
    #   重なった行は数を揃える道具にも Check にも「2 か所」と数えられ、誤りを持ったまま網羅を名乗る。見出しと区切りの行は除く
    _sep467d = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
    _dup467d = []
    from _lib_draft_counts import word_bundles
    for _p467d in sorted((ROOT / "LICENSES").glob("*.md")):
        _text467d = _p467d.read_text(encoding="utf-8")
        _ls467d = _text467d.splitlines()
        if re.fullmatch(r"ACD-\d+\.\d+-CHANGELIST\.md", _p467d.name) and "\n## 語数の内訳" in _text467d:
            _bundles467d = _text467d.split("\n## 語数の内訳", 1)[1].split("\n## ", 1)[0]
            try:
                word_bundles(_bundles467d)
            except ValueError as _error467d:
                _dup467d.append(f"{_p467d.name}: 語数の内訳の {_error467d}")
        _i = 0
        while _i < len(_ls467d):
            if not _ls467d[_i].startswith("|"):
                _i += 1
                continue
            _j = _i
            while _j < len(_ls467d) and _ls467d[_j].startswith("|"):
                _j += 1
            _blk = _ls467d[_i:_j]
            _seen467d = {}
            for _k, _l in enumerate(_blk):
                if _sep467d.match(_l) or (_k + 1 < len(_blk) and _sep467d.match(_blk[_k + 1])) or len(_l.strip("| ")) <= 20:
                    continue
                _key = _l[:150]
                if _key in _seen467d:
                    _dup467d.append(f"{_p467d.name}:{_seen467d[_key]} と {_i + _k + 1}: {_l[:60]!r}")
                else:
                    _seen467d[_key] = _i + _k + 1
            _i = _j
    check(
        not _dup467d,
        "Check 467d: LICENSES/*.md の表に先頭 150 字が重なる行が無く、CHANGELIST の語数内訳の束名が一意",
        (f"Check 467d: 同じ表の中で行が重なっている: {_dup467d[:5]}。重なった行は数を揃える道具 (sync_stated_counts) にも Check にも"
         "別の場所と数えられ、片方が古くても網羅を名乗る。1 行にまとめよ"),
        blocking=True,
    )

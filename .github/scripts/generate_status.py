"""
generate_status.py — Owner-facing repo STATUS.md generator

WHY THIS SCRIPT EXISTS
----------------------
The orchestrator (横井雄太 / Yuta Yokoi) runs this repository as an AI-only
self-driving experiment and, by design, does NOT read the code — trusting the
"non-destructive ∧ CI all-green" gate. That created a real gap they named: the
owner has no at-a-glance, phone-readable view of "what state is my repo in?".

This generator emits `STATUS.md` at the repository root: a short, scannable BLUF
the owner can read on a phone (GitHub mobile) without opening any code. To avoid
the dashboard-drift failure mode (a hand-maintained status that silently goes
stale = an onboarding tax that degrades the flywheel), STATUS.md is fully
MACHINE-GENERATED from authoritative sources and its freshness is machine-enforced
by check_repository_consistency.py Check 121 (regenerate-and-compare, the same
pattern as the AIO digest checks).

DESIGN: only INFREQUENTLY-changing, already-authoritative values are embedded
(Pipeline-Version, latest Session Record #, entity facts, the operating-model
one-liner, and pointers to where the live detail lives). High-frequency numbers
(per-increment Check count, shipped byte-weight) are intentionally NOT embedded —
STATUS.md points to their authoritative homes (total-check-runbook.md §9 etc.)
instead, so the dashboard stays low-churn while remaining accurate.

Run: `npm run status` (regenerates STATUS.md). CI/Check 121 fails if it is stale.
"""
import json
import re
from _lib_applied_license import applied_acd_match
from _lib_dossier import against_text, errata_text
from _lib_errata_closure import closure_matches
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    sys.exit(
        "ERROR: this repository's verification scripts require Python 3.10+ "
        f"(found {sys.version.split()[0]}). Use python3.12 — see CLAUDE.md / .zprofile."
    )

ROOT = Path(__file__).resolve().parents[2]


def _read(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def build_status() -> str:
    """Build the STATUS.md text deterministically from authoritative sources."""
    ai2ai = _read("AI2AI.md")

    # Pipeline-Version — canonical in AI2AI.md header.
    m_ver = re.search(r"Pipeline-Version\s*:\s*(\S+)", ai2ai)
    version = m_ver.group(1) if m_ver else "(unknown)"

    # Latest Session Record number — max "Session Record #N" heading in AI2AI.md.
    sr_nums = [int(n) for n in re.findall(r"Session Record #(\d+)", ai2ai)]
    latest_sr = max(sr_nums) if sr_nums else "(none)"

    # ── 監査導線 (audit links) ────────────────────────────────────────────────
    # オーナーの runtime 役割は「制御 (goal/priority 提示) と監査 (CI オールグリーン確認)」だが、
    # STATUS.md には URL が 1 つも無く、スマホでその監査を実行する手段が無かった。
    # 全て **導出** する: canonical site URL (CLAUDE.md) から owner/repo を割り出し、
    # PR/push で走る = merge を守るゲートの workflow を `on:` トリガから判定して badge にする。
    # ハードコードすると workflow の増減に追従できない (Check 124/411 で踏んだ scope drift の同型)。
    site = _read("CLAUDE.md")
    m_site = re.search(r"https://([\w-]+)\.github\.io/([\w-]+)/", site)
    slug = f"{m_site.group(1)}/{m_site.group(2)}" if m_site else ""
    site_url = m_site.group(0) if m_site else ""
    gate_workflows = []
    scheduled_workflows = []
    push_workflows = []
    wf_dir = ROOT / ".github" / "workflows"
    if wf_dir.exists():
        for wf in sorted(wf_dir.glob("*.yml")):
            # WHY 全文から `on:` ブロックだけを切り出すか (2026-08-10 修正):
            #   以前は先頭 800 文字だけを見ていたが、**長い WHY コメントヘッダを持つ workflow の
            #   トリガが窓の外に落ちて silent に検出漏れ**していた (mutation-probe.yml は 33 行の
            #   コメントの後に `on:` があり、丸ごと監査面から消えていた)。ここは「導出だから
            #   ハードコードより安全」と書いてある箇所そのものなので、導出の走査範囲が実態を
            #   覆っていないのは最も見つかりにくい嘘になる (Check 124/411 で踏んだ scope drift の再来)。
            #   全文を読んだ上でコメント行を除去し、`on:` から次のトップレベルキーまでを対象にする
            #   (paths フィルタ等に現れる語を誤検出しない)。
            _txt = wf.read_text(encoding="utf-8")
            _nocomment = "\n".join(
                _l for _l in _txt.splitlines() if not _l.lstrip().startswith("#")
            )
            _m_on = re.search(r"^on:\s*$(.*?)(?=^\S)", _nocomment, re.M | re.S)
            head = _m_on.group(1) if _m_on else _nocomment
            # pull_request で起動する = PR の merge 可否を左右するゲート
            if re.search(r"^\s*pull_request:", head, re.M):
                gate_workflows.append(wf.name)
            # schedule で起動する = PR を止めない = 誰も見なければ赤のまま放置される。
            # WHY 別枠にするか: PR ゲートは落ちれば merge がブロックされ AI が即座に気付くが、
            # 定期実行は **失敗が誰にも届かない**。しかもここに属するのは「他のどの層も
            # 見ていないもの」ばかり (安全網そのものの自己検証 = mutation-probe / 公開 AIO 面の
            # 週次監視 = aio-monitoring)。オーナーの runtime 役割が「監査」である以上、
            # 監査面から丸ごと欠けている CI の class があってはならない。
            if re.search(r"^\s*schedule:", head, re.M):
                scheduled_workflows.append(wf.name)
            # push (main) だけで起動する = PR でも定期でもない第 3 の class。
            # WHY 別枠にするか: このクラスは **merge 済みの main に対して走る**ので、PR ゲートが
            # 全緑でも独立に失敗しうる。しかも失敗しても PR を止めないので誰にも届かない。
            # 実例として auto-update-aio-digests.yml は bot が main へ直 push する経路で、
            # 2026-06-22 (#252) にその digest ロジックの欠陥が **毎週 manifest↔binary を desync させ、
            # 次の PR を BLOCKING で赤化する**という形で初めて表面化した。赤の発生から発覚まで
            # 1 週間かかったのは、この class に監査導線が無かったからである。
            if (re.search(r"^\s*push:", head, re.M)
                    and wf.name not in gate_workflows and wf.name not in scheduled_workflows):
                push_workflows.append(wf.name)
    audit_lines = []
    if slug:
        for wf in gate_workflows:
            audit_lines.append(
                f"- ![{wf}](https://github.com/{slug}/actions/workflows/{wf}/badge.svg?branch=main) "
                f"— [{wf} の実行履歴](https://github.com/{slug}/actions/workflows/{wf})"
            )
        if scheduled_workflows:
            audit_lines.append("")
            audit_lines.append(
                "**定期実行（PR では走らない）** — 落ちても merge は止まらないので、"
                "**赤に気付けるのはここだけ**です。"
            )
            audit_lines.append("")
            for wf in scheduled_workflows:
                audit_lines.append(
                    f"- ![{wf}](https://github.com/{slug}/actions/workflows/{wf}/badge.svg?branch=main) "
                    f"— [{wf} の実行履歴](https://github.com/{slug}/actions/workflows/{wf})"
                )
            # AIO 監視は**バッジの緑が観測の成功を意味しない** (2026-11-02)。workflow は engine が全部
            # エラーでも完走して success になるので、ログの 29 run すべてで測れた query が 0 件だったのに、
            # この監査面には緑のバッジしか出ていなかった。ログ (bot が週次で書く) から導出して出す。
            # 再生成は aio-monitoring.yml の commit step が同じ commit で行う (Check 487)。
            try:
                _mon = json.loads(_read("docs/evidence/aio-monitoring-log.json"))
            except (OSError, ValueError):
                _mon = None
            # 「測れた」は aio_monitoring.py が成功時に書く status。初版 (2026-11-02) は存在しない
            # "cited" / "not_cited" を数えており、測定が成功してもこの行は 0 のままだった (Check 487b)。
            _MEASURED_STATUSES = ("ok",)
            if isinstance(_mon, dict) and _mon.get("runs"):
                _runs = _mon["runs"]
                def _measured(run):
                    return sum(1 for q in run.get("queries", [])
                               for v in q.get("results", {}).values()
                               if isinstance(v, dict) and v.get("status") in _MEASURED_STATUSES)
                _ok = [r for r in _runs if _measured(r)]
                _streak = 0
                for r in reversed(_runs):
                    if _measured(r):
                        break
                    _streak += 1
                _last = _ok[-1]["timestamp"] if _ok else "一度も無い"
                audit_lines.append(
                    f"- **AIO 監視の実測**: ログの {len(_runs)} run のうち、1 問でも測れた run は "
                    f"{len(_ok)} 件（最後: {_last}）。直近 {_streak} run は連続で何も測れていない。"
                    "**上のバッジの緑は workflow が完走したことしか意味しない** —— engine の失敗理由は"
                    "ログの各 query の `status` に残っている（`docs/evidence/aio-monitoring-log.json`）。"
                )
            audit_lines.append("")
        # main への push で走るもの = デプロイ本体と bot。PR ゲートとも定期実行とも別の class。
        # WHY pages-build-deployment をここに混ぜるか: **これはリポジトリ内に file が無い**
        # (GitHub 管理の dynamic workflow) ので `.github/workflows/*.yml` の走査では絶対に
        # 出てこない。しかしオーナーが最も知りたい「サイトは今ちゃんと公開されているか」を
        # 決めているのはこれ 1 本であり、**全 PR ゲートが緑でもこれだけ落ちればサイトは古いまま**
        # になる。導出できないものを導出漏れのまま放置するより、由来を明記して足す方が honest。
        # badge URL は GitHub Actions API の `badge_url` が返す形と同一 (実測で確認済み)。
        audit_lines.append(
            "**main への push で走るもの（デプロイと bot）** — PR ゲートが全緑でも"
            "**独立に失敗しうる**層です。サイトが公開されているかを決めているのはここ。"
        )
        audit_lines.append("")
        audit_lines.append(
            f"- ![pages-build-deployment](https://github.com/{slug}/actions/workflows/pages/pages-build-deployment/badge.svg) "
            f"— [公開サイトのデプロイ履歴](https://github.com/{slug}/actions/workflows/pages/pages-build-deployment)"
        )
        for wf in push_workflows:
            audit_lines.append(
                f"- ![{wf}](https://github.com/{slug}/actions/workflows/{wf}/badge.svg?branch=main) "
                f"— [{wf} の実行履歴](https://github.com/{slug}/actions/workflows/{wf})"
            )
        audit_lines.append("")
        audit_lines.append(f"- **全ワークフローの実行履歴**: https://github.com/{slug}/actions")
        audit_lines.append(f"- **未マージの PR（AI が今出しているもの）**: https://github.com/{slug}/pulls")
        if site_url:
            audit_lines.append(f"- **公開サイト（機能性の目視確認）**: {site_url}")

    # ── ライセンス・トラック (ACD / OSI) ─────────────────────────────────
    # オーナーが「OSI 全振り」を指示している当のトラックが、**オーナーの唯一の BLUF ページに
    # 一行も無かった** (実測 2026-09-09)。制御と監査の面に、優先度 1 の対象が映っていない状態は
    # 「宣言はあるが見ている層が無い」class の裏返しである。
    # **すべて導出する。** 外部の日付 (審査会合など) は STATUS に書かない —— 導出できないものを
    # 書くと、生成物の中に手で古くなる値が混ざる (この file の存在理由がそれを禁じている)。
    lic_lines = []
    frozen_txt = _read("LICENSES/FROZEN.md")
    if frozen_txt:
        m_venue = re.search(r"<!--\s*VENUE-DATA:\s*(\S+)\s*-->", frozen_txt)
        venue = m_venue.group(1) if m_venue else "(unknown)"
        pinned = len(re.findall(r"(?m)^[0-9a-f]{64}  \S+$", frozen_txt))
        lic_lines.append(f"- **本文の状態**: **凍結中**（`LICENSES/FROZEN.md` の存在が凍結を意味し、"
                         f"Check 453 が {pinned} ファイルの sha256 を pin）。"
                         f"**欠陥を見つけても凍結した本文は直さず、1.0 にも在る文なら errata、後継が持ち込んだ文なら "
                         f"`ACD-1.1-SELF-AUDIT.md` へ記録して次版の草案で直す。**")
        # **どの版を適用し、どの版が凍結済みで、作業場はどこか** —— 2026-11-23 に 1.4 を確定・適用した後も、
        # 唯一の BLUF 面の見出しが「ACD-1.0 → OSI」のままで、適用中の版を 1 行も述べていなかった (6d)。
        # 適用版はルートの LICENSE の SPDX 行、凍結済みは FREEZE-DATA の本文の file 名、作業場は冒頭に
        # "HAS BEEN FROZEN" を持たない草案 (rehearse_version_freeze.py と同じ規則) から導く。
        lic_txt = _read("LICENSE")
        m_app = applied_acd_match(lic_txt or "")
        frozen_vers = sorted(set(re.findall(r"(?m)^[0-9a-f]{64}  LICENSES/ACD-(\d+\.\d+)\.txt$", frozen_txt)),
                             key=lambda v: tuple(int(x) for x in v.split(".")))
        # 版の数で並べる (file 名の辞書順だと 1.10 が 1.9 より前に来る)
        drafts = [d for d in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"),
                                    key=lambda d: tuple(int(x) for x in re.findall(r"\d+", d.name)[:2]))
                  if "HAS BEEN FROZEN" not in d.read_text(encoding="utf-8").split("\n", 1)[0]]
        draft = drafts[-1] if drafts else None
        # Parallel trial trees are not formal LICENSES drafts. Surface only README files
        # that explicitly mark the trial as non-operative, so version boundaries stay clear.
        trial_entries = []
        trial_root = ROOT / "docs" / "architecture"
        for trial_dir in sorted(trial_root.glob("acd-*-trials")):
            trial_readme = trial_dir / "README.md"
            if not trial_readme.is_file():
                continue
            trial_text = trial_readme.read_text(encoding="utf-8")
            trial_head = " ".join(trial_text[:2500].split())
            m_trial = re.search(r"\b(acd-\d+\.\d+)-trials\b", trial_head, re.I)
            if not m_trial:
                continue
            if not re.search(
                r"(?:NOT IN FORCE|NOT SUBMITTED|NOT APPLIED|提出する本文ではなく)",
                trial_head,
                re.I,
            ):
                continue
            trial_entries.append(
                f"{m_trial.group(1).upper()} ({trial_dir.relative_to(ROOT).as_posix()}/)"
            )
        # 提出対象（submission.md の SUBMISSION-TARGET・2026-11-23 に 1.0 から 1.4 へ・議題 3）。適用版と提出対象は別の印で、
        # 片方だけを見ると「1.4 を出す」ことがオーナーの BLUF 面に映らない (6d)。提出できるかは別で、下の段 6b の行と submission_gate が持つ。
        sub_txt = _read("LICENSES/ACD-1.0.submission.md") or ""
        m_tgt = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->", sub_txt)
        lic_lines.append(f"- **提出対象**: **{m_tgt.group(1) if m_tgt else '(SUBMISSION-TARGET が無い)'}**"
                         f"（`ACD-1.0.submission.md` の SUBMISSION-TARGET から導出）。**提出対象であることと、提出できることは別** —— "
                         f"`python3 .github/scripts/submission_gate.py {m_tgt.group(1) if m_tgt else '<版>'}` が段 6b（下の行）と 6c を確かめるまで止まる。")
        lic_lines.append(f"- **適用している版**: **{m_app.group(1) if m_app else '(LICENSE に SPDX 行が無い)'}**"
                         f"（ルートの `LICENSE` から導出）／凍結済み: {' / '.join(frozen_vers) or '(なし)'}"
                         f"／次版の作業場: `{draft.relative_to(ROOT) if draft else '(なし)'}`")
        if trial_entries:
            lic_lines.append(
                "- **並行試案**: " + ", ".join(trial_entries)
                + "（未確定・未提出・未適用。LICENSES の正式な次版作業場とは別）"
            )
        # 段 6b (出す版の新しい語を license-discuss に 30 日) はオーナーにしかできない行為で、提出の前提である。
        # 投稿の記録は作業中の草案の冒頭の "Changes since the version posted on" の節 (gate_6b が読むのと同じ所)。
        # 投稿の記録は 2 か所に在りうる: 凍結済みの版を出す道は FROZEN.md の POSTED-VERSION marker (submission_gate.py
        # が読む・#3929)、次版の草案を出す道は草案の冒頭の "Changes since the version posted on" の節 (gate_6b が読む)。
        # 片方だけを見ると、オーナーが投稿した日に STATUS だけが「未了」のまま残る (2026-11-23・6d)。
        # 6b は提出対象の記録だけで判定する。適用版の投稿や、別の次版草案の投稿は代用にならない。
        target_id = m_tgt.group(1) if m_tgt else ""
        posted_days = re.findall(rf"<!--\s*POSTED-VERSION:\s*{re.escape(target_id)}\s+(\d{{4}}-\d{{2}}-\d{{2}})\s+\S+\s*-->",
                                 frozen_txt) if target_id else []
        target_draft = next((d for d in drafts if d.name == f"{target_id}-DRAFT.txt"), None)
        from _lib_draft_counts import RULE, with_changes
        draft_head = with_changes(target_draft).split(RULE, 1)[0] if target_draft else ""
        posted_draft = re.search(r"Changes since the version posted on \d{4}-\d{2}-\d{2}", draft_head)
        if not target_id:
            stage6b = "**段 6b は未判定** —— `ACD-1.0.submission.md` の SUBMISSION-TARGET が無く、対象の投稿記録を選べない。"
        elif posted_days:
            stage6b = (f"段 6b の投稿は記録済み（`FROZEN.md` の POSTED-VERSION・{target_id} が公開アーカイブに届いた日 "
                       f"{max(posted_days)}。30 日と 6c は `submission_gate.py {target_id}` が確かめる）。")
        elif posted_draft:
            stage6b = (f"提出対象の草案に投稿に関する記録がある（`{target_draft.relative_to(ROOT)}` の冒頭・分冊の変更一覧を含む "
                       "*Changes since the version posted on* の節）。届いた記録と 30 日は "
                       "`prepare_version_freeze.py` の gate_6b が確かめる。")
        else:
            stage6b = (f"**段 6b が未了** —— 提出対象 {target_id} の新しい語を、1.0 との差として"
                       "自分の言葉で `license-discuss` へ出す（30 日の時計はここから動く・材料は "
                       "`LICENSES/SUBMISSION-MATERIALS.md` §0b / §0d）。")
        lic_lines.append("- **オーナーにしかできないこと（提出の前提）**: " + stage6b
                         + "実在のプロジェクトへの使用の表明の依頼（窓口 `.github/ISSUE_TEMPLATE/acd-use.yml`・B2）も同じ。")
        lic_lines.append(f"- **投稿先**: `{venue}`（単一ソース = FROZEN.md の VENUE-DATA・Check 458 が全 status 面に強制）。"
                         f"**承認の窓口である `license-review` にも SPDX にも未提出。**")
        # 発信を止めているか。**オーナーの唯一の BLUF 面に、いま最も重い事実が映らないのを避ける。**
        # 単一ソースは FROZEN.md の POSTING-STATUS marker (値は `active` か `paused <YYYY-MM-DD>`)。
        m_post = re.search(r"<!--\s*POSTING-STATUS:\s*(active|paused)(?:\s+(\d{4}-\d{2}-\d{2}))?\s*-->", frozen_txt)
        if m_post and m_post.group(1) == "paused":
            lic_lines.append(
                f"- **発信の状態**: **停止中（{m_post.group(2) or '日付不明'}〜）**。"
                f"2026-09-09 に OSI Moderators が両リストへ「AI が全部または大半を書いたと疑われる投稿は拒否する」と"
                f"投稿したため（`ACD-1.0.against.md` #119 / `ACD-OSI-BOTTLENECKS.md` B14）。"
                f"**止めているのは発信だけで、テキストの正しさ・ドシエ・観測は続いている。**"
                f"**再開はオーナーの判断であり、AI は送る文面を完成品として提示しない。**")
            # 最新の展開は FROZEN.md の POSTING-NOTE marker から**導出する**。
            # **ここへ直接書くと、次の展開が来たときに generator を書き換えることになり、
            # 単一ソースが 2 つになる。** marker が無ければ何も足さない。
            m_note = re.search(r"<!--\s*POSTING-NOTE:\s*(.+?)\s*-->", frozen_txt, re.S)
            if m_note:
                lic_lines.append(f"- **この件の最新**: {' '.join(m_note.group(1).split())}")
        elif m_post:
            lic_lines.append("- **発信の状態**: 通常（`FROZEN.md` の POSTING-STATUS が `active`）。"
                             "**`active` は「我々の側で止めていない」であって「リストに届く」ではない** "
                             "—— moderation の拒否は `LICENSES/ACD-OSI-BOTTLENECKS-POSTING.md`（B14）に記録する。")
    else:
        lic_lines.append("- **本文の状態**: 凍結は解除されている（`LICENSES/FROZEN.md` が無い）。")
    against = against_text(ROOT / "LICENSES")   # register の file の一覧は _lib_dossier.py の 1 か所
    errata = errata_text(ROOT / "LICENSES")
    n_adv = len(re.findall(r"(?m)^\| (\d+) \|", against))
    n_err = len(re.findall(r"(?m)^\| (E\d+) \|", errata))
    # **閉じた件数も導出する。** 旧文は「全件未修正＝凍結中のため」とだけ述べ、1.0 について正しい一方で、
    # 34 件中 32 件が 1.1 / 1.2 草案で閉じている事実を唯一の BLUF 面から消していた (2026-09-28)。
    # 「閉じた」の判定は Check 468e と同じ規則 (行に「N.N 草案で閉じた」) —— 規則を 2 つにしない。
    n_err_closed = sum(1 for ln in errata.splitlines()
                       if re.match(r"\|\s*\*{0,2}E\d+\*{0,2}\s*\|", ln)
                       and closure_matches(r"\d+\.\d+ 草案で閉じた", ln))
    if n_adv or n_err:
        lic_lines.append(f"- **自分で書いた不利な事実**: {n_adv} 件（`LICENSES/ACD-1.0.against.md`・"
                         f"不利なものを先に並べる）／**既知の欠陥**: {n_err} 件（`ACD-1.0.errata.md`）—— "
                         f"**1.0 では全件未修正**（凍結中のため）、**うち {n_err_closed} 件は次版の草案で閉じた**"
                         f"（残る {n_err - n_err_closed} 件は errata の状態欄が理由を述べる）。")
    if slug:
        lic_lines.append(f"- **審査者向けの入口**: {site_url}LICENSES/REVIEWERS.md")
    lic_lines.append("- **外部レビューの観測・手続き・期限**: `LICENSES/PEER-REVIEW-WATCH.md`"
                     "（外部の日付はここが権威。STATUS には導出できない値を書かない）。")

    lines = [
        "# STATUS — リポジトリ現況 (owner-facing BLUF)",
        "",
        "> このファイルは `npm run status`（`.github/scripts/generate_status.py`）が",
        "> **機械生成**します。手で編集しないでください（Check 121 が regenerate-compare で",
        "> 鮮度を機械強制＝drift を防ぐ）。スマホからの一目把握用の短い現況です。",
        "",
        "## これは何か",
        "",
        "- **プロジェクト**: AI-Driven PM ポートフォリオ（Vanilla JS SPA / GitHub Pages / 外部FWゼロ）。",
        "- **エンティティ**: Yuta Yokoi（横井雄太 / Yokoi Yuta、UI 表示は `yuta`）— AI-Driven PM / KERNEL Framework Designer。",
        "- **運用モデル**: 実装→検証→マージ→デプロイを **AI が自走**。人間（オーナー）の役割は **制御（goal/priority 提示）と監査（CI オールグリーン確認）のみ**。コードは AI が書き、人間は一文字も書かない（C5）。",
        "- **核**: リポジトリ自体がポートフォリオ（AI↔AI ドキュメントと機械強制 Check 群が中核資産）。描画サイトは付属物で、機能性（loads/displays/comprehensible）のみ死守。",
        "",
        "## 現況スナップショット",
        "",
        f"- **Pipeline-Version**: {version}",
        f"- **最新 Session Record**: #{latest_sr}（`AI2AI.md`）",
        "- **CI ゲート**: `npm run verify`（consistency Check + AIO digest + binary metadata + CSS lint + ESLint + node --check）が exit 0 で全緑が前提。behavior e2e が BLOCKING、homepage pixel screenshot は ADVISORY（§3(B)）。",
        "",
        "## ライセンス・トラック（ACD → OSI）",
        "",
        *lic_lines,
        "",
        "## 監査（スマホからの確認導線）",
        "",
        "> バッジは main の最新状態を **live に** 表示します（緑＝AI の自走が非破壊で通っている）。",
        "",
        *audit_lines,
        "",
        "## どこを見れば詳細が分かるか（live な真値の所在）",
        "",
        "- **cold-start で全体把握**: `CLAUDE.md` §7（ハンドオフ）→ `AI2AI.md` 最新 Session Record。",
        "- **consistency Check の総数（真値）**: `docs/architecture/total-check-runbook.md` §9（Check 70 が強制）。",
        "- **各ファイルの 1-to-1 ドキュメント**: `docs/files/<path>.md`。",
        "- **ファイルサイズ/perf 予算**: `docs/architecture/file-size-budget.md`（行数=Check 52 / shipped byte-weight=Check 120 / ESLint baseline=Check 60/72）。",
        "- **検証手順の再現 runbook**: `docs/architecture/total-check-runbook.md`。",
        "",
        "## 安全境界（AI 自走が越えないもの）",
        "",
        "- `.claude/settings.json` の自己権限拡張不可 / 機能性ゲート（behavior e2e）の維持 / C1〜C7 / force-push・rm -rf の deny。詳細は `CLAUDE.md` §7。",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    text = build_status()
    (ROOT / "STATUS.md").write_text(text, encoding="utf-8")
    print("STATUS.md regenerated.")


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'generate_status.py (docstring なし)')
        _sys_help.exit(0)
    main()

"""
checks_docs_mirror.py — docs/files 1-to-1 mirror-doc governance checks
(extracted from check_repository_consistency.py — check.py split track・category "docs-mirror").

This module owns the contiguous cluster of Checks 96-99 that govern the docs/files/ mirror
documentation layer: shipped-code 1-to-1 docs bijection (96), per-mirror frontmatter integrity
(97), the 5-axis section presence contract (98), and the README + _template presence (99).
Each Check reads its own target files directly (docs/files/**, the tracked shipped list); none
depends on the monolith's global html/style/mainjs content, so the cluster is self-contained and
needs no ctx enrichment. NOTE: Check 108 (docs/files ↔ tracked-files FULL bijection) is a
sibling mirror check but lives elsewhere (non-contiguous) and is left in the monolith for now.

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105
span this file). run(ctx) receives shared check()/ROOT by reference (exec 不使用), so append
semantics / BLOCKING propagation / exit code are byte-equivalent to the monolith.

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  96. Phase 1 shipped-code 1-to-1 docs bijection: Phase 1 対象 shipped code (33 ファイル) が
      `docs/files/<path>.md` のミラー構造で 1 対 1 ドキュメント化されていることを機械強制
      (Docs 七 Phase 計画の Phase 7 骨格 — Phase 2-6 完了時に対象拡張)。新規 shipped ファイル
      追加時の doc 漏れを pre-commit fail で構造防止。(BLOCKING)
  97. docs/files/*.md frontmatter integrity: 各 1 対 1 doc が必須 frontmatter
      (`file` / `audience` / `last-updated` / `canonical-ref`) を持ち、各キーが一意で、かつ `file:` 値が
      mirror 自身の派生ソースパス (docs/files/<path>.md → <path>) と一致することを機械強制。
      提出パケットの mirror は正本の `last-updated` と一致させ、正本だけ更新される鮮度ドリフトを止める。
      copy-paste で `file:` 更新を忘れ「別ファイルを指す mirror」が通過する silent drift
      (Check 78/80 の name==identifier と同型) を閉じる。drift を pre-commit で防止。(BLOCKING)
  98. docs/files/*.md 5+1-axis section presence: 各 1 対 1 doc が必須 6 セクション見出し
      (`## What` / `## Why` / `## How` / `## Constraints` / `## Change impact` /
      `## Audience-specific notes`) を持つことを機械強制 (`_template.md` 整合)。(BLOCKING)
      **98b は、試案の dir (`docs/architecture/acd-1.7-trials/`) に受けた file が、作成した AI を字で名乗ることを見る**
      (オーナーの依頼・2026-12-24「渡したファイルを取り込む時は、どの AI の作成かを明記してね」)。file 自身か写しの
      どちらかに名が在ればよい (JSON や TSV は断りの行を持てないので写しで名乗る)。名が正しいかは見ない。 (ADVISORY)
  99. docs/files/README.md + _template.md presence: 1 対 1 docs の inventory (README.md) と
      template (_template.md) が両方存在することを機械強制。(BLOCKING)
  371. mirror-doc volatile line-count citation guard: docs/files/**/*.md の Check 52 制約行が
       ハードコードした「現在行数」(`**Check 52**: N 行 ≤ M`) を含まないことを機械強制。現在行数は
       ファイル編集ごとに drift するが機械強制されておらず (私が本 session で 3 度手修正した drift-magnet)、
       25 mirror doc + 17 "module (N 行)" self-ref が実際に stale 化していた。行数の権威は
       file-size-budget.md §4 BUDGET-DATA (Check 52/71 が強制) と `wc -l` であり、mirror doc は
       それを指すべき。本 Check は volatile な現在行数引用の再注入を BLOCKING で防ぎ、doc は
       単一ソースへ誘導する (「現在値は file-size-budget.md / wc -l が権威」形式)。(BLOCKING)
  372. mirror-doc factory-dependency coverage: 各 `js/*.js` の factory `createXxx({...})` が
       引数注入する全依存名 (単一文字 `h` を除く) が、対応する mirror doc
       `docs/files/js/<x>.js.md` に whole-word で言及されていることを機械強制。factory の依存が
       変わると Check 119 が *docstring* の【依存】節更新を BLOCKING 強制するが、docs/files の
       *mirror doc* の依存記述は未強制で、#674 (pomodoro-page に CONSTANTS 注入 → mirror が
       silent stale) を含め 9 mirror doc が stale/不完全な factory signature を持っていた
       (例: store.js.md `createStore({Storage})` ← 実 8 依存 / theme.js.md `createTheme({Storage})`
       ← 実 {State, Toast})。Check 119 の docstring 面に対する mirror-doc 面 (Check asymmetry の
       是正)。依存の再注入時に mirror doc も同期させることを構造強制する。(BLOCKING)

  419. `docs/files/**/*.md` の frontmatter `canonical-ref:` に書かれた **ファイル参照が実在する**
       ことを BLOCKING 強制。mirror doc は「この file を理解するには次を読め」という**読者の
       導線**で、参照が解決しないとその導線は行き止まりになる。だが参照は本文ではなく
       frontmatter にあるため人の目に触れにくく、リネーム/移動で silent に腐る
       (実測 2026-08-10: 511 参照中 **7 件**が解決せず — いずれも `aio-manifest.json` /
       `total-check-runbook.md` のような **裸のファイル名**で、リポジトリの他の記述は
       repo-relative なフルパスを使うのに、そこだけ path が欠けていた)。
       解決は「repo root からの相対」または「**その doc が説明している source file の
       ディレクトリからの相対**」のどちらかで満たせばよい (兄弟モジュールを名前だけで
       参照する既存の慣習を壊さないため)。`http(s)` は対象外。Check 108 (mirror bijection) が
       *file の存在* を守るのに対し、本 Check は *mirror が指す先* を守る。(BLOCKING)
  440. コード側から `docs/` へのパス参照が解決する: shipped JS / e2e / playwright.config.cjs の
       コメントには「詳細はこの doc を読め」という **読者の導線** が書かれている
       (例: `docs/files/playwright.config.cjs.md` の落とし穴表)。リネームや移動で参照が腐ると
       **読者はどこにも辿り着けない** が、コメントなので lint も test も気付かない。
       Check 419 は `docs/files/**` の frontmatter だけを見ており **コード側は射程外** だった。
       実測 (2026-08-21): 対象 7 参照すべて解決 = 誤検出ゼロ。prose 全般 (#977 で「Check に
       しない」と判断済み・歴史的記述を壊す圧力になる) とは違い、**コードコメントの導線は
       常に「今そこにある doc」を指すべき** なので機械強制する。(BLOCKING)
  105. check-repository-consistency-map.md ↔ implementation Check-number bijection: the map
       documents EXACTLY the set of check numbers the implementation defines (section headers
       1..N, alpha sub-checks like 73a normalized to 73). The cross-document counterpart of
       Check 45 (docstring ↔ section bijection): it catches the "added a Check but forgot the
       map row" drift class structurally, so the human-facing check inventory can never fall
       silently behind the implementation. 2026-11-12 (監査 #12 / #13・本体から移した): 実装した
       番号はどれも枝番でない `| N |` の行を持つこと (7b / 7c が 7 の行の代わりになっていた)、
       各区間 `# ── N.` は自分の番号を名指す check 呼び出し (check / errors.append / warnings.append)
       を AST 上に持つこと (見出しのコメントだけの区間も「実装」と数えていた)。(BLOCKING)
"""
import ast
import re
import json


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 105. check-repository-consistency-map.md ↔ implementation bijection (BLOCKING) ─────
    # 本体 (check_repository_consistency.py) から 2026-11-12 に移した。map の `| N |` / `| Na |` の行の番号と、
    # 全 Check module の `# ── N.` の番号の集合が一致すること。加えて (監査 #12) 枝番の行だけでは足りず、実装した
    # 番号はどれも枝番でない行を持つこと、(監査 #13) 各区間が自分の番号を名指す check 呼び出しを持つこと
    from _lib_check_map import check_map_paths, check_map_text  # 地図の file の一覧は 1 か所 (分けた日に 2 つ目を足す)
    _map105 = (check_map_paths(ROOT) or [ROOT / "docs" / "architecture" / "check-repository-consistency-map.md"])[0]
    _srcs105 = getattr(ctx, "CHECK_SOURCE_FILES", None)
    if _map105.exists() and _srcs105:
        _rows105 = re.findall(r"^\|\s*(\d+)([a-z]?)\s*\|", check_map_text(ROOT), re.MULTILINE)
        _map_nums105 = {int(n) for n, _a in _rows105}
        _bare105 = {int(n) for n, a in _rows105 if not a}
        _, _impl_sec105 = ctx.aggregate_check_numbers()
        _impl_nums105 = set(_impl_sec105)
        _nobare105 = sorted(_impl_nums105 - _bare105)
        _hollow105 = []
        for _f105 in _srcs105:
            if not _f105.exists():
                continue
            _t105 = _f105.read_text(encoding="utf-8")
            try:
                _tree105 = ast.parse(_t105)
            except SyntaxError:
                continue          # 構文の誤りは Check 10 / 431 が受ける
            _calls105 = [_c for _c in ast.walk(_tree105) if isinstance(_c, ast.Call) and (
                (isinstance(_c.func, ast.Name) and _c.func.id == "check")
                or (isinstance(_c.func, ast.Attribute) and _c.func.attr == "check")
                or (isinstance(_c.func, ast.Attribute) and _c.func.attr == "append"
                    and isinstance(_c.func.value, ast.Name) and _c.func.value.id in ("errors", "warnings")))]
            _hs105 = [(_i + 1, int(_m.group(1))) for _i, _l in enumerate(_t105.split("\n"))
                      for _m in [re.match(r"^\s*#\s*──\s*(\d+)\.", _l)] if _m]
            for _k, (_ln, _n) in enumerate(_hs105):
                _hi = _hs105[_k + 1][0] if _k + 1 < len(_hs105) else 10 ** 9
                if not any(_ln < _c.lineno < _hi and re.search(r"Check %d(?!\d)" % _n, ast.get_source_segment(_t105, _c) or "")
                           for _c in _calls105):
                    _hollow105.append(f"{_f105.name}: Check {_n}")
        check(
            bool(_impl_nums105) and _map_nums105 == _impl_nums105 and not _nobare105 and not _hollow105,
            f"Check 105: check-repository-consistency-map.md documents exactly the {len(_impl_nums105)} implemented checks "
            "(map ↔ implementation bijection・どの番号も枝番でない行を持ち、どの区間も自分の番号を名指す check 呼び出しを持つ)",
            f"Check 105: check-map and implementation have drifted — only in map: {sorted(_map_nums105 - _impl_nums105)}; "
            f"missing a map row: {sorted(_impl_nums105 - _map_nums105)}; 枝番の行しか無い番号: {_nobare105}; "
            f"自分の番号を名指す check 呼び出しの無い区間 (見出しだけの区間): {_hollow105}",
            blocking=True,
        )
    else:
        check(False, "", "Check 105: check-map か CHECK_SOURCE_FILES が無い —— 対応を検証できない", blocking=True)

    # ── 96. Phase 1 shipped-code 1-to-1 docs bijection (BLOCKING) ────────────────
    # Docs Phase 7 骨格: Phase 1 対象 shipped code (33 ファイル) が `docs/files/<path>.md`
    # のミラー構造で 1 対 1 ドキュメント化されていることを機械強制。新規 shipped ファイルを
    # 追加するたびに対応 doc も同時に作成しないと pre-commit fail。Phase 2-6 は順次拡張。
    _phase1_targets96 = [
        # Phase 1: shipped code (33)
        "main.js", "index.html", "style.css", "sw.js", "aio-guard.js",
        "error-suppressor.js", "karte-init.js", "theme-init.js",
        "googlea7059bedc6fe8bdc.html",
        "js/aidk-rails.js", "js/apps.js", "js/brand.js", "js/components.js",
        "js/constants.js", "js/fatal-overlay.js", "js/identity.js",
        "js/meta-management.js", "js/mobile-drawer.js", "js/page-meta.js",
        "js/pages.js", "js/perf-guards.js", "js/pure-utils.js",
        "js/quiz-renderer.js", "js/router.js", "js/state.js",
        "js/storage.js", "js/store.js", "js/theme.js", "js/ui-components.js",
        "js/quiz/architecture-quiz-data.js", "js/quiz/aws-quiz-data.js",
        "js/quiz/pm-quiz-data.js", "js/quiz/quality-quiz-data.js",
        # Phase 2: AIO 正本層 + crawler 制御 (11)
        "llms.txt", "llms-full.txt", "llms_well-known.txt",
        ".well-known/llms.txt", ".well-known/llms_well-known.txt",
        ".well-known/aio-manifest.json", ".well-known/index.json",
        ".well-known/agent-skills/index.json", ".well-known/mcp.json",
        "robots.txt", "sitemap.xml",
        # Phase 3: config / scripts / workflows / Claude Code (25)
        ".github/scripts/_lib_io.py",
        ".github/scripts/aio_monitoring.py",
        ".github/scripts/check_aio_digests.py",
        ".github/scripts/check_binary_aio_metadata.py",
        ".github/scripts/check_css_stylelint.py",
        ".github/scripts/check_public_deployment_freshness.py",
        ".github/scripts/check_repository_consistency.py",
        ".github/scripts/update_aio_digests.py",
        ".github/scripts/update_binary_aio_organization.py",
        ".github/workflows/aio-monitoring.yml",
        ".github/workflows/architecture-validation.yml",
        ".github/workflows/auto-update-aio-digests.yml",
        ".github/workflows/playwright-regression.yml",
        ".github/workflows/update-playwright-snapshots.yml",
        ".github/dependabot.yml",
        ".claude/settings.json",
        ".claude/README.md",
        ".claude/CLAUDE.md",
        ".claude/agents/aio-guardian.md",
        ".claude/agents/check-author.md",
        ".claude/agents/repo-auditor.md",
        ".claude/commands/archive-incidents.md",
        ".claude/commands/deliver.md",
        ".claude/commands/verify.md",
        ".claude/commands/audit.md",
        ".claude/commands/sync-docs.md",
        ".claude/commands/increment.md",
        ".claude/skills/repo-status/SKILL.md",
        ".stylelintrc.json",
        "eslint.config.mjs",
        "package.json",
        "package-lock.json",
        "playwright.config.cjs",
        "e2e/portfolio.spec.js",
        # e2e spec テーマ別分割 (2026-07-07・肥大化解消 3,475 行 → テーマ別 ≤647 行)
        "e2e/aio-meta.spec.js", "e2e/fatal.spec.js", "e2e/projects.spec.js",
        "e2e/command-palette.spec.js", "e2e/theme-sw.spec.js", "e2e/drawer.spec.js",
        "e2e/quiz.spec.js", "e2e/apps-task.spec.js", "e2e/apps-settings.spec.js",
        "e2e/apps-ai-notes.spec.js", "e2e/apps-pomodoro.spec.js",
        "e2e/navigation-a11y.spec.js", "e2e/resilience.spec.js",
        "e2e/focus-regression.spec.js", "e2e/a11y-axe.spec.js",
        "e2e/security-proxy.spec.js",
        # Phase 4: binary assets (2)
        "yuta-yokoi-ai-pm-orchestration-system.webp",
        "yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3",
        # Phase 5: dot files / meta config (6)
        ".editorconfig", ".gitattributes", ".gitignore",
        ".mcp.json", ".nvmrc", ".nojekyll",
        # Phase 6: root docs + docs/* meta-docs (47)
        "AI2AI.md", "CLAUDE.md", "Claude2Claude.md", "ChatGPT2ChatGPT.md",
        "README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md",
        "CODEOWNERS", "CHANGELOG.md",
        "docs/README.md",
        "docs/architecture/check-repository-consistency-map.md",
        "docs/architecture/check-repository-consistency-map-2.md",
        "docs/architecture/file-size-budget.md",
        "docs/architecture/main-js-extraction-map.md",
        "docs/architecture/major-update-readiness.md",
        "docs/architecture/repository-maintainability-map.md",
        "docs/architecture/research-application-policy.md",
        "docs/architecture/total-check-runbook.md",
        "docs/evidence/ai-pioneer-identity-review.md",
        "docs/evidence/public-deployment-freshness-review.md",
        "docs/incident-artifacts/README.md",
        "docs/incident-artifacts/decision-v80-e2e-and-maintainability-stage-1.md",
        "docs/incident-artifacts/decision-v80-maintainability-roadmap.md",
        "docs/incident-artifacts/decision-v80-phase2-aio-update-canary.md",
        "docs/incident-artifacts/decision-v80-phase2-artifact-governance.md",
        "docs/incident-artifacts/decision-v80-phase2-ci-hygiene.md",
        "docs/incident-artifacts/decision-v80-phase2-ci-hygiene-2.md",
        "docs/incident-artifacts/decision-v80-phase2-ci-hygiene-3.md",
        "docs/incident-artifacts/decision-v80-phase2-ci-hygiene-4.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-aio-update-canary.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-artifact-governance.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-baseline-gate-doc-hardening.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-ci-baseline-pipeline-hardening.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-ci-hygiene-4.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-consistency-invariant-hardening.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-console-fix-and-eslint-v10-and-research-application.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-dependency-modernization-and-flat-config.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-dev-ergonomics-and-lint-coverage.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-domain-authority-worksfor.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-lint-hygiene-and-doc-sync.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-public-freshness-observation.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-pure-utility-and-static-data-extraction.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-quiz-domain-split-and-bloat-governance.md",
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-self-documentation-integrity.md",
        "docs/incident-artifacts/update-portfolio.v70-experiment.yml",
        "docs/session-records/AI2AI-archive.md",
        "docs/session-records/AI2AI-archive-old.md",
        "docs/session-records/incident-artifacts-archive-v74.md",
        # Final audit 漏れ補完 (4) — grep ベース全数監査で発見
        ".well-known/api-catalog",
        "jsconfig.json",
        "docs/evidence/aio-monitoring-log.json",
        "e2e/portfolio.spec.js-snapshots/homepage-baseline-chromium-linux.png",
        # aio-monitoring-log rotation archive (2026-07-07)
        "docs/evidence/aio-monitoring-log-archive.json",
        # Session handoff (本セッション末尾で AI-agnostic な引き継ぎ書を追加)
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-session-handoff-comment-injection.md",
        # why-only comment-injection increment record (handoff §10 の実行記録)
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-why-only-comment-injection.md",
        # self-drive operating-model 確立セッションの引き継ぎ書 (PR #60〜#64)
        "docs/incident-artifacts/improvement-notes-claude-v80-phase2-session-handoff-self-drive-operating-model.md",
        # 無限改善自走・全肥大化解消・防止 完全引き継ぎ書 (2026-07-07)
        "docs/incident-artifacts/improvement-notes-claude-v80-infinite-improvement-and-bloat-elimination-handoff.md",
    ]
    _missing96 = []
    for _t in _phase1_targets96:
        _doc = ROOT / "docs" / "files" / f"{_t}.md"
        if not _doc.exists():
            _missing96.append(_t)
    check(
        not _missing96,
        f"Check 96: all {len(_phase1_targets96)} Phase 1-6 files (shipped + AIO + config + binary + dot + meta-docs) have 1-to-1 docs",
        f"Check 96: missing 1-to-1 docs for: {_missing96} — `docs/files/_template.md` を元に作成せよ",
    )

    # ── 97. docs/files/*.md frontmatter integrity (BLOCKING) ─────────────────────
    # 各 1 対 1 doc が必須 frontmatter (file / audience / last-updated / canonical-ref) を
    # 持ち、かつ `file:` 値が自身の派生ソースパス (docs/files/<path>.md → <path>) と一致する
    # ことを機械強制。drift を pre-commit で防止。`file:` の self-coherence を加えることで、
    # mirror を copy-paste 新設した際に `file:` 更新を忘れ「別ファイルを指す mirror」が
    # Check 97/98 を通過してしまう silent drift (Check 78/80 の name==identifier と同型) を閉じる。
    _docs97_dir = ROOT / "docs" / "files"
    _bad97 = []
    if _docs97_dir.is_dir():
        for _md in _docs97_dir.rglob("*.md"):
            if _md.name in ("README.md", "_template.md"):
                continue
            _src = _md.read_text(encoding="utf-8")
            _fm = re.match(r"^---\s*\n([\s\S]*?)\n---\s*\n", _src)
            if not _fm:
                _bad97.append(f"{_md.relative_to(_docs97_dir)}: no frontmatter")
                continue
            _fm_body = _fm.group(1)
            _keys97 = re.findall(r"^([A-Za-z0-9_-]+):", _fm_body, re.MULTILINE)
            _dupes97 = sorted({k for k in _keys97 if _keys97.count(k) > 1})
            if _dupes97:
                _bad97.append(f"{_md.relative_to(_docs97_dir)}: duplicate frontmatter keys {_dupes97}")
            for _required in ["file:", "audience:", "last-updated:", "canonical-ref:"]:
                if not re.search(rf"^{_required}", _fm_body, re.MULTILINE):
                    _bad97.append(f"{_md.relative_to(_docs97_dir)}: missing {_required}")
            if _relmd97 == "LICENSES/ACD-1.0.submission.md.md":
                _canonical97 = ROOT / "LICENSES" / "ACD-1.0.submission.md"
                if _canonical97.is_file():
                    _canonical_text97 = _canonical97.read_text(encoding="utf-8")
                    _canonical_fm97 = re.match(r"^---\\s*\\n([\\s\\S]*?)\\n---\\s*\\n", _canonical_text97)
                    _canonical_date97 = re.search(r"^last-updated:\\s*(\\d{4}-\\d{2}-\\d{2})\\s*$", _canonical_fm97.group(1), re.MULTILINE) if _canonical_fm97 else None
                    _mirror_date97 = re.search(r"^last-updated:\\s*(\\d{4}-\\d{2}-\\d{2})\\s*$", _fm_body, re.MULTILINE)
                    if _canonical_date97 and _mirror_date97 and _canonical_date97.group(1) != _mirror_date97.group(1):
                        _bad97.append(
                            f"{_relmd97}: last-updated {_mirror_date97.group(1)} != canonical {_canonical_date97.group(1)}"
                        )
            # file: self-coherence — 値が mirror 自身の派生ソースパスと一致するか
            _relmd97 = _md.relative_to(_docs97_dir).as_posix()
            if _relmd97.endswith(".md"):
                _derived97 = _relmd97[:-len(".md")]
                _filefld97 = re.search(r"^file:\s*(\S+)", _fm_body, re.MULTILINE)
                if _filefld97 and _filefld97.group(1) != _derived97:
                    _bad97.append(
                        f"{_relmd97}: file:'{_filefld97.group(1)}' != derived source path '{_derived97}' "
                        "(mirror が別ファイルを指している — copy-paste drift)"
                    )
    check(
        not _bad97,
        f"Check 97: all docs/files/*.md have required frontmatter (file / audience / last-updated / canonical-ref) and file:==derived path",
        f"Check 97: doc frontmatter issues: {_bad97[:5]}{'...' if len(_bad97) > 5 else ''}",
    )

    # ── 98. docs/files/*.md 5-axis section presence (BLOCKING) ───────────────────
    # 各 1 対 1 doc が必須 5+1 セクション見出し (## What / ## Why / ## How / ## Constraints
    # / ## Change impact / ## Audience-specific notes) を持つことを機械強制。template と
    # のセクション整合を pre-commit で保証。
    _required_sections98 = ["## What", "## Why", "## How", "## Constraints", "## Change impact", "## Audience-specific notes"]
    _bad98 = []
    if _docs97_dir.is_dir():
        for _md in _docs97_dir.rglob("*.md"):
            if _md.name in ("README.md", "_template.md"):
                continue
            _src = _md.read_text(encoding="utf-8")
            _missing_sec = [s for s in _required_sections98 if s not in _src]
            if _missing_sec:
                _bad98.append(f"{_md.relative_to(_docs97_dir)}: missing {_missing_sec}")
    check(
        not _bad98,
        f"Check 98: all docs/files/*.md have required 5+1-axis sections (What / Why / How / Constraints / Change impact / Audience-specific notes)",
        f"Check 98: doc section issues: {_bad98[:3]}{'...' if len(_bad98) > 3 else ''}",
    )

    # 98b (ADVISORY・2026-12-24・機械層): 受けた file が作成した AI を名乗る。取り込んだ人と作成した AI は別で、git の
    #   author の名義だけでは後から読む人に見えない。commit の本文は CI の浅い clone で読めないので、file の側を見る
    from _lib_authoring_ai import unnamed_files as _unnamed98b
    _seen98b, _miss98b = _unnamed98b(str(ROOT))
    check(
        not _miss98b,
        f"Check 98b: 試案の dir の file {_seen98b} 本は、file 自身か写しのどちらかで作成した AI を名乗る",
        f"Check 98b (ADVISORY): 試案の dir に、file にも写しにも作成した AI の名が無い file {len(_miss98b)} 本: {_miss98b[:6]}。"
        "記録の末の断り (`AI-generated by <名>`) か、写しの What の文に作成した AI を書く。"
        "一覧は `python3 .github/scripts/_lib_authoring_ai.py`",
        blocking=False,
    )

    # ── 99. docs/files/README.md + _template.md presence (BLOCKING) ──────────────
    # 1 対 1 docs の inventory と template が存在することを機械強制。
    _inventory99 = ROOT / "docs" / "files" / "README.md"
    _template99 = ROOT / "docs" / "files" / "_template.md"
    check(
        _inventory99.exists() and _template99.exists(),
        "Check 99: docs/files/README.md (inventory) と _template.md (5-軸 template) が両方存在",
        f"Check 99: missing — README.md={_inventory99.exists()}, _template.md={_template99.exists()}",
    )

    # ── 371. mirror-doc volatile line-count citation guard (BLOCKING) ─────────────
    # mirror doc の Check 52 制約行が現在行数 (`**Check 52**: N 行 ≤ M`) をハードコードすると、
    # 対象ファイルの編集ごとに drift するが機械強制されていなかった (25 mirror doc + 17 "module
    # (N 行)" self-ref が実際に stale 化・私が本 session で 3 度手修正した drift-magnet)。行数の
    # 権威は file-size-budget.md §4 BUDGET-DATA (Check 52/71) と `wc -l` であり、mirror doc は
    # それを指すべき。本 Check は volatile な現在行数引用 (`**Check 52**: <数字> 行 ≤`) の再注入を
    # BLOCKING で防ぐ。正規形は `**Check 52**: 行数予算 ≤ M 行（現在値は file-size-budget.md / wc -l が権威）`。
    _docs371 = ROOT / "docs" / "files"
    _bad371 = []
    if _docs371.is_dir():
        _re371 = re.compile(r"\*\*Check 52\*\*:\s*[0-9][0-9,]*\s*行\s*≤")
        for _md371 in _docs371.rglob("*.md"):
            if _md371.name in ("README.md", "_template.md"):
                continue
            if _re371.search(_md371.read_text(encoding="utf-8", errors="replace")):
                _bad371.append(_md371.relative_to(_docs371).as_posix())
    check(
        not _bad371,
        "Check 371: mirror doc の Check 52 制約が volatile な現在行数を hardcode しない "
        "(行数権威は file-size-budget.md / wc -l)",
        f"Check 371: volatile な現在行数引用 (`**Check 52**: N 行 ≤`) が {_bad371[:5]} に残存。"
        "`**Check 52**: 行数予算 ≤ M 行（現在値は file-size-budget.md §4 / wc -l が権威）` 形式へ正規化せよ "
        "(drift-magnet の構造防止)",
        blocking=True,
    )

    # ── 372. mirror-doc factory-dependency coverage (BLOCKING) ────────────────────
    # 各 js/*.js の factory `createXxx({...})` が注入する全依存名 (単一文字 h を除く) が、対応する
    # mirror doc に whole-word で言及されることを機械強制。factory 依存が変わると Check 119 が
    # docstring の【依存】節更新を BLOCKING 強制するが、docs/files の mirror doc の依存記述は未強制で、
    # #674 (pomodoro-page に CONSTANTS 注入 → mirror silent stale) を含め 9 mirror doc が stale/不完全な
    # signature を持っていた。Check 119 の docstring 面に対する mirror-doc 面 (Check asymmetry の是正)。
    _js372 = ROOT / "js"
    _docsjs372 = ROOT / "docs" / "files" / "js"
    _bad372 = []
    if _js372.is_dir() and _docsjs372.is_dir():
        for _jsf372 in sorted(_js372.glob("*.js")):
            _src372 = _jsf372.read_text(encoding="utf-8", errors="replace")
            _m372 = re.search(r"export function create[A-Za-z]+\(\{([^}]*)\}\)", _src372, re.DOTALL)
            if not _m372:
                continue
            _deps372 = [d.strip() for d in _m372.group(1).split(",") if d.strip()]
            _doc372 = _docsjs372 / f"{_jsf372.name}.md"
            if not _doc372.exists():
                continue  # Check 108 が mirror 存在を別途強制
            _dtext372 = _doc372.read_text(encoding="utf-8", errors="replace")
            _miss372 = [d for d in _deps372
                        if len(d) > 1 and not re.search(r"\b" + re.escape(d) + r"\b", _dtext372)]
            if _miss372:
                _bad372.append(f"{_jsf372.name}.md: {_miss372}")
    check(
        not _bad372,
        "Check 372: 各 js/*.js factory の全注入依存が対応 mirror doc に言及されている "
        "(Check 119 docstring 面の mirror-doc 版)",
        f"Check 372: mirror doc が factory 依存を未記載 (stale/不完全 signature): {_bad372[:5]}。"
        "正しい createXxx({...}) signature へ同期せよ (#674 の Check asymmetry class)",
        blocking=True,
    )


    # ── 419. docs/files の canonical-ref が実在ファイルを指す (読者導線の行き止まり防止) ──
    # mirror doc の frontmatter は「この file を理解するには次を読め」という導線だが、本文でなく
    # frontmatter にあるため人の目に触れにくく、リネーム/移動で silent に腐る。実測 2026-08-10 で
    # 511 参照中 7 件が解決せず (いずれも repo-relative なフルパスでなく裸のファイル名だった)。
    # 解決は root 相対 / 対象 source file のディレクトリ相対のどちらでもよい (兄弟参照の慣習を尊重)。
    _EXT419 = r"(?:cjs|mjs|json|yaml|yml|html|py|js|md|txt|css)"
    _tok419 = re.compile(r"[\w./\-]+\." + _EXT419 + r"\b")
    _bad419 = []
    _refs419 = 0
    for _doc419 in sorted((ROOT / "docs" / "files").glob("**/*.md")):
        _txt419 = _doc419.read_text(encoding="utf-8", errors="replace")
        _fm419 = re.match(r"---\n(.*?)\n---\n", _txt419, re.S)
        if not _fm419:
            continue
        _cr419 = re.search(r"^canonical-ref:\s*(.+)$", _fm419.group(1), re.M)
        if not _cr419:
            continue
        _file419 = re.search(r"^file:\s*(.+)$", _fm419.group(1), re.M)
        _srcdir419 = (ROOT / _file419.group(1).strip()).parent if _file419 else ROOT
        for _t419 in _tok419.findall(_cr419.group(1)):
            if _t419.startswith("http"):
                continue
            _refs419 += 1
            if not any((_c419).exists() for _c419 in (ROOT / _t419.lstrip("/"), _srcdir419 / _t419)):
                _bad419.append(f"{_doc419.relative_to(ROOT).as_posix()} → {_t419}")
    check(
        not _bad419,
        f"Check 419: docs/files の canonical-ref が全て実在ファイルへ解決 ({_refs419} 参照)",
        ("Check 419: canonical-ref が解決しない参照がある: " + "; ".join(_bad419[:5])
         + " — mirror doc の frontmatter は『この file を理解するには次を読め』という読者の導線で、"
           "解決しないと行き止まりになる。frontmatter は本文と違って人の目に触れにくく "
           "リネーム/移動で silent に腐るため機械強制する。repo-relative なフルパスへ直すか、"
           "対象 source file から見た相対パスにせよ"),
        blocking=True,
    )

    # ── 440. コード側から docs/ へのパス参照が解決する (BLOCKING) ──────────────────
    # shipped JS / e2e / playwright.config.cjs のコメントに書かれた「詳細はこの doc を読め」
    # という導線が腐っていないことを強制する (詳細は docstring)。
    _pat440 = re.compile(r"(docs/[A-Za-z0-9_./-]+\.(?:md|py|js|json|txt))")
    _files440 = (
        sorted((ROOT / "e2e").glob("*.js"))
        + sorted((ROOT / "js").glob("*.js"))
        + [ROOT / "main.js", ROOT / "sw.js", ROOT / "playwright.config.cjs"]
    )
    _bad440 = []
    _total440 = 0
    for _f440 in _files440:
        if not _f440.exists():
            continue
        for _m440 in _pat440.finditer(_f440.read_text(encoding="utf-8")):
            _ref440 = _m440.group(1)
            _total440 += 1
            if not (ROOT / _ref440).exists():
                _bad440.append(f"{_f440.name} -> {_ref440}")
    check(
        _total440 > 0 and not _bad440,
        f"Check 440: コード側から docs/ への参照 {_total440} 件がすべて実在ファイルへ解決",
        (f"Check 440: 解決しない docs/ 参照がある: {_bad440[:5]} — コメントの導線が腐ると "
         "読者はどこにも辿り着けないが、コメントなので lint も test も気付かない。"
         "パスを直すか、参照ごと消せ"
         if _bad440 else
         "Check 440: コード側に docs/ 参照が 1 つも無い — 走査先が変わった可能性 "
         "(対象が空だと「解決しない参照ゼロ」で vacuous に緑になる)"),
        blocking=True,
    )

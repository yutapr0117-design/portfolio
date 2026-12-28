"""
checks_tooling.py — repository dev-tooling & Claude Code config-file integrity checks
(extracted from check_repository_consistency.py — check.py split track・category "dev-tooling/.claude config").

This module owns the contiguous cluster of governance/tooling meta-file integrity Checks 74-80:
_lib_io.py helper API (74), incident-artifacts README inventory (75), .claude/settings.json
security baseline (76), .claude/commands frontmatter (77), .claude/agents frontmatter (78),
.mcp.json parsability (79), .claude/skills SKILL.md frontmatter (80). Each Check reads its own
target file(s) directly (no dependency on the monolith's global html/style/mainjs content), so
the cluster is self-contained and needs no ctx enrichment.

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105
span this file). run(ctx) receives shared check()/ROOT/warnings by reference (exec 不使用), so
append semantics / BLOCKING propagation / exit code are byte-equivalent to the monolith.

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  74. .github/scripts/_lib_io.py helper module integrity: Plan C で抽出した純 helper module
      `_lib_io.py` が `read` / `read_bytes` / `extract` / `csp_sri_hash` の 4 public 関数を
      export することを機械強制する。sibling import の path 解決が壊れると script 全体が
      ImportError で実行不能になり catastrophic に CI が落ちる。本 Check は import 成功時に
      実行され、import 失敗時はそれ自体が fail-fast する設計 — 本 Check の役割は helper module
      の API 契約 (4 関数の存在) を構造的に固定する。(BLOCKING)
  75. docs/incident-artifacts/ README inventory completeness: docs/incident-artifacts/ 配下の
      全 *.md / *.yml ファイルが README.md に列挙されていることを機械強制する。Plan D の
      「物理移動なし、README で grouping を提供」設計を機械強制化したもので、incident-artifact
      追加時に README 更新を忘れる drift を pre-commit で構造的に閉じる。README 自身は
      inventory から除外。(BLOCKING)
  76. .claude/settings.json self-drive safety-boundary baseline: 完全 AI 自走を「安全に」
      成立させている settings.json の deny 境界 (AI2AI.md STEP 3「越えない安全境界」) が silent
      に消えていないことを機械強制する。検証する deny: (a) self-permission-widening 防止 =
      `Edit/Write(.claude/settings.json)`、(b) 破壊的操作 = `git push --force`/`-f`・`rm -rf`、
      (c) 全 stage 事故防止 = `git add .`/`-A`/`--all`、(d) C6 binary 保護 = `*.webp`/`*.mp3`
      Edit/Write deny。safety net を「暗黙の約束」から「機械強制契約」へ昇格させる。とりわけ (a) が
      消えると AI が自身の権限を自己拡張でき、人間の制御境界が崩壊するため最重要。(BLOCKING)
  77. .claude/commands/ slash-command frontmatter integrity: .claude/commands/*.md の全 slash-
      command 定義が、Claude Code 仕様に従った frontmatter (`---\ndescription: <text>\n---`) を
      持つことを機械強制する。description フィールド消失で Claude Code は command を skill
      listing から拾えなくなる silent failure に陥るため、構造的に閉じる。(BLOCKING)
  78. .claude/agents/ sub-agent frontmatter integrity: .claude/agents/*.md の全 sub-agent
      定義が、Claude Code 仕様の frontmatter (`name:` + `description:`) を持ち、かつ `name:` が
      ファイル名 stem と一致することを機械強制する。description は Agent tool の subagent_type
      選択時の真値で、消失すると orchestrator が agent を呼び出せず silent unavailability になる。
      name≠stem だと docs (例 .claude/CLAUDE.md の invocation table) がファイル名で参照する agent を
      Claude が name で解決できず dangling reference が silent に生じる。(BLOCKING)
  79. .mcp.json JSON parsability: `.mcp.json` (MCP server project-scope config) が JSON として
      parse 可能かつ `mcpServers` dict を含むことを機械強制する。parse 失敗は Claude Code 起動
      時の catastrophic 障害になるため、早期検出が必要。空 `mcpServers: {}` の placeholder は
      OK。ファイル不在は ADVISORY (optional)。(BLOCKING when present)
  80. .claude/skills/*/SKILL.md frontmatter integrity: .claude/skills/<name>/SKILL.md の全 skill
      定義が、Claude Code 仕様の frontmatter (`name:` + `description:`) を持ち、かつ `name:` が
      親ディレクトリ名と一致することを機械強制する。skill description は Claude が proactive な
      skill 呼び出し判断に使う重要シグナルで、消失すると skill は登録されても呼び出されなくなる
      silent unavailability になる。name≠dirname は解決分裂を招く (Check 78 と同型の
      identifier-coherence)。(BLOCKING when present, ADVISORY when absent)
  481. **JS を走査する Check は、コメントを共有の字句 helper (`_lib_io.strip_js_comments`) で消す**
       (BLOCKING)。(a) `checks_*.py` に「`/* */` を消す re.sub の直後に `//` を消す re.sub」という
       2 段の形も、`//` を消す 1 段の re.sub も無いこと (後者は文字列中の `https://` から行末まで
       消す・2026-11-02 に 18 箇所を helper へ移した。CSS は `//` を持たないので 1 段の `/* */`
       除去は対象外)。(b) helper が
       罠を集めた fixture を正しく処理すること。2026-11-01 に実測: 2 段の形は `//` コメント中の
       `js/quiz/*-quiz-data.js` をブロックコメントの始まりと読み、次の `*/` まで**実コードごと消す**
       ——main.js で 74 行、e2e spec 2 本で 52 行と 84 行。**Check 124 (サイト UI の匿名性ガード) は、
       その 74 行に実名が入っても見えていなかった。** helper は espree のコメント範囲と 80 file
       全件で完全一致を確認してある。
  507. **safe_merge.py --reland の衝突の解き方が、作った衝突の塊で期待どおりに解く** (BLOCKING・2026-11-29・d7):
       reland は数の行の衝突を自動で解いて新しい PR を出す。解き方を誤ると、古い行が戻る・行が二重になる形が、緑のまま main に入る
       (2026-11-29: main が B1・B2 を、PR が B3 を変えた BOTTLENECKS の塊で B1〜B3 が 2 行ずつになった・#4374 で行ごとの 3-way に直した。
       11-15 の #3260 では REFLECTION-BACKFILL に 42 行の重複が入り、翌日に手で直された)。解き方には検査も mutation も無かった。
       作った衝突の塊を `resolve_numbers_only` に通し、期待どおりかを見る: 両側が行を足しただけ (元の行なし / 元の行あり) は両方を残す・
       予算表の実測行数だけが違う行は main 側・別々の行を変えた塊は両側の変更を採る (古い行を足さない)・同じ行を別々に変えた塊は解かずに止める・
       行数が違い PR 側が変えた元の行が main 側に残る塊は止める。条番号・法令年・根拠の説明・削除と訂正も勝手に片側を捨てない。
       file の頭の `last-updated:` の 1 行 (と空行) だけの塊は新しい日付の側 (同じなら main 側・2026-12-02・統合の依頼)。**逆側**: 作った塊の形しか見ない (実際の衝突の形の全部ではない)。
  512. **`.github/scripts/` の doctest が全部通る** (ADVISORY・2026-12-21・機械層 b4c023・本体は `run_all_doctests.py`):
       doctest は、どこかが testmod を呼ぶか Check 489 の表がその道具の self-test を回すときにだけ走る。2026-12-21 に数えると、doctest を
       持つ 70 本 (1,130 例) のうち 7 本・約 135 例 (`scan_draft_ambiguity.py` の 91 例 —— Check 468ab の型の判定の例 —— ほか) が CI の
       どこでも回っていなかった。`>>> ` の行を持つ file を名の一覧なしで全部拾い、別の process で testmod を回す (0.3 秒)。失敗・import の
       失敗・`>>> ` を持つのに例を集めない module を名指す。作り物の module の self-test も回す (拾い漏れ・失敗の見逃し・循環 import の組を当てる)。
       ADVISORY から始め、BLOCKING へ上げるのは合議 (他人の PR を止めうる)。**逆側**: doctest の無い道具は数に入らない。doctest が正しい
       仕様かは見ない。
  513. **1.8 の試しの草案 (`docs/architecture/acd-*-trials/ACD-*-DRAFT.txt`) が `--guard` の字の照らしを通る** (ADVISORY・2026-12-28・機械層 d39bc1):
       次版の草案は門の間 `LICENSES/` の外の trials で書くので、作業中の草案を 1 つと決めて読む Check 468 系を受けない。採用の PR が
       468u の目印・468r の状態の語・468d の gap・使われない定義語・指す条の無い参照・80 桁・義務語 (468g)・非 ASCII・節番号の連番を
       落としても、`LICENSES/` へ移す日まで誰も鳴らなかった。trials の草案ごとに `measure_clause_overlap.py --guard` を別の process で回し、
       rc が 0 でない草案と ⚠ の行を名指す。草案が 1 つも無ければ OK と言って数 0 を名乗る。ADVISORY から始め、BLOCKING は合議。
       **逆側**: 語数・冒頭の一覧・CHANGELIST の照合 (468n / 468s / 498 (k)) は当てない。字が当たるかだけで、効果が動くかは見ない。
"""
import re
import json


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    warnings = ctx.warnings

    # ── 74. .github/scripts/_lib_io.py helper module integrity (BLOCKING) ────────
    # Plan C で抽出した純 helper module `_lib_io.py` が check_repository_consistency.py
    # から import 解決され、`read` / `read_bytes` / `extract` / `csp_sri_hash` の 4 public
    # 関数を export することを機械強制する。sibling import の path 解決が一度でも壊れる
    # (e.g. file rename / Python のディレクトリ走査仕様変更) と、check_repository_
    # consistency.py 全体が ImportError で実行不能になり CI が catastrophic に落ちる。
    # 本 Check は import に成功した時点で実行されるため、import 失敗時はそれ自体が
    # 上位 BLOCKING (script 起動失敗) として fail-fast する設計。本 Check の役割は
    # 「helper module の API 契約 (4 関数の存在) を構造的に固定」する。
    _lib74 = ROOT / ".github" / "scripts" / "_lib_io.py"
    if _lib74.exists():
        _lib_src74 = _lib74.read_text(encoding="utf-8")
        _required74 = ["read", "read_bytes", "extract", "csp_sri_hash"]
        _missing_api74 = [
            fn for fn in _required74
            if not re.search(rf"^def {fn}\b", _lib_src74, re.MULTILINE)
        ]
        check(
            not _missing_api74,
            f"Check 74: _lib_io.py exports all {len(_required74)} required helpers ({_required74})",
            f"Check 74: _lib_io.py missing required helpers: {_missing_api74} — "
            f"Plan C 抽出 helper module の API 契約違反。4 関数の def を保持せよ",
        )
    else:
        check(
            False,
            "Check 74: _lib_io.py exists",
            "Check 74: .github/scripts/_lib_io.py が存在しない — Plan C 抽出 helper module が消失",
        )

    # ── 75. docs/incident-artifacts/ README inventory completeness (BLOCKING) ────
    # docs/incident-artifacts/ 配下の全 *.md / *.yml ファイルが README.md に列挙されている
    # ことを機械強制する。Plan D の「物理移動なし、README で年次/種別 grouping を提供」
    # 設計を機械強制化したもので、incident-artifact 追加時に README 更新を忘れる drift
    # を pre-commit で構造的に閉じる。README 自身は inventory から除外。
    _artifacts75 = ROOT / "docs" / "incident-artifacts"
    _readme75 = _artifacts75 / "README.md"
    if _readme75.exists() and _artifacts75.is_dir():
        _readme_src75 = _readme75.read_text(encoding="utf-8")
        _entries75 = [
            p.name for p in _artifacts75.iterdir()
            if p.is_file() and p.name != "README.md" and not p.name.startswith(".")
        ]
        _missing75 = [n for n in _entries75 if n not in _readme_src75]
        check(
            not _missing75 and len(_entries75) > 0,
            f"Check 75: docs/incident-artifacts/README.md lists all {len(_entries75)} artifact files",
            f"Check 75: README.md not listing {len(_missing75)} artifact(s): {_missing75[:5]}{'...' if len(_missing75) > 5 else ''} — "
            f"新規 artifact 追加時は README.md にも列挙せよ (Plan D inventory governance)",
        )
    else:
        check(
            False,
            "Check 75: docs/incident-artifacts/README.md exists",
            "Check 75: docs/incident-artifacts/README.md が無い — Plan D inventory が消失",
        )

    # ── 76. .claude/settings.json security baseline (BLOCKING) ───────────────────
    # .claude/settings.json は Claude Code agent の権限境界を定義する重要設定。完全 AI 自走
    # (Operating Model: AI が implement→verify→merge→deploy を自走、人間は監査のみ) を「安全に」
    # 成立させているのは、settings.json の deny が宣言する「越えない安全境界」そのものである。
    # よってこれらの deny が silent に消えていないことを機械強制し、「設定ファイルに依存する暗黙の
    # 約束」を「機械強制契約」へ昇格させる。検証する deny (AI2AI.md STEP 3「自走しても越えない安全
    # 境界」と対応):
    #   (a) self-permission-widening 防止 = `Edit/Write(.claude/settings.json)` deny (境界 a)。
    #       これが消えると AI が自分の権限を自己拡張でき、人間の制御境界が崩壊する = 最重要。
    #   (b) 破壊的操作 deny = `git push --force`/`-f` (force-push)・`rm -rf` (境界 d)。
    #   (c) 全 stage 事故防止 = `git add .`/`-A`/`--all` deny。
    #   (d) C6 binary 保護 = `*.webp`/`*.mp3` への Edit/Write deny。
    # いずれか一つでも欠けると自走運用の安全前提が崩れるため BLOCKING。
    _settings76 = ROOT / ".claude" / "settings.json"
    if _settings76.exists():
        try:
            _sdata76 = json.loads(_settings76.read_text(encoding="utf-8"))
            _deny76 = _sdata76.get("permissions", {}).get("deny", [])
            # 各 safety boundary を「deny の規則が、その境界を越える見本の操作に当たるか」で判定する (2026-11-11・監査
            #   #124〜#126)。以前は deny の要素に印の部分文字列が在るかを見ていたので、規則を狭めても (`Bash(git push
            #   --force origin main)` は他の branch への force-push を止めない)、Edit と Write の片方を消しても
            #   (`*.webp` は 1 要素で満たされた) 通った。settings.local.json への deny も同じ自己拡張の経路なので見る
            import fnmatch as _fn76

            def _denies76(_tool, _sample):
                for _d in _deny76:
                    _m = re.fullmatch(r"(\w+)\((.*)\)", _d.strip())
                    if _m and _m.group(1) == _tool and _fn76.fnmatchcase(_sample, _m.group(2)):
                        return True
                return False

            _req76 = {
                "Edit(.claude/settings.json) [self-permission-widening 防止]": lambda: _denies76("Edit", ".claude/settings.json"),
                "Write(.claude/settings.json) [self-permission-widening 防止]": lambda: _denies76("Write", ".claude/settings.json"),
                "Edit(.claude/settings.local.json) [self-permission-widening 防止]": lambda: _denies76("Edit", ".claude/settings.local.json"),
                "Write(.claude/settings.local.json) [self-permission-widening 防止]": lambda: _denies76("Write", ".claude/settings.local.json"),
                "git push --force [force-push 防止]": lambda: _denies76("Bash", "git push --force origin some-branch"),
                "git push -f [force-push 防止]": lambda: _denies76("Bash", "git push -f origin some-branch"),
                "rm -rf [破壊的削除 防止]": lambda: _denies76("Bash", "rm -rf build"),
                "git add . [全 stage 事故 防止]": lambda: _denies76("Bash", "git add ."),
                "git add -A [全 stage 事故 防止]": lambda: _denies76("Bash", "git add -A"),
                "git add --all [全 stage 事故 防止]": lambda: _denies76("Bash", "git add --all"),
                "Edit(*.webp) [C6 binary 保護]": lambda: _denies76("Edit", "yuta.webp"),
                "Write(*.webp) [C6 binary 保護]": lambda: _denies76("Write", "yuta.webp"),
                "Edit(*.mp3) [C6 binary 保護]": lambda: _denies76("Edit", "bgm.mp3"),
                "Write(*.mp3) [C6 binary 保護]": lambda: _denies76("Write", "bgm.mp3"),
            }
            _missing76 = [name for name, fn in _req76.items() if not fn()]
            check(
                not _missing76,
                f"Check 76: .claude/settings.json declares all {len(_req76)} self-drive safety-boundary denies "
                "(settings self-edit / force-push / rm -rf / git add . / webp+mp3)",
                f"Check 76: .claude/settings.json safety baseline incomplete — missing deny markers: {_missing76}. "
                "AI2AI.md STEP 3「越えない安全境界」を settings.json の deny で固定せよ (完全自走の安全前提)",
            )
        except json.JSONDecodeError as _e76:
            check(False, "Check 76: .claude/settings.json parses as JSON", f"Check 76: settings.json JSON parse error: {_e76}")
    else:
        check(False, "Check 76: .claude/settings.json exists", "Check 76: .claude/settings.json が消失")

    # ── 77. .claude/commands/ slash-command frontmatter integrity (BLOCKING) ─────
    # .claude/commands/*.md の全 slash-command 定義が、Claude Code 仕様に従った frontmatter
    # (`---\ndescription: <text>\n---`) を持つことを機械強制する。description フィールドが
    # 消失すると Claude Code は command を skill listing から拾えなくなり、UI で見えない
    # silent failure に陥る。
    def _fm_value(_body, _key):
        r"""frontmatter の 1 行の値 (行の中だけを読み、引用符を外す)。空なら None (2026-11-11・監査 #127〜#130):
        `^description:\s*\S` は \s* が改行をまたぎ、空の `description:` が次の行のキーの字で満たされていた。
        `^name:\s*(\S+)` は最初の語だけを取り、`name: aio-guardian v2` を stem と一致と読んでいた"""
        _m = re.search(rf"^{_key}:[ \t]*(.*?)[ \t]*$", _body, re.MULTILINE)
        _v = _m.group(1).strip().strip("\"'").strip() if _m else ""
        return _v or None

    _cmds77_dir = ROOT / ".claude" / "commands"
    if _cmds77_dir.is_dir():
        _cmds77 = sorted(_cmds77_dir.glob("*.md"))
        _bad77 = []
        for _cmd in _cmds77:
            _csrc = _cmd.read_text(encoding="utf-8")
            _fm77 = re.match(r"^---\s*\n([\s\S]*?)\n---\s*\n", _csrc)
            if not _fm77 or not _fm_value(_fm77.group(1), "description"):
                _bad77.append(_cmd.name)
        check(
            not _bad77 and len(_cmds77) > 0,
            f"Check 77: all {len(_cmds77)} .claude/commands/*.md have a valid frontmatter with description",
            f"Check 77: slash-command(s) missing valid frontmatter/description: {_bad77} — "
            f"Claude Code は description を skill listing で必須要求する",
        )
    else:
        check(False, "Check 77: .claude/commands/ exists", "Check 77: .claude/commands/ ディレクトリが消失")

    # ── 78. .claude/agents/ sub-agent frontmatter integrity (BLOCKING) ───────────
    # .claude/agents/*.md の全 sub-agent 定義が、Claude Code 仕様に従った frontmatter
    # (`name:` + `description:`) を持ち、かつ `name:` がファイル名 stem と一致することを機械強制
    # する。sub-agent の description は Agent tool の subagent_type 選択時に表示される真値で、
    # 消失すると orchestrator は agent を呼び出せず silent unavailability になる。さらに Claude Code
    # は agent を `name:` で解決する一方、人間や docs (例: .claude/CLAUDE.md の sub-agent invocation
    # table) はファイル名で参照するため、name ≠ stem だと「docs が指す agent が解決できない」
    # dangling reference が silent に生じる。両者の一致を固定して footgun を構造的に閉じる。
    _agents78_dir = ROOT / ".claude" / "agents"
    if _agents78_dir.is_dir():
        _agents78 = sorted(_agents78_dir.glob("*.md"))
        _bad78 = []
        for _ag in _agents78:
            _asrc = _ag.read_text(encoding="utf-8")
            _fm78 = re.match(r"^---\s*\n([\s\S]*?)\n---\s*\n", _asrc)
            if not _fm78:
                _bad78.append(f"{_ag.name}: missing frontmatter")
                continue
            _fm_body78 = _fm78.group(1)
            _name78 = _fm_value(_fm_body78, "name")
            if not _name78:
                _bad78.append(f"{_ag.name}: missing name:")
            elif _name78 != _ag.stem:
                _bad78.append(f"{_ag.name}: name '{_name78}' != filename stem '{_ag.stem}'")
            if not _fm_value(_fm_body78, "description"):
                _bad78.append(f"{_ag.name}: missing description:")
        check(
            not _bad78 and len(_agents78) > 0,
            f"Check 78: all {len(_agents78)} .claude/agents/*.md have valid frontmatter (name==stem + description)",
            f"Check 78: sub-agent(s) with invalid frontmatter: {_bad78} — "
            f"Claude Code は name + description を agent 解決で必須要求し、name はファイル名 stem と一致させる",
        )
    else:
        check(False, "Check 78: .claude/agents/ exists", "Check 78: .claude/agents/ ディレクトリが消失")

    # ── 79. .mcp.json JSON parsability (BLOCKING) ────────────────────────────────
    # `.mcp.json` (MCP server project-scope config) が JSON として parse 可能であることを
    # 機械強制する。空 `mcpServers: {}` の placeholder でも parse 成功すれば OK。parse 失敗
    # は Claude Code 起動時に MCP server provisioning が全て失敗する catastrophic 障害で、
    # 早期検出が必要。
    _mcp79 = ROOT / ".mcp.json"
    if _mcp79.exists():
        try:
            _mdata79 = json.loads(_mcp79.read_text(encoding="utf-8"))
            _has_servers79 = "mcpServers" in _mdata79 and isinstance(_mdata79["mcpServers"], dict)
            # [FIX 2026-11-01] OK 文の f-string が失敗時にも評価され、mcpServers が無いと KeyError で suite ごと
            # 止まっていた —— Check 79 は自分の失敗を一度も報告できず、以降の Check も全部 masking された
            # (#885 / Check 400 と同じ class)。件数は存在するときだけ数える。
            _n79 = len(_mdata79["mcpServers"]) if _has_servers79 else 0
            check(
                _has_servers79,
                f"Check 79: .mcp.json parses as JSON and has mcpServers dict ({_n79} servers)",
                "Check 79: .mcp.json missing mcpServers dict — 空 {} でもよいので明示宣言せよ",
            )
        except json.JSONDecodeError as _e79:
            check(False, "Check 79: .mcp.json parses as JSON", f"Check 79: .mcp.json JSON parse error: {_e79}")
    else:
        warnings.append("Check 79 (ADVISORY): .mcp.json not present — optional, but recommended as a placeholder for future MCP integrations")

    # ── 80. .claude/skills/*/SKILL.md frontmatter integrity (BLOCKING) ───────────
    # .claude/skills/<name>/SKILL.md の全 skill 定義が、Claude Code 仕様に従った frontmatter
    # (`name:` + `description:`) を持ち、かつ `name:` が親ディレクトリ名と一致することを機械強制
    # する。skill description は Claude が proactive な skill 呼び出し判断に使う重要シグナルで、
    # 消失すると skill は登録されても呼び出されなくなる silent unavailability になる。Claude Code は
    # skill をディレクトリ名で配置しつつ `name:` で解決するため、name ≠ dirname だと解決が分裂する
    # (Check 78 の agent name==stem と同型の identifier-coherence 不変条件)。
    _skills80_dir = ROOT / ".claude" / "skills"
    if _skills80_dir.is_dir():
        _skills80 = sorted(_skills80_dir.glob("*/SKILL.md"))
        _bad80 = []
        for _sk in _skills80:
            _ssrc = _sk.read_text(encoding="utf-8")
            _fm80 = re.match(r"^---\s*\n([\s\S]*?)\n---\s*\n", _ssrc)
            if not _fm80:
                _bad80.append(f"{_sk.parent.name}/SKILL.md: missing frontmatter")
                continue
            _fm_body80 = _fm80.group(1)
            _name80 = _fm_value(_fm_body80, "name")
            if not _name80:
                _bad80.append(f"{_sk.parent.name}/SKILL.md: missing name:")
            elif _name80 != _sk.parent.name:
                _bad80.append(f"{_sk.parent.name}/SKILL.md: name '{_name80}' != dir '{_sk.parent.name}'")
            if not _fm_value(_fm_body80, "description"):
                _bad80.append(f"{_sk.parent.name}/SKILL.md: missing description:")
        if _skills80:
            check(
                not _bad80,
                f"Check 80: all {len(_skills80)} .claude/skills/*/SKILL.md have valid frontmatter (name==dir + description)",
                f"Check 80: skill(s) with invalid frontmatter: {_bad80} — Claude Code は name + description を skill 解決で必須要求し、name は親ディレクトリ名と一致させる",
            )
        else:
            warnings.append("Check 80 (ADVISORY): .claude/skills/ exists but no SKILL.md found")
    else:
        warnings.append("Check 80 (ADVISORY): .claude/skills/ not present — optional, 将来 skill 追加時にディレクトリ作成")

    # ── 481. JS のコメント除去は共有の字句 helper で行う (BLOCKING) ─────────────────
    # 2 段の正規表現 (`/* */` → `//`) は、`//` コメントの中の `/*` (例: `js/quiz/*-quiz-data.js`)
    # をブロックコメントの始まりと読み、次の `*/` まで実コードを消す。消えた範囲は Check から
    # 見えない (2026-11-01: main.js の 74 行が Check 124 の匿名性ガードから外れていた)。
    from _lib_io import strip_js_comments as _strip481
    _bad481 = []
    _block_re481 = re.compile(r're\.sub\(\s*r?["\']/\\\*\.\*\?\\\*/')
    _line_re481 = re.compile(r're\.sub\(\s*r?["\'](?:\^\\s\*|\(\?<!:\))?//')
    # 2026-11-02: 1 段の `//` 除去 (`re.sub(r"//[^\n]*", "", …)`) も禁じる。文字列中の `https://`
    # から行末まで消すので、URL の後ろに書いた違反が見えなくなる (16 箇所を helper へ移した)。
    # `(?<!:)//` 形も、文字列中の ` // ` と正規表現リテラルの `//` で同じことが起きる。
    # 正規表現の文字列そのものも読む (2026-11-11・監査 #131): `re.sub(` と `//` が 1 行に並ぶ形しか知らず、
    #   re.compile(...).sub・別名の module・(?m) の inline flag・finditer の形を見逃した (checks_maintainability.py の
    #   `_re_spec28.sub(r"//.*$", …)` と checks_shipped_static.py の finditer の 2 段が実際に残っていた)。tokenize で
    #   文字列リテラルの中身を取り、flag と行頭の印の後が `//` + `.*` / `[^\n]*` で始まるものをコメント除去と読む
    import io as _io481
    import tokenize as _tk481
    _str_re481 = re.compile(r"^(?:\(\?[a-zA-Z]+\))?(?:\^\\s\*|\^)?(?:\(\?<!:\))?//(?:\.\*|\[\^\\n\]\*|\[\^\\r\\n\]\*)")
    _pfx481 = re.compile(r"^[rRbBuU]{0,2}(?:\"{3}|'{3}|\"|')")
    for _p481 in sorted((ROOT / ".github" / "scripts").glob("checks_*.py")):
        try:
            for _t481 in _tk481.generate_tokens(_io481.StringIO(_p481.read_text(encoding="utf-8")).readline):
                if _t481.type == _tk481.STRING and _str_re481.match(_pfx481.sub("", _t481.string)):
                    _bad481.append(f"{_p481.name}:{_t481.start[0]} (正規表現の文字列で // を消している)")
        except (_tk481.TokenError, SyntaxError):
            pass
        _ls481 = _p481.read_text(encoding="utf-8").splitlines()
        for _i481, _l481 in enumerate(_ls481):
            if _l481.lstrip().startswith("#"):
                continue
            if _line_re481.search(_l481):
                _bad481.append(f"{_p481.name}:{_i481 + 1} (正規表現で // を消している)")
            elif _block_re481.search(_l481) and any(
                    _line_re481.search(_n481) for _n481 in _ls481[_i481 + 1:_i481 + 4]):
                _bad481.append(f"{_p481.name}:{_i481 + 1}")
    # (b) helper の fixture —— 2 段除去・素朴な 1 回走査がそれぞれ誤った実例を集めてある
    _fx481 = ("const a = 1; // see js/quiz/*-quiz-data.js\n"
              "const b = /[`]/.test(x); const u = 'https://x/*y';\n"
              "const t = `${ `n${1 /* c */}` }`; /* blk */ const z = 2;\n")
    # 期待値は「コメントだけを同じ長さの空白にしたもの」(文字列・正規表現・テンプレートは残る)
    _want481 = _fx481
    for _c481 in ("// see js/quiz/*-quiz-data.js", "/* c */", "/* blk */"):
        _want481 = _want481.replace(_c481, " " * len(_c481), 1)
    _got481 = _strip481(_fx481)
    if _got481 != _want481:
        _bad481.append(f"strip_js_comments の fixture が期待と違う: {_got481!r}")
    check(
        not _bad481,
        "Check 481: JS を走査する Check は共有の字句 helper でコメントを消している (2 段の正規表現 0 件・fixture 一致)",
        f"Check 481: JS コメントの除去が字句 helper を通っていない / helper が壊れた: {_bad481} —— "
        "2 段の正規表現は `//` コメント中の `/*` を起点に次の `*/` まで実コードを消し、"
        "その範囲を Check から隠す (2026-11-01 に main.js の 74 行が匿名性ガードから外れていた)。"
        "`from _lib_io import strip_js_comments` を使え",
    )

    # ── 507. safe_merge.py --reland の衝突の解き方が、作った衝突の塊で期待どおりに解く (BLOCKING) ──────────
    import importlib
    import sys as _sys507
    _sys507.path.insert(0, str(ROOT / ".github" / "scripts"))
    _sm507 = importlib.import_module("safe_merge")

    def _h507(o, b, t):
        return "x\n<<<<<<< HEAD\n" + o + ("||||||| base\n" + b if b is not None else "") + "=======\n" + t + ">>>>>>> pr\ny\n"
    _cases507 = [
        ("足しただけ・元の行なし", _h507("| a | 1 |\n| m | 1 |\n", "", "| a | 1 |\n| p | 1 |\n"), "| a | 1 |\n| m | 1 |\n| p | 1 |\n"),
        ("足しただけ・元の行あり", _h507("| a | 1 |\n| m | 1 |\n", "| a | 1 |\n", "| a | 1 |\n| p | 1 |\n"), "| a | 1 |\n| m | 1 |\n| p | 1 |\n"),
        ("予算表の実測行数だけ", _h507("| `x.py` | 10 | 900 |\n", "| `x.py` | 9 | 900 |\n", "| `x.py` | 11 | 900 |\n"), "| `x.py` | 10 | 900 |\n",
         "docs/architecture/file-size-budget.md"),
        ("別々の行を変えた", _h507("| B1 new |\n| B2 |\n| B3 |\n", "| B1 |\n| B2 |\n| B3 |\n", "| B1 |\n| B2 |\n| B3 new |\n"),
         "| B1 new |\n| B2 |\n| B3 new |\n"),
        ("同じ行を別々に", _h507("| B1 m |\n", "| B1 |\n", "| B1 p |\n"), None),
        ("行数が違い元の行が残る", _h507("| B1 |\n| B9 |\n", "| B1 |\n", "| B1 new |\n"), None),
        ("法的な参照条番号", _h507("Reference Section 4.1.\n", "Reference Section 4.3.\n", "Reference Section 4.2.\n"), None),
        ("法令年", _h507("Act 2011\n", "Act 2009\n", "Act 2012\n"), None),
        ("予算の上限", _h507("| `x.py` | 10 | 900 |\n", "| `x.py` | 9 | 800 |\n", "| `x.py` | 11 | 700 |\n"), None,
         "docs/architecture/file-size-budget.md"),
        ("予算表以外の数字", _h507("| `x.py` | 10 | 900 |\n", "| `x.py` | 9 | 900 |\n", "| `x.py` | 11 | 900 |\n"), None),
        ("同じ path の異なる根拠", _h507("| `evidence.txt` | A |\n", "", "| `evidence.txt` | B |\n"), None),
        ("削除と訂正", _h507("", "old legal claim\n", "corrected legal claim\n"), None),
        ("片側だけが削除", _h507("", "old legal claim\n", "old legal claim\n"), ""),
        ("片側だけが訂正", _h507("old legal claim\n", "old legal claim\n", "corrected legal claim\n"), "corrected legal claim\n"),
        ("base 不明の空側", _h507("", None, "corrected legal claim\n"), None),
        ("base 不明の表", _h507("| A |\n", None, "| B |\n"), None),
        ("日付だけを key にしない", _h507("| 2026-11 | a |\n", "", "| 2026-11 | b |\n"), "| 2026-11 | a |\n| 2026-11 | b |\n"),
        ("同じ TSV 元行への異なる訂正", _h507("2026-11-30\tA\n", "2026-11-30\told\n", "2026-11-30\tB\n"), None),
        ("元行の文字列が別セルの末尾に残る", _h507("| no | permission |\n| independent | added |\n", "| permission |\n", "| yes | permission |\n"), None),
        ("AS-OF 以外の同じ見出し", _h507("| **未読スレッドの残り** | A |\n", "| **未読スレッドの残り** | old |\n",
                                        "| **未読スレッドの残り** | B |\n"), None),
        # frontmatter の日付の行だけの塊 (2026-12-02・統合の依頼): 新しい日付の側・同じ値なら main 側・隣の空行つき・日付以外の行は解かない
        ("frontmatter の日付・新しい方", _h507("last-updated: 2026-12-01\n", "last-updated: 2026-11-30\n", "last-updated: 2026-12-02\n"),
         "last-updated: 2026-12-02\n"),
        ("frontmatter の日付・main が新しい", _h507("last-updated: 2026-12-02\n", "last-updated: 2026-11-30\n", "last-updated: 2026-12-01\n"),
         "last-updated: 2026-12-02\n"),
        ("frontmatter の日付・同じ値で空行だけ違う", _h507("last-updated: 2026-12-02\n", "last-updated: 2026-11-30\n\n",
                                                   "last-updated: 2026-12-02\n\n"), "last-updated: 2026-12-02\n"),
        ("frontmatter の日付と別の行", _h507("last-updated: 2026-12-01\naudience: a\n", "last-updated: 2026-11-30\naudience: o\n",
                                         "last-updated: 2026-12-02\naudience: b\n"), None),
    ]
    _bad507 = _sm507.revert_selftest_errors() + _sm507.command_mode_errors()
    for _name507, _text507, _want507, *_path507 in _cases507:
        _out507, _unres507 = _sm507.resolve_numbers_only(_text507, path=_path507[0] if _path507 else None)
        _got507 = _out507[2:-2] if _out507 else None
        if _got507 != _want507:
            _bad507.append(f"{_name507}: 期待 {_want507!r} / 実際 {_got507!r}")
    import doctest as _doctest507
    if _doctest507.testmod(_sm507).failed:
        _bad507.append("統合前の検証結果の完全性を調べる対照が失敗")
    check(
        not _bad507,
        f"Check 507: safe_merge.py --reland の衝突の解き方が、作った {len(_cases507)} つの塊を期待どおりに解き、操作モードの20対照も通る (古い行を足さない・決められない塊は止める)",
        f"Check 507: safe_merge.py --reland の衝突の解き方が期待と違う: {_bad507} —— 解き方を誤ると、古い行が戻る・行が二重になる形が緑のまま "
        "main に入る (2026-11-29 の #4367 の載せ直しで B1〜B3 が 2 行ずつになった)。resolve_numbers_only の表の分岐を直す",
    )

    # ── 512. .github/scripts/ の doctest が全部通る (ADVISORY) ──────────
    #   import した道具の状態が他の Check へ漏れないよう、別の process で回す (run_all_doctests.py の docstring)
    import subprocess as _sp512
    import sys as _sys512
    _tool512 = ROOT / ".github" / "scripts" / "run_all_doctests.py"
    _bad512 = []
    _sum512 = ""
    for _args512 in (["--self-test"], []):
        try:
            _r512 = _sp512.run([_sys512.executable, str(_tool512), *_args512], capture_output=True, text=True, timeout=120, cwd=str(ROOT))
        except (OSError, _sp512.TimeoutExpired) as _e512:
            _bad512.append(f"{' '.join(_args512) or '全数'}: 起動できない / 120 秒で終わらない ({type(_e512).__name__})")
            continue
        _out512 = _r512.stdout.strip().splitlines()
        _last512 = _out512[-1] if _out512 else ""
        if _r512.returncode != 0:
            _bad512.append(f"{' '.join(_args512) or '全数'}: rc={_r512.returncode} {[l for l in _out512 if l.startswith(('FAIL', 'NONE'))][:6]} {_last512}")
        elif not _args512:
            _m512 = re.fullmatch(r"doctest-all: ([1-9]\d*) modules / ([1-9]\d*) examples / 0 failed / 0 collected-none", _last512)
            if not _m512:
                _bad512.append(f"全数: 最後の行の形が違う (無いと黙る gate にしない): {_last512!r}")
            _sum512 = _last512
    check(
        not _bad512,
        f"Check 512: .github/scripts/ の doctest が全部通る ({_sum512.removeprefix('doctest-all: ')}・作り物の module の self-test も通る)",
        f"Check 512 (ADVISORY): doctest が通らない: {_bad512} —— `python3 .github/scripts/run_all_doctests.py` で名指しの module を回し、"
        "関数か例のどちらが正しいかを決めて直す (例を消して黙らせない)",
        blocking=False,
    )

    # ── 513. 1.8 の試しの草案が --guard の字の照らしを通る (ADVISORY) ──────────
    import subprocess as _sp513
    import sys as _sys513
    _drafts513 = sorted((ROOT / "docs" / "architecture").glob("acd-*-trials/ACD-*-DRAFT.txt"))
    _bad513 = []
    for _d513 in _drafts513:
        try:
            _r513 = _sp513.run([_sys513.executable, "-B", str(ROOT / ".github" / "scripts" / "measure_clause_overlap.py"), "--guard", str(_d513)],
                               capture_output=True, text=True, timeout=120, cwd=str(ROOT))
        except (OSError, _sp513.TimeoutExpired) as _e513:
            _bad513.append(f"{_d513.relative_to(ROOT)}: 起動できない / 120 秒で終わらない ({type(_e513).__name__})")
            continue
        if _r513.returncode != 0:
            _bad513.append(f"{_d513.relative_to(ROOT)}: rc={_r513.returncode} {[l.strip() for l in _r513.stdout.splitlines() if '⚠' in l][:6]}")
    check(
        not _bad513,
        f"Check 513: 試しの草案 {len(_drafts513)} 本が --guard の字の照らしを通る ({', '.join(p.parent.name for p in _drafts513) or 'なし'})",
        f"Check 513 (ADVISORY): 試しの草案が --guard の照らしに当たる: {_bad513} —— 採用した字が 468 系の目印・定義語・参照・義務語を"
        "落としていないかを読み、`measure_clause_overlap.py --guard <草案>` が 0 になるまで直す (照らしの一覧を削って黙らせない)",
        blocking=False,
    )

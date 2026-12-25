"""
checks_maintainability.py — maintainability / test-health governance checks
(extracted from check_repository_consistency.py — Phase 1 PoC of the check.py split).

Self-integrity: this module's checks are aggregated by _aggregate_check_numbers() in the
monolith via CHECK_SOURCE_FILES, so Checks 45/70/105 (docstring inventory ↔ `# ── N.`
section ↔ check-map ↔ runbook §9 bijection) span this file too. `run(ctx)` receives a
context object exposing the shared check() / ROOT / errors / warnings, so the extracted
checks stay behavior-identical (same errors/warnings list objects, no exec, no module-global
coupling — the #253 "net-negative" concern is avoided by explicit ctx injection, not exec()).

Check inventory (kept in sync with the `# \u2500\u2500 N.` sections in run() below; Check 45 enforces):
  16. e2e/portfolio.spec.js screenshot test has a baseline-skip guard
  42. docs/ artifact placement & naming hygiene: (42a) every file directly under
      docs/incident-artifacts/ matches an allowed naming pattern (decision-*.md /
      improvement-notes-*.md / *.yml / README.md); (42b) no decision-*.md or
      improvement-notes-*.md file lives outside docs/incident-artifacts/. Turns the
      placement convention documented in docs/README.md into an enforced invariant
      (artifact-placement governance increment). (BLOCKING)
  28. e2e/*.spec.js has no test() nested inside another test() (+ 'No Trusted Types' test present)
  29. Playwright baseline-generation linkage intact (snapshot workflow <-> spec env signal)
  30. v80+ maintainability anchor docs present (repository-maintainability-map / main-js-extraction-map)
  364. store.js's ingestion normalizers (validateAndNormalize /
       normalizeAppsData / normalizeProject) MUST NOT use the
       `(X || []).<throwing-array-method>` idiom. They are total functions
       over untrusted external data (import / cross-tab / snapshot / load)
       and must never throw on a non-array input. `(X || [])` fails to
       replace a non-array *truthy* value (a string / number / object), so
       the following .filter/.map/.forEach/.some/.reduce throws a TypeError
       and every ingestion path FatalPage-crashes — #568 (ai/pomodoro
       history), #572 (project tech/tags/links), #573 (task.tags) were the
       real bugs of this class. The safe form is `(Array.isArray(X) ? X :
       [])`. This lifts the per-instance fixes into a structural guard so
       the class cannot be silently reintroduced. (BLOCKING)
  385. checks_*.py bare warnings/errors append bindings: inspect each call with AST and
       Python's compiler symbol tables. A local list or parameter in a helper is not a missing
       ctx unpack in run(ctx); a sibling function's local unpack or a docstring example cannot bind
       the name used by run(ctx). Global/imported names and closures follow lexical scope.
       This prevents scope-related false results in ACD checks while retaining the missing-name
       guard introduced after Check 68 crashed on its error path. Source is never executed.
       This is a lexical-binding check, not proof of assignment on every path or list type.
       Synthetic scope controls run inside this Check on every invocation. (BLOCKING)
  398. consistency の ADVISORY warning 本文出力: `check_repository_consistency.py` の Result block
       は `warnings` を反復し各本文を `::warning::{w}` (GitHub Actions annotation) 形式で印字し
       なければならない。従来は errors 側だけが `::error::{e}` で本文を列挙し、warnings 側は
       `passed with N warning(s)` と件数のみを出して本文を捨てていた (「1 ケースだけ処理・他を
       忘れる」asymmetry)。ADVISORY Check は 56 箇所・13 module に及び、drift を検出しても本文が
       出ないためローカル実行でも CI ログでも「どの invariant が緩んでいるか」を読めず、対処の
       起点が存在しない — 読めない advisory は実質 vacuous な助言層で、BLOCKING でない Check 群
       (52 予算 / 60 ESLint baseline / 121 STATUS 鮮度 等) の早期警告価値がゼロになる。検証は
       loop 変数名に束縛して行う (`for w in warnings:` → `print(f"...::warning::{w}")`)。literal
       の有無だけを見るとループと無関係な固定文字列で vacuous に PASS しうるため。Check 385
       (advisory/error パスの latent crash 防止) と対で「助言層が実際に機能する」軸を守る。(BLOCKING)
  400. monolith の module-level parse fail-soft: `check_repository_consistency.py` の module 直下
       (indent 0) に try/except 非保護の `json.loads(...)` / `yaml.safe_load(...)` / 素の `read(...)` があってはならない
       (read は 2026-11-02 追加: style.css を退避しただけで全 Check が未実行の traceback になった)。
       対象 file が壊れた瞬間に traceback で **suite 全体** が停止し、その破損を検出するために書かれた
       Check 自身を含む全 Check が未実行のまま skip される。exit 1 ゆえ merge は止まるが、(a) 診断が
       Python の traceback で actionable でなく (b) crash 地点以降の Check が一切走らないため他の
       drift を全て masking する — Check としては死んでいる。実測 (mutation-probe の catch 帰属を
       正した直後に検出): `.well-known/mcp.json` に構文エラーを入れると module-level の
       `mcp_data = json.loads(read(...))` が JSONDecodeError を送出し、まさにこの破損を検出する
       Check 343 が一度も走らなかった。fail-soft な既定値 (空 dict 等) へ degrade させ、専任 Check に
       診断させること。Check 385 (split module の error パス NameError) の global 面。(BLOCKING)
  413. runbook §9 tracked-file baseline freshness (ADVISORY): `total-check-runbook.md` §9 is the face
       CLAUDE.md declares to be the SOURCE OF TRUTH for numbers ("if §7's numbers drift, §9 wins").
       Yet several of its measured baselines have no machine enforcement, and the runbook itself
       admits they "can drift while verify stays green (it actually drifted 243→567 over time)".
       Re-measuring on 2026-08-10 found exactly that: tracked-file total 490→502 and non-docs/files
       source 244→250. A document that CLAIMS to be the truth and silently goes stale is the worst
       case, because readers trust it instead of re-measuring. This Check surfaces the divergence.
       ADVISORY rather than BLOCKING because these values legitimately move whenever a file is added,
       and forcing every PR to touch the runbook would be pure churn (the advisory-warning +
       separate-hard-gate two-layer design of Check 60). Tolerance is an ABSOLUTE 5 files: the first
       attempt used ±3%, which would NOT have caught the very 12-file drift that motivated this Check
       — a gate whose threshold sits above its own motivating failure is worthless, so it was
       measured and tightened. The `OK:` line count in §9 is deliberately OUT of scope: it is not
       knowable from inside the same run (it is only final once the run ends), an honest limit of
       self-measurement rather than an oversight. (ADVISORY)
  456. **`if __name__ == "__main__":` より後で def/class を定義しない** (BLOCKING):
       ガード本体は `sys.exit(main())` の形で **その場で実行される**ので、後ろに置いた
       関数はスクリプト実行時にはまだ束縛されていない。import すると定義されるため、
       **import 経由のテストでは動くのに CLI では NameError** という最悪の非対称になる。
       実測 (2026-08-26): `rotate_mutation_samples.py` の `_wire_new_archive` がこの位置に
       あり、「受け皿が埋まったら次を起こす」という docstring が宣伝している機能が
       **`npm run rotate-mutations` からは一度も動いたことがなかった** (サンドボックスで
       CLI 実行し `NameError: name '_wire_new_archive' is not defined` を実測)。
       しかも失敗するのは受け皿が満杯になった瞬間 —— **最も助けが要るときにだけ**壊れる。
       **456b** (2026-11-30・議題 46): `__main__` を持つ道具は、argparse を使う (add_help=False でない) か、
       -h / --help を argv から読んで止まる。2026-11-30 に 54 本中 25 本が --help で本処理を走らせていた
       (監視ログへの追記・manifest や binary の metadata の書き換え・mutation の全件・外への取得を含む・#4743 で直した)。
       注釈と docstring は ast で外して読む (文字列の定数の "-h" / "--help" を数え、docstring の中の語では満たされない)。
       checks_* / _lib_* / mutation_samples* は外す —— consistency から import される module か mutation のデータで、
       CLI として渡される引数を持たない (`__main__` を持つものも自己検査用)。
       導入時の走査で誤検出 0 件 (13 file がガードを持ち、違反 0)。(BLOCKING)
       **456c** (2026-12-25・ADVISORY): 同じ名の関数・class を file の直下で 2 度定義しない。前の方は後の方に上書きされて呼ばれず、読む人が
       前の方を直しても効かない。358 file で 3 つ在った（checks_license_entry の message_version_claims と、その自己検査・prepare_version_freeze の
       freeze_date）—— どれも、直した版を足して旧い版を消し忘れた形。死んだ freeze_date は、どの検査でも回らない唯一の実行例を持っていた。 (ADVISORY)
       456 / 456b の走査は 2026-12-22 から追跡されたすべての *.py（.github/scripts の外の道具 —— docs/architecture/acd-1.7-trials/
       の Codex の check_boundaries.py が最初の 1 本 —— も入る。広げた日に外の .py は main に 0 本）。
"""
import ast
import re
import symtable




def list_binding_errors_385(source, filename="<checks-module>"):
    """Find bare list appends without lexical bindings; never execute source.

    Unique probe names put each append in the compiler's own symbol table.
    The temporary AST is used only for symtable, so defaults, lambdas,
    comprehensions and class/method scopes follow Python's rules.
    Assignment order, reachable branches and object types are not proved.
    """
    probes = {}
    prefix = "_acd_check385_probe_"
    while prefix in source:
        prefix += "_"

    class MarkAppends(ast.NodeTransformer):
        def visit_Call(self, node):
            self.generic_visit(node)
            func = node.func
            if (isinstance(func, ast.Attribute) and func.attr == "append"
                    and isinstance(func.value, ast.Name)
                    and func.value.id in {"warnings", "errors"}):
                marker = f"{prefix}{len(probes)}"
                probes[marker] = (func.value.id, node.lineno)
                return ast.copy_location(ast.Tuple(
                    elts=[ast.Name(id=marker, ctx=ast.Load()), node],
                    ctx=ast.Load()), node)
            return node

    try:
        tree = MarkAppends().visit(ast.parse(source, filename=filename))
        module = symtable.symtable(
            ast.unparse(ast.fix_missing_locations(tree)), filename, "exec")
    except (SyntaxError, ValueError, RecursionError) as exc:
        return [f"parse: cannot inspect lexical bindings: {exc}"]

    tables, pending = [], [module]
    while pending:
        table = pending.pop()
        tables.append(table)
        pending.extend(table.get_children())
    global_bindings = {
        symbol.get_name()
        for table in tables for symbol in table.get_symbols()
        if (table is module or symbol.is_global())
        and (symbol.is_assigned() or symbol.is_imported() or symbol.is_namespace())
    }

    def has_binding(table, name):
        try:
            symbol = table.lookup(name)
        except KeyError:
            return False
        if (symbol.is_local() or symbol.is_parameter() or symbol.is_imported()
                or symbol.is_assigned() or symbol.is_namespace() or symbol.is_free()):
            return True
        # Explicit global writes bind the module namespace; sibling locals do not.
        # Whether a global-writing function has run is a control-flow question.
        return name in global_bindings

    failures = []
    for table in tables:
        for marker in sorted(set(table.get_identifiers()) & probes.keys()):
            if not table.lookup(marker).is_referenced():
                continue
            name, line = probes[marker]
            if not has_binding(table, name):
                failures.append(
                    f"{name}: no lexical binding for bare append at line {line} "
                    f"(scope {table.get_name()})")
    return sorted(failures)


def list_binding_selftest_failures_385():
    """Exercise scope ownership with source strings, without importing them."""
    cases = [
        ("ctx", "def run(ctx):\n warnings = ctx.warnings\n errors = ctx.errors\n warnings.append('w')\n errors.append('e')\n", []),
        ("both-unbound", "def run(ctx):\n warnings.append('w')\n errors.append('e')\n", ["errors", "warnings"]),
        ("local-helper", "def helper():\n errors = []\n errors.append('e')\n return errors\ndef run(ctx):\n helper()\n", []),
        ("parameter", "def helper(errors):\n errors.append('e')\n", []),
        ("kw-only-parameter", "def helper(*, warnings):\n warnings.append('w')\n", []),
        ("sibling-unpack", "def helper(ctx):\n errors = ctx.errors\ndef run(ctx):\n errors.append('e')\n", ["errors"]),
        ("run-unpack-not-helper", "def helper():\n errors.append('e')\ndef run(ctx):\n errors = ctx.errors\n helper()\n", ["errors"]),
        ("docstring-unpack", "def run(ctx):\n '''Example:\n errors = ctx.errors\n '''\n errors.append('e')\n", ["errors"]),
        ("docstring-append", "def run(ctx):\n '''Example:\n errors.append('e')\n '''\n", []),
        ("comment", "def run(ctx):\n # errors.append('e')\n pass\n", []),
        ("inline", "def run(ctx):\n if ctx.missing: errors.append('e')\n", ["errors"]),
        ("multiline", "def run(ctx):\n (errors\n  .append('e'))\n", ["errors"]),
        ("global-list", "errors = []\ndef run(ctx):\n errors.append('e')\n", []),
        ("explicit-global", "errors = []\ndef run(ctx):\n global errors\n errors.append('e')\n", []),
        ("global-missing", "def run(ctx):\n global errors\n errors.append('e')\n", ["errors"]),
        ("global-assignment", "def run(ctx):\n global errors\n errors = []\n errors.append('e')\n", []),
        ("sibling-global-assignment", "def setup():\n global errors\n errors = []\ndef run(ctx):\n errors.append('e')\n", []),
        ("sibling-global-declaration", "def setup():\n global errors\ndef run(ctx):\n errors.append('e')\n", ["errors"]),
        ("global-import", "from fixture_sink import errors\ndef run(ctx):\n errors.append('e')\n", []),
        ("local-import", "def run(ctx):\n from fixture_sink import warnings\n warnings.append('w')\n", []),
        ("closure-local", "def outer():\n errors = []\n def inner():\n  errors.append('e')\n return inner\n", []),
        ("closure-parameter", "def outer(warnings):\n def inner():\n  warnings.append('w')\n return inner\n", []),
        ("nonlocal", "def outer():\n errors = []\n def inner():\n  nonlocal errors\n  errors.append('e')\n return inner\n", []),
        ("bad-nonlocal", "def run(ctx):\n nonlocal errors\n errors.append('e')\n", ["parse"]),
        ("class-not-method-binding", "class Sink:\n errors = []\n def helper(self):\n  errors.append('e')\n", ["errors"]),
        ("class-body-local", "class Sink:\n errors = []\n errors.append('e')\n", []),
        ("method-module-binding", "errors = []\nclass Sink:\n def helper(self):\n  errors.append('e')\n", []),
        ("lambda-unbound", "helper = lambda: errors.append('e')\n", ["errors"]),
        ("lambda-parameter", "helper = lambda errors: errors.append('e')\n", []),
        ("default-is-outer", "def helper(errors=errors.append('e')):\n pass\n", ["errors"]),
        ("comprehension-unbound", "def helper(items):\n return [errors.append(x) for x in items]\n", ["errors"]),
        ("comprehension-local", "def helper(items):\n return [errors.append('e') for errors in items]\n", []),
        ("first-iter-is-outer", "def helper():\n return [errors for errors in errors.append('e')]\n", ["errors"]),
        ("f-string-expression", "def run(ctx):\n return f'{errors.append(1)}'\n", ["errors"]),
        ("evaluated-annotation", "def helper(value: errors.append('e')):\n pass\n", ["errors"]),
        ("deferred-annotation", "from __future__ import annotations\ndef helper(value: errors.append('e')):\n pass\n", []),
        ("direct-ctx", "def run(ctx):\n ctx.errors.append('e')\n", []),
        ("attribute-chain", "def helper(other):\n other.errors.append('e')\n", []),
        ("lexical-not-flow-proof", "def run(ctx):\n if ctx.ready:\n  errors = ctx.errors\n errors.append('e')\n", []),
        ("invalid-syntax", "def run(:\n pass\n", ["parse"]),
    ]
    failures = []
    for label, source, expected in cases:
        findings = list_binding_errors_385(source, f"<385:{label}>")
        kinds = sorted(item.partition(":")[0] for item in findings)
        if kinds != sorted(expected):
            failures.append(f"Check 385 scope control {label}: {findings}, expected {expected}")
    return failures


def duplicate_defs_456c(src: str) -> list[str]:
    """file の直下で 2 度以上定義した関数・class の名。文字列の中の字は、候補が出たときだけ構文木で確かめて外す。"""
    import ast
    names = re.findall(r"^(?:async def|def|class)\s+(\w+)", src, re.M)
    if len(names) == len(set(names)):
        return []
    try:
        real = [n.name for n in ast.parse(src).body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
    except SyntaxError:
        return []  # 構文は別の層 (lint) が見る
    return sorted({n for n in real if real.count(n) > 1})


def run(ctx):
    """Execute this module's checks against the shared context.

    ctx exposes: ROOT (Path), check (callable), warnings (list), errors (list),
    read/read_bytes/extract (helpers). Extracted checks use the same objects the
    monolith uses, so appends land in the same errors/warnings lists.
    """
    ROOT = ctx.ROOT
    check = ctx.check
    warnings = ctx.warnings

    # ── 16. Playwright spec references baseline-skip guard ───────────────────────
    spec_path = ROOT / "e2e" / "portfolio.spec.js"
    if spec_path.exists():
        spec = spec_path.read_text(encoding="utf-8")
        # toHaveScreenshot を呼ぶ test ごとに、その test の中で !baselineExists( と test.skip( を見る (2026-11-30・d7): 旧版は
        #   file のどこかに "baselineExists" か "test.skip" が在れば緑で、guard の if を消しても関数の定義 (function baselineExists)
        #   で満たされていた (mutation で実測)。コメントは字句で消して読む (注釈で満たされないように・安全網の規律 (2))
        from _lib_io import strip_js_comments as _strip16
        _code16 = _strip16(spec)
        _shots16 = [m.start() for m in re.finditer(r"toHaveScreenshot\(", _code16)]
        _bad16 = []
        for _p16 in _shots16:
            _t16 = _code16.rfind("test(", 0, _p16)
            _body16 = _code16[_t16:_p16] if _t16 >= 0 else ""
            if not (re.search(r"!\s*baselineExists\(", _body16) and "test.skip(" in _body16):
                _bad16.append(_code16.count("\n", 0, _p16) + 1)
        check(
            not _bad16,
            f"Check 16: e2e/portfolio.spec.js: toHaveScreenshot() を呼ぶ test {len(_shots16)} 本がすべて baseline-skip guard を持つ",
            f"Check 16: e2e/portfolio.spec.js: toHaveScreenshot() without baseline-skip guard (行 {_bad16}) — その test の中で "
            "`if (!baselineExists(...)) test.skip(...)` を toHaveScreenshot より前に置く",
        )
    else:
        # 2026-11-01: 以前は print だけで warnings にも errors にも入らず、file を改名すると
        # この Check は**何も出さずに消えていた** (Check 460 / 469 / 363 と同じ「無いと黙る」形)。
        check(False, "", "Check 16: e2e/portfolio.spec.js が無い — baseline-skip guard の検査が黙って止まる。"
              "改名したなら本 Check の読み先も直せ")

    # ── 42. docs/ artifact placement & naming hygiene (BLOCKING) ──────────────────
    # Mechanism that enforces the placement convention documented in docs/README.md.
    # The repository convention is: decision records and improvement notes live ONLY
    # under docs/incident-artifacts/, and every file directly under that directory
    # follows one of the agreed naming patterns. Without a machine check this is just
    # tribal knowledge that erodes as files accumulate; this Check turns the written
    # rule into an enforced invariant (the repository's discover -> document ->
    # systematize philosophy). Two complementary assertions:
    #   (42a) every file directly in docs/incident-artifacts/ matches an allowed name
    #         pattern (decision-*.md, improvement-notes-*.md, *.yml preserved
    #         experiment artifacts, or README.md);
    #   (42b) no decision-*.md or improvement-notes-*.md file exists ANYWHERE outside
    #         docs/incident-artifacts/ (a misplacement guard).
    import fnmatch as _fnmatch

    _INCIDENT_DIR = ROOT / "docs" / "incident-artifacts"
    _ALLOWED_INCIDENT_PATTERNS = ("decision-*.md", "improvement-notes-*.md", "*.yml", "README.md")

    if _INCIDENT_DIR.is_dir():
        # 42a — names inside docs/incident-artifacts/ must match an allowed pattern.
        _bad_named = []
        for _f in sorted(_INCIDENT_DIR.iterdir()):
            if _f.is_file():
                if not any(_fnmatch.fnmatch(_f.name, _pat) for _pat in _ALLOWED_INCIDENT_PATTERNS):
                    _bad_named.append(_f.name)
        check(not _bad_named,
              f"Check 42a: all {sum(1 for _f in _INCIDENT_DIR.iterdir() if _f.is_file())} files in "
              "docs/incident-artifacts/ follow an allowed naming pattern "
              "(decision-*.md / improvement-notes-*.md / *.yml / README.md)",
              f"Check 42a: docs/incident-artifacts/ contains file(s) violating the naming convention "
              f"(see docs/README.md): {_bad_named}",
              blocking=True)

        # 42b — decision-*.md / improvement-notes-*.md must not live outside the incident dir.
        # Exception: docs/files/**/<orig-name>.md (1-to-1 mirror docs from Phase 6) are doc-of-doc,
        # not actual incident records — they live next to the original file's path under docs/files/
        # by design (Check 96 bijection 強制構造). Excluding docs/files/** so the placement
        # governance only judges real decision/improvement-notes content.
        _misplaced = []
        for _pat in ("decision-*.md", "improvement-notes-*.md"):
            for _f in ROOT.rglob(_pat):
                # ignore anything under node_modules / .git, the legitimate incident dir, and
                # the 1-to-1 mirror docs under docs/files/
                _parts = _f.relative_to(ROOT).parts
                if "node_modules" in _parts or ".git" in _parts:
                    continue
                if len(_parts) >= 2 and _parts[0] == "docs" and _parts[1] == "files":
                    continue
                if _f.parent != _INCIDENT_DIR:
                    _misplaced.append(str(_f.relative_to(ROOT)))
        check(not _misplaced,
              "Check 42b: all decision-*.md / improvement-notes-*.md files live under "
              "docs/incident-artifacts/ (no misplacement)",
              f"Check 42b: decision/improvement-notes file(s) found outside docs/incident-artifacts/ "
              f"(see docs/README.md): {sorted(set(_misplaced))}",
              blocking=True)
    else:
        check(False, "",
              "Check 42: docs/incident-artifacts/ directory is missing — the artifact placement "
              "convention (docs/README.md) requires it to exist",
              blocking=True)

    # ── 28. P0-02: e2e/*.spec.js — no test() nested inside another test() ─
    # spec テーマ別分割 (2026-07-07) 後は e2e/*.spec.js 全体を走査する。'No Trusted Types' テストは
    # security-proxy.spec.js に移動したため presence 判定も全 spec 横断で行う。
    _specs_28 = sorted((ROOT / "e2e").glob("*.spec.js"))
    if _specs_28:
        # Verify the 'No Trusted Types' test exists at all (across all spec files)
        _has_ttt = any(
            "No Trusted Types or CSP violations in console" in _sp28.read_text(encoding="utf-8")
            for _sp28 in _specs_28
        )
        check(
            _has_ttt,
            "e2e/*.spec.js: 'No Trusted Types or CSP violations in console' test exists",
            "Check 28: e2e/*.spec.js: 'No Trusted Types or CSP violations in console' test is missing",
        )

        # Detect test() nested inside another test() by tracking brace depth (per file).
        # Only top-level test() calls (column 0, matching ^test\() are tracked as test-openers.
        # Parameterised tests inside a for-loop are indented and do NOT match ^test\(,
        # so they are intentionally excluded from this check.
        import re as _re_spec28
        _nesting_errors_28: list[str] = []

        # 文字列リテラル / コメントを除去してから brace を数える stripper。素朴な count("{") は
        # 文字列・コメント内の brace も数えてしまい false-positive を生む（例: テストデータの
        # 破損 JSON 文字列 'NOT{VALID' の孤立 `{`）。これを構造ブレースのみ数えるよう堅牢化する。
        # 順序が重要: まず文字列を除去 (内部の // や /* を巻き込む) → 次に // と /* */ コメント除去。
        _str_re28 = _re_spec28.compile(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"|`(?:\\.|[^`\\])*`")
        # コメントは共有の字句 helper で file ごと消す (2026-11-11・Check 481 の監査 #131): 行ごとの正規表現 2 段
        #   (`/* */` → `//.*$`) は、文字列を先に消しても `//` の中の `/*` や行をまたぐブロックコメントを読み違えた
        from _lib_io import strip_js_comments as _strip28

        def _strip_js_literals_28(line: str) -> str:
            return _str_re28.sub("", line)        # 文字列リテラル除去 (escape 対応・コメントは file ごと除去済み)

        for _sp28 in _specs_28:
            _spec_lines_28 = _strip28(_sp28.read_text(encoding="utf-8")).splitlines()
            _brace_depth_28 = 0
            _test_start_depth_28 = None   # None = not currently inside a top-level test()
            for _ln28, _line28 in enumerate(_spec_lines_28, 1):
                _code28 = _strip_js_literals_28(_line28)
                # A top-level test() definition starts at column 0 (元行で判定: 列 0 固定ゆえ strip 不要)
                if _re_spec28.match(r"^test\s*\(", _line28):
                    if _test_start_depth_28 is not None:
                        _nesting_errors_28.append(
                            f"{_sp28.name}:{_ln28}: test() opened while previous test() "
                            f"(started at brace-depth {_test_start_depth_28}) is not yet closed"
                        )
                    _test_start_depth_28 = _brace_depth_28  # record depth *before* this line

                # 構造ブレースのみ数える (文字列/コメント内の brace は strip 済みゆえ無視される)
                _brace_depth_28 += _code28.count("{") - _code28.count("}")

                # When brace depth returns to the level before the test opened, the test is closed
                if _test_start_depth_28 is not None and _brace_depth_28 <= _test_start_depth_28:
                    _test_start_depth_28 = None

        check(
            len(_nesting_errors_28) == 0,
            f"e2e/*.spec.js ({len(_specs_28)}): all test() definitions are top-level (no nesting detected)",
            "Check 28: e2e/*.spec.js: nested test() detected — " + "; ".join(_nesting_errors_28[:3]),
        )
    else:
        warnings.append("P0-02: e2e/*.spec.js not found — test-nesting check skipped")

    # ── 29. P0-01: Playwright baseline-generation linkage is intact ─────────────
    # The baseline generation flow only works if BOTH sides agree on the env signal:
    #   - update-playwright-snapshots.yml passes PLAYWRIGHT_UPDATE_SNAPSHOTS
    #   - e2e/portfolio.spec.js reads it and does NOT skip the screenshot test in that mode
    # Without this, --update-snapshots runs but the skip-guard prevents capture (deadlock).
    _snap_wf = ROOT / ".github" / "workflows" / "update-playwright-snapshots.yml"
    _spec_29 = ROOT / "e2e" / "portfolio.spec.js"
    if _snap_wf.exists() and _spec_29.exists():
        _wf_txt = _snap_wf.read_text(encoding="utf-8")
        _spec_txt = _spec_29.read_text(encoding="utf-8")
        check(
            "PLAYWRIGHT_UPDATE_SNAPSHOTS" in _wf_txt,
            "update-playwright-snapshots.yml: passes PLAYWRIGHT_UPDATE_SNAPSHOTS env",
            "Check 29: update-playwright-snapshots.yml: PLAYWRIGHT_UPDATE_SNAPSHOTS env missing — baseline generation will skip the screenshot test (P0-01 deadlock)",
        )
        check(
            "PLAYWRIGHT_UPDATE_SNAPSHOTS" in _spec_txt,
            "e2e/portfolio.spec.js: reads PLAYWRIGHT_UPDATE_SNAPSHOTS (baseline-generation mode aware)",
            "Check 29: e2e/portfolio.spec.js: does not read PLAYWRIGHT_UPDATE_SNAPSHOTS — screenshot test cannot run in baseline-generation mode (P0-01 deadlock)",
        )
        # The screenshot skip-guard must not be closed by baselineExists() alone:
        # it must also allow the snapshot-update mode to bypass the skip.
        _guard_ok = bool(
            re.search(
                r"!baselineExists\([^)]*\)\s*&&\s*!isSnapshotUpdateMode\(\)",
                _spec_txt,
            )
        )
        check(
            _guard_ok,
            "e2e/portfolio.spec.js: screenshot skip-guard combines baselineExists() with isSnapshotUpdateMode()",
            "Check 29: e2e/portfolio.spec.js: screenshot skip-guard is not gated by isSnapshotUpdateMode() — baseline can never be generated (P0-01 deadlock)",
        )
    else:
        warnings.append("P0-01: update-playwright-snapshots.yml or e2e/portfolio.spec.js not found — baseline-linkage check skipped")

    # ── 30. v80+ Stage 0/1: architecture maintainability docs are present ────────
    # These docs anchor the staged main.js decomposition and the repository update map.
    # Their absence means a later AI agent has no extraction/maintainability contract to follow.
    for _arch_doc in (
        "docs/architecture/repository-maintainability-map.md",
        "docs/architecture/main-js-extraction-map.md",
    ):
        check(
            (ROOT / _arch_doc).exists(),
            f"{_arch_doc} present (v80+ maintainability anchor)",
            f"Check 30: {_arch_doc} missing — v80+ staged maintainability doc absent",
        )

    # ── 364. store.js ingestion normalizer array-op safety (BLOCKING) ─────────────
    # store.js の正規化子 (validateAndNormalize / normalizeAppsData / normalizeProject) は import /
    # cross-tab / snapshot / load から来る untrusted な外部データを正規化する総関数で、非配列を渡されても
    # throw してはならない。`(X || []).<array-method>` idiom は X が非配列の *truthy* 値 (文字列/数値/
    # オブジェクト) だと `|| []` が置換せず、後続の throwing array-method (filter/map/forEach/some/reduce...) が
    # `TypeError: ... is not a function` を投げ、全 ingestion 経路が FatalPage crash する。#568 (ai/pomodoro
    # history) / #572 (project tech/tags/links) / #573 (task.tags) が同一 class の実バグ。安全形は
    # `(Array.isArray(X) ? X : [])`。本 Check は per-instance の fix を「idiom 再混入の構造防止」へ昇華する
    # (肥大化 Check 363 と同じ「解消したら再発も防ぐ」規律の ingestion-safety 版)。
    _store364 = ROOT / "js" / "store.js"
    if _store364.exists():
        _ssrc364 = _store364.read_text(encoding="utf-8")
        # `<property-access> || []) . <throwing array-method>` を検出 (slice は文字列でも throw しないため除外)。
        # 直前を `\w` (識別子/プロパティアクセス末尾) に限定することで、`str.match(...) || []` のような
        # method-call 結果 (`)` で終わる・match は Array|null 契約ゆえ安全) を false-positive にしない。
        # 危険なのは `raw.tech || []` 等の untrusted プロパティアクセスが非配列 truthy を返す場合のみ。
        _unsafe364 = re.findall(
            r"\w\s*\|\|\s*\[\]\s*\)\s*\.\s*(filter|map|forEach|some|every|reduce|flatMap|find|findIndex)\b",
            _ssrc364,
        )
        check(
            not _unsafe364,
            "Check 364: store.js の正規化子に unsafe `(X || []).<throwing array-method>` idiom が無い "
            "(ingestion-crash class の構造防止)",
            f"Check 364: store.js に unsafe idiom `(X || []).<throwing array-method>` が {len(_unsafe364)} 件 "
            f"({sorted(set(_unsafe364))})。非配列 truthy 入力で TypeError を投げ ingestion 全経路が FatalPage "
            "crash する (#568/#572/#573 class)。`(Array.isArray(X) ? X : [])` へ書き換えよ",
        )
    else:
        check(False, "", "Check 364: js/store.js not found — ingestion normalizer safety skipped" + " —— file を改名・分冊・移動したなら、同じ PR でこの Check が読む path を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 385. checks_*.py bare warnings/errors append bindings (BLOCKING) ────────
    # Inspect the scope of the actual call, without executing the module.
    # Local helper lists are valid; another function's unpack is not a binding here.
    _scripts_dir385 = ROOT / ".github" / "scripts"
    _bad385 = list_binding_selftest_failures_385()
    if _scripts_dir385.exists():
        for _mp385 in sorted(_scripts_dir385.glob("checks_*.py")):
            _msrc385 = _mp385.read_text(encoding="utf-8")
            _bad385.extend(
                f"{_mp385.name}: {_finding385}"
                for _finding385 in list_binding_errors_385(_msrc385, str(_mp385)))
    check(
        not _bad385,
        f"Check 385: bare warnings/errors appends have lexical bindings ({len(_bad385)} findings)",
        f"Check 385: {_bad385[:6]} — bare append が参照するスコープの束縛を確認せよ。"
        "共有の一覧に記録する run(ctx) では ctx.errors/ctx.warnings を受け取る。"
        "別の関数や文字列の代入例では束縛を満たせない。"
        "この検査は実行順・全経路での代入・参照先の型を証明しない。",
    )

    # ── 398. consistency の ADVISORY warning 本文出力 (BLOCKING) ───────────────────
    # check_repository_consistency.py の Result block は errors 側を `::error::{e}` で本文列挙する
    # のに、warnings 側は件数だけを印字し本文を捨てていた (asymmetry)。ADVISORY Check (56 箇所・
    # 13 module) が drift を検出しても "passed with N warning(s)" としか出ず、ローカルでも CI ログ
    # でも「どの invariant が緩んでいるか」が読めない = 読めない advisory は実質 vacuous な助言層。
    # warning 本文を `::warning::` (GitHub Actions annotation) で列挙することを構造強制する。
    _cons398 = ROOT / ".github" / "scripts" / "check_repository_consistency.py"
    _src398 = _cons398.read_text(encoding="utf-8") if _cons398.exists() else ""
    _loop398 = re.search(r"^\s*for\s+(\w+)\s+in\s+warnings\s*:\s*$", _src398, re.M)
    _emit398 = False
    if _loop398:
        # loop 変数名に束縛して検証する (`for w in warnings:` → `print(f"...::warning::{w}")`)。
        # literal 有無だけを見ると、ループと無関係な固定文字列で vacuous に PASS しうる。
        _var398 = _loop398.group(1)
        _tail398 = _src398[_loop398.end():]
        _emit398 = bool(re.search(
            r'^\s*print\(f?"[^"]*::warning::\{' + re.escape(_var398) + r'\}', _tail398, re.M))
    # 2026-11-02: その出力が**失敗時の exit より前**に在ること。後ろに置くと、errors がある実行
    # (= CI が赤く、人がログを読むまさにその時) に warning 本文が 1 件も出ない。
    #   (位置は**コードの行**で取る。説明コメント中の "sys.exit(1)" を掴んで初版は自分を RED にした)
    _exitm398 = re.search(r"^\s*sys\.exit\(1\)\s*$", _src398, re.M)
    _before398 = bool(_loop398) and bool(_exitm398) and _loop398.start() < _exitm398.start()
    check(
        bool(_src398) and bool(_loop398) and _emit398 and _before398,
        "Check 398: consistency の ADVISORY warning 本文が ::warning:: annotation で列挙出力される",
        "Check 398: check_repository_consistency.py の Result block が warnings を反復して本文を "
        "`::warning::{w}` 形式で印字していない。件数のみの出力では ADVISORY Check が drift を検出しても "
        "どの invariant が緩んだか読めず (ローカル/CI ログ双方)、advisory 層が実質 vacuous になる。"
        "errors 側の `::error::{e}` 列挙と対称に `for w in warnings: print(f\"  ::warning::{w}\")` を保て。"
        "**その出力は失敗時の `sys.exit(1)` より前に置く** (後ろだと CI が赤い実行でだけ warning が消える)",
    )

    # ── 400. monolith の module-level parse は fail-soft (BLOCKING) ────────────────
    # check_repository_consistency.py の module 直下 (indent 0) で生 `json.loads(...)` を実行すると、
    # 対象 file が壊れた瞬間に traceback で suite 全体が停止し、その失敗を検出するために書かれた
    # Check 自身を含む全 Check が未実行のまま skip される (exit 1 で merge は止まるが診断は actionable
    # でなく、crash 地点以降の drift を全て masking する)。実測: .well-known/mcp.json に構文エラーを
    # 入れる mutation で Check 343 は一度も走らず traceback で停止していた。try/except で fail-soft へ
    # degrade させ、専任 Check に actionable な診断を出させること。Check 385 (split module の error
    # パス NameError) の global 面。
    _mono400 = ROOT / ".github" / "scripts" / "check_repository_consistency.py"
    _src400 = _mono400.read_text(encoding="utf-8") if _mono400.exists() else ""
    # indent 0 の代入行のみを検出する (try 本体は 4-space indent ゆえ除外される)。
    _bare400 = re.findall(r"^\w+\s*=\s*(?:json\.loads|yaml\.safe_load|read|read_bytes)\(", _src400, re.M)
    check(
        bool(_src400) and not _bare400,
        f"Check 400: monolith の module-level parse が fail-soft ({len(_bare400)} unguarded)",
        f"Check 400: check_repository_consistency.py の module 直下に try/except 非保護の "
        f"`json.loads(...)` / `yaml.safe_load(...)` / 素の `read(...)` が {len(_bare400)} 件ある (2026-11-02 に read を追加: "
        "style.css が 1 つ欠けただけで全 Check が未実行の traceback になっていた)。対象 file が壊れた瞬間に "
        "traceback で suite 全体が停止し、その破損を検出するはずの Check 自身を含む全 Check が未実行の "
        "まま skip される (診断は actionable でなく、以降の drift を全て masking する)。try/except で "
        "fail-soft な既定値へ degrade させ、専任 Check に診断させよ",
    )

    # ── 413. runbook §9 の追跡ファイルの行が絶対値を持たず、式が実測で成り立つこと (BLOCKING・2026-11-23 に作り直した) ──
    # 旧版 (2026-08-10〜11-22) は行の絶対値を実測と ±5 で比べる ADVISORY と、内訳の足し算 (413b)・Check 108 の引用の数
    #   (413c) の BLOCKING だった。絶対値を行から外したので、413b / 413c の面は「式と引用の形を保つ」へ移した。経緯は map の 413 の行
    import subprocess as _sp413
    _runbook413 = ROOT / "docs" / "architecture" / "total-check-runbook.md"
    if _runbook413.exists():
        _rb413 = _runbook413.read_text(encoding="utf-8")
        # 2026-11-23 に作り直した (6d と cd の観察・fc): 行は絶対値を持っていたので、5 人が並行して file を足すと merge の
        #   たびに数がずれ、PR どうしが衝突して workflow が起動しなかった (#3864 → #3875 ほか)。行は数を持たず、権威の
        #   コマンドと式 (総数 = 2 × source + 2) を述べる。413 は (1) 行に太字の絶対値が戻らないこと、(2) 行が式と Check 108 の
        #   引用の形を保つこと (旧 413b / 413c の面)、(3) 実測で式が成り立つことを BLOCKING で見て、実測の値を OK 行に出す
        _row413 = next((ln for ln in _rb413.splitlines() if ln.startswith("| 追跡ファイル総数 |")), "")
        _bad413 = []
        if not _row413:
            _bad413.append("runbook §9 に「| 追跡ファイル総数 |」の行が無い")
        _nums413 = re.findall(r"\*\*(\d{3,})\*\*", _row413)
        if _nums413:
            _bad413.append(f"行が太字の絶対値 {_nums413[:4]} を持つ (数は Check 413 の OK 行が出す。行に戻すと並行の衝突源が戻る)")
        if _row413 and "総数 = 2 × source + 2" not in _row413:
            _bad413.append("行が式「総数 = 2 × source + 2」を述べていない (旧 413b の面: 内訳の算術)")
        if _row413 and "`all N tracked files have a 1-to-1 docs/files mirror`" not in _row413:
            _bad413.append("行が Check 108 の OK メッセージを「all N tracked files …」の形で引いていない (旧 413c の面: 引用の中の数)")
        try:
            _files413 = sorted({ln for ln in _sp413.run(["git", "ls-files", "-z"], cwd=str(ROOT), capture_output=True,
                                                         text=True, check=True).stdout.split("\0") if ln})
        except Exception:  # noqa: BLE001 — git 不在環境では実測を飛ばす (行の形の照合は続ける)
            _files413 = []
        _tot413 = len(_files413)
        _src413 = sum(1 for f in _files413 if not f.startswith("docs/files/"))
        if _files413 and _tot413 != 2 * _src413 + 2:
            _bad413.append(f"実測で式が成り立たない: 総数 {_tot413} ≠ 2 × source {_src413} + 2 (mirror の欠けか余り・Check 108 も見る)")
        check(not _bad413,
              (f"Check 413: runbook §9 の追跡ファイルの行は数を持たず式を述べ、実測で式が成り立つ "
               f"(総数 {_tot413} = 2 × source {_src413} + 2)" if _files413 else
               "Check 413: runbook §9 の追跡ファイルの行は数を持たず式を述べる (git が無いので実測は飛ばした)"),
              f"Check 413: {_bad413}", blocking=True)
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 413: 対象ファイル",
              f"Check 413: 検査対象 {_runbook413.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)", blocking=False)

    # ── 456. __main__ ガードより後に def/class を置かない (BLOCKING) ──────────────────
    # ガード本体 (`sys.exit(main())`) はその場で実行されるので、後ろの def はまだ束縛されて
    # いない。**import 経由では動くのに CLI では NameError** という非対称を生む。
    # 実測 (2026-08-26): rotate_mutation_samples.py の _wire_new_archive がこの位置にあり、
    # docstring が宣伝する「受け皿が埋まったら次を起こす」機能が CLI からは一度も動いて
    # いなかった (サンドボックス実行で NameError を実測)。受け皿が満杯になった瞬間 =
    # **最も助けが要るときにだけ**壊れる形だった。
    import subprocess as _sp456
    try:
        # 追跡されたすべての *.py (2026-12-22・機械層): .github/scripts の外の道具 (Codex の check_boundaries.py) も 456 / 456b に入れる
        _ls456 = _sp456.run(["git", "ls-files", "-z", "--", "*.py"], cwd=str(ROOT),
                            capture_output=True, text=True, check=True)
        _bad456 = []
        _help456b, _nohelp456b = [], []

        def _answers_help456b(src):
            import ast as _ast456b
            try:
                _t = _ast456b.parse(src)
            except SyntaxError:
                return True   # 構文は別の層 (lint) が見る
            _docs = set()
            for _n in _ast456b.walk(_t):
                if isinstance(_n, (_ast456b.Module, _ast456b.FunctionDef, _ast456b.AsyncFunctionDef, _ast456b.ClassDef)) and _n.body \
                        and isinstance(_n.body[0], _ast456b.Expr) and isinstance(getattr(_n.body[0], "value", None), _ast456b.Constant):
                    _docs.add(id(_n.body[0].value))
            _consts = {_n.value for _n in _ast456b.walk(_t)
                       if isinstance(_n, _ast456b.Constant) and isinstance(_n.value, str) and id(_n) not in _docs}
            if _consts & {"-h", "--help"}:
                return True
            _uses_argparse = any(isinstance(_n, (_ast456b.Import, _ast456b.ImportFrom))
                                 and any((a.name if isinstance(_n, _ast456b.Import) else (_n.module or "")) == "argparse"
                                         for a in (_n.names if isinstance(_n, _ast456b.Import) else [_n]))
                                 for _n in _ast456b.walk(_t))
            _no_help = any(isinstance(_n, _ast456b.keyword) and _n.arg == "add_help"
                           and isinstance(_n.value, _ast456b.Constant) and _n.value.value is False for _n in _ast456b.walk(_t))
            return _uses_argparse and not _no_help

        _twice456c = []
        for _rel456 in (ln for ln in _ls456.stdout.split("\0") if ln.endswith(".py")):
            _p456 = ROOT / _rel456
            if not _p456.is_file():
                continue
            _src456 = _p456.read_text(encoding="utf-8", errors="replace")
            _twice456c += [f"{_rel456}: {_n}" for _n in duplicate_defs_456c(_src456)]
            _m456 = re.search(r'^if __name__ == ["\']__main__["\']:', _src456, re.M)
            if not _m456:
                continue
            _defs456 = re.findall(r"^(?:def|class)\s+(\w+)", _src456[_m456.end():], re.M)
            if _defs456:
                _bad456.append(f"{_rel456}: {', '.join(_defs456[:3])}")
            # 456b: --help で本処理を走らせない (docstring の 456b)
            _name456 = _rel456.rsplit("/", 1)[-1]
            if not _name456.startswith(("checks_", "_lib_", "mutation_samples")):
                _help456b.append(_rel456)
                if not _answers_help456b(_src456):
                    _nohelp456b.append(_rel456)
        check(
            not _bad456,
            "Check 456: __main__ ガードより後に def/class を置いていない (CLI 実行時の NameError 防止)",
            (f"Check 456: {len(_bad456)} file が `if __name__ == \"__main__\":` より後で def/class を"
             f" 定義している: {_bad456[:3]}。ガード本体はその場で実行されるため、後ろの定義は"
             " **スクリプト実行時にはまだ束縛されていない**。import すると定義されるので"
             " **import 経由のテストでは動くのに CLI では NameError** になる。ガードより前へ移せ"),
            blocking=True,
        )
        check(
            _help456b and not _nohelp456b,
            f"Check 456b: __main__ を持つ道具 {len(_help456b)} 本はすべて --help で止まる (argparse か -h / --help を読む)",
            (f"Check 456b: {len(_nohelp456b)} 本の道具が --help を読まず、渡すと本処理を走らせる: {_nohelp456b[:4]}。"
             " `if __name__ == \"__main__\":` の頭で -h / --help を argv から読み docstring を出して止めるか、argparse を使う"
             " (議題 46・#4743 の 25 本の形)" if _help456b else
             "Check 456b: __main__ を持つ道具が 1 本も見つからない —— 走査の対象が変わった (黙って緑にしない)"),
            blocking=True,
        )
        # 456c (2026-12-25・ADVISORY): 同じ名の関数を file の直下で 2 度定義しない (docstring の 456c)。自己対照を同じ枝で回す
        _ctl456c = (duplicate_defs_456c("def a():\n    pass\n\n\ndef b():\n    pass\n\n\ndef a():\n    return 1\n") == ["a"]
                    and duplicate_defs_456c('X = """\ndef a():\ndef a():\n"""\n\n\ndef a():\n    pass\n') == [])
        check(
            _ctl456c and not _twice456c,
            "Check 456c: 同じ名の関数・class を file の直下で 2 度定義した Python の file が無い (前の方は上書きされて死ぬ)",
            (f"Check 456c (ADVISORY): 同じ名を 2 度定義している: {_twice456c[:4]} —— 前の方は後の方に上書きされて呼ばれない。読む人が前の方を"
             "直しても効かず、実行例も回らない。新しい方だけを残す" if _ctl456c else "Check 456c (ADVISORY): 自己対照が通らない —— duplicate_defs_456c を直せ"),
            blocking=False,
        )
    except (OSError, _sp456.CalledProcessError) as _e456:
        check(False, "", f"Check 456: 走査に失敗 ({_e456}) — __main__ ガード位置の検査を skip" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

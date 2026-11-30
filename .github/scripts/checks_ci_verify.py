"""
checks_ci_verify.py — CI verification-chain wiring checks — verify layers / consistency guard / behavior e2e gate (345-347, 437, 486-488)
(extracted from check_repository_consistency.py — check.py split track).

run(ctx) receives shared check()/ROOT by reference (exec 不使用) so exit code / BLOCKING propagation
are byte-equivalent. annotation+def-aware free-var 分析で外部 `_`-var・global-content 依存ゼロ確認済。
nested-fn の module-level `global _accNNN` は run() 内で `nonlocal` へ機械変換 (意味等価)。

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  345. The package.json `verify` aggregate script MUST chain ALL four
       verification layers: `check`, `lint:css`, `lint`, `lint:js` (each
       referenced as an `npm run <name>`). `verify` is the primary gate
       run before every delivery (CLAUDE.md §5). Dropping one `&& npm run
       <layer>` link silently disables a whole verification layer in the
       aggregate — e.g. losing `lint:css` stops CSS linting from running
       under `npm run verify` while `verify` still exits 0, a classic
       vacuous-gate drift. Sibling of Check 46 (lint JS coverage) /
       Check 50b (flat-config lint invocation) for the verify-chain
       completeness axis. (BLOCKING)

  346. `.github/workflows/architecture-validation.yml` MUST invoke
       `python3 .github/scripts/check_repository_consistency.py` in a
       `run:` step. This is the meta-guard that protects the guard itself:
       the entire consistency suite (300+ Checks) only gates PRs because
       CI runs this one line. Deleting or commenting it out silently
       disables EVERY consistency Check at once while CI still goes green —
       the ultimate vacuous-gate. Sibling of Check 55 (CI lint-target
       coupling) / Check 345 (verify-chain completeness) for the
       CI-invokes-the-guard axis. (BLOCKING)

  437. install の step timeout が単一ソースから引かれ、mirror doc とも一致する: the behavior
       gate's install step has a `timeout-minutes`, and the failure-attribution step tells the
       reader how many minutes it waited. On 2026-08-20 the attribution message still said
       **8 分** while the actual timeout was **11**: the layer built specifically to prevent
       mis-diagnosing a red CI was itself stating a wrong number, and it is read exactly when
       someone is under pressure. The value now lives once in the job-level env
       `INSTALL_TIMEOUT_MIN`, so message and timeout cannot drift apart. This Check closes the
       remaining surface — the mirror doc's prose — by requiring it to state the same number.
       (BLOCKING)

  347. `.github/workflows/playwright-regression.yml` MUST invoke the
       behavior e2e (`playwright test ... --grep-invert "screenshot
       regression"`) in a `run:` step, AND that step MUST NOT be marked
       `continue-on-error` (it is the BLOCKING functionality gate per
       Session Record #20 §3B). Drift = removing the behavior invocation
       OR flipping its step to `continue-on-error: true` silently turns
       the functionality gate advisory — every route-renders / no-fatal
       assertion stops blocking merges while CI stays green. Check 142
       guards the paths filter but not the invocation itself. This is the
       behavior-gate twin of Check 346 (consistency-gate). Sibling of
       Check 142 (e2e toolchain coverage) / Check 346 (CI invokes the
       consistency guard) for the CI-invokes-the-guard axis. **347b**: the ADVISORY
       screenshot step has an `id` and a following step emits `::warning::` when its
       `outcome == 'failure'` — continue-on-error otherwise reports success in the API /
       badge, and on 2026-11-02 the screenshot had failed on every run since at least
       2026-09-10 without anyone seeing it. (BLOCKING)

  437b. 式で与える `timeout-minutes: ${{ … }}` は `fromJSON(…)` で数値にする: env の値は文字列で、
       素の `${{ env.X }}` だと GitHub は template error を ##[error] で記録して **timeout なしで**走らせる。
       2026-11-02 に、install の step timeout が 2026-08-21 の一本化以来 2 か月半効いていなかったのを発見した
       (run は success なので見えなかった)。(BLOCKING)

  486. CI の presence 型 advisory (`grep -q X F || echo "::warning::…"`) は、いまの tree で一致する:
       対象が移ると、この形は黙るのではなく**すべての run で同じ warning を出し続ける**形で壊れる。
       2026-11-02 に、Trusted Types 検査が 2026-05-24 の分割で main.js へ移った policy を index.html に
       探し、5 か月間毎回鳴っていたのを発見した。毎回鳴る警告は本物の警告を読まれなくする。検出は
       実際に grep を同じ引数で走らせて行い、床 4 件で検出自体の vacuous 化も止める。(BLOCKING)

  487. bot が commit するファイルを STATUS 生成器が読むなら、その bot は STATUS.md を同じ commit で
       再生成する: `git push` を持つ workflow の `git add` 対象と、`generate_status.py` の `_read("…")`
       入力が交わるなら、その workflow は generate_status.py を走らせ STATUS.md を add すること。
       2026-11-02 に STATUS.md へ「AIO 監視の実測」(ログ 29 run すべてで測れた query 0 件・バッジは緑)
       を導出して出したことで、週次 aio-monitoring.yml がこの条件に入った。bot の main 直 push は PR
       ゲートを通らず、ずれは次の無関係な PR の Check 121 で初めて赤くなる (#252 と同じ形)。(BLOCKING)

       **487b** = 生成器が「測れた」と数える status (`_MEASURED_STATUSES`) は aio_monitoring.py が実際に書く
       status に限る（初版は書かれない cited / not_cited を数え、測定が成功しても 0 と出す形だった・2026-11-03）。
  488. すべての workflow job が `timeout-minutes` を持つ: 2026-11-02 に 8 job 中 3 つ
       (aio-monitoring / architecture-validation / auto-update-aio-digests) に上限が無かった。無いと
       既定の 6 時間まで居座り、concurrency で後続の run を塞ぐ。YAML として読めない workflow と、
       job 検出 5 未満も RED。(BLOCKING)
  489b. measure_patent_reach.py が、原文の欠けたキャッシュで結論を出さない (2026-11-06)。提出の最も強い主張を
       審査者が再現する道具で、欠けた本を黙って飛ばすと不完全な 0 が完全に見える。空のキャッシュで確かめる。
  489c. measure_patent_reach.py の結びの文が結果に従う (2026-11-07)。反例が出ても「0 なら再現」の文が並んでいた。
       全数の揃った合成のキャッシュで、条件の有無、分類と列の不備、明示許諾の空集合を両モード16対照で確かめる。
  489. 版確定日に手で回す道具が今の tree で動く: 確定手順 (ACD-1.1-CHANGELIST.md §0.13) が頼る道具は
       CI のどこからも実行されず、版の命名や本文の書式が変わって壊れても確定当日まで分からない。実際に
       実行し、終了コードと「何かを測った」ことを示す出力 (件数が 0 でない等) を見る。
       添付生成器も合成入力で、版・全文pin・添付宣言の一致と保存結果を照合する。
       役の自己申告 census の通数は、架空の通で行の反復・役名の全文・月の範囲を照合する。実際の在任は判定しない。
       ドシエの公開到達性の検査が、一覧取得失敗を成功扱いしないことも合成資料で照合する。
       FAQ.md / SUBMISSION-MATERIALS.md が走査先に在ることと、.github/scripts/*.py 全件の構文も見る。(BLOCKING)

"""
import hashlib
import re
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


_REQUIRED_LAYERS345 = ("check", "lint:css", "lint", "lint:js")


def _verify_chain_is_blocking345(command):
    """Accept only shell AND-chained npm stages; never count an echoed or skipped stage."""
    if not isinstance(command, str):
        return False
    found = []
    for part in command.split("&&"):
        match = re.fullmatch(r"\s*npm\s+run\s+([\w:-]+)\s*", part)
        if match is None:
            return False
        if match.group(1) in _REQUIRED_LAYERS345:
            found.append(match.group(1))
    return found == list(_REQUIRED_LAYERS345)



def _workflow_executes_guard346(source):
    """Do not treat text in YAML metadata, echo, skipped steps, or masked commands as execution."""
    try:
        import yaml
        workflow = yaml.safe_load(source)
    except (ImportError, ValueError):
        return False
    except Exception:  # Malformed YAML is a failure, not a pass.
        return False
    if not isinstance(workflow, dict) or not isinstance(workflow.get("jobs"), dict):
        return False
    for job in workflow["jobs"].values():
        if not isinstance(job, dict) or "if" in job or job.get("continue-on-error") not in (None, False):
            continue
        for step in job.get("steps", []):
            if not isinstance(step, dict) or "if" in step or step.get("continue-on-error") not in (None, False):
                continue
            command = step.get("run")
            if isinstance(command, str) and re.fullmatch(
                r"\s*python3?\s+\.github/scripts/check_repository_consistency\.py\s*", command
            ):
                return True
    return False



def _workflow_executes_behavior347(source):
    """Require a real, unconditional, unmasked Playwright behavior command in a YAML step."""
    try:
        import shlex
        import yaml
        workflow = yaml.safe_load(source)
    except Exception:
        return False
    if not isinstance(workflow, dict) or not isinstance(workflow.get("jobs"), dict):
        return False
    for job in workflow["jobs"].values():
        if not isinstance(job, dict) or "if" in job or job.get("continue-on-error") not in (None, False):
            continue
        for step in job.get("steps", []):
            if not isinstance(step, dict) or "if" in step or step.get("continue-on-error") not in (None, False):
                continue
            cmd = step.get("run")
            if not isinstance(cmd, str) or any(char in cmd for char in "\n;|&><`$#"):
                continue
            try:
                parts = shlex.split(cmd)
            except ValueError:
                continue
            if parts[:3] != ["npx", "playwright", "test"] or parts.count("--grep-invert") != 1:
                continue
            index = parts.index("--grep-invert")
            if index + 1 < len(parts) and parts[index + 1] == "screenshot regression":
                return True
    return False


def attribution_wrap_selftest_errors() -> list[str]:
    """実 Check 470 を凍結正文の写しへ当て、折り返しが母数や帰属を変えないことを見る。"""
    from checks_license_quotation import run as check_attribution
    import tempfile
    from pathlib import Path
    from types import SimpleNamespace
    phrase = "a reference to a law includes that law as amended, replaced, or re-enacted"
    folded = phrase.replace(" includes ", "\nincludes ")
    cases = []
    for opening, closing in (("\"", "\""), ("*\"", "\"*"), ("“", "”")):
        for body in (phrase, folded):
            for section, wanted in (("15.2", True), ("15.6", False)):
                cases.append((f"Section {section} states {opening}{body}{closing}.", wanted, 1))
    cases += [(f"Section 15.2 states\n\"{folded}\".", True, 1),
              ('Section 15.6 cites "This is an external author whose words are not in the license".', True, 0),
              ('Section 15.6 states "a reference to a law\n\nincludes that law as amended, replaced, or re-enacted".', True, 0)]
    problems = []

    class Captured(Exception):
        pass

    canonical = Path(__file__).resolve().parents[2] / "LICENSES" / "ACD-1.0.txt"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        (root / "LICENSES" / canonical.name).write_bytes(canonical.read_bytes())
        for text, wanted, population in cases:
            (root / "LICENSES" / "probe.md").write_text(text + "\n", encoding="utf-8")
            observed = []

            def capture(ok, good, bad, **kwargs):
                if good.startswith("Check 470:"):
                    observed.append((bool(ok), f"{population} 件" in good))
                    raise Captured()

            try:
                check_attribution(SimpleNamespace(ROOT=root, check=capture))
            except Captured:
                pass
            if observed != [(wanted, True)]:
                problems.append(f"{text!r}: {observed}, expected {(wanted, True)}")
    return problems


def attribution_range_selftest_errors() -> list[str]:
    """実 Check 470 で範囲・列を照合し、未定義参照や列の間を勝手に埋めないことも見る。"""
    from checks_license_quotation import run as check_attribution
    import tempfile
    from pathlib import Path
    from types import SimpleNamespace
    quote = "No rule of construction that resolves ambiguity against the drafter applies to this Dedication"
    cases = (("Sections 15.2 to 15.4", True), ("Sections 15.2 through 15.4", True),
             ("§15.2–15.4", True), ("§15.2、15.3", True), ("Sections 15.2, 15.3 and 15.4", True),
             ("Sections 15.2, 15.4", False), ("Sections 15.2 and 15.4", False),
             ("Sections 15.4 to 15.2", False), ("Sections 14 to 16", True), ("§15", True),
             ("Section 99.1", False), ("Sections 15.4 to 15.6", False),
             ('Section 16.1 describes "Sections 15.2 to 15.4" and', False))
    problems = []

    class Captured(Exception):
        pass

    source = Path(__file__).resolve().parents[2] / "LICENSES" / "ACD-1.0.txt"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        (root / "LICENSES" / source.name).write_bytes(source.read_bytes())
        for reference, wanted in cases:
            (root / "LICENSES" / "probe.md").write_text(f'{reference} provide "{quote}".\n', encoding="utf-8")
            observed = []

            def capture(ok, good, bad, **kwargs):
                if good.startswith("Check 470:"):
                    observed.append((bool(ok), "1 件" in good))
                    raise Captured()

            try:
                check_attribution(SimpleNamespace(ROOT=root, check=capture))
            except Captured:
                pass
            if observed != [(wanted, True)]:
                problems.append(f"{reference}: {observed}, expected {(wanted, True)}")
    return problems


def comparison_argument_errors(root):
    """両 drift CLI が指定した比較元を保ち、余分・不正な引数で測定結果を出さない。"""
    cases = (("default", [], 0, "1.0"), ("one source", ["1.4"], 0, "1.4"),
             ("same version", ["1.4", "1.4"], 0, "1.4"),
             ("ignored third", ["1.4", "1.4", "1.0"], 2, None),
             ("unknown option", ["--unknown"], 2, None),
             ("unknown target", ["1.4", "--unknown"], 2, None),
             ("partial version", ["1.4suffix"], 2, None),
             ("empty argument", [""], 2, None), ("help", ["--help"], 0, None))
    bad = []
    for name in ("measure_quote_drift.py", "measure_citation_drift.py"):
        for label, arguments, expected, source in cases:
            result = subprocess.run([sys.executable, str(root / ".github" / "scripts" / name), *arguments],
                                    cwd=root, text=True, capture_output=True, timeout=30,
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            first = (result.stdout.splitlines() or [""])[0]
            good = result.returncode == expected
            if source:
                good &= bool(re.search(r"^外向きの .*ACD-" + re.escape(source) + r" の", first))
            elif expected:
                good &= not result.stdout and bool(result.stderr)
            if label == "same version":
                good &= ("そのうち ACD-1.4 の本文に無いもの: 0" in result.stdout if name == "measure_quote_drift.py"
                         else "番号は在るが本文が変わっている : 0 件" in result.stdout)
            if not good:
                bad.append(f"{name}: {label} (exit {result.returncode})")
    return bad


def submission_argument_errors():
    """実 main の入力解釈だけを検査する。合成 gate は正式な投稿・読了の代わりにしない。"""
    import contextlib
    import io
    from unittest.mock import patch
    import submission_gate
    import _lib_git_guard
    cases = (("valid", ["ACD-1.4"], [], 0), ("valid blocked", ["ACD-1.4"], ["fixture pending"], 1),
             ("empty", [], [], 2), ("unknown", ["--unknown"], [], 2),
             ("trailing flag", ["ACD-1.4", "--unknown"], [], 2),
             ("leading flag", ["--unknown", "ACD-1.4"], [], 2),
             ("second malformed version", ["ACD-1.4", "ACD-1.5x"], [], 2),
             ("trailing word", ["ACD-1.4", "comment"], [], 2),
             ("second valid version", ["ACD-1.4", "ACD-1.5"], [], 2),
             ("malformed only", ["ACD-1.4x"], [], 2))
    bad = []
    for label, arguments, problems, expected in cases:
        calls, guards = [], []
        output, error = io.StringIO(), io.StringIO()

        def gate(version):
            calls.append(version)
            return problems

        with (patch.object(submission_gate, "gate", gate),
              patch.object(_lib_git_guard, "require_unambiguous_origin", lambda: guards.append(True)),
              contextlib.redirect_stdout(output), contextlib.redirect_stderr(error)):
            result = submission_gate.main(arguments)
        good = result == expected
        if expected == 2:
            good &= not calls and not guards and not output.getvalue() and bool(error.getvalue())
        else:
            good &= calls == ["ACD-1.4"] and guards == [True]
        if not good:
            bad.append(f"submission arguments: {label} (exit {result})")
    return bad


def reference_context_errors(root):
    """実 CLI の読み合わせ表と移行下書きで、別文書の名が ACD 参照を奪わないことを測る。"""
    cases = (("plain", "§4.2 grants rights.", "4.2", "one", "2.2"),
             ("OSD colon", "OSD 3: §4.2 grants adaptation.", "4.2", "one", "2.2"),
             ("OSD criteria", "OSD 5 and 6: §4.2 states the grant.", "4.2", "one", "2.2"),
             ("OSD equality", "OSD 9 = §10.1 imposes no condition.", "10.1", "one", "4.1"),
             ("OSD Japanese", "OSD 9 に §10.1 を挙げる。", "10.1", "one", "4.1"),
             ("explicit ACD", "Unlicense と違い ACD は §10.2 で保持不要と述べる。", "10.2", "one", "4.2"),
             ("embedded name", '*"WHICH NOTHING IN SECTION 14 LIMITS"* が §14.2 による制限を閉じる。', "14.2", "many", ""),
             ("English contrast", "Unlike MIT, §4.2 grants adaptation.", "4.2", "one", "2.2"),
             ("Japanese contrast", "MIT と違い、§4.2 は改変を名指す。", "4.2", "one", "2.2"),
             ("Apache", "Apache-2.0 §4.2 requires preservation.", "4.2", "other", ""),
             ("MPL version", "MPL-2.0 Section 2.1 grants rights.", "2.1", "other", ""),
             ("EUPL version", "EUPL-1.2 §8 states liability.", "8", "other", ""),
             ("MIT", "MIT §4.2 is foreign.", "4.2", "other", ""),
             ("MIT possessive", "MIT's §4.2 is foreign.", "4.2", "other", ""),
             ("CERN", "CERN-OHL-2 §4.2 is foreign.", "4.2", "other", ""),
             ("OSD direct", "OSD §4.2 is foreign.", "4.2", "other", ""),
             ("OSD internal", "OSD の節（§4.2）を読む。", "4.2", "other", ""),
             ("CC0 parenthesis", "CC0 が在り（特許を §4.2 で留保）。", "4.2", "other", ""),
             ("MD file", "`notes.md` §4.2 records it.", "4.2", "other", ""),
             ("self", "§4.2 above records it.", "4.2", "other", ""))
    bad = []
    for label, sentence, ref, kind, destination in cases:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            doc, output = target / "probe.md", target / "sheets"
            original = sentence + "\n"
            doc.write_text(original, encoding="utf-8")
            args = [sys.executable, str(root / ".github" / "scripts" / "paraphrase_sheet.py"),
                    "--version", "1.4", "--out", str(output), str(doc)]
            result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=30)
            sheets = list(output.glob("*.md"))
            needle = "**§" + (ref if "." in ref else ref + ".1") + "**"
            found = len(sheets) == 1 and needle in sheets[0].read_text(encoding="utf-8")
            if result.returncode or len(sheets) != 1 or found != (kind != "other"):
                bad.append(f"sheet instrument context: {label}")
            if "." not in ref:
                continue
            args = [sys.executable, str(root / ".github" / "scripts" / "renumber_refs.py"),
                    "1.4", "1.5", "--apply", str(doc)]
            result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=30)
            expected = original.replace("§" + ref, "§" + destination) if kind == "one" else original
            counters = [f"{kind} 1"] if kind != "other" else [f"{k} 0" for k in ("one", "many", "gone", "versioned", "quoted")]
            if (result.returncode != (1 if kind == "many" else 0) or doc.read_text(encoding="utf-8") != expected
                    or not all(c in result.stdout for c in counters)):
                bad.append(f"renumber instrument context: {label}")
    return bad


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 345. package.json verify chains all 4 verification layers (BLOCKING) ─────
    _pkg345 = ROOT / "package.json"
    if _pkg345.is_file():
        try:
            _pj345 = json.loads(_pkg345.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            _pj345 = None
        if _pj345 is not None:
            _verify345 = _pj345.get("scripts", {}).get("verify", "")
            _good345 = "npm run check && npm run lint:css && npm run lint && npm run lint:js"
            _suffix345 = "npm run lint:css && npm run lint && npm run lint:js"
            _cases345 = (
                ("current", _good345, True),
                ("extra AND stage", _good345 + " && npm run test:e2e", True),
                ("linebreak around AND", _good345.replace(" && ", " &&\n "), True),
                ("OR masks failure", "npm run check || true && " + _suffix345, False),
                ("semicolon masks failure", "npm run check; true && " + _suffix345, False),
                ("pipe masks failure", "npm run check | cat && " + _suffix345, False),
                ("echo masquerades as stage", "echo 'npm run check' && " + _suffix345, False),
                ("reordered stages", "npm run lint:css && npm run check && npm run lint && npm run lint:js", False),
                ("duplicate stage", _good345 + " && npm run check", False),
                ("missing stage", "npm run check && npm run lint:css && npm run lint:js", False),
                ("substring impostor", "npm run checklist && " + _suffix345, False),
                ("commented stage", "npm run check # ignored && " + _suffix345, False),
                ("empty command", "", False),
            )
            _bad_cases345 = [label for label, command, expected in _cases345
                             if _verify_chain_is_blocking345(command) != expected]
            _ok345 = _verify_chain_is_blocking345(_verify345) and not _bad_cases345
            check(
                _ok345,
                "Check 345: verify が4層を指定順に AND 結合し、失敗を伝播する",
                (f"Check 345: verify={_verify345!r}; self-test failures={_bad_cases345!r}。"
                 "コマンド名の単純な出現ではなく、各 npm run を && で直接結ぶこと。"
                 "|| true、;、pipe、echo、コメント、逆順、重複での免除を禁止する"),
                blocking=True,
            )
        else:
            check(False, "Check 345: package.json parseable",
                  "Check 345: package.json が JSON parse 不能", blocking=True)
    else:
        check(False, "Check 345: package.json present",
              "Check 345: package.json が無い", blocking=True)

    # ── 346. CI workflow invokes the consistency guard itself (BLOCKING) ─────────
    # meta-guard: 全 consistency Check が PR を gate するのは CI がこの 1 行を走らせる
    # からのみ。この invocation が消えると全 Check が silent に無効化される。
    _wf346 = ROOT / ".github" / "workflows" / "architecture-validation.yml"
    if _wf346.is_file():
        _wsrc346 = _wf346.read_text(encoding="utf-8")
        # A substring can appear in a name, environment variable, echo, or disabled step.
        _good346 = ("jobs:\n  v:\n    steps:\n"
                    "      - name: Gate\n"
                    "        run: python3 .github/scripts/check_repository_consistency.py\n")
        _cases346 = (
            ("valid run", _good346, True),
            ("multiline run", "jobs:\n  v:\n    steps:\n      - run: |\n"
             "          python3 .github/scripts/check_repository_consistency.py\n", True),
            ("echo", _good346.replace("run: python3", "run: echo python3"), False),
            ("name spoof", _good346.replace("name: Gate", "name: python3 .github/scripts/check_repository_consistency.py")
             .replace("run: python3 .github/scripts/check_repository_consistency.py", "run: echo done"), False),
            ("comment", _good346.replace("run: python3", "run: echo done # python3"), False),
            ("conditional step", _good346.replace("run: python3", "if: false\n        run: python3"), False),
            ("conditional job", _good346.replace("    steps:", "    if: false\n    steps:"), False),
            ("continue on error", _good346.replace("run: python3", "continue-on-error: true\n        run: python3"), False),
            ("OR true", _good346.replace("consistency.py\n", "consistency.py || true\n"), False),
            ("semicolon", _good346.replace("consistency.py\n", "consistency.py; exit 0\n"), False),
            ("extra exit", "jobs:\n  v:\n    steps:\n      - run: |\n"
             "          python3 .github/scripts/check_repository_consistency.py\n"
             "          exit 0\n", False),
            ("malformed YAML", "jobs: [", False),
            ("no jobs", "name: empty", False),
        )
        _badcases346 = [label for label, text, expected in _cases346
                        if _workflow_executes_guard346(text) != expected]
        _invokes346 = _workflow_executes_guard346(_wsrc346) and not _badcases346
        check(
            _invokes346,
            "Check 346: architecture-validation.yml が check_repository_consistency.py を実行",
            "Check 346: architecture-validation.yml に consistency guard の invocation "
            "(`python3 .github/scripts/check_repository_consistency.py` の run: step) が無い — "
            "全 consistency Check が silent に無効化される ultimate vacuous-gate。invocation を復元せよ",
            blocking=True,
        )
    else:
        check(False, "Check 346: architecture-validation.yml present",
              "Check 346: architecture-validation.yml が無い", blocking=True)

    # ── 347. CI behavior e2e gate is invoked AND blocking (BLOCKING) ─────────────
    # meta-guard (behavior-gate 版): behavior e2e が実行され、かつ continue-on-error
    # でない (= BLOCKING) ことを守る。Check 346 の consistency-gate 版に対する双子。
    _pwf347 = ROOT / ".github" / "workflows" / "playwright-regression.yml"
    if _pwf347.is_file():
        _src347 = _pwf347.read_text(encoding="utf-8")
        _good347 = """jobs:
  v:
    steps:
      - name: Behavior
        run: npx playwright test --config=playwright.config.cjs --grep-invert "screenshot regression" --reporter=list,json
"""
        _cases347 = (
            ("current", _good347, True),
            ("single-quoted grep", _good347.replace('"screenshot regression"', "'screenshot regression'"), True),
            ("echo spoof", _good347.replace("run: npx", "run: echo npx"), False),
            ("OR true", _good347.replace("--reporter=list,json", "--reporter=list,json || true"), False),
            ("pipe", _good347.replace("--reporter=list,json", "--reporter=list,json | cat"), False),
            ("semicolon", _good347.replace("--reporter=list,json", "--reporter=list,json; exit 0"), False),
            ("conditional job", _good347.replace("    steps:", "    if: false\\n    steps:"), False),
            ("conditional step", _good347.replace("run: npx", "if: false\\n        run: npx"), False),
            ("advisory before run", _good347.replace("run: npx", "continue-on-error: true\\n        run: npx"), False),
            ("advisory after run", _good347.replace("--reporter=list,json", "--reporter=list,json\\n        continue-on-error: true"), False),
            ("comment spoof", _good347.replace("run: npx", "run: echo hi # npx"), False),
            ("wrong grep mode", _good347.replace("--grep-invert", "--grep"), False),
            ("no run", _good347.replace("run: npx", "note: npx"), False),
            ("malformed YAML", "jobs: [", False),
        )
        _badcases347 = [label for label, text, expected in _cases347
                        if _workflow_executes_behavior347(text) != expected]
        _ok347 = _workflow_executes_behavior347(_src347) and not _badcases347
        _problems347 = [] if _ok347 else [f"actual behavior command missing or self-test: {_badcases347}"]
        check(
            _ok347,
            "Check 347: playwright-regression.yml が behavior e2e を BLOCKING gate として実行",
            (f"Check 347: behavior gate drift: {_problems347!r} — "
             "behavior e2e invocation の除去 or continue-on-error 化で機能性 gate が "
             "silent に advisory 化 (route-renders / no-fatal assertion が merge を "
             "gate しなくなる)。BLOCKING invocation を復元せよ"),
            blocking=True,
        )
    else:
        check(False, "Check 347: playwright-regression.yml present",
              "Check 347: playwright-regression.yml が無い", blocking=True)
    # 347b: ADVISORY の screenshot は continue-on-error ゆえ失敗しても conclusion が success になり、
    # API / バッジでは見えない (2026-11-02 実測: 少なくとも 2026-09-10 から全 run で失敗していた)。
    # visual step が id を持ち、その outcome が failure のときに ::warning:: を出す step が在ること。
    _wf347b = _pwf347.read_text(encoding="utf-8") if _pwf347.is_file() else ""
    _vid347b = re.search(r"- name: Run visual regression[^\n]*\n\s+id:\s*(\w+)", _wf347b)
    _surf347b = bool(_vid347b) and bool(re.search(
        r"if:[^\n]*steps\." + re.escape(_vid347b.group(1)) + r"\.outcome\s*==\s*'failure'[^\n]*\n"
        r"\s+run:\s*\|\n\s+echo \"::warning", _wf347b))
    check(
        _surf347b,
        "Check 347b: ADVISORY の screenshot の失敗が ::warning:: として表に出る (continue-on-error で見えなくならない)",
        "Check 347b: visual regression step に id が無いか、その outcome が failure のとき ::warning:: を出す step が無い "
        "—— continue-on-error の step は失敗しても success と表示され、advisory が誰にも見えない (2026-11-02 に "
        "少なくとも 2 か月分の失敗が見えていなかった)",
        blocking=True,
    )

    # ── 437. install の step timeout が単一ソース ⟺ mirror doc と一致 (BLOCKING) ──────
    # 2026-08-20: 帰属メッセージだけ「8 分」のまま drift していた (実際は 11)。**赤の誤診を
    # 防ぐために作った層が誤った数値を出す**のは、読まれる場面 (CI が赤いとき) を考えると
    # 特に害が大きい。値は job env `INSTALL_TIMEOUT_MIN` に一本化したので message と
    # timeout は構造的に drift しない。残る面 = mirror doc の散文をここで縛る。
    _wf437 = (ROOT / ".github" / "workflows" / "playwright-regression.yml").read_text(encoding="utf-8")
    _m437 = re.search(r"INSTALL_TIMEOUT_MIN:\s*(\d+)", _wf437)
    _doc437 = (ROOT / "docs" / "files" / ".github" / "workflows"
               / "playwright-regression.yml.md").read_text(encoding="utf-8")
    if _m437:
        _v437 = _m437.group(1)
        _stated = set(re.findall(r"step (?:個別 )?timeout[（(](\d+) 分[)）]", _doc437))
        check(
            _stated and _stated == {_v437},
            f"Check 437: install の step timeout が単一ソース ({_v437} 分) で mirror doc と一致",
            (f"Check 437: mirror doc が述べる install の step timeout {sorted(_stated)} が "
             f"workflow の単一ソース INSTALL_TIMEOUT_MIN={_v437} と一致しない。"
             "この数値は **CI が赤いときに読まれる**ので、古い値は誤診に直結する "
             "(2026-08-20 に帰属メッセージが 8 分のまま drift していた実例)"),
            blocking=True,
        )
    else:
        check(False, "Check 437: INSTALL_TIMEOUT_MIN",
              "Check 437: playwright-regression.yml に INSTALL_TIMEOUT_MIN が無い — "
              "install timeout の単一ソースが失われると message と timeout が再び drift する",
              blocking=True)

    # ── 437b. 式で与える timeout-minutes は fromJSON で数値にする (BLOCKING) ──────────
    # 2026-11-02: install の step timeout は `${{ env.INSTALL_TIMEOUT_MIN }}` で、env の値は文字列なので
    # GitHub は「The template is not valid … Unexpected value '11'」と ##[error] を記録したうえで
    # **step timeout なしで**走らせていた。run は success なので誰にも見えず、2026-08-21 に値を env へ
    # 一本化した commit から 2 か月半、install の停滞を step に閉じ込める設計 (#1138) が効いていなかった。
    _bad437b = []
    for _wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        for _n, _l in enumerate(_wf.read_text(encoding="utf-8").splitlines(), 1):
            _m = re.match(r"\s*timeout-minutes:\s*\$\{\{\s*(.*?)\s*\}\}", _l)
            if _m and not _m.group(1).startswith("fromJSON("):
                _bad437b.append(f"{_wf.name}:{_n} ({_m.group(1)})")
    _inst437b = re.search(r"timeout-minutes:\s*\$\{\{\s*fromJSON\(env\.INSTALL_TIMEOUT_MIN\)\s*\}\}", _wf437)
    check(
        not _bad437b and bool(_inst437b),
        "Check 437b: 式で与える timeout-minutes が fromJSON で数値化され、install の step timeout が単一ソースを引く",
        (f"Check 437b: 式の timeout-minutes が文字列のまま ({_bad437b}) か、install step が "
         "`${{ fromJSON(env.INSTALL_TIMEOUT_MIN) }}` を引いていない。文字列だと GitHub は template error を記録して "
         "**timeout なしで**走らせ、run は success なので誰にも見えない"),
        blocking=True,
    )

    # ── 486. CI の「grep -q X F || echo ::warning」は、いまの tree で一致する (BLOCKING) ──────
    # 2026-11-02: architecture-validation.yml の Trusted Types 検査は index.html に
    # trustedTypes.createPolicy を探していたが、policy は 2026-05-24 の分割で main.js へ移っており、
    # **以後 5 か月間すべての run で同じ warning を出し続けていた**。毎回鳴る警告は「何も起きて
    # いない」と同じ意味になり、本物の警告まで読まれなくする。presence 型の advisory は、対象が
    # 動くと**黙らずに永久に鳴る**形で壊れるので、いま一致することをここで縛る。
    import subprocess as _sp486
    _pat486 = re.compile(
        r"""^\s*grep\s+-q(E?)\s+(?:"([^"]+)"|'([^']+)')\s+(\S+)\s*\|\|\s*echo\s+["']::(?:warning|error)""")
    _seen486, _bad486 = 0, []
    for _wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        for _ln in _wf.read_text(encoding="utf-8").splitlines():
            _m = _pat486.match(_ln)
            if not _m:
                continue
            _seen486 += 1
            _args = ["grep", "-q"] + (["-E"] if _m.group(1) else []) + ["--", _m.group(2) or _m.group(3), _m.group(4)]
            if _sp486.run(_args, cwd=ROOT).returncode != 0:
                _bad486.append(f"{_wf.name}: {(_m.group(2) or _m.group(3))} in {_m.group(4)}")
    check(
        _seen486 >= 4 and not _bad486,
        f"Check 486: CI の presence 型 advisory {_seen486} 件がすべていまの tree で一致する (毎回鳴る警告が無い)",
        (f"Check 486: CI の presence 型 advisory が一致しない (={_bad486}) か、検出が {_seen486} 件で床 4 を"
         "下回る。一致しない grep は**すべての run で同じ warning を出し続け**、警告を読む習慣そのものを壊す "
         "(2026-11-02: Trusted Types 検査が main.js へ移った policy を index.html に探し 5 か月鳴り続けていた)。"
         "対象ファイルを実体へ直すか、BLOCKING の Check が既に守っているならその行を消す"),
        blocking=True,
    )

    # ── 487. bot が commit するファイルを STATUS 生成器が読むなら、その bot が STATUS.md も再生成する (BLOCKING) ──
    # 2026-11-02: STATUS.md に「AIO 監視の実測」(ログから導出) を出したので、週次の aio-monitoring.yml が
    # ログだけを commit すると STATUS.md が生成器の出力とずれ、Check 121 が**次の PR**を BLOCKING で
    # 赤くする。bot の main 直 push は PR ゲートを通らないので、ずれは作った run ではなく次の無関係な PR で
    # 初めて見える (#252 の digest desync と同じ形)。生成器の入力は `_read("…")` から導出する。
    _gen487 = ROOT / ".github" / "scripts" / "generate_status.py"
    _src487 = _gen487.read_text(encoding="utf-8") if _gen487.exists() else ""
    _inputs487 = set(re.findall(r'_read\("([^"]+)"\)', _src487))
    # 家族の file を読む helper (against_text・errata_text) を通す入力も数える (2026-11-30・d7): `_read("…")` だけから導くと、
    #   against を helper へ寄せた日から register が、errata を寄せた日から errata が入力から黙って外れた (7 → 6 件)
    import importlib as _il487
    _ld487 = _il487.import_module("_lib_dossier")
    for _fn487, _names487 in (("against_text", _ld487.AGAINST_FILES), ("errata_text", _ld487.ERRATA_FILES)):
        if _fn487 + "(" in _src487:
            _inputs487 |= {f"LICENSES/{_n}" for _n in _names487}
    _bots487, _bad487 = 0, []
    for _wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        _code = "\n".join(_l for _l in _wf.read_text(encoding="utf-8").splitlines()
                          if not _l.lstrip().startswith("#"))
        if "git push" not in _code:
            continue
        _bots487 += 1
        _added = set()
        for _blk in re.findall(r"git add((?:[^\n]*\\\n)*[^\n]*)", _code):
            _added |= {_t for _t in _blk.replace("\\", " ").split() if not _t.startswith("-")}
        _shared = sorted(_added & _inputs487)
        if _shared and not ("generate_status.py" in _code and "STATUS.md" in _added):
            _bad487.append(f"{_wf.name}: {_shared}")
    check(
        len(_inputs487) >= 3 and _bots487 >= 1 and not _bad487,
        f"Check 487: commit する bot workflow {_bots487} 本は、STATUS 生成器の入力 {len(_inputs487)} 件を"
        "書くなら STATUS.md を同じ commit で再生成する",
        (f"Check 487: bot workflow が STATUS 生成器の入力を commit するのに STATUS.md を再生成していない "
         f"({_bad487})、または検出が床を下回る (入力 {len(_inputs487)} / bot {_bots487})。bot の main 直 push は "
         "PR ゲートを通らないので、STATUS.md のずれは次の無関係な PR の Check 121 で初めて赤くなる。"
         "commit step の前で `python3 .github/scripts/generate_status.py` を走らせ、`git add` に STATUS.md を足す"),
        blocking=True,
    )

    # 487b: STATUS 生成器が「測れた」と数える status は、監視スクリプトが実際に書く status に限る。
    # 2026-11-02 の初版は "cited" / "not_cited" を数えていたが、aio_monitoring.py が成功時に書くのは
    # "ok" で、前者はどこにも書かれない —— 履歴に成功が 0 件なので数字は偶然正しく、**測定が初めて
    # 成功した日から黙って嘘をつく**形だった (used ⟹ defined の、生成器 ↔ 生産者の面)。
    _mon487 = ROOT / ".github" / "scripts" / "aio_monitoring.py"
    _produced487 = set(re.findall(r'"status":\s*"([a-z_]+)"', _mon487.read_text(encoding="utf-8"))) if _mon487.exists() else set()
    _m487 = re.search(r"_MEASURED_STATUSES\s*=\s*\(([^)]*)\)", _gen487.read_text(encoding="utf-8")) if _gen487.exists() else None
    _counted487 = set(re.findall(r'"([a-z_]+)"', _m487.group(1))) if _m487 else set()
    # 同じ語彙を宣言するもう一つの面: 週次ログ自身の `status_values` 凡例。手書きで一度も保守されず、
    # 生成側が書く ok / parse_error / free_tier_exhausted を欠き、一度も現れない cited / not_cited を
    # 宣言していた (初版 487 の誤りの出どころ)。凡例 = 生成側の status ∪ {"unknown" (旧データ用)}。
    try:
        _legend487 = set(json.loads((ROOT / "docs" / "evidence" / "aio-monitoring-log.json")
                                    .read_text(encoding="utf-8")).get("status_values", {}))
    except (OSError, ValueError):
        _legend487 = set()
    check(
        bool(_produced487) and _legend487 == _produced487 | {"unknown"},
        "Check 487b: 週次ログの status 凡例が aio_monitoring.py の書く status と一致する",
        (f"Check 487b: docs/evidence/aio-monitoring-log.json の status_values {sorted(_legend487)} が、"
         f"aio_monitoring.py の書く status {sorted(_produced487)} (+ unknown) と一致しない。凡例を読む"
         "エージェントは書かれない status を探し、書かれる status の意味を知らないことになる"),
        blocking=True,
    )
    check(
        bool(_counted487) and _counted487 <= _produced487,
        f"Check 487b: STATUS 生成器が数える測定 status {sorted(_counted487)} はすべて aio_monitoring.py が書く",
        (f"Check 487b: generate_status.py の _MEASURED_STATUSES {sorted(_counted487)} に、aio_monitoring.py が"
         f"書かない値がある (書くのは {sorted(_produced487)})、または定義が見つからない。存在しない status を"
         "数えると「AIO 監視の実測」行は測定が成功しても 0 のままになる"),
        blocking=True,
    )

    # ── 488. すべての workflow job が timeout-minutes を持つ (BLOCKING) ───────────────
    # 2026-11-02: 8 job のうち 3 つ (aio-monitoring / architecture-validation / auto-update-aio-digests)
    # に上限が無かった。無いと GitHub の既定 6 時間まで居座り、concurrency の group で後続の run を
    # 塞ぐ。aio-monitoring は外部 API を待ち、同日に push の再試行 loop も持ったので、ハングの経路が
    # 実在する。値は各 job の実測の 10 倍以上 (秒単位の job に分単位の上限)。
    try:
        import yaml as _y488
    except ImportError:
        _y488 = None
    _jobs488, _bad488 = 0, []
    if _y488 is not None:
        for _wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
            try:
                _d = _y488.safe_load(_wf.read_text(encoding="utf-8")) or {}
            except Exception:
                _bad488.append(f"{_wf.name}: YAML として読めない")
                continue
            for _jn, _jv in (_d.get("jobs") or {}).items():
                _jobs488 += 1
                _tm = (_jv or {}).get("timeout-minutes")
                if not (isinstance(_tm, int) and _tm >= 1):
                    _bad488.append(f"{_wf.name}:{_jn}")
    check(
        _y488 is not None and _jobs488 >= 5 and not _bad488,
        f"Check 488: workflow の全 job ({_jobs488}) が timeout-minutes を持つ",
        (f"Check 488: timeout-minutes の無い job がある ({_bad488}) か、job の検出が床 5 を下回る "
         f"({_jobs488}・yaml={'あり' if _y488 else '無し'})。上限の無い job は既定の 6 時間居座り、"
         "concurrency で後続の run を塞ぐ。実測の 10 倍程度の上限を置く"),
        blocking=True,
    )

    # ── 489. 版確定日に手で回す道具が今の tree で動く (BLOCKING) ───────────────
    # 2026-11-04: measure_citation_drift の既定は 2 版前の「1.0 → 1.2」のままで、measure_quote_drift は
    # 本物の引用を落としていたが、どちらも CI が実行しないので誰も見ていなかった。全部で 1 秒未満なので
    # 実際に走らせる。出力の条件は 0 件で黙って終わる形 (走査先が空) も RED にするためのもの。
    # 比較モードは同じ版同士の対照で、外した語が 0 件であることまで見る。
    import measure_quote_drift as _mqd489
    _sc489 = ROOT / ".github" / "scripts"
    _draft489 = f"LICENSES/ACD-{_mqd489._current_draft_version()}-DRAFT.txt"
    _tools489 = (
        (["mutation_interrupt_selftest.py", "--self-test"], r"self-test: (?:[1-9]\d* passed / [1-9]\d* cancellation controls|skipped \(Linux /proc)"),
        (["add_law_snapshot.py", "--retrieval-self-test"], r"retrieval self-test: [1-9]\d* passed / 0 failed"),
        (["verify_dossier_quotations.py", "--self-test-summaries"], r"summary-report self-test: 5/5 passed"),
        (["record_read.py", "--self-test"], r"self-test: 10 passed"),
        (["check_deployed_freshness.py", "--dossier-self-test"], r"dossier reachability self-test: [1-9]\d* passed"),
        (["scan_draft_terms.py", "--self-test-spelling"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["list_open_items.py", "--self-test-pass-fail"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["list_open_items.py", "--self-test-advisory"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["make_redline.py", "--identity-self-test"], r"redline identity self-test: [1-9]\d* passed"),
        (["make_redline.py", "--change-items-self-test"], r"redline change items self-test: [1-9]\d* passed"),
        (["moved_clauses.py", "--effect-stamp-self-test"], r"effect-stamp self-test: [1-9]\d* passed"),
        (["generate_spdx_license_xml.py", "--identity-self-test"], r"identity self-test: [1-9]\d* passed / 0 failed"),
        (["prepare_gate_reading.py", "--self-test-publication"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["measure_legal_uncertainty.py", "--self-test-trials"], r"trial-state-controls: 12/12 passed"),
        (["measure_clause_clarity.py", "--self-test-source"], r"SPDX identity controls: 9/9 passed"),
        (["measure_legal_uncertainty.py", "--self-test-submission"], r"submission-reading-controls: 9/9 passed"),
        (["renumber_refs.py", "--read-inputs-self-test"], r"read-inputs self-test: 13 passed / 13"),
        (["_selftest_reviewed_identity.py"], r"reviewed-identity self-test: 52/52 passed; source bytes unchanged=True"),
        (["update_binary_aio_organization.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_selftest_dossier_delivery.py"], r"dossier delivery self-test: 16 / 16 passed"),
        (["add_round.py", "--sender-self-test"], r"sender self-test: [1-9]\d* passed / 0 failed"),
        (["add_round.py", "--output-self-test"], r"output self-test: [1-9]\d* passed / 0 failed"),
        (["add_round.py", "--selector-self-test"], r"round selector self-test: [1-9]\d* passed"),
        (["prepare_submission_attachment.py", "--self-test"], r"attachment-self-test: 30/30 passed"),
        (["rotate_mutation_samples.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_selftest_rule_length.py"], r"rule length self-test: 12 / 12 passed"),
        (["_selftest_mbox_envelopes.py"], r"mbox envelope self-test: 64/64 passed; protected unchanged=True"),
        # 言い換えの表の範囲・列・小項の展開 (2026-12-01・#5001 の案): 範囲を両端だけに縮める退行は表の行数が少し減るだけで黙る
        (["paraphrase_sheet.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["record_read.py", "--self-test-target"], r"target self-test: 7 passed / 7"),
        (["verify_dossier_quotations.py", "--self-test-source-dates"], r"source-dates self-test: 7 passed / 7"),
        (["verify_dossier_quotations.py", "--self-test-long-quotes"], r"long-quotes self-test: 9 passed / 9"),
        (["build_private_phrase_hashes.py", "--self-test-sources"], r"private source self-test: 8 passed"),
        (["_lib_quotation_faces.py", "--self-test-source-urls"], r"source-URI self-test: [1-9]\d* passed"),
        (["verify_dossier_attribution.py", "--self-test-attribution"], r"self-test: 41/41 attribution checks passed"),
        (["verify_dossier_quotations.py", "--self-test-fetch-scope"], r"fetch-scope self-test: 8 passed / 8"),
        (["verify_dossier_quotations.py", "--self-test-rounds"], r"self-test-rounds: [1-9]\d* passed"),
        (["list_open_items.py", "--self-test-trials"], r"trial self-test: [1-9]\d* passed"),
        (["list_open_items.py", "--self-test-legal-sources"], r"legal source self-test: 7 passed"),
        (["measure_clause_overlap.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["make_redline.py", "--self-test-duplicates"], r"self-test: 24/24 duplicate part checks passed"),
        (["moved_clauses.py", "--self-test"], r"self-test: 11 passed"),
        (["make_redline.py", "--input-hash-self-test"], r"input-hash-self-test: 20/20 passed"),
        (["clause_ref_lint.py", "--reference-self-test"], r"reference-self-test: [1-9]\d* passed, 0 failed"),
        (["clause_ref_lint.py", "--self-test-version-owner"], r"version-owner self-test: [1-9]\d* passed"),
        (["measure_list_verbosity.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_list_verbosity.py", "--self-test-density"], r"density self-test: 6 passed / 6"),
        (["_lib_sentence_occurrences.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_lib_dossier.py", "--self-test-draft-quotes"], r"self-test: 119/119 draft quote checks passed"),
        (["checks_license_corpus.py", "--self-test-public-equivalent"], r"public-equivalent self-test: [1-9]\d* passed"),
        (["_lib_license_tables.py", "--self-test"], r"self-test: 14/14 table shape checks passed"),
        (["sync_stated_counts.py", "--self-test-inputs"], r"count input self-test: 19 passed / 19"),
        (["generate_gap_census.py", "--help"], r"usage: generate_gap_census.py"),
        (["renumber_refs.py", "--self-test-fences"], r"fenced-block self-test: 14 passed / 14"),
        (["_lib_clause_similarity.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_lib_errata_closure.py", "--self-test"], r"errata closure self-test: [1-9]\d* passed"),
        (["_lib_spdx_population.py"], r"SPDX population self-test: 28 / 28 passed"),
        (["probe_draft_scanners.py"], r"self-test: [1-9]\d* passed"),
        (["update_binary_aio_rights.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["add_round.py", "--self-test-source-dates"], r"source-copy-dates self-test: 5 passed / 5"),
        (["add_round.py", "--selection-self-test"], r"selection-self-test: [1-9]\d* passed, 0 failed"),
        (["census_board_self_identification.py", "--count-self-test"], r"message count self-test: [1-9]\d* passed"),
        (["checks_license_entry.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["census_decision_statements.py", "--self-test-noreview"], r"noreview-conversation-self-test: [1-9]\d* passed"),
        (["read_thread.py", "--self-test-signature"], r"signature self-test: 6 passed / 6"),
        (["check_archive_groups.py"], r"archive-group-controls: 8/8 passed"),
        (["census_board_self_identification.py", "--self-test-inputs"], r"archive-input self-test: 12 passed / 12"),
        (["suggest_reflection.py", "--self-test"], r"^suggest_reflection self-test: 24/24 passed\s*$"),
        (["verify_dossier_quotations.py", "--self-test-fetch"], r"self-test-fetch: [1-9]\d* passed"),
        (["measure_quote_drift.py"], r"本文に在る断片: [1-9]\d*"),
        (["_selftest_signed_quotes.py"], r"signed quotes self-test: 17 / 17 passed"),
        (["_selftest_private_hash_compat.py"], r"private hash compatibility self-test: 18 / 18 passed"),
        (["add_law_snapshot.py", "--note-self-test"], r"note self-test: [1-9]\d* passed"),
        (["measure_quote_drift.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_quote_drift.py", "--input-self-test"], r"input self-test: [1-9]\d* passed"),
        (["_selftest_entry_roots.py"], r"entry roots self-test: 12 / 12 passed"),
        (["measure_citation_drift.py"], r"の条: [1-9]\d* 件"),
        (["find_quote_retractions.py", "--self-test-sources"], r"source-self-test: [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--min-self-test"], r"minimum words self-test: [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--input-self-test"], r"overlap input self-test: [1-9]\d* passed"),
        (["make_redline.py", "--map-self-test"], r"map self-test: [1-9]\d* passed"),
        (["measure_citation_drift.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["add_law_snapshot.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_citation_drift.py", "--self-test-classification"], r"classification self-test: [1-9]\d* passed"),
        (["add_round.py", "--month-self-test"], r"month self-test: [1-9]\d* passed"),
        (["measure_section4c.py"], r"defined terms: [1-9]\d*"),
        (["_selftest_counsel_packet.py"], r"counsel packet self-test: 33 / 33 passed"),
        (["census_license_review_archive.py", "--self-test-corpus"], r"self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test-subject"], r"subject self-test: [1-9]\d* passed"),
        (["_selftest_cache_freshness.py"], r"cache-name self-test: 8 / 8 passed"),
        (["add_round.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["clause_ref_lint.py", "--self-test-declaration"], r"declaration self-test: [1-9]\d* passed"),
        (["moved_clauses.py", "--command-self-test"], r"command-self-test: 26/26 passed"),
        (["_lib_draft_markers.py", "--self-test"], r"self-test: 18 / 18 operative-boundary checks passed"),
        (["generate_gap_census.py", "--self-test"], r"self-test: 12 passed"),
        (["measure_law_coverage.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test-sender"], r"sender self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_descriptor_carryover.py"], r"が引く条 [1-9]\d* 件"),
        (["add_law_snapshot.py", "--source-url-self-test"], r"snapshot source URL doctest: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_private_input_encoding.py"], r"private input encoding self-test: 22 / 22 passed"),
        (["check_submission_links_selftest.py"], r"submission link self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_descriptor_carryover.py", "--self-test"], r"self-test: 20/20 passed"),
        (["_selftest_redline_matching.py"], r"redline text matching self-test: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_revision_draft.py"], r"revision draft self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_clause_clarity.py", "--diff"], r"ACD-\S+ draft +[1-9]"),
        (["verify_dossier_quotations.py", "--self-test-sources"], r"self-test: [1-9]\d* passed"),
        (["generate_gap_census.py", "--self-test-reviewed"], r"self-test: [1-9]\d* passed"),
        (["measure_legal_uncertainty.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_clause_clarity.py", "--self-test"], r"clarity delta self-test: 10 / 10"),
        (["_selftest_ledger_revision.py"], r"ledger revision self-test: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_sheet_outputs.py"], r"sheet output self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--self-test-references"], r"clause reference controls: (\d+) / \1\b"),
        (["measure_patent_reach.py", "--self-test-sources"], r"source self-test: [1-9]\d* passed"),
        (["_selftest_topic_wrapping.py"], r"topic wrapping self-test: 36 / 36 passed"),
        (["verify_dossier_quotations.py", "--self-test-normalization"], r"self-test: [1-9]\d* passed"),
        (["_lib_descriptor_json_probe.py", "--self-test"], r"self-test: [1-9]\d*/[1-9]\d* descriptor JSON checks passed"),
        (["measure_clause_overlap.py", "--compare", _draft489, _draft489], r"依拠するドシエの箇所 .*: 0 —— 外向き 0"),
        (["measure_clause_overlap.py", "--self-test-reliance-wrap"], r"self-test-reliance-wrap: [1-9]\d* passed"),
        (["prepare_version_freeze.py", "--report", _mqd489._current_draft_version()], r"全部読む面: \d+ 行"),
        (["_lib_dossier.py", "--self-test-register"], r"dated addition self-test: 21 passed / 21"),
        (["pdf_text.py", "--self-test"], r"pdf text self-test: [1-9]\d* passed"),
        (["_lib_draft_counts.py", "--self-test"], r"changelist cost self-test: [1-9]\d* passed"),
        (["_lib_quotation_faces.py", "--self-test"], r"self-test: 30 / 30 case-source boundary checks passed"),
        (["renumber_refs.py", "--self-test-inputs"], r"input-identity self-test: 9 passed / 9"),
        (["pdf_text.py", "--stream-self-test"], r"stream-self-test: [1-9]\d* passed"),
    )
    _bad489 = comparison_argument_errors(ROOT) + submission_argument_errors() + reference_context_errors(ROOT)
    _bad489 += [f"measure_quote_drift.py: 外向きの走査先に {_face489} が無い"
               for _face489 in ("FAQ.md", "SUBMISSION-MATERIALS.md") if _face489 not in _mqd489.FACES]
    from _lib_quotation_faces import declaration_boundary_selftest_errors
    _bad489.extend(declaration_boundary_selftest_errors())
    import doctest, census_decision_statements as _cds489
    _hdr489 = doctest.testmod(_cds489)
    if _hdr489.failed or _hdr489.attempted < 8:
        _bad489.append(f"census header syntax: {_hdr489.failed} failed / {_hdr489.attempted} attempted")
    from _lib_freeze_scope import selftest_errors as _scope_selftest489
    _bad489 += _scope_selftest489()
    from _lib_draft_counts import apply_sites_selftest_errors
    _bad489.extend(apply_sites_selftest_errors())
    from _lib_draft_counts import length_claim_scope_selftest
    _bad489 += length_claim_scope_selftest()[0]
    from checks_license_corpus import quotation_count_errors
    _bad489.extend(f"corpus quotation scope: {item}" for item in quotation_count_errors())
    from checks_license_provenance import correction_unit_selftest_errors
    _bad489.extend(f"provenance correction paragraphs: {e}" for e in correction_unit_selftest_errors())
    from checks_license_entry import message_version_selftest_errors
    _bad489.extend(message_version_selftest_errors())
    _bad489.extend(f"quotation attribution wrapping: {e}" for e in attribution_wrap_selftest_errors())
    _bad489.extend(f"quotation reference ranges: {e}" for e in attribution_range_selftest_errors())
    import doctest as _doctest489
    import probe_scope as _scope489
    if _doctest489.testmod(_scope489).failed:
        _bad489.append("probe_scope: 実在 module と無効な絞込みの対照が失敗")
    from moved_clauses import clause_boundary_errors
    _bad489.extend("clause boundaries: " + _e for _e in clause_boundary_errors())
    from add_law_snapshot import snapshot_write_selftest_errors
    _bad489 += snapshot_write_selftest_errors()
    from checks_license_self_reporting import URL_REFERENCE
    _urls489 = [("https://www.copyright.gov/title17/92chap2.html#205", ""),
                ("[#999](https://example.org/law#E999)", "[#999]()"),
                ("<https://example.org/#205> #999 PR#999 E999", "<> #999 PR#999 E999")]
    _bad489.extend(f"dossier URL/reference namespaces: {a!r}" for a, b in _urls489 if URL_REFERENCE.sub("", a) != b)
    from measure_law_coverage import law_withdrawal_selftest_errors
    _bad489 += law_withdrawal_selftest_errors()
    from add_round import round_write_selftest_errors
    _bad489 += round_write_selftest_errors()
    from rehearse_version_freeze import freeze_orphan_selftest_errors
    _bad489 += freeze_orphan_selftest_errors()
    for _args, _want in _tools489:
        try:
            _r = subprocess.run([sys.executable, str(_sc489 / _args[0]), *_args[1:]], cwd=ROOT, text=True,
                                capture_output=True, timeout=60,
                                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            if _r.returncode != 0 or not re.search(_want, _r.stdout):
                _bad489.append(f"{_args[0]}: rc={_r.returncode} {(_r.stderr or _r.stdout)[-160:]!r}")
        except subprocess.TimeoutExpired:
            _bad489.append(f"{_args[0]}: 60 秒で終わらない")
    from _lib_freeze_companions import selftest_errors as _companion_selftest489
    _bad489 += _companion_selftest489()
    for _py in sorted(_sc489.glob("*.py")):
        try:
            compile(_py.read_text(encoding="utf-8"), str(_py), "exec")
        except SyntaxError as _e:
            _bad489.append(f"{_py.name}: 構文エラー {_e.lineno} 行")
    # Subject の書式で返信を失い、返信ゼロ率が膨らまないこと。取得せず合成した2通だけを読む。
    _headers489 = ["Subject: Re: Synthetic approval", "subject: Re: Synthetic approval",
                   "SUBJECT: Re: Synthetic approval", "sUbJeCt: Re: Synthetic approval",
                   "Subject:Re: Synthetic approval", "Subject:\tRe: Synthetic approval",
                   "Subject:\n\tRe: Synthetic approval", "suBJeCt: Re:\n\tSynthetic approval",
                   "Subject :Re: Synthetic approval", "Subject\t:\tRe: Synthetic approval",
                   "X-Subject: Re: Synthetic approval"]
    with tempfile.TemporaryDirectory(prefix="archive-subject-") as _ad489:
        for _i489, _header489 in enumerate(_headers489):
            _mail489 = ("From author@example.test Mon Jan  5 00:00:00 2026\n"
                        "From: author@example.test\nDate: Mon, 05 Jan 2026 00:00:00 +0000\n"
                        "Subject: Synthetic approval\n\nOpening.\n\n"
                        "From reviewer@example.test Tue Jan  6 00:00:00 2026\n"
                        "From: reviewer@example.test\nDate: Tue, 06 Jan 2026 00:00:00 +0000\n"
                        + _header489 + "\n\nBody only:\nSubject: Re: Synthetic approval\n")
            for _list489 in ("license-review", "license-discuss"):
                (Path(_ad489) / f"{_list489}-2026-January.txt").write_text(_mail489, encoding="utf-8")
            _want489 = [1, 1, 1, 1, 100.0] if _header489.startswith("X-") else [1, 2, 1, 0, 0.0]
            try:
                _r = subprocess.run([sys.executable, str(_sc489 / "archive_census.py")], cwd=ROOT,
                                    text=True, capture_output=True, timeout=10,
                                    env={**os.environ, "DOSSIER_ARCHIVE_CACHE": _ad489, "PYTHONDONTWRITEBYTECODE": "1"})
                _data489 = json.loads(_r.stdout.splitlines()[-1])
                if _r.returncode or not isinstance(_data489, dict) or any(
                        _data489.get(k) != _want489 for k in ("license-review", "license-discuss")):
                    _bad489.append(f"archive_census Subject 対照 {_i489 + 1}: 件数または返信ゼロ率が違う")
            except (OSError, ValueError, IndexError, subprocess.TimeoutExpired) as _exc489:
                _bad489.append(f"archive_census Subject 対照 {_i489 + 1}: {type(_exc489).__name__}")
    # 489b — 全数が揃わなければ結論を出さないこと。census の識別子だけを持つ空のキャッシュを作り、両モードで止まるかを見る。
    #   SPDX の原文は CI に無いので、欠けた形だけを確かめる (正常な形は審査者の手元で走る)。
    _ids489 = [_l.split("|")[1].strip().strip("`")
               for _l in (ROOT / "LICENSES" / "ACD-1.0.gap-census.md").read_text(encoding="utf-8").splitlines()
               if _l.startswith("| `")]
    _open489 = []
    with tempfile.TemporaryDirectory() as _d489:
        (Path(_d489) / "_meta.json").write_text(json.dumps({
            "approved_nondeprecated": len(_ids489), "fetched": len(_ids489), "failed": [],
            "sha256": {_i: "0" * 64 for _i in _ids489}}), encoding="utf-8")
        for _mode489 in ([], ["--express"]):
            _r = subprocess.run([sys.executable, str(_sc489 / "measure_patent_reach.py"), *_mode489], cwd=ROOT, text=True,
                                capture_output=True, timeout=60,
                                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "GAP_CENSUS_CACHE": _d489})
            if _r.returncode != 2 or "comparison is incomplete" not in _r.stderr or "found" in _r.stdout:
                _open489.append(f"{_mode489 or '既定'}: rc={_r.returncode} {(_r.stderr or _r.stdout)[-120:]!r}")
    check(
        len(_ids489) > 100 and not _open489,
        f"Check 489b: measure_patent_reach.py は原文の欠けたキャッシュで結論を出さない ({len(_ids489)} 本・両モード)",
        (f"Check 489b: 原文が欠けても結論を出す形に戻っている: {_open489}。審査者が再現する提出の最も強い主張なので、"
         "欠けた本を黙って飛ばすと不完全な 0 が完全に見える"),
        blocking=True,
    )
    # 489c — 結びの文は結果に従うこと。census は原文の digest を持つので、合成の census と原文を 1 本ずつ置く。
    _say489 = []
    for _body489, _grant489, _scope489, _shape489, _codes489 in (
            (b"Redistribution is unrestricted.", "明示", "S3", "full", (1, 1)),
            (b"You must retain this notice.", "明示", "S3", "full", (0, 0)),
            (b"Redistribution is unrestricted.", "明示", "", "full", (2, 2)),
            (b"Redistribution is unrestricted.", "未分類", "—", "full", (2, 2)),
            (b"Redistribution is unrestricted.", "0", "S3", "full", (2, 2)),
            (b"You must retain this notice.", "明示", "S3", "short", (2, 2)),
            (b"You must retain this notice.", "明示", "S3", "long", (2, 2)),
            (b"Redistribution is unrestricted.", "0", "—", "full", (0, 2))):
        _h489 = hashlib.sha256(_body489).hexdigest()
        with tempfile.TemporaryDirectory() as _d489:
            (Path(_d489) / "Example.txt").write_bytes(_body489)
            _row489 = f"| `Example` | `{_h489[:12]}` | 1 | {_grant489} | {_scope489} | | | | | | |\n"
            if _shape489 == "short":
                _row489 = _row489.rsplit("|", 4)[0] + "|\n"
            elif _shape489 == "long":
                _row489 = _row489.rstrip() + " extra |\n"
            (Path(_d489) / "census.md").write_text(_row489, encoding="utf-8")
            (Path(_d489) / "_meta.json").write_text(json.dumps({
                "approved_nondeprecated": 1, "fetched": 1, "failed": [], "sha256": {"Example": _h489}}), encoding="utf-8")
            for _mode489 in ([], ["--express"]):
                _rc489 = _codes489[bool(_mode489)]
                _word489 = ("This reproduces" if _rc489 == 0 else "REVIEW REQUIRED" if _rc489 == 1 else
                            "no licences with an express patent grant" if _codes489 == (0, 2) else "comparison is incomplete")
                _r = subprocess.run([sys.executable, str(_sc489 / "measure_patent_reach.py"), *_mode489], cwd=ROOT, text=True,
                                    capture_output=True, timeout=60,
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "GAP_CENSUS_CACHE": _d489,
                                         "GAP_CENSUS_FILE": str(Path(_d489) / "census.md")})
                _other489 = "This reproduces" if _rc489 else "REVIEW REQUIRED"
                _reported489 = _r.stderr if _rc489 == 2 else _r.stdout
                if _r.returncode != _rc489 or _word489 not in _reported489 or _other489 in _r.stdout:
                    _say489.append(f"{_mode489 or '既定'} rc={_r.returncode} 期待 {_rc489}: {(_r.stderr or _r.stdout)[-120:]!r}")
    check(
        not _say489,
        "Check 489c: measure_patent_reach.py の結びの文と終了コードが結果に従う (反例 / 再現 / 分類・列の不備 / 空集合・両モード16対照)",
        (f"Check 489c: 結果と結びの文が食い違う: {_say489}。反例が出たときに主張を支える文が並ぶと、"
         "審査者が自分で再現したつもりで反例を読み落とす"),
        blocking=True,
    )
    check(
        not _bad489,
        f"Check 489: 版確定日の道具 {len(_tools489)} 本が今の tree で動き、scripts の構文も通る",
        (f"Check 489: 版確定日に手で回す道具が動かない ({_bad489})。確定手順 §0.13 が頼る道具なので、"
         "当日に壊れていると確定を止める"),
        blocking=True,
    )

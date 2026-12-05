#!/usr/bin/env python3
"""mutation_probe.py — Safety-net verification via curated source mutations (on-demand meta-QA).

このリポジトリの価値は「機械強制された一貫性 Check + behavior e2e」という安全網そのものである。
本ツールは、その安全網が本当に回帰を捕捉するかを再現可能に検証する completeness-critic である。
過去に実際に修正した bug class を表す curated mutation を 1 つずつソースへ適用し、対応する gate
(check_repository_consistency.py) が確かに RED になる (= 捕捉する) ことを確認して即座に復元する。

- SURVIVED (意図した Check が発火しなかった) な mutation はカバレッジの穴を意味する。
- catch の帰属 (attribution): mutation 適用でその mutation 自身の find-anchor が消えるため
  Check 362 (anchor 解決) は **必ず** RED になる。gate の exit code だけで caught を判定すると
  全 mutation が Check 362 の副作用で自動的に caught になり、probe が何も検証しない vacuous な
  meta-QA と化す。ゆえに caught は「Check 362 以外の error が 1 件以上ある」ことで判定する
  (Check 399 がこの判定の維持を BLOCKING 強制)。
- 非 vacuous 保証: 各 mutation は適用前に find-anchor の存在を assert する。anchor が消えていれば
  「probe 自身が drift した」と ERROR で報告する (mutation が no-op で偽 "caught" になるのを防ぐ)。
- 安全性: 各 mutation は try/finally で必ず元へ復元し、全実行後に gate が GREEN へ戻ることも確認する。
  CI gate ではなく on-demand ツール (`npm run mutation-probe`)。

`--touched [<base>]` は、いまの branch が base (既定 origin/main) から変えた file を打つ mutation と、変えた checks_*.py の Check を
名指す mutation だけを回す (2026-12-01・Check の分岐を書き換える PR を出す前の当て直し用。議題 45 の #4678 が checks_aio_config.py を
書き換えて Check 385 の mutation を鈍らせ、翌朝の全 shard まで見えなかった)。

`--license` は LICENSES/ を打つ mutation と checks_license* の Check を名指す mutation だけを回す (版を確定した日の当て直し用・
`--shard i/n` と併用できる)。全件の代わりにはならない —— 出力の最後の行は「of N total」で範囲を名乗る。

二つの安全網それぞれを検証する 2 モード:
- (既定) consistency Check 安全網を検証 — 各 mutation で check_repository_consistency.py が RED 化するか。
- (`--e2e` / `npm run mutation-probe-e2e`) behavior e2e (Playwright) 安全網を検証 — 各 mutation で対応する
  特定の e2e テストが RED 化するか。各 e2e mutation は (1) clean で pass・(2) mutated で fail の二段で
  非 vacuous を実証する。Playwright を起動するため slow ゆえ on-demand 専用。

Exit codes: 0 = 全 mutation を捕捉 (安全網健全) / 1 = SURVIVED あり・probe drift・(e2e) baseline RED・復元失敗のいずれか。
"""

from __future__ import annotations

import sys
import time

if sys.version_info < (3, 10):
    # check_repository_consistency.py 等と同様 3.10+ 専用 (PEP 604 等)。明示エラーで早期停止。
    print("ERROR: mutation_probe.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

import os
import re
from pathlib import Path
from _lib_mutation_interrupt import check_interrupted, run_command, run_probe

ROOT = Path(__file__).resolve().parents[2]
CHECK = ROOT / ".github" / "scripts" / "check_repository_consistency.py"

# 肥大化解消 (2026-07-04): curated mutation データ (~1,450 行) は mutation_samples.py へ分離。
# 本ファイルは runner (completeness-critic) 専任。増分の追記はデータ側 (mutation_samples.py) に行う。
from mutation_samples_common import apply_mutation  # noqa: E402
from mutation_samples import MUTATIONS, E2E_MUTATIONS  # noqa: E402 (ROOT/CHECK 定義後に import)



# [FIX] catch の帰属 (attribution)。mutation を適用すると、その mutation 自身の find-anchor が
# 対象 file から消えるため Check 362 (mutation find-anchor 解決) が **必ず** RED になる。gate の
# exit code だけで「捕捉」を判定すると全 mutation が Check 362 の副作用で自動的に caught となり、
# 本 probe が検証したいはずの「意図した Check が本当に捕捉するか」を一切検証しない vacuous な
# meta-QA と化す (Check 362 導入以降そうなっていた)。実証: どの Check も見ない inert な prose を
# 対象にした対照 mutation で gate は RED になり、その error は Check 362 の 1 件のみだった。
# ゆえに「捕捉」は **Check 362 以外の error が 1 件以上ある** ことで判定する。
ANCHOR_ORPHAN_MARKER = "Check 362:"


def run_gate(only: str | None = None, target: str | None = None) -> tuple[int, str]:
    """Run the consistency checker; return (exit code, combined output). 0 = green.

    `only` を渡すと、その module の Check だけを走らせる (probe_scope.py の import hook)。
    親の CHECK_ONLY_MODULE は継承しない。未指定の baseline・復元確認・fallback は全体を検査する。
    """
    env = dict(os.environ)
    # 全体の基準線・取り直し・復元確認には、呼び出し元で残った絞込みを引き継がない。
    env.pop("CHECK_ONLY_MODULE", None)
    env.pop("CHECK489_TARGET", None)
    if only:
        env["CHECK_ONLY_MODULE"] = only
        if target:  # 速い経路では 489 の表を当てた file の行に絞る (2026-12-05・_lib_ci_probe_table.rows_for_target)
            env["CHECK489_TARGET"] = target
    r = run_command(
        [sys.executable, str(CHECK)],
        cwd=str(ROOT),
        env=env,
    )
    return r.returncode, (r.stdout or "") + "\n" + (r.stderr or "")


_MODULE_OF: dict[str, str] = {}


def module_of_check(name: str) -> str | None:
    """名前が名指す Check を持つ module 名 (monolith 内なら "__monolith__"・名指し無しなら None)。

    2026-11-04: probe は mutation ごとに gate 全体を走らせ、実 CI で 1 件 10.3 秒・shard 25.7 分
    (timeout 30 分) に達した。帰属は名指した Check の発火で決まるので、まずその module だけで走らせる。
    """
    m = re.search(r"Check (\d+)([a-z]*)", name)
    if not m:
        return None
    if not _MODULE_OF:
        for f in sorted((ROOT / ".github" / "scripts").glob("checks_*.py")):
            text = f.read_text(encoding="utf-8")
            for n in re.findall(r"^\s*# ── (\d+)\.", text, re.M):
                _MODULE_OF.setdefault(n, f.stem)
            # 枝 (472m など) は番号の見出しと別の module が出すことがある (2026-12-05: 472l〜p は checks_license_entry・461b/c は
            #   checks_license_dossier・468l は checks_mutation_integrity)。番号だけで引くと違う module で走らせて捕まらず、gate 全体で
            #   取り直していた (run 47460580378 で 1 件 101〜144 秒)。枝の名を出す f 文字列の module を先に引く
            for n in re.findall(r'f?["\']Check (\d+[a-z]+)\b', text):
                _MODULE_OF.setdefault(n, f.stem)
    return _MODULE_OF.get(m.group(1) + m.group(2)) or _MODULE_OF.get(m.group(1), "__monolith__")


def touched_files(base: str = "origin/main") -> set[str]:
    """いまの HEAD と作業ツリーが base から変えた file (repo からの相対 path)。commit していない変更も含める。"""
    names = set()
    for args in (["git", "diff", "-z", "--name-only", f"{base}...HEAD"], ["git", "diff", "-z", "--name-only"],
                 ["git", "diff", "-z", "--name-only", "--cached"]):
        r = run_command(args, cwd=str(ROOT))
        names |= {p for p in r.stdout.split("\0") if p}   # -z: 非 ASCII の path を引用符で返させない (Check 434c)
    return names


def touched_surface(m: dict, touched: set[str]) -> bool:
    """True iff the mutation hits a touched file, or names a Check whose module (checks_*.py) was touched."""
    try:
        rel = m["file"].resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        rel = ""
    if rel in touched:
        return True
    mod = module_of_check(m["name"]) or ""
    return bool(mod) and f".github/scripts/{mod}.py" in touched


def license_surface(m: dict) -> bool:
    """True iff the mutation hits LICENSES/ or names a Check that lives in a checks_license* module.

    版を確定した日に全数を当て直す面 (2026-11-24)。確定は LICENSES/ の版の列と適用面を一度に動かすので、anchor は残るのに
    的を外す mutation がここに集まる (1.4 の確定では 7 件)。週次の全件は 1 時間を越えるので、その面だけを `--license` で回す。
    """
    p: Path = m["file"]
    if p.is_relative_to(ROOT / "LICENSES"):
        return True
    return (module_of_check(m["name"]) or "").startswith("checks_license")


def gate_completed(rc: int, out: str, *, allow_scope: bool = False) -> bool:
    r"""終了コードと完了表示が一致する実行だけを、捕捉の帰属に使う。

    >>> ok = 'Repository consistency check passed — all invariants hold.\n'
    >>> bad = 'REPOSITORY CONSISTENCY CHECK FAILED — 1 error(s):\n  ::error::Check 398: broken\n'
    >>> gate_completed(0, ok), gate_completed(0, '')
    (True, False)
    >>> gate_completed(1, bad), gate_completed(0, bad + ok)
    (True, False)
    >>> gate_completed(1, bad + 'Traceback (most recent call last):\nRuntimeError: failed\n')
    False
    >>> gate_completed(137, bad), gate_completed(1, '  ::error::Check 398: broken\n')
    (False, False)
    >>> gate_completed(1, bad.replace('1 error', '2 error'))
    False
    >>> scoped = 'Scoped consistency check passed — checks_tooling and monolith only; full repository not verified.\n'
    >>> gate_completed(0, scoped), gate_completed(0, scoped, allow_scope=True)
    (False, True)
    >>> gate_completed(0, 'Repository consistency check passed with 2 warning(s).\n')
    True
    """
    if 'Traceback (most recent call last)' in out:
        return False
    errors = re.findall(r'^\s*::error::[^\n]+', out, re.M)
    failed = re.findall(r'^REPOSITORY CONSISTENCY CHECK FAILED — (\d+) error\(s\):$', out, re.M)
    passed = re.search(r'^Repository consistency check passed(?: — all invariants hold| with \d+ warning\(s\))\.$', out, re.M)
    scoped = allow_scope and re.search(r'^Scoped consistency check passed — [^\n]+; full repository not verified\.$', out, re.M)
    if rc == 0:
        return bool(passed or scoped) and not errors and not failed
    return rc == 1 and len(failed) == 1 and int(failed[0]) == len(errors) > 0 and not passed and not scoped


def caught_by_real_check(out: str) -> bool:
    """True iff the gate reported >=1 error OTHER than the anchor-orphan artifact.

    Check 362 は mutation 適用の副作用で必ず発火するため、これだけを根拠に caught と
    数えてはならない (全 mutation が自動的に caught になり probe が無意味になる)。
    """
    errs = [ln for ln in out.splitlines() if "::error::" in ln]
    return any(ANCHOR_ORPHAN_MARKER not in ln for ln in errs)


def named_check_fired(name: str, out: str) -> bool:
    """True iff the Check the mutation is named after is among the errors (or the name names none).

    caught_by_real_check() だけでは「別の Check が偶然拾った」と「狙った Check が捕捉した」を
    区別できない。2026-09-29 の全件帰属掃引で 3 件 (464 / 119b / 402) が、狙った Check を一度も
    発火させずに「caught」と数えられていた —— 464 は別の 2 Check が、119b / 402 は mutation が
    変えた行数に反応する Check 424 だけが拾っていた。**安全網の自己検証が、検証対象そのものを
    検証していなかった**。整数部で Check を選び、下位部を名指す場合はその名も照合する
    (468i の失敗は "Check 468:" の見出しで出る)。下位部は 468ab のような複数文字を含む。

    >>> named_check_fired("Check 468ab: §9.2", "::error::Check 468: 468n: word count")
    False
    >>> named_check_fired("Check 468ab: §9.2", "::error::Check 468ac: malformed row")
    False
    >>> named_check_fired("Check 468ab: §9.2", "::error::Check 468ab: negated condition")
    True
    """
    m = re.search(r"Check (\d+)([a-z]+)?\b(?: \(([a-z])\))?", name)
    if not m:
        return True
    fired = set(re.findall(r"::error::Check (\d+)", out))
    if m.group(1) not in fired:
        return False
    _errs = [_l for _l in out.splitlines() if re.match(r"\s*::error::Check " + m.group(1) + r"(?!\d)", _l)]
    # 名前が下位部まで名指す ("Check 468s") なら、その下位部の名前が Check N の誤りに出ること
    # (2026-11-04)。Check 番号単位の帰属では、468n を壊して 468s が拾っても caught になる。
    if m.group(2) and not any(re.search(r"\b" + m.group(1) + m.group(2) + r"\b", _l) for _l in _errs):
        return False
    # 名前が face まで名指す ("Check 460 (x)") なら、その face のラベルが Check N の誤りに出ること
    # (2026-11-03)。460 は 23 面を 1 つの Check に持つので、Check 単位の帰属では「別の face が
    # 偶然拾った」と区別できない。ラベルは checks_license_self_reporting の _FaceTagged460 が付ける。
    if m.group(3):
        _lab = re.compile(r"(?:^|[\s'\"\[;:])\(" + m.group(3) + r"\) ")
        return any(_lab.search(_l) for _l in _errs)
    return True


def named_warning_fired(name: str, out: str, base_out: str) -> bool:
    """ADVISORY の Check を名指す mutation (`"advisory": True`) の捕捉: 名指した Check の `::warning::` 行が、
    mutation の前の gate (base_out) に無い形で出ること。

    **なぜ要るか** (2026-11-30・d7): 捕捉は `::error::` 行だけで数えていたので、ADVISORY の Check (34 / 36 / 52 / 60 ほか) は
    mutation を登録しても帰属できず、479 の免除に「ADVISORY で probe が帰属できない」として残っていた —— 鳴るはずの
    warning が鳴らなくなる退行 (条件を常に偽にする・対象を読み違える) は一度も測られていなかった。比較は前の gate と
    行の差で行うので、もともと鳴っている warning では捕捉と数えない。
    """
    m = re.search(r"Check (\d+)([a-z]+)?\b", name)
    if not m:
        return False
    pat = re.compile(r"::warning::Check " + m.group(1) + (m.group(2) or "") + r"(?![\da-z])")
    base = {ln.strip() for ln in base_out.splitlines() if pat.search(ln)}
    return any(pat.search(ln) and ln.strip() not in base for ln in out.splitlines())


# 最後に回した e2e の出力 (2026-11-30・d7): 捕捉の種類 (e2e_failure_kind) を出すため。帰属の判定 (exit code) は変えない
LAST_E2E_OUT = ""


def e2e_failure_kind(out: str) -> str:
    """落ちた e2e の出力から、何で落ちたかの種類を返す (観測だけ・gate ではない)。

    **なぜ要るか**: probe は exit code が 0 でなければ「caught」と数え、assertion で落ちたのか、test 全体の
    timeout (30 秒) で落ちたのかを区別していなかった。expect の待ち (5 秒) で落ちるのは壊れ方を捕まえた形だが、
    test 全体の timeout は「遅くなった」「何かが永久に待った」を捕まえた形で、壊れ方を名指していない疑いがある。
    種類を出しておけば、週次の run の出力から test-timeout の mutation を数えられる。
    """
    if "Test timeout of" in out:
        return "test-timeout"
    # 独自の文言つきの expect は「Error: <文言>」の次の行に「expect(received)…」「expect(locator)…」と出る (11-30 の 1/8 で
    #   21 件を other と読んだ —— 行の頭の expect( で数える)
    if re.search(r"^\s*(?:Error: )?expect(?:\.poll)?\(|Timed out \d+ms waiting for expect", out, re.M):
        return "expect"
    return "other"


def js_syntax_error(suffix: str, text: str) -> str | None:
    """mutation の後の JS が構文で落ちるなら、node の SyntaxError の行を返す (通れば None)。

    **なぜ要るか** (2026-11-30・d7): e2e の mutation 5 件 (confirm の guard ×3・storage の try/catch・data-ai-state の連結) は、
    mutation の後の file が構文で落ち、page が読み込めないことで test が落ちて「caught」になっていた。名乗った壊れ方
    (確認を飛ばす・例外を投げる・壊れた JSON を書く) を test が捕まえるかは一度も測られていなかった (§7 の安全網の規律 (2)
    「名指した層が赤くなった」で数える、の e2e 版)。ESM か script かは import / export の文の在否で決め、拡張子 .mjs / .cjs の
    一時 file を node --check に渡す。
    """
    if suffix not in (".js", ".mjs", ".cjs"):
        return None
    import tempfile
    ext = ".mjs" if re.search(r"^\s*(?:import|export)\b", text, re.M) else ".cjs"
    with tempfile.NamedTemporaryFile("w", suffix=ext, delete=False, encoding="utf-8") as fh:
        fh.write(text)
        tmp = fh.name
    try:
        r = run_command(["node", "--check", tmp])
    finally:
        os.unlink(tmp)
    if r.returncode == 0:
        return None
    return next((ln.strip() for ln in r.stderr.splitlines() if "Error" in ln), r.stderr.strip()[:120] or "node --check failed")


def run_e2e_test(pattern: str) -> int:
    """Run a single Playwright behavior test by -g pattern; return exit code (0 = pass/green)."""
    global LAST_E2E_OUT
    # re.escape ensures test titles with regex metacharacters (e.g. '(?q=)', '+', '.')
    # are treated as literal strings in Playwright's --grep JavaScript regex engine.
    # MUTATION_PROBE=1: playwright.config.cjs がこれを見て serviceWorkers:'block' を有効化する。
    # sw.js の SWR キャッシュが「壊す前」の旧 JS を配信して mutated コードを masking し、mutation を
    # 見逃す false-result を防ぐ (probe を決定的にする)。通常 e2e/CI はこの env を持たず SW 有効のまま。
    # E2E_HERMETIC=1: playwright.config.cjs がこれを見て Chromium の host-resolver-rules で
    # localhost 以外を即 NOTFOUND にする。**probe では通常の CI 以上に重要**で、外部 CDN
    # (KARTE / Google Fonts) の一時的な失敗で test が落ちると、probe はそれを
    # 「mutation を捕捉した」と報告する = **false CAUGHT**。安全網の自己検証そのものが
    # 嘘をつくことになり、しかも週次実行ゆえ誰も rerun しないので気付けない。
    # 実測でも 1 ナビゲーションあたり 6 ホストへ 9 リクエストが飛び goto がそれを待っていた
    # (447ms → 39ms)。probe は e2e を mutation ごとに起動するため所要短縮の効果も大きい。
    # probe は screenshot test を実行しないので、実フォントを要する制約はここには無い。
    probe_env = {**os.environ, "MUTATION_PROBE": "1", "E2E_HERMETIC": "1"}
    r = run_command(
        ["npx", "playwright", "test", "--config=playwright.config.cjs", "-g", re.escape(pattern)],
        cwd=str(ROOT),
        env=probe_env,
    )
    LAST_E2E_OUT = (r.stdout or "") + (r.stderr or "")
    return r.returncode


def main() -> int:
    if not CHECK.exists():
        print(f"ERROR: gate not found: {CHECK}")
        return 1

    # baseline: gate は実行前に GREEN でなければ結果が無意味。出力は ADVISORY の捕捉の比較に使う (named_warning_fired)
    _base_rc, _base_out = run_gate()
    if _base_rc != 0 or not gate_completed(_base_rc, _base_out):
        print("ERROR: baseline gate did not complete GREEN before any mutation — fix the repo first.")
        return 1

    survived: list[str] = []
    drifted: list[str] = []
    stale: list[str] = []
    crashed: list[str] = []
    misattributed: list[str] = []

    # [FIX 2026-09-24・#224] consistency 側にも shard を配線した。
    #   behavior 側は 2026-08-17 に 55 分で cancelled になり 8 分割したが、**兄弟である
    #   consistency 側は一度も分割されなかった**。2026-09-24 の dispatch で **372 件中 368 件
    #   まで進んで timeout-minutes: 30 に到達し cancelled** ——残り 4 件。
    #   **cancelled は success でも failure でもないので「All N caught」の判定行が出ず、
    #   安全網の自己検証はそのまま結論を出さずに終わる。** 週次なので誰も rerun しない。
    #   **壁に当たった層だけ直して兄弟を残すと、同じ壁にもう一度当たる。**
    _shard, _shards = _parse_shard()
    _license = "--license" in sys.argv
    _pool = [m for m in MUTATIONS if license_surface(m)] if _license else MUTATIONS
    if "--touched" in sys.argv:
        _ti = sys.argv.index("--touched")
        _base = sys.argv[_ti + 1] if _ti + 1 < len(sys.argv) and not sys.argv[_ti + 1].startswith("-") else "origin/main"
        _touched = touched_files(_base)
        _pool = [m for m in _pool if touched_surface(m, _touched)]
        print(f"--touched: {_base} から変えた file {len(_touched)} 本に当たる mutation {len(_pool)} 件")
    _targets = [m for i, m in enumerate(_pool) if i % _shards == _shard - 1]
    if not _targets:
        # 0 件を「全件捕捉」と言わない (選び方が壊れると、何も当てずに healthy を出す)
        print("ERROR: no mutation selected — the selection is broken, nothing was verified.")
        return 1
    print(f"mutation-probe: applying {len(_targets)}/{len(MUTATIONS)} curated mutations "
          f"(shard {_shard}/{_shards})...\n")
    _t0c = time.monotonic()
    _slow: list[tuple[float, bool, str]] = []
    for m in _targets:
        check_interrupted()
        f: Path = m["file"]
        original = f.read_text(encoding="utf-8")
        mutated = apply_mutation(m, original)
        if mutated is None:
            drifted.append(m["name"])
            print(f"  DRIFT  : {m['name']} — find-anchor absent (probe needs updating)")
            continue
        # 前提 (premise) が崩れた mutation は当てずに STALE と名指す (2026-12-05・統合の提案): 「存在しない番号を足す」型は、data の伸びで
        #   足した番号が実在の節へ解決すると、Check が鈍っていなくても SURVIVED に見える (471 (e) の §42)
        if callable(m.get("premise")):
            _ok_pre, _why_pre = m["premise"]()
            if not _ok_pre:
                stale.append(f"{m['name']} —— {_why_pre}")
                print(f"  STALE  : {m['name']} —— 前提が古い ({_why_pre})")
                continue
        _tm, _full = time.monotonic(), False  # 1 件の所要と、gate 全体で取り直したか (遅い件の名指し・2026-12-05)
        try:
            f.write_text(mutated, encoding="utf-8")
            # 「捕捉」は Check 362 (anchor orphan) 以外の error があることで判定する。
            # exit code だけを見ると mutation 適用の副作用で必ず RED になり全件 caught になる。
            # 速い経路: 名指した Check の module だけで走らせ、名指しどおり捕捉されればそれで決まる。
            #   捕捉されなかったときだけ gate 全体で走らせ直し、従来どおり分類する (判定は変わらない)。
            _only = module_of_check(m["name"])
            if m.get("advisory"):
                # ADVISORY の Check を名指す mutation は、その Check の warning が新しく出たかで数える (named_warning_fired)
                _rc, _out = run_gate(_only, str(f.relative_to(ROOT))) if _only else run_gate()
                if _only and (not gate_completed(_rc, _out, allow_scope=True) or not named_warning_fired(m["name"], _out, _base_out)):
                    _rc, _out = run_gate(); _full = True
                if not gate_completed(_rc, _out, allow_scope=True):
                    crashed.append(m["name"])
                    print(f"  CRASHED : {m['name']}  <-- ADVISORY の検査が正常完了しなかった")
                elif named_warning_fired(m["name"], _out, _base_out):
                    print(f"  caught  : {m['name']}  [advisory]")
                else:
                    survived.append(m["name"])
                    print(f"  SURVIVED: {m['name']}  <-- ADVISORY の warning が出ない")
                continue
            _rc, _out = run_gate(_only, str(f.relative_to(ROOT))) if _only else (1, "")
            if _only and gate_completed(_rc, _out, allow_scope=True) and caught_by_real_check(_out) and named_check_fired(m["name"], _out):
                print(f"  caught  : {m['name']}")
                continue
            _rc, _out = run_gate(); _full = bool(_only) or _full
            if not gate_completed(_rc, _out):
                crashed.append(m["name"])
                print(f"  CRASHED : {m['name']}  <-- 検査が正常完了しなかった (一部の診断だけでは捕捉と数えない)")
            elif caught_by_real_check(_out) and not named_check_fired(m["name"], _out):
                misattributed.append(m["name"])
                print(f"  MISATTR : {m['name']}  <-- 別の Check だけが拾った (狙った Check は未発火)")
            elif caught_by_real_check(_out):
                print(f"  caught  : {m['name']}")
            else:
                survived.append(m["name"])
                print(f"  SURVIVED: {m['name']}  <-- COVERAGE GAP")
        finally:
            f.write_text(original, encoding="utf-8")
            _slow.append((time.monotonic() - _tm, _full, m["name"]))

    # 遅い件を名指す (2026-12-05: 8 分割の shard 1/8 だけが 20.8 分・ほかは 8〜14 分で、どの件が遅いかがログから読めなかった)。
    #   「全体」は名指した module だけでは捕捉が決まらず gate 全体で取り直した件 —— 名指しの Check の module を直すと速くなる候補
    for _sec, _f, _nm in sorted(_slow, reverse=True)[:5]:
        print(f"  slowest: {_sec:6.1f}s{' [全体で取り直し]' if _f else ''}  {_nm[:110]}")
    print(f"  全体で取り直した件: {sum(1 for _s, _f, _n in _slow if _f)} / {len(_slow)}")

    # 復元確認: 全 mutation 後に gate が GREEN へ戻ること (ファイルが汚れて残っていないこと)。
    _restore_rc, _restore_out = run_gate()
    if _restore_rc != 0 or not gate_completed(_restore_rc, _restore_out):
        print("\nERROR: gate did not complete GREEN after restore — source files may be left mutated! Check `git status`.")
        return 1

    print()
    if drifted:
        print(f"{len(drifted)} mutation(s) DRIFTED (anchors missing) — update mutation_probe.py:")
        for d in drifted:
            print(f"  - {d}")
        return 1
    if stale:
        print(f"{len(stale)} mutation(s) STALE (premise no longer holds — the data grew; pick another value in the mutation):")
        for s_ in stale:
            print(f"  - {s_}")
        return 1
    if crashed:
        print(f"{len(crashed)} mutation(s) CRASHED the gate (incomplete or abnormal checker run):")
        for c in crashed:
            print(f"  - {c}")
        return 1
    if misattributed:
        print(f"{len(misattributed)} mutation(s) MISATTRIBUTED — caught only by a Check other than the one named:")
        for s in misattributed:
            print(f"  - {s}")
        return 1
    if survived:
        print(f"{len(survived)} mutation(s) SURVIVED — the safety net has a gap:")
        for s in survived:
            print(f"  - {s}")
        return 1
    # elapsed を必ず出す —— これが **timeout に当たる前に分割数を上げる唯一の材料**である
    # (e2e 側は 2026-08-17 から出していたが、consistency 側だけ出していなかった。
    #  今回 cancelled になるまで所要が伸びていることに誰も気付けなかったのはこのため)。
    _elc = time.monotonic() - _t0c
    print(f"\nelapsed: {_elc / 60:.1f} min for {len(_targets)} mutations "
          f"({_elc / len(_targets) if _targets else 0:.1f}s each) — timeout に近づいたら shard 数を上げる")

    # shard 実行では **その shard が検証した件数**だけを主張する (e2e 側 [FIX] と同じ理由 ——
    # 一部しか回していない shard が全件主張を出すと、ログだけ読んで「健全」と誤結論できる)。
    _kind = ("license-surface mutations" if _license else "mutations") + (" on touched files" if "--touched" in sys.argv else "")
    _scope = (f"All {len(_targets)} {_kind}" if _shards == 1
              else f"All {len(_targets)} {_kind} in shard {_shard}/{_shards}")
    if _license or _shards > 1 or "--touched" in sys.argv:
        _scope += f" (of {len(MUTATIONS)} total)"
    check_interrupted()
    print(f"{_scope} were caught by the safety net. Net is healthy. ✓")
    return 0


def _parse_shard() -> tuple[int, int]:
    """`--shard i/n` を解析する。未指定は 1/1 (= 全件)。

    分割は `index % n == i-1` の決定的な剰余で行う。

    **注意 (2026-08-17 の実測で訂正)**: 当初「剰余なら負荷が均される」と書いたが、
    4 分割の実測は 14m56s / 17m22s / **30m15s** / 15m46s で **shard 3 だけ約 2 倍**だった
    (30 分の timeout に到達して cancelled)。mutation ごとの所要は対象テストの重さで
    大きく変わり (長い待ちを含むテストは 1 mutation で 30 秒超)、剰余は**それを均さない**。
    均衡は分割数を増やして 1 shard あたりの粒度を細かくすることで確保する
    (8 分割で最悪ケースは半減する)。実測で偏りが再発したら分割数を上げること。
    """
    for a in sys.argv:
        if a.startswith("--shard="):
            spec = a.split("=", 1)[1]
        elif a == "--shard":
            idx = sys.argv.index(a)
            spec = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "1/1"
        else:
            continue
        try:
            i, n = spec.split("/")
            i, n = int(i), int(n)
        except (ValueError, IndexError):
            raise SystemExit(f"ERROR: invalid --shard spec {spec!r} (expected i/n)")
        if not (1 <= i <= n):
            raise SystemExit(f"ERROR: --shard {i}/{n} out of range")
        return i, n
    return 1, 1


def e2e_main() -> int:
    """--e2e モード: behavior e2e (Playwright) 安全網の非 vacuous 検証。

    各 mutation を (1) clean で対象テストが pass・(2) mutated で対象テストが fail (= 捕捉) の
    二段で検証する。clean-pass が「常に失敗する壊れたテスト」を、mutated-fail が「mutation を
    素通しする vacuous test」を、それぞれ排除する。slow ゆえ on-demand。
    """
    survived: list[str] = []
    drifted: list[str] = []
    broken: list[str] = []
    syntax: list[str] = []
    kinds: dict[str, list[str]] = {}   # 捕捉の種類 → mutation 名 (観測だけ・e2e_failure_kind)

    # [FIX] **シャーディング**。behavior probe は mutation ごとに Playwright を起動するため
    #   所要時間が mutation 数にほぼ比例する。2026-08-17 に mutation を 240 → 289 件へ増やした
    #   結果、単一ジョブの実測が **55 分 17 秒**となり `timeout-minutes: 55` に到達して
    #   **cancelled** で打ち切られた。cancelled は success でも failure でもないので、
    #   **安全網の自己検証が「結果不明」のまま静かに止まる**最悪の形になる
    #   (しかも週次実行ゆえ誰も rerun しない)。timeout を上げるだけでは mutation を足すたび
    #   同じことが再発するので、`--shard i/n` で分割して wall-clock を n 分の 1 にする。
    #   分割は決定的 (index % n) で、全 shard の和が必ず全 mutation を 1 回ずつ覆う。
    _shard, _shards = _parse_shard()
    _targets = [m for i, m in enumerate(E2E_MUTATIONS) if i % _shards == _shard - 1]

    print(f"mutation-probe (e2e): verifying {len(_targets)}/{len(E2E_MUTATIONS)} behavior mutations "
          f"(shard {_shard}/{_shards}) via Playwright...\n")
    # [FIX] **所要時間を出す**。この probe は timeout に到達すると GitHub 上は cancelled になり、
    #   success でも failure でもない = 「安全網が健全か結果不明」のまま静かに止まる
    #   (2026-08-17 に実際に 55m17s / 30m15s の 2 回発生し、どちらも遡って初めて気付いた)。
    #   毎回 wall-clock と 1 mutation あたりの平均を出しておけば、**timeout に達する前に**
    #   「そろそろ分割数を上げる時期だ」と気付ける。
    _t0 = time.monotonic()
    for m in _targets:
        check_interrupted()
        f: Path = m["file"]
        original = f.read_text(encoding="utf-8")
        if m["find"] not in original:
            drifted.append(m["name"])
            print(f"  DRIFT  : {m['name']} — find-anchor absent (probe needs updating)")
            continue
        # (0) mutation の後の JS が構文で落ちるなら、test を回さず失敗として数える (js_syntax_error の docstring)
        _syn = js_syntax_error(f.suffix, original.replace(m["find"], m["replace"], 1))
        if _syn:
            syntax.append(m["name"])
            print(f"  SYNTAX : {m['name']} — mutation の後の {f.name} が構文で落ちる ({_syn})。page が読めずに落ちるだけで、"
                  "名乗った壊れ方を test が捕まえるかを測っていない。構文の通る形に直す")
            continue
        # (1) clean baseline: 対象テストは現行ソースで pass しなければならない (壊れ/flaky 排除)。
        if run_e2e_test(m["test"]) != 0:
            broken.append(m["name"])
            print(f"  BROKEN : {m['name']} — target test '{m['test']}' is RED at baseline (fix/flaky?)")
            continue
        # (2) mutated: 対象テストが fail (= 捕捉) しなければ vacuous。
        try:
            f.write_text(original.replace(m["find"], m["replace"], 1), encoding="utf-8")
            if run_e2e_test(m["test"]) == 0:
                survived.append(m["name"])
                print(f"  SURVIVED: {m['name']}  <-- VACUOUS e2e (mutation 素通し)")
            else:
                _kind = e2e_failure_kind(LAST_E2E_OUT)
                kinds.setdefault(_kind, []).append(m["name"])
                print(f"  caught  : {m['name']}  [{_kind}]")
        finally:
            f.write_text(original, encoding="utf-8")

    print()
    _elapsed = time.monotonic() - _t0
    _per = (_elapsed / len(_targets)) if _targets else 0.0
    print(f"\nelapsed: {_elapsed / 60:.1f} min for {len(_targets)} mutations "
          f"({_per:.1f}s each) — timeout に近づいたら shard 数を上げる")
    # 捕捉の種類 (観測だけ・exit code は変えない)。test-timeout は壊れ方でなく遅さを捕まえた疑いがあるので名前を出す
    if kinds:
        print("caught kinds: " + ", ".join(f"{k}={len(v)}" for k, v in sorted(kinds.items())))
        for _k in ("test-timeout", "other"):
            for _n in kinds.get(_k, []):
                print(f"  NOTE [{_k}]: {_n}")

    if drifted:
        print(f"{len(drifted)} mutation(s) DRIFTED (anchors missing) — update mutation_probe.py:")
        for d in drifted:
            print(f"  - {d}")
        return 1
    if syntax:
        print(f"{len(syntax)} mutation(s) leave the JS unparseable (SYNTAX) — the test fails because the page cannot load, "
              "not because it catches the named breakage:")
        for s in syntax:
            print(f"  - {s}")
        return 1
    if broken:
        print(f"{len(broken)} target test(s) RED at baseline — investigate before trusting the probe:")
        for b in broken:
            print(f"  - {b}")
        return 1
    if survived:
        print(f"{len(survived)} mutation(s) SURVIVED — the behavior e2e net has a vacuous gap:")
        for s in survived:
            print(f"  - {s}")
        return 1
    # [FIX] shard 実行では **その shard が検証した件数**だけを主張する。
    #   `--shard` 導入時に `len(E2E_MUTATIONS)` のままにしていたため、37 件しか回していない
    #   shard が「All 289 behavior mutations were caught」と**偽の全件主張**を出していた。
    #   ログだけ読んで「安全網は健全」と結論できてしまうので、範囲を明示する。
    _scope = (f"All {len(_targets)} behavior mutations" if _shards == 1
              else f"All {len(_targets)} behavior mutations in shard {_shard}/{_shards} "
                   f"(of {len(E2E_MUTATIONS)} total)")
    check_interrupted()
    print(f"{_scope} were caught by the e2e net. Net is healthy. ✓")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'mutation_probe.py (docstring なし)')
        _sys_help.exit(0)
    sys.exit(run_probe(e2e_main if "--e2e" in sys.argv else main))


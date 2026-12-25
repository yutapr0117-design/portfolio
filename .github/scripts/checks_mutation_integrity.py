"""
checks_mutation_integrity.py — mutation 安全網そのものの完全性を守る Check 群
(extracted from checks_maintainability.py — check.py split track・category "mutation integrity").

このモジュールは「安全網を検証する道具が壊れていないこと」を守る meta-QA クラスタを所有する。
mutation testing はリポジトリの安全網 (consistency Check 群 / behavior e2e) が実際に回帰を捕捉
できるかを検証する唯一の手段であり、その **mutation 定義自体が腐ると、緑は「守られている」で
はなく「検証されていない」を意味する**。実際に (a) mutation-probe の catch 判定が Check 362 の
副作用で自動成立し consistency probe 全体が vacuous だった件 (#885)、(b) mutation の登録先が
混線して behavior 側 6 件が一度も走っていなかった件が発生している。ゆえに find-anchor / test
題名 / no-op / 帰属 / 登録先の 5 面をすべて BLOCKING で機械強制する。

各 Check は mutation_samples を importlib で読み、e2e/*.spec.js と対象 shipped file を直接読む。
monolith の共有 global (html/style/mainjs 等) に依存しないため ctx enrichment は不要。

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105
span this file). run(ctx) receives shared check()/ROOT/warnings by reference (exec 不使用) so append
semantics / BLOCKING propagation / exit code are byte-equivalent to the monolith.

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  362. Every mutation in mutation_samples.py (MUTATIONS ∪ E2E_MUTATIONS)
       MUST have its `find` anchor resolve in its target `file`. The
       mutation-probe / -e2e runners are NOT invoked by any CI workflow
       (completeness verification is manual), so a leaf extraction or
       refactor that moves/removes the anchored code leaves the anchor
       silently orphaned until someone runs the probe by hand — quietly
       hollowing out the completeness-critic's net. Real example: #558
       moved PomodoroPage js/apps.js → js/pomodoro-page.js and orphaned
       the pomodoro E2E mutation anchor. This lifts anchor integrity into
       the BLOCKING verify gate so refactors must keep mutation_samples.py
       in sync. (BLOCKING)

  379. mutation_samples E2E_MUTATIONS `test`-field resolution: every E2E_MUTATIONS entry carries a
       `test` field that mutation_probe's `--e2e` runner feeds to Playwright as a `-g` (grep)
       pattern to select the behavior test that must catch the mutated bug. If that field is a typo
       or names a since-renamed/deleted test, `playwright -g "<typo>"` matches ZERO tests and both
       the baseline and mutated runs "pass" (0 tests ran) — so the mutation's non-vacuity validation
       is silently disabled and the completeness-critic (the safety net's safety net) loses that
       edge. Detection covers BOTH title notations: quoted literals AND backtick template titles
       (parameterised `for` loops). The literal-only version could not see templates at all, so the
       repo's most important safety nets — the ALL_ROUTES route-render loop in security-proxy.spec.js
       and the a11y-axe route loop — could not have a mutation registered against them: the field was
       reported unresolved and turned this Check RED (safe-fail, but it left the meta-QA layer with a
       hole exactly where coverage matters most). Templates are split on `${…}` into static segments,
       and a field resolves if it is a substring of any segment (conservative and sound: the runtime
       title always contains every static segment).
       edge. Check 362 verifies each mutation's `find` ANCHOR resolves in the target file, but the
       parallel `test`-name reference was unenforced, and mutation-probe-e2e is not run in CI so a
       typo stays silent until someone runs it manually. This Check imports mutation_samples and
       parses every e2e test title from e2e/*.spec.js, asserting each E2E_MUTATIONS `test` field is a
       substring of a real test title — the e2e-title twin of Check 362's find-anchor resolution,
       making "a mutation names a behavior test ⟹ that test exists" an enforced invariant. (BLOCKING)

  430. mutation の **登録が実際に届いているか**。`MUTATIONS` / `E2E_MUTATIONS` は
       `ARCHIVE + ARCHIVE2 + _TAIL` の **リスト連結で新しいリストを作る**ため、その代入行より
       **後**に置かれた `_MUTATIONS_TAIL.append(...)` は連結済みリストに反映されず、
       **登録したつもりの mutation が probe に一度も乗らない**。実測 (2026-08-18): Check 427 /
       428 / 142b / 142c の 4 件がこの状態で、ファイルには entry があり commit も docs も
       「mutation として登録した」と書いてあるのに `MUTATIONS` には存在しなかった。probe は
       自分が回した分について正しく "All N caught" と報告するので、**欠落は一切の signal を
       出さない** (Check 362=find anchor / 379=test-field / 380=find≠replace は連結後の
       リストしか見ないため、届いていない entry は検査対象にすら入らない)。
       `len(MUTATIONS) == len(MUTATIONS_ARCHIVE) + len(MUTATIONS_ARCHIVE2) + len(_MUTATIONS_TAIL)`
       と E2E 版の等式を BLOCKING 強制し、「安全網に登録した」と「安全網が実際に検証する」の
       ずれを構造的に閉じる (mutation-integrity mesh の登録経路面)。(BLOCKING)

  380. mutation_samples no-op guard (`replace` ≠ `find`): every mutation in MUTATIONS ∪ E2E_MUTATIONS
       must have a `replace` string DIFFERENT from its `find`. A mutation whose replace equals its
       find is a no-op — applying it changes nothing, so the gate stays GREEN and mutation_probe
       reports it as SURVIVED (a false coverage gap), while at verify time it is completely silent
       (Check 362 only checks the find anchor exists, 379 only the test-field). A no-op mutation thus
       silently provides FALSE coverage: it looks like it exercises a bug class but tests nothing.
       This is easy to introduce accidentally (a botched edit that leaves find==replace). This Check
       asserts find != replace for every entry, completing the mutation-integrity mesh (362 = find
       anchor resolves in target file / 379 = test-field resolves to a real e2e test / 380 = replace
       actually mutates) so no dead mutation can silently erode the completeness-critic. (BLOCKING)

  397. mutation_samples E2E_MUTATIONS `test`-field UNAMBIGUITY: every E2E_MUTATIONS `test` field must
       be a substring of EXACTLY ONE e2e test title (not merely ≥1, which Check 379 already enforces).
       mutation_probe's `--e2e` runner feeds the field to Playwright as `-g "<field>"`, which selects
       EVERY test whose title contains that substring. If a field matches TWO+ titles, `-g` runs all
       of them, and the mutation's non-vacuity attribution becomes ambiguous: the probe cannot tell
       which test was meant to catch the mutation, and a mutation that leaves the INTENDED test green
       can still be reported "caught" because an unrelated co-matched test fails (or vice-versa —
       false SURVIVED if the intended test's failure is masked). Check 379 guards ≥1 (anchor resolves
       at all); this Check tightens it to ==1 (anchor targets the one intended test), closing the
       ambiguous-anchor face of the mutation-integrity mesh (362/379/380). A too-generic field like
       `"unique slugs"` (which matched both the settings same-name test and the resilience
       colliding-import test) is the failure mode this prevents. Title extraction shares Check 379's
       two-notation helper (_e2e_titles); a backtick template counts as ONE test because it expands
       at runtime to N routes that all run the SAME assertion body, so co-matching them cannot blur
       attribution. (BLOCKING)

  399. mutation-probe の catch 帰属 (attribution): `mutation_probe.py` の consistency mode は
       catch を **Check 362 (anchor orphan) 以外の error** で判定し、さらに**名前に書かれた Check
       自身が発火したこと** (`named_check_fired()`・2026-09-29 追加) を要求しなければならない
       (362 以外が拾っても狙った Check ではない例が全件掃引で 3 件あった: 464 / 119b / 402)
       (`ANCHOR_ORPHAN_MARKER = "Check 362:"` 定数 + `caught_by_real_check()` を持ち、旧判定
       `if run_gate() == 0:` を残さない)。probe は mutation を適用してから gate を走らせるが、
       適用によりその mutation 自身の find-anchor が対象 file から消えるため Check 362 (全 mutation
       の find-anchor が対象 file に解決することを検証) が **必ず** RED になる。ゆえに gate の
       exit code だけで caught を判定すると、意図した Check が 1 つも発火しなくても全 mutation が
       Check 362 の副作用で自動的に caught と報告され、「安全網が本当に回帰を捕捉するか」を検証する
       はずの meta-QA が何も検証しない vacuous ツールへ退行する (Check 362 導入以降 実際にそうなって
       いた)。実証: どの Check も見ない inert な prose を対象にした対照 mutation で gate は RED に
       なり、その error は Check 362 の 1 件のみだった。`run_gate()` は (exit code, 出力) の tuple を
       返すため旧判定が残ると常に False = 全件 SURVIVED へ静かに反転する — その退行実体も禁止する。
       Check 362/379/380/397 が守る「mutation データの整合」に対し、本 Check は「probe の判定その
       ものの健全性」を守る (mutation-integrity mesh の runner 面)。(BLOCKING)

  409. Mutation registration-list separation: entries in `MUTATIONS` (the consistency safety-net
       list, gated by check_repository_consistency.py) must NOT carry a `test` key, and every
       `E2E_MUTATIONS` entry must carry one. `test` is the e2e identifier; putting a behaviour
       mutation in the consistency list means (a) it never runs in the e2e probe, so that behaviour's
       safety net is never verified, and (b) the consistency probe reports it SURVIVED forever
       because no Check catches a pure behaviour change. Measured 2026-08-09: the consistency probe
       reported 6 SURVIVED entries which turned out to be behaviour mutations filed in MUTATIONS —
       one had even been carried into an archive file by log rotation. The same sweep found 10 legacy
       consistency mutations whose `test` held a Check OK-message (an older convention that now
       collides with the e2e meaning); those keys were removed. HONEST LIMIT: this Check cannot
       detect a behaviour mutation filed in MUTATIONS *without* a `test` key — such an entry is
       an orphan that verifies nothing anywhere (it can never run in the e2e probe, and the
       consistency probe just reports it SURVIVED). One such entry existed and was found by
       running `npm run mutation-probe`. 409b now closes that residual case STATICALLY via the
       naming convention: a consistency mutation declares the Check it exercises by starting its
       `name` with `Check <number>`, while behaviour mutations do not (they use behavior: /
       a11y: / resilience: …). Measured when adopting it: 294/295 consistency and 115/115 e2e
       entries already complied; the single exception was a naming omission on a mutation that
       legitimately exercises Check 406. The probe remains the detector for a mutation that is
       named correctly but exercises nothing — running it periodically still has value.
       (BLOCKING)

  420. **E2E_MUTATIONS の `find` が対象 file 内で一意**であることを BLOCKING 強制。
       `mutation_probe` は `src.replace(find, replace, 1)` ＝ **先頭 1 件しか置換しない**ため、
       find が複数箇所にマッチすると **テストが通る経路とは別の場所が壊れ**、mutation は
       silent に SURVIVED する（安全網に穴があるのではなく、穴を探す道具が的を外している）。
       実例 2026-08-10: `Router.navigate(Router.getLastListPath ? … : 'projects')` は
       project-detail-page.js に **2 箇所**（not-found 分岐の「一覧へ戻る」と詳細本体の
       「← 一覧に戻る」）あり、mutation は前者だけを壊してテストは通り続けた。
       **週次 mutation-probe が SURVIVED として検出**したが、それまで誰も気付いていない。
       consistency 側 (`MUTATIONS`) は当初対象外だった (file 全体を走査する Check はどの出現を
       壊しても捕捉する)。**2026-11-08 にこの前提が節を限る Check には成り立たないと実測した**
       (463 の mutation が §A の同じ 3 行に当たって生き残った)。いまは consistency 側も、非一意の
       find は `first_occurrence: True` (先頭の出現が狙いだと確かめた印) を持たねばならない。
       (BLOCKING)
  479. **名指しする mutation が 1 件も無い Check を増やさない**（ratchet）。週次 probe が検証するのは
       mutation が名指しした Check だけで、名指しが 0 件の Check は**一度も検証されない**。
       2026-09-29 に実測すると実装済み 478 件中 **138 件**がそうだった（大半は mutation の規律が
       できる前の 1〜123。最近の 453 / 469 / 473b / 477 / 478 も含む —— 473b は掃引で見つけて
       その場で mutation を足した）。既存分は `_BASE479` に**「理由があって免除」ではなく
       「測った時点で未検証だった」**として凍結し、**それ以外の Check が名指し 0 件なら RED**。
       既存リストの Check に mutation が付いたら ADVISORY で「リストから外せ」と出す（減る向きの ratchet）。
       **479b**: 全 `check()` の失敗文言が自分の番号 (`Check N`) を持つ。probe の帰属判定
       (`named_check_fired`) は `::error::Check N` を探すので、番号の無い失敗文言は mutation を
       足しても**必ず MISATTRIBUTED になる** —— 2026-09-29 に測ると 1〜35 番の 33 Check がそうで、
       `_BASE479` から構造的に外せない状態だった (番号を付けて解消)。
       **479c** (2026-11-03): Check 460 / 469 / 471 の全 face に "Check N (x)" と名乗る mutation がある。probe は
       その名前を face のラベルで帰属する (460 は 23 面中 15 面・469 は 3 面中 2 面・471 は 10 面中 5 面が未被覆。
       471 は誤りに face ラベルが無く、既存の face 名 mutation 6 件が probe の face 帰属で MISATTRIBUTED だった)。
       **479d** (2026-11-04・ratchet): 下位部ラベル `Check Nx` を名指す mutation が無いものを増やさない
       (96 個中 36 個しか名指されていなかった。既存 59 個を凍結し、付いたら ADVISORY で縮める)。
       **479e** (2026-11-24・fc): mutation の `"file":` の行が、作業中の版の名 (`ACD-1.5-…` のような literal) を直書きしない。
       作業中の版の file を打つ mutation は `CURRENT_DRAFT_VER` / `CURRENT_DRAFT` から導く。直書きすると、その版を確定した日に
       Check は次版の file を読むのに mutation は前の版の file を打ち続け、find が残るので 362 は黙る (確定で前提が外れた
       mutation の型・11-24 の全数の当て直しで 7 件、週次 probe が 3 週赤)。導く形なら確定の日に anchor が消え、362 と確定の道具の
       退役の一覧に出る。導入時に 1 件 (468y の 1.5 の試作の mutation) を同じ commit で直した。
       **凍結した版 (1.0〜1.4 のように確定した版) の名は対象外** —— 凍結した file は確定で byte が動かないので、名で打っても
       確定の日に的を外さない (6d・2026-11-24)。対象は作業中の版 (CURRENT_DRAFT_VER) の名の直書きだけである。
       **Check 362 の中の同じ照合 (2026-11-15・DRAFT.txt / CHANGELIST.md / 逐条の 4 形だけ) をここへ一本化した** —— 4 形の外の
       ACD-1.5-CLARITY-TRIAL.md を直書きした mutation を 362 は通していた。
       (BLOCKING)
       **479f** (2026-12-25・ADVISORY): 作業版の冊 (草案の本文を除く) に的を置く mutation は、確定で退役する表か、確定を生き残る表
       (rehearse_version_freeze.py) のどちらかに在る。無いと、確定の予行 (約 5 分・PR の CI では回らない) が「既知の版切替と関係の
       ない anchor」として止まる —— 468aq の 3 本で、列の先頭の PR が safe_merge で止まった。 (ADVISORY)
  480. **mutation データの dict literal に重複 key が無い** (BLOCKING)。Python は dict literal の
       重複 key を**黙って後勝ちで上書き**する。2026-11-01、3 セッションが同じ append-log へ並行に
       追記した PR の衝突解消で、2 つの `_MUTATIONS_TAIL.append({...})` が 1 つの dict に融合し
       (片方の閉じ括弧と次の開き括弧が消えた)、**片方の mutation が import 時に跡形もなく消えた** ——
       構文は正しく、Check 362 / 379 / 380 / 430 はどれも「在る entry」しか見ないので全部緑だった
       (総数を main と突き合わせて初めて気付いた)。`ast` で `mutation_samples*.py` の全 dict literal を
       読み、同じ定数 key が 2 回現れたら RED。
"""
import re


def run(ctx):
    """Execute this module's checks against the shared context.

    ctx exposes: ROOT (Path), check (callable), warnings (list), errors (list),
    read/read_bytes/extract (helpers). Extracted checks use the same objects the
    monolith uses, so appends land in the same errors/warnings lists.
    """
    ROOT = ctx.ROOT
    check = ctx.check
    warnings = ctx.warnings

    # e2e test() title を引用符リテラルと backtick テンプレートの両記法で抽出する。旧実装は前者のみを
    # 見ており、パラメタライズド loop (security-proxy の ALL_ROUTES route-render gate / a11y-axe の
    # route loop) が不可視 = 安全網の最重要部分に mutation を登録できなかった (解決不能で false RED)。
    # テンプレートは `${…}` 境界で静的セグメントへ分解する (実行時 title は必ずいずれかを含むため健全)。
    def _e2e_titles(_src):
        _out = []
        for _m in re.finditer(r"test\(\s*(['\"])(.+?)\1", _src):
            _out.append(_m.group(2))
        for _m in re.finditer(r"test\(\s*`([^`]*)`", _src):
            _out.extend(seg for seg in re.split(r"\$\{[^}]*\}", _m.group(1)) if seg.strip())
        return _out

    # ── 362. mutation_samples find-anchor resolution (BLOCKING) ───────────────────
    # mutation_samples.py の全 mutation (MUTATIONS ∪ E2E_MUTATIONS) の `find` anchor が対象 file に
    # 実在することを機械強制する。mutation-probe / mutation-probe-e2e は CI workflow から呼ばれない
    # (完全性検証は手動実行) ため、leaf 抽出やリファクタで anchor の対象コードが別 file へ移動/消滅
    # しても、手動で probe を回すまで anchor は silent に orphan 化し、completeness-critic (安全網の
    # 安全網) の網が知らぬ間に穴だらけになる。実例: #558 で PomodoroPage を js/apps.js →
    # js/pomodoro-page.js へ分離した際、pomodoro E2E mutation の anchor が apps.js から消え orphan 化
    # した (mutation-probe --e2e を手動実行して初めて発覚)。本 Check は anchor 整合性を verify 時の
    # BLOCKING gate へ引き上げ、抽出/リファクタ時に mutation_samples.py の追従を強制する。
    try:
        import importlib as _importlib362
        _ms362 = _importlib362.import_module("mutation_samples")
        _find_spans362 = _importlib362.import_module("mutation_samples_common").find_spans
        _orphans362: list[str] = []
        for _lst362, _lbl362 in ((_ms362.MUTATIONS, "MUTATIONS"), (_ms362.E2E_MUTATIONS, "E2E_MUTATIONS")):
            for _m362 in _lst362:
                _f362 = _m362["file"]
                try:
                    _txt362 = _f362.read_text(encoding="utf-8")
                except OSError:
                    _orphans362.append(f"[{_lbl362}] {_m362['name'][:55]} → file 不在: {_f362}")
                    continue
                if not _find_spans362(_m362, _txt362):
                    _orphans362.append(f"[{_lbl362}] {_m362['name'][:55]} → find-anchor 不在 in {_f362.name}")
        check(
            not _orphans362,
            f"Check 362: all {len(_ms362.MUTATIONS) + len(_ms362.E2E_MUTATIONS)} mutation find-anchors "
            "(MUTATIONS ∪ E2E_MUTATIONS) resolve in their target files",
            f"Check 362: orphaned mutation find-anchor(s) ({len(_orphans362)} 件): {_orphans362[:5]}. "
            "リファクタ/抽出で anchor の対象コードが別 file へ移動/消滅した — mutation_samples.py の該当 "
            "file/find を現行コードへ追従させよ (mutation-probe は CI 非実行ゆえ本 Check が anchor 整合を守る)",
        )
        # 草案の本文 (区切り線の後) を打つ mutation の anchor は行をまたがない (2026-11-15・1c の依頼から一般化):
        #   anchor が改行と字下げを含むと、語を 1 つも変えない詰め直しでも切れる。1c が §6.4 / §16.4 を詰め直したとき
        #   4 件が同時に切れ、草案の PR が止まった。語の並びだけを持たせる。行の配置そのものが的の mutation
        #   (468l の 80 桁・題名の行) だけを名前で除く。冒頭の注記 (区切り線の前) は道具が箇条を作り直すので対象外
        _dr362 = [_p for _p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
                  if "HAS BEEN FROZEN" not in _p.read_text(encoding="utf-8").split("\n", 1)[0]]
        _span362: list[str] = []
        if len(_dr362) == 1:
            _dt362 = _dr362[0].read_text(encoding="utf-8")
            _body362 = _dt362.find("-" * 80)
            for _m362 in _ms362.MUTATIONS:
                if (_m362["file"] == _dr362[0] and "\n" in _m362["find"] and _dt362.find(_m362["find"]) > _body362
                        and not any(_k in _m362["name"] for _k in ("Check 468l", "題名行"))):
                    _span362.append(_m362["name"][:60])
        check(
            not _span362,
            f"Check 362: 草案の本文を打つ mutation の anchor は行をまたがない (対象 {_dr362[0].name if _dr362 else '—'})",
            f"Check 362: 草案の本文を打つ mutation の anchor が改行を含む ({len(_span362)} 件): {_span362[:5]}。"
            "語を変えない詰め直しでも切れるので、1 行に収まる短い句へ向け直せ (2026-11-15 に §6.4 / §16.4 の整形で 4 件が切れた)",
        )
        # 作業中の草案の版の名を "file" に直書きしない形は 479e に一本化した (2026-11-24・fc): ここは 2026-11-15 から DRAFT.txt・
        #   CHANGELIST・逐条の 4 形だけを見ていて、ACD-1.5-CLARITY-TRIAL.md を直書きした 468y の mutation を通していた
    except ImportError as _e362:
        check(False, "", f"Check 362: mutation_samples import failed ({_e362}) — anchor resolution skipped" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 379. mutation_samples E2E_MUTATIONS `test`-field resolution (BLOCKING) ─────
    # E2E_MUTATIONS の各 entry は `test` フィールドを持ち、mutation_probe の --e2e runner がそれを
    # Playwright の `-g` grep パターンとして渡し「mutated バグを捕捉すべき behavior test」を選ぶ。
    # この test 名が typo / rename・削除済だと `playwright -g "<typo>"` が 0 test マッチし、baseline も
    # mutated も「pass」(0 test 実行) になる — つまり その mutation の非 vacuity 検証が silent に無効化し、
    # completeness-critic (安全網の安全網) がその edge を失う。Check 362 は各 mutation の `find` ANCHOR
    # が対象 file に解決することを検証するが、並行する `test`-名参照は未強制で、mutation-probe-e2e は
    # CI 非実行ゆえ typo は手動実行まで silent。本 Check は mutation_samples を import し e2e/*.spec.js の
    # 全 test タイトルを parse して、各 E2E_MUTATIONS の `test` フィールドが実在タイトルの substring で
    # あることを強制する (Check 362 の find-anchor resolution に対する e2e-title twin)。
    try:
        import importlib as _importlib379
        _ms379 = _importlib379.import_module("mutation_samples")
        _titles379 = []
        for _spec379 in sorted((ROOT / "e2e").glob("*.spec.js")):
            _titles379 += _e2e_titles(_spec379.read_text(encoding="utf-8"))
        _unresolved379 = []
        for _m379 in _ms379.E2E_MUTATIONS:
            _t379 = _m379.get("test", "")
            if not _t379 or not any(_t379 in _title379 for _title379 in _titles379):
                _unresolved379.append(f"{_m379['name'][:50]} → test='{_t379}'")
        check(
            bool(_titles379) and not _unresolved379,
            f"Check 379: all {len(_ms379.E2E_MUTATIONS)} E2E_MUTATIONS `test` fields resolve to a real e2e test title ({len(_titles379)} titles)",
            f"Check 379: E2E_MUTATIONS の `test` フィールドが実 e2e test にマッチしない: {_unresolved379[:5]} — "
            "test 名の typo / rename・削除で `playwright -g` が 0 test マッチし mutation の非 vacuity 検証が "
            "silent 無効化する。e2e/*.spec.js の実 test 名へ追従させよ (Check 362 の find-anchor の e2e-title 版)"
            if _titles379 else
            "Check 379: e2e/*.spec.js から test タイトルを parse できない (構造変更の可能性)",
            blocking=True,
        )
    except ImportError as _e379:
        check(False, "", f"Check 379: mutation_samples import failed ({_e379}) — test-field resolution skipped" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 380. mutation_samples no-op guard (`replace` ≠ `find`) (BLOCKING) ──────────
    # MUTATIONS ∪ E2E_MUTATIONS の各 entry は `replace` が `find` と異なる必要がある。find==replace の
    # mutation は no-op で、適用しても何も変わらず gate が GREEN のままゆえ mutation_probe は SURVIVED
    # (偽の coverage gap) と報告するが、verify 時は完全に silent (Check 362 は find anchor 存在のみ、
    # 379 は test-field のみを見る)。no-op mutation は「バグ class を叩いているように見えて何も test して
    # いない」偽カバレッジを silent に提供する。編集ミスで find==replace を残すと容易に混入する
    # (本 Check 導入の契機も Check 379 の self-referential mutation を除去する過程で一時的に find==replace
    # を作った実例)。find != replace を全 entry に強制し、mutation-integrity mesh (362=find anchor 解決 /
    # 379=test-field 解決 / 380=replace が実際に mutate する) を閉じ、dead mutation が completeness-critic
    # を silent に侵食するのを防ぐ。
    try:
        import importlib as _importlib380
        _ms380 = _importlib380.import_module("mutation_samples")
        _noop380 = []
        for _lst380, _lbl380 in ((_ms380.MUTATIONS, "MUTATIONS"), (_ms380.E2E_MUTATIONS, "E2E_MUTATIONS")):
            for _m380 in _lst380:
                if _m380.get("find", "") == _m380.get("replace", "__SENTINEL_NO_REPLACE__"):
                    _noop380.append(f"[{_lbl380}] {_m380['name'][:55]}")
        check(
            not _noop380,
            f"Check 380: all {len(_ms380.MUTATIONS) + len(_ms380.E2E_MUTATIONS)} mutations have replace != find (no no-op / false-coverage mutation)",
            f"Check 380: no-op mutation(s) (find == replace): {_noop380[:5]} — replace が find と同一で "
            "適用しても何も変わらない偽カバレッジ。mutation_probe は SURVIVED と報告するが verify では silent。"
            "replace を find と異なる実 mutation へ修正するか、機能しない mutation なら除去せよ",
        )
    except ImportError as _e380:
        check(False, "", f"Check 380: mutation_samples import failed ({_e380}) — no-op guard skipped" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 397. mutation_samples E2E_MUTATIONS `test`-field UNAMBIGUITY (==1) (BLOCKING) ──
    # mutation_probe --e2e は `test` フィールドを `playwright -g "<field>"` に渡し、substring 一致する
    # 全 test を実行する。field が 2+ title に一致すると複数 test が走り mutation の非 vacuity 帰属が
    # 曖昧化する (意図 test が green のままでも co-match した無関係 test の fail で「caught」と誤報告 /
    # 逆に意図 test の fail が masked され false SURVIVED)。Check 379 は ≥1 (anchor が解決する) を守る
    # が、本 Check は ==1 (anchor が唯一の意図 test を指す) へ tighten し、mutation-integrity mesh
    # (362/379/380) の ambiguous-anchor 面を閉じる。実例: `"unique slugs"` は settings same-name test と
    # resilience colliding-import test の 2 件に一致していた (本 increment で `"same name yields unique
    # slugs"` へ限定)。
    try:
        import importlib as _importlib397
        _ms397 = _importlib397.import_module("mutation_samples")
        # 両記法 (_e2e_titles・379 と共用)。テンプレートは 1 loop = 1 test 扱いが正しい: 実行時は
        # N ルートへ展開されるが本体は同一 assertion で、co-match による帰属曖昧化は起きない。
        _titles397 = []
        for _spec397 in sorted((ROOT / "e2e").glob("*.spec.js")):
            _titles397 += _e2e_titles(_spec397.read_text(encoding="utf-8"))
        _ambiguous397 = []
        for _m397 in _ms397.E2E_MUTATIONS:
            _t397 = _m397.get("test", "")
            _n397 = sum(1 for _ti397 in _titles397 if _t397 and _t397 in _ti397)
            if _n397 != 1:
                _ambiguous397.append(f"{_m397['name'][:45]} → test='{_t397}' matches {_n397} titles")
        check(
            bool(_titles397) and not _ambiguous397,
            f"Check 397: all {len(_ms397.E2E_MUTATIONS)} E2E_MUTATIONS `test` fields match EXACTLY ONE e2e test title (unambiguous -g anchor)",
            f"Check 397: E2E_MUTATIONS の `test` フィールドが一意の test title に解決しない (0 または 2+ 一致): {_ambiguous397[:5]} — "
            "`playwright -g` が複数 test を走らせ mutation の非 vacuity 帰属が曖昧化する (Check 379 は ≥1 のみ強制)。"
            "test フィールドを唯一の意図 test にだけ一致する固有 substring へ限定せよ"
            if _titles397 else
            "Check 397: e2e/*.spec.js から test タイトルを parse できない (構造変更の可能性)",
            blocking=True,
        )
    except ImportError as _e397:
        check(False, "", f"Check 397: mutation_samples import failed ({_e397}) — anchor-unambiguity skipped" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 409. mutation の登録先 (consistency / e2e) の分離 (BLOCKING) ───────────────
    # mutation は 2 系統ある: MUTATIONS (consistency 安全網用・gate = check_repository_consistency.py)
    # と E2E_MUTATIONS (behavior 安全網用・gate = 特定の Playwright test)。**`test` フィールドは
    # e2e 側の識別子**であり、consistency 側に置くと (a) その mutation は e2e probe で一度も走らず
    # behavior 安全網が未検証のまま、(b) consistency probe では対応 Check が無いので SURVIVED として
    # 恒久的に赤くなる。実測 (2026-08-09): consistency probe が 6 件 SURVIVED を報告し、追跡すると
    # behavior mutation が MUTATIONS 側へ誤登録されていた (うち 1 件は log-rotation で archive へ流れ
    # 込んでいた)。同時に旧慣習で Check の OK 文言を `test` に書いた consistency mutation も 10 件見つかり、
    # 現行の意味 (e2e title) と衝突していたため除去した。ゆえに **MUTATIONS 側は `test` キーを持たない**
    # ことを不変とする (E2E 側が持つことは Check 379/397 が別途強制)。
    try:
        import mutation_samples as _ms409
        _bad409 = [m409.get("name", "?")[:60] for m409 in _ms409.MUTATIONS if "test" in m409]
        _missing409 = [m409.get("name", "?")[:60] for m409 in _ms409.E2E_MUTATIONS if "test" not in m409]
        # 409b — 命名規約による登録先の二重防御。consistency mutation は「どの Check を突くか」を name の
        # 先頭 `Check <番号>` で宣言し、behavior mutation は宣言しない (behavior:/a11y:/resilience: 等)。
        # これにより **`test` キーを持たない behavior mutation の誤登録** (409a では検出できず、どこでも
        # 検証されない orphan になる) を静的に捕捉できる。実測 (2026-08-09): 規約適合は consistency
        # 294/295・e2e 115/115 で、唯一の例外は Check 406 を突く正当な mutation の命名漏れだった。
        _naming409 = [m409.get("name", "?")[:60] for m409 in _ms409.MUTATIONS
                      if not re.match(r"^Check \d+", m409.get("name", ""))]
        _naming409e = [m409.get("name", "?")[:60] for m409 in _ms409.E2E_MUTATIONS
                       if re.match(r"^Check \d+", m409.get("name", ""))]
        check(
            not _naming409 and not _naming409e,
            f"Check 409b: mutation の命名が登録先と一致 (consistency は 'Check <番号>' 始まり / e2e はそれ以外)",
            f"Check 409b: 命名と登録先が不一致 — consistency 側で 'Check <番号>' 始まりでない: {_naming409[:5]} / "
            f"e2e 側で 'Check <番号>' 始まり: {_naming409e[:5]}。consistency mutation は突く Check を name で宣言し、"
            "behavior mutation は宣言しない。この規約により `test` キーを持たない behavior mutation の誤登録 "
            "(どこでも検証されない orphan) を静的に捕捉する",
            blocking=True,
        )
        check(
            not _bad409 and not _missing409,
            f"Check 409: mutation の登録先が分離 (MUTATIONS {len(_ms409.MUTATIONS)} 件は test 無し / E2E {len(_ms409.E2E_MUTATIONS)} 件は test 有り)",
            f"Check 409: mutation の登録先が混線している — consistency 側に test を持つ entry: {_bad409[:5]} / "
            f"e2e 側に test を欠く entry: {_missing409[:5]}。`test` は e2e mutation の識別子であり、"
            "consistency 側に置くと e2e probe で一度も走らず behavior 安全網が未検証のまま、"
            "consistency probe では SURVIVED として恒久的に赤くなる (2026-08-09 に 6 件の実害を検出)",
            blocking=True,
        )
    except ImportError as _e409:
        check(False, "", f"Check 409: mutation_samples import 失敗 ({_e409}) — 登録先分離の検証を skip" + " —— 道具が落ちた。例外の元を直す (黙って skip しない・議題 45)", blocking=True)

    # ── 399. mutation-probe の catch 帰属 (BLOCKING) ───────────────────────────────
    # consistency mode の probe は mutation 適用後に gate を走らせるが、適用によりその mutation
    # 自身の find-anchor が対象 file から消えるため Check 362 (anchor 解決) が **必ず** RED になる。
    # exit code だけで caught を判定すると全 mutation が Check 362 の副作用で自動的に caught となり、
    # 「意図した Check が本当に捕捉するか」を一切検証しない vacuous な meta-QA と化す (実証: どの
    # Check も見ない inert prose を対象にした対照 mutation で gate の error は Check 362 の 1 件のみ)。
    _probe399 = ROOT / ".github" / "scripts" / "mutation_probe.py"
    _src399 = _probe399.read_text(encoding="utf-8") if _probe399.exists() else ""
    _marker399 = re.search(r'^ANCHOR_ORPHAN_MARKER\s*=\s*"Check 362:"', _src399, re.M)
    _attrib399 = "caught_by_real_check(" in _src399
    # [2026-09-29] 名指しの帰属も要る: 362 以外の error が出ても、それが**狙った Check ではない**
    # ことがある (全件掃引で 464 / 119b / 402 の 3 件)。named_check_fired() が定義され、かつ
    # 判定分岐で使われていること (定義だけ残して呼ばない形は vacuous)。
    _named399 = "def named_check_fired(" in _src399 and "not named_check_fired(" in _src399
    # 旧 vacuous 判定 (`if run_gate() == 0:`) が残っていないこと。run_gate は tuple を返すため
    # 残存すると常に False = 全件 caught へ静かに戻る (退行の実体をピンポイントで禁止する)。
    _legacy399 = re.search(r"if\s+run_gate\(\)\s*==\s*0\s*:", _src399)
    import doctest as _doctest399
    # import は mutation の登録 (mutation_samples*) まで読むので、登録の import が壊れると traceback で gate 全体が止まり
    # 以降の Check が走らない (2026-12-02・#5755 を結合したとき mutation「登録の import を落とす」が CRASHED)。
    # 議題 45 の型どおり、失敗は Check 399 の RED にして続ける (壊れ方そのものは Check 362 の import の枝が名指す)。
    _import_error399 = ""
    try:
        import mutation_probe as _probe_module399
        _complete399 = _doctest399.testmod(_probe_module399).failed == 0
    except Exception as _error399:  # noqa: BLE001 — import の失敗の種類を問わず fail-soft
        _import_error399 = f" —— mutation_probe.py を import できない ({type(_error399).__name__})。登録の import の壊れは Check 362 が名指す"
        _complete399 = False
    check(
        bool(_src399) and bool(_marker399) and _attrib399 and _named399 and not _legacy399 and _complete399,
        "Check 399: mutation-probe の catch 判定が Check 362 (anchor orphan) を除外して帰属する",
        "Check 399: mutation_probe.py の consistency mode が catch を Check 362 以外の error で "
        "帰属していない (ANCHOR_ORPHAN_MARKER 定数 / caught_by_real_check() のいずれかが欠落、または "
        "旧判定 `if run_gate() == 0:` が残存、または名指し帰属 named_check_fired() が未使用、または検査完了判定の対照が失敗)。mutation 適用は必ず自身の find-anchor を消して Check 362 "
        "を RED にするため、exit code だけの判定では全 mutation が自動的に caught になり probe が "
        "「意図した Check が捕捉するか」を検証しない vacuous な meta-QA へ退行する" + _import_error399,
    )

    # ADVISORY の枝を名指す mutation の印 (2026-12-05・ADVISORY): 名前の Check の枝の札 (「Check 508 (冊の宣言・ADVISORY)」) が ADVISORY を
    #   名乗るのに "advisory": True が無いと、probe は BLOCKING の RED を待ち、warning が鳴っても SURVIVED と数える (週次 run 47460580378 の
    #   shard 5/8)。印の有る逆向き (札に ADVISORY が無い・warning で数える 464b など) は正しいことがあるので見ない
    try:
        from mutation_samples import MUTATIONS as _mut399a
    except Exception:  # noqa: BLE001 — import の壊れは上と同じく Check 362 が名指す
        _mut399a = []
    _miss399a = [x["name"][:80] for x in _mut399a
                 if re.match(r"Check \d+[a-z]*\s*\([^)]*ADVISORY[^)]*\)", x["name"]) and not x.get("advisory")]
    check(not _miss399a, f"Check 399 (ADVISORY の印・ADVISORY): ADVISORY の枝を名指す mutation はどれも advisory の印を持つ",
          f"Check 399 (ADVISORY の印・ADVISORY): ADVISORY の枝を名指すのに advisory の印が無い mutation: {_miss399a[:4]}。"
          "\"advisory\": True を足す (無いと probe は warning を数えず SURVIVED にする)", blocking=False)

    # ── 420. E2E_MUTATIONS の find が対象 file 内で一意 (probe が的を外さない) ──────────
    # mutation_probe は replace(find, replace, 1) = 先頭 1 件しか置換しない。behavior mutation は
    # 「テストが通る実行経路」に当てる必要があるため、find が複数箇所にマッチすると別の場所が
    # 壊れて silent SURVIVED になる (2026-08-10 に週次 probe が実際に検出)。
    # consistency 側は file 全体を走査する Check が受けるので非一意でも害が無く、対象外。
    _dupe420 = []
    _n_e2e420 = 0
    try:
        import importlib as _importlib420
        import sys as _sys420
        if str(ROOT / ".github" / "scripts") not in _sys420.path:
            _sys420.path.insert(0, str(ROOT / ".github" / "scripts"))
        _ms420 = _importlib420.import_module("mutation_samples")
        _fs420 = _importlib420.import_module("mutation_samples_common").find_spans
        _n_e2e420 = len(_ms420.E2E_MUTATIONS)
        for _mu420 in _ms420.E2E_MUTATIONS:
            _f420 = _mu420["file"]
            if not _f420.exists():
                continue  # anchor 不在は Check 362 の管轄
            _n420 = _f420.read_text(encoding="utf-8", errors="replace").count(_mu420["find"])
            if _n420 > 1:
                _dupe420.append(f"{_f420.name}: x{_n420} ({_mu420['name'][:50]}…)")
        # [2026-11-08] consistency 側も見る。「file 全体を走査する Check が受けるので非一意でも害が無い」は
        #   節を限って見る Check (463 は §B.0 の送る部分だけを見る) には成り立たない。§A と §B.0 に
        #   同じ 3 行がある file で、先頭の出現 (§A) を壊した mutation が生き残った (実測)。
        #   非一意の find は、先頭の出現が狙いだと確かめた印 `first_occurrence` を持たねばならない。
        for _mu420 in _ms420.MUTATIONS:
            _f420 = _mu420["file"]
            if _mu420.get("first_occurrence") or not _f420.exists():
                continue
            _n420 = len(_fs420(_mu420, _f420.read_text(encoding="utf-8", errors="replace")))
            if _n420 > 1:
                _dupe420.append(f"{_f420.name}: x{_n420} ({_mu420['name'][:50]}…) [consistency・first_occurrence の印が無い]")
    except Exception as _e420:
        _dupe420.append(f"mutation_samples を import できない: {_e420}")
    check(
        not _dupe420,
        f"Check 420: mutation の find が対象 file 内で一意 (E2E {_n_e2e420} 件。consistency 側は非一意なら first_occurrence の印を持つ)",
        ("Check 420: find が対象 file 内で複数箇所にマッチする mutation がある: "
         + "; ".join(_dupe420[:5])
         + " — mutation_probe は replace(find, replace, 1) で **先頭 1 件しか置換しない**ため、"
           "テストが通る経路とは別の場所が壊れて silent SURVIVED になる。"
           "周辺コード (直前の行・class 属性など) を find に含めて一意に anchor せよ"),
        blocking=True,
    )

    # ── 430. mutation 登録が連結済みリストへ届いているか (BLOCKING) ──────────────────
    # `MUTATIONS = ARCHIVE + ARCHIVE2 + _TAIL` は **新しいリストを作る**ので、この代入より後に
    # 書いた `_MUTATIONS_TAIL.append(...)` は反映されない = 登録したつもりの mutation が probe に
    # 一度も乗らない。実測 (2026-08-18) で Check 427/428/142b/142c の 4 件がこの状態だった。
    # probe は自分が回した分について正しく "All N caught" と言うため **欠落は無音**で、
    # Check 362/379/380 も連結後のリストしか見ないので検査対象にすら入らない。
    try:
        import importlib as _importlib430
        _ms430 = _importlib430.import_module("mutation_samples")
        # 構成要素は **連結式から導出**する。ハードコードすると archive を 1 つ増やしただけで
        # この Check 自身が drift する (2026-08-20: archive3 を足した瞬間に実際に誤検出した)。
        _src430 = (ROOT / ".github" / "scripts" / "mutation_samples.py").read_text(encoding="utf-8")
        _pairs430 = []
        for _name430 in ("MUTATIONS", "E2E_MUTATIONS"):
            _m430 = re.search(r"^" + _name430 + r"\s*=\s*([^\n]+)$", _src430, re.M)
            if not _m430:
                continue
            _parts430 = [t.strip() for t in _m430.group(1).split("+")]
            _sum430 = sum(len(getattr(_ms430, t)) for t in _parts430 if hasattr(_ms430, t))
            _pairs430.append((_name430, getattr(_ms430, _name430), _sum430))
        _lost430 = [f"{n}: 連結済み {len(v)} 件 < 構成要素の合計 {e} 件 (差 {e - len(v)})"
                    for n, v, e in _pairs430 if len(v) != e]
        check(
            not _lost430,
            f"Check 430: mutation の登録が連結済みリストへ届いている "
            f"(MUTATIONS={len(_ms430.MUTATIONS)} / E2E_MUTATIONS={len(_ms430.E2E_MUTATIONS)})",
            (f"Check 430: 登録したのに probe に乗らない mutation がある: {_lost430} — "
             "`MUTATIONS = ARCHIVE + ARCHIVE2 + _TAIL` はリストを新規作成するため、"
             "**その代入行より後の `_TAIL.append(...)` は反映されない**。entry を "
             "`_MUTATIONS_TAIL = [...]` / `_E2E_TAIL = [...]` のリテラル内へ移すこと "
             "(rotate_mutation_samples.py もリテラルを前提に分割する)"),
            blocking=True,
        )
    except Exception as _e430:
        check(False, "Check 430: mutation_samples import",
              f"Check 430: mutation_samples を import できない ({_e430}) — 登録経路を検証できない",
              blocking=True)

    # ── 479. 名指しする mutation が無い Check を増やさない (BLOCKING ratchet) ────────────
    # probe は mutation 名の "Check N" で帰属を判定する (named_check_fired・2026-09-29)。
    # 名指し 0 件の Check は週次 probe に一度も検証されない。既存分は下の範囲に凍結した
    # (2026-09-29 実測 138 件から、同日に mutation を足した 473 / 478 を除く)。
    # **この一覧は「免除の理由がある」ではなく「測った時点で未検証だった」の記録である。**
    # 構造上 mutation を登録できないと分かったもの (2026-09-29 に確かめた): 430 = 対象が
    # mutation_samples.py 自身 (自己参照 trap・find が自 entry に先に当たる) / 477 = 対象が rounds/ か凍結テキスト。
    # (442 は binary 面だが、442d が LICENSE 側を動かす mutation を持つので 2026-11-06 に一覧から外れた)
    # **2026-11-01 に 109 → 33 件へ縮めた後の残りを、付けられない理由で分けた** (理由の無いものは残っていない):
    #   - 対象が binary (probe は text 置換): 81 / 82
    #   - file の存在・配置を見る (text 置換では file を作れも消せもしない): 30 / 37 / 42 / 96 / 99 / 108 / 122 / 190 / 191
    #   - WARNING 級 (probe の帰属は `::error::Check N` を探すので原理的に検証できない): 34 / 36 / 52 / 60
    #   - mutation データ自身を検査する (自己参照 trap): 362 / 379 / 380 / 397 / 430
    #   - 判定語が file 内に複数あり単一置換では消えない: 14 / 15 / 16 / 41 / 48 / 55 / 87 / 89 / 92
    #   - helper を改名すると import 行が先に ImportError で止まる (明確で帰属できるが 74 には届かない): 74
    #   - 権限設定 (.claude/settings.json) を書き換える mutation は保護を迂回する形になるので作らない: 76
    #   - 対象が凍結テキスト / rounds/: 477
    #   (56 / 387 / 389 は同日に付けた。56 は main.js のコメントで満たされうる形だったので、コメントを除いて探す形へ直した)
    # 2026-11-30 (d7): 41・48・55・16・477 に名指す mutation を足して外した (41・55・16 は注釈や定義で満たされていたのを直した上で)。
    #   残る 27 件に試しの mutation を当てて測った理由 (次の人が当て直さないため・試しは手元で回して戻した):
    #     (ADVISORY の 34・36・52・60 は 2026-11-30 に probe が warning で帰属できるようにして mutation を足し、外した)
    #     file の在否・作成 (probe は find/replace だけ) 30・42・96・99・190・191 (42・99・190・191 は試しで caught)
    #     git ls-files を読む (未 add の file は見えない) 37・108・122
    #     import の段で先に落ちる ...................... 74 (consistency が csp_sri_hash ほかを import する —— 74 の前に traceback)
    #     語の在否を複数の file / 全出現で見る ........ 14・15 (AIO 層の llms-full.txt を含む・当てていない)・89 (first-only の置換では消えない・replace-all の試しで caught)
    #     AI が触らない面 ............................. 76 (.claude/settings.json)・81・82 (binary の metadata)・87・92 (CLAUDE.md)
    #     mutation の登録そのものを読む (自己参照) ..... 379・380・397・430 (362 は議題 45 で import の失敗の枝に名指す mutation を足して外した)
    _BASE479 = ("14-15,30,37,42,74,76,81-82,87,89,"
                "92,96,99,108,122,190-191,379-380,397,430")
    _base479 = set()
    for _tok479 in _BASE479.split(","):
        _a479, _, _b479 = _tok479.partition("-")
        _base479.update(range(int(_a479), int(_b479 or _a479) + 1))
    try:
        import importlib as _il479, sys as _sys479
        if str(ROOT / ".github" / "scripts") not in _sys479.path:
            _sys479.path.insert(0, str(ROOT / ".github" / "scripts"))
        _ms479 = _il479.import_module("mutation_samples")
        _named479 = {int(_mm.group(1)) for _x in _ms479.MUTATIONS
                     for _mm in [re.search(r"Check (\d+)", _x["name"])] if _mm}
        _impl479 = set()
        for _cf479 in sorted((ROOT / ".github" / "scripts").glob("checks_*.py")) + [
                ROOT / ".github" / "scripts" / "check_repository_consistency.py"]:
            for _mh479 in re.finditer(r"^\s*#\s*──\s*(\d+)[a-z]?[.(\s]",
                                      _cf479.read_text(encoding="utf-8"), re.M):
                _impl479.add(int(_mh479.group(1)))
        _new479 = sorted(_impl479 - _named479 - _base479)
        check(
            bool(_impl479) and not _new479,
            f"Check 479: 名指しする mutation が無い Check は既存の {len(_base479 & _impl479 - _named479)} 件だけ "
            f"(新規 0 件・実装 {len(_impl479)} 件)",
            (f"Check 479: 名指しする mutation が 1 件も無い Check がある: {_new479}。"
             "週次 probe は mutation 名の \"Check N\" で帰属を判定するので、名指し 0 件の Check は"
             "**一度も検証されない**。その Check を壊す mutation を mutation_samples.py に足し、"
             "名指しどおり RED になることを確かめよ (帰属は named_check_fired が強制する)"),
            blocking=True,
        )
        _stale479 = sorted(_base479 & _named479)
        check(
            not _stale479,
            "Check 479 (ADVISORY): 既存の未検証リストに、もう mutation を持つ Check は残っていない",
            (f"Check 479 (ADVISORY): 既存の未検証リストの {_stale479} には mutation が付いた。"
             "`_BASE479` から外してリストを縮めよ (減る向きの ratchet)"),
            blocking=False,
        )
    except Exception as _e479:
        check(False, "Check 479: mutation_samples import",
              f"Check 479: 検証できない ({_e479})", blocking=True)
    # 479b — 失敗文言が番号を持つこと。番号が無いと、その Check を名指しする mutation は
    # probe で必ず MISATTRIBUTED になり、上の ratchet を縮める手段が構造的に無くなる。
    # 空文字 (成立時だけ呼ぶ OK 専用の check) は対象外。
    import ast as _ast479
    _unnum479 = []
    for _cf479b in sorted((ROOT / ".github" / "scripts").glob("checks_*.py")) + [
            ROOT / ".github" / "scripts" / "check_repository_consistency.py"]:
        _s479b = _cf479b.read_text(encoding="utf-8")
        _hdr479b = [(_i + 1, int(_m.group(1))) for _i, _l in enumerate(_s479b.split("\n"))
                    for _m in [re.match(r"\s*#\s*──\s*(\d+)[a-z]?[.(\s]", _l)] if _m]
        for _nd479b in _ast479.walk(_ast479.parse(_s479b)):
            if not (isinstance(_nd479b, _ast479.Call) and getattr(_nd479b.func, "id", None) == "check"
                    and len(_nd479b.args) >= 3):
                continue
            _sec479b = None
            for _ln479b, _n479b in _hdr479b:
                if _ln479b <= _nd479b.lineno:
                    _sec479b = _n479b
            _seg479b = _ast479.get_source_segment(_s479b, _nd479b.args[2]) or ""
            if _sec479b is None or _seg479b in ('""', "''"):
                continue
            # 枝番は英字 2 字まで (468nb・468ab —— 468 の 1 字の枝は a〜z を使い切った・2026-11-16)
            if not re.search(r"Check %d[a-z]{0,2}\b" % _sec479b, _seg479b):
                _unnum479.append(f"{_cf479b.name}:{_nd479b.lineno} (Check {_sec479b})")
    check(
        not _unnum479,
        "Check 479b: 全 check() の失敗文言が自分の番号を持つ (probe が帰属できる)",
        (f"Check 479b: 失敗文言に番号 `Check N` が無い check() がある: {_unnum479[:8]}。"
         "probe の帰属判定は `::error::Check N` を探すので、この Check を名指しする mutation は "
         "必ず MISATTRIBUTED になる。失敗文言の先頭に `Check N: ` を付けよ"),
        blocking=True,
    )

    # 479c — face を多く持つ Check は、face ごとに名指しする mutation を持つ (2026-11-03)。
    # Check 460 は 23 面を 1 つの Check に持つ。479 は「Check 番号ごとに 1 件」しか求めないので、
    # 2026-11-03 の実測では 14 面に face を名指しする mutation が無く、AUDIT-LEDGER の「壊して
    # 確かめた」は 09-14 に手で確かめた 18 面で止まっていた (以後に足した面は週次 probe の外)。
    # face は 469 (a) と同じ解析で導出し、probe は "Check 460 (x)" を face のラベルで帰属する。
    # 469 も同じ形 (3 面・自分でラベルを出す)。face は 469 の区間内のコメントから導出する
    # (同じ module の 474 / 475 を拾わないため)。
    _sc479c = ROOT / ".github" / "scripts"
    _src_sr479c = (_sc479c / "checks_license_self_reporting.py")
    _src_rs479c = (_sc479c / "checks_license_register_structure.py")
    _t_rs479c = _src_rs479c.read_text(encoding="utf-8") if _src_rs479c.exists() else ""
    _sec469c = re.search(r"# ── 469\..*?(?=# ── \d)", _t_rs479c, re.S)
    _faces479c = {
        "460": (set(re.findall(r"^\s{8}# \(([a-z])\)", _src_sr479c.read_text(encoding="utf-8"), re.M))
                if _src_sr479c.exists() else set()),
        "469": set(re.findall(r"^\s{4}# \(([a-z])\)", _sec469c.group(0), re.M)) if _sec469c else set(),
        # 471 (2026-11-04): 10 面。face コメントの字下げが 16 / 8 桁で混ざるので字下げは問わない。
        "471": (set(re.findall(r"^\s+# \(([a-z])\)", (_sc479c / "checks_license_references.py")
                               .read_text(encoding="utf-8"), re.M))
                if (_sc479c / "checks_license_references.py").exists() else set()),
    }
    try:
        import importlib as _il479c
        _ms479c = _il479c.import_module("mutation_samples").MUTATIONS
    except Exception as _e479c:
        _ms479c = []
        warnings.append(f"Check 479c: mutation_samples を読めない ({_e479c})")
    _miss479c = {}
    for _n479c, _fs479c in _faces479c.items():
        _nf = {_mm.group(1) for _x in _ms479c
               for _mm in [re.match(r"Check " + _n479c + r" \(([a-z])\)", _x["name"])] if _mm}
        if _fs479c - _nf:
            _miss479c[_n479c] = sorted(_fs479c - _nf)
    check(
        len(_faces479c["460"]) >= 20 and len(_faces479c["469"]) >= 3 and len(_faces479c["471"]) >= 10
        and not _miss479c,
        f"Check 479c: Check 460 の {len(_faces479c['460'])} 面 / 469 の {len(_faces479c['469'])} 面 / "
        f"471 の {len(_faces479c['471'])} 面すべてに "
        "face を名指しする mutation がある",
        (f"Check 479c: face を名指しする mutation が無い面: {_miss479c} "
         f"(導出した面 460={len(_faces479c['460'])} / 469={len(_faces479c['469'])} / 471={len(_faces479c['471'])})。"
         "週次 probe はその面を"
         "一度も壊して確かめない。\"Check N (x): …\" と名乗る mutation を足し、そのラベルだけが出ることを確かめよ"),
        blocking=True,
    )

    # 479f — 作業版の冊に的を置く mutation が、確定での行き先 (退役か生き残り) を表に持つ (2026-12-25・ADVISORY)
    try:
        import rehearse_version_freeze as _rvf479f
        from mutation_samples_common import CURRENT_DRAFT_VER as _v479f
        import mutation_samples as _ms479f
        _un479f = _rvf479f.unclassified_draft_mutations(_ms479f.MUTATIONS, ROOT, _v479f)
        check(
            not _un479f,
            f"Check 479f: ACD-{_v479f} の冊に的を置く mutation は、どれも確定での行き先 (退役か生き残り) を表に持つ",
            f"Check 479f (ADVISORY): 確定での行き先の表に無い mutation: {_un479f[:5]} —— 確定でその冊が次の版の空の冊に替わるなら "
            "rehearse_version_freeze.retired_table へ、的が残るなら survives_table へ足す (足さないと確定の予行が止まる)",
            blocking=False,
        )
    except (ImportError, ValueError) as _e479f:
        check(False, "", f"Check 479f (ADVISORY): 照らせない ({_e479f})", blocking=False)

    # 479d — 下位部 (Check 内の "Check Nx" ラベル) を名指す mutation が無いものを増やさない (ratchet)。
    # probe は "Check Nx" と名乗る mutation を Nx のラベルで帰属する (2026-11-04)。測ると下位部 96 個の
    # うち名指す mutation を持つのは 36 個で、142b の mutation は片方の paths ブロックしか消さず
    # 142c が拾っていた (名乗った 142b を一度も検証していなかった)。既存分は下に凍結する。
    # 凍結の内訳 (2026-11-04・59 → 27・すべてに理由がある):
    #   - 判定語が file 内に複数あり単一置換では消えない: 40c / 102a / 102b / 102c / 102d / 102e / 102f / 123a
    #   - 対象が凍結テキスト (477 と同じ扱い): 441f / 441g / 445a / 445b / 445c / 445d / 445e / 451a / 451b / 451d
    #   - 対象が binary (probe は text 置換): 442a / 442b / 442c
    #   - file の存在・配置を見る (text 置換では作れも消せもしない): 42a / 42b / 50a / 50c
    #   - mutation データ / FROZEN.md の守り自身を見る (自己参照): 409b / 453b
    _BASE479D = ("40c,102a,102b,102c,102d,102e,102f,441f,445a,445b,445c,445d,445e,451a,451b,451d,"
                 "442a,442b,442c,42a,42b,50a,50c,409b,453b")
    _base479d = set(_BASE479D.split(","))
    _sub479d = set()
    for _cf479d in sorted((ROOT / ".github" / "scripts").glob("checks_*.py")) + [
            ROOT / ".github" / "scripts" / "check_repository_consistency.py"]:
        for _sec479d in re.finditer(r"^\s*# ── (\d+)\..*?(?=^\s*# ── \d|\Z)",
                                    _cf479d.read_text(encoding="utf-8"), re.S | re.M):
            _sub479d |= {_sec479d.group(1) + _x for _x in
                         re.findall(r"Check " + _sec479d.group(1) + r"([a-z])\b", _sec479d.group(0))}
    _named479d = {_mm.group(1) + _mm.group(2) for _x in _ms479c
                  for _mm in [re.match(r"Check (\d+)([a-z])\b", _x["name"])] if _mm}
    _new479d = sorted(_sub479d - _named479d - _base479d)
    check(
        len(_sub479d) >= 90 and not _new479d,
        f"Check 479d: 下位部 {len(_sub479d)} 個のうち名指す mutation が無いのは既存の "
        f"{len(_base479d & _sub479d - _named479d)} 個だけ (新規 0)",
        (f"Check 479d: 名指す mutation が無い下位部がある: {_new479d}。\"Check Nx: …\" と名乗る mutation を"
         "足し、Nx のラベルが Check N の誤りに出ることを確かめよ (下位部の名前を失敗文言に入れること)"),
        blocking=True,
    )
    _stale479d = sorted(_base479d & _named479d)
    check(
        not _stale479d,
        "Check 479d (ADVISORY): 凍結した未被覆の下位部に、もう mutation を持つものは残っていない",
        f"Check 479d (ADVISORY): {_stale479d} には mutation が付いた。`_BASE479D` から外して縮めよ",
        blocking=False,
    )

    # 479e — mutation の "file": が作業中の版の名を直書きしない (docstring の 479e)
    from mutation_samples_common import CURRENT_DRAFT_VER as _cur479e
    _lit479e = re.compile(r'^\s*"file":.*ACD-' + re.escape(_cur479e) + r'[-.]')
    _hit479e = [f"{_f.name}:{_n}" for _f in sorted((ROOT / ".github" / "scripts").glob("mutation_samples*.py"))
                for _n, _l in enumerate(_f.read_text(encoding="utf-8").splitlines(), 1) if _lit479e.search(_l)]
    check(
        _cur479e != "0.0" and not _hit479e,
        f"Check 479e: mutation の \"file\": は作業中の版 ACD-{_cur479e} の名を直書きしない (導く形)",
        (f"Check 479e: mutation の \"file\": が作業中の版の名 ACD-{_cur479e} を直書きしている: {_hit479e}。"
         "f\"ACD-{CURRENT_DRAFT_VER}-…\" か CURRENT_DRAFT で導け (確定の日に find が残ったまま的を外す)"
         if _cur479e != "0.0" else "Check 479e: 作業中の版を導けない (mutation_samples_common の CURRENT_DRAFT_VER が 0.0)"),
        blocking=True,
    )

    # ── 480. mutation データの dict literal に重複 key が無い (BLOCKING) ──────────────────
    # 衝突解消で 2 つの entry が 1 つの dict に融合すると、重複 key は後勝ちで黙って上書きされ、
    # 片方の mutation が消える (2026-11-01 実測)。構文は正しく、他の mutation-integrity Check は
    # 「在る entry」しか見ないので検出できない。
    _dup480 = []
    for _mf480 in sorted((ROOT / ".github" / "scripts").glob("mutation_samples*.py")):
        _src480 = _mf480.read_text(encoding="utf-8")
        for _nd480 in _ast479.walk(_ast479.parse(_src480)):
            if not isinstance(_nd480, _ast479.Dict):
                continue
            _keys480 = [_k.value for _k in _nd480.keys
                        if isinstance(_k, _ast479.Constant) and isinstance(_k.value, str)]
            _rep480 = sorted({_k for _k in _keys480 if _keys480.count(_k) > 1})
            if _rep480:
                _dup480.append(f"{_mf480.name}:{_nd480.lineno} {_rep480}")
    check(
        not _dup480,
        "Check 480: mutation データの dict literal に重複 key が無い (entry の融合で mutation が消えていない)",
        (f"Check 480: 重複 key を持つ dict literal がある: {_dup480[:8]}。"
         "Python は重複 key を黙って後勝ちで上書きするので、**片方の mutation が import 時に消えている**。"
         "衝突解消で 2 つの append ブロックが 1 つに融合していないか確かめ、閉じ括弧と開き括弧を戻せ"),
        blocking=True,
    )

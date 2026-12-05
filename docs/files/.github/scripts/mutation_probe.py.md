---
file: .github/scripts/mutation_probe.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-03
canonical-ref: .github/scripts/check_repository_consistency.py (gate) / package.json (mutation-probe)
---

# .github/scripts/mutation_probe.py

## What

安全網 (consistency Check + e2e) が回帰を本当に捕捉するかを再現検証する on-demand meta-QA ツール (completeness critic)。過去に修正した実 bug class を表す curated mutation を 1 つずつソースへ適用し、対応する gate (`check_repository_consistency.py`) が RED になる (=捕捉する) ことを確認して即復元する。`npm run mutation-probe` から起動。CI gate ではない。

## Why

このリポジトリの価値は「機械強制された品質の安全網」そのもの。その安全網が劣化していないか (mutation が SURVIVE する穴が無いか) を機械的・再現的に確認する手段が必要。Check/e2e は守るが「守りが効いているか」自体は別途検証すべき (protect the protector)。手動 mutation 検証 (route 破壊→e2e 捕捉 等) を curated set として固定し再現可能化する。

## How (usage)

```
npm run mutation-probe  →  python3 .github/scripts/mutation_probe.py
  1. baseline gate が GREEN か確認 (RED なら中止)
  2. 各 mutation: find-anchor 存在を assert → 適用 → gate 実行 → 即復元 (try/finally)
       caught   = gate が RED になり、**かつ名前が名指す Check が発火した** ✓
                  (`named_check_fired`・2026-09-29。名前が "Check N (x)" と face まで名指すなら、
                   その face のラベル "(x)" が Check N の誤りに出ること・2026-11-03。
                   "Check Nx" と下位部まで名指すなら、Nx が Check N の誤りに出ること・2026-11-04)
       MISATTRIBUTED = RED だが名指しした Check / face ではない層が拾った → 失敗として数える
                  (行数の Check 424 のような無関係な副作用が、検証を代行して穴を隠すため)
       SURVIVED = gate が GREEN のまま (カバレッジの穴) → exit 1
       DRIFT    = find-anchor が現行ソースに無い (probe 自身が要更新) → exit 1
  (consistency 側は 2026-11-04 から、まず名指した Check の module だけで gate を走らせ、捕捉されなければ
   gate 全体で走らせ直す —— probe_scope.py。1 件 10.3 秒 → 0.3 秒・判定は不変)
  3. 全実行後に gate が GREEN へ戻ることを確認 (ファイル汚れ残り検出)
```

現行の件数はここに書かない（足すたびに古くなる）。`python3 -c "import sys; sys.path.insert(0,'.github/scripts'); import mutation_samples as m; print(len(m.MUTATIONS), len(m.E2E_MUTATIONS))"` で数える。

## Change impact

- 新しい bug class を Check で systematize したら、その class の mutation を MUTATIONS へ追加するのが理想 (安全網の自己検証範囲を増やす)
- 対象ソースの find-anchor がリファクタで変わると DRIFT 報告される → mutation の find/replace を更新

## Constraints

- **Python 3.10+ guard** 必須 (Check 104。npm から呼ばれる .github/scripts/*.py の規律)
- **非 vacuous**: 各 mutation は適用前に find-anchor 存在を assert (no-op で偽 "caught" を防ぐ)
- **複数文字の下位 Check にも帰属する**（2026-12-01）。`Check 468ab` を名指す mutation を「名指し無し」と扱わない。登録済みの草案 §9.2 の mutation は、旧実装では語数・幅の error だけで caught になった。`468ab` の代わりに別の Check だけが発火したら MISATTRIBUTED とし、ADVISORY の番号解析も同じ粒度にする。
- **安全性**: try/finally で必ず復元 + 全実行後の gate GREEN 確認
- **baseline・復元確認・全体への fallback は全 Check を走らせる**（2026-12-01）。親の `CHECK_ONLY_MODULE` を子へ持ち越さず、module を絞るのは `run_gate(only)` が明示された呼出しだけとする。別の面に在る実行前からの ACD の不整合を、内部の高速化用の環境変数で検査から外さない。
- **安全性**: 通常の例外は try/finally で復元し、全実行後に gate GREEN を確認する。SIGTERM / SIGINT は下の中断経路で処理する。SIGKILL や電源断には Python の復元処理が実行される保証が無い。
- **Check 10**: py 構文妥当 / **Check 108**: docs/files mirror bijection (本ファイルがその mirror)
- **e2e 子プロセスへ渡す env は 2 つ**（どちらも `probe_env` で明示・**Check 416 (d)** が (2) を機械強制）
  1. `MUTATION_PROBE=1` — service worker を block する。sw.js の SWR キャッシュが「壊す前」の旧 JS を
     配信すると mutated コードが masking され **false SURVIVED** になる。
  2. `E2E_HERMETIC=1` — localhost 以外への DNS を即 NOTFOUND にする。外部 CDN
     (KARTE / Google Fonts) の一時的な失敗で test が落ちると、probe はそれを
     「mutation を捕捉した」と報告する ＝ **false CAUGHT**。**probe では通常の CI より重要**で、
     安全網の自己検証そのものが嘘をつくうえ、週次実行ゆえ誰も rerun せず気付けない。
     hermetic 下でも mutated が確実に FAIL することは 3 件で実測済（clean は全 PASS のまま）。

  この 2 つは**対になっている**: 前者は「捕捉すべきものを見逃す」方向、後者は「捕捉していないのに
  捕捉したと言う」方向の誤りを塞ぐ。片方だけでは probe の結論は信用できない。

## Audience-specific notes

### For AI agents
- 役割タグ: `meta-qa`, `mutation-testing`, `completeness-critic`, `on-demand`
- CI gate ではない。安全網の劣化検知に手動/定期で走らせる

### For human engineers (新卒レベル)
- mutation testing = わざとバグを入れてテストが気づくか試す手法。気づかなければテストの穴

### For third parties
- machine-enforced quality net を「mutation で自己検証する」meta-QA の実装例

## 完了した検査への帰属

名指した ERROR / warning が途中で出ても、その後の例外・強制終了・完了表示の欠落は CRASHED として扱う。基準線と復元確認は全体の成功表示を必要とし、部分検査の成功を代用しない。失敗表示のエラー件数と annotation 数も照合する。構造上の成功・失敗・中断の対照は Check 399 の doctest で保つ。

## 検証範囲の明示

基準線・全体での取り直し・復元確認で `run_gate()` が環境を作る際、親プロセスに残った `CHECK_ONLY_MODULE` を必ず取り除く。対象を明示した `run_gate(only=…)` だけが絞込みを指定する。親の環境自体は書き換えない。
## 中断と復元の順序

CLI 実行中の SIGTERM / SIGINT は中断要求として記録する。signal handler で例外を投げて復元の書込み自体を中断しない。検査の待機点で子プロセスを止め、その後に既存の finally が現在の mutation を戻す。consistency と e2e の両方に同じ処理を使い、連続した signal でも cleanup を途中で打ち切らない。

Linux の CI / ローカル実行では `/proc` の親子関係と開始時刻から既存の子孫を記録し、Playwright のように別の process group へ移る子孫も停止対象にする。開始時刻は PID の再利用を避ける照合に使う。1 秒の終了猶予の後も生きている捕捉済みの子孫は強制終了し、検査の出力を回収してから復元へ進む。POSIX の子 command は専用 process group に置く。TERM handler が直前に新しい孫を生成して孤児化させる競合など、探索前に親子関係が失われた任意の子孫まで全て止める保証ではない。

中断は `INTERRUPTED` と表示し、SIGINT は 130、SIGTERM は 143 で終了する。捕捉成功の件数や `Net is healthy` の結論には加えない。これは中断した検査を完了扱いにするものではない。SIGKILL / 電源断からの復旧や、検査外で独立して起動されたプロセスの管理は対象外。

Check 489 から `mutation_interrupt_selftest.py --self-test` を実行する。実 runner を一時 repository へ写し、正常実行、両 signal、連続中断、baseline 中断について、復元・子孫停止・停止より先に復元しないこと・終了コード・結論を確認する。実 repository や凍結資料へ mutation を当てない。

**2026-12-05（前提 premise・STALE）**: mutation の entry に `"premise": <callable>`（`mutation_samples_common.no_section_numbered("98")` ほか）を書けば、probe は当てる前にその前提を確かめ、崩れていれば当てずに `STALE` と名指して止める（rc=1・黙って SURVIVED と数えない）。「存在しない番号を足す」型の mutation は、試作の冊や記録の冊の節が伸びると足した番号が実在の節へ解決し、Check が鈍っていなくても SURVIVED に見える（471 (e) の §42 が試作の冊の「## 42.」で解決した・統合の提案）。

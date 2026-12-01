---
file: .github/scripts/checks_ci_verify.py
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / docs/incident-artifacts/decision-v80-phase4-bloat-reduction-1000-line-threshold.md (C-first split protocol) / docs/incident-artifacts/improvement-notes-claude-v80-phase4-checkpy-split-track-full-handoff.md
---

# .github/scripts/checks_ci_verify.py

## What

`check_repository_consistency.py` 分割トラックの 27 個目の split module。CI 検証チェーンの配線を守る Check **345 / 346 / 347 / 437 / 486 / 487 / 488 / 489** を内包し（当初は連続クラスタ 345-347。437 / 486 / 487 / 488 は同じテーマで後から加わった）、`run(ctx)` で monolith から呼ばれる。

- 345(package.json verify が全 4 検証層を連結) / 346(CI workflow が consistency guard 自体を実行) / 347(CI behavior e2e gate が実行され BLOCKING・347b で ADVISORY screenshot の失敗を表に出す) / 437(install の step timeout が単一ソースで mirror doc と一致) / 486(CI の presence 型 advisory `grep -q X F || echo ::warning` がいまの tree で一致する ―― 対象が移ると毎回鳴り続ける形で壊れるため) / 487(bot が commit するファイルを STATUS 生成器が読むなら、その bot が STATUS.md を同じ commit で再生成する) / 488(すべての workflow job が timeout-minutes を持つ)。 / 489(版確定日に手で回す道具が今の tree で動く・`.github/scripts/*.py` 全件の構文)

## Why

owner 合意 C-first の check.py 段階分割（**Phase 30**）。345-347 は「CI verification-chain wiring」テーマの **連続 self-contained クラスタ**。各 Check は package.json / CI workflow YAML を自前で読み global content 依存なし。annotation+def-aware free-var 分析で外部依存ゼロ確認。global→nonlocal 変換 0 箇所。**NOTE: 隣接の 344（style.css @layer・style glob）/ 348（`_has_pr_main_trigger348` gap）は残置。**

## How

- Check 489 は `archive_census.py` を隔離した合成2通のcacheで11回実行する。Subjectの大小文字・コロン前後の空白・折り返しで返信を落として率を膨らませないことと、`X-Subject`/本文の件名を拾わないことを確認する。実アーカイブの取得・測定は実行しない。
Check 345 は検証名の文字列出現ではなく、実際の `verify` script を `&&` の各段へ分割して、それぞれが単独の `npm run NAME` であること、4つの必須層が指定順でちょうど1回ずつ含まれることを検査する。追加の `npm run` 層は AND 結合に限り許可する。`||`・`;`・pipe・echo・コメント・逆順・重複は通さない。正常系と反例13件を同じ Check 345 が毎回 self-test する。


Check 347 も同じく YAML の実際の `run` から Playwright の正しい `--grep-invert 'screenshot regression'` を確認する。ステップの後ろに置いた `continue-on-error: true` や `if` による無効化、echo/pipe/OR/セミコロンによる検査結果の隠蔽を除外する。14件の正負対照をCheck 347自身で確認する。

Check 346 は YAML の `jobs[*].steps[*].run` を解析して実コマンドが `python3 .github/scripts/check_repository_consistency.py` と一致することを確認する。単なる文字列検索では、echo・ステップ名・コメント・条件で無効化した実行・`|| true` 等を見誤る。条件付き job/step、continue-on-error、追加の失敗隠蔽コマンドを拒否する。両向きの自己テスト13件を同じ Check 346 に置く。


- monolith が `_ctx = SimpleNamespace(...)` を組み、**元の実行位置（Check 344 の後・348 の前）**で `checks_ci_verify.run(_ctx)` を呼ぶ（順序保存・連続ブロックゆえ reorder なし）。
- `run()` は `ROOT`/`check` を ctx から unpack し `import re, json`。
- `ctx.check`/`ctx.errors` は monolith と同一オブジェクト参照 → byte-equivalent。
- `_aggregate_check_numbers()` が `CHECK_SOURCE_FILES`（本ファイル含む）を横断集約。
- Check 489 は読了の対象照合を一時 mbox 7 条件で検査する。存在しない会話の件名・開始日から読了記録を書き始める退行を止める。実際の読了は追加しない。
- Check 489 は `pdf_text.py --self-test` の標準ライブラリだけの対照も回す。同じ code に異なる Unicode がある PDF の本文を成功出力しないことと、正常な map、既存の文字列・escape・符号幅の挙動を一緒に照らす。実際の法源 PDF は CI の入力にしない。
- Check 489 は `list_open_items.py --self-test-trials` も実行する。試作の依頼だけを回答と誤分類しないこと、
  実際の回答・同じ行への追記・節の境界・従来の先行登録を一時ファイルで対照する。
- Check 489 は `list_open_items.py --self-test-legal-sources` で、法源の欠落が計測器から残作業一覧へ届き、出典の復元で解消することを対照する。
- Check 489 は `scan_draft_terms.py --self-test-spelling` も実行し、接頭辞が同じだけの語や共通語形を綴りの併用に数えない 16 対照を検証する。
- Check 489 は `list_open_items.py --self-test-pass-fail` も実行し、合否の未充足・未審査の明示と既済・直後の否定・過去の説明を分ける 16 対照を検証する。
- Check 489 は `list_open_items.py --self-test-advisory` で、現行の中黒を含む warning ラベル・本文内のコロン・正常な旧形式・読めない annotation の 12 対照を実行する。

## Constraints

- **Check 489 のドシエ到達性対照**: `check_deployed_freshness.py --dossier-self-test` で、git の一覧取得失敗・空一覧・正常到達・到達失敗をネットワークなしで照合する。公開監視の未完了を成功扱いさせない。一時ROOTに合成bytesを置き、到達成功の応答を同じbytesにすることで、内容照合との統合でも既存9条件を維持する。

- **module-global 結合なし**: 依存は全て `ctx` 経由。`re`/`json` のみ module import。`exec` 不使用。
- **自己整合（Check 45/70/105）**: docstring inventory（`  345.` / `346.` / `347.` / `437.` / `486.` / `487.` / `488.` / `489.`）と section は 1 対 1、monolith と合わせて bijection。
- **Check 108**: 本 mirror doc が tracked-file bijection を満たす。

## Change impact

- 新規 split module ゆえ Check 108 が本 doc を BLOCKING で要求。
- monolith 行数: 6,965 → 6,840（−125・Phase 30）。

## Audience-specific notes

### For AI agents（次担当）
- 役割タグ: `check-split`, `ci`, `verify-chain`, `phase30`
- 残ターゲット（freevars4-clean）: 341-343(3) / 349(1) / 357-359(3)。以降は ctx-enrich（style/html glob）か helper 同梱が必要（handoff §0 参照）。

### For human engineers（新卒レベル）
- 巨大 1 ファイルを役割別に切り出す 27 個目。今回は「CI が全検証層を正しく呼ぶか確かめる 3 の検査」をまとめて移した。

### For third parties / auditors
- 各 PR で `npm run verify` exit 0・自己整合 Check 45/70/105 が monolith + 27 split module 横断で緑（Phase 30 で 6,965→6,840）。抽出前後の全 check 出力 diff で byte-equivalence を実証。

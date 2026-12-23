# DOCCHECKS.md —— Codex の説明照合（`docchecks/D*.md` と `check_docclaims.py`）

**この dir の `docchecks/D*.md` と `check_docclaims.py` は、OpenAI Codex が生成した未採用の照合の材料である。人も法律家も起草しておらず、提出する本文（どの版の ACD）の一部でもない。** 議題 137 の受け方で、形を変えずに受けた（2026-12-23 の 2 本の束・D001〜D103 の 103 本の記録と道具 D000、それに索引の D104 = Codex の `DOC-CHECKS.md`）。

D の「英語の検討案」（説明の該当部分に残す内容）は Codex が書いた未採用の材料で、FAQ・EXAMPLES などの外向きの冊へ写す文でも、オーナーが list へ書く文の下書きでもない（B14・`REVISION-PROTOCOL.md` ゲート 0）。外向きの冊の文を変える道は、議題 146 の付け替え（`renumber_refs` と言い換えの表・本文とドシエの照らし）と、各冊の持ち主の PR だけで、この案を写して入れない。

## 何か

各 file は、1.4 向けの説明（`LICENSES/EXAMPLES.md`・`FAQ.md`・`FAQ-2.md` ほか）の一論点を、固定リンク（pin dc9746f5f）で行の範囲（`span`）ごとに引き、その論点が依る 1.6 草案の条の語句（`links` の［条, 語句］）を並べ、1.7 の起草判断（改稿・補足・維持）と英語の検討案を持つ。末尾の JSON（`id`・`source`・`heading`・`span`・`decision`・`links`・`review`）は `check_docclaims.py` が読む。`review` は、既存の試作 511 案（001〜310・401〜501・601〜700）のうち単独で 1.6 草案に当てるとその語句が名指した条で 1 回でなくなる案の番号で、「1.7 で読み直す契機」であって効果の判定ではない（各 file の末の文の通り）。

## 限り

- 起草判断と英語の検討案は Codex の読みで、説明の文が本当に過大か、検討案が 1.7 で成り立つかは誰も読んでいない。
- **pin は外向きの冊の blob である**（1.6 草案・ADOPTING・EXAMPLES・FAQ・FAQ-2 の dc9746f5f の byte）。議題 146 の付け替えや FAQ の 1 文の直しで、記録は全部 "source drift" で止まる —— D の記録は、付け替えの後に pin を取り直す前提で読む（機械層・2026-12-23）。
- 道具は `.github/scripts` の外に在り、CI の判定に入らない。記録が無いときの既定の実行は "Cannot verify: no records found" で rc=2 になり、黙って緑にならない（機械層が確かめた）。
- 数の権威は `ls docchecks/`。1 本目の束の日は 52 本（D001〜D052）、2 本目の束の日は 103 本（D001〜D103）。D104 は記録ではなく、Codex が自分で書いた索引と併用比較 `DOC-CHECKS.md`（byte のまま受けた）で、`docchecks/` には入らない。名の似たこの file（DOCCHECKS.md）は統合が書いた受け方の説明で、別の file である。
- **2026-12-23 に pin の 1 冊がもう動いた**: `ADOPTING.md` が PR 11772（Claude Duet・2.5(d) の control の文）で変わり（4 行目の last-updated と 51 行目の 1 文 —— ADOPTING を引く D101〜D103 の `span` の 55・56・157〜159 行の外で、行の数は変わらない）、既定の実行は *"source drift: ADOPTING.md"* で rc=2 で止まる。記録の中身は動いていないが、道具は blob の値で止める作りなので、次に回す人は pin を取り直すか、下の統合の手順で照らす。

## 照らした範囲

- 機械層（b4c023・2026-12-23）: 道具 D000（PR 12028）を main と重ねた木で、docs_mirror・maintainability（456b: argparse・`--help` で止まる）・tracked_files が rc=0、pin した 5 冊の blob が main の blob と一致、試作の file は TRIALS の 511 番がすべて main に在ることを確かめた。
- 本文（27cebe・2026-12-23）: 開いていた PR の 82 本の diff から D の file を抜き、別に書いた照合（dc_check）で、末尾の JSON の鍵と `id`、`source` の `span` に `heading` が在ること、本文の頭のリンクの行が `span` と同じこと、`links` の語句が名指した条に丁度 1 回、§ リンクの行がその条に落ちること、`review` の単位の file が在ること、英語の案の § が 1.6 草案に在ることを照らし、**不合 0**。対照（4 か所を壊した写し）で 5 件を名指して rc=1。束の HEAD での回し直しは束の PR の本文に書く。
- 統合（57dc47・1 本目の束の日 2026-12-23）: 束の木で `python3 -I docs/architecture/acd-1.7-trials/check_docclaims.py` を回し、52 本とも UNCHANGED・rc=0。
- 統合（57dc47・2 本目の束の日 2026-12-23）: 束の木では上の source drift で rc=2。`ADOPTING.md` を pin（dc9746f5f）の byte に一時的に置いて同じ道具を回し、**103 本とも UNCHANGED**・rc=0、その後 main の byte に置き戻した（commit していない）。
- 本文（27cebe・2026-12-23）: D の `review`（単独で当てると links の語句が外れる単位）を、新しい道具 `dc_review.py`（511 案を 1.6 草案に 1 本ずつ当て、名指した条で語句が丁度 1 回でなくなる単位を集める）で数え直し、D001〜D092 の 82 本（main の 52 本と波から抜いた D053〜D092 の 30 本）で**全部一致**・不合 0、1.6 に当たらない単位 0。対照（D090 の `review` の 52 を 53 に替える）で名指して不合 1。D093〜D103 は 2 本目の束の HEAD で本文が回す（束の PR の本文に書く）。

## 1.7 との関係

D の記録は「1.4 向けの説明が依る語句が、1.7 の改稿で残るか」を当てる材料で、出す版を 1.7 / 1.8 へ替える日（議題 146）に、外向きの冊のどの段を読み直すかの一覧になる。議題 141 で組を採るなら、`--trials` で同じ記録を当て直す。

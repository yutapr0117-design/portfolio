# DOCCHECKS.md —— Codex の説明照合（`docchecks/D*.md` と `check_docclaims.py`）

**この dir の `docchecks/D*.md` と `check_docclaims.py` は、OpenAI Codex が生成した未採用の照合の材料である。人も法律家も起草しておらず、提出する本文（どの版の ACD）の一部でもない。** 議題 137 の受け方で、形を変えずに受けた（2026-12-23 の束・D001〜D052 の 52 本と道具 D000。D053〜D104 は次の束・dir の README の行も次の束で足す）。

D の「英語の検討案」（説明の該当部分に残す内容）は Codex が書いた未採用の材料で、FAQ・EXAMPLES などの外向きの冊へ写す文でも、オーナーが list へ書く文の下書きでもない（B14・`REVISION-PROTOCOL.md` ゲート 0）。外向きの冊の文を変える道は、議題 146 の付け替え（`renumber_refs` と言い換えの表・本文とドシエの照らし）と、各冊の持ち主の PR だけで、この案を写して入れない。

## 何か

各 file は、1.4 向けの説明（`LICENSES/EXAMPLES.md`・`FAQ.md`・`FAQ-2.md` ほか）の一論点を、固定リンク（pin dc9746f5f）で行の範囲（`span`）ごとに引き、その論点が依る 1.6 草案の条の語句（`links` の［条, 語句］）を並べ、1.7 の起草判断（改稿・補足・維持）と英語の検討案を持つ。末尾の JSON（`id`・`source`・`heading`・`span`・`decision`・`links`・`review`）は `check_docclaims.py` が読む。`review` は、既存の試作 511 案のうち単独で 1.6 草案に当てるとその語句が名指した条で 1 回でなくなる案の番号で、「1.7 で読み直す契機」であって効果の判定ではない（各 file の末の文の通り）。

## 限り

- 起草判断と英語の検討案は Codex の読みで、説明の文が本当に過大か、検討案が 1.7 で成り立つかは誰も読んでいない。
- **pin は外向きの冊の blob である**（1.6 草案・ADOPTING・EXAMPLES・FAQ・FAQ-2 の dc9746f5f の byte）。議題 146 の付け替えや FAQ の 1 文の直しで、記録は全部 "source drift" で止まる —— D の記録は、付け替えの後に pin を取り直す前提で読む（機械層・2026-12-23）。
- 道具は `.github/scripts` の外に在り、CI の判定に入らない。記録が無いときの既定の実行は "Cannot verify: no records found" で rc=2 になり、黙って緑にならない（機械層が確かめた）。
- 数の権威は `ls docchecks/`。束ねた日は 52 本（D001〜D052）。

## 照らした範囲

- 機械層（b4c023・2026-12-23）: 道具 D000（PR 12028）を main と重ねた木で、docs_mirror・maintainability（456b: argparse・`--help` で止まる）・tracked_files が rc=0、pin した 5 冊の blob が main の blob と一致、試作の file は TRIALS の 511 番がすべて main に在ることを確かめた。
- 本文（27cebe・2026-12-23）: 開いていた PR の 82 本の diff から D の file を抜き、別に書いた照合（dc_check）で、末尾の JSON の鍵と `id`、`source` の `span` に `heading` が在ること、本文の頭のリンクの行が `span` と同じこと、`links` の語句が名指した条に丁度 1 回、§ リンクの行がその条に落ちること、`review` の単位の file が在ること、英語の案の § が 1.6 草案に在ることを照らし、**不合 0**。対照（4 か所を壊した写し）で 5 件を名指して rc=1。束の HEAD での回し直しは束の PR の本文に書く。
- 統合（57dc47・束の日 2026-12-23）: 束の木で `python3 -I docs/architecture/acd-1.7-trials/check_docclaims.py` を回し、52 本とも UNCHANGED・rc=0。
- 照らしていないもの: `review` の「単独で当てると語句が外れる単位」の主張を、単位を当てる道具で測り直してはいない（本文）。

## 1.7 との関係

D の記録は「1.4 向けの説明が依る語句が、1.7 の改稿で残るか」を当てる材料で、出す版を 1.7 / 1.8 へ替える日（議題 146）に、外向きの冊のどの段を読み直すかの一覧になる。議題 141 で組を採るなら、`--trials` で同じ記録を当て直す。

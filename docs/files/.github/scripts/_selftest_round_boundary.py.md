---
file: .github/scripts/_selftest_round_boundary.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/add_round.py (受領文の保存) / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_round_boundary.py

## What

複数月から選んだ通を連結する前に、次の通の mbox 区切りを保てるかを実 CLI で確かめる 15 条件の自己検査。

## Why

途中の通が LF なしで終わると、その直後の From 区切りが前通の本文へ連結される。件数ヘッダが 2 通でも保存物を独立して読むと 1 通になる経路を止める。

## How (usage)

~~~bash
python3 .github/scripts/_selftest_round_boundary.py
python3 .github/scripts/_selftest_round_boundary.py /path/to/checkout --json
~~~

Check 489 が終了コードと 15 条件すべての成功を確認する。合成の一時 Git、月次入力、受領文、mirror、在庫表だけを作る。外部ネットワークと既存の Git 履歴は使わない。

## Constraints

- add_round 本体、通の読取り部品、在庫操作、git add は実物。ドシエ全体の件数同期はこの対照の対象でないため、一時 repo 内の成功 stub だけへ置き換える。
- LF、CRLF、混在、最後の通だけが LF なし、1 通だけ、選ばなかった通の EOF、同じ月の複数通、未復号 byte、dry-run を対照する。
- 保存物の通数と Message-ID は Python 標準の mailbox で独立に読む。原本の選択・分割用の正規表現を期待値の parser に使わない。
- 拒否時は入力、受領文、mirror、在庫、index、HEAD が不変。正常時は保存した本文 byte 列が選択した原本の連結と等しいことを確認する。
- 合成境界の対照であり、保存済みの公開アーカイブにこの破損が実在すると主張しない。正式な受領文や読了記録は作らない。

## Change impact

通の選択や連結の実装を変更した場合、原本 byte 列と独立 parser の通数が同時に保たれるかを確かめる。

## Audience-specific notes

- **監査人**: --json は条件ごとの終了値、申告通数、独立 parser の通数、byte 不変の判定を出す。
- **エンジニア**: --help は検査や一時 repo の作成をせず終了する。

- **2026-12-22**: census が先頭で import する `_lib_census_mail.py`（census のヘッダと本文の切り出しの移し先）を、一時の木へ写す helper に足した。足さずに census だけを分けた PR #11226 で、CI の Check 489 がこの自己検査の FileNotFoundError で赤になった（census が一時の木で import に失敗し、出力を書かなかった）。

- **2026-12-22（閉包）**: 一時の木へ写す helper の一覧を手で持つのをやめ、`_lib_load_imports.load_time_closure` が根から「読み込みの時に import する lib」を数えて足すようにした（関数の中で import する lib は名で挙げ続ける）。PR 11226 で新しい `_lib_census_mail.py` を一覧に足し忘れ CI の Check 489 が赤になった型を、分割のたびに一覧を直さなくても起きないようにするため。

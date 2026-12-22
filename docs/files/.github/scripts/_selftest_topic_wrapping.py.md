---
file: .github/scripts/_selftest_topic_wrapping.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/census_decision_statements.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_topic_wrapping.py

## What

`threads` の話題/決定の複語が通常の折返しで消えず、段落・引用・通の境界で新しく作られないことを実際の JSON と順位表に当てる 36 対照。

## Why

保存済みの Maffulli 氏の 2024-09 の通は `moral` と `rights` の間に改行があり、旧集計は B8 と 1 点を落とした。Nelson 氏の 2012-02 の通でも `public` と `domain` の折返しで B4 と 1 点が落ちる。2011-08 の Nelson 氏の `we` / `approved` も `decision_inside` から落ちる。語の一致による読む順が物理的な折返しに左右される。

## How

`python3 .github/scripts/_selftest_topic_wrapping.py`。`--json` は全対照の結果を表示し、`--require-pass` は一つでも外れれば失敗する。Check 489 は引数なしで呼ぶ。保存済み公開 3 通を Message-ID と SHA-256 で特定し、一時 Git・一時 cache 内の実 consumer へ渡す。前後の 2 通とドシエの一致部分は合成文脈で、原本は変更しない。

## Constraints

- 元の 3 通と、折返しだけを空白へ替えた対照を持つ。語の反復・tab・大小文字、空段落、引用、導入行、非決定者、別の通の境界を対照する。
- 点・B の集合を JSON と TSV の両方で確かめる。JSON の `decision_form` / `decision_inside` では先頭/途中の通と空段落をまたぐ `\s` も対照する。入力・Git index・正式な READ-THREADS/THREAD-CANDIDATES と公開保存資料の SHA-256 が不変であることを確かめる。
- 3 通を含む会話や月の全数は再構成しない。正式読了や承認判断を行わず、過去の全期間の数を再測定済みとしない。合成文は審査者の発言として保存しない。決定の語に当たることは当該ライセンスの承認事実を意味しない。

## Change impact

話題の語や出力形式を変更したら、実 consumer の出力に基づいて対照を見直す。失敗を隠すために期待件数や原本の SHA を差し替えない。

## Audience-specific notes

読む順の計算を確かめる道具であり、語に当たった通の法的な意味や、その通が読まれた事実を認定しない。

## Related

`docs/files/.github/scripts/census_decision_statements.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。

- **2026-12-22**: census が先頭で import する `_lib_census_mail.py`（census のヘッダと本文の切り出しの移し先）を、一時の木へ写す helper に足した。足さずに census だけを分けた PR #11226 で、CI の Check 489 がこの自己検査の FileNotFoundError で赤になった（census が一時の木で import に失敗し、出力を書かなかった）。

- **2026-12-22（閉包）**: 一時の木へ写す helper の一覧を手で持つのをやめ、`_lib_load_imports.load_time_closure` が根から「読み込みの時に import する lib」を数えて足すようにした（関数の中で import する lib は名で挙げ続ける）。PR 11226 で新しい `_lib_census_mail.py` を一覧に足し忘れ CI の Check 489 が赤になった型を、分割のたびに一覧を直さなくても起きないようにするため。

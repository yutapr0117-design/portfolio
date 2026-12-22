---
file: .github/scripts/_lib_dossier_text.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/verify_dossier_quotations.py
---

# .github/scripts/_lib_dossier_text.py

## What

ドシエの斜体の引用（`*"…"*`）を拾う形と、引用元の通の本文の切り出し。斜体の引用の 2 つの正規表現（`_ITALIC_PLAIN`・内側の引用符を対で許す `_ITALIC_INNER`）、行の引用を返す `italic_quotes`、段落の中の 1 つだけの改行を空白にする `paragraph_text`、本文の引用と開始行（または位置）を返す `paragraph_quotes`、MIME 宣言のある通の text/plain 本文だけを復号する `decoded_mail_body`、`LICENSES/rounds/` の保存の写し（分冊を含む）から通の本文を戻す `round_snapshot_bodies` を持つ。

## Why

2026-12-23 に `verify_dossier_quotations.py`（予算 975 の 968 行・Check 52）から逐語で移した。どれも verify の他の名を使わない（AST で関数ごとに確かめた）。

## How

verify が同じ名で re-export するので、`from verify_dossier_quotations import paragraph_text` の利用側（`verify_dossier_attribution.py`・`checks_license_corpus.py`・`_lib_quote_context.py` ほか）はそのまま動く。doctest（`paragraph_quotes` の 2 件）は `run_all_doctests.py` が拾う。

## Constraints

- **残したもの**: `norm`（Check 10 の mutation「構文エラーを入れる」の的）、`without_italic_quotes`（doctest が `norm` を使う）、`CACHE` を読む関数。
- verify を一時の木へ写して回す自己検査（`_selftest_private_hash_compat.py` は `PYTHONPATH`、`_selftest_entry_roots.py`・`_selftest_signed_quotes.py` は `sys.path` で repo の scripts を読む）は、この lib を写さなくても読める。
- 斜体の引用の形を変えると、ドシエの引用の照合（Check 472l・472n）と帰属の照合（`verify_dossier_attribution.py`）の母数が動く。

## Change impact

引用を拾う形を広げると照合する引用が増え、狭めると引用が照合から黙って漏れる（2026-11-08 に内側の引用符で切れて 32 件が漏れていた —— `_ITALIC_INNER` の注）。

## Audience-specific notes

- **監査人**: 移した 7 つの名の source は main と byte で同じで、verify の残りの名も不変（AST の `get_source_segment` で照らした）。489 の表で verify を source に持つ道具 32 本を直接回して NG 0。本物の写し（`~/osi-archive-cache`）で verify の 4 つの様式（既定・`--rounds`・`--attribution`・`--summaries`）を main と分けた版で回し、出力が同じことを確かめた。

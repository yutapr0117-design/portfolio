---
file: .github/scripts/_lib_snapshot_forms.py
audience: ai, human, auditors
last-updated: 2026-12-29
canonical-ref: .github/scripts/checks_license_entry.py (Check 472r) / .github/scripts/verify_dossier_quotations.py / LICENSES/rounds/README.md
---

# .github/scripts/_lib_snapshot_forms.py

## What

rounds/ の写しの取り方を、頭の `Form:` の行から 3 つに読み分ける（`form_kind`: モデルを通した片・手元抽出・印なし）。入口の面の斜体の引用のうち、モデルを通した片にしか当たらないものを数える（`model_only_quotes`）。上限は `MODEL_ONLY_CEILING`。

## Why

逐語の照らし（Check 472n・492 の系）は、引用の字が rounds/ のどこかに在れば解決と数え、写しの取り方を区別しない。取得の道具がモデルを通して返した片だけが裏付けの引用は、byte で照らした引用と同じ重さではない（2026-12-24・採掘の問い）。頭に `NOT A BYTE COPY` を持つ写しは 1 種類ではなく、PDF の text 層や圧縮の流れを手元で開いた字（モデルなし）も同じ印を持つ —— 最初の測りは全部を 1 つに数えて 31 件と出し、ドシエの指摘で 24 件に直した。

## How

`form_kind` は、頭の 3,000 字の内の `Form:` の行と字下げで続く行を読み、`NOT A BYTE COPY` を持ち *through a model* を持てば "model"、持たなければ "local"。`model_only_quotes` は、Check 472n と同じ集め方（`verify_dossier_quotations.entry_quotes`）で引用を取り、"model" の写しに在り、ほかのどの出所にも無いものを返す。確認済みの hash で解決する引用は数えない。

`snapshot_sources(root)` は写しとライセンス本文だけを読み、モデル経由の個別の写しと、出所別の二つの照合用テキストを返す。入口の引用、確認済みの一覧、判定結果は含めない。通常はその都度構築し、472o の自己対照でだけ同じ資料を再利用する。

## Constraints

rounds/ は無改変で置く場所なので、写しの頭は書き直さない。この数は、字が違うことを意味しない。上限は、取り直して数が減ったら下げる。取れない出所で増やすときは、取れなかった日と理由を記録する。

## Change impact

Check 472r（ADVISORY・`checks_license_entry.py`）がこの lib を呼ぶ。`form_kind` の読み分けは doctest 5 例（Check 489 の表）が守る。

## Audience-specific notes

- **AI**: 一覧は引数なしで回すと出る。写しを置き直すときは、古い写しを消さずに新しい名で足す。
- **監査人**: 2026-12-24 の 24 件の内訳は、FSF と Debian の頁 11・BGH I ZR 179/22 3・英国の法令 4・仏 CPI 2・特許の条約と法 2・Fisher v Brooker 1・UrhG と BGB 1。

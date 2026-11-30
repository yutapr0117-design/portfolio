---
file: .github/scripts/_lib_descriptor_json_probe.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/_lib_descriptor_json.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_lib_descriptor_json_probe.py

## What

`descriptor_json_selftest()` は同名メンバーのある raw JSON を、測定の実入口と CI、次版への変換に通す対照。
`--self-test` から実行し、失敗した条件名と実施数を出す。

## Why

辞書を作ってから `json.dumps` した fixture には重複名が残らない。入力の綴りを保存して実際の reader へ渡し、
参照が消える前に停止することと、正常な複数参照の件数が変わらないことを確かめる。

## How

同一 object の条参照、版、コンテナ、真偽値、空の名前の重複、Unicode escape で一致する名前を検査する。
別 object の同名キーと引用文字列内の見かけの重複を正常な対照に使う。carryover と section4c の `main`、
Check 460 の reader、次版の `descriptor()` を呼ぶ。CI 451 / 451d / 468 は読取り時だけ衝突を注入して検査する。

## Constraints

- 作るのは一時ディレクトリの架空 9.8 / 9.9 の資料だけ。次版への変換結果はメモリに返すだけ。
- CI の対照は `Path.read_text` の返り値だけを変え、凍結物や正式な読みの記録を書き換えない。
- `ROOT` / `LIC` / `L` / argv / reader の変更は対照の後に復元する。通信はしない。

## Change impact

既存 Check 489 から実行する。新しい Check 番号は増やさない。

## Audience-specific notes

- **改修者**: raw JSON の重複名と、別 object に繰り返される正当な参照を区別する。
- **監査人**: 入力の情報保存と停止経路の対照であり、法的な読取りの代用ではない。

---
file: .github/scripts/checks_license_declaration.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-08
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / LICENSE (適用宣言の単一ソース)
---

# .github/scripts/checks_license_declaration.py

## What

**Check 444**（ライセンス宣言の cross-surface coherence）だけを持つ module。`LICENSE` が名乗る適用版を単一ソースとし、rel=license / JSON-LD (静的と実行時) / aio-manifest / sitemap / robots (bot ごとの group) / llms 層の宣言の文 / 画面のフッターと README / REUSE.toml / 日付と「適用している版」の主張が、同じ版を述べることを見る。

## Why

2026-11-08 の Check の監査で 444 の面を強めた結果、元の `checks_license_surfaces.py` が 938 行になり、Check 52 の advisory 900 を超えた。444 は他の Check と変数を共有しない塊なので切り出した。

## How (usage)

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。単体では走らせない。

444b / 444c は公開 JSON の復号時に同じ object の重複メンバーを拒む。`license`・`@graph`・
その内側の値を後勝ちで捨ててから一致と判定しない。Unicode escape を戻して名前を比較し、
同値の重複も拒む。別 object の同名キー、大小の異なる名前、文字列内の引用は衝突にしない。
壊れた JSON-LD block がほかの正常な block と並んでも、失敗を記録して全体を止める。
444g の記述子への導線も、444c で復号した同じ manifest を使う。

根拠は [RFC 8259 §4](https://www.rfc-editor.org/rfc/rfc8259#section-4) と
[Python json の重複名の扱い](https://docs.python.org/3/library/json.html#repeated-names-within-an-object)。
名前の一意性は RFC の SHOULD であり、受け手間で宣言を一致させるため本リポジトリでは必須にする。
JSON 全仕様や JSON-LD の意味全体を検証する実装ではない。

## Constraints

- **面の記号をエラー文に付ける**: 誤りは `444a:` のように面の記号で始まる。週次 mutation-probe はこの記号で、狙った面が発火したかを判定する
- **版を値で書かない**: 適用する版は `LICENSE` の 2 行から導く。mutation も `APPLIED_ID` から当て先を作る
- raw JSON 13 対照を Check 444 内で毎回実行する。公開 manifest と index の読取りだけを差し替えた実チェック 23 対照では、旧実装の見落とし 17 件を検出した。矛盾する先行 `license` を追加した旧実装の `npm run verify` は終了 0 だった。対照は作り物で、公開済みデータに衝突が実在したとの主張ではない。

## Change impact

- 新しい適用面を足したら、ここに面を足し、版を確定する道具 (`prepare_version_freeze.py` の APPLY_FILES) にも足す

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `machine-readable`

### For human engineers (新卒レベル)
- 「宣言が在るか」ではなく「宣言がどの版を述べるか」を見る Check の実例

### For third parties (監査 / 採用 / 研究)
- ライセンスの宣言が全ての機械可読面で食い違わないことの機械強制

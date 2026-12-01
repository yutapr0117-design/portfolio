---
file: .github/scripts/checks_license_declaration.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / LICENSE (適用宣言の単一ソース)
---

# .github/scripts/checks_license_declaration.py

## What

**Check 444**（ライセンス宣言の cross-surface coherence）だけを持つ module。`LICENSE` が名乗る適用版を単一ソースとし、rel=license / JSON-LD (静的と実行時) / aio-manifest / sitemap / robots (bot ごとの group) / llms 層の宣言の文 / 画面のフッターと README / REUSE.toml / 日付と「適用している版」の主張が、同じ版を述べることを見る。

## Why

2026-11-08 の Check の監査で 444 の面を強めた結果、元の `checks_license_surfaces.py` が 938 行になり、Check 52 の advisory 900 を超えた。444 は他の Check と変数を共有しない塊なので切り出した。

## How (usage)

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。単体では走らせない。

444o の公開 discovery index 2冊は JSON として復号し、`skills` の各 `name` と `description` を対応付ける。
現在の `read-aio-context` と `ai2ai-pipeline-handoff` は、それぞれ自身の説明に適用版の `licensing (ACD-x.y: …)` を持つ。
片方を消してももう片方で満たさず、skill 名の重複も一意な説明と扱わない。追加 skill が同じ形式で許諾を説明する場合も、
全ての宣言を `LICENSE` の適用版へ照合する。`note` など無関係な field の文字列は宣言の代わりにしない。

JSON の文字列は [RFC 8259 §7・§8.3](https://www.rfc-editor.org/rfc/rfc8259#section-7) と
[Python 3.12 json](https://docs.python.org/3.12/library/json.html#json.loads) に従って復号する。
例えば `ACD-1.\u0030` は ACD-1.0 の宣言であり、別 skill が ACD-1.4 を名乗っても一致にしない。
同じ object の重複メンバーは `_public_json` で拒み、先行する説明を後勝ちで落とさない。
skill の欠落・重複、非文字列の説明、正しい JSON escape、旧版の escape、別 field の語などの28対照を Check 444 内で毎回実行する。

## Constraints

- **面の記号をエラー文に付ける**: 誤りは `444a:` のように面の記号で始まる。週次 mutation-probe はこの記号で、狙った面が発火したかを判定する
- **版を値で書かない**: 適用する版は `LICENSE` の 2 行から導く。mutation も `APPLIED_ID` から当て先を作る
- 444o の2つの skill 名と説明の形式は、このリポジトリの公開 index の契約であり、Agent Skills の外部仕様ではない。全 description の自然言語や許諾の法的効果を判定するものでもない。
- 合成した index の実 Check 444 対照では、旧版の宣言が `ACD-1.\u0030` と書かれると見逃され、旧実装の全 `npm run verify` も終了0だった。公開中の index に旧版があるとの主張ではない。実 index 2冊の byte は変更しない。

## Change impact

- 新しい適用面を足したら、ここに面を足し、版を確定する道具 (`prepare_version_freeze.py` の APPLY_FILES) にも足す

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `machine-readable`

### For human engineers (新卒レベル)
- 「宣言が在るか」ではなく「宣言がどの版を述べるか」を見る Check の実例

### For third parties (監査 / 採用 / 研究)
- ライセンスの宣言が全ての機械可読面で食い違わないことの機械強制

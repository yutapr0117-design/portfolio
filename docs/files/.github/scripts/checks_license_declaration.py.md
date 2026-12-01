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

**444f は実行時 JSON-LD の `license` の式全体を照合する。** 適用版の完全な URL 文字列、別途値を照合する `SITE_CONFIG.LICENSE_URL`、同じ file の一意な文字列 `SITE_BASE` と path の結合を許す。似た名の変数、URL への suffix、別 origin の base は同じ許諾先にならないので拒否する。改行して式を継続しても末尾を切り捨てない。JavaScript 全体を評価する検査ではなく、別形式の式を採用する場合は検査も合わせて更新する。

444d / 444h は `sitemap_license_values()` で sitemap を XML として読み、名前空間と親子関係で
`url/loc` と `url/image:image/image:license` を選ぶ。コメントや CDATA の中のタグの見本を宣言に数えない。
別 prefix・属性付きの要素・文字参照・CDATA の URL 値を同じ意味で扱い、名前空間の再束縛や異なる親の要素で
必要な宣言を満たさない。`sitemap_license_errors()` の正負対照を通常の Check 444 でも実行する。

## Constraints

- **面の記号をエラー文に付ける**: 誤りは `444a:` のように面の記号で始まる。週次 mutation-probe はこの記号で、狙った面が発火したかを判定する
- **版を値で書かない**: 適用する版は `LICENSE` の 2 行から導く。mutation も `APPLIED_ID` から当て先を作る
- sitemap 全体の XSD 適合性や検索サービスによるタグの利用を保証しない。このリポジトリが維持するライセンス宣言の整合を確認する。
- XML の要素名は prefix の綴りでなく名前空間 URI と local name で決まる（[W3C Namespaces in XML](https://www.w3.org/TR/REC-xml-names/#ns-qualnames)）。

## Change impact

- 新しい適用面を足したら、ここに面を足し、版を確定する道具 (`prepare_version_freeze.py` の APPLY_FILES) にも足す

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `machine-readable`

### For human engineers (新卒レベル)
- 「宣言が在るか」ではなく「宣言がどの版を述べるか」を見る Check の実例

### For third parties (監査 / 採用 / 研究)
- ライセンスの宣言が全ての機械可読面で食い違わないことの機械強制

**2026-12-01・444a の HTML 解釈**: 既存 `html_tags` でコメント・script/style・template を外し、タグ/属性の大小文字・引用符の有無を読む。
`rel` は文字参照を戻した ASCII 空白区切りのトークンとして照合する。href を文書の URL と最初の `base href` から解決して
適用版の URL と比較し、正しいリンクが先にあっても別版の宣言を見逃さない。href 属性のない link はリンクとして数えず、
base が全文を指していても存在を誤認しない。26 対照を同じ Check へ接続する。

構文の根拠: [HTML Standard §4.6.8](https://html.spec.whatwg.org/multipage/links.html#linkTypes) と
[§4.2.3](https://html.spec.whatwg.org/multipage/semantics.html#the-base-element)。これは既存の静的 HTML 読取範囲と
標準ライブラリの URL 解決による検査で、JavaScript 実行後の DOM、全ての HTML エラー回復や WHATWG URL の完全な実装を保証しない。

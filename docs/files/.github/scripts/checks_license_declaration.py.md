---
file: .github/scripts/checks_license_declaration.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-28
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

444b / 444c は公開 JSON の復号時に同じ object の重複メンバーを拒む。`license`・`@graph`・
その内側の値を後勝ちで捨ててから一致と判定しない。Unicode escape を戻して名前を比較し、
同値の重複も拒む。別 object の同名キー、大小の異なる名前、文字列内の引用は衝突にしない。
壊れた JSON-LD block がほかの正常な block と並んでも、失敗を記録して全体を止める。
444g の記述子への導線も、444c で復号した同じ manifest を使う。

根拠は [RFC 8259 §4](https://www.rfc-editor.org/rfc/rfc8259#section-4) と
[Python json の重複名の扱い](https://docs.python.org/3/library/json.html#repeated-names-within-an-object)。
名前の一意性は RFC の SHOULD であり、受け手間で宣言を一致させるため本リポジトリでは必須にする。
JSON 全仕様や JSON-LD の意味全体を検証する実装ではない。

444o の公開 discovery index 2冊は JSON として復号し、`skills` の各 `name` と `description` を対応付ける。
現在の `read-aio-context` と `ai2ai-pipeline-handoff` は、それぞれ自身の説明に適用版の `licensing (ACD-x.y: …)` を持つ。
片方を消してももう片方で満たさず、skill 名の重複も一意な説明と扱わない。追加 skill が同じ形式で許諾を説明する場合も、
全ての宣言を `LICENSE` の適用版へ照合する。`note` など無関係な field の文字列は宣言の代わりにしない。

JSON の文字列は [RFC 8259 §7・§8.3](https://www.rfc-editor.org/rfc/rfc8259#section-7) と
[Python 3.12 json](https://docs.python.org/3.12/library/json.html#json.loads) に従って復号する。
例えば `ACD-1.\u0030` は ACD-1.0 の宣言であり、別 skill が ACD-1.4 を名乗っても一致にしない。
同じ object の重複メンバーは `_public_json` で拒み、先行する説明を後勝ちで落とさない。
skill の欠落・重複、非文字列の説明、正しい JSON escape、旧版の escape、別 field の語などの30対照を Check 444 内で毎回実行する。

444p は、適用の宣言を述べる面が errata E12 の言い過ぎ（「この著作物の」という限りの無い *no rights reserved*）へ戻らないことを見る。
1.6 の §6 は商標・名・プライバシー等を渡さないので、限りの無い形は本文より広い。言い換えた言い過ぎ（たとえば *nothing is withheld*）は見ない。

444d の robots 判定は `_lib_robots.robots_group_errors()` の正負対照も実行する。
Sitemap 等の拡張行が User-agent の間にあっても共有 rule の所属を保ち、本文と記述子を拒否される agent を落とさない。

444d の robots 規則は `_lib_robots.robots_rules_allow()` で URI の percent-encoding を正規化してから比較する。
グループが正しく選ばれていても `%41CD` の拒否を `ACD` への拒否として読めない旧経路を塞ぎ、
規則の同値性・一致長・Allow 優先・予約文字を扱う対照を通常の Check 444 に接続している。

444n は `_lib_reuse_annotations.py` で root REUSE.toml の実 annotation をパースし、共有の `_member_paths` に対する最後の一致を読む。全域の適用版と `LICENSES/rounds/` の NOASSERTION override を照合し、同じ helper の正負対照も実行する。

444k の画面側は Node helper `_lib_sidebar_license.mjs` に実際の `components.js` と LICENSE 由来の URL・表示文を渡し、`Sidebar(false)` と `Sidebar(true)` の返す木を照合する。文字列を残したまま anchor が返らなくなった場合や、href・rel・表示文を別の要素へ分離した場合も止める。21 対照を毎回走らせ、旧全文部分一致が通す 11 個の欠落・矛盾と、計算した href / 分割した文字列を区別する。Node 不在・例外・不正な結果・20 秒超過を成功にはしない。

`h` は要素と子を記録する注入実装で、ブラウザの CSS 可視性、実 `h` の DOM 変換、イベントの動作はこの検査の範囲外。Sidebar の home / light 状態の 2 モードを確認する。

## Constraints

- 444k の README は英語と日本語の宣言を別々に照合する。一方の宣言を二度書いても他方の欠落を満たさない。既存形式の引用ブロックは読み、HTML コメント・コードフェンス・字下げコードに置いた見本は宣言やリンクの根拠にしない。表示される相対リンクが適用版の本文を指すことも検査する。リンク全体を inline code に入れた見本はリンクとして数えず、リンクのラベルだけに backtick を使う既存の形は読む。
- 25 の合成対照を実 Check 444k で実行する。これは既存 README の表記を対象とする検査で、Markdown の全構文や自然言語一般の意味を解析するものではない。

- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- **面の記号をエラー文に付ける**: 誤りは `444a:` のように面の記号で始まる。週次 mutation-probe はこの記号で、狙った面が発火したかを判定する
- **版を値で書かない**: 適用する版は `LICENSE` の 2 行から導く。mutation も `APPLIED_ID` から当て先を作る
- sitemap 全体の XSD 適合性や検索サービスによるタグの利用を保証しない。このリポジトリが維持するライセンス宣言の整合を確認する。
- XML の要素名は prefix の綴りでなく名前空間 URI と local name で決まる（[W3C Namespaces in XML](https://www.w3.org/TR/REC-xml-names/#ns-qualnames)）。

- raw JSON 13 対照を Check 444 内で毎回実行する。公開 manifest と index の読取りだけを差し替えた実チェック 23 対照では、旧実装の見落とし 17 件を検出した。矛盾する先行 `license` を追加した旧実装の `npm run verify` は終了 0 だった。対照は作り物で、公開済みデータに衝突が実在したとの主張ではない。

- 444o の2つの skill 名と説明の形式は、このリポジトリの公開 index の契約であり、Agent Skills の外部仕様ではない。全 description の自然言語や許諾の法的効果を判定するものでもない。
- 合成した index の実 Check 444 対照では、旧版の宣言が `ACD-1.\u0030` と書かれると見逃され、旧実装の全 `npm run verify` も終了0だった。公開中の index に旧版があるとの主張ではない。実 index 2冊の byte は変更しない。

- **444n の射程**: root annotation の整合性だけを守る。REUSE の無視対象分類・file header・子 REUSE.toml 等を含む全適合判定ではない。Python 3.10 では runbook に記した tomli 2.2.1 が必要で、欠落は導入案内付きの BLOCKING とする。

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
- 2026-12-25（機械層）: **Check 508（主題・ADVISORY）** —— `aio-manifest.json` が引く条が、その主題を定める条であること。

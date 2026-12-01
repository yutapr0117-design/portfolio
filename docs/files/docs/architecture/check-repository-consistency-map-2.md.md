---
file: docs/architecture/check-repository-consistency-map-2.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: docs/architecture/check-repository-consistency-map.md (地図の本体) / .github/scripts/_lib_check_map.py (CHECK_MAP_FILES)
---

# docs/architecture/check-repository-consistency-map-2.md

## What

Check の地図（`check-repository-consistency-map.md`）の 2 冊目。カテゴリ E（構造パース・CI 配線・ツール整合）の表のうち、Check 400 以上の行（2026-11-29 に 108 行）を持つ。カテゴリの説明・散文・他のカテゴリは本体に在る。新しい Check の行はこの表の末尾へ足す。

## Why

本体が 1 冊で 403 KB になり、byte の advisory（380 KB・Check 495）を越えて上限（500 KB）へ近づいていた。大半はカテゴリ E の表の 400 番台以降の行（約 190 KB）で、散文の節を移しても足りないので、行を無改変で移した。分ける日の予行は 2026-11-16 に済んでいた（`_lib_check_map.py` の docstring）。

## How (usage)

行を読む Check —— 64（番号の一意）・105（地図と実装の一対一）・478（所在の列）—— は `.github/scripts/_lib_check_map.py` の `CHECK_MAP_FILES` で本体とこの冊を順に読む。496（表のセルの数）は `docs/architecture/*.md` の glob で読む。

444n の行は root REUSE.toml の実 annotation と最後の一致による適用版照合、受領文書の NOASSERTION override の保持を説明する。これは root 宣言の整合性であり、REUSE 全適合の認証ではない。

## Constraints

- Check 489 の私信hash互換18条件は、合成した旧キーを実 tree scan と builder CLI で対照する。実私信を読む検査や正式一覧を作り直す処理ではない。
- Check 489 の提出 URL 診断は、合成 HTTP と実 CLI の自己対照を実行する。外部 URL の現在の到達性や送信可否を CI が認定するものではない。

- Check 489 の引用 cache 名の 8 対照は、一時 cache の警告と逐語一致を確認する回帰検証であり、正式な取得・読了の記録を増やさない。

- Check 489 の版所有者の対照も地図へ記す。これは条文の法的意味を判定するものではなく、比較対象の版名で ACD 参照の注意が消える回帰を見つける。
- 489 の `_selftest_revision_draft.py` は一時 Git の23条件で、過去の草案の一意な選択と入力不変を実 CLI に当てる。実際の台帳・正式読み・固定された本文を変更しない。

- Check 489 の行は、台帳の本文セルの選択を一時 Git の実 CLI で確かめる `_selftest_ledger_revision.py` も名指す。正式な読みの台帳や固定の印は更新しない。

- Check 489 は法的レビュー用の資料生成も実CLI33対照で検査する。共通開示・選択した問い・法側の参照・固定版とhashの一意性・同一commit・既存出力保護を含む。

- 489 の `add_law_snapshot.py --source-url-self-test` は取得元 URL の構文と既存の条番号/逐語/草案選択の doctest を照合する。実際の取得・保存や正式読みの記録を作らない。
- 489 の話題/決定の語の折返し 36 対照は、保存済み公開 3 通と合成文脈で実際の `threads` 出力を見る。全期間の census や正式な読了を代行した数ではない。
Check 489 は合成mboxの8形式を8つの実読取経路へ渡す64対照も含む。通信や正式読了は行わず、通数・発言者・原文bytesと入力不変を照合する。

- Check 489 の読了メモ対照は `_selftest_record_read_entry.py` を実行し、一時 Git/mbox 上の実 CLI で入力拒否と記録の保全を見る。正式な読了や候補一覧は書き換えない。

- 489 の EML 添付照合は合成データだけで実行する。本文の hash と MIME の意味を確認する検査で、送信・読了・配信の記録は作らない。

- 489 の原文抽出 CLI は、file/Message-ID の一意性と byte/範囲/hash を合成資料で確認する。正式な読了を作る検査ではない。

- 行の形は本体の表と同じ（`| # | 検査内容（要約） | 級 | 所在 |`）。
- 同じ番号の行を本体とこの冊の両方に置かない（64 が止める）。

444o の discovery index は、復号した各 skill の description と適用版を照合する。既存2 skill の宣言を個別に求め、別 field の語で代用しない。28組込対照を実 Check 内で実行する。

## Change impact

Check489 の行は受領本文の版を分類前に特定する52条件の実CLI対照も含む。凍結版の全文とヘッダ除去本文を照合し、草案の正規化pinはraw照合に含めない。

Check 489 の行は、受領文を複数月から連結するときの通の区切り・原本 byte 列・拒否時の出力不変を検査する 15 条件の自己対照も記載する。

この冊の行を消すと 105 が「地図に無い Check」で止める。冊ごと消すと、`CHECK_MAP_FILES` の 2 つ目が無くなり、105 が 108 行分の欠けで止める。

## Audience-specific notes

- **新卒**: Check の番号から説明を探すときは、400 未満は本体、400 以上はこの冊。
- **監査人**: 2 冊の行の合計が実装の Check の数と一致することを 105 が保証する。
- **エンジニア**: Check を足したら、この冊の表の末尾に 1 行を足す。

## Touch points

`.github/scripts/_lib_check_map.py`・`checks_aio_config.py`（64）・`checks_docs_mirror.py`（105）・`checks_canon_config.py`（478・109 の生きた文書の一覧）。

## Related

- `docs/architecture/check-repository-consistency-map.md`（本体）
- `docs/architecture/total-check-runbook.md` §9（Check 総数の正値）

## Check 507 の衝突対照

実測行数の差だけを対象 path とセルで限定し、条番号・法令年・根拠の説明・削除と訂正などの意味が変わる衝突を自動で片側選択しない対照を加えた。片側の変更と独立した追加を保持する正常対照も残す。

## 2026-11-30 — Check 453 の表の境界

凍結対象と入口の件数は、一意で完了した FREEZE-DATA 表から導く。表外の hash を証拠へ補充せず、重複・未完了の表と不正行を拒否する。合成13条件は、次版3成果物の追記と表外の無関係な hash を含む正常形も対照する。

## 2026-11-30 — Check 504 の生の報告

日付つき結果が指す報告はrepo内の非空テキストであることを確認する。11条件の合成対照は正常な相対/絶対パスとrepo内symlinkも通し、結果の実態が無い空ファイルや外部の証拠で代用しない。
## 2026-11-30 — Check 489 の既定比較先
quote_drift の草案選択対照を既存 Check 489 に追加。引用・条番号・提出監査・参照lintが、複数の作業草案から辞書順先頭を黙って比較先にする退行を止める。対象は入力の一意性であり、引用をどの版へ合わせるかという判断は変えない。
## 2026-11-30 — Check 498(h2) の取得日

提出日のcacheの取得日が期限内で、判定日より未来でないことを7条件で対照する。実際のアーカイブをCIへ取りに行く検査ではなく、合成入力の判定境界を毎回確認する。
## 記述子の復号境界

Check 489 は raw JSON の同名メンバーが捨てられる前に停止する対照も回す。別 object の同名キーと延べ参照数を正常な対照に持つ。

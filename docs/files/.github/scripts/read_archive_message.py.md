---
file: .github/scripts/read_archive_message.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/census_decision_statements.py / .github/scripts/read_thread.py / LICENSES/rounds/README.md
---

# .github/scripts/read_archive_message.py

## What

公開の月次アーカイブの写しから、file と Message-ID で一意に決まる一通の保存 bytes を出す読み取り専用 CLI。
AI-generated。stdout に From_ 行を含む原文、stderr に元 file の名・SHA-256 と抽出範囲を JSON で出す。

## Why

census の `unquoted-decider.ranked.tsv` は、件名が変わった通も探せるよう file と message_id を持つ。
`review-readings-2.md` §1.257/§1.258 は、件名では拾えなかった通にこの所在情報を追加して引き直した経緯を残す。
`read_thread.py` は開始日と件名で会話を選び、引用や署名を除き語数で省略するため、この一通の原文抽出とは用途が異なる。
新しい読み手も、一覧の所在情報から原文と引用された文の前後へ戻れるようにする。

## How (usage)

```sh
DOSSIER_ARCHIVE_CACHE=/path/to/public-cache python3 .github/scripts/read_archive_message.py \
  --file license-review-2024-September.txt --message-id '<id@example.org>'
```

`--cache /path/to/public-cache` で環境変数の代わりに入力ディレクトリを指定できる。既定は `archive-cache`。
`--file` は月次写しの basename、`--message-id` は一覧にある山括弧を含む単一 ID を引用符で囲む。
ヘッダ名の大小文字と継続行を処理するが、ID 自体の大小文字は変えない。本文や References の ID は使わない。

JSON の `source_sha256` は読んだ写し全体、`message_sha256` は stdout と同じ範囲の hash。
`byte_start` は 0 起点、`byte_end_exclusive` は範囲の直後。`line_start`/`line_end` は 1 起点で両端を含む。
由来は指定されたローカル写しとの対応を表し、公式サーバーから取得したことを認証しない。

## Constraints

- 原文を MIME 復号・再シリアライズしない。LF/CRLF、非 UTF-8 bytes、引用、署名、`>From` を保存時のまま出す。
- 一致が 0 通または 2 通以上なら非 0 終了し、stdout に原文を出さない。同一 ID の二通は、内容が同じでも選ばない。
  複数の Message-ID ヘッダや、後続の通の壊れたヘッダも一意性を確定できない入力として止める。
- Pipermail の `From name at host ...` と通常の `From name@host ...` の区切りを扱い、本文の `From ` 行が escape 済みと
  確認した写しだけを入力する。未対応の From 形式は止めるが、正規の区切りとヘッダにそっくりな未エスケープの本文は
  次の通と判別できない。一般の全 mbox 方言を読めるとはしない。ID も単一の山括弧内 ASCII token に限り、
  旧式の空白入り ID、コメント付きの field、欠落した ID は対象にしない。対応外を見つからない一通へ読み替えない。
- file 名は `license-review/discuss-YYYY-Month.txt`（英語の月名または 01〜12）だけを認め、パス・symlink・通常の
  file でない入力・撤去済み stub を拒む。既存の私信 stub や Git 履歴を検索しない。公開由来と確認した月次写しだけを
  入れること。名前だけで公開許可を認定できず、私信を月次名へ変えて使ってはならない。
- ネットワーク・出力 file の保存・stage・読了台帳の更新はしない。選択の成功は読了、法的な評価、月全体の取得完了、
  保存本文の完全性、承認の見込みを証明しない。引用を掲載するときは従来の原資料保存と照合手順に従う。

## Change impact

候補、順位、会話の切り方、読了の算定は変更しない。新しい読み取り入口だけを追加する。
Check 489 が合成資料で実 CLI を動かし、byte/位置/hash の一致と失敗時に原文を出さないことを検査する。
実コーパスを CI に取得させたり、合成対照を正式な読了の証拠にしたりしない。

## Sources

- [RFC 4155 §2](https://www.rfc-editor.org/rfc/rfc4155#section-2): mbox の実装差と From 行の escape。
- [RFC 5322 §2.2.3 / §3.6.4](https://www.rfc-editor.org/rfc/rfc5322): ヘッダ継続行と Message-ID。

## Audience-specific notes

- **読む人**: JSON の file/hash/範囲を原資料への手がかりにする。抜き出したことと読了を分ける。
- **後任**: 原文を処理しやすい形へ直す場合も、この道具の byte 保存契約は変えず別の処理として扱う。

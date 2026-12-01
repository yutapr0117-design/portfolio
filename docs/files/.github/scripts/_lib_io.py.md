---
file: .github/scripts/_lib_io.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: docs/architecture/check-repository-consistency-map.md §1
---

# .github/scripts/_lib_io.py

**2026-12-01・静的 JSON-LD の context**: `noncanonical_jsonld_contexts` は辞書・配列を辿り、
literal `https://schema.org` 以外の局所 `@context` の位置を返す。ACD の `license` 宣言が
入れ子の設定で無効化・再定義されるのを、語の文字列だけでは検知できないために用いる。
Check 159 が根の context 必須条件と合わせて呼び、doctest の正負対照も実行する。
これはリポジトリの対応形式を検査する関数で、一般の JSON-LD の妥当性判定や語彙の展開は行わない。

## What

CI scripts 共通の純 I/O helper module。`read()` / `read_bytes()` / `extract()` / `csp_sri_hash()` / `now_iso8601()` / `update_webp_xmp_dates()` / `update_mp3_metadata_date()` / `id3v24_frames()` / `strip_js_comments()` / `parse_robots_groups()` / `robots_full_site_disallow()` / `html_attributes()` の 12 public 関数を export。`html_attributes()` は HTML の開始タグの属性を (要素名, 属性名, 値, 原文) で列挙する (名前は小文字化・値は二重 / 一重 / 引用符なしの 3 通り・コメントと script / style の中身は読まない)。2026-11-02 まで Check 242 / 323 は小文字・二重引用符の形しか探しておらず、`ONLOAD="…"` / `style='…'` / `onclick=x` を素通りしていた。`parse_robots_groups()` は robots.txt を RFC 9309 のグループの意味で読む (連続する `User-agent:` 行は 1 グループ・`#` は行のどこからでもコメント)。2026-11-02 まで Check 161 / 342 は行単位の正規表現で読んでおり、行末コメント付きの `Disallow: / # tmp`・`Disallow: /*`・名前付き bot のグループの全サイト拒否・`User-agent: *` の直後に別 agent 行を足した形を素通りしていた。`strip_js_comments()` は JS のコメントを、文字列・テンプレート文字列 (`${}` のネスト)・正規表現リテラルを壊さずに、改行を残した空白へ置き換える (出力は入力と同じ長さ・同じ行番号)。2026-11-01 まで各 Check は「`/* */` → `//`」の 2 段の正規表現で消しており、`//` コメント中の `/*` を起点に main.js の 74 行を消していた。espree のコメント範囲と 80 file 全件で一致を確認済み。

## Why

**2026-11-15**: 456 行で advisory（450）を越えたので、robots.txt の parser（`parse_robots_groups` / `robots_full_site_disallow`）を `_lib_robots.py` へ移した。名前はこの module から export し直すので、読み手の import は変わらない。

`check_repository_consistency.py` の肥大化 (3,500+ 行) を抑え、Plan C で「番号体系の外」にある純関数 helper をここに集約。Phase 2 の C6 derived-value 例外条項の binary 日付同期 helper もここに統合 (6 案 helper 統一)。

`id3v24_frames()` は宣言された tag/frame 長で実 frame と末尾 padding を分ける。日付更新と権利更新が共有し、payload 末尾の NUL を `rstrip()` で削らない。既存の Latin-1/UTF-8 の日付記述子は TXXX の実境界だけで探し、他の frame と音声 tail はそのまま残す。構造 reader と日付 writer の本体は #6018 の同内容を再利用しており、同 PR の Organization 更新への接続は別の差分として保持する。

## How (usage)

```python
# check_repository_consistency.py や update_aio_digests.py / update_binary_aio_organization.py から
from _lib_io import read, read_bytes, extract, csp_sri_hash
from _lib_io import now_iso8601, update_webp_xmp_dates, update_mp3_metadata_date
```

sibling import なので sys.path 操作不要 (`.github/scripts/` 配下に同居)。

## Constraints

- **Check 10**: Python 構文 valid
- **Check 74**: 4 helper API 契約 (read / read_bytes / extract / csp_sri_hash)
- **Check 95**: 3 date helper 存在 (now_iso8601 / update_webp_xmp_dates / update_mp3_metadata_date)
- **Check 481**: JS を走査する Check は `strip_js_comments` を使う (2 段の正規表現 0 件) + helper の fixture 一致

- **ID3 書込範囲**: 先頭の ID3v2.4.0、tag/frame flags がゼロの形式。未対応の版・flags、tag/frame の範囲違反、padding 後の非ゼロを MP3 書込前に停止する。全 frame の意味、後置 tag、音声を検証する汎用 ID3 実装ではない。UTF-16 の AIO 記述子の更新は対応範囲外。
- **Check 489**: 権利更新道具の `--self-test` が一時ファイル上で TCOP / WCOP の欠落補完から日付追加まで実 CLI を回し、NUL payload・音声の保全と冪等性を検査する。#6018 の Organization 道具の自己対照は同 PR の配線に属する。
- 一次仕様: [ID3v2.4 structure §§3.3–4](https://id3.org/id3v2.4.0-structure) の padding/長さ、[frames §§4.3・4.27](https://id3.org/id3v2.4.0-frames) の URL 終端/PRIV の binary payload。

## Change impact

- helper API 変更 → check_repository_consistency.py / update_aio_digests.py / update_binary_aio_organization.py / update_binary_aio_rights.py の caller 全部に影響
- 日付 helper の挙動変更 → C6 derived-value 例外の運用契約に影響 (Check 91)

## Audience-specific notes

### For AI agents
- 役割タグ: `pure-helper`, `lib-io`, `c6-derived-helper`

### For human engineers (新卒レベル)
- ここに共通 helper を集約 — 複数 script で同じロジックを書きそうになったら、ここに移動を検討

### For third parties
- monolithic CI script の安全な解体の第一歩 (純関数 helper の sibling 抽出)

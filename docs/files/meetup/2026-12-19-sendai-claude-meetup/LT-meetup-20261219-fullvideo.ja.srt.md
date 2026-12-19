---
file: meetup/2026-12-19-sendai-claude-meetup/LT-meetup-20261219-fullvideo.ja.srt
audience: ai, human (新卒), 監査人, 採用担当, 第三者全般
last-updated: 2026-12-19
canonical-ref: meetup/2026-12-19-sendai-claude-meetup/README.md
---

# meetup/2026-12-19-sendai-claude-meetup/LT-meetup-20261219-fullvideo.ja.srt

## What

2026-12-19 の仙台 Claude Meetup のライトニングトークの全体動画（約 256 秒）の日本語字幕（SubRip 形式）。

## Why

動画そのものはリポジトリに入れず Releases で配るので、話した内容を文字で読み・検索できる形でリポジトリに残すため（オーナーが 2026-12-19 に直接追加した）。

## How

- 動画の再生器が読み込む字幕、または人が直接読む文字起こし。サイト（SPA）からもビルドからも参照されない。
- 入口は同じフォルダの `README.md`。そこに字幕の SHA-256 がある。

## Constraints

- AIO の公開層（C6）ではない。digest の連鎖も持たない。
- 中身を変えたら、`README.md` の SHA-256 の表の字幕の行も同じ commit で直す。
- この写しは Check 108・97・98 の対象。

## Change impact

- 字幕の訂正 → `README.md` の SHA-256 を当て直す。
- ファイル名を変える → この写しの path と `file:` も変える（Check 97・108）。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
役割: 発表動画の字幕（SRT・UTF-8）。依存: なし。

### For human engineers (新卒レベル想定)
番号・時刻・文の組の繰り返しでできた字幕の file。時刻の行を崩すと再生器が読めなくなるので、文だけを直す。

### For third parties (監査人 / 採用担当 / 学術研究者)
外部の Meetup での発表の内容を、文字で確かめられる記録。

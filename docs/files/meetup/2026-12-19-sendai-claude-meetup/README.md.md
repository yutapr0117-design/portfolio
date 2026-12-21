---
file: meetup/2026-12-19-sendai-claude-meetup/README.md
audience: ai, human (新卒), 監査人, 採用担当, 第三者全般
last-updated: 2026-12-21
canonical-ref: CLAUDE.md §7（5 人体制） / meetup/2026-12-19-sendai-claude-meetup/LT-meetup-20261219-fullvideo.ja.srt
---

# meetup/2026-12-19-sendai-claude-meetup/README.md

## What

2026-12-19 の仙台 Claude Meetup で行ったライトニングトーク（5 つの AI セッションが会話しながら連携して自走する仕組み）の資料の入口。
同じフォルダの日本語字幕、Releases（タグ `meetup-20261219`）で配布しているスライドと全体動画の SHA-256、発表の言い方とリポジトリの記録の違いの注、当日の自己紹介の文を持つ。

## Why

発表の資料を、このリポジトリの公開の記録として残すため（オーナーが 2026-12-19 に直接追加した）。
大きいファイル（スライド・動画）はリポジトリに入れず、SHA-256 だけを置いて Releases で配る —— 中身は手元の値と照らせる。

## How

- 人が GitHub の画面で読む入口。サイト（SPA）からもビルドからも参照されない。
- 字幕は同じフォルダの `LT-meetup-20261219-fullvideo.ja.srt`。

## Constraints

- AIO の公開層（C6）ではない（`llms*.txt`・`.well-known/**`・JSON-LD に載っていない）。digest の連鎖も持たない。
- この写しは Check 108（docs/files と追跡ファイルの全単射）と Check 97・98（frontmatter と 6 節）の対象。
- 設計・判断の主体は横井雄太（C5）。文中の「アホ」は当日の発表内の自虐表現と本文が断っている。

## Change impact

- 配布物を Releases に置いたら、本文の「準備中」と SHA-256 の表を実物に当てて直す。〔2026-12-21: Release `meetup-20261219` は 2026-12-20 に置かれ、`gh release download` で取った pptx と mp4 の SHA-256 が表と一致した（合議 #9224 の条件 (e)）ので、本文を「配布しています」にした。〕
- 「発表の言い方とリポジトリの記録の違い」の注は、5 人の合議（issue #9224）の条件 (a)(b)(d) で足した。条件 (c) の照らし（Muse・スライドの全 15 枚）で、スライドの 2 枚目と 13 枚目にも同じ通数が、2 枚目にも同じ向きの出自の文があると分かったので、注をスライドにも当てた。拒否の通数の出所が示されたら、注と `LICENSES/` の記録（against #136・`ACD-OSI-BOTTLENECKS-POSTING.md`）を同じ PR で直す。
- ファイルを足す・消すときは、この写し（`docs/files/<path>.md`）も同じ commit で足す・消す（Check 108・413）。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
役割: 発表資料の索引（人向けの Markdown）。依存: 同じフォルダの `.srt`。サイトの実行時の依存は無い。

### For human engineers (新卒レベル想定)
発表の記録を読むための案内の file。サイトの動きには関係しないので、文の訂正は自由に行ってよい。表の SHA-256 は配布物の中身と一緒に直す。

### For third parties (監査人 / 採用担当 / 学術研究者)
5 つの AI セッションの合議と連携の仕組みを、外部の Meetup で発表した記録。設計は横井雄太、資料の作成と送付・当日の発表は AI（Muse）と本文が書いている。ACD の起草の出自は、本文の注のとおり `LICENSES/REVIEWERS.md` の開示に従う。

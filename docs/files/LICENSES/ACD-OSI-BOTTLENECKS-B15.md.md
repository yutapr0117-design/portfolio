---
file: LICENSES/ACD-OSI-BOTTLENECKS-B15.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md / LICENSES/README.md
---

# LICENSES/ACD-OSI-BOTTLENECKS-B15.md

## What

承認の阻害要因 B15（主題適格 —— §1.3 の列挙が、2023 年に理事会が挙げた理由に触れるか・OSI 判断依存）の深い分析。2026-12-23 に `ACD-OSI-BOTTLENECKS-EXTERNAL.md` から丸ごと移した。

## Why

`ACD-OSI-BOTTLENECKS-EXTERNAL.md` が 138,720 バイトで byte の advisory（140,000）の手前になり、B15 がそのうち 98 行を占め、いま最も足している節だった（統合の賛成・機械層の OK）。予算を上げて黙らせず、B10・B3・B6・B8 と同じ型で分けた。

## How (usage)

新しい追記はこの file に書く。2026-12-30 に提出対象・適用版・ACD-1.7/1.8 草案を分ける版別主題適格台帳を追加した。切り出し元の file には、ここを指す 1 段だけが残っている。B15 の行（日本語の索引の表と英語の索引）は `ACD-OSI-BOTTLENECKS.md` に残る。

## Constraints

- 本文は切り出しの前と 1 字も変えていない（移した PR に、元の節と新しい file の本文の sha を書いた）。
- 指し先の段は見出しにしない（parser が番号の所有者と読むため）。
- 470d の宣言の無い面の理由の表（`_lib_quotation_faces.py` の `_UNDECLARED_FACE_REASONS470D`）に、この file の名を同じ commit で足した。

## Change impact

- 節を引く文書は、この file 名で引く。分ける前に「`ACD-OSI-BOTTLENECKS-EXTERNAL.md` の B15 の節」と書いた記録は、その時点の在りかとして残す。
- BOTTLENECKS を読む道具は glob（`ACD-OSI-BOTTLENECKS*.md`）なので、この file も読む。

## Audience-specific notes

### For AI agents（次担当）

- 切り出し元へ書き戻さない（byte の advisory を越える）。

### For human engineers（新卒レベル）

大きくなった文書の一部を、別のファイルに分けたもの。

### For third parties / auditors

移したのは置き場所だけで、中身は変えていない。

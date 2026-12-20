---
file: .github/scripts/_lib_pdf_streams.py
audience: ai, human, auditors
last-updated: 2026-12-20
canonical-ref: .github/scripts/pdf_text.py (本体・--self-test / --stream-self-test) / PDF 32000-1:2008 §7.3.8・§7.4
---

# .github/scripts/_lib_pdf_streams.py

## What

`pdf_text.py` の stream の取り出し。`object_streams` と `streams` が Length（直値か間接の整数）で stream の境界を決め、`_decode_stream` が filter を指定の順で解く。対応する filter は ASCII85Decode・FlateDecode・LZWDecode（`_lzw_decode`・9〜12 bit・EarlyChange）。

解けない filter の stream は、filter の名ごとに `UNDECODED` に数える。画像（`/Subtype /Image`・DCT・JPX・CCITT・JBIG2）と xref は数えない。

## Why

2026-12-20 に採掘が見つけた。WIPO Lex の ZA005（南ア実演家保護法 1967・PDF-1.3）は本文の content stream が LZWDecode で、本体は rc 0 で「stream 5・字化け 0」と出しながら本文が空だった。これは無いと黙る型に当たる。

LZWDecode を足すと本体が 1,000 行を越えた（Check 365）ので、この層を分けた。LZWDecode と数え以外は byte の移し替えである。

## How

本体（`pdf_text.py`）は名を import して持つ。本体の `main` は `UNDECODED` を読む。
- 本文が空なら、rc 3 で「解けない filter の stream が在り、本文が空: <名> ×N」と止める。
- 本文が在れば、WARNING で名指して続ける。

自己検査用の `_lzw_encode` は読みには使わない。

## Constraints

予測器（`/Predictor`）つきの DecodeParms は解かない（推測して解かない）。LZWDecode の `/EarlyChange` だけの辞書は読む。

## Change impact

filter を足したら、本体の `--stream-self-test` の組合せと、本体の docstring の「LZWDecode と解けない filter の名指し」の段を直す。画像の filter の除外の集合（`_IMAGE_FILTERS`）を変えると、WARNING を出す PDF の範囲が変わる。

## Audience-specific notes

- AI: 測り。ZA005 では、採掘の使い捨ての解き手と同じ逐語の 7 行が出る。チームの scratchpad の 4 本は、3 モードとも出力が byte で同じ。

---
file: .github/scripts/_lib_webp_rights.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_aio_derived.py (Check 442)
---

# .github/scripts/_lib_webp_rights.py

## What

WebP の正式な XMP 領域から Dublin Core の rights 値を読み取る、Check 442 用の限定 reader。

## Why

従来の byte 検索は、別の chunk の payload 内にある偽の XMP header を選べた。XML の正規表現はコメントや異なる名前空間も rights として採用し、逆に正しい名前空間の別 prefix や文字参照を読めなかった。機械が取得する権利表示と検査結果を一致させるため、格納構造に従って選ぶ。

## How

1. RIFF のサイズ、各 chunk の境界、奇数長のゼロ padding を確認する。
2. 先頭の VP8X が XMP を宣言し、top-level の XMP chunk が1個だけ在ることを確認する。
3. XML として復号・解析し、正式な RDF と Dublin Core の名前空間で top-level rights property を選ぶ。
4. language alternative の各言語の表示文字列を取り出す。コメントや他の属性・property は表示に含めない。適用版との照合は呼出側が行う。

根拠は [WebP Container Specification](https://developers.google.com/speed/webp/docs/riff_container) の RIFF・拡張 header・Metadata と、[Adobe XMP Specification Part 1](https://developer.adobe.com/xmp/docs/xmp-specifications/) の XML/RDF serialization・Language Alternative・Dublin Core rights。2026-12-01 に公式仕様を照合した。WebP は公式ページの直接取得、Adobe Part 1 は公式配布 PDF の検索取得本文による（PDF の直接取得は配信形式の制約でできなかった）。WebP の複数 XMP chunk は reader により先頭以外を無視できるため、このリポジトリでは曖昧さを避けて1個に限定する。

## Constraints

- 画像を復号せず、公開ファイルを書き換えない。MP3 の ID3 reader と独立している。
- XMP packet は1個、rights は top-level Description の無修飾 language alternative という現在の表現を対象にする。別 prefix、XML の文字参照、UTF-16 は読める。修飾値など未対応の RDF 表現は検証不能として失敗し、全 XMP 仕様の不正とは断定しない。
- 全 property、全 RDF 表現、画像フレームの復号可能性を検証する汎用 validator ではない。
- 同じ読取り口に合成値17対照を当て、Check 442c で毎回実行する。合成対照は実ファイルの bytes を変更しない。

## Change impact

権利表示の格納形式を変更するときは reader の対応範囲と正負対照を同時に更新する。読めない形式を byte 検索へ戻して成功させない。

## Audience-specific notes

- **AI**: XML の prefix 名は property の識別子ではない。名前空間 URI と階層を読む。
- **監査人**: 他の chunk に同じ文字列が在っても XMP の権利表示とは認めない。

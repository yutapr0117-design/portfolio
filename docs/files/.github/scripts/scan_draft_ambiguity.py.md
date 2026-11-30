---
file: .github/scripts/scan_draft_ambiguity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.4-DRAFT.txt / .github/scripts/scan_draft_terms.py
---

# .github/scripts/scan_draft_ambiguity.py

## What

草案の文のうち、法的な読みが割れうる型を 11 の型で洗い出す道具（読む候補を出す・止めない）。型: (a) 定義語の小文字の使用、(b) 定義の無い大文字の語、(c) 使われない定義、(d) §15.5 が覆う語の重ね書き（person or entity）、(e) 事実の評価に委ねる基準の語、(f) shall / must / will、(g) 古い指示語、(h) 小項の中の "this Section"、(i) and/or、(j) 優先の連鎖と循環、(k) 免責の条が同じ文書の約束を呑むか（1c の依頼・問い 9 (a) の型）。

## Why

オーナーの依頼（2026-11-16）「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。`scan_draft_terms.py` は条どうしの語の揺れ、`--compare` は試作の差分を見る。変えていない文に元から在る「読みが割れる型」を全体で数える道具が無かった。

## How

`python3 .github/scripts/scan_draft_ambiguity.py [本文]`。2026-11-16 の草案で: (a) 4・(d) 8・(e) 7・(f) 3・(h) 5・(j) 1・(k) 1（§14.1 の "ARISING OUT OF THIS DEDICATION" が §5・§8.6・§12 などの約束 13 条を外していない）、(b)(c)(g)(i) は 0。

本文を省略したときは `scan_draft_terms.py` と同じ `moved_clauses.working_draft()` で未凍結の草案が厳密に1本であることを確認する。最長のファイルを選ばず、0本・複数本は候補表を出す前に非ゼロ終了する。複数の作業草案を比べるときは本文のパスを明示する。条は `moved_clauses.clauses()` で読み、空・条の無い本文を全型0件の報告にしない。`--law` / `--split` も同じ入力検証を通る。

本文のパスを複数指定したときは、先頭だけを掃引せず拒否する。ファイルを開けない・UTF-8 として読めない場合も、候補表を出さず、標準エラーへ理由を表示して非ゼロ終了する。

`python3 .github/scripts/probe_draft_scanners.py` は実 scanner を一時ディレクトリへコピーし、0本・複数本・長い凍結 pointer・1.9/1.10・明示した本文・不正文を対照する。Check 489 でも実行する。候補0件の有効な本文は成功のままとし、実在する草案や正式な読みの結果は変更しない。

## Constraints

どれも候補で、欠陥の証拠ではない。(k) は責任を外す条だけを数える（保証と依拠の否認は約束の違反の責任を外さないので、初版の 26 件の雑音を除いた）。

## Change impact

候補は 1c（試作）、30（反例）、50（法律家への問い）、2f（先例）へ回す。

## Audience-specific notes

- **AI / 後任**: 型を足すときは docstring の一覧と `names` の辞書を同じ commit で直す。

- **--law（2026-11-16・50 の方法の (a)）**: 条ごとに「法に頼る句」（to the extent / applicable law / held invalid / in a jurisdiction / takes effect / irrevocable / waives / 法・法域・裁判所・権利の存否を名指す句）を抜き、5 人の帯（1c §1〜4・30 §5〜7・50 §8〜10・2f §11〜13・9b §14〜16）に分けて出す。2026-11-16 の草案で 39 条・79 句。THIRD §18 に命題を書き出すときの入力。

- **--split（2026-11-18・オーナーの依頼「法的解釈が一意に定まるように」）**: 本文の語が 2 通りに読める候補を 5 人の帯に分けて出す。(p) 代名詞 it / its の前に先行詞の候補が 2 つ以上ある文、(m) 3 項以上の列挙の後ろの修飾（resulting from / in respect of / that / which / held by …・大文字小文字を問わない）が最後の項だけか全体かで割れる所。2026-11-18 の草案で 41 件（§14.1 の "… OR PERSONAL INJURY THAT APPLICABLE LAW DOES NOT PERMIT TO BE EXCLUDED" を含む）。THIRD §19 の入力で、立つかは各帯の人が決める。

---
file: .github/scripts/scan_draft_ambiguity.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/ACD-1.4-DRAFT.txt / .github/scripts/scan_draft_terms.py
---

# .github/scripts/scan_draft_ambiguity.py

## What

草案の文のうち、法的な読みが割れうる型を 11 の型で洗い出す道具（読む候補を出す・止めない）。型: (a) 定義語の小文字の使用、(b) 定義の無い大文字の語、(c) 使われない定義、(d) §15.5 が覆う語の重ね書き（person or entity）、(e) 事実の評価に委ねる基準の語、(f) shall / must / will、(g) 古い指示語、(h) 小項の中の "this Section"、(i) and/or、(j) 優先の連鎖と循環、(k) 免責の条が同じ文書の約束を呑むか（1c の依頼・問い 9 (a) の型）。

## Why

オーナーの依頼（2026-11-16）「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。`scan_draft_terms.py` は条どうしの語の揺れ、`--compare` は試作の差分を見る。変えていない文に元から在る「読みが割れる型」を全体で数える道具が無かった。

## How

`python3 .github/scripts/scan_draft_ambiguity.py [本文]`。2026-11-16 の草案で: (a) 4・(d) 8・(e) 7・(f) 3・(h) 5・(j) 1・(k) 1（§14.1 の "ARISING OUT OF THIS DEDICATION" が §5・§8.6・§12 などの約束 13 条を外していない）、(b)(c)(g)(i) は 0。

(j) の参照の列・範囲・小項目は `scan_draft_terms.reference_targets()` と同じ読み方を使う。
節番号だけの参照は、その節に実在する条へ展開する。`Section X is subject to Section Y` のように
主語が明示されているときは、文を置いた条でなく X の関係として読む。
辺は「下位の条 → 優先する条」に揃え、`subject to` と `prevails over` / `notwithstanding` /
`despite` / `takes precedence over` では向きを反転する。`Section X prevails` も読む。
`does not narrow/limit/affect/reduce` は句の一覧に残すが、非干渉を優先の辺へ変えない。
`not subject to` / `does not prevail over` など直前で否定された句は、肯定の優先関係として拾わない。
`not only subject to` のように関係を否定していない形は残す。

本文を省略したときは `scan_draft_terms.py` と同じ `moved_clauses.working_draft()` で未凍結の草案が厳密に1本であることを確認する。最長のファイルを選ばず、0本・複数本は候補表を出す前に非ゼロ終了する。複数の作業草案を比べるときは本文のパスを明示する。条は `moved_clauses.clauses()` で読み、空・条の無い本文を全型0件の報告にしない。`--law` / `--split` も同じ入力検証を通る。

本文のパスを複数指定したときは、先頭だけを掃引せず拒否する。ファイルを開けない・UTF-8 として読めない場合も、候補表を出さず、標準エラーへ理由を表示して非ゼロ終了する。

`python3 .github/scripts/probe_draft_scanners.py` は実 scanner を一時ディレクトリへコピーし、0本・複数本・長い凍結 pointer・1.9/1.10・明示した本文・不正文を対照する。Check 489 でも実行する。候補0件の有効な本文は成功のままとし、実在する草案や正式な読みの結果は変更しない。

## Constraints

どれも候補で、欠陥の証拠ではない。(k) は責任を外す条だけを数える（保証と依拠の否認は約束の違反の責任を外さないので、初版の 26 件の雑音を除いた）。

(j) は認識できた明示の主語・参照・接続句から作る候補のグラフで、法的な優先関係を確定しない。
条件付きの文や、主語を省略した小項目の関係は原文を読む。小項目の参照を親条へ丸めないので、
親条が小項目を指すだけで自己循環にはしない。逆向きなど展開できない範囲は表の前に STOP (exit 2)。
(r) の否定条件は `cannot` も読む（2026-12-01）。登録済みの草案 §9.2 mutation が戻す `If it cannot be reformed or enforced` を、`Check 468ab` 自身が拾う。`cannot` だけで `or / nor` が無い条件や、否定の無い列挙は、この型の候補に増やさない。probe は複数文字の下位番号まで帰属させるので、語数や幅の error をこの捕捉の代わりには数えない。

2026-12-01（JST）の (k) 訂正: 同じ節に約束の条番号が現れるだけでは、免責の例外として数えない。
免責自身の節・項を主語にした `does not limit` の文から、違反の責任について挙げた条番号を読む。§14.2 の連続した文と §8.2 の列挙の両方を扱う。
約束の側も、その undertaking / covenant / promise が免責に `is subject to` と明示する場合だけ扱いが決まったと数える。
単なる案内、別の節の例外、免責を約束の違反へ広げる文では候補が残る。既知の構文を拾う検査であり、法的効力や未知の言い回しを判定しない。
2026-12-05 の (k) 拡張: 約束の集合に、本文が自分で約束と名指す条（7.4 の *the covenants in Sections …*）を足した。主語の型（*Dedicator covenants* / *will not* ほか）に当たらない約束 —— 議題 90 の T209 の 3.1（*and will make none*）—— は、8.2(c) の例外の列から落としても黙っていた（統合の依頼）。main の草案では名指す条がすべて主語の型でも拾えるので、いまは何も変わらない。対照: 7.4 の 5.3 を 4.1 に替える mutation を、新しい形は 468ab で捕まえ、前の形は黙る。

`limiter_gaps` は Check 468ab も使う。`python3 -m doctest .github/scripts/scan_draft_ambiguity.py` で、参照だけを足した場合と例外の否定を消した場合が候補を消さないことを再現できる。
2026-12-01（JST）の (r) 訂正: 否定と `or` / `nor` を含む条件句は、`Section 14.1` の点で切らず、文の区切りまで読む。
160 字を超える条件句と全大文字の条も同じ対象にする。条件句の後の主文にしか否定がない場合や `whether or not` は数えない。
`negated_condition_hits` は Check 468ab も使うため、表記だけを変えて候補が 0 になる抜け道を閉じる。
`python3 -m doctest .github/scripts/scan_draft_ambiguity.py` で、条番号・長い条件・全大文字と、対象外の主文の否定を対照にできる。

## Change impact

候補は 1c（試作）、30（反例）、50（法律家への問い）、2f（先例）へ回す。

`python3 -m doctest .github/scripts/scan_draft_terms.py .github/scripts/scan_draft_ambiguity.py` を実行し、
実 CLI でも、同じ優先順を両側から述べた対照が循環にならず、互いに下位となる対照が循環になることを確認する。
2026-11-30 の変更は過去の候補件数や凍結本文を書き換えない。

## Audience-specific notes

- **AI / 後任**: 型を足すときは docstring の一覧と `names` の辞書を同じ commit で直す。

- **--law（2026-11-16・50 の方法の (a)）**: 条ごとに「法に頼る句」（to the extent / applicable law / held invalid / in a jurisdiction / takes effect / irrevocable / waives / 法・法域・裁判所・権利の存否を名指す句）を抜き、5 人の帯（1c §1〜4・30 §5〜7・50 §8〜10・2f §11〜13・9b §14〜16）に分けて出す。2026-11-16 の草案で 39 条・79 句。THIRD §18 に命題を書き出すときの入力。

- **--split（2026-11-18・オーナーの依頼「法的解釈が一意に定まるように」）**: 本文の語が 2 通りに読める候補を 5 人の帯に分けて出す。(p) 代名詞 it / its の前に先行詞の候補が 2 つ以上ある文、(m) 3 項以上の列挙の後ろの修飾（resulting from / in respect of / that / which / held by …・大文字小文字を問わない）が最後の項だけか全体かで割れる所。2026-11-18 の草案で 41 件（§14.1 の "… OR PERSONAL INJURY THAT APPLICABLE LAW DOES NOT PERMIT TO BE EXCLUDED" を含む）。THIRD §19 の入力で、立つかは各帯の人が決める。

- 2026-12-23（機械層）: 型 (k) の免責の条の 2 関数（`limiter_gaps`・`limiter_general_only`・199 行）を、本文を 1 字も変えずに `_lib_ambiguity_types.py` へ移した。832 行が advisory 875 の手前に来て、議題 125 の型 (v) を足す前に、予算の表が決めていた形（予算を上げず、型ごとの関数を `_lib_ambiguity_types.py` へ移し re-export する）で分けた。同じ名をこの file が出し直すので、Check 468ab と measure_pr_tree の読みは変わらない。引数なし・`--law`・`--split` の出力は旧と byte で同じ。636 行になった。
- 2026-12-23（機械層）: 型 (v)（直列のカンマの無い列の最後の項の *with X and Y*）を足した。判定は `_lib_ambiguity_types.list_tail_absorption_hits` で、ここは同じ名で出し直し、出力の (v) の段を持つ。

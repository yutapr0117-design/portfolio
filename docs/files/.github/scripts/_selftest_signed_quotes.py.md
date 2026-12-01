---
file: .github/scripts/_selftest_signed_quotes.py
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py / .github/scripts/checks_ci_verify.py
---

## What

逐語照合の実CLIで、独立した数値の符号を消して賛否の逆転を見逃さないことを17条件で検査する。

## Why

2012-03 の Russ Nelson 氏の条件つき賛否は `+1 or -1 if ...` と保存されている。約物を一律に落とすと、どちらかの符号を反転・省略しても「確認できた」になる。原本を変えず、一時的な引用の変異を検出する。

## How

`python3 .github/scripts/_selftest_signed_quotes.py`。実ドシエの該当引用と保存された2分冊を一時rootへコピーし、`--all-italics --root` の確認件数を読む。元の引用、両方向の反転・交換・条件側の符号欠落、数値変更、Unicode minus、行の折返しを対照する。合成した数値・小数・括弧と、通常の単語ハイフン・版番号・日付も同じCLIで検査する。

## Constraints

HTTPは呼ばず、取得cacheは空の一時ディレクトリを使う。正式な引用・保存原本・manifestを変更せず、入力のpath→SHA-256不変を検査する。これは保存済みの引用と検出器の対照で、元公式アーカイブの新規取得・全資料の読了・全引用の正確性の確認ではない。通常CLIは未確認を報告しても終了0を返すため、終了コードだけで合格にせず確認/未確認の両件数を読む。

## Change impact

Check 489 が17/17と終了0を要求する。実入口の引用数とquote→entry_key集合SHAも返す。正規化の変更によって既存の確認hashを新しいhashへ自動で書き換えることはない。

## Audience-specific notes

監査人は各条件の引用、件数、標準出力と入力不変の証跡を確認できる。数値直前の符号を扱う範囲に限り、任意の記号の意味や帰属の妥当性を判定する検査ではない。

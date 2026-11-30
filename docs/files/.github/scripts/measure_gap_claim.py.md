---
file: .github/scripts/measure_gap_claim.py
audience: ai, human (新卒), 監査人, OSI license-review participants, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.submission.md §B.0 (この script を「the command is in the repository」と述べている面) / LICENSES/AS-OF.md (測定結果と検証日) / LICENSES/ACD-OSI-BOTTLENECKS.md B10
---

# .github/scripts/measure_gap_claim.py

## What

**ACD-1.0 が主張する gap を、SPDX License List の `isOsiApproved` 全件に対して測る script。**
出力は主題語ごとの件数（`machine learning` / `text and data mining` / `machine-generated` /
`subsist`）と、**`output` が `patent` の 250 字以内に現れるライセンス数**（§8.4 の枝）。

**2026-11-11 から、向きつきの語族も出す**（portfolio-aa の依頼）: §2.4 / §4.4 の *independent(ly) of* と
*fallback*、§2.5 の *estoppel / estopped*・*consideration*・*rely / reliance*。これらは承認済みの本文にも
現れるが**逆の向きで**現れる（*estoppel* は「黙示の許諾を生まない」の列挙に、*consideration* は
「条件の対価」に）ので、語の有無ではなく文ごとに向きを仕分けて、向きごとの本数を出す。
入力は SPDX（既定・ネットワーク）のほかに `--texts DIR`（census の cache と同じ `<id>.txt`）と
`--wp-json F…`（opensource.org の WP API の license ページ。取得元は `https://opensource.org/wp-json/wp/v2/license?orderby=modified&order=desc&per_page=100&page=N` で、道具は取得しない。出力に入力 file の sha256 の先頭と取得元を出すので、取得の記録と結べる）を取れる。2026-10-17 取得の WP 126 本では
*independent(ly) of* 4 本はすべて別の向き・*fallback* 0・*estoppel* 7 本はすべて黙示の許諾を否定する向き・
*consideration* 6 本のうち 5 本が条件の対価・信頼を目的と述べる本 0（portfolio-aa の手の測定と一致）。

## Why

**§B.0 は審査者に *"That claim is measurable, and I measured it … The command is in the
repository."* と述べる。** その約束は**実際に走るものが在って初めて真**である。
2026-09-10 に §B.0 を断定から測定へ書き換えたとき、**約束だけが先に入った**ので同じ日に足した
（#122 / #123 と同じ族 ——**検証可能ですらない約束を、入口や送信面に置かない**）。

## How

- SPDX の公開 JSON（index + 各ライセンス詳細）を取得し、`licenseText` の改行・連続空白・タブを 1 空白にそろえ、小文字化して部分文字列で検索。行末のハイフンは保持して次行の語へつなぐ（`machine-` の後で折り返した `generated` も同じ複合語）。取得元の折返しだけで `machine learning` や `data mining` が 0 件にならないようにする。検索語と句読点は変えない。
- **正規表現ではなく素の部分文字列**にしてある ——**検出器が凝るほど、外れたときに気付きにくい**
  （2026-09-10 に pipermail の折り返しヘッダで実証した）
- `--verbose` で該当 `licenseId` も出す
- 向きの仕分けは文（`.` / `;` で切る）ごとに、語族の向きの正規表現を上から当て、どれにも当たらない文は `other`。
  **語族の語を持つ本はどれかの向きに必ず入る**ので、仕分けが外れても本が数から消えない（総数と `other` が見える）
- **`--self-test`**: 承認済みの本文（EPL-2.0 / APSL-2.0 / GPL-2.0）と ACD-1.4 草案から逐語で取った 9 文を仕分け、
  期待どおりの向きに落ちるかを確かめ、空の母集団・空本文・重複 ID・改行を含む語・ハイフンで折り返した主題語と向き・正常なゼロ命中も試す。ローカル/WP/SPDX の入力の正常系と拒否経路も17対照で確認する（計32対照・ネットワーク不要）。**Check 476d が consistency でこれを走らせる**
- **本文を読めない行があれば件数表を出さず exit 1**。取得例外のほか、SPDX の `licenseText` 欠落、WP の `content.rendered` 欠落・非文字列・可視テキストが空、空白だけのローカル本文も未測定として止める。一部だけ読めた集合のゼロ件を全件での不在として表示しない。
- 空集合、存在しない `--texts` ディレクトリや引数欠落、ID 欠落・重複、不正な WP JSON、両方の入力モード指定は exit 2。同じ WP ページを二度渡して件数を膨らませることも防ぐ。入力の失敗は stderr の `STOP` で示す。

## Constraints

- **ネットワークが要る。CI では走らせない** ——外部サービスへの定期取得は壊れやすい（`CLAUDE.md` §7）
- **測っているのは語の有無であって効果ではない。** permissive ライセンスは「すべての利用」を
  許すことで機械学習を暗黙に許している ——**script の出力自身がその但し書きを印字する**
- 結果を引用するときは **SPDX List の版と取得日を併記する**（`AS-OF.md` の規律）
- `--texts` / `--wp-json` で全件と呼べるのは渡した集合の全件。この入力検査だけで、保存していないページを含む承認済みライセンス全数の網羅を証明しない。

## Change impact

向きの正規表現を変えたら `--self-test` を走らせる（Check 476d が RED になる）。**主題語の検索は素の部分文字列のまま**で、向きの仕分けだけが正規表現である —— 凝った検出器の外れに気付けるよう、向きは自己試験の文で縛った。

検索語を足す/変えると、`AS-OF.md` と §B.0 の記述が実測とずれる。**語を変えたら両方を同じ増分で直す。**

## Audience-specific notes

- **審査者**: §B.0 の主張はこの 1 コマンドで再現できる。**限界も同じ出力に印字される**
- **後任 AI**: 引用する前に**走らせ直す** ——SPDX List は版が上がる（`AS-OF.md` の「動く数」の族）
- **監査人**: 本文欠落は exit 1、集合の不備は exit 2。どちらも件数表を出さないので `STOP` と入力を確認する。

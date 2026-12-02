---
file: LICENSES/ACD-1.5-CLAUSE-REFERENCE-DRAFT.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt / LICENSES/ACD-1.4.clause-reference.md / LICENSES/CLAUSE-MAP-1.4-1.5.tsv
---

# LICENSES/ACD-1.5-CLAUSE-REFERENCE-DRAFT.md

## What

縮約した 1.5 草案（10 節 52 条）の逐条の下書き。条ごとに「1.4 のどの条から来たか」「何を定めるか」「なぜ必要か / 1.4 との差・逆側」を 1 行で書く。

## Why

条番号が 1.4 と全部違うので、1.4 の逐条と入口の条番号が草案と食い違う。凍結の前に条ごとの行を揃えておく（議題 16 の後の付け替え）。

## How

草案から条番号を抜き出して 52 条と一致することを機械で確かめ、1.4 の条の列を `CLAUSE-MAP-1.4-1.5.tsv` と突き合わせた（2026-11-24）。由来の errata と試作の経緯は 1.4 の逐条の行が持ち、ここでは繰り返さない。

## Constraints

§2.3(b) の比較は、学習の有無だけでなく teaches or embodies と extracted の肢にも当てる。1.4 より狭いとする場面をこの要件で特定する。

- 本文が勝つ。齟齬があれば本文に合わせてこの file を直す。
- 法的効果を確立したものとして書かない。

## Change impact

- §2.5 の説明では現行の (a)〜(d) を使う。(a) の Covered Rights の除外、(d) の請求の要件、§6.4 の許可を与えない規則を区別し、旧草案の二つの肢を現在の構造として説明しない。

- §10.4 の識別の約束は、Work の内部だけでなく Work と一緒に供給される対象外の素材を含む。逐条の「Work に」を本文の *with the Work* に合わせ、Work に伴う識別の形と Dedicator 側の約束であることを示す。

- §5.1 の N1 の説明は、Result について義務を課す理由の限定であって、秘密保持や hosting の契約を種類ごと除外する規則ではない。Work の枝、Result の枝、§5.4・§5.5 の例外を分けて照合する。

- §6.3 は Dedicator に関する虚偽表示を特定し、元の通知の保持等を虚偽としない本文内の規則を、表示内容の真実性や外部の法的請求の不存在の保証にしない。§2.2 が除外されないことも、その許諾の対象範囲と分けて説明する。

- §10.5(c) の新版の番号・識別子の確認では、現在または過去の Steward が公表した本文を比較対象にする。現・旧 Steward の公表でない第三者の改変本文まで数える説明に広げない。
- 草案の条文を変える commit では、その条の行を同じ commit で直す。
- 1.5 を確定してこのリポジトリに適用する日に、この file を `ACD-1.5.clause-reference.md` へ改名する —— Check 464b は適用中の版の逐条を `ACD-<版>.clause-reference*.md` の名で読み、無ければ「逐条が見つからない」と鳴る。確定の道具（prepare_version_freeze.py）は逐条を改名しない（1.4 は 2026-11-23 の合議の小議題 3a で手で行った）。

## Audience-specific notes

- **ai**: 条文を変えたら、この file の行と `CLAUSE-MAP-1.4-1.5.tsv` を同じ commit で直す。
- **human (新卒)**: 1.4 の条番号しか分からないときは 2 列目で引く。
- **監査人**: 由来の errata は `ACD-1.4.clause-reference.md` の対応する行から辿る。
- **第三者全般**: 読みの記録であって、法律家の判断ではない。

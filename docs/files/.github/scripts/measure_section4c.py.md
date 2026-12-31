---
file: .github/scripts/measure_section4c.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.submission-reference.md (§4c の表) / LICENSES/ACD-1.1-CHANGELIST.md (§0.13 確定手順) / .github/scripts/checks_license_self_reporting.py (Check 460 face (n))
---

# .github/scripts/measure_section4c.py

## What

**提出パケット §4c の「機械で確かめたこと」を、任意の版について測り直す道具。** 定義語（数・第1節以外の定義・未使用・最少使用回数）、
節の連番、非 ASCII バイト、内部 `Section N.M` 参照の解決、authoritative language の条、本文の `shall` / `must`、
条数と語数、記述子の `clause` の解決を 1 回で出す。

## Why

§4c は「弁護士が読んでいない」への答えで、**後継版も同じ機械監査を通る**ことを 1 行で主張する。その行は版を
確定するたびに手で測り直していた。版を指定すれば、提出候補も次の草案も同じ手順で測り直せる。

## How

```sh
python3 .github/scripts/measure_section4c.py        # 現行草案（導出）
python3 .github/scripts/measure_section4c.py 1.4    # 版を指定
python3 -m doctest .github/scripts/measure_section4c.py
```

1.0 で回すと §4c の記録値（定義語 10・最少 3 回 = Contribution と Machine-Generated Material・節 16・非 ASCII 0・
§15.8・記述子 33/33）と一致する —— 道具の較正はこれで取った。

記述子は集計表を出す前に共有 `loads_descriptor` で読む。同じ object 内の重複メンバーは最後の値に縮めず、stderr と非0で停止する。別 object に繰り返される条参照の延べ数と、まだ記述子が無い版の扱いは保持する。

## Constraints

- 版を省いた場合は quote_drift と共有する選択関数で、凍結案内を除いた草案を1件に定める。0件・複数件は監査表を出す前に失敗する。版を明示した場合は従来どおりその版を測る。
- Check 460 (n) は `SUBMISSION-TARGET` の版で §4c の数値 5 個を照合する。定義は条の冒頭で数えるので、1.4 では 10 個。この道具は §16.5 の途中の定義も拾い、11 個と表示する。
- 本文は区切り線（`-` × 80）より後から `END OF TERMS` の前まで。草案の状態ブロックと末尾の注記は本文に数えない（語数は本文と file 全体の両方を出す）。従来含めていた終端の3語も本文語数から外れる。過去の表を再測定した値として読み替えない。
- 定義は条文内の `"語" means` を拾い、第1節に限定しない。定義した条を番号で除いて使用回数を測る。冠詞 `The / the` だけは文頭の大小を同じに扱い、他の綴りの大小は保持する。0語でも測定を中断しない。
- 内部参照は `Sections 1.1, 1.2, and 1.3` の末尾も、`to / through / – / — / -` の範囲の中間も含める。段の範囲は同じ条の `(a)`〜`(c)` を展開し、引用先にその段があるか確認する。数字の長い参照を短い条番号へ切り詰めない。
- 参照件数は範囲を展開した対象の延べ数、括弧内は重複を除いた対象数である。逆向きや条と段を混ぜた展開不能な範囲は、部分的な監査表を出す前に exit 2 で停止する。
- 本文の条見出し（行頭の空白2個に続く `N.M`）が同じ番号を二度使うと、本文と記述子の参照先を一つに定められない。後の条で上書きせず、重複した番号を stderr に示し、表を出す前に exit 2 で停止する。同じ条を何度も引用することは許す。
- 番号付きの節・条を読めない入力も exit 2 で停止する。定義語が0個の有効な条文と、条文を読み取れなかった状態を分ける。
- authoritative language は「authoritative」の語で決める（English + translation で探すと §16 の翻訳の文を拾った）。
- 記述子が存在する場合は、表を出す前に `_lib_descriptor_references` で版・clause の型・非空性を照合する。
  不正な JSON、別版、非文字列の clause や空の参照集合は exit 2 とし、「参照0件・本文に無い0件」と表示しない。
  記述子をまだ作っていない場合の表示は保持する。参照の延べ数は重複を除かず、従来どおり数える。
- この書式検査と、読み取れた参照先の実在は区別する。項目 8 は参照の延べ数と本文に無い番号の種類数を示す。実在を検査するのは 1.0 では Check 451a、他の版では 451d。
  終了コード0は法的正しさや提出可能性の判定ではない。`measure_descriptor_carryover.py --self-test` の
  20対照が、この入口にも架空の不正な記述子と正常・未作成の対照を通す。
- 内部参照は `Section` / `Sections` の大小文字、折返し、Oxford comma を含む列挙の末尾まで読む。節番号と条番号が混在する列も読み、`N.M` の条への参照を数える。同じ節の `to` / `through` の範囲は中間の条も数えて存在を確かめる。節をまたぐ範囲・逆向きの範囲・節番号と条番号の範囲は未測定として名指し、終了コード 1 にする。両端だけを照らして「すべて解決」と読ませない。
- この参照の読み手は `measure_citation_drift.py` と共有する。`§` と日本語の列挙・範囲記号も読む。drift 側で既知の条の集合を渡したときだけ、節をまたぐ範囲や節番号を含む範囲の中の実在する条も候補にする。
- 英語正文を直接定める文型を探す。1.0〜1.4 の `English is the authoritative language` と1.5 の `This English text prevails over any translation` を読む。翻訳に英語優先の表示を求める別の文は拾わない。語で探す候補であり、法的効果を判定するものではない。`python3 -m doctest .github/scripts/measure_section4c.py` で両文型と翻訳の表示・一般的な英語案内の対照を実行できる。

## Change impact

§4c に行を足したら、ここにも測る項目を足す。出力の件数は版で変わるので、この doc には書かない。

## Audience-specific notes

- **AI**: 版確定の日に回し、§4c の「successor」行を出力で書き換える。
- **監査人**: 1.0 で回して記録値と一致することが、道具自体の検証になる。

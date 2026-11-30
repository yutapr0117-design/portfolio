---
file: .github/scripts/add_law_snapshot.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / .github/scripts/sync_stated_counts.py (runbook §9 の数を書き直す)
---

# .github/scripts/add_law_snapshot.py

## What

法令の条を WebFetch で取得した逐語の片、または PDF から手元で抽出したテキストを、`LICENSES/rounds/<日付>-<slug>-snapshot.txt` に写しとして置く一式（写し・mirror doc・
rounds/README の在庫表の 1 行・runbook §9 の数）を 1 回で行う手回しの道具。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の
sha256・当てる ACD の版と条を書く。

## Why

2026-11-20 の 5 人の分担（関連法令の一次資料を読む）で、法令の写しを多く置く。それまでの写し（2026-11-16〜18 の約 20 本）は
手で置かれ、取得の時刻・条の範囲・本文の hash が無く、「どの文をいつどの条だけ取ったか」を後から確かめられなかった。

## How

取得はこの道具の外で行う（自走では curl などの直接取得が許されていない）。条ごとに `===== <法令の名> <条> (<見出し>) =====` で
区切った本文ファイルを作り、`--articles` と区切りの見出しを照らして、挙げたのに無い条・挙げていない区切り・逐語の片の無い区切りが
あれば止まる。`--clauses` の条が作業中の版の草案（凍結した版は外す）に無ければ止まる。凍結した版の番号を渡すときは `--clauses-of 1.4` —— その本文で条を確かめ、ヘッダに「ACD-1.4 Sections …（ACD-1.5 draft Sections …）」と CLAUSE-MAP で草案の番号を添える（2026-11-30・7f: 1.4 の番号を渡すと 1.5 を名乗った）。PDF から手元で取り出したときは `--pdf-tool "pdftotext 24.02"` —— Retrieved と Form に加え mirror doc の What / How も、道具名を含む「モデルを通さない手元の取り出し」として書く。WebFetch 経路の記録を混ぜない。`--dry-run` は何も書かず、ヘッダ（Retrieved・Form・Applied to）を出す。

条の照合は番号全体と条を示す接頭辞を当てる。`§17` や裸の `17` を `17 U.S.C. §203` の編番号、`§1988` を法律の制定年、`第17条` を平成17年として受け付けない。`§`・section・article・s.・art. の後の番号と、日本語の `第…条` を照合する。`§20` を `§203`・`§20.3`・`§20-3`、`第2条` を `第20条`、`§305` を `§305c` の一部として受け付けない。`§20(1)` のような小項目と文末のピリオドは引き続き読める。`python3 -m doctest .github/scripts/add_law_snapshot.py` で境界例を実行できる。見出しの番号を照らす検査であり、引用の内容の正しさは原文との照合が必要。

## Constraints

WebFetch 経路はモデルを通した逐語の片、PDF 経路は手元で取り出したテキスト層を保存する。どちらもバイト単位の原資料の写しではないので、選んだ経路をヘッダの Form と mirror に記し、sha256 は写しの本文の hash で原文の hash ではないと明記する。1,000 行を越える写しは止まる（Check 365）。

slug はパスでなく英数字・`.`・`_`・`-` のファイル名部品。既存の写し・裏面（切れた symlink を含む）や不足した出力ディレクトリは、最初の書込み前に止める。作成後の stage・件数同期・未 stage ファイルの確認が失敗すれば exit 1 とし、完了とは表示しない。書込み開始後の失敗は自動で巻き戻さないため、表示に従って途中のファイルと index を確認する。

## Change impact

写しの名を §18 の行・jurisdictions の段に書く。rounds/README の在庫表の形（日付の列）を変えたら、差し込みの位置の計算を直す。

## Audience-specific notes

- **監査人**: ヘッダの URL から原文を開き、片を当てて確かめられる。

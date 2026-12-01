---
file: .github/scripts/moved_clauses.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md (合議の記録・議題 16) / .github/scripts/make_redline.py (凍結した版どうしの語の差)
---

# .github/scripts/moved_clauses.py

## What

2 つの本文（file・git の版・作業中の草案）の条ごとの本文を空白を畳んで比べ、動いた条・新しい条・消えた条を出す手回しの道具。`--ledger` は、台帳の行が名乗る判定の本文（`本文 <commit>`）の後に動いた条の行だけを出す。`--effect-diff` は、凍結の門「効果の差の読み」の記録（`LICENSES/ACD-N.M-EFFECT-DIFF.md` の印）が、いまの候補の本文についてのものかを見る（`prepare_version_freeze.py` も同じ関数で、満たされなければ止まる）。`--refs` は、動いた条を参照する（自分は動いていない）条を添える。

## Why

判定は判定した日の本文についての事実で、条が動けばその行は当て直しが要る。1.5 の書き直し（2026-11-24）では 1 日に本文を 37 回固定し直し、誰の判定が動いた条に当たるかを手で diff を読んで 1 人ずつ知らせた。

## 門の印（`--effect-diff`）

`<!-- EFFECT-DIFF: base=ACD-1.4 commit=<候補の commit> body-sha256=<候補> readers=2 read-sha256=<読んだ固定> reapplied=none|2.3,5.6 high=0 unsorted=0 -->`

独立の読み手が 2 体以上・HIGH 0（`ACD-N.M-GATE.md` に合格の結果が在る版では、結果の listed-high と同じ実数）・仕分けの無い差 0・候補の本文の sha が草案と一致。読んだ固定が候補と違うなら、動いた条を当て直した列（reapplied）が要り、10 条を超えれば読み直し（議題 24）。

## How (usage)

```bash
python3 .github/scripts/moved_clauses.py <commit> --refs
python3 .github/scripts/moved_clauses.py --effect-diff
python3 .github/scripts/moved_clauses.py --ledger LICENSES/ACD-1.5-UNIQUE-READING.md
```

終了コード: 動いた条（または当て直しの要る行）が在れば 1、無ければ 0、本文を読めなければ 2（空の本文を「全部動いた」と読まない）。

## Constraints

- 裸の `<rev>`（commit・tag・branch）は最初に commit へ解決し、その tree の `LICENSES/ACD-N.M-DRAFT.txt` を調べる。先頭行に `HAS BEEN FROZEN` を持たない草案が唯一の場合だけ読み、0本・複数本なら本文比較を出さず exit 2。現在の作業ツリーの草案名・未commit変更・草案の有無を過去の選択へ混ぜない。明示 `<rev>:<path>`・file の入力と、AFTER 省略時に現在の作業中草案を読む規則はそのまま。条番号を版の間で自動対応させる機能はなく、出力は番号ごとの文の比較である。
- 台帳の行は `- §N.M … | …` の形で、行のどこかに `本文 <commit 7 桁以上>` を持つこと。持たない行は「名乗らない行」として数だけ出す。
- `--refs` は変更・新設・削除された条について、変更されていない条からの参照を出す。`Sections 2.2 and 2.3` の後方の条や、列・範囲・小項目を含む参照も対象。小数点で走査を止めない。`python3 -m doctest .github/scripts/moved_clauses.py` で抽出の回帰例を実行できる。
- `--ledger` は行頭の列・範囲の各条を比較する。判定時と現在のどちらにも存在しない条を、二つの欠落値が等しいため「変化なし」とは扱わず、照合不能 (exit 2) とする。番号の部分一致と逆向きの範囲も拒否する。本文欄の引用は、その行が判定対象として名指す条の列へ混ぜない。
- 条の中の段 (a)〜(e) は条に含めて比べる。折り返しだけの差は動いたと数えない。

## Change impact

読むだけの道具なので、本文・台帳を書き換えない。CI は一時 Git の実 CLI 対照を回す。抜き出しの形（行頭 `^  N.M `・区切り線）を変えると、全部の条が「動いた」か「読めない」になる（読めないときは終了コード 2）。

## Audience-specific notes

- **新卒**: 「この行の判定は、いまの文についての判定か」を確かめる道具。
- **監査人**: 台帳の行が古い本文についてのものでないことを、行ごとに再現できる。
- **エンジニア**: Check 489 は `_selftest_revision_draft.py` の一時 Git と実 CLI の23条件を回す。実際の台帳や正式な読みを実行・更新する対照ではない。

## Touch points

`LICENSES/ACD-*-DRAFT.txt` を読むだけで、書き換えない。

## Related

- `.github/scripts/make_redline.py`（凍結した版どうしの語の差。述べ直した版をまたぐ差は止まる）
- `LICENSES/CLAUSE-MAP-1.4-1.5.tsv`（条がどこへ動いたか）

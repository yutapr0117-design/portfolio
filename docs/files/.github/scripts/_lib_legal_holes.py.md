---
file: .github/scripts/_lib_legal_holes.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_gate.py (Check 504 の ADVISORY の枝) / LICENSES/ACD-1.6-DRAFT.txt (照らす草案)
---

# .github/scripts/_lib_legal_holes.py

## What

束 L の台帳（`LICENSES/ACD-<草案>-LEGAL-HOLES.md`・法的な隙と矛盾）の行を読み、状態の列を数え（開いている / 閉じた / 残る・型ごと）、行ごとに照らす: 状態の語が 4 つの形のどれか、法源で閉じた行の一次の法源の欄が rounds/ の在る写しを名指すか、閉じた行が名指す試作 T<n> が試作の冊に在るか、条の欄の §N.M と (x) が草案に在るか。Check 504 の ADVISORY の枝。

## Why

オーナー（2026-12-04）「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81（甲）で台帳を全数で置き、門の前に閉じると決めた。ドシエの規律（写しの無い法源で「穴でない」と書かない・閉じ方の 2 語）を記憶に委ねず行ごとに機械が照らす。

## How (usage)

- `python3 .github/scripts/_lib_legal_holes.py` —— いまの草案の台帳の数と外れ
- `python3 .github/scripts/_lib_legal_holes.py --self-test` —— 16 対照（Check 489 の表・Check 504b の自己検査にも入る）

## Constraints

- 案の欄の T<n> は照らさない（これから出す試作を先に名指してよい）。照らすのは閉じた行の状態の欄だけ。
- 台帳が無い版では照らさない（OK で「置かれていない」と出す）。

## Change impact

状態の語の形を変えるときは、ドシエの台帳の冒頭の「状態の語」と STATE の正規表現を同じ PR で直す。BLOCKING にするかは議題 81 の精度の後に合議で。

## Audience-specific notes

- ドシエ: 行を閉じる PR の前に `python3 .github/scripts/_lib_legal_holes.py` を回す。

**2026-12-05（議題 82 の後・統合とドシエ）**: 「残る」は 2 つの形だけ —— `残る（政策で残す: <理由>・議題 N）`（語で閉じられるのに閉じないと選んだ行。議題 N が合議の記録〔ACD-*-CHANGELIST*.md の「| 日付 | N. …」の行〕に在ること）と `残る（語で閉じない: <理由>）`（法の限りが残る行。一次の法源の欄が rounds/ の在る写しを名指すこと）。括弧の無い「残る」は外れ。数えも 2 つに分ける（入口で「閉じた N・残る M」と書くときに、選んだ残りと法の限りの残りを区別する）。

**2026-12-05（L4 の覆い）**: 効果を法に預けた語（to the fullest extent the law permits / so far as the law / waives / irrevocab / statute / liab ほか）を持つ条（第 1 節の定義を除く）のうち、台帳の型に L4 を持つ行の「条」の欄が覆わない条を、504 の台帳の枝の OK の文に数えて並べる（外れにはしない —— 候補の一覧）。初回は 5.2（回避の禁止の法）と 7.4（第三者のための約束の要件）の 2 つ。

**2026-12-05（議題 82 の条件）**: `entrance_sites` —— 入口の 3 冊（QUESTIONS-FOR-COUNSEL・REVIEWERS・READY-TO-SUBMIT）が書く台帳の数の文（英 *by its own count on <日付> (Check 504) it has N rows: M closed, K left as they are by a recorded decision or because the law decides, and O open* ／ 日「<日付> の台帳の数え〔Check 504〕: N 行 —— 閉じた M・残る K・開いている O」・one〜twenty の語も読む）を台帳の実測（残る = 政策で残す + 語で閉じない）と照らす。`sync_stated_counts.py --apply` が数字で書き直し、値が変わったときだけ日付をその日（UTC）にする。Check 504 (入口の台帳の数) が BLOCKING で、数の違い・N = M + K + O でない文・台帳を名指すのに数の文が無い冊を止める（日付は形だけ）。

**2026-12-05（議題 92・オーナー「法的なツッコミどころを潰し尽くしてください」）**: `no_next_step` —— 開いている行のうち、「案」の欄が試作の番号（T<n>）も持ち場（「本文へ」「採掘へ」ほか）も持たない行を、504 の台帳の枝の文に「次の手の無い開いている行 N: [LH-…]」で名指す（黙って開いたまま残る行を見えるようにする）。初回は 65 行中の開いている 49 行のうち 12（LH-10・11・17・21・25・46・48・52・54・56・62・64）。

**2026-12-05（議題 92・ドシエの条件 (b)）**: `closed_basis_missing` —— 「閉じた（効果が 1 つに決まる…）」の行の「案」の欄の引用（*"…"*）が、いまの草案の本文に在るかを照らし、無ければ 504 の台帳の枝（ADVISORY）の外れにする（採用で語が動くと閉じた根拠が消えても行は「閉じた」のまま残る型・T202 で 6.5 が動いた）。初回は LH-27（7.2 → 7.5 の語の動き）。

**2026-12-05（議題 92 の (3)）**: `rows_by_reading` —— 発見元の欄の最も早い日付で行を数え、504 の台帳の枝の文に「読みごとの新しい行 <日付>: N / …（発見元に日付の無い行 M）」を出す。「潰し尽くした」= 開いている行 0 かつ同じ型の読み手の 2 回続けての読みで新しい HIGH・MEDIUM 0 の、読みの側の数え。初回: 2026-11-24 1・11-25 1・12-04 37・12-05 6・日付の無い行 20。

- 2026-12-22: `ledger_version` —— 作業場の版（凍結していない草案）が自分の台帳を持たなければ、凍結した直前の版の台帳を引き継ぐ（1.7 の台帳の形 (i)・5 人の票）。`ledger_path` / `ledger_paths` がこれを通るので、504・510・_lib_gate_pin（台帳の有無を名の直読みから ledger_paths へ替えた）が開く日に黙らない。

- 2026-12-22: 状態の語の形に議題 142 (d) の「閉じた（…・1.7 草案・§N / TN）」を足した（閉じ方の語を残し、版と試作の節と T を後ろに足す）。形の判定を `state_ok` に分け、その doctest を自己検査に入れた（29 → 30）。1.6 の台帳 4 冊の 139 行は全部そのまま通る。

- 2026-12-23（議題 147）: `misplaced_rows` が続きの冊を家族（REMAINING / REMAINING-<N> は「残る」、CLOSED / CLOSED-<N> は「閉じた」）で読む。以前は REMAINING を名で引き、5 冊目 REMAINING-2 を足すとその冊の行の置き場を照らさなかった。番号の範囲の重なりは同じ家族の中で見て、置き場の違う「残る」の行は番号で冊を名指す（上端がその番号以上の最初の冊）。doctest に REMAINING-2 の例を足した（自己検査の misplaced_rows の doctest が回す）。いまの 4 冊の結果は変わらない（[] のまま）。

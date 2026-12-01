---
file: LICENSES/ACD-1.5-UNIQUE-READING.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-24
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt / LICENSES/ACD-1.4-UNIQUE-READING.md
---

# LICENSES/ACD-1.5-UNIQUE-READING.md

## What

1.5 草案（縮約・50 条）の条ごとに、その語が許す最も強い別の読みを 1 つ以上書き、閉じている条・直す試作・
法律家への問いのどれかへ送る台帳。

## Why

1.5 は 1.4 を 1 日で書き直した本文なので、1.4 で閉じた読みの回帰だけでなく、短くした語が新しく開けた読みを
条の側から探す必要がある（議題 16 の条件 2）。出す版を 1.5 に替える議題は、この台帳が埋まってから出す。

## How

`measure_legal_uncertainty.py` の section19() が最新の版の台帳を読む（Check 468ac が行の形、468ad が
CHANGELIST との対応を照らす）。5 人が小節を分けて書く。

## Constraints

§2.3(b) の teaches or embodies / extracted / learned は別の肢として当てる。学習と抽出の否定だけで全体を否定せず、追加した特徴も最初の肢に照合する。

- 1.4 の台帳は 1.4 の条の記録として動かさない。条の対応は `CLAUSE-MAP-1.4-1.5.tsv`。
- 1.4 の条を引くときは版を名乗る。
- §10.6 の Steward は、その本文の最初の公開と役の譲渡に即して確かめる。§10.5(c) の草案の例外は番号・識別子の再使用の判定に掛かり、草案の公開を初回公開から一律に除く根拠にはしない。

- 意匠の保護は権利の種類を確かめて分類する。非特許の登録意匠権と米国の design patent を一律に Covered Rights とせず、後者の請求項は §1.7 と §2.3 に当てる。

## Change impact

- §2.5(c)・§2.6 の CAPA 行は、fine art の (b)(2)・(b)(7) 定義と (c)(1)・(c)(2) の行為の範囲を、放棄の形式と分ける。2026-12-01 に AI（ChatGPT）が自治体配布の法文 PDF と照合した範囲と、州の最新統合本文を直接取得できなかった限界を FAQ A27 に示す。

条の語を動かしたら、その条の行を判定した人が当て直す（議題 16 の条件 4）。

## Audience-specific notes

- **法律家**: 「法の側」の行は `QUESTIONS-FOR-COUNSEL.md` の問いを名指す。
- **監査人**: 一意の判定は我々の読みで、法律家の判断ではない。

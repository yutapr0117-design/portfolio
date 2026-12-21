---
file: .github/scripts/audit_ai_law_rows.py
audience: ai, human, auditors
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-4.md (議題 138) / LICENSES/ACD-1.6-UNIQUE-READING.md / LICENSES/ACD-1.0.jurisdictions.md
---

# .github/scripts/audit_ai_law_rows.py

## What

外の AI（Gemini ほか）が `ACD-1.6-UNIQUE-READING.md` と `ACD-1.0.jurisdictions*.md` へ法令の行を足す PR を、束ねる前に PR ごとに機械で照らす。(i) 名指した `rounds/` の写しが main に在るか、(ii) 根拠の段の「」の語が写しに在るか、(iii) 「参照」の条が写しに在るか（日本の条は漢数字で当てる）か「写しの外」の印があるか、(iv) 名指した ACD の § が在り、行の斜体の語（非 ASCII と引用を含む）が § の本文・写し・1.4〜1.6 の本文のどれかに在るか。加えて、根拠の法令と最初の条が UNIQUE-READING (1.6) と LEGAL-HOLES の 4 冊に既に在れば重複の候補として、消す行は `git log -S` の最古の commit を由来として出す。


`--ledger`（議題 139 (A)・2026-12-21）: 台帳 LEGAL-HOLES の表の行（| LH | 型 | 条 | 隙 | 発見元 | 法域 | 一次の法源 | 案 | 状態 |）を書き換える PR を、LH の番号で旧と新の行に組み、欄ごとに足した / 消した文を出す。一次の法源の欄への追記だけなら「追記」、条・隙・案の欄の変更・冊の移動・新しい行・消える行は「要読み」、状態の欄の変更は「型 B」（1 本ずつ合議）。足した文は、写しが在るか、行への link の文（`[「…」](rounds/x.txt#L3)`・`["…"](…)`）が link の範囲に在るか（±1 行でだけ当たれば「link の行がずれている」）、link の無い「」が名指した写しに在るか、斜体が条の本文・写し・1.4〜1.6 に在るかを当てる。対照: Gemini の 6 本（9742〜9752）で、ドシエが手で見つけた 9752 の link のずれ（意匠法 28 条 2 項は L15、L16 は 3 項）を名指し、ほかの 5 本は OK。逐語を 1 字変える・斜体に字を足すと NG になる。
## Why

議題 138（2026-12-21・5/0/0）の (a2): 束は外の AI の文を数十まとめて入れるので、照らしが甘いと誤りもまとめて入る。採掘の 4 点の条件とドシエの「消す文の由来を先に見る」を、PR ごとに同じ手順で当てるため。

## How

`python3 .github/scripts/audit_ai_law_rows.py <PR の番号…>` —— PR ごとの表（OK / NG・重複の候補・消す行の由来）と NG の理由を出し、1 本でも NG なら rc=1。`--self-test` は doctest（20 件）。

12-21 の対照: 本文・採掘・統合が手で見つけた外れ（#9632・#9643 の *any right of …*、#9653、#9679 の *angemessene Vergütung*）は 4 本とも NG、採掘が手で 4 点とも当てた #9666 は OK。

## Constraints

字面の一致で照らす。写しの語を言い換えた正しい引用は NG に、写しにたまたま在る語を誤って使った行は OK に出る。判例名の斜体（*CCNV v. Reid* ほか）は写しに無ければ NG に出るので、人が読む。中身（効果の読みが正しいか）は見ない —— 冊の持ち主（UNIQUE-READING は本文、jurisdictions はドシエ）が当てる（議題 138 (a3)）。

## Change impact

この道具の NG は束から外す・直すの材料で、判定ではない。束の道具（`bundle_trial_prs.py`）は呼ばない。斜体の抜き出しを変えるときは、12-21 の対照の 4 本が NG に出ることを当て直す。

## Audience-specific notes

- 機械層: 新しい冊（法域の 3 冊目ほか）を足したら、`ACD-1.6-` で始まらない冊は 1.0〜1.6 のどの版の条でも在ればよい扱いになる（法域の冊は 1.0 / 1.4 の番号でも書くため）。
- 冊の持ち主: NG の行は「写しに無い」であって「誤り」ではない。写しの外の一次資料を読んだなら、行に「写しの外」と書く。
- 斜体の照らし（2026-12-21・採掘の誤検出の型）: 写しの編集の 1 字の角括弧 `[m]utual` は括弧を外し、2 字以上の `[the Licensor]` と `[...]` で片を割る。「X v. Y」の判例名は当事者の名の最初の語（3 字以上）が在るかだけを見る —— 略した名（`CCNV v. Reid` で写しが `Community for Creative Non-Violence`）は外れのまま残る。

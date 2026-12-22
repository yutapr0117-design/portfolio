---
file: LICENSES/ACD-1.6.known-limits.md
audience: ai, human (提出者), 監査人, 第三者全般, OSI license-review participants
last-updated: 2026-12-23
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md / LICENSES/ACD-1.6-DRAFT.txt
---

# LICENSES/ACD-1.6.known-limits.md

## What

1.6 草案が知りながら残した隙の英語の一覧。台帳の「残る」行（政策で残す・語で閉じない）を 1 行ずつ、条・LH の番号・残す理由・逆側・法の写しの名とともに並べる。§1 語数の上限で閉じない、§2 記録した決定で残す、§3 各法の層。冒頭の 2 節は、9.1 の読みの規則が各項にどう掛かるかと、§2 の読みの割れ 8 項が OSD の 10 条のどれかを左右するか（Project Tick GPL の否決理由への答え・2026-12-22・issue 10993。8 項目の §2 の項 22 —— 2.1 の名詞 *holder* —— は 2026-12-23・issue 11750 で足した）。

## Why

議題 115 の A（2026-12-13）: 確定の日に、残した隙を審査者と利用者が 1 か所で読める開示の一覧を置く。語数の上限（議題 114）を越える隙は errata と一緒にここで開示する。GATE-PIN の前に repo に置く（統合の段取り・2026-12-15）。

## How (usage)

台帳の行の状態が変わったら同じ PR でこの一覧を直す —— 「残る」行が閉じたら項を消し、新しく「残る」になったら項を足す。Check 510 が LH の番号で台帳と 1 対 1 かを照らし、確定の道具は外れていれば止める。草案の語を引くときは草案に在る語だけ（`*"…"*`）を引く。

## Constraints

- 「ほかに隙が無い」とは言わない。法律家は起草も確認もしていない（B1）—— 冒頭の段で言う。
- 版を確定する前は草案（draft）の一覧。
- 書いたのは AI（ドシエ役）で、決める側の文書ではない。

## Change impact

台帳 4 冊・Check 510・確定の道具（known-limits の段）・入口の文（残した隙の数）に掛かる。

## Audience-specific notes

- 審査者・利用者: 項ごとに条・LH の番号・残す理由・逆側が在る。法の写しは rounds/ の名で引く。
- AI（次のセッション）: 台帳の行を閉じた・残るへ移した PR で、この一覧も同じ PR で直す（Check 510）。

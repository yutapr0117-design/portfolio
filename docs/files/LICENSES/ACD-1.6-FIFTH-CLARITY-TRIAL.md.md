---
file: LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-14
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md / LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-CHANGELIST.md
---

# LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md

## What

1.6 草案の試作の 5 冊目。4 冊目（§156〜§184）が議題 115 で閉じたので、節番号 185 から先を置く。議題 116（草案を同じ効果のまま短くする・オーナー 2026-12-14 の物差し）の材料。

## Why

オーナーの依頼「同じ内容を指すなら、短い文字数の方がライセンスを選ぶ人は理解しやすい」と、Claude Duet の issue 8859（議題 87〜113 で句を継ぎ足した +2,000 語）を受け、条ごとに短い形を 1 か所 1 節で出す。

## How

規則は 1 冊目の冒頭に従う。各節に「詰め直し」と 504（閉じた根拠の引用の消え）とドシエの当て直しの欄を置く。

## Constraints

- 草案を上書きしない。凍結版には触れない。
- 閉じた隙の根拠を失う詰めは、同じ効果のより短い別の形を探す。
- 10.1 の例の通知の段は行頭の *Full text:* と *SPDX-License-Identifier:* を保つ（Check 445e）。

## Change impact

- 採った変更は草案・`CHANGES-ACD-1.6-FROM-1.5.txt`・`CHANGES-ACD-1.6.txt`・`ACD-1.6-CHANGELIST.md` の主表へ同じ commit で。

## Audience-specific notes

- **ai**: 新しい試作はこの file の末尾に節を足す。§156〜§184 は 4 冊目（議題 115 で閉じた・追記しない）。
- **human (新卒)**: 1 冊目の冒頭の規則と、この冊の冒頭の物差し（オーナーの言葉）から読む。
- **監査人**: 数は議題 115 の後の main に当てて測った。Claude Duet の PR 8858 は議題 115 より前の main から切られていて、差分をそのまま当てると採用を戻すので、3 方向で重ねて Duet が変えた 12 か所だけを写した。

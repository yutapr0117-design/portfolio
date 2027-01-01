---
file: .github/scripts/check_submission_links_selftest.py
audience: ai, human, 監査人
last-updated: 2027-01-01
canonical-ref: .github/scripts/check_submission_links.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/check_submission_links_selftest.py

## What

提出 URL の一覧と到達診断を、合成 HTTP 応答・一時的な提出資料・実 CLI で照合する。外部へ通信しない。

## Why

一覧を出しただけ、別の URL の 200、通信できなかった結果を全リンクの成功と取り違えると、提出前の確認が空回りする。状態値・終了コード・実際に要求した URL を併せて確かめる。

## How

`python3 .github/scripts/check_submission_links_selftest.py`。Check 489 から同じ入口を実行し、失敗またはゼロ対照を成功にしない。

## Constraints

- 一時資料に実 main を当て、一覧で要求ゼロ、重複と fragment の要求集約、404・403・429・5xx・空の 200・通信例外が成功にならないことを確認する。
- 非 ASCII パス、角括弧、雛形、折返し・未閉鎖の区切りを別 URL へ短縮して取得しない。公開範囲外、認証・query、redirect 後の範囲外や循環も要求数と結果で照合する。
- 実 adapter は DNS と opener だけを合成し、匿名 GET、環境 proxy 不使用、1 byte の読取と close を確認する。取得成功を実インターネットの観測として記録しない。
- subprocess の実 CLI は help・不正引数・公開資料の一覧だけで、`--check` は付けない。fixture の bytes と元の公開資料・FROZEN・GATE・Git index の SHA-256 が変わらないことを確認する。
- 実資料の一覧に雛形などの未取得があることは、自己対照の失敗ではない。到達性を測っていないモードとして結果を保持する。
- 429 と github.com の 403 の後に同一 host へ要求しないことを、転送先・直接の所在・キャッシュ・別 host の継続を含めて照合する。新しい実行に停止を持ち越さず、404 と他 host の 403 では次の所在も取得する。

## Change impact

抽出・公開範囲・HTTP adapter を変える場合は、要求してよい値と要求してはいけない値の両方を照らす。

## Audience-specific notes

自己対照の成功は道具の動作についての結果である。提出材料の実リンクが現在到達できるという結果ではない。

## Related

`docs/files/.github/scripts/check_submission_links.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。

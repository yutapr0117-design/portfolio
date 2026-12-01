---
file: .github/scripts/_lib_dossier_navigation.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_dossier.py (Check 459 / 459b) / .github/scripts/_lib_dossier.py (459c)
---

# .github/scripts/_lib_dossier_navigation.py

## What

ドシエの索引で使う inline Markdown リンクを、表示名と宛先を混同せず読む helper。
`document_references(text, source)` は実際のリンク宛先と裸の `.md` 参照を別の集合で返す。

## Why

ファイル名が索引に現れることだけでは、同じ名前のリンクがその文書を開くとは限らない。
別文書や外部 URL に向いたラベルを根拠に到達済みとすると、審査者へ渡す資料への導線を失っても検査が通る。

## How

Check 459 は索引全体、459b は冒頭20行の実宛先集合を使う。459c はその集合と裸の参照の和を使い、
直接の参照・`reachable-via` の親・親から子への参照を同じ相対パスで照らす。
`navigation_selftest_errors()` は正常・誤宛先・参照の形式の37対照を返し、既存 Check 459 が実行する。

## Constraints

- 対応する索引形式は1行の `[label](relative-path)`。山括弧で包む宛先と引用符付きタイトルも読める。
- 相対パスは参照元から解決する。query / fragment はファイルの同定から分け、percent-encoding を復号する。
- 外部・プロトコル相対・ホストのルートから始まる URL、画像、コメント、コード例は到達の根拠にしない。
- reference-style / HTML リンクなど未対応の構文は成功の根拠にしない。一般の Markdown parser ではなく、索引の対応形式を限定した検査である。
- 裸の file 参照を認めるのは459cだけで、そこでクリック可能な経路を保証しない。リンクラベルを裸の参照へ戻さない。
- 節の存在、配信先の HTTP 応答、文書の意味は検証しない。

## Change impact

索引の構文を増やす際は正負対照と consumer の実入力で確かめる。解析できない記法をファイル名の部分一致へ戻さない。

## Audience-specific notes

- 実装者: リンクと裸参照の集合を用途に応じて選ぶ。459の到達性を裸参照で補わない。
- 監査人: fixture は合成で、現物の誤宛先を再現する対照でも提出・配信は行わない。
